#!/usr/bin/env python3
"""Arma las tres opciones de la web (A, B y C). Uso: python3 opciones/armar.py
FOTOS = False deja los espacios vacíos y rotulados."""
from pathlib import Path
D = Path(__file__).parent
FOTOS = True
LOGO = '<svg class="logo" role="img" aria-label="Garúa"><use href="#garua"/></svg>'
LOGOS = (D/'logos.svg.txt').read_text()  # garua.svg limpio; los colores salen de d.css. JA va en texto hasta que haya logo elegido

DESC = {
 'fuego': 'carnes sobre la parrilla', 'carnes': 'carne asada en tajadas', 'mesa': 'mesa servida al atardecer',
 'trabajo': 'persona con casco en una planta', 'equipo': 'dos personas revisando una lista', 'bosque': 'bosque nuboso con garúa'}
SALUD = [
 ('Programas de salud ocupacional', 'Programa escrito según los riesgos reales de su operación, con responsables y fechas.'),
 ('Comisiones y departamentos', 'Conformación, capacitación y acompañamiento de la comisión o el departamento de salud ocupacional.'),
 ('Evaluación de riesgos', 'Recorrido en el sitio, identificación de peligros y medidas para controlarlos.'),
 ('Planes de emergencia', 'Plan, brigadas, rutas de evacuación y simulacros.'),
 ('Capacitaciones', 'Charlas y prácticas para su personal, según el trabajo que realiza.'),
 ('Gestión de residuos', 'Separación, manejo y disposición de residuos, incluidos los peligrosos.'),
 ('Auditorías y trámites ambientales', 'Revisión de cumplimiento, plan de acción y gestión ante las autoridades.'),
 ('Bandera Azul Ecológica', 'Acompañamiento para preparar y sostener la participación de su organización.')]
CATER = [
 ('Parrilladas', 'Res, cerdo, pollo y chorizo, asados en el lugar del evento.'),
 ('Catering general', 'Menú completo a la medida de la actividad, también cuando no lleva parrilla.'),
 ('Acompañamientos', 'Gallo pinto, plátano maduro, ensalada, tortillas y chimichurri.'),
 ('Servicio y montaje', 'Parrilla, parrillero y montaje según el espacio y la cantidad de personas.'),
 ('Eventos de empresa', 'Fin de año, celebraciones de equipo y lanzamientos.'),
 ('Celebraciones', 'Bodas, cumpleaños, aniversarios y reuniones familiares.')]
PASOS_S = [('Diagnóstico', 'Vemos dónde está su empresa hoy.'), ('Plan', 'Definimos prioridades, responsables y fechas.'), ('Seguimiento', 'Acompañamos hasta cerrar cada pendiente.')]
PASOS_C = [('Fecha y lugar', 'Nos dice cuándo, dónde y cuántas personas.'), ('Menú', 'Definimos carnes, acompañamientos y servicio.'), ('El evento', 'Llegamos, montamos, cocinamos y servimos.')]
T_S, T_C = 'Salud ocupacional y ambiente', 'Parrilladas JA'
L_S = 'Consultoría para empresas en Costa Rica: su gente segura y su operación en regla.'
L_C = 'Catering general para todo tipo de eventos, con especialidad en carnes.'
MAIL = '<a class="mail" href="mailto:info@garuas.com">info@garuas.com</a>'

def foto(n, cls='', inner='', tag='div', attrs=''):
    st = f' style="--img:url(../assets/fotos/{n}.webp)"' if FOTOS else ''
    rot = '' if FOTOS else f'<small class="rot">Foto: {DESC[n]}</small>'
    return f'<{tag} class="foto {n} {cls}"{st} {attrs}>{rot}{inner}</{tag}>'

