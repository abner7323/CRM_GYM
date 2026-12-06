document.addEventListener('DOMContentLoaded', () => {
  const permitidos = ['image/jpeg', 'image/png', 'image/webp'];
  document.querySelectorAll('input[type="file"]').forEach((input) => {
    input.accept = '.jpg,.jpeg,.png,.webp';
    const zona = document.createElement('div');
    zona.className = 'fn-drop-zone';
    zona.textContent = 'Arrastra tus imágenes aquí o selecciónalas';
    input.parentNode.insertBefore(zona, input);
    const vista = document.createElement('div');
    vista.className = 'fn-image-preview';
    input.parentNode.append(vista);

    const mostrar = (archivos) => {
      vista.replaceChildren();
      Array.from(archivos || []).forEach((archivo) => {
        if (!permitidos.includes(archivo.type) || archivo.size > 5 * 1024 * 1024) return;
        const imagen = document.createElement('img');
        imagen.alt = archivo.name;
        imagen.src = URL.createObjectURL(archivo);
        vista.append(imagen);
      });
    };
    input.addEventListener('change', () => mostrar(input.files));
    zona.addEventListener('click', () => input.click());
    zona.addEventListener('dragover', (evento) => { evento.preventDefault(); zona.classList.add('is-dragging'); });
    zona.addEventListener('dragleave', () => zona.classList.remove('is-dragging'));
    zona.addEventListener('drop', (evento) => {
      evento.preventDefault();
      zona.classList.remove('is-dragging');
      const transferencia = new DataTransfer();
      Array.from(evento.dataTransfer.files).filter((archivo) => permitidos.includes(archivo.type) && archivo.size <= 5 * 1024 * 1024).forEach((archivo) => transferencia.items.add(archivo));
      input.files = transferencia.files;
      mostrar(input.files);
    });
  });
});
