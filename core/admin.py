import uuid
from decimal import Decimal
from io import BytesIO

from django.contrib import admin, messages
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.utils.html import format_html
from django.utils.text import slugify
from PIL import Image, ImageOps
from unfold.admin import ModelAdmin

from tienda.forms import CategoriaForm, ProductoForm, PromocionForm
from .models import Plan, Entrenador, Clase, Categoria, Producto, Pedido, Contacto, Promocion


class AdminEspanol(ModelAdmin):
    list_per_page = 15
    etiquetas = {
        "nombre": "Nombre", "precio": "Precio (MXN)", "duracion_dias": "Duración (días)",
        "beneficios": "Beneficios", "activo": "Visible en el sitio", "especialidad": "Especialidad",
        "foto": "Foto (ruta o URL)", "bio": "Biografía", "dia": "Día", "hora_inicio": "Hora de inicio",
        "duracion_min": "Duración (minutos)", "entrenador": "Entrenador", "cupo": "Lugares disponibles",
        "slug": "Dirección web", "descripcion": "Descripción", "stock": "Existencias",
        "imagen": "Imagen principal", "categoria": "Categoría", "destacado": "Producto destacado",
        "usuario_id": "Cuenta del cliente", "cliente": "Datos del cliente", "items": "Artículos",
        "total": "Total (MXN)", "estado": "Estado del pedido", "fecha": "Fecha",
        "email": "Correo electrónico", "telefono": "Teléfono", "direccion": "Dirección",
        "mensaje": "Mensaje", "leido": "Mensaje leído", "galeria": "Imágenes de galería",
        "producto": "Producto", "categoria": "Categoría",
        "descuento_porcentaje": "Descuento (%)", "precio_oferta": "Precio de oferta (MXN)",
        "fecha_inicio": "Inicio de la promoción", "fecha_fin": "Fin de la promoción",
        "pausada": "Pausada manualmente", "activa": "Promoción activa",
    }

    def get_form(self, request, obj=None, **kwargs):
        formulario = super().get_form(request, obj, **kwargs)
        for nombre, campo in formulario.base_fields.items():
            campo.label = self.etiquetas.get(nombre, campo.label)
            if not campo.help_text:
                etiqueta = campo.label or nombre.replace("_", " ")
                campo.help_text = f"Completa este dato de {etiqueta.lower()} para mantener la información del gimnasio al día."
        return formulario


def _slug_unico(modelo, nombre, pk=None):
    base = slugify(nombre)[:110] or "categoria"
    slug, consecutivo = base, 2
    consulta = modelo.objects.exclude(pk=pk) if pk else modelo.objects.all()
    while consulta.filter(slug=slug).exists():
        slug = f"{base[:110]}-{consecutivo}"
        consecutivo += 1
    return slug


def _guardar_imagen(archivo, carpeta):
    imagen = Image.open(archivo)
    formato = imagen.format
    imagen = ImageOps.exif_transpose(imagen)
    imagen.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    if formato == "JPEG" and imagen.mode not in ("RGB", "L"):
        imagen = imagen.convert("RGB")
    salida = BytesIO()
    opciones = {"quality": 86, "optimize": True} if formato in ("JPEG", "WEBP") else {"optimize": True}
    imagen.save(salida, format=formato, **opciones)
    extension = {"JPEG": "jpg", "PNG": "png", "WEBP": "webp"}[formato]
    ruta = f"{carpeta}/{uuid.uuid4().hex}.{extension}"
    return default_storage.save(ruta, ContentFile(salida.getvalue()))


@admin.register(Plan)
class PlanAdmin(AdminEspanol):
    list_display = ("nombre", "precio", "duracion_dias", "activo")
    list_filter = ("activo",)
    search_fields = ("nombre",)
    ordering = ("nombre",)


@admin.register(Entrenador)
class EntrenadorAdmin(AdminEspanol):
    list_display = ("nombre", "especialidad")
    search_fields = ("nombre", "especialidad")
    ordering = ("nombre",)


@admin.register(Clase)
class ClaseAdmin(AdminEspanol):
    list_display = ("nombre", "dia", "hora_inicio", "entrenador", "cupo")
    list_filter = ("dia",)
    search_fields = ("nombre",)
    ordering = ("dia", "hora_inicio")


