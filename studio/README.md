# Studio dashboard

Run from the starter root:

    python studio/server.py --project-root .

Open http://127.0.0.1:8765. The app has no third-party dependencies and listens only on 127.0.0.1. Do not expose it to a network.

POST a JSON event to /api/events. See docs/studio-event.schema.json and .agents/skills/studio-reporting/SKILL.md. Media paths are repository-relative and are served only if they resolve inside the selected project root.

For a cloud worker, local HTTP is not reachable by default. Commit/export event data with the branch or add a separately designed authenticated bridge.

Example status event from PowerShell:

    $payload = @{
      type = "status"
      actor = "Gameplay worker"
      worker_id = "gameplay-01"
      role = "Gameplay"
      task = "Player movement"
      branch = "worker/player-movement"
      status = "working"
      summary = "Started movement vertical slice"
    } | ConvertTo-Json
    Invoke-RestMethod -Uri "http://127.0.0.1:8765/api/events" -Method Post -ContentType "application/json" -Body $payload

Use type feature, issue, or fix with a screenshot path when reporting changed behavior. Use type asset with an asset object containing path, status, source, and license.
