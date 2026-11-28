"""Application configuration, environment presets, and option builders."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RetryConfig:
    """Retry policy settings for services and pipeline stages."""

    max_attempts: int = 3
    base_delay_ms: int = 25
    backoff_factor: float = 2.0

    def delay_for(self, attempt: int) -> float:
        return self.base_delay_ms * (self.backoff_factor ** max(0, attempt - 1))


@dataclass
class CacheConfig:
    """Cache sizing and eviction settings."""

    capacity: int = 64
    ttl_seconds: int = 300
    enable_secondary: bool = True


@dataclass
class Environment:
    """Named runtime environment with feature toggles."""

    name: str
    debug: bool = False
    region: str = "eu-west"
    tax_rate: float = 0.20
    features: dict[str, bool] = field(default_factory=dict)

    def enabled(self, flag: str) -> bool:
        return bool(self.features.get(flag, False))

    def with_feature(self, flag: str, value: bool = True) -> Environment:
        merged = dict(self.features)
        merged[flag] = value
        return Environment(
            name=self.name,
            debug=self.debug,
            region=self.region,
            tax_rate=self.tax_rate,
            features=merged,
        )


@dataclass
class Config:
    """Top-level configuration container passed across Forge subsystems."""

    env: Environment
    retry: RetryConfig = field(default_factory=RetryConfig)
    cache: CacheConfig = field(default_factory=CacheConfig)
    currency: str = "EUR"
    max_batch_size: int = 16
    fraud_threshold: float = 0.75

    def describe(self) -> str:
        return f"forge[{self.env.name}:{self.env.region}:{self.currency}]"


def default_features() -> dict[str, bool]:
    """Return the baseline feature flag mapping."""
    return {
        "fraud_checks": True,
        "loyalty_points": True,
        "audit_trail": True,
        "search_indexing": True,
        "tiered_cache": True,
    }


def load_config(profile: str = "prod") -> Config:
    """Build a Config for the named deployment profile."""
    features = default_features()
    if profile == "dev":
        env = Environment(name="dev", debug=True, region="local", tax_rate=0.10, features=features)
        return Config(env=env, retry=RetryConfig(max_attempts=2, base_delay_ms=5), max_batch_size=8)
    if profile == "staging":
        env = Environment(name="staging", debug=True, region="eu-central", tax_rate=0.19, features=features)
        return Config(env=env, retry=RetryConfig(max_attempts=3, base_delay_ms=10), max_batch_size=12)
    env = Environment(name="prod", debug=False, region="eu-west", tax_rate=0.20, features=features)
    return Config(env=env, retry=RetryConfig(max_attempts=4, base_delay_ms=20), max_batch_size=16)
