# Skills instaladas

Registro de origen, versión, licencia y revisión de cada skill. Fecha de instalación y revisión: 2026-12-04.

Las skills están copiadas en `.agents/skills/` desde el commit indicado, sin modificar. `.claude/skills/` enlaza a las mismas carpetas. La instalación es solo de proyecto: no se instaló nada de forma global.

## Terceros

| Skill (nombre) | Repositorio | Commit de origen | Versión | Licencia |
|---|---|---|---|---|
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (`.claude/skills/impeccable`) | `160d91b474822861cdc0613f3d5d65738c2d97ac` | 4.13.1 (motor 0.1.35) | Apache-2.0 |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (`.claude/skills/ui-ux-pro-max`) | `6bebbb93e759b849b259e86804f1b281aacd3ddc` | sin número en la skill | MIT |
| `frontend-design` | [anthropics/skills](https://github.com/anthropics/skills) (`skills/frontend-design`) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | sin número | Apache-2.0 |
| `emil-design-eng`, `animate`, `review-animations` | [emilkowalski/skills](https://github.com/emilkowalski/skills) (`skills/`) | `f2a50de0df80919bea4a498af1c7d2b38bce5ebf` | sin número | MIT |
| `web-design-guidelines` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (`skills/web-design-guidelines`) | `5a37a6329fbad3666c3207392a6a7c0110e92efb` | 1.1.0 | MIT (según el README; el repositorio no incluye archivo de licencia) |
| `design-taste-frontend` (Taste Skill) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (`skills/taste-skill`) | `952435f63acece7d2fcb4b4d3c1786c1c43603e0` | 2.5.1 | MIT |
| `design-critique`, `distinctive-ui` | [emircanacardev/claude-design-skills](https://github.com/emircanacardev/claude-design-skills) (`skills/`) | `370e8b6e08f527b97e430256fdf0040bf3847412` | sin número | MIT |

## Propia

| Skill | Ubicación |
|---|---|
| `desruptivo-design` | `.agents/skills/desruptivo-design/` (`SKILL.md` y ocho referencias) |

## Revisión de seguridad

Revisión manual de los archivos copiados; no es una auditoría completa.

- **`impeccable`:** incluye un lanzador (`scripts/impeccable`, `scripts/impeccable.cmd`) que descarga un binario por plataforma desde las publicaciones de GitHub de `pbakaus/impeccable` y lo verifica contra `scripts/engine-checksums.txt`. El binario no está en este repositorio y no se ejecutó. El repositorio de origen configura además hooks de Claude Code (al iniciar sesión, tras cada edición y al terminar) que ejecutan ese lanzador: **no se instalaron**. Las órdenes de la skill que dependen del motor lo descargarán la primera vez que se usen; el resto funciona con las referencias en Markdown.
- **`ui-ux-pro-max`:** scripts de Python que buscan en archivos CSV locales. No se encontraron llamadas de red ni ejecución de procesos en los scripts de búsqueda. Se probó `scripts/search.py` y devuelve resultados. Requiere Python 3; la skill invoca `python`, que en algunos sistemas debe ser `python3`.
- **`web-design-guidelines`:** las reglas vienen incluidas en `references/command.md`; no se descargan de la red. La suma SHA-256 del archivo coincide con la que declara la skill.
- **`design-taste-frontend`:** pesa unos 40 MB (1,631 archivos: fotos, iconos, escenas y componentes). Dos puntos a tener presentes:
  - Su `SKILL.md` declara un hook `Stop` propio: mientras la skill está activa en una sesión de Claude Code, al terminar cada turno se ejecuta `scripts/gate.mjs` con Node (límite de 600 segundos) para comprobar la página en construcción. Viene dentro de la skill y se dejó tal cual; para desactivarlo hay que quitar el bloque `hooks:` de su `SKILL.md`.
  - Sus scripts requieren Node 22 o superior y Chrome, Edge o Chromium. Abren un navegador local sin interfaz y, según la orden, descargan de Google Fonts, jsDelivr (logotipos) y Wikimedia Commons (fotografías). Se probó que `scripts/start.mjs` arranca; no se ejecutó un flujo completo.
- **`frontend-design`, skills de Emil Kowalski, `design-critique`, `distinctive-ui`:** solo Markdown, sin scripts.
- No se ejecutó ningún instalador de terceros (`npx impeccable install`, `uipro init`, `npx skills add`, `install.sh`): las skills se copiaron desde clones revisados.

## Cómo actualizar una skill

1. Clonar el repositorio de origen y revisar los cambios desde el commit registrado (README, licencia, scripts y hooks).
2. Sustituir la carpeta en `.agents/skills/<skill>/` por la nueva versión, conservando el archivo de licencia.
3. Actualizar el commit y la versión en esta tabla.
