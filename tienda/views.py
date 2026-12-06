from django.contrib import messages
from django.shortcuts import get_object_or_404, render, redirect
from django.http import JsonResponse
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from core.models import Categoria, Producto
from core.imagenes import asignar_imagen_estatica
from .precios import precio_vigente


def _redirigir_despues_de_post(request):
    """Acepta next solo si apunta al mismo sitio para evitar redirecciones externas."""
    destino = request.POST.get("next", "") or request.META.get("HTTP_REFERER", "")
    if destino and url_has_allowed_host_and_scheme(
        destino,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(destino)
    return redirect("tienda:carrito")


def _conteo_carrito(request):
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        return 0
    total = 0
    for valor in cesta.values():
        try:
            total += max(0, int(valor))
        except (TypeError, ValueError):
            continue
    return total


def _resumen_carrito(request):
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        cesta = {}
    productos = {
        str(producto.pk): producto
        for producto in Producto.objects.filter(pk__in=list(cesta), activo=True)
    }
    articulos, subtotal = [], 0
    for pid, valor in cesta.items():
        producto = productos.get(str(pid))
        try:
            cantidad = int(valor)
        except (TypeError, ValueError):
            continue
        if not producto or cantidad < 1 or producto.stock < 1:
            continue
        cantidad = min(cantidad, producto.stock)
        precios = precio_vigente(producto)
        importe = precios["actual"] * cantidad
        subtotal += importe
        articulos.append({
            "nombre": producto.nombre, "cantidad": cantidad,
            "precio": f"{precios['actual']:.2f}", "precio_normal": f"{precios['normal']:.2f}",
            "ahorro_porcentaje": precios["porcentaje_ahorro"], "subtotal": f"{importe:.2f}",
            "url": reverse("tienda:detalle", args=[producto.slug]),
        })
    return {"articulos": articulos, "subtotal": f"{subtotal:.2f}", "cantidad": sum(a["cantidad"] for a in articulos)}


def resumen_json(request):
    return JsonResponse(_resumen_carrito(request))


def catalogo(request):
    productos = Producto.objects.filter(activo=True)
    categoria = request.GET.get("categoria", "")
    busqueda = request.GET.get("q", "").strip()
    orden = request.GET.get("orden", "")
    if categoria:
        cat = Categoria.objects.filter(slug=categoria).first()
        if cat and getattr(cat, "activo", True):
            productos = productos.filter(categoria=cat.pk)
    if busqueda:
        productos = productos.filter(nombre__icontains=busqueda)
    productos = list(productos)
    asignar_imagen_estatica(productos)
    for producto in productos:
        precios = precio_vigente(producto)
        producto.precio_normal = precios["normal"]
        producto.precio_actual = precios["actual"]
        producto.ahorro_porcentaje = precios["porcentaje_ahorro"]
    if orden in ("precio", "-precio"):
        productos.sort(key=lambda producto: producto.precio_actual, reverse=orden == "-precio")
    return render(request, "tienda/catalogo.html", {
        "productos": productos,
        "categorias": [cat for cat in Categoria.objects.all() if getattr(cat, "activo", True)],
        "f_categoria": categoria,
        "q": busqueda,
        "orden": orden,
    })


def detalle(request, slug):
    producto = get_object_or_404(Producto, slug=slug, activo=True)
    asignar_imagen_estatica([producto])
    precios = precio_vigente(producto)
    producto.precio_normal = precios["normal"]
    producto.precio_actual = precios["actual"]
    producto.ahorro_porcentaje = precios["porcentaje_ahorro"]
    relacionados = Producto.objects.filter(
        activo=True, categoria=producto.categoria
    ).exclude(pk=producto.pk)[:4]
    relacionados = list(relacionados)
    asignar_imagen_estatica(relacionados)
    for relacionado in relacionados:
        relacionados_precio = precio_vigente(relacionado)
        relacionado.precio_actual = relacionados_precio["actual"]
        relacionado.ahorro_porcentaje = relacionados_precio["porcentaje_ahorro"]
    return render(request, "tienda/detalle.html", {
        "producto": producto,
        "relacionados": relacionados,
    })


def carrito(request):
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        cesta = {}
    productos = {
        str(producto.pk): producto
        for producto in Producto.objects.filter(
            pk__in=list(cesta.keys()), activo=True
        )
    }
    filas, normalizado, total = [], {}, 0
    for pid, cantidad in cesta.items():
        producto = productos.get(str(pid))
        try:
            cantidad = int(cantidad)
        except (TypeError, ValueError):
            continue
        if not producto or producto.stock < 1 or cantidad < 1:
            continue
        cantidad = min(cantidad, producto.stock)
        precios = precio_vigente(producto)
        precio_actual = precios["actual"]
        subtotal = precio_actual * cantidad
        filas.append({
            "producto": producto,
            "cantidad": cantidad,
            "precio_actual": precio_actual,
            "precio_normal": precios["normal"],
            "ahorro_porcentaje": precios["porcentaje_ahorro"],
            "subtotal": subtotal,
        })
        normalizado[str(producto.pk)] = cantidad
        total += subtotal
    if normalizado != cesta:
        request.session["carrito"] = normalizado
    return render(request, "tienda/carrito.html", {"filas": filas, "total": total})


@require_POST
def agregar(request, slug):
    producto = get_object_or_404(Producto, slug=slug, activo=True)
    if producto.stock < 1:
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({"ok": False, "mensaje": f"{producto.nombre} no tiene existencias disponibles.", "cantidad": _conteo_carrito(request)}, status=400)
        messages.error(request, f"{producto.nombre} no tiene existencias disponibles.")
        return _redirigir_despues_de_post(request)
    try:
        cantidad = int(request.POST.get("cantidad", 1))
    except (TypeError, ValueError):
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({"ok": False, "mensaje": "Indica una cantidad válida.", "cantidad": _conteo_carrito(request)}, status=400)
        messages.error(request, "Indica una cantidad v\u00e1lida.")
        return _redirigir_despues_de_post(request)
    if cantidad < 1:
        cantidad = 1
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        cesta = {}
    pid = str(producto.pk)
    try:
        existente = int(cesta.get(pid, 0))
    except (TypeError, ValueError):
        existente = 0
    nuevo_total = max(0, existente) + cantidad
    if nuevo_total > producto.stock:
        mensaje = f"Solo hay {producto.stock} unidades disponibles de {producto.nombre}; ya tienes {max(0, existente)} en el carrito."
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({"ok": False, "mensaje": mensaje, "cantidad": _conteo_carrito(request)}, status=400)
        messages.error(request, mensaje)
        return _redirigir_despues_de_post(request)
    cesta[pid] = nuevo_total
    request.session["carrito"] = cesta
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({"ok": True, "mensaje": f"{producto.nombre} agregado al carrito.", **_resumen_carrito(request)})
    messages.success(request, f"{producto.nombre} se agreg\u00f3 al carrito.")
    return _redirigir_despues_de_post(request)


@require_POST
def quitar(request, slug):
    cesta = request.session.get("carrito", {})
    if isinstance(cesta, dict):
        cesta.pop(slug, None)
    else:
        cesta = {}
    request.session["carrito"] = cesta
    messages.info(request, "Producto quitado del carrito.")
    return redirect("tienda:carrito")


@require_POST
def actualizar(request):
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        cesta = {}
    for pid in list(cesta):
        try:
            cantidad = int(request.POST.get(pid, cesta[pid]))
        except (TypeError, ValueError):
            cantidad = 1
        producto = Producto.objects.filter(pk=pid, activo=True).first()
        if not producto or cantidad <= 0 or producto.stock <= 0:
            cesta.pop(pid, None)
        else:
            cesta[pid] = min(cantidad, producto.stock)
    request.session["carrito"] = cesta
    messages.success(request, "Carrito actualizado.")
    return redirect("tienda:carrito")
