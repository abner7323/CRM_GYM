from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from bson import ObjectId
from django.test import TestCase


class CarritoAjaxTests(TestCase):
    def setUp(self):
        self.producto = SimpleNamespace(
            pk=ObjectId(), nombre="Creatina de prueba", slug="creatina-prueba",
            stock=3, precio=Decimal("99.50"), activo=True, categoria=ObjectId(),
        )

    @patch("tienda.views.Producto.objects.filter")
    @patch("tienda.views.get_object_or_404")
    def test_agregar_ajax_devuelve_resumen_y_no_redirige(self, obtener, filtrar):
        obtener.return_value = self.producto
        filtrar.return_value = [self.producto]

        respuesta = self.client.post(
            "/tienda/carrito/agregar/creatina-prueba/",
            {"cantidad": "2"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )

        self.assertEqual(respuesta.status_code, 200)
        datos = respuesta.json()
        self.assertTrue(datos["ok"])
        self.assertEqual(datos["cantidad"], 2)
        self.assertEqual(datos["articulos"][0]["subtotal"], "199.00")
        self.assertEqual(self.client.session["carrito"][str(self.producto.pk)], 2)

    @patch("tienda.views.get_object_or_404")
    def test_no_permite_superar_stock_y_deja_carrito_igual(self, obtener):
        obtener.return_value = self.producto
        sesion = self.client.session
        sesion["carrito"] = {str(self.producto.pk): 2}
        sesion.save()

        respuesta = self.client.post(
            "/tienda/carrito/agregar/creatina-prueba/",
            {"cantidad": "2"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )

        self.assertEqual(respuesta.status_code, 400)
        self.assertIn("Solo hay 3 unidades", respuesta.json()["mensaje"])
        self.assertEqual(self.client.session["carrito"][str(self.producto.pk)], 2)
from datetime import timedelta

from django.utils import timezone
from core.models import Promocion
from tienda.precios import precio_vigente


class PrecioVigenteTests(TestCase):
    def setUp(self):
        self.producto = SimpleNamespace(
            pk=ObjectId(), categoria=ObjectId(), precio=Decimal("100.00"),
        )

    def crear_promocion(self, **cambios):
        datos = {
            "nombre": "Promoción de prueba", "producto_id": self.producto.pk,
            "categoria_id": None, "descuento_porcentaje": Decimal("20"),
            "precio_oferta": None, "fecha_inicio": timezone.now() - timedelta(days=1),
            "fecha_fin": timezone.now() + timedelta(days=1), "activa": True,
            "pausada": False,
        }
        datos.update(cambios)
        return Promocion.objects.create(**datos)

    def test_descuento_por_producto_dentro_de_vigencia(self):
        self.crear_promocion()
        precio = precio_vigente(self.producto)
        self.assertEqual(precio["actual"], Decimal("80.00"))
        self.assertEqual(precio["porcentaje_ahorro"], 20)

    def test_descuento_por_categoria_y_pausa_manual(self):
        self.crear_promocion(
            producto_id=None, categoria_id=self.producto.categoria,
            descuento_porcentaje=Decimal("15"), pausada=True,
        )
        self.assertEqual(precio_vigente(self.producto)["actual"], Decimal("100.00"))
        Promocion.objects.all().update(pausada=False)
        self.assertEqual(precio_vigente(self.producto)["actual"], Decimal("85.00"))

    def test_promocion_vencida_no_cambia_el_precio(self):
        self.crear_promocion(
            fecha_inicio=timezone.now() - timedelta(days=3),
            fecha_fin=timezone.now() - timedelta(days=1),
        )
        self.assertEqual(precio_vigente(self.producto)["actual"], Decimal("100.00"))

    def test_precio_fijo_de_oferta_individual(self):
        self.crear_promocion(
            descuento_porcentaje=None, precio_oferta=Decimal("72.50"),
        )
        self.assertEqual(precio_vigente(self.producto)["actual"], Decimal("72.50"))
from io import BytesIO
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
from tienda.forms import validar_imagen


class ImagenesFormTests(TestCase):
    def test_acepta_png_real(self):
        contenido = BytesIO()
        Image.new("RGB", (2, 2), "orange").save(contenido, format="PNG")
        archivo = SimpleUploadedFile("producto.png", contenido.getvalue(), content_type="image/png")
        self.assertIs(validar_imagen(archivo), archivo)

    def test_rechaza_extension_no_permitida(self):
        archivo = SimpleUploadedFile("producto.gif", b"contenido", content_type="image/gif")
        with self.assertRaises(ValidationError):
            validar_imagen(archivo)

class CarritoQuery(list):
    def first(self):
        return self[0] if self else None


class NavegacionCarritoTests(TestCase):
    def setUp(self):
        self.producto = SimpleNamespace(
            pk=ObjectId(), nombre="Producto de navegación", slug="producto-navegacion",
            stock=5, precio=Decimal("40.00"), activo=True, categoria=ObjectId(),
        )

    def test_pagina_carrito_y_enlaces_reales_del_mini_carrito(self):
        inicio = self.client.get("/tienda/")
        carrito = self.client.get("/tienda/carrito/")
        self.assertEqual(carrito.status_code, 200)
        self.assertContains(inicio, '<a id="cart-toggle" class="nav-cart" href="/tienda/carrito/"')
        self.assertContains(inicio, '<a class="button button-outline" href="/tienda/carrito/">')
        self.assertContains(inicio, '<a class="button" href="/pedidos/checkout/">')

    @patch("tienda.views.Producto.objects.filter")
    def test_actualizar_y_quitar_producto_desde_carrito(self, filtrar):
        filtrar.return_value = CarritoQuery([self.producto])
        sesion = self.client.session
        sesion["carrito"] = {str(self.producto.pk): 2}
        sesion.save()

        pagina = self.client.get("/tienda/carrito/")
        self.assertEqual(pagina.status_code, 200)
        self.assertContains(pagina, "Producto de navegación")

        actualizacion = self.client.post(
            "/tienda/carrito/actualizar/", {str(self.producto.pk): "3"}
        )
        self.assertEqual(actualizacion.status_code, 302)
        self.assertEqual(self.client.session["carrito"][str(self.producto.pk)], 3)

        quitado = self.client.post(f"/tienda/carrito/quitar/{self.producto.pk}/")
        self.assertEqual(quitado.status_code, 302)
        self.assertEqual(self.client.session["carrito"], {})
