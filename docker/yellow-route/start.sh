#!/bin/bash
set -eu
cd /opt/molmobot
export TOKENIZERS_PARALLELISM=false
PYTHONPATH=/opt/molmobot/extras:/opt/molmobot/code /positronic/.venv/bin/python -u bot_worker.py &
bot=$!
until curl -fsS --max-time 1 http://127.0.0.1:8210 >/dev/null 2>&1; do kill -0 "$bot"; sleep 1; done
curl -fsS http://127.0.0.1:8210/park
OPENPI_DATA_HOME=/opt/positronic/openpi-data XLA_PYTHON_CLIENT_PREALLOCATE=false XLA_PYTHON_CLIENT_ALLOCATOR=platform \
    /.venv/bin/python -u /opt/molmobot/pi_worker.py &
pi=$!
until curl -fsS --max-time 1 http://127.0.0.1:8211 >/dev/null 2>&1; do kill -0 "$pi"; sleep 1; done
exec /positronic/.venv/bin/python -u yellow_server.py
