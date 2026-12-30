"""
Gunicorn configuration for Render.

Gunicorn auto-loads this file when it finds `gunicorn.conf.py` in the working
directory, so the start command stays simply: `gunicorn app:app`.

Render injects the port via the PORT env var (default 10000). The app MUST bind
to 0.0.0.0 — Render's port scanner runs in a separate network namespace and
never detects a process bound only to localhost.
"""
import os

bind = f"0.0.0.0:{os.environ.get('PORT', '10000')}"
workers = int(os.environ.get("WEB_CONCURRENCY", "1"))
timeout = 120
