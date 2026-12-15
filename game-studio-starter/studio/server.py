import argparse
import json
import mimetypes
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
from urllib.parse import unquote, urlparse

APP_DIR = Path(__file__).resolve().parent
STATE_FILE = APP_DIR / "state.json"
INDEX_FILE = APP_DIR / "index.html"
PROJECT_ROOT = Path.cwd()
STATE_LOCK = threading.Lock()
EVENT_TYPES = {"feature", "issue", "fix", "status", "asset", "build", "note"}

def read_state():
    if not STATE_FILE.exists():
        return {"project": "Unnamed Unity game", "phase": "Not started", "workers": [], "events": [], "assets": []}
    return json.loads(STATE_FILE.read_text(encoding="utf-8"))

def write_state(state):
    temp = STATE_FILE.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(STATE_FILE)

class Handler(BaseHTTPRequestHandler):
    def send_bytes(self, payload, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def send_json(self, value, status=200):
        self.send_bytes(json.dumps(value, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", status)

    def do_GET(self):
        route = urlparse(self.path).path
        if route == "/" or route == "/index.html":
            self.send_bytes(INDEX_FILE.read_bytes(), "text/html; charset=utf-8")
        elif route == "/api/state":
            self.send_json(read_state())
        elif route == "/health":
            self.send_json({"ok": True})
        elif route.startswith("/media/"):
            rel = unquote(route[len("/media/"):]).replace("\\", "/")
            target = (PROJECT_ROOT / rel).resolve()
            try:
                target.relative_to(PROJECT_ROOT)
            except ValueError:
                self.send_json({"error": "Path is outside the project root"}, 403)
                return
            if not target.is_file():
                self.send_json({"error": "Media not found"}, 404)
                return
            kind = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
            self.send_bytes(target.read_bytes(), kind)
        else:
            self.send_json({"error": "Not found"}, 404)

    def do_POST(self):
        if urlparse(self.path).path != "/api/events":
            self.send_json({"error": "Not found"}, 404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size <= 0 or size > 1_000_000:
                raise ValueError("Event body must be between 1 byte and 1 MB")
            event = json.loads(self.rfile.read(size))
            if not isinstance(event, dict):
                raise ValueError("Event must be a JSON object")
            if event.get("type") not in EVENT_TYPES:
                raise ValueError("Unknown event type")
            for key in ("actor", "summary"):
                if not isinstance(event.get(key), str) or not event[key].strip():
                    raise ValueError("Event needs a non-empty " + key)
            if event["type"] in {"feature", "issue", "fix"} and not event.get("screenshot"):
                raise ValueError("Feature, issue, and fix events require a screenshot path")
            if event["type"] == "asset":
                asset = event.get("asset", {})
                for key in ("path", "status", "source", "license"):
                    if not asset.get(key):
                        raise ValueError("Asset event needs asset." + key)
        except (ValueError, json.JSONDecodeError) as exc:
            self.send_json({"error": str(exc)}, 400)
            return

        event["timestamp"] = event.get("timestamp") or datetime.now(timezone.utc).isoformat()
        with STATE_LOCK:
            state = read_state()
            state.setdefault("events", []).insert(0, event)
            if event.get("asset"):
                state.setdefault("assets", []).insert(0, event["asset"])
            if event["type"] == "status":
                workers = state.setdefault("workers", [])
                worker_id = event.get("worker_id") or event["actor"]
                worker = next((item for item in workers if item.get("id") == worker_id), None)
                if worker is None:
                    worker = {"id": worker_id}
                    workers.append(worker)
                worker.update({
                    "name": event.get("actor"),
                    "role": event.get("role", worker.get("role", "worker")),
                    "task": event.get("task", ""),
                    "branch": event.get("branch", ""),
                    "status": event.get("status", "working"),
                    "updated": event["timestamp"]
                })
            if event.get("phase"):
                state["phase"] = event["phase"]
            if event.get("playtest"):
                state["playtest"] = event["playtest"]
            write_state(state)
        self.send_json({"ok": True, "event": event}, 201)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))

def main():
    parser = argparse.ArgumentParser(description="Local Game Studio dashboard")
    parser.add_argument("--project-root", default=".", help="Root used to serve repository media")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    global PROJECT_ROOT
    PROJECT_ROOT = Path(args.project_root).resolve()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print("Game Studio: http://127.0.0.1:%d" % args.port)
    print("Media root: %s" % PROJECT_ROOT)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Studio stopped.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()


