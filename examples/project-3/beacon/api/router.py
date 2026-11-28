"""A small HTTP-style router: method and path templates whose ``{name}`` parts become parameters."""
from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from typing import Any

_PARAM = re.compile(r"\{(\w+)\}")


@dataclass(frozen=True)
class Request:
    """An incoming request. ``params`` is filled in by the router from the path template."""

    method: str
    path: str
    actor: str = "anonymous"
    query: dict[str, str] = field(default_factory=dict)
    body: Any = None
    params: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Response:
    """A response: an HTTP-style status code and a JSON-like payload."""

    status: int
    payload: Any

    @classmethod
    def ok(cls, payload: Any) -> Response:
        """Return a 200 response."""
        return cls(200, payload)

    @classmethod
    def created(cls, payload: Any) -> Response:
        """Return a 201 response."""
        return cls(201, payload)

    @classmethod
    def error(cls, status: int, message: str) -> Response:
        """Return an error response with ``{"error": message}`` as payload."""
        return cls(status, {"error": message})


Handler = Callable[[Request], Response]


def compile_template(template: str) -> re.Pattern[str]:
    """Turn ``/devices/{device_id}`` into a regular expression with one named group per parameter."""
    trimmed = template.rstrip("/") or "/"
    return re.compile(_PARAM.sub(lambda m: f"(?P<{m.group(1)}>[^/]+)", trimmed))


class Router:
    """Dispatch a request to the first route whose method and path template both match."""

    def __init__(self) -> None:
        self._routes: list[tuple[str, re.Pattern[str], Handler]] = []

    def route(self, method: str, template: str) -> Callable[[Handler], Handler]:
        """Return a decorator that registers a handler for ``method`` requests matching ``template``."""
        regex = compile_template(template)

        def decorator(handler: Handler) -> Handler:
            self._routes.append((method.upper(), regex, handler))
            return handler

        return decorator

    def handle(self, request: Request) -> Response:
        """Run the matching handler. A path with no route gives 404; a path with the wrong method gives 405."""
        path = request.path.rstrip("/") or "/"
        path_matched = False
        for method, regex, handler in self._routes:
            match = regex.fullmatch(path)
            if match is None:
                continue
            path_matched = True
            if method == request.method.upper():
                return handler(replace(request, params=match.groupdict()))
        status = 405 if path_matched else 404
        return Response.error(status, f"no route for {request.method} {request.path}")

    def routes(self) -> list[str]:
        """Return the registered routes as ``METHOD pattern`` strings, in registration order."""
        return [f"{method} {regex.pattern}" for method, regex, _ in self._routes]
