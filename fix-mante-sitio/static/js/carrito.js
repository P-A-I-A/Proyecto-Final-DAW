// Carrito y utilidades

function getCsrfToken() {
  var cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    var cookies = document.cookie.split(';');
    for (var i = 0; i < cookies.length; i++) {
      var cookie = cookies[i].trim();
      if (cookie.substring(0, 10) === 'csrftoken=') {
        cookieValue = decodeURIComponent(cookie.substring(10));
        break;
      }
    }
  }
  // Fallback a formulario
  if (!cookieValue) {
    var input = document.querySelector('input[name="csrfmiddlewaretoken"]');
    if (input) {
      cookieValue = input.value;
    }
  }
  return cookieValue;
}

// Agregar al carrito
function agregarAlCarrito(productoId, nombreProducto) {
  var token = getCsrfToken();
  var url = '/tienda/carrito/agregar/' + productoId + '/';

  var data = new FormData();
  data.append('cantidad', '1');

  fetch(url, {
    method: 'POST',
    headers: {
      'X-Requested-With': 'XMLHttpRequest',
      'X-CSRFToken': token
    },
    body: data
  })
  .then(function(res) {
    if (res.ok) {
      return res.json();
    } else {
      throw new Error('Error al agregar el producto');
    }
  })
  .then(function(json) {
    if (json.ok) {
      // Actualiza contador
      var contador = document.getElementById('contador-carrito');
      if (contador) {
        contador.textContent = json.total_items;
      }
      mostrarNotificacion(nombreProducto + ' agregado al carrito', 'exito');
    }
  })
  .catch(function(err) {
    console.log('Error con AJAX, intentando submit tradicional:', err);
    // Fallback si falla AJAX
    var form = document.getElementById('form-agregar-' + productoId);
    if (form) {
      form.submit();
    } else {
      mostrarNotificacion('Error al conectar con la tienda.', 'error');
    }
  });
}

// Notificación
function mostrarNotificacion(mensaje, tipo) {
  alert(mensaje);
}

// Filtro de galería
function filtrarGaleria(categoria, boton) {
  const imagenes = document.querySelectorAll('.imagen-galeria');
  for (let i = 0; i < imagenes.length; i++) {
    const item = imagenes[i];
    const cat = item.getAttribute('data-categoria');
    if (categoria === 'todo' || cat === categoria) {
      item.style.display = '';
    } else {
      item.style.display = 'none';
    }
  }

  const botones = document.querySelectorAll('.boton-filtro');
  for (let j = 0; j < botones.length; j++) {
    botones[j].classList.remove('activo');
  }
  if (boton) boton.classList.add('activo');
}

// Lightbox
function abrirLightbox(srcImagen) {
  const lbImg = document.getElementById('lightbox-img');
  const lb = document.getElementById('lightbox');
  if (lbImg && lb) {
    lbImg.src = srcImagen;
    lb.style.display = 'flex';
  }
}

function cerrarLightbox() {
  const lb = document.getElementById('lightbox');
  if (lb) {
    lb.style.display = 'none';
  }
}
