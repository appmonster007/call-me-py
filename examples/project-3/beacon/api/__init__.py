"""HTTP-style API: the router, its middleware, and the endpoint handlers."""
from __future__ import annotations

from .handlers import install_routes
from .middleware import access_log, error_mapping, rate_limit, require_token, wrap
from .router import Handler, Request, Response, Router

__all__ = [
    "Handler",
    "Request",
    "Response",
    "Router",
    "access_log",
    "error_mapping",
    "install_routes",
    "rate_limit",
    "require_token",
    "wrap",
]
