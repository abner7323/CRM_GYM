def carrito_context(request):
    """Expone el número de unidades de la sesión en todas las plantillas."""
    carrito = request.session.get("carrito", {})
    cantidad = 0
    if isinstance(carrito, dict):
        for valor in carrito.values():
            try:
                cantidad += max(0, int(valor))
            except (TypeError, ValueError):
                continue
    return {"carrito_cantidad": cantidad}