def form(btn='Pedir cotización'):
    return f'''<form class="muestra">
<label>Nombre<input id="nombre" name="name" autocomplete="name" required></label>
<label>Correo<input id="correo" name="email" type="email" autocomplete="email" required></label>
<label>Fecha del evento<input id="fecha" name="fecha" type="date"></label>
<label>Cantidad de personas<input id="personas" name="personas" type="number" min="1" required></label>
<label class="an">Lugar<input id="lugar" name="lugar" required></label>
<label class="an">Qué tiene en mente<textarea id="detalle" name="message" rows="3"></textarea></label>
<button class="btn">{btn}</button><p class="aviso an" role="status"></p></form>'''

def marca(l, inicio):
    if l == 'c': return f'<a class="marca" href="{inicio}"><b>Parrilladas JA</b><span class="de">de {LOGO}</span></a>'
    if l == 's': return f'<a class="marca" href="{inicio}">{LOGO}<span class="de">Salud ocupacional y ambiente</span></a>'
    return f'<a class="marca" href="{inicio}">{LOGO}</a>'

def pie(op, linea):
    return f'<footer><a class="marca" href="{op}.html">{LOGO}</a><nav aria-label="Servicios de Garúa"><a href="{op}-salud.html">{T_S}</a><a href="{op}-catering.html">{T_C}</a></nav><span>Garúa SRL, Costa Rica<br>{MAIL}</span></footer>'

def pag(op, nombre, titulo, cls, cuerpo, fuentes):
    (D/f'{nombre}.html').write_text(f'''<!doctype html>
<html lang="es-CR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{titulo}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fuentes}&display=swap">
<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="{op}.css"></head>
<body class="{cls}">
{LOGOS}
{cuerpo}
<script src="base.js"></script></body></html>
''')

# ---------- A: Dos puertas ----------
F = 'family=Hanken+Grotesk:wght@400;600;700'
def cab_a(l):
    return f'<header>{marca(l,"a.html")}<nav><a href="#servicios">Servicios</a><a class="btn" href="#contacto">{"Escribir" if l=="s" else "Cotizar"}</a></nav></header>'
def riel(xs): return '<div class="riel" tabindex="0" aria-label="Servicios">' + ''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a, b in xs) + '</div>'
def pasos(xs): return '<ol class="pasos">' + ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in xs) + '</ol>'
FL = '<div class="flechas"><button type="button" data-ir="-1" aria-label="Anterior">←</button><button type="button" data-ir="1" aria-label="Siguiente">→</button></div>'

pag('a', 'a', 'Garúa SRL', 'home', f'''<header>{marca("","a.html")}{MAIL}</header>
<main><h1 class="oculto">Garúa SRL: dos servicios</h1><div class="puertas">
{foto('trabajo','p-s',f'<div><h2>{T_S}</h2><p>{L_S}</p><span class="btn">Entrar</span></div>','a','href="a-salud.html"')}
{foto('fuego','p-c',f'<div><h2>{T_C}</h2><p>{L_C}</p><span class="btn">Entrar</span></div>','a','href="a-catering.html"')}
</div><p class="nota">Una empresa costarricense con dos servicios independientes, cada uno con su equipo de trabajo y su contacto.</p></main>'''.replace('su equipo de trabajo y su contacto', 'su especialidad y su contacto'), F)
pag('a', 'a-salud', T_S+' | Garúa', 'salud', f'''{cab_a('s')}<main>
{foto('trabajo','hero p-s',f'<div><h1>{T_S}</h1><p>{L_S}</p></div>')}
<section id="servicios"><div class="fila"><h2>Qué hacemos</h2>{FL}</div>{riel(SALUD)}</section>
<section class="dos">{foto('equipo','alta')}<div><h2>Cómo trabajamos</h2>{pasos(PASOS_S)}</div></section>
{foto('bosque','ancha')}
<section id="contacto" class="campo"><h2>Escríbanos por correo</h2><p>Cuéntenos a qué se dedica su empresa, cuántas personas trabajan y qué necesita resolver.</p>{MAIL}</section>
</main>{pie('a','s')}''', F)
pag('a', 'a-catering', T_C, 'cater', f'''{cab_a('c')}<main>
{foto('fuego','hero p-c',f'<div><h1>{T_C}</h1><p>{L_C}</p></div>')}
<section id="servicios"><div class="fila"><h2>Qué servimos</h2>{FL}</div>{riel(CATER)}</section>
<section class="dos">{foto('carnes','alta')}<div><h2>Cómo se organiza</h2>{pasos(PASOS_C)}</div></section>
{foto('mesa','ancha')}
<section id="contacto" class="campo con-form"><div><h2>Cotice su evento</h2><p>Con la fecha, el lugar y la cantidad de personas podemos preparar la propuesta.</p></div>{form()}</section>
</main>{pie('a','c')}''', F)

