"""Send synchronized inference calls over separate WebSocket sessions to one policy replica."""

import argparse
import json
import math
import os
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path
from threading import Barrier
from urllib.parse import urlsplit

from check_policy_replicas import observation
from positronic.offboard.client import InferenceSession
from positronic_model_server import protocol
from positronic_wire.websocket import WebsocketClientConnection
from websockets.sync.client import connect

PROMPTS = Path(__file__).resolve().parents[1] / "docker/flux-fp8r/prompts.json"
BUDGET = 15.0


def emit(record):
    print(json.dumps(record, ensure_ascii=False), flush=True)


def run(args, prompts, membership, headers):
    origin = time.monotonic()
    failed = False
    def close(session, index):
        nonlocal failed
        try:
            session.close()
        except Exception as error:
            failed = True
            emit({"phase": "close", "session": index, "error": type(error).__name__})

    with ExitStack() as stack, ThreadPoolExecutor(max_workers=args.sessions) as workers:
        sessions = []
        session_ids = set()
        for index in range(args.sessions):
            try:
                socket = stack.enter_context(connect(args.endpoint + "/api/v1/session", additional_headers=headers, proxy=None))
                session = InferenceSession(WebsocketClientConnection(socket), infer_timeout=args.timeout,
                                           ready_by=time.monotonic() + args.timeout)
            except Exception as error:
                emit({"phase": "open", "session": index, "error": type(error).__name__})
                return False
            stack.callback(close, session, index)
            if session.session_id is not None:
                if session.session_id in session_ids:
                    emit({"phase": "open", "session": index, "error": "DuplicateSessionId"})
                    return False
                session_ids.add(session.session_id)
            sessions.append(session)
        for step in range(args.steps):
            barrier = Barrier(args.sessions)
            observations = [observation(i, step, prompt) for i, prompt in enumerate(prompts)]

            def infer(index):
                session = sessions[index]
                barrier.wait()
                started = time.monotonic()
                row = {"phase": "infer", "step": step, "session": index, "sessions": args.sessions,
                       "prompt": prompts[index], "prompt_list": membership, "start_s": started - origin}
                try:
                    actions = session.infer(observations[index])
                    row["actions"] = len(actions) if isinstance(actions, list) else 0
                    if not row["actions"]:
                        row["error"] = "EmptyActionChunk"
                except Exception as error:
                    row["error"] = type(error).__name__
                ended = time.monotonic()
                row.update(end_s=ended - origin, client_seconds=ended - started,
                           over_15s=ended - started > BUDGET,
                           send_ms=session.wire_timing.get("send_ms"), recv_ms=session.wire_timing.get("recv_ms"),
                           server_queue_ms=session.served_timing.get(protocol.TIMING_QUEUED),
                           server_infer_ms=session.served_timing.get(protocol.TIMING_INFER),
                           server_received_ns=session.served_timing.get(protocol.TIMING_RECEIVED_NS),
                           server_sent_ns=session.served_timing.get(protocol.TIMING_SENT_NS))
                return row

            session_error = False
            for record in workers.map(infer, range(args.sessions)):
                emit(record)
                session_error |= "error" in record
                failed |= session_error or record["over_15s"]
            if session_error:
                break
    return not failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("endpoint", help="ws://HOST:PORT or wss://HOST (one replica)")
    parser.add_argument("--token-env", help="name of an environment variable containing the endpoint bearer token")
    parser.add_argument("--sessions", type=int, required=True, choices=(1, 4, 12))
    parser.add_argument("--steps", type=int, default=2)
    parser.add_argument("--timeout", type=float, default=30, help="response timeout in seconds, greater than 15")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--listed-prompt", action="append", help="exact prompt present in the prewarm manifest")
    group.add_argument("--unlisted-prompt", action="append", help="exact prompt absent from the prewarm manifest")
    args = parser.parse_args()
    if args.steps < 1 or not math.isfinite(args.timeout) or args.timeout <= BUDGET:
        parser.error("--steps must be positive and --timeout must be finite and greater than 15")
    url = urlsplit(args.endpoint)
    if url.scheme not in {"ws", "wss"} or not url.hostname or url.username is not None or url.query or url.fragment:
        parser.error("provide a ws:// or wss:// endpoint without embedded credentials, query or fragment")
    headers = {}
    if args.token_env:
        token = os.environ.get(args.token_env)
        if not token:
            parser.error("the specified token environment variable is empty")
        headers[protocol.AUTH_HEADER] = protocol.bearer(token)
    args.endpoint = args.endpoint.rstrip("/")
    prompts = args.listed_prompt or args.unlisted_prompt
    if len(prompts) not in (1, args.sessions) or any(not p.strip() for p in prompts):
        parser.error("provide one nonempty prompt for all sessions or one prompt per session")
    manifest = set(json.loads(PROMPTS.read_text()))
    listed = args.listed_prompt is not None
    if any((prompt in manifest) != listed for prompt in prompts):
        parser.error("prompt membership does not match the selected prewarm list option")
    if len(prompts) == 1:
        prompts = prompts * args.sessions
    return run(args, prompts, "listed" if listed else "unlisted", headers)


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
