from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .panel_admin import panel_site

urlpatterns = [path("panel/", panel_site.urls), path("admin/", admin.site.urls), path("", include("core.urls")), path("tienda/", include("tienda.urls")), path("cuenta/", include("usuarios.urls")), path("pedidos/", include("pedidos.urls"))] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
