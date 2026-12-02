"""Типы аргументов и классы эндпоинтов для аннотаций."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

from pygismeteo_base.types import (
    Lang,
    Latitude,
    LocalityID,
    Longitude,
    SearchLimit,
    Step3Days,
    Step6Days,
    Step24Days,
)

if TYPE_CHECKING:
    from pygismeteo._endpoints.current import Current
    from pygismeteo._endpoints.search import Search
    from pygismeteo._endpoints.step3 import Step3
    from pygismeteo._endpoints.step6 import Step6
    from pygismeteo._endpoints.step24 import Step24
else:
    # Класс эндпоинта загружается при первом обращении к нему вместе с моделями
    # его ответов.
    def __getattr__(name: str) -> Any:
        if name in {"Current", "Search", "Step3", "Step6", "Step24"}:
            module = importlib.import_module(f"pygismeteo._endpoints.{name.lower()}")
            return getattr(module, name)
        msg = f"module {__name__!r} has no attribute {name!r}"
        raise AttributeError(msg)

    def __dir__() -> list[str]:
        return list({*globals(), *__all__})


__all__ = (
    "Current",
    "Lang",
    "Latitude",
    "LocalityID",
    "Longitude",
    "Search",
    "SearchLimit",
    "Step3",
    "Step3Days",
    "Step6",
    "Step6Days",
    "Step24",
    "Step24Days",
)
