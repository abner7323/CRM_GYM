from decimal import Decimal, ROUND_HALF_UP
from django.utils import timezone
from django.db.models import Q
from core.models import Promocion


def precio_vigente(producto, ahora=None):
    """Devuelve precio base y mejor promoción activa calculada en servidor."""
    ahora = ahora or timezone.now()
    promociones = Promocion.objects.filter(
        activa=True, pausada=False,
        fecha_inicio__lte=ahora, fecha_fin__gte=ahora,
    ).filter(Q(producto_id=producto.pk) | Q(categoria_id=producto.categoria))
    base = Decimal(producto.precio)
    candidatos = [base]
    for promo in promociones:
        if promo.producto_id is not None and promo.precio_oferta is not None:
            oferta = Decimal(promo.precio_oferta)
            if Decimal("0") <= oferta < base:
                candidatos.append(oferta)
        if promo.descuento_porcentaje is not None:
            porcentaje = Decimal(promo.descuento_porcentaje)
            if Decimal("0") < porcentaje <= Decimal("100"):
                candidatos.append((base * (Decimal("100") - porcentaje) / Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    actual = min(candidatos)
    ahorro = (Decimal("100") * (base - actual) / base).quantize(Decimal("1"), rounding=ROUND_HALF_UP) if base else Decimal("0")
    return {"normal": base, "actual": actual, "porcentaje_ahorro": int(ahorro)}
