# AI Game Studio starter

This is a starter kit for a lightweight Unity game built with Devin and other coding agents. It includes a short repository rule file, workflow notes, an event format, and a dependency-free local dashboard.

## Start here
1. Copy the contents into the root of a new or existing Unity repository.
2. Create the Unity project and pin its exact editor version in ProjectSettings/ProjectVersion.txt.
3. Fill out docs/game-brief.md. Choose the game idea, target platform, and control scheme before work depends on them.
4. Fill out docs/art-direction.md before final art production.
5. Start with docs/phases/01-vertical-slice.md and keep the first slice small.

Devin reads AGENTS.md. Repository skills use .agents/skills/<skill-name>/SKILL.md. Install only skills that match the current engine and task; the game-skill router in the public gamedev-skills project can help choose them.

## Run the local Studio
From this folder, run:

    python studio/server.py --project-root .

Then open http://127.0.0.1:8765. Python uses only its standard library. The dashboard stores events in studio/state.json and serves screenshot/asset previews only from the selected project root. It binds to loopback.

Workers on the same machine can POST JSON events to /api/events. A cloud Devin session cannot reach your local loopback server. For cloud work, commit or export event JSON with the branch and refresh the Studio after syncing; add a remote bridge only after selecting an authentication and hosting approach.

## Known open decisions
Game title, genre, Unity editor version, platform, art style, and whether workers run in Devin Cloud or Devin Local are not set yet. The starter does not invent them.