# ---------- B: Corporativa ----------
F = 'family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Public+Sans:wght@400;600'
def cab_b(act):
    ls = [('b-salud.html', T_S, 's'), ('b-catering.html', T_C, 'c'), ('b.html#empresa', 'Empresa', ''), ('b.html#contacto', 'Contacto', '')]
    return '<header>' + marca(act if act in 'sc' else '', 'b.html') + '<nav>' + ''.join(f'<a href="{h}"{" aria-current=page" if k and k==act else ""}>{t}</a>' for h, t, k in ls) + '</nav></header>'
def acord(xs): return '<div class="acord">' + ''.join(f'<details name="s"{" open" if i==0 else ""}><summary>{a}</summary><p>{b}</p></details>' for i, (a, b) in enumerate(xs)) + '</div>'
def lista(xs): return '<ul>' + ''.join(f'<li>{a}</li>' for a, _ in xs) + '</ul>'
IDX = '<nav class="indice" aria-label="En esta página"><a href="#servicios">Servicios</a><a href="#proceso">Proceso</a><a href="#contacto">Contacto</a></nav>'

pag('b', 'b', 'Garúa SRL', 'home', f'''{cab_b('h')}<main>
<section class="apertura"><div><h1>Consultoría y catering, con el respaldo de una sola empresa</h1><p>Garúa SRL es una empresa costarricense con dos divisiones independientes: salud ocupacional y ambiente, y Parrilladas JA.</p></div>{foto('bosque')}</section>
<section class="division salud">{foto('trabajo')}<div><h2>{T_S}</h2><p>{L_S}</p>{lista(SALUD[:6])}<a class="btn" href="b-salud.html">Ver la división</a></div></section>
<section class="division cater">{foto('mesa')}<div><h2>{T_C}</h2><p>{L_C}</p>{lista(CATER)}<a class="btn" href="b-catering.html">Ver la división</a></div></section>
<section id="empresa" class="empresa"><h2>La empresa</h2><p>Las dos divisiones son parte de Garúa SRL. Cada una atiende a sus clientes por separado, con su propia especialidad.</p><dl><div><dt>Razón social</dt><dd>Garúa SRL</dd></div><div><dt>País</dt><dd>Costa Rica</dd></div><div><dt>Correo corporativo</dt><dd>{MAIL}</dd></div></dl></section>
<section id="contacto" class="destinos"><h2>Contacto</h2><a href="b-salud.html#contacto"><strong>Mi empresa necesita consultoría</strong><span>Por correo</span></a><a href="b-catering.html#contacto"><strong>Quiero cotizar un evento</strong><span>Con un formulario corto</span></a></section>
</main>{pie('b','')}''', F)
def int_b(k, t, l, f1, f2, xs, ps, cont):
    pag('b', f'b-{"salud" if k=="s" else "catering"}', t+' | Garúa SRL', 'interna '+('salud' if k=='s' else 'cater'), f'''{cab_b(k)}<main>
<section class="titular"><h1>{t}</h1><p>{l}</p></section>{foto(f1,'ancha')}
<div class="cuerpo">{IDX}<div>
<section id="servicios"><h2>Servicios</h2>{acord(xs)}</section>
<section id="proceso"><h2>Proceso</h2>{pasos(ps)}{foto(f2,'media')}</section>
<section id="contacto"><h2>Contacto</h2>{cont}</section></div></div>
</main>{pie('b',k)}''', F)
int_b('s', T_S, L_S, 'trabajo', 'equipo', SALUD, PASOS_S, f'<p>Cuéntenos a qué se dedica su empresa, cuántas personas trabajan y qué necesita resolver.</p>{MAIL}')
int_b('c', T_C, L_C, 'fuego', 'carnes', CATER, PASOS_C, form())

