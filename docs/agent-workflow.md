# Worker and Git workflow

## Work lanes
- Coordinator: owns the phase plan, assigns bounded work, integrates branches, and keeps the game buildable.
- Gameplay worker: one named system or mechanic at a time.
- Art worker: one asset family at a time; editable source files and export settings are part of delivery.
- Audio worker: one music or sound set at a time, with source and generation provenance.
- QA worker: runs the phase checklist and captures screenshots or logs.

These are roles, not required separate model instances. Spawn parallel workers only when tasks touch separate files or assets.

## Git
- Keep the default branch playable.
- Give each parallel task its own branch or worktree and a clear file/scene ownership boundary.
- Avoid concurrent edits to the same scene, serialized asset, project metadata file, or generated artifact. Use the engine or editor's supported tooling and integrate serialized assets one lane at a time.
- Review diffs, run the project checks, and capture evidence before merging. Keep binary assets and screenshots small; use Git LFS only if it is configured.
- Use a private remote for collaboration if needed. Do not publish game builds or make the repository public.

## Worker update
Every worker reports:
- task and branch
- changed files and assets
- checks run and results
- screenshot path for each feature, issue, or fix
- blocker, if any
