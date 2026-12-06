from decimal import Decimal
import logging
from bson import ObjectId
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import connections
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from core.models import Producto, Pedido, ClienteEmbebido, ItemPedidoEmbebido
from tienda.precios import precio_vigente

logger = logging.getLogger(__name__)


@login_required
def checkout(request):
    cesta = request.session.get("carrito", {})
    if not isinstance(cesta, dict):
        cesta = {}
    productos = {
        str(producto.pk): producto
        for producto in Producto.objects.filter(
            pk__in=list(cesta.keys()), activo=True
        )
    }
    lineas, cesta_actualizada = [], {}
    hubo_ajuste = False
    for pid, cantidad in cesta.items():
        producto = productos.get(str(pid))
        try:
            cantidad = int(cantidad)
        except (TypeError, ValueError):
            hubo_ajuste = True
            continue
        if not producto or cantidad < 1 or producto.stock < 1:
            hubo_ajuste = True
            continue
        if cantidad > producto.stock:
            cantidad = producto.stock
            hubo_ajuste = True
        lineas.append((producto, cantidad, precio_vigente(producto)["actual"]))
        cesta_actualizada[str(producto.pk)] = cantidad
    if cesta_actualizada != cesta:
        request.session["carrito"] = cesta_actualizada
    if hubo_ajuste:
        messages.warning(request, "Actualizamos tu carrito seg\u00fan las existencias disponibles.")
    if not lineas:
        messages.info(request, "Tu carrito esta vac\u00edo.")
        return redirect("tienda:catalogo")

    total = sum(
        (precio * cantidad for producto, cantidad, precio in lineas),
        Decimal("0"),
    )
    if request.method == "POST":
        datos = {
            campo: request.POST.get(campo, "").strip()
            for campo in ("nombre", "email", "telefono", "direccion")
        }
        if not all(datos[campo] for campo in ("nombre", "email", "direccion")):
            messages.error(request, "Indica nombre, correo y direcci\u00f3n.")
            return render(request, "pedidos/checkout.html", {
                "lineas": lineas, "total": total,
            })

        db = connections["default"].database
        reservas = []
        try:
            for producto, cantidad, precio in lineas:
                resultado = db.productos.update_one(
                    {
                        "_id": producto.pk,
                        "activo": True,
                        "stock": {"$gte": cantidad},
                    },
                    {"$inc": {"stock": -cantidad}},
                )
                if resultado.modified_count != 1:
                    raise ValueError(
                        f"No hay stock suficiente de {producto.nombre}."
                    )
                reservas.append((producto.pk, cantidad))

            cliente = ClienteEmbebido(**datos)
            items = [
                ItemPedidoEmbebido(
                    producto_id=producto.pk,
                    nombre=producto.nombre,
                    precio=precio,
                    cantidad=cantidad,
                )
                for producto, cantidad, precio in lineas
            ]
            pedido = Pedido.objects.create(
                usuario_id=(request.user.pk if request.user.is_authenticated else None),
                cliente=cliente,
                items=items,
                total=total,
                estado="pendiente",
                fecha=timezone.now(),
            )
        except Exception as exc:
            for producto_id, cantidad in reservas:
                db.productos.update_one(
                    {"_id": producto_id}, {"$inc": {"stock": cantidad}}
                )
            if isinstance(exc, ValueError):
                messages.error(request, str(exc))
            else:
                logger.exception("Error al guardar el pedido del usuario %s", request.user.pk)
                messages.error(
                    request,
                    "No pudimos registrar el pedido. Tu carrito se conservó; "
                    "intenta nuevamente o contacta al gimnasio si el problema continúa.",
                )
            return render(request, "pedidos/checkout.html", {
                "lineas": lineas, "total": total,
            })

        request.session["carrito"] = {}
        messages.success(
            request,
            "Pedido creado. El pago se habilitar\u00e1 al integrar la pasarela.",
        )
        return redirect("pedidos:pago", pedido_id=pedido.pk)

    return render(request, "pedidos/checkout.html", {
        "lineas": lineas, "total": total,
    })


@login_required
def historial(request):
    pedidos = Pedido.objects.filter(usuario_id=request.user.pk).order_by("-fecha")
    return render(request, "pedidos/historial.html", {"pedidos": pedidos})


@login_required
def pago_pendiente(request, pedido_id):
    if not ObjectId.is_valid(pedido_id):
        return redirect("pedidos:historial" if request.user.is_authenticated else "core:inicio")
    pedido = Pedido.objects.filter(pk=ObjectId(pedido_id)).first()
    if not pedido:
        return redirect("pedidos:historial" if request.user.is_authenticated else "core:inicio")
    if pedido.usuario_id != request.user.pk:
        return redirect("core:inicio")
    return render(request, "pedidos/pago_pendiente.html", {"pedido": pedido})
