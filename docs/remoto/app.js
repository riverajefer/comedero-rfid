// Página remota del comedero. Habla con la placa a través de un servidor MQTT, siempre cifrado (wss).
// Aquí no hay ninguna clave: cada quien escribe la suya y se guarda solo en su navegador.
'use strict';
// Servidor y usuario fijos, para entrar solo con la clave. Con '' la página los pregunta.
// Este archivo es público: NUNCA pongas aquí la clave.
const SERVIDOR = 'b691f621.aka.us-east-1.emqxsl.com';
const USUARIO = 'celular';

const $ = id => document.getElementById(id);
const MAX = 12, GUARDADO = 'comedero-nube';
const ESPERA_RECIBIDA = 25000, ESPERA_LISTA = 100000;   // la ración más larga posible gira unos 75 s

let cliente = null, enLinea = false, hayServidor = false;
let estado = null, sinGuardar = false, ocupado = false;
let pendiente = null;                                   // la orden que espera respuesta de la placa

const avisar = (t, mal) => { $('aviso').textContent = t; $('aviso').className = mal ? 'mal' : ''; };
const avisarEntrada = (t, mal) => { $('avisoEntrada').textContent = t; $('avisoEntrada').className = mal ? 'mal' : ''; };

// ---------- Pintar ----------
const revisarHoras = () => {
  const n = $('horas').children.length;
  $('vacio').hidden = n > 0;
  $('agregar').disabled = n >= MAX;
};
const cambiado = () => { sinGuardar = true; avisar('Cambios sin guardar.'); };
const agregarHora = v => {
  const d = document.createElement('div'); d.className = 'fila';
  const i = document.createElement('input'); i.type = 'time'; i.required = true; i.value = v;
  i.setAttribute('aria-label', 'Hora de la ración');
  const b = document.createElement('button'); b.type = 'button'; b.className = 'quitar'; b.textContent = 'Quitar';
  b.onclick = () => { d.remove(); revisarHoras(); cambiado(); };
  d.append(i, b); $('horas').append(d); revisarHoras();
  return i;
};
const pintarBotones = () => {
  const listo = hayServidor && enLinea && estado && !ocupado;
  $('guardar').disabled = $('dispensar').disabled = !listo;
};
const pintarConexion = () => {
  $('conexion').textContent = !hayServidor ? 'conectando…' : enLinea ? 'en línea' : 'sin conexión';
  const apagado = hayServidor && !enLinea;
  $('alerta').textContent = apagado
    ? 'El comedero no está conectado a internet. ' + (estado ? 'Lo que ves es lo último que informó; si tiene corriente, el horario sigue funcionando.' : 'Revisa que tenga corriente y Wi-Fi.')
    : (estado && estado.alerta) || '';
  $('alerta').hidden = !$('alerta').textContent;
  pintarBotones();
};
const pintarEstado = () => {
  $('hora').textContent = estado.hora;
  $('proxima').textContent = estado.proxima;
  $('ultima').textContent = estado.ultima;
  if (!sinGuardar && !ocupado) {                         // no pisa lo que se está escribiendo
    for (const k of ['adelante', 'atras', 'rpm']) $(k).value = estado[k];
    const nuevas = estado.horas.join(), actuales = [...document.querySelectorAll('#horas input')].map(i => i.value).join();
    if (nuevas !== actuales || !nuevas) { $('horas').textContent = ''; estado.horas.forEach(agregarHora); revisarHoras(); }
  }
  pintarConexion();
};

// ---------- Órdenes ----------
// QoS 0 y sin guardar: si la placa no está, la orden se pierde. Así nunca se sirve comida horas después.
const ordenar = (accion, datos = {}, alRecibir = () => {}) => new Promise((bien, mal) => {
  const id = Array.from(crypto.getRandomValues(new Uint8Array(6)), b => b.toString(16).padStart(2, '0')).join('');
  const terminar = (f, v) => { clearTimeout(pendiente.reloj); pendiente = null; f(v); };
  const esperar = ms => setTimeout(() => terminar(mal, new Error('sin respuesta')), ms);
  pendiente = {
    id, reloj: esperar(ESPERA_RECIBIDA),
    llego: r => {
      if (r.fase === 'recibida') { clearTimeout(pendiente.reloj); pendiente.reloj = esperar(ESPERA_LISTA); alRecibir(); }
      else if (r.fase === 'lista') terminar(bien);
      else terminar(mal, Object.assign(new Error(r.texto), { deLaPlaca: true }));
    }
  };
  const texto = Object.entries({ id, accion, ...datos }).map(([k, v]) => k + '=' + v).join('&');
  cliente.publish('comedero/orden', texto, { qos: 0, retain: false });
});
const conOcupado = async f => {
  ocupado = true; pintarBotones();
  try { await f(); } finally { ocupado = false; if (estado) pintarEstado(); }
};

