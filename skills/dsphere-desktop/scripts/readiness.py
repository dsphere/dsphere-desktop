"""Client-side observation pacing; no transport, task planner or input authority."""
import math
import threading
import time


def wait_for_ready(observe, is_ready, *, timeout=10.0, cancel=None):
    """Return only a fresh ready result within the deadline.

    observe(remaining_seconds) must enforce that transport timeout and raise on
    fatal/refused responses. is_ready(result) belongs to the caller's task, not
    this timing policy. Neither callback may send or retry input. Wire the
    caller's cancellation/takeover event to cancel. An in-flight read remains
    the transport's responsibility; cancellation is checked again on return.
    """
    if not math.isfinite(timeout) or not 0 < timeout <= 60:
        raise ValueError('READINESS_TIMEOUT_INVALID')
    cancel = cancel if cancel is not None else threading.Event()
    deadline = time.monotonic() + timeout
    pending = 0
    while True:
        if cancel.is_set():
            raise RuntimeError('READINESS_CANCELLED')
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError('READINESS_DEADLINE')
        started = time.monotonic()
        result = observe(remaining)
        if cancel.is_set():
            raise RuntimeError('READINESS_CANCELLED')
        if time.monotonic() >= deadline:
            raise TimeoutError('READINESS_DEADLINE')
        ready = is_ready(result)
        if cancel.is_set():
            raise RuntimeError('READINESS_CANCELLED')
        if time.monotonic() >= deadline:
            raise TimeoutError('READINESS_DEADLINE')
        if ready:
            return result
        duration = time.monotonic() - started
        pending += 1
        # Keep the first retry immediate. After each two pending reads, yield
        # for one observed acquisition duration (at most 500ms). A bounded burst
        # avoids continuous polling without carrying a long backoff into readiness.
        delay = min(0.5, max(0.01, duration)) if pending % 2 == 0 else 0.0
        delay = min(delay, max(0.0, deadline - time.monotonic()))
        if cancel.wait(delay):
            raise RuntimeError('READINESS_CANCELLED')
