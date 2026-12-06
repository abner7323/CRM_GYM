from decimal import Decimal
from datetime import datetime, time

from django.db import connections
from django.utils import timezone

from core.models import Pedido, Producto


def panel_dashboard(request, contexto):
    """Agrega indicadores sencillos a la portada de Unfold."""
    ahora = timezone.localtime()
    inicio_mes = timezone.make_aware(datetime.combine(ahora.date().replace(day=1), time.min))
    ventas = Pedido.objects.filter(
        fecha__gte=inicio_mes,
        estado__in=("pagado", "enviado", "entregado"),
    )
    total_ventas = sum((pedido.total for pedido in ventas), Decimal("0"))
    db = connections["default"].database
    mensajes_pendientes = db.contactos.count_documents({
        "$or": [{"leido": False}, {"leido": {"$exists": False}}],
    })
    contexto["indicadores_panel"] = {
        "pedidos_pendientes": Pedido.objects.filter(estado="pendiente").count(),
        "ventas_mes": total_ventas,
        "productos_bajos": Producto.objects.filter(stock__lt=5, activo=True).count(),
        "mensajes_pendientes": mensajes_pendientes,
    }
    return contexto
