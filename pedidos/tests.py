from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from bson import ObjectId
from django.contrib.auth import get_user_model
from django.test import TestCase


class CheckoutTests(TestCase):
    def setUp(self):
        self.producto = SimpleNamespace(
            pk=ObjectId(), nombre="Proteína de prueba", slug="proteina-prueba",
            stock=8, precio=Decimal("125.50"), activo=True, categoria=ObjectId(),
        )
        respuesta = self.client.post("/cuenta/registro/", {
            "username": "cliente_checkout_nuevo",
            "password1": "ClaveDePrueba-2026!",
            "password2": "ClaveDePrueba-2026!",
        })
        self.assertEqual(respuesta.status_code, 302)
        self.usuario = get_user_model().objects.get(username="cliente_checkout_nuevo")
        sesion = self.client.session
        sesion["carrito"] = {str(self.producto.pk): 2}
        sesion.save()
        self.db = MagicMock()
        self.db.productos.update_one.return_value.modified_count = 1
        self.pedido = SimpleNamespace(pk=ObjectId())

    @patch("pedidos.views.Pedido.objects.create")
    @patch("pedidos.views.Producto.objects.filter")
    @patch("pedidos.views.connections")
    @patch("pedidos.views.precio_vigente", return_value={"actual": Decimal("100.00")})
    def test_usuario_nuevo_finaliza_checkout_y_vacia_carrito(
        self, calcular_precio, conexiones, filtrar_productos, crear_pedido
    ):
        conexiones.__getitem__.return_value.database = self.db
        filtrar_productos.return_value = [self.producto]
        crear_pedido.return_value = self.pedido

        respuesta = self.client.post("/pedidos/checkout/", {
            "nombre": "Cliente de prueba", "email": "cliente@example.test",
            "direccion": "Calle de prueba 10",
        })

        self.assertRedirects(
            respuesta, f"/pedidos/pago/{self.pedido.pk}/", fetch_redirect_response=False
        )
        self.assertEqual(self.client.session.get("carrito"), {})
        self.assertEqual(crear_pedido.call_args.kwargs["usuario_id"], self.usuario.pk)
        self.assertEqual(crear_pedido.call_args.kwargs["items"][0].cantidad, 2)
        self.assertEqual(crear_pedido.call_args.kwargs["total"], Decimal("200.00"))
        self.assertEqual(crear_pedido.call_args.kwargs["items"][0].precio, Decimal("100.00"))
        self.db.productos.update_one.assert_called_once()

    @patch("pedidos.views.Pedido.objects.create", side_effect=RuntimeError("fallo de prueba"))
    @patch("pedidos.views.Producto.objects.filter")
    @patch("pedidos.views.connections")
    def test_error_conserva_carrito_y_revierte_reserva(
        self, conexiones, filtrar_productos, crear_pedido
    ):
        conexiones.__getitem__.return_value.database = self.db
        filtrar_productos.return_value = [self.producto]

        respuesta = self.client.post("/pedidos/checkout/", {
            "nombre": "Cliente de prueba", "email": "cliente@example.test",
            "direccion": "Calle de prueba 10",
        })

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(self.client.session.get("carrito"), {str(self.producto.pk): 2})
        self.assertEqual(self.db.productos.update_one.call_count, 2)
        self.assertEqual(
            self.db.productos.update_one.call_args_list[1].args[1],
            {"$inc": {"stock": 2}},
        )
    @patch("pedidos.views.Producto.objects.filter")
    @patch("pedidos.views.connections")
    def test_usuario_recien_registrado_completa_compra_y_consulta_historial(
        self, conexiones, filtrar_productos
    ):
        conexiones.__getitem__.return_value.database = self.db
        filtrar_productos.return_value = [self.producto]

        respuesta = self.client.post("/pedidos/checkout/", {
            "nombre": "Cliente de prueba", "email": "cliente@example.test",
            "direccion": "Calle de prueba 10",
        })

        self.assertEqual(respuesta.status_code, 302)
        confirmacion = self.client.get(respuesta["Location"])
        self.assertEqual(confirmacion.status_code, 200)
        self.assertContains(confirmacion, "Proteína de prueba")
        self.assertContains(confirmacion, "$251.00")
        historial = self.client.get("/pedidos/historial/")
        self.assertEqual(historial.status_code, 200)
        self.assertContains(historial, respuesta["Location"].rstrip("/").rsplit("/", 1)[-1])
        self.assertEqual(self.client.session.get("carrito"), {})
