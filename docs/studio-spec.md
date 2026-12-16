# Local Studio

## Purpose
A small local web dashboard gives the user a studio-floor view of worker status, phase progress, recent changes, blockers, screenshots, and created or modified assets.

## First version
- Worker cards: name, role, task, branch, state, last update.
- Attention panel: errors, blockers, failed builds, and unresolved issues.
- Change feed: feature/issue/fix summary, files changed, checks, timestamp, worker, screenshot.
- Screenshot gallery: show evidence for features, bugs, and fixes.
- Asset gallery: show preview, type, source, license, status, and changed files.
- Phase panel: acceptance checklist and playtest state.

## Event behavior
A feature, issue, or fix event requires a screenshot path. Asset events require source and license/provenance. Build failures and blockers carry severity and a short explanation. The server rejects missing required fields.

## Current connection boundary
The starter Studio receives local HTTP events from processes that can reach 127.0.0.1. A cloud agent cannot reach that loopback address. Until a remote authenticated bridge is chosen, cloud workers should commit/export event data with the branch; do not claim those updates appeared live.

## Local data and media
The app stores its event history in studio/state.json. It serves only media paths inside the selected project root and binds to 127.0.0.1. Keep API keys and private credentials out of event records. The dashboard is a read-only view of project work.
