"""Request/Response models, middleware chain execution, and route dispatch."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from ..core.context import ExecutionContext
from ..errors import ForgeError, format_error


@dataclass
class Request:
    """Incoming API request envelope."""

    method: str
    path: str
    actor_id: str
    body: dict[str, Any] = field(default_factory=dict)
    headers: dict[str, str] = field(default_factory=dict)
    query: dict[str, str] = field(default_factory=dict)


@dataclass
class Response:
    """Outgoing API response envelope."""

    status: int
    payload: dict[str, Any]
    headers: dict[str, str] = field(default_factory=dict)

    def ok(self) -> bool:
        return 200 <= self.status < 300


HandlerFn = Callable[[Request, ExecutionContext], Response]
MiddlewareFn = Callable[[Request, ExecutionContext, HandlerFn], Response]


class Router:
    """Maps (method, path) routes to handlers wrapped in a middleware stack."""

    def __init__(self) -> None:
        self._routes: dict[tuple[str, str], HandlerFn] = {}
        self._middleware: list[MiddlewareFn] = []

    def use(self, middleware: MiddlewareFn) -> None:
        self._middleware.append(middleware)

    def add_route(self, method: str, path: str, handler: HandlerFn) -> None:
        self._routes[(method.upper(), path)] = handler

    def route(self, method: str, path: str) -> Callable[[HandlerFn], HandlerFn]:
        def decorator(fn: HandlerFn) -> HandlerFn:
            self.add_route(method, path, fn)
            return fn

        return decorator

    def _invoke(self, req: Request, ctx: ExecutionContext) -> Response:
        handler = self._routes.get((req.method.upper(), req.path))
        if handler is None:
            return Response(404, {"error": "route not found", "path": req.path})
        try:
            with ctx.span(f"route:{req.method}:{req.path}"):
                return handler(req, ctx)
        except ForgeError as exc:
            return Response(400, {"error": format_error(exc)})

    def handle(self, req: Request) -> Response:
        ctx = ExecutionContext(request_id=f"req:{req.method}:{req.path}", actor_id=req.actor_id)
        chain: HandlerFn = self._invoke
        for mw in reversed(self._middleware):
            nxt = chain

            def layer(r: Request, c: ExecutionContext, m: MiddlewareFn = mw, n: HandlerFn = nxt) -> Response:
                return m(r, c, n)

            chain = layer
        return chain(req, ctx)
