/* Analytics con consentimiento para blog, glosario, metodología y quiénes somos.
   Comparte con las portadas la respuesta guardada en localStorage ('ck': y/n).
   Google Analytics solo se carga si se acepta, y nunca en local ni en *.pages.dev.
   Copia idéntica en apps/<site>/assets/ de las 8 webs (lo comprueba scripts/blog/validar.py). */
(function () {
  var ID = 'G-VG8GK7M31B';
  var pruebas = /^(localhost|127\.0\.0\.1)$|\.pages\.dev$/.test(location.hostname);

  function leer() { try { return localStorage.getItem('ck'); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem('ck', v); } catch (e) {} }

  function medir() {
    if (pruebas) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  }

  function preguntar() {
    var b = document.createElement('div');
    b.id = 'cb';
    b.setAttribute('role', 'region');
    b.setAttribute('aria-label', 'Aviso de cookies');
    b.style.cssText = 'position:fixed;bottom:0;left:0;right:0;z-index:9999;display:flex;flex-wrap:wrap;gap:12px 16px;align-items:center;justify-content:space-between;padding:14px 20px;background:#0e1521;border-top:1px solid #3a5275;box-shadow:0 -4px 32px rgba(0,0,0,.6);font-family:system-ui,sans-serif';
    var boton = 'padding:9px 18px;border-radius:8px;cursor:pointer;font-size:13px;font-weight:700;font-family:inherit;border:1px solid #00d4a0;';
    b.innerHTML = '<div style="flex:1;min-width:240px;font-size:13px;line-height:1.5;color:#a8c4d8">Con tu permiso usamos cookies de Google Analytics y AdSense. ' +
      '<a href="/cookies" style="color:#00e5a8">Política de cookies</a></div>' +
      '<div style="display:flex;gap:10px"><button type="button" data-ck="n" style="' + boton + 'background:transparent;color:#00d4a0">Rechazar</button>' +
      '<button type="button" data-ck="y" style="' + boton + 'background:#00d4a0;color:#0e1521">Aceptar</button></div>';
    b.addEventListener('click', function (e) {
      var v = e.target.getAttribute('data-ck');
      if (!v) return;
      guardar(v);
      b.remove();
      if (v === 'y') medir();
    });
    document.body.appendChild(b);
  }

  var ck = leer();
  if (ck === 'y') medir();
  else if (ck !== 'n') preguntar();
})();