# ---------- C: Guiada ----------
F = 'family=Outfit:wght@400;600;700'
def cab_c(l):
    n = '' if not l else '<a href="c.html" class="cambia">Cambiar<span> de servicio</span></a>'
    return f'<header>{marca(l,"c.html")}{n or MAIL}</header>'
def panel(k, xs, dest):
    b = ''.join(f'<button type="button" data-d="{d}" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}">{a}</button>' for i, (a, d) in enumerate(xs))
    return f'<div class="panel" id="p-{k}"{"" if k=="s" else " hidden"}><div class="opc">{b}</div><div class="resp" aria-live="polite"><h2>{xs[0][0]}</h2><p>{xs[0][1]}</p><a class="btn" data-base="{dest}" href="{dest}#s0">Continuar con esto</a></div></div>'
def casillas(xs): return ''.join(f'<label class="cas"><input type="checkbox" id="s{i}" value="{a}"><span><b>{a}</b>{d}</span></label>' for i, (a, d) in enumerate(xs))
def radios(n, xs): return ''.join(f'<label class="chip"><input type="radio" name="{n}" id="{n}{i}" value="{x}"{" checked" if i==0 else ""}><span>{x}</span></label>' for i, x in enumerate(xs))

pag('c', 'c', 'Garúa SRL', 'home salud', f'''{cab_c('')}<main class="guia">
<div class="izq"><h1>¿Qué necesita?</h1><div class="lados" role="group" aria-label="Tipo de servicio"><button type="button" data-l="s" aria-pressed="true">Para mi empresa<small>{T_S}</small></button><button type="button" data-l="c" aria-pressed="false">Para mi evento<small>{T_C}, catering general y carnes</small></button></div>
{panel('s',SALUD,'c-salud.html')}{panel('c',CATER,'c-catering.html')}</div>
<div class="der">{foto('trabajo','f-s')}{foto('fuego','f-c')}</div></main>
<section class="empresa"><p>Garúa SRL es una empresa costarricense con dos servicios independientes, cada uno con su especialidad y su contacto.</p></section>{pie('c','')}''', F)
pag('c', 'c-salud', T_S+' | Garúa', 'salud', f'''{cab_c('s')}<main>
<section class="cabeza"><div><h1>{T_S}</h1><p>{L_S}</p></div>{foto('equipo')}</section>
<section class="arma"><div><h2>Marque lo que necesita</h2><div class="cass">{casillas(SALUD)}</div></div>
<aside class="hoja"><h2>Su correo</h2><p class="para">Para: {MAIL}</p><div id="texto"></div><a class="btn" id="enviar" href="mailto:info@garuas.com">Abrir en mi correo</a><button type="button" class="sec" id="copiar">Copiar el texto</button><p class="aviso" role="status"></p></aside></section>
<section class="franja"><h2>Qué pasa después</h2>{pasos(PASOS_S)}</section>{foto('bosque','ancha')}
</main>{pie('c','s')}''', F)
pag('c', 'c-catering', T_C, 'cater', f'''{cab_c('c')}<main>
<section class="cabeza"><div><h1>{T_C}</h1><p>{L_C}</p></div>{foto('carnes')}</section>
<section class="arma"><form class="muestra" id="plan"><h2>Arme su evento</h2>
<fieldset><legend>Tipo de evento</legend>{radios('tipo',['Empresa','Boda','Cumpleaños','En familia','Otro'])}</fieldset>
<fieldset><legend>Comida</legend>{radios('comida',['Parrillada','Catering general','Las dos cosas'])}</fieldset>
<label>Personas: <output id="n">50</output><input type="range" id="gente" name="personas" min="10" max="300" step="5" value="50"></label>
<div class="par"><label>Fecha<input type="date" id="fecha" name="fecha"></label><label>Lugar<input id="lugar" name="lugar" placeholder="Cantón o dirección" required></label>
<label>Nombre<input id="nombre" name="name" autocomplete="name" required></label><label>Correo<input id="correo" type="email" name="email" autocomplete="email" required></label></div></form>
<aside class="hoja"><h2>Su solicitud</h2><dl id="ticket"></dl><button class="btn" form="plan">Pedir cotización</button><p class="aviso" role="status"></p></aside></section>
<section class="franja"><h2>Qué incluye el servicio</h2><ul class="rej">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in CATER)}</ul></section>{foto('mesa','ancha')}
</main>{pie('c','c')}''', F)

