from django.urls import path
from . import views
app_name = "tienda"
urlpatterns = [path("", views.catalogo, name="catalogo"), path("producto/<slug:slug>/", views.detalle, name="detalle"), path("carrito/", views.carrito, name="carrito"), path("carrito/resumen/", views.resumen_json, name="resumen"), path("carrito/agregar/<slug:slug>/", views.agregar, name="agregar"), path("carrito/quitar/<slug:slug>/", views.quitar, name="quitar"), path("carrito/actualizar/", views.actualizar, name="actualizar")]
