document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.message').forEach((mensaje) => {
    window.setTimeout(() => mensaje.remove(), 6000);
  });

  const boton = document.getElementById('cart-toggle');
  const mini = document.getElementById('mini-cart');
  const lista = document.getElementById('mini-cart-items');
  const badge = document.getElementById('cart-badge');
  const toast = document.getElementById('cart-toast');
  const subtotal = document.getElementById('mini-cart-subtotal');
  let temporizadorToast;

  function mostrarAviso(mensaje, error = false) {
    if (!toast) return;
    document.getElementById('cart-toast-text').textContent = mensaje;
    toast.classList.toggle('is-error', error);
    toast.hidden = false;
    window.clearTimeout(temporizadorToast);
    temporizadorToast = window.setTimeout(() => { toast.hidden = true; }, 4500);
  }

  function actualizarBadge(cantidad) {
    if (!badge) return;
    badge.textContent = String(cantidad);
    badge.classList.remove('is-bumping');
    void badge.offsetWidth;
    badge.classList.add('is-bumping');
  }

  function cargarResumen() {
    return fetch('/tienda/carrito/resumen/', { headers: { 'Accept': 'application/json' } })
      .then((respuesta) => respuesta.json())
      .then((datos) => {
        actualizarBadge(datos.cantidad);
        if (lista) lista.replaceChildren();
        if (lista && !datos.articulos.length) {
          const vacio = document.createElement('p');
          vacio.textContent = 'Tu carrito está vacío.';
          lista.append(vacio);
        }
        (datos.articulos || []).forEach((articulo) => {
          const fila = document.createElement('a');
          fila.className = 'mini-cart-item';
          fila.href = articulo.url;
          const nombre = document.createElement('span');
          nombre.textContent = `${articulo.nombre} × ${articulo.cantidad}`;
          const precio = document.createElement('strong');
          precio.textContent = `$${articulo.subtotal}`;
          if (articulo.ahorro_porcentaje) {
            const normal = document.createElement('del');
            normal.textContent = `$${articulo.precio_normal}`;
            fila.append(nombre, normal, precio);
          } else { fila.append(nombre, precio); }
          if (lista) lista.append(fila);
        });
        if (subtotal) subtotal.textContent = datos.subtotal;
        return datos;
      });
  }

  document.querySelectorAll('[data-carrito-form]').forEach((formulario) => {
    formulario.addEventListener('submit', (evento) => {
      evento.preventDefault();
      const datos = new FormData(formulario);
      fetch(formulario.action, {
        method: 'POST',
        body: datos,
        headers: { 'X-Requested-With': 'XMLHttpRequest', 'Accept': 'application/json' },
        credentials: 'same-origin',
      }).then(async (respuesta) => {
        const json = await respuesta.json();
        if (!respuesta.ok || !json.ok) throw new Error(json.mensaje || 'No se pudo agregar el producto.');
        actualizarBadge(json.cantidad);
        mostrarAviso('Producto agregado');
        return cargarResumen();
      }).catch((error) => mostrarAviso(error.message, true));
    });
  });


  const header = document.querySelector('.site-header');
  const menuBoton = document.querySelector('.menu-toggle');
  const menu = document.getElementById('main-nav');
  if (header && menuBoton && menu) {
    const cerrarMenu = () => {
      header.classList.remove('menu-open');
      menuBoton.setAttribute('aria-expanded', 'false');
      menuBoton.setAttribute('aria-label', 'Abrir menu');
    };
    menuBoton.addEventListener('click', () => {
      const abrir = menuBoton.getAttribute('aria-expanded') !== 'true';
      header.classList.toggle('menu-open', abrir);
      menuBoton.setAttribute('aria-expanded', String(abrir));
      menuBoton.setAttribute('aria-label', abrir ? 'Cerrar menu' : 'Abrir menu');
    });
    menu.querySelectorAll('a, button').forEach((enlace) => enlace.addEventListener('click', cerrarMenu));
    document.addEventListener('keydown', (evento) => {
      if (evento.key === 'Escape' && menuBoton.getAttribute('aria-expanded') === 'true') {
        cerrarMenu();
        menuBoton.focus();
      }
    });
  }
});