# ---------- D: una principal por línea, estilo de B; la empresa es secundaria ----------
F = 'family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Public+Sans:wght@400;600'
def cab_d(l):
    a, b = ('Escribir', 'd-salud.html') if l == 's' else ('Cotizar', 'd-catering.html')
    return f'<header>{marca(l, b)}<nav><a href="#servicios">{"Servicios" if l=="s" else "Menús"}</a><a href="#proceso">Cómo trabajamos</a><a class="btn" href="#contacto">{a}</a></nav></header>'
def pie_d(l):
    otra = {'s': f'<a href="d-catering.html">{T_C}</a>', 'c': f'<a href="d-salud.html">{T_S}</a>', '': f'<a href="d-salud.html">{T_S}</a><a href="d-catering.html">{T_C}</a>'}[l]
    return f'<footer><a class="marca" href="d.html">{LOGO}</a><nav aria-label="Otras páginas">{otra}<a href="d-empresa.html">La empresa</a></nav>{MAIL}</footer>'
def principal(l, h1, sub, f1, f2, f3, oferta, extra, ps, cont):
    pag('d', 'd-salud' if l == 's' else 'd-catering', (T_S if l == 's' else T_C) + ' | Garúa', 'princ ' + ('salud' if l == 's' else 'cater'), f'''{cab_d(l)}<main>
{foto(f1,'hero',f'<div><h1>{h1}</h1><p>{sub}</p><a class="btn" href="#contacto">{"Pedir una propuesta" if l=="s" else "Cotizar mi evento"}</a></div>')}
{oferta}
{extra}
<section id="proceso" class="proc">{foto(f2)}<div><h2>Cómo trabajamos</h2>{pasos(ps)}</div></section>
{foto(f3,'ancha')}
<section id="contacto" class="cont">{cont}</section></main>{pie_d(l)}''', F)
def tarj(xs, pide):
    return '<div class="tri">' + ''.join(f'<article><p class="para">{q}</p><h3>{a}</h3><p>{b}</p><ul>' + ''.join(f'<li>{x}</li>' for x in ys) + f'</ul><a class="btn" href="{pide(a)}" data-menu="{a}">{bt}</a></article>' for a, q, b, ys, bt in xs) + '</div>'
# Recomendaciones del análisis de mercado, aprobadas por Amargo el 2026-12-30. Títulos, permisos, precios, mínimos y zona siguen sin confirmar: no ponerlos.
OFERTA_S = [
 ('Comisión al día', 'De 10 a 50 personas', 'Creamos su comisión o ponemos en orden la que ya tiene.', ['Elección y registro', 'Capacitación anual', 'Apoyo con el informe anual'], 'Escribir por esto'),
 ('Apoyo al Departamento', 'Más de 50 personas', 'Trabajamos junto a su Departamento de Salud Ocupacional.', ['Diagnóstico', 'Capacitación', 'Simulacros'], 'Escribir por esto'),
 ('Manejo de residuos', 'Empresas que generan residuos', 'Le ayudamos a preparar el programa y a que su gente lo aplique.', ['Diagnóstico', 'Programa de manejo', 'Capacitación en separación'], 'Escribir por esto')]
