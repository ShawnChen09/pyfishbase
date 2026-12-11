from __future__ import annotations

import tomllib
from importlib.resources import files
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Any


def read(name: str) -> dict[str, Any]:
    settings = tomllib.loads(
        files(__package__).joinpath(name).read_text(encoding="utf-8")
    )
    return settings


source = read("source.conf")
columns = read("columns.conf")

FISHBASE_URL: str = source["url"]

STATUS_RANK: dict[str, int] = columns["status_rank"]
LEVEL_RANK: dict[str, int] = columns["level_rank"]
REPORT_COLS: dict[str, list[str]] = columns["report_cols"]
FOOD_COLS: list[str] = columns["food_cols"]
TABLES: dict[str, list[str]] = columns["tables"]
