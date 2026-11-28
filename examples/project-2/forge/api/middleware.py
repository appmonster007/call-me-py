"""Composable API middleware classes implementing `__call__`."""
from __future__ import annotations

from ..core.context import ExecutionContext
from ..models import PermissionPolicy
from ..services.analytics import MetricCollector
from ..storage.repository import UserRepository
from .router import HandlerFn, Request, Response


class LoggingMiddleware:
    """Records handled request summaries into an audit list."""

    def __init__(self) -> None:
        self.log: list[str] = []

    def __call__(self, req: Request, ctx: ExecutionContext, nxt: HandlerFn) -> Response:
        resp = nxt(req, ctx)
        self.log.append(f"{req.method} {req.path} -> {resp.status}")
        return resp


class TimingMiddleware:
    """Emits request latency metrics to a MetricCollector."""

    def __init__(self, metrics: MetricCollector) -> None:
        self.metrics = metrics

    def __call__(self, req: Request, ctx: ExecutionContext, nxt: HandlerFn) -> Response:
        with ctx.span("mw.timing"):
            resp = nxt(req, ctx)
        self.metrics.record("api.spans", float(len(ctx.spans)))
        return resp


class RateLimitMiddleware:
    """Enforces a per-actor request cap."""

    def __init__(self, limit: int = 50) -> None:
        self.limit = limit
        self.counts: dict[str, int] = {}

    def __call__(self, req: Request, ctx: ExecutionContext, nxt: HandlerFn) -> Response:
        seen = self.counts.get(req.actor_id, 0) + 1
        self.counts[req.actor_id] = seen
        if seen > self.limit:
            return Response(429, {"error": "rate limit exceeded", "actor": req.actor_id})
        return nxt(req, ctx)


class AuthMiddleware:
    """Loads the caller's Account and enforces required route scopes via PermissionPolicy."""

    def __init__(self, users: UserRepository, policy: PermissionPolicy, route_scopes: dict[str, str]) -> None:
        self.users = users
        self.policy = policy
        self.route_scopes = dict(route_scopes)

    def __call__(self, req: Request, ctx: ExecutionContext, nxt: HandlerFn) -> Response:
        account = self.users.get(req.actor_id)
        if account is None:
            return Response(401, {"error": "unknown actor", "actor": req.actor_id})
        ctx.set_attr("account", account)
        scope = self.route_scopes.get(req.path)
        if scope is not None and not self.policy.is_allowed(account, scope, {"path": req.path}):
            return Response(403, {"error": "forbidden", "scope": scope})
        return nxt(req, ctx)
