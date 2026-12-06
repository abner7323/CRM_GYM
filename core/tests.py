from django.contrib.auth import get_user_model
from django.test import TestCase


class PanelAccessTests(TestCase):
    def test_panel_solicita_inicio_de_sesion(self):
        respuesta = self.client.get("/panel/")
        self.assertEqual(respuesta.status_code, 302)
        self.assertTrue(respuesta["Location"].startswith("/panel/login/"))

    def test_usuario_sin_permisos_no_puede_entrar(self):
        usuario = get_user_model().objects.create_user(
            username="cliente_sin_permisos", password="ClaveDePrueba-2026!"
        )
        self.client.force_login(usuario)
        respuesta = self.client.get("/panel/")
        self.assertEqual(respuesta.status_code, 302)
        self.assertTrue(respuesta["Location"].startswith("/panel/login/"))
