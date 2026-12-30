{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const fila=(k,v)=>{const d=document.createElement('div'),a=document.createElement('dt'),b=document.createElement('dd');a.textContent=k;b.textContent=v;d.append(a,b);return d};
// Muestra: el visor cambia la paleta
addEventListener('message',e=>{if(e.source===parent&&/^p[0n]$/.test(e.data))document.documentElement.dataset.p=e.data[1]});
// Muestra: los formularios no envían nada
$$('form.muestra').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();$('.aviso').textContent='Esto es una muestra: no se envió nada.'}));
// D: el menú elegido pasa al formulario
$$('[data-menu]').forEach(a=>a.addEventListener('click',()=>{const m=$('#menu');if(m)m.value=a.dataset.menu}));
// A: riel de servicios
const riel=$('.riel');
const mover=n=>riel&&riel.scrollBy({left:n*354,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
$$('[data-ir]').forEach(b=>b.addEventListener('click',()=>mover(+b.dataset.ir)));
// B: el índice marca la sección visible
const ind=$$('.indice a');
if(ind.length){const ver=()=>{let on=ind[0];for(const a of ind)if($(a.hash).getBoundingClientRect().top<innerHeight*.4)on=a;if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)on=ind.at(-1);ind.forEach(a=>a.classList.toggle('on',a===on))};addEventListener('scroll',ver,{passive:true});ver()}
// C: portada guiada
$$('.lados button').forEach(b=>b.addEventListener('click',()=>{const s=b.dataset.l==='s';document.body.classList.toggle('salud',s);document.body.classList.toggle('cater',!s);$$('.lados button').forEach(x=>x.setAttribute('aria-pressed',x===b));$('#p-s').hidden=!s;$('#p-c').hidden=s}));
$$('.panel').forEach(p=>$$('.opc button',p).forEach(b=>b.addEventListener('click',()=>{$$('.opc button',p).forEach(x=>x.setAttribute('aria-pressed',x===b));$('h2',p).textContent=b.textContent;$('.resp p',p).textContent=b.dataset.d;const a=$('.btn',p);a.href=a.dataset.base+'#s'+b.dataset.i})));
// C: correo armado según lo marcado
const cs=$$('.cas input');
if(cs.length){
  const pre=/^#s\d$/.test(location.hash)&&$(location.hash);if(pre)pre.checked=true;
  const armar=()=>{const l=cs.filter(c=>c.checked).map(c=>'• '+c.value);const t='Buenas, necesitamos una propuesta'+(l.length?' para:\n\n'+l.join('\n'):'.')+'\n\nEmpresa:\nActividad:\nCantidad de personas:\nUbicación:';$('#texto').textContent=t;$('#enviar').href='mailto:info@garuas.com?subject='+encodeURIComponent('Solicitud de propuesta')+'&body='+encodeURIComponent(t);return t};
  cs.forEach(c=>c.addEventListener('change',armar));armar();
  $('#copiar').addEventListener('click',()=>navigator.clipboard.writeText(armar()).then(()=>$('.aviso').textContent='Texto copiado.',()=>$('.aviso').textContent='No se pudo copiar. Seleccione el texto y cópielo.'));
}
// C: solicitud del evento en vivo
const plan=$('#plan');
if(plan){
  const i={'#s1':['comida',1],'#s4':['tipo',0],'#s5':['tipo',1]}[location.hash];if(i)$('#'+i[0]+i[1]).checked=true;
  const ver=()=>{const d=new FormData(plan),f=d.get('fecha');$('#n').textContent=d.get('personas');$('#ticket').replaceChildren(fila('Evento',d.get('tipo')),fila('Comida',d.get('comida')),fila('Personas',d.get('personas')),fila('Fecha',f?f.split('-').reverse().join('/'):'Por definir'),fila('Lugar',d.get('lugar')||'Por definir'))};
  plan.addEventListener('input',ver);ver();
}
}
