from django.urls import path
from . import views
app_name = "core"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("nosotros/", views.nosotros, name="nosotros"),
    path("planes/", views.planes, name="planes"),
    path("clases/", views.clases, name="clases"),
    path("entrenadores/", views.entrenadores, name="entrenadores"),
    path("contacto/", views.contacto, name="contacto"),
]