$('f').oninput = cambiado;
$('agregar').onclick = () => { agregarHora('').focus(); cambiado(); };
$('f').onsubmit = ev => {
  ev.preventDefault();
  if ($('guardar').disabled) return;
  const horas = [...document.querySelectorAll('#horas input')].map(i => i.value).join(',');
  const datos = { adelante: $('adelante').value, atras: $('atras').value, rpm: $('rpm').value, horas };
  sinGuardar = false;                                    // si se edita algo mientras tanto, vuelve a true
  avisar('Guardando…');
  conOcupado(async () => {
    try {
      await ordenar('guardar', datos);
      estado = { ...estado, adelante: +datos.adelante, atras: +datos.atras, rpm: +datos.rpm, horas: [...new Set(horas ? horas.split(',') : [])].sort() };
      if (!sinGuardar) avisar('Guardado.');
    } catch (x) {
      sinGuardar = true;
      avisar(x.deLaPlaca ? x.message : 'El comedero no confirmó el cambio. Inténtalo de nuevo.', true);
    }
  });
};
$('dispensar').onclick = () => {
  if (!confirm('¿Servir una ración ahora?')) return;
  const b = $('dispensar'), decir = t => { $('avisoDispensar').textContent = t; };
  decir('Enviando…');
  conOcupado(async () => {
    try {
      await ordenar('dispensar', {}, () => { b.textContent = 'Dispensando…'; decir(''); });
      decir('Listo, ración servida.');
    } catch (x) {
      decir(x.deLaPlaca ? x.message : 'El comedero no confirmó. Mira «Última ración» antes de repetir.');
    }
    b.textContent = 'Dispensar ahora';
  });
};

// ---------- Conexión ----------
const mostrar = panel => { $('panel').hidden = !panel; $('entrada').hidden = panel; };
const desconectar = () => {
  if (cliente) cliente.end(true);
  if (pendiente) pendiente.llego({ fase: 'error', texto: 'Se cerró la conexión.' });
  cliente = null; enLinea = hayServidor = sinGuardar = false; estado = null;
};
const limpiarServidor = s => s.trim().toLowerCase().replace(/^\w+:\/\//, '').replace(/[:/].*$/, '');

const conectar = (d, recordar) => {
  desconectar();
  const c = cliente = mqtt.connect(`wss://${d.servidor}:8084/mqtt`, {
    username: d.usuario, password: d.clave, clean: true, keepalive: 30,
    reconnectPeriod: 4000, connectTimeout: 10000, queueQoSZero: false, resubscribe: false
  });
  let entro = false;
  const rechazar = t => { desconectar(); $('entrar').disabled = false; mostrar(false); avisarEntrada(t, true); };
  c.on('connect', () => {
    if (c !== cliente) return;
    entro = true; hayServidor = true;
    if (recordar) try { localStorage.setItem(GUARDADO, JSON.stringify(d)); } catch {}
    $('entrar').disabled = false; $('clave').value = ''; avisarEntrada('');
    mostrar(true); pintarConexion();
    c.subscribe(['comedero/estado', 'comedero/conexion', 'comedero/respuesta'], { qos: 1 }, err => {
      if (err && c === cliente && hayServidor) rechazar('El servidor no deja leer los datos del comedero. Revisa los permisos del usuario.');
    });
  });
  c.on('message', (tema, dato) => {
    if (c !== cliente) return;
    const t = dato.toString();
    if (tema === 'comedero/conexion') { enLinea = t === '1'; return pintarConexion(); }
    let m;
    try { m = JSON.parse(t); } catch { return; }
    if (tema === 'comedero/estado') { estado = m; pintarEstado(); }
    else if (tema === 'comedero/respuesta' && pendiente && m.id === pendiente.id) pendiente.llego(m);
  });
  c.on('close', () => {
    if (c !== cliente) return;
    hayServidor = enLinea = false;
    if (entro) pintarConexion();
    else if ($('panel').hidden) rechazar('No se pudo conectar. Revisa el servidor y que tengas internet.');
  });
  c.on('error', e => {
    if (c === cliente && [4, 5, 134, 135].includes(e.code)) rechazar('Usuario o clave incorrectos.');
  });
};

const poner = (id, fijo, guardado) => {
  $(id).value = guardado || fijo;
  $(id).parentElement.hidden = !!fijo;
};
$('otro').onclick = () => {
  $('servidor').parentElement.hidden = $('usuario').parentElement.hidden = false;
  $('otro').hidden = true; $('usuario').focus();
};
$('entrada').onsubmit = ev => {
  ev.preventDefault();
  const d = { servidor: limpiarServidor($('servidor').value), usuario: $('usuario').value.trim(), clave: $('clave').value };
  if (!/^[a-z0-9.-]+\.emqxsl\.com$/.test(d.servidor)) return avisarEntrada('El servidor debe terminar en .emqxsl.com', true);
  $('entrar').disabled = true; avisarEntrada('Conectando…');
  conectar(d, $('recordar').checked);
};
$('salir').onclick = () => {
  try { localStorage.removeItem(GUARDADO); } catch {}
  desconectar(); $('avisoDispensar').textContent = ''; avisar(''); mostrar(false);
};

let guardado = null;
try { guardado = JSON.parse(localStorage.getItem(GUARDADO)); } catch {}
poner('servidor', SERVIDOR, guardado && guardado.servidor);
poner('usuario', USUARIO, guardado && guardado.usuario);
$('otro').hidden = !SERVIDOR && !USUARIO;
if (guardado) {
  mostrar(true); pintarConexion();
  conectar({ servidor: $('servidor').value, usuario: $('usuario').value, clave: guardado.clave }, true);
} else mostrar(false);
