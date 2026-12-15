# AGENTS.md — game project

Keep this file under 16 KiB. Put repeatable procedures in .agents/skills and project facts in docs.

## Project facts
- Engine: Unity. Pin the exact editor version when the project is created; read it from ProjectSettings/ProjectVersion.txt.
- Game title, genre, target platform, input scheme, and art direction: record in docs/game-brief.md before making decisions that depend on them.
- Current scope: lightweight game, mostly 3D with optional 2D elements.
- The user wants autonomous AI-assisted development, real 3D models and sprites, Blender use, free assets with clear rights or AI-generated art/audio, Git collaboration, and a local Studio dashboard.

## How to work
- Make reversible, local, no-cost changes autonomously. For larger changes, write a short plan and proceed unless a missing decision, destructive action, paid service, restrictive license, public release, or engine/platform change blocks the work.
- Work in the active phase in docs/phases. Build a small playable vertical slice before adding content. Only the user closes a phase after playtesting.
- Keep the game runnable after each meaningful change. Keep diffs focused and document feature behavior in the relevant design note.
- Use Git branches or worktrees for parallel workers. Give each worker a bounded task, one owner per shared scene or prefab, and ask workers to record branch, changed files, evidence, and blockers. Integrate and review before merging.
- Do not publish the game or builds publicly. Use a private remote for source collaboration only when configured by the user.
- Do not commit secrets, generated build output, or large unreviewed binaries.

## Unity and content
- Never hand-edit Unity scene, prefab, or .meta serialization. Use the Unity editor, editor scripts, or supported APIs; preserve GUIDs.
- Pin and report the exact Unity version. Do not change engine, platform, render pipeline, or project-wide settings without recording the reason and impact.
- Keep tunable gameplay values in data assets. Use named input actions, a single game-flow owner, seeded randomness for reproducible procedural behavior, and pooling where repeated runtime allocation matters.
- Use Blender through its UI, Python API, or background mode when available. Keep editable source files and export clean game-ready assets.
- Prefer assets explicitly licensed for commercial use, such as CC0 or public domain, or assets with clear compatible terms. Never assume “free download” means free to use. Record creator, source URL, license and attribution, retrieval date, modifications, and any restrictions in docs/assets.md.
- For AI-generated assets, record the tool/model, generation date, source prompt or brief, and the provider terms that applied. Do not start paid generation or subscriptions without approval.
- Establish docs/art-direction.md before producing final art. Keep placeholders clearly labeled.

## Evidence and Studio updates
- After each feature, issue, or fix, capture a screenshot of the changed behavior and attach it to the Studio event. If capture is impossible, state why and mark evidence as missing.
- Keep screenshots under docs/qa/phase-N/ and assets under documented project folders. Record assets and provenance in docs/assets.md.
- Use the local Studio at studio/ when it is available. Its event API accepts worker, task, status, severity, changed files, screenshot, and asset provenance. If the Studio is not running, write the same update to the task report and do not claim it was sent live.
- Report each task in this order: Changed; Ran; Saw (include screenshot paths and errors); Needs you.

## Verification
- For each meaningful change, compile/build the project, run relevant checks, launch the changed behavior, inspect the log, capture evidence, and compare against the phase checklist.
- Do not claim a human playtest or phase completion. Mark playtest as “needs playtest” until the user confirms.
- If a check cannot run because the project, editor, or platform is unavailable, say so plainly and give the user the exact check to perform.

## Durable learning
- Add only short, reusable conventions to this file. Put task status in the phase file and detailed workflows in skills.