@admin.register(Categoria)
class CategoriaAdmin(AdminEspanol):
    form = CategoriaForm
    list_display = ("nombre", "slug", "activo", "previsualizar_imagen")
    list_filter = ("activo",)
    list_editable = ("activo",)
    search_fields = ("nombre", "slug")
    ordering = ("nombre",)
    readonly_fields = ("slug", "previsualizar_imagen")
    delete_confirmation_template = "admin/core/categoria/delete_confirmation.html"

    class Media:
        js = ("admin/product_uploads.js",)
        css = {"all": ("admin/product_uploads.css",)}

    @admin.display(description="Imagen actual")
    def previsualizar_imagen(self, obj):
        if obj and obj.imagen:
            return format_html('<img src="{}" alt="{}" style="max-width:140px;max-height:100px;object-fit:cover">', default_storage.url(obj.imagen), obj.nombre)
        return "Sin imagen"

    def save_model(self, request, obj, form, change):
        obj.slug = _slug_unico(Categoria, obj.nombre, obj.pk)
        archivo = form.cleaned_data.get("imagen_archivo")
        if archivo:
            obj.imagen = _guardar_imagen(archivo, "categorias")
        super().save_model(request, obj, form, change)

    def delete_view(self, request, object_id, extra_context=None):
        categoria = self.get_object(request, object_id)
        extra_context = dict(extra_context or {})
        if categoria:
            extra_context["productos_asociados"] = Producto.objects.filter(categoria=categoria.pk).count()
        return super().delete_view(request, object_id, extra_context)


@admin.register(Producto)
class ProductoAdmin(AdminEspanol):
    form = ProductoForm
    list_display = ("nombre", "precio", "stock", "categoria", "destacado", "activo")
    list_editable = ("precio", "stock")
    list_filter = ("activo", "destacado", "categoria")
    search_fields = ("nombre", "slug")
    ordering = ("nombre",)
    readonly_fields = ("slug", "previsualizar_imagen", "galeria")

    class Media:
        js = ("admin/product_uploads.js",)
        css = {"all": ("admin/product_uploads.css",)}

    @admin.display(description="Imagen actual")
    def previsualizar_imagen(self, obj):
        if obj and obj.imagen:
            return format_html('<img src="{}" alt="{}" style="max-width:180px;max-height:130px;object-fit:contain">', default_storage.url(obj.imagen), obj.nombre)
        return "Sin imagen principal"

    def save_model(self, request, obj, form, change):
        obj.slug = _slug_unico(Producto, obj.nombre, obj.pk)
        archivo = form.cleaned_data.get("imagen_archivo")
        if archivo:
            obj.imagen = _guardar_imagen(archivo, "productos")
        nuevas = form.cleaned_data.get("galeria_archivos") or []
        obj.galeria = list(obj.galeria or []) + [_guardar_imagen(archivo, "productos/galeria") for archivo in nuevas]
        super().save_model(request, obj, form, change)


@admin.register(Pedido)
class PedidoAdmin(AdminEspanol):
    list_display = ("id", "estado", "total", "fecha")
    list_filter = ("estado", "fecha")
    search_fields = ("cliente__nombre", "cliente__email")
    ordering = ("-fecha",)


@admin.register(Contacto)
class ContactoAdmin(AdminEspanol):
    list_display = ("nombre", "email", "fecha", "leido")
    list_filter = ("leido",)
    list_editable = ("leido",)
    search_fields = ("nombre", "email", "mensaje")
    ordering = ("-fecha",)


@admin.register(Promocion)
class PromocionAdmin(AdminEspanol):
    form = PromocionForm
    list_display = ("nombre", "objetivo", "vigencia", "descuento_porcentaje", "precio_oferta", "fecha_inicio", "fecha_fin", "activa", "pausada")
    list_filter = ("activa", "pausada")
    search_fields = ("nombre",)
    ordering = ("-fecha_inicio",)
    list_editable = ("activa", "pausada")
    readonly_fields = ("objetivo",)

    @admin.display(description="Aplica a")
    def objetivo(self, obj):
        if not obj:
            return "Elige producto o categoría en el formulario"
        if obj.producto_id:
            producto = Producto.objects.filter(pk=obj.producto_id).first()
            return f"Producto: {producto.nombre}" if producto else "Producto no disponible"
        categoria = Categoria.objects.filter(pk=obj.categoria_id).first()
        return f"Categoría: {categoria.nombre}" if categoria else "Categoría no disponible"

    @admin.display(description="Vigencia")
    def vigencia(self, obj):
        from django.utils import timezone
        ahora = timezone.now()
        if not obj.activa:
            return "Desactivada"
        if obj.pausada:
            return "Pausada"
        if ahora < obj.fecha_inicio:
            return "Programada"
        if ahora > obj.fecha_fin:
            return "Vencida"
        return "En curso"

    def save_model(self, request, obj, form, change):
        producto = form.cleaned_data.get("producto")
        categoria = form.cleaned_data.get("categoria")
        obj.producto_id = producto.pk if producto else None
        obj.categoria_id = categoria.pk if categoria else None
        super().save_model(request, obj, form, change)
