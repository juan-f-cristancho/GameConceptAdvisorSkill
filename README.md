# Game Concept Advisor

Skill para [Claude](https://claude.ai) que evalúa, valida, mejora y estresa conceptos de videojuegos usando cuatro frameworks de diseño y marketing de juegos.

## Frameworks

| Framework | Qué responde |
|---|---|
| **MDA** (Hunicke/LeBlanc/Zubek) | ¿Qué se siente al jugar esto? ¿Las mecánicas producen la estética buscada? |
| **UGI Two No's Rule** | Checklist de 6 pruebas (Market, Hook, Audience, Monetization, Team, Gut Check) para matar o aprobar un concepto antes de prototipar. |
| **Wish Fulfilment Idée Fixe** (Hedlund) | Cuestiona supuestos vagos de "el jugador querrá sentirse como X". |
| **Visual Appeal & Shareability** (Akupara Hooks-and-Anchors + Zukowski) | ¿La singularidad del juego es *visible* — capsule art, screenshots, momentos compartibles? |

Además incluye un **módulo operativo** opcional: **Steam Tag Data Analysis**, que corre un script local sobre el dataset de Steam (Kaggle) para fundamentar con datos reales la pregunta de "¿océano azul o mercado saturado?" (solo PC).

## Modos de interacción

El skill detecta el modo según el contexto del usuario, sin anunciarlo:

1. **Validación estructurada** — idea cruda o "¿vale la pena perseguir esto?"
2. **Desarrollo de concepto** — "mejora esto" / "afina esto" sobre un concepto existente
3. **Abogado del diablo** — concepto compartido sin pregunta específica
4. **Thinking partner** — preguntas abiertas de diseño
5. **Revisión de Appeal** — preguntas de marketability, capsule art, hooks, viralidad

## Estructura del repo

```
game-concept-advisor/        # Versión vigente del skill (v1.2.0)
  SKILL.md                    # Definición del skill
  references/                 # Detalle completo de cada framework + módulo
    mda-framework.md
    ugi-two-nos.md
    wish-fulfilment.md
    appeal-and-virality.md
    steam-tag-data-analysis.md
  scripts/
    aggregate_steam_tags.py    # Script stdlib-only para el módulo Steam Tag Data Analysis

SKILL.md                      # Copia anterior del skill (v1.1.0, sin el módulo Steam Tag Data Analysis)
references/                    # Copia anterior de los frameworks (sin el módulo de datos)
```

> **Nota:** el repo actualmente tiene dos copias del skill: la de la raíz (v1.1.0) y la de `game-concept-advisor/` (v1.2.0, con el módulo de análisis de datos de Steam). La carpeta `game-concept-advisor/` es la versión más reciente.

## Instalación

Copia la carpeta `game-concept-advisor/` dentro de tu directorio de skills de Claude (por ejemplo `~/.claude/skills/game-concept-advisor`) para que quede disponible como skill, siguiendo la documentación de [Claude Skills](https://docs.claude.com/claude-code).

## Uso

El skill se activa cuando compartes una idea de videojuego y pides validación, mejora, una evaluación de marketability, o feedback tipo abogado del diablo. Ejemplos de frases que lo activan: "is this game idea worth pursuing", "validate my game concept", "pivot my game", "is this marketable", "what's my hook".

## Fuera de alcance

- No genera documentos de diseño finales, pitch decks ni copy de marketing.
- No genera código, assets, prototipos ni capsule art real (excepto el script del módulo de datos, que el usuario corre localmente).
- Evalúa videojuegos específicamente; juegos de mesa o no digitales pueden compartir algunos frameworks pero tienen dinámicas de mercado distintas.
