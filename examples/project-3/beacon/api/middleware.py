"""HTTP middleware: error mapping, authentication, rate limiting and the access log."""
from __future__ import annotations

import logging
import time
from collections import Counter
from collections.abc import Callable, Sequence

from ..errors import BeaconError, ConfigError, NotFoundError, TransitionError
from .router import Handler, Request, Response

Middleware = Callable[[Handler], Handler]
log = logging.getLogger("beacon.api")

STATUS_FOR: tuple[tuple[type[BeaconError], int], ...] = (
    (NotFoundError, 404),
    (TransitionError, 409),
    (ConfigError, 400),
)


def status_for(exc: BeaconError) -> int:
    """Return the HTTP status for a Beacon error; anything not listed is a 500."""
    for error_type, status in STATUS_FOR:
        if isinstance(exc, error_type):
            return status
    return 500


def error_mapping() -> Middleware:
    """Turn Beacon errors raised by a handler into error responses."""

    def middleware(next_handler: Handler) -> Handler:
        def handle(request: Request) -> Response:
            try:
                return next_handler(request)
            except BeaconError as exc:
                log.info("%s %s failed: %s", request.method, request.path, exc)
                return Response.error(status_for(exc), str(exc))

        return handle

    return middleware


def require_token(tokens: frozenset[str]) -> Middleware:
    """Reject requests whose actor is not in ``tokens`` with 401."""

    def middleware(next_handler: Handler) -> Handler:
        def handle(request: Request) -> Response:
            if request.actor not in tokens:
                return Response.error(401, f"unknown actor {request.actor!r}")
            return next_handler(request)

        return handle

    return middleware


def rate_limit(limit: int) -> Middleware:
    """Allow each actor ``limit`` requests in total; further requests get 429."""
    counts: Counter[str] = Counter()

    def middleware(next_handler: Handler) -> Handler:
        def handle(request: Request) -> Response:
            counts[request.actor] += 1
            if counts[request.actor] > limit:
                return Response.error(429, "rate limit exceeded")
            return next_handler(request)

        return handle

    return middleware


def access_log(sink: list[str]) -> Middleware:
    """Append one line per request to ``sink``: method, path, status and duration."""

    def middleware(next_handler: Handler) -> Handler:
        def handle(request: Request) -> Response:
            started = time.perf_counter()
            response = next_handler(request)
            elapsed = time.perf_counter() - started
            sink.append(f"{request.method} {request.path} {response.status} {elapsed:.6f}")
            return response

        return handle

    return middleware


def wrap(handler: Handler, middlewares: Sequence[Middleware]) -> Handler:
    """Wrap ``handler`` in ``middlewares``. The first middleware is the outermost one."""
    for middleware in reversed(middlewares):
        handler = middleware(handler)
    return handler
