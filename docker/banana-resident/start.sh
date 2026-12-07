#!/bin/bash
set -euo pipefail
cd /opt/molmobot
export TOKENIZERS_PARALLELISM=false
wait_for_worker() {
    local port="$1" pid="$2"
    until curl -fsS --max-time 1 "http://127.0.0.1:$port" >/dev/null 2>&1; do
        kill -0 "$pid"
        sleep 1
    done
}
PYTHONPATH=/opt/molmobot/extras:/opt/molmobot/code /positronic/.venv/bin/python -u bot_worker.py &
export MOLMOBOT_WORKER_PID=$!
wait_for_worker 8210 "$MOLMOBOT_WORKER_PID"
curl -fsS http://127.0.0.1:8210/park
OPENPI_DATA_HOME=/opt/positronic/openpi-data XLA_PYTHON_CLIENT_PREALLOCATE=false XLA_PYTHON_CLIENT_ALLOCATOR=platform \
    /.venv/bin/python -u pi_worker.py &
export PI05_WORKER_PID=$!
wait_for_worker 8211 "$PI05_WORKER_PID"
exec /positronic/.venv/bin/python -u resident_server.py
