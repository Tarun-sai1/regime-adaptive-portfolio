"""
Regime-Adaptive Portfolio Allocation — Flask Web App
Serves the interactive dashboard on Render.
"""

import os
from flask import Flask, jsonify, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)


@app.route('/')
def index():
    # index.html lives at the repo root, not in a templates/ folder, and is a
    # self-contained static page — serve it directly (no Jinja rendering).
    return send_from_directory(BASE_DIR, 'index.html')


@app.route('/health')
def health():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
