# Fuerza Norte Fitness

Sitio para el gimnasio Fuerza Norte con tienda de suplementos, carrito, checkout pendiente de pago y cuentas de clientes. Usa Django, `django-mongodb-backend` y la base MongoDB local existente `gimnasio`.

## Requisitos e inicio en Windows

- PowerShell y MongoDB local en `mongodb://localhost:27017`.
- Usar el entorno existente `C:\NOSQL\venv`.
- Configurar los valores locales en `.env`. No compartir ese archivo ni copiar sus valores en documentaci?n.

```powershell
Set-Location C:\NOSQL
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts\verificar_conexion.py
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Abre <http://127.0.0.1:8000/>. El panel para personal autorizado est? en <http://127.0.0.1:8000/panel/>. `/admin/` queda disponible como respaldo t?cnico. Para crear una cuenta administradora local, activa el entorno virtual y ejecuta `python manage.py createsuperuser`.

## Funciones

- Gimnasio: Inicio, Nosotros, Planes, Clases, Entrenadores y Contacto.
- Tienda: b?squeda, filtros, orden por precio vigente, detalle, productos relacionados y categor?as visibles.
- Carrito de sesi?n con AJAX, contador, mini carrito, edici?n de cantidades y validaci?n de existencias.
- Checkout para usuarios autenticados. El servidor recalcula el precio vigente, reserva existencias y guarda el precio cobrado en cada pedido. El estado queda pendiente de pago mientras se integra la pasarela.
- Categor?as: alta y edici?n con slug autom?tico, imagen opcional, opci?n para ocultar y aviso al borrar si hay productos asociados.
- Productos: alta y edici?n, precio y stock editables desde la lista, imagen principal y galer?a. Se aceptan JPG, PNG y WEBP de hasta 5 MB; Pillow las redimensiona y los archivos se guardan bajo `media/`.
- Promociones: por producto o categor?a, por porcentaje o precio de oferta individual, fechas de inicio y fin y pausa manual. La tienda y el checkout usan el precio calculado en el servidor.
- Panel Unfold en espa?ol: pedidos pendientes, ventas del mes, productos con menos de 5 unidades, mensajes sin leer y accesos a las secciones de gesti?n.

## Pruebas

Con `venv` activado:

```powershell
python manage.py check
python manage.py test
```

## MongoDB y preservaci?n de datos

Las colecciones de negocio existentes se conservan y sus modelos siguen con `managed = False`. Django administra ?nicamente sus colecciones internas. Las nuevas propiedades opcionales se agregaron de forma compatible y `promociones` tiene un validador `$jsonSchema` propio.

No ejecutes `scripts\crear_bd_gimnasio.js` en esta base: el script elimina colecciones para volverlas a crear. Las im?genes de la plantilla est?n en `static/`; las im?genes subidas desde el panel van a `media/`, carpeta local ignorada por Git.

## Actualizar dependencias

Con el entorno virtual activado, actualiza `requirements.txt` usando:

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements.txt
```

## Pendiente

Integrar Mercado Pago y el ciclo real de estados de pago. El sitio no incluye im?genes de ejemplo nuevas ni procesa pagos todav?a.
