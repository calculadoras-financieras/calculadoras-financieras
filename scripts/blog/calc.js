// Calcula con el MISMO motor de las calculadoras. Uso (desde la raíz):
//   node scripts/blog/calc.js "irpfTrabajo({bruto:30000,ccaa:'mad'})"
//   node scripts/blog/calc.js "cuota(200000,3,360)"
// Disponibles: irpfTrabajo, cotizaciones, finiquito, pension, aplicarEscala, cuota(capital, TIN%, meses), ahorro(inicial, mensual, rent%, meses)
const fs=require('fs');
const h=fs.readFileSync('apps/calculadora-irpf/index.html','utf8').replace(/\r/g,'');
const corta=(a,b)=>h.slice(h.indexOf(a),h.indexOf(b));
eval(corta('// ── DATOS 2027','// ── HIPOTECA')+corta('function parseDate','function calcFiniquito')+corta('function pension(o)','function calcPension')
+`;const cuota=(c,tin,n)=>{const r=tin/1200;return r?c*r/(1-Math.pow(1+r,-n)):c/n};
const ahorro=(c,m,rent,n)=>{for(let i=0;i<n;i++)c=c*(1+rent/1200)+m;return c};
console.log(JSON.stringify(eval(process.argv[2]),(k,v)=>typeof v==='number'?Math.round(v*100)/100:v))`);
