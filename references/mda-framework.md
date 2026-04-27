# MDA Framework — Reference

**Source:** Robin Hunicke, Marc LeBlanc, Robert Zubek. *MDA: A Formal Approach to Game Design and Game Research*. 2004.

## Core principle

Games have three layers, and causality runs in one direction:

**Mechanics → Dynamics → Aesthetics**

- **Mechanics** are the base components of the game: rules, every basic action a player can take, algorithms, data structures, the state machine inside the engine.
- **Dynamics** are the run-time behavior of the mechanics acting on player input and cooperating with other mechanics. These emerge — they are not directly designed.
- **Aesthetics** are the emotional responses evoked in the player. This is what "fun" actually is — a family of specific emotional experiences.

**The two perspectives:**
- Designers work top-down: they set mechanics, which produce dynamics, which produce aesthetics.
- Players experience bottom-up: they encounter aesthetics first (how the game feels), then dynamics (how it behaves), and only last, if at all, the mechanics underneath.

This asymmetry is the central insight. Designers can only directly touch mechanics, yet the only thing that matters to the player is aesthetics. Misalignment between intended aesthetic and emergent dynamics is the most common failure mode in game design.

## The 8 Aesthetics (types of fun)

Use these as precise labels instead of the vague word "fun":

1. **Sensation** — Game as sense-pleasure. Memorable audio-visual effects. Examples: rhythm games, visually-lush adventures, haptic-heavy action.
2. **Fantasy** — Game as make-believe. An imaginary world the player inhabits. Examples: most RPGs, immersive sims.
3. **Narrative** — Game as drama. A story that drives the player to keep coming back. Examples: Firewatch, Disco Elysium, Walking Dead.
4. **Challenge** — Game as obstacle course. Urge to master something. Big replayability driver. Examples: Dark Souls, Celeste, Tetris.
5. **Fellowship** — Game as social framework. A community the player is an active part of. Primarily multiplayer. Examples: MMOs, co-op shooters, social deduction games.
6. **Discovery** — Game as uncharted territory. Urge to explore. Examples: Outer Wilds, Subnautica, early Zelda.
7. **Expression** — Game as self-discovery. Player creativity. Examples: Minecraft, Animal Crossing, Dreams.
8. **Submission** — Game as pastime. Connection to the game as a whole despite constraints. Casual habitual play. Examples: solitaire, idle games, puzzle mobile games.

A ninth — **Competition** — is acknowledged in the paper but not in the main 8.

**Important:** This is a non-exhaustive list, not a complete taxonomy. Empathy, melancholy, wonder, and dread are all valid aesthetic targets that don't map cleanly onto the 8. Don't force a concept into one of them if it genuinely fits elsewhere. The framework is a vocabulary, not a cage.

## How to use this framework in a concept evaluation

### Step 1 — Identify the target aesthetic
Ask: "What aesthetic (or combination) is this game primarily targeting?"

Push back on:
- "It's just fun" — press for which type.
- Multiple equal-weight aesthetics — games that try to deliver all 8 deliver none. Most great games pick 1–2 primary aesthetics with 1–2 supporting ones.

### Step 2 — Trace mechanics to aesthetic
For the named aesthetic, ask: "Which specific mechanics in this game are designed to produce that aesthetic?"

Example: If the target is *Challenge*, you need mechanics that create meaningful difficulty gradients, feedback on mastery, and fair failure states. A Challenge-target game with forgiving auto-save and no failure cost is misaligned.

### Step 3 — Check for dynamics working against aesthetics
The hardest failure mode: mechanics that produce *emergent* dynamics that undermine the target aesthetic.

Examples:
- A game targeting *Fellowship* with a leaderboard mechanic that generates competitive dynamics players experience as hostility.
- A game targeting *Narrative* with a long grindy progression mechanic that produces dynamics of tedium, pulling players out of the story.
- A game targeting *Discovery* with quest markers that produce follow-the-waypoint dynamics, killing exploration.

### Step 4 — Diagnose vs design vs polish
- If mechanics cannot produce the target aesthetic → core design problem. Rethink mechanics or retarget aesthetic.
- If mechanics produce the aesthetic but it's not landing → often polish, feel, game juice, pacing.

## Questions to ask the user

- "Which of the 8 aesthetics is this game primarily targeting? Pick one primary and maybe one secondary."
- "If you took your intended aesthetic away, would any of the mechanics still be there for a reason? If yes, why?"
- "Describe a moment-to-moment minute of gameplay. What is the player feeling at second 15? At second 45?"
- "Is there a mechanic that might produce emergent behavior contrary to your target aesthetic?"
- "Which existing game nails the aesthetic you're targeting? What specifically does it do mechanically?"

## Known limitations of MDA

- The 8 aesthetics are useful but arbitrary and non-exhaustive.
- MDA focuses heavily on mechanics and undersells the role of narrative design, audio-visual craft, and pacing.
- Not ideal for experience-oriented games (walking simulators, art games) where mechanics are intentionally minimal.
- Alternative frameworks (DDE — Design, Dynamics, Experience) attempt to address these gaps.

Use MDA as a lens, not a doctrine.
