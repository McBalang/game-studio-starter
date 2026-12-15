---
name: studio-reporting
description: Record a worker update in the local Game Studio after a feature, issue, fix, asset change, or build result.
---

## Procedure
1. Identify the task, worker name, branch, files changed, and checks run.
2. For feature, issue, or fix events, capture a screenshot of the observed behavior and save it under docs/qa/phase-N/.
3. For asset events, record the asset path, status, source, and license in docs/assets.md.
4. If the local Studio is running, POST a JSON event to http://127.0.0.1:8765/api/events using the schema in docs/studio-event.schema.json.
5. If the Studio cannot be reached, report that the event was not sent live and include the screenshot or asset paths in the task report.
6. Finish with: Changed; Ran; Saw; Needs you.

Never invent a successful check, license, source, or screenshot.
