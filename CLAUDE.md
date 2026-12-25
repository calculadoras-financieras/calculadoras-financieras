# CLAUDE.md — Instrucciones permanentes del proyecto

> Claude Code lee este archivo al inicio de cada sesión. Última revisión: 2026-12-22.

## Entorno

- PC local con **Windows 11** (desde diciembre de 2026). Terminal: PowerShell; también hay Git Bash.
- Carpeta del repo: `C:\Users\Usuario\Desktop\calculadoras-financieras`
- Herramientas: git, Node, Python, `gh`, `wrangler`.
- David habla en español: responder en español.

## Inicio de sesión

```bash
git status -sb
git fetch origin
git switch dev && git pull --ff-only
```

No usar `git reset --hard` sin revisar antes si hay cambios locales.

## Git y despliegue

- `git push origin <rama>` funciona desde este PC (la credencial va en la URL del remoto, en `.git/config`).
- Flujo: rama `claude/…` → `dev` (verificar) → `main`.
- **Nunca mergear ni pushear a `main` sin confirmación explícita de David.** Un encargo de «publicar» cuenta como confirmación para ese encargo, después de verificar `dev`.
- Push a `dev` ejecuta `deploy-dev.yml`; push a `main`, `deploy.yml`. Tardan unos minutos.
- El hub se despliega desde `_site/`, que genera `scripts/deploy/preparar-hub.sh`. Un fichero público nuevo en la raíz hay que añadirlo a ese script.
- No ejecutar `wrangler pages deploy .` desde la raíz: subiría secretos locales.

## El repositorio es PÚBLICO

Nunca versionar secretos. En la raíz hay, sin versionar, códigos de recuperación y una clave de Google: no abrirlos, copiarlos ni añadirlos a git. Antes de `git add`, revisar `git status`; evitar `git add -A` a ciegas.

## Estructura

- HTML/CSS/JS estático, tema oscuro `#1b2838`, sin build.
- Hub en la raíz + 8 calculadoras con blog en `apps/`. `apps/calculadora-financiera` es una página antigua que no se despliega.
- Hosting: Cloudflare Pages (plan gratuito).

| Web | Carpeta | Producción | Dev (`*.pages.dev`) |
|---|---|---|---|
| Hub | raíz | calculadoras-financieras.es | calculadoras-financieras-dev |
| Hipoteca | apps/simular-hipoteca | simular-hipoteca.es | simular-hipoteca-dev |
| IRPF | apps/calculadora-irpf | calculadora-irpf.es | calculadora-irpf-dev |
| Finiquito | apps/calculadora-finiquito | calculadora-finiquito.es | calculadora-finiquito-dev |
| Pensión | apps/calculadora-pension | calculadora-pension.es | calculadora-pension-dev |
| Inversión | apps/calculadora-inversion | calculadora-inversion.es | calculadora-inversion-dev |
| Ahorro | apps/calculadora-ahorro | calculadora-ahorro.es | calculadora-ahorro-dev |
| Préstamo | apps/calculadora-prestamo | calculadora-prestamo.es | calculadora-prestamo-dev |
| Salario | apps/calculadora-salario | calculadora-salario**.com** | calculadora-salario-dev |

## Publicar artículos del blog

1. Revisar los slugs que ya existen en `apps/<site>/blog/` para no repetir temas.
2. Verificar en fuentes actuales toda cifra que dependa del año (SMI, pensiones, Euríbor, BCE, IRPF…). No inventar ofertas de bancos ni datos. Si algo no está confirmado en el BOE, decirlo en el texto.
3. Escribir un fichero por web en `scripts/blog/lotes/AAAA-MM/<site>.md` (formato descrito en `scripts/blog/generar.py`).
4. Generar y validar desde la raíz:

```bash
python scripts/blog/generar.py scripts/blog/lotes/AAAA-MM AAAA-MM-DD
python scripts/blog/validar.py
```

El generador crea el HTML y actualiza `sitemap.xml` y `blog/index.html`. No sobrescribe artículos: para regenerar uno, borrar su HTML. La plantilla está en `scripts/blog/plantilla.py`.

Normas de contenido: título claro, `meta description` de 160 caracteres como máximo, introducción, 3–4 apartados con tabla o ejemplo calculado, 3 artículos relacionados, llamada a la calculadora y aviso orientativo.

Estado a 2026-12-22: 50 artículos por web (400 en total).

## Direcciones, medición y avisos

- Las direcciones públicas van **sin `.html`** (enlaces, canonical, sitemap): Cloudflare Pages redirige las que lo llevan. Los ficheros sí conservan la extensión.
- Cada web tiene su `404.html`. Sin él, Pages sirve la portada con código 200 en cualquier dirección inexistente.
- `apps/<site>/assets/medicion.js` (idéntico en las 8 webs) pone el aviso de cookies y Analytics en blog, glosario, metodología y quiénes somos. Analytics solo se carga al aceptar y nunca en `*.pages.dev`.
- `monitor-v3.yml` (caídas) y `daily-report-v2.yml` (informe diario) avisan por Telegram. El informe incluye las visitas de Analytics (`scripts/trafico.js`). Los registros de Actions son públicos: no imprimir en ellos datos de tráfico ni de ingresos.

## Artículos programados

**En pausa desde el 25/12/2026** por decisión de David, hasta tener datos de tráfico. Reactivar solo si lo pide: `gh workflow enable publicar-programados.yml`.

Cola en `scripts/blog/programados/tanda-N/<site>.md` (80 por web). `.github/workflows/publicar-programados.yml` ejecuta cada día `scripts/blog/publicar.py`: como máximo un artículo por web cada 2 días, alternando las webs; hace push a `main`, despliega y sincroniza `dev`. David autorizó esta publicación automática el 23/12/2026. La cola se agota hacia el 31/05/2027.

- Antes de tocar la cola o `apps/`, `git pull`: el workflow hace commits a diario en `main`.
- Revisar la cola: `python scripts/blog/revisar_cola.py`
- Quitar un artículo: borrar su bloque. Parar la publicación: desactivar el workflow en Actions.
- Cifras permitidas: `scripts/blog/DATOS.md`. Ejemplos: `node scripts/blog/calc.js "..."`. Fuentes: `scripts/blog/fuentes.py`.

## Pendiente

Las tareas con fecha están en `tasks.json`. Además:

- Cuando cambie la normativa (nuevo gobierno en 2027, BOE), actualizar calculadoras, `DATOS.md`, artículos publicados y cola.
- Los bloques de anuncios AdSense siguen comentados con `data-ad-slot="XXXXXXXXXX"`.
- GitHub desactiva los workflows programados tras un periodo sin actividad en el repo (monitor, informe diario, recordatorios). Se reactivan en la pestaña Actions o con `gh workflow enable`.
