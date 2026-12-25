/**
 * trafico.js — Visitas de Google Analytics para el informe diario.
 *
 * Devuelve líneas de texto para Telegram. El repositorio y los registros de
 * Actions son públicos: aquí no se imprime ningún dato; si algo falla, el
 * error lleva solo el paso, el código HTTP y el motivo.
 * Solo cuenta a quien acepta las cookies.
 */

'use strict';

const crypto = require('crypto');

const b64 = x => Buffer.from(typeof x === 'string' ? x : JSON.stringify(x)).toString('base64url');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

async function pedir(paso, url, opciones) {
  const res = await fetch(url, { ...opciones, signal: AbortSignal.timeout(20000) });
  const datos = await res.json().catch(() => ({}));
  if (res.ok) return datos;
  const e = datos.error;
  const motivo = typeof e === 'string' ? e : (e?.details?.find(d => d.reason)?.reason || e?.status || 'desconocido');
  throw new Error(`${paso}: HTTP ${res.status} ${motivo}`);
}

function leerClave(texto) {
  for (const t of [texto, Buffer.from(texto, 'base64').toString('utf8')]) {
    try {
      const k = JSON.parse(t);
      if (k.client_email && k.private_key) return k;
    } catch { /* se prueba el siguiente formato */ }
  }
  throw new Error('clave: formato no reconocido');
}

async function obtenerToken(clave) {
  const ahora = Math.floor(Date.now() / 1000);
  const cuerpo = b64({ alg: 'RS256', typ: 'JWT' }) + '.' + b64({
    iss: clave.client_email,
    scope: 'https://www.googleapis.com/auth/analytics.readonly',
    aud: 'https://oauth2.googleapis.com/token',
    iat: ahora,
    exp: ahora + 600,
  });
  let firma;
  try { firma = crypto.sign('RSA-SHA256', Buffer.from(cuerpo), clave.private_key).toString('base64url'); }
  catch { throw new Error('clave: no se puede firmar con ella'); }
  const r = await pedir('acceso', 'https://oauth2.googleapis.com/token', {
    method: 'POST',
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: `${cuerpo}.${firma}` }),
  });
  return r.access_token;
}

/** @param {{name:string,url:string}[]} sites */
async function lineasTrafico(sites) {
  const { GA4_SERVICE_ACCOUNT_KEY: texto, GA4_PROPERTY_ID: id } = process.env;
  if (!texto || !id) throw new Error('faltan GA4_SERVICE_ACCOUNT_KEY o GA4_PROPERTY_ID');
  const propiedad = id.trim().replace(/^properties\//, '');
  if (!/^\d+$/.test(propiedad)) throw new Error('GA4_PROPERTY_ID no es un número');

  const token = await obtenerToken(leerClave(texto.trim()));
  const informe = cuerpo => pedir('consulta', `https://analyticsdata.googleapis.com/v1beta/properties/${propiedad}:runReport`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(cuerpo),
  });

  const hosts = sites.map(s => new URL(s.url).hostname);
  const soloWebs = { filter: { fieldName: 'hostName', inListFilter: { values: hosts.flatMap(h => [h, `www.${h}`]) } } };
  const semana = { startDate: '7daysAgo', endDate: 'yesterday' };
  const sesiones = [{ name: 'sessions' }];

  const [porWeb, paginas, canales] = await Promise.all([
    informe({
      dateRanges: [
        { ...semana, name: 'd7' },
        { startDate: '14daysAgo', endDate: '8daysAgo', name: 'previos' },
        { startDate: '28daysAgo', endDate: 'yesterday', name: 'd28' },
      ],
      dimensions: [{ name: 'hostName' }], metrics: sesiones, dimensionFilter: soloWebs,
    }),
    informe({
      dateRanges: [semana], dimensions: [{ name: 'hostName' }, { name: 'pagePath' }], metrics: [{ name: 'screenPageViews' }],
      dimensionFilter: soloWebs, orderBys: [{ metric: { metricName: 'screenPageViews' }, desc: true }], limit: 5,
    }),
    informe({
      dateRanges: [semana], dimensions: [{ name: 'sessionDefaultChannelGroup' }], metrics: sesiones,
      dimensionFilter: soloWebs, orderBys: [{ metric: { metricName: 'sessions' }, desc: true }], limit: 5,
    }),
  ]);

  const total = { d7: 0, previos: 0, d28: 0 };
  const webs = Object.fromEntries(hosts.map(h => [h, { ...total }]));
  for (const f of porWeb.rows || []) {
    const [host, periodo] = f.dimensionValues.map(d => d.value);
    const n = Number(f.metricValues[0].value);
    webs[host.replace(/^www\./, '')][periodo] += n;
    total[periodo] += n;
  }

  const lineas = [
    '👥 <b>Visitas, últimos 7 días</b> <i>(solo quien acepta cookies)</i>',
    `Total: <b>${total.d7}</b> · 7 días anteriores: ${total.previos} · últimos 28 días: ${total.d28}`,
    ...sites.map((s, i) => ({ s, v: webs[hosts[i]] })).sort((a, b) => b.v.d7 - a.v.d7)
      .map(({ s, v }) => `• ${esc(s.name)}: ${v.d7} <i>(antes ${v.previos})</i>`),
  ];
  if (canales.rows?.length) {
    lineas.push('', '<b>De dónde vienen:</b>', ...canales.rows.map(f => `• ${esc(f.dimensionValues[0].value)}: ${f.metricValues[0].value}`));
  }
  if (paginas.rows?.length) {
    lineas.push('', '<b>Páginas más vistas:</b>', ...paginas.rows.map(f =>
      `• ${esc(f.dimensionValues.map(d => d.value).join('').slice(0, 120))}: ${f.metricValues[0].value}`));
  }
  return lineas;
}

module.exports = { lineasTrafico };
