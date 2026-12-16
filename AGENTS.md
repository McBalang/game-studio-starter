# AGENTS.md — game project template

Keep this file under 16 KiB. Put repeatable procedures in .agents/skills and project facts in docs.

## Project facts
- This template starts engine-agnostic. No engine, framework, language, genre, platform, input scheme, art direction, asset pipeline, or production tool is preselected.
- Once chosen, record exact engine/framework/editor versions and repeatable setup commands in docs/project-setup.md; record game facts in docs/game-brief.md and visual direction in docs/art-direction.md before dependent work.
- Define a small vertical slice first. Do not assume 2D, 3D, realism, AI generation, or any particular asset workflow.

## How to work
- Make reversible, local, no-cost changes autonomously. For larger changes, write a short plan and proceed unless a missing decision, destructive action, paid service, restrictive license, public release, or engine/platform change blocks the work.
- Work in the active phase in docs/phases. Build a small playable vertical slice before adding content. Only the user closes a phase after playtesting.
- Keep the game runnable after each meaningful change. Keep diffs focused and document feature behavior in the relevant design note.
- Use Git branches or worktrees for parallel workers. Give each worker a bounded task, one owner per shared scene, serialized asset, project metadata file, or generated artifact, and ask workers to record branch, changed files, evidence, and blockers. Integrate and review before merging.
- Do not publish the game or builds publicly. Use a private remote for source collaboration only when configured by the user.
- Do not commit secrets, generated build output, or large unreviewed binaries.

## Engine, tools, and content
- Pin and report exact engine, framework, editor, language, and build-tool versions after selection. Do not change engine, platform, renderer, or project-wide settings without recording the reason and impact.
- Never hand-edit engine-specific binary or serialization formats unless the format is officially supported for manual editing. Use the engine, editor, or supported APIs; preserve stable IDs and metadata.
- Keep tunable gameplay values in data or configuration where practical. Use named input actions or an equivalent input abstraction, a single game-flow owner, seeded randomness for reproducible procedural behavior, and pooling where repeated runtime allocation matters.
- Use asset creation tools chosen for the project. Keep editable source files when practical, export clean game-ready files, and verify scale, format, orientation, compression, and import settings in the target engine or runtime.
- Prefer assets explicitly licensed for the intended use and distribution, such as CC0 or public domain, or assets with clear compatible terms. Never assume “free download” means free to use. Record creator, source URL, license and attribution, retrieval date, modifications, and any restrictions in docs/assets.md.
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
