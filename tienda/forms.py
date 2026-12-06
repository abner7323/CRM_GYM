from pathlib import Path
from PIL import Image, ImageOps, UnidentifiedImageError
from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from core.models import Categoria, Producto, Promocion

TAMANO_MAXIMO = 5 * 1024 * 1024
FORMATOS_PERMITIDOS = {"JPEG", "PNG", "WEBP"}


def validar_imagen(archivo):
    if not archivo:
        return archivo
    if archivo.size > TAMANO_MAXIMO:
        raise ValidationError("Cada imagen debe pesar como máximo 5 MB.")
    extensiones = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}
    formato_esperado = extensiones.get(Path(archivo.name).suffix.lower())
    if not formato_esperado:
        raise ValidationError("Usa una imagen JPG, PNG o WEBP.")
    try:
        imagen = Image.open(archivo)
        imagen.verify()
        if imagen.format not in FORMATOS_PERMITIDOS or imagen.format != formato_esperado:
            raise ValidationError("Usa una imagen JPG, PNG o WEBP.")
    except (UnidentifiedImageError, OSError):
        raise ValidationError("El archivo seleccionado no es una imagen JPG, PNG o WEBP.")
    finally:
        archivo.seek(0)
    return archivo


class EntradaMultiple(forms.ClearableFileInput):
    allow_multiple_selected = True


class CampoArchivosMultiple(forms.FileField):
    widget = EntradaMultiple

    def clean(self, data, initial=None):
        if not data:
            return []
        archivos = data if isinstance(data, (list, tuple)) else [data]
        return [super(CampoArchivosMultiple, self).clean(archivo, initial) for archivo in archivos]


class FormularioImagen(forms.ModelForm):
    imagen_archivo = forms.FileField(
        label="Imagen", required=False,
        help_text="Selecciona o arrastra un JPG, PNG o WEBP de hasta 5 MB.",
    )

    def clean_imagen_archivo(self):
        return validar_imagen(self.cleaned_data.get("imagen_archivo"))


class CategoriaForm(FormularioImagen):
    class Meta:
        model = Categoria
        fields = "__all__"
        help_texts = {
            "nombre": "Nombre que verán los clientes en la tienda.",
            "activo": "Desactiva para ocultar esta categoría de la tienda y sus filtros.",
        }


class ProductoForm(FormularioImagen):
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.none(), label="Categoría",
        help_text="Elige la categoría del producto.",
    )
    galeria_archivos = CampoArchivosMultiple(
        label="Imágenes de galería", required=False,
        help_text="Puedes seleccionar o arrastrar varias imágenes; máximo 5 MB cada una.",
    )

    class Meta:
        model = Producto
        fields = "__all__"
        help_texts = {
            "nombre": "Nombre visible en el catálogo.",
            "categoria": "Elige una categoría activa.",
            "descripcion": "Describe el contenido y uso del producto.",
            "precio": "Precio normal en pesos mexicanos.",
            "stock": "Unidades disponibles; usa un número entero.",
            "activo": "Desactiva para ocultar el producto en la tienda.",
            "destacado": "Activa para mostrarlo en espacios destacados.",
        }

    def clean_galeria_archivos(self):
        return [validar_imagen(archivo) for archivo in self.cleaned_data.get("galeria_archivos", [])]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        categorias = list(Categoria.objects.all())
        disponibles = [categoria for categoria in categorias if getattr(categoria, "activo", True)]
        actual = getattr(self.instance, "categoria", None)
        if actual and not any(categoria.pk == actual for categoria in disponibles):
            disponibles.extend(categoria for categoria in categorias if categoria.pk == actual)
        self.fields["categoria"].queryset = Categoria.objects.filter(pk__in=[cat.pk for cat in disponibles])

    def clean_categoria(self):
        return self.cleaned_data["categoria"].pk


class PromocionForm(forms.ModelForm):
    producto = forms.ModelChoiceField(
        queryset=Producto.objects.all(), required=False, label="Producto",
        help_text="Elige un producto para una oferta individual.",
    )
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(), required=False, label="Categoría",
        help_text="Elige una categoría para aplicar la promoción a sus productos.",
    )

    class Meta:
        model = Promocion
        exclude = ("producto_id", "categoria_id")
        help_texts = {
            "nombre": "Nombre interno y claro para identificar la promoción.",
            "descuento_porcentaje": "Porcentaje de descuento (opcional si defines precio de oferta).",
            "precio_oferta": "Precio final fijo para promoción individual (opcional si defines porcentaje).",
            "fecha_inicio": "Desde cuándo se aplicará automáticamente.",
            "fecha_fin": "Fecha y hora en que termina automáticamente.",
            "activa": "Permite que la promoción se aplique dentro de sus fechas.",
            "pausada": "Pausa manualmente sin borrar la promoción.",
        }

    def clean(self):
        datos = super().clean()
        producto, categoria = datos.get("producto"), datos.get("categoria")
        porcentaje, oferta = datos.get("descuento_porcentaje"), datos.get("precio_oferta")
        inicio, fin = datos.get("fecha_inicio"), datos.get("fecha_fin")
        if bool(producto) == bool(categoria):
            raise ValidationError("Elige exactamente un producto o una categoría.")
        if bool(porcentaje) == bool(oferta):
            raise ValidationError("Indica un porcentaje o un precio de oferta, pero solo uno.")
        if inicio and fin and inicio >= fin:
            raise ValidationError("La fecha de fin debe ser posterior a la de inicio.")
        if producto and oferta is not None and oferta >= producto.precio:
            self.add_error("precio_oferta", "El precio de oferta debe ser menor que el precio normal.")
        if categoria and oferta is not None:
            self.add_error("precio_oferta", "Las promociones de categoría deben usar un porcentaje de descuento.")
        return datos
