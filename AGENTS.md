# Instrucciones para agentes

Aplican a cualquier agente que trabaje en este repositorio (Claude Code, Codex y otros). Empieza por `README.md`.

## Diseño

Antes de cualquier cambio de interfaz:

1. Lee `DESIGN.md`. Es la fuente de verdad de la identidad visual. Lo marcado como *Pendiente* no se inventa: se pregunta.
2. Sigue la skill propia `.agents/skills/desruptivo-design/SKILL.md`. Dirige el trabajo y decide qué skill externa interviene en cada etapa.
3. Usa las skills externas como especialistas, una por etapa, y solo las que la tarea necesite:

| Etapa | Skill |
|---|---|
| Diagnóstico y arquitectura UX | `ui-ux-pro-max` |
| Dirección de arte | `design-taste-frontend` o `frontend-design` |
| Sistema de diseño | `DESIGN.md` |
| Implementación | `frontend-design` |
| Refinamiento y movimiento | `emil-design-eng`, `animate`, `review-animations` |
| Crítica | `impeccable`, `design-critique`, `distinctive-ui` |
| Control de calidad | `web-design-guidelines` y Playwright o navegador |

Si dos skills se contradicen, decide en este orden: objetivo del usuario, `DESIGN.md`, estas instrucciones, y al final la skill externa.

## Reglas

- La marca se escribe YUC'ATÅLOVE o Yucatalove. El sitio vive en `www.yucatanlove.com`.
- El diseño se edita en `src/`. `_sitio/` es generada: no se edita ni se sube.
- Cada blog conserva su dirección exacta. No cambies direcciones sin dejar una redirección.
- Sin cifras, premios ni testimonios que no estén en el sitio actual o confirmados por el equipo.
- Una interfaz no se da por aprobada sin revisarla en navegador a 390 px y a 1440 px. Lo que no se revisó se declara pendiente.
- Si una decisión cambia el sistema de diseño, actualiza `DESIGN.md` en el mismo cambio.
- No subas secretos, tokens ni archivos `.env`.
- Textos del sitio en inglés; commits y documentación en español de México.

## Skills instaladas

Viven en `.agents/skills/` (lo que lee Codex). `.claude/skills/` contiene enlaces a esas mismas carpetas para Claude Code. Son las mismas versiones que usa `mailingycl`; no edites las de terceros. Versiones, origen y licencias: `docs/skills-instaladas.md`.
