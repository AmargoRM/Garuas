// El menú elegido en JA Parrilladas pasa al formulario
document.querySelectorAll('[data-menu]').forEach(a=>a.addEventListener('click',()=>{document.getElementById('menu').value=a.dataset.menu}));
