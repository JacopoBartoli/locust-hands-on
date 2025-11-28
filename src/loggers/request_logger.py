"""
CSV logger that stores full request/response data for each Locust call.
"""
from __future__ import annotations

import csv
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Any, Mapping

from locust import events

LOG_PATH = Path(os.environ.get("REQUEST_DETAILS_PATH", ""))
# Grantig thread-safety for file writes
_lock = Lock()
_header = [
    "timestamp",
    "request_type",
    "name",
    "input_text",
    "request_payload",
    "output_text",
    "status_code",
    "response_time_ms",
    "latency_ms",
]
_header_written = False


def _write_row(row: list[Any]) -> None:
    global _header_written
    with _lock:
        mode = "a"
        with LOG_PATH.open(mode, newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            if not _header_written:
                writer.writerow(_header)
                _header_written = True
            writer.writerow(row)


def _extract_input(context: Mapping[str, Any] | None) -> str:
    if not context:
        return ""
    value = context.get("input_text", "")
    return str(value) if value is not None else ""


def _extract_payload(response, context: Mapping[str, Any] | None) -> str:
    payload = None
    if context:
        payload = context.get("request_payload")

    if payload is None and response is not None:
        request_obj = getattr(response, "request", None)
        payload = getattr(request_obj, "body", None)

    if payload is None:
        return ""

    if isinstance(payload, (bytes, bytearray)):
        try:
            payload = payload.decode("utf-8")
        except Exception:
            return repr(payload)

    if isinstance(payload, str):
        return payload

    try:
        return json.dumps(payload, ensure_ascii=False)
    except TypeError:
        return str(payload)


def _extract_latency(response) -> float | str:
    elapsed = getattr(response, "elapsed", None)
    if not elapsed:
        return ""
    return round(elapsed.total_seconds() * 1000, 3)


@events.request.add_listener
def log_request(
    request_type: str,
    name: str,
    response_time: float,
    response_length: int,
    response,
    context: Mapping[str, Any] | None,
    exception: Exception | None,
    **kwargs,
):
    """Store request outcome (success or failure) into the CSV log."""
    timestamp = datetime.now(tz=timezone.utc).isoformat()
    input_text = _extract_input(context)
    payload_text = _extract_payload(response, context)
    output_text = getattr(response, "text", "")
    status_code = getattr(response, "status_code", "")
    latency = _extract_latency(response)
    if exception:
        output_text = f"ERROR: {exception}"
        status = "FAIL"
        latency = ""
    else:
        status = status_code
    _write_row(
        [
            timestamp,
            request_type,
            name,
            input_text,
            payload_text,
            output_text,
            status,
            response_time,
            latency,
        ]
    )


def _ensure_log_ready() -> None:
    """Ensure the CSV file has the expected header or rotate it."""
    global _header_written
    if not LOG_PATH.exists():
        _header_written = False
        return

    with LOG_PATH.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        try:
            existing_header = next(reader)
        except StopIteration:
            existing_header = []

    if existing_header != _header:
        backup_path = LOG_PATH.with_suffix(LOG_PATH.suffix + ".bak")
        LOG_PATH.rename(backup_path)
        _header_written = False
    else:
        _header_written = True


_ensure_log_ready()