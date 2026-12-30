// NÚMERO DE WHATSAPP DE TODO EL SITIO: se cambia solo acá (506 y el número, sin espacios)
const WHATSAPP='50686842522';
const enlaceWa=texto=>'https://wa.me/'+WHATSAPP+(texto?'?text='+encodeURIComponent(texto):'');
document.querySelectorAll('[data-wa]').forEach(a=>{a.href=enlaceWa();a.target='_blank';a.rel='noopener'});

// REDES DE JA PARRILLADAS: pegar la dirección entre las comillas. Vacía, el ícono lleva al aviso "en construcción"
const REDES={instagram:'https://www.instagram.com/japarrilladas/',facebook:''};
document.querySelectorAll('[data-red]').forEach(a=>{
  const url=REDES[a.dataset.red];
  if(!url) return;
  a.href=url;a.target='_blank';a.rel='noopener';a.querySelector('small')?.remove();
});

// El menú o servicio elegido pasa al formulario
document.querySelectorAll('[data-menu]').forEach(a=>a.addEventListener('click',()=>{document.getElementById('menu').value=a.dataset.menu}));

// Sin este archivo el formulario de JA queda bloqueado y muestra el correo
document.querySelector('.sin-js')?.remove();
document.querySelector('#whatsapp .btn')?.removeAttribute('disabled');

// Formulario de JA Parrilladas: abre WhatsApp con los datos escritos
document.getElementById('whatsapp')?.addEventListener('submit',e=>{
  e.preventDefault();
  const lineas=['Hola, quiero cotizar un evento con JA Parrilladas.',''];
  for(const [campo,valor] of new FormData(e.target)){
    const v=valor.trim();
    if(v) lineas.push(campo+': '+(campo==='Fecha'?v.split('-').reverse().join('/'):v));
  }
  const url=enlaceWa(lineas.join('\n'));
  if(!window.open(url,'_blank')) location.href=url;
});