MENUS = [
 ('Parrillada tica', 'Familias y cumpleaños', 'La de siempre, asada en el lugar.', ['Res, pollo y chorizo', 'Tortillas y ensalada', 'Un acompañamiento'], 'Cotizar este menú'),
 ('Parrillada especial', 'Bodas y celebraciones', 'Para una ocasión con más detalle.', ['Cortes seleccionados', 'Más acompañamientos', 'Servicio de mesa'], 'Cotizar este menú'),
 ('Catering para empresas', 'Reuniones, capacitaciones y fin de año', 'Comida para su equipo, con parrilla o sin ella.', ['Coffee break', 'Almuerzo', 'Parrillada opcional'], 'Cotizar este menú')]
AVISO = '<p class="temporada">El informe anual de su comisión se presenta en enero y febrero. <a href="#contacto">Pida apoyo ahora</a></p>'  # quitar en marzo
TIPOS = f'''<section class="tipos">{foto('carnes')}<div><h2>Carnes, y también el resto del menú</h2><p>La parrilla es la especialidad. Si su evento pide otra cosa, armamos el catering completo.</p></div></section>'''
from urllib.parse import quote
correo = lambda a: 'mailto:info@garuas.com?subject=' + quote(a)
F_JA = form().replace('<label class="an">Lugar', '<label class="an">Menú<select id="menu" name="menu">' + ''.join(f'<option>{m[0]}</option>' for m in MENUS) + '<option>Otro</option></select></label><label class="an">Lugar')
principal('s', '¿Su empresa tiene 10 personas o más?', 'Debe tener una Comisión de Salud Ocupacional. Le ayudamos a crearla y a mantenerla al día.', 'trabajo', 'equipo', 'bosque',
 AVISO + '<section id="servicios"><h2>Según el tamaño de su empresa</h2>' + tarj(OFERTA_S, correo) + '<p class="norma">Las 10 personas se cuentan por centro de trabajo. Para el Departamento cuentan las personas permanentes. Decreto 45166-MTSS y Ley 8839, que contempla excepciones para residuos.</p></section>',
 '<section class="tam"><h2>También</h2><p>Evaluación de riesgos, planes de emergencia y acompañamiento en Bandera Azul Ecológica.</p></section>', PASOS_S,
 f'<h2>Escríbanos por correo</h2><div><p>Con estos tres datos podemos responderle: cuántas personas trabajan, a qué se dedica la empresa y en qué cantón está.</p>{MAIL}</div>')
principal('c', 'La parrilla va hasta su evento', 'Catering para eventos y empresas, con especialidad en carnes y parrilladas.', 'fuego', 'mesa', 'mesa',
 '<section id="servicios"><h2>Tres menús para empezar</h2>' + tarj(MENUS, lambda a: '#contacto') + '</section>', TIPOS, PASOS_C,
 f'<div><h2>Cotice su evento</h2><p>Con la fecha, el lugar y la cantidad de personas podemos preparar la propuesta.</p></div>{F_JA}')
q = D/'d-catering.html'; q.write_text(q.read_text().replace(foto('mesa', 'ancha') + '\n', ''))
pag('d', 'd', 'Garúa', 'entrada', f'''<header>{marca('','d.html')}<nav><a href="d-empresa.html">La empresa</a></nav></header><main><h1 class="oculto">Garúa</h1><div class="puertas">
{foto('trabajo','',f'<div><h2>{T_S}</h2><p>Consultoría para empresas</p></div>','a','href="d-salud.html"')}
{foto('fuego','',f'<div><h2>{T_C}</h2><p>Catering general, especialidad en carnes</p></div>','a','href="d-catering.html"')}</div></main>''', F)
pag('d', 'd-empresa', 'La empresa | Garúa', 'corp', f'''<header>{marca('','d.html')}<nav><a href="d-salud.html">{T_S}</a><a href="d-catering.html">{T_C}</a></nav></header><main><section><h1>La empresa</h1><p>Garúa SRL es la empresa costarricense detrás de dos servicios: la consultoría en salud ocupacional y ambiente, y Parrilladas JA.</p><dl><div><dt>Razón social</dt><dd>Garúa SRL</dd></div><div><dt>País</dt><dd>Costa Rica</dd></div><div><dt>Correo</dt><dd>{MAIL}</dd></div></dl></section></main>{pie_d('')}''', F)
