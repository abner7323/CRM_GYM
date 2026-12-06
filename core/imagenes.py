"""Asociaciones de imágenes de catálogo guardadas en los archivos estáticos."""

from pathlib import Path

from django.conf import settings

IMAGENES_PRODUCTO = {
    "whey-protein-2lb": "productos/whey-protein-2lb.jpg",
    "whey-protein-5lb": "productos/whey-protein-5lb.jpg",
    "proteina-vegana-2lb": "productos/proteina-vegana-2lb.jpg",
    "creatina-300g": "productos/creatina-300g.jpg",
    "creatina-1kg": "productos/creatina-1kg.jpg",
    "pre-entreno-fuego": "productos/pre-entreno-fuego.jpg",
    "pre-entreno-sin-estimulantes": "productos/pre-entreno-sin-estimulantes.jpg",
    "multivitaminico-diario": "productos/multivitaminico-diario.jpg",
    "omega-3": "productos/omega-3.jpg",
    "shaker-700ml": "productos/shaker-700ml.jpg",
    "guantes-entrenamiento": "productos/guantes-entrenamiento.jpg",
    "cinturon-levantamiento": "productos/cinturon-levantamiento.jpg",
}


def asignar_imagen_estatica(productos):
    """Usa la carga del panel si existe; si falta el archivo, recurre al estático."""
    for producto in productos:
        producto.imagen_estatica = IMAGENES_PRODUCTO.get(producto.slug, "")
        ruta_imagen = (Path(settings.MEDIA_ROOT) / (producto.imagen or "")).resolve()
        raiz_media = Path(settings.MEDIA_ROOT).resolve()
        producto.imagen_archivo_disponible = (
            bool(producto.imagen)
            and ruta_imagen.is_relative_to(raiz_media)
            and ruta_imagen.is_file()
        )
    return productos
