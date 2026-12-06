from django.urls import path
from . import views
app_name = "pedidos"
urlpatterns = [path("checkout/", views.checkout, name="checkout"), path("historial/", views.historial, name="historial"), path("pago/<str:pedido_id>/", views.pago_pendiente, name="pago")]
