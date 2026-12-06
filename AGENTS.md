# Contexto fijo del proyecto

## Proyecto

Sitio web para un gimnasio con tienda de suplementos. Aplicación Django conectada a MongoDB local mediante `django-mongodb-backend`. Desarrollo en Windows y PowerShell. Consulta `PROGRESO.md` para el estado por etapas.

## Entorno de Python

- Usar siempre el entorno ya existente `C:\NOSQL\venv`; no crear otro entorno.
- Activarlo en PowerShell con `.\venv\Scripts\Activate.ps1` desde la raíz del proyecto.
- No instalar paquetes globalmente.
- Mantener `requirements.txt` actualizado con `pip freeze` ejecutado dentro del entorno virtual.

## MongoDB y datos

- MongoDB local: `mongodb://localhost:27017`; base: `gimnasio`.
- El URI y los secretos se configuran en `.env`. No mostrar ni copiar secretos en documentación.
- La base y sus datos de ejemplo ya existen y fueron cargados por `scripts\crear_bd_gimnasio.js`.
- **No ejecutar el script de creación**, borrar, recrear, duplicar ni vaciar colecciones.
- Colecciones existentes: `planes`, `entrenadores`, `clases`, `categorias`, `productos`, `pedidos`, `contactos`.
- Modelos de esas colecciones deben tener `Meta.db_table` igual al nombre de colección y `managed = False`. Respetar los nombres almacenados; usar `db_column` si el atributo Python usa otro nombre.
- Los esquemas Mongo validan tipos BSON: enteros (`int`), booleanos, fechas y `ObjectId`. Claves foráneas existentes se almacenan como `ObjectId`; pedidos contiene documentos embebidos.
- Las tablas internas de Django (`auth`, `sessions`, `admin`, `contenttypes`) sí se gestionan con `migrate`.
- Para campos y configuración Mongo utilizar `ObjectIdAutoField`, `EmbeddedModelField` y `ArrayField` según el backend oficial y el esquema existente.

## Funcionalidad esperada

- Gimnasio: Inicio, Nosotros, Planes, Clases y horarios con entrenador, Entrenadores y Contacto persistido en `contactos`.
- Tienda: solo productos activos; filtro por categoría, búsqueda, orden por precio, detalle por slug y productos relacionados.
- Carrito: sesión Django actual; diseño preparado para poder migrar a Redis más adelante, sin usar Redis ahora.
- Checkout: documento en `pedidos`, validación y descuento de stock; pago pendiente de integrar pasarela. Historial asociado al usuario autenticado.
- Usuarios: registro, login, logout y perfil mediante auth de Django.
- Admin: todos los modelos del proyecto deben estar accesibles desde admin.

## Diseño y calidad

- La plantilla original está en `plantillas/` (no `plantilla/`). Adaptar HTML a templates Django con `templates/base.html`, `{% extends %}`, `{% block %}` y `{% load static %}`.
- Assets web en `static/`. Mantener interfaz responsive y adaptar el contenido al gimnasio.
- Mantener URLs limpias, `app_name`, slugs donde correspondan, mensajes Django y protección CSRF.
- Código y comentarios nuevos en español.
- `.env` y `venv/` deben permanecer ignorados por `.gitignore`; nunca documentar valores secretos.

## Flujo de trabajo y preservación

- Trabajar por etapas y actualizar `PROGRESO.md` al cerrar cada una.
- Antes de cambios funcionales, presentar el plan y esperar aprobación del usuario.
- Preservar datos y archivos existentes; no empezar de cero.
- El usuario no usa Git/GitHub: no configurarlo ni usarlo.
- Al cierre aprobado: `migrate` para tablas internas, crear superusuario de prueba e informar credenciales, dejar `runserver` funcionando, documentar uso en Windows en `README.md` y resumir mejoras futuras.
