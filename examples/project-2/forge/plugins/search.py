"""Catalog search plugin with tokenizers, inverted index, rankers, and facets."""
from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

from ..core.functional import compose
from ..models import CatalogItem


def tokenize(text: str) -> list[str]:
    return [tok for tok in re.split(r"[^a-z0-9]+", text.lower()) if len(tok) >= 2]


def drop_stopwords(tokens: list[str]) -> list[str]:
    stops = {"the", "and", "for", "with", "pro", "of", "to"}
    return [t for t in tokens if t not in stops]


def simple_stem(tokens: list[str]) -> list[str]:
    out: list[str] = []
    for tok in tokens:
        if len(tok) > 4 and tok.endswith("s"):
            out.append(tok[:-1])
        else:
            out.append(tok)
    return out


def analyze_terms(text: str) -> list[str]:
    return simple_stem(drop_stopwords(tokenize(text)))


def _score_key(entry: tuple[float, int, CatalogItem]) -> float:
    return entry[0]


class SearchEngine:
    """In-memory inverted index over CatalogItem objects with pluggable rankers."""

    def __init__(self, analyzer: Callable[[str], list[str]] | None = None) -> None:
        self.analyzer = analyzer or analyze_terms
        self._docs: dict[str, CatalogItem] = {}
        self._index: dict[str, set[str]] = {}

    def index_item(self, item: CatalogItem) -> None:
        self._docs[item.entity_id] = item
        text = f"{item.title} {item.category} {item.sku}"
        for term in self.analyzer(text):
            self._index.setdefault(term, set()).add(item.entity_id)

    def search(
        self,
        query: str,
        *,
        ranker: Callable[[CatalogItem, list[str]], float] | None = None,
    ) -> list[CatalogItem]:
        terms = self.analyzer(query)
        matched_ids: set[str] = set()
        for term in terms:
            matched_ids |= self._index.get(term, set())
        items = [self._docs[i] for i in matched_ids if i in self._docs]
        score_fn = ranker or self.default_ranker
        scored = [(score_fn(it, terms), idx, it) for idx, it in enumerate(items)]
        scored.sort(key=_score_key, reverse=True)
        return [it for _, _, it in scored]

    def default_ranker(self, item: CatalogItem, terms: list[str]) -> float:
        title_lower = item.title.lower()
        overlap = sum(1 for t in terms if t in title_lower)
        return float(overlap) + (1.0 / max(1, item.unit_price.cents))

    def facets(self, items: list[CatalogItem]) -> dict[str, int]:
        counts: dict[str, int] = {}
        for item in items:
            counts[item.category] = counts.get(item.category, 0) + 1
        return counts


class SearchPlugin:
    """Wraps SearchEngine with catalog indexing and faceted query responses."""

    def __init__(self, engine: SearchEngine | None = None) -> None:
        self.engine = engine or SearchEngine()

    def sync_catalog(self, items: list[CatalogItem]) -> int:
        for item in items:
            self.engine.index_item(item)
        return len(items)

    def query(self, text: str) -> dict[str, Any]:
        hits = self.engine.search(text)
        return {
            "query": text,
            "count": len(hits),
            "items": [it.to_dict() for it in hits],
            "facets": self.engine.facets(hits),
        }
