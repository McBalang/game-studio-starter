# Game Studio starter

This is an engine-agnostic starter kit for game projects built with coding agents and human direction. It includes repository rules, workflow notes, an event format, and a dependency-free local progress dashboard.

## Start here
1. Copy the contents into the root of a new or existing game repository.
2. Choose the project stack. Record versions, commands, generated-output paths, and serialization hazards in docs/project-setup.md before implementation depends on them.
3. Extend .gitignore with the official ignore rules for that stack before importing large content or building.
4. Fill out docs/game-brief.md. Choose the game idea, core player action, scope, target platform, and control scheme before work depends on them.
5. Fill out docs/art-direction.md before final art production.
6. Start with docs/phases/01-vertical-slice.md and keep the first slice small.

## Agent instructions
AGENTS.md contains the portable repository rules. Repository skills use .agents/skills/<skill-name>/SKILL.md when the agent tooling supports them; otherwise treat those files as written procedures. Add engine-specific rules or skills only after the project stack is chosen.

## Run the local Studio
From this folder, run:

    python studio/server.py --project-root .

Then open http://127.0.0.1:8765. Python uses only its standard library. The dashboard stores events in studio/state.json and serves screenshot/asset previews only from the selected project root. It binds to loopback.

Workers on the same machine can POST JSON events to /api/events. A cloud agent session cannot reach your local loopback server. For cloud work, commit or export event JSON with the branch and refresh the Studio after syncing; add a remote bridge only after selecting an authentication and hosting approach.

## Deliberately undecided
Engine or framework, game title, genre, target platform, input scheme, 2D/3D presentation, art style, audio direction, production tools, and worker hosting are not set. The starter does not invent them.
