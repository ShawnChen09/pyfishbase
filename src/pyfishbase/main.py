from __future__ import annotations

from typing import TYPE_CHECKING

from . import conf
from .query import (
    diet_summary,
    ecology_summary,
    load_fishbase,
    resolve_names,
    species_metadata,
)

if TYPE_CHECKING:
    from collections.abc import Iterable
    from pathlib import Path
    from typing import Any

    import pandas as pd


def query_fishbase(
    names: Iterable[str],
    *,
    version: str = "v25.04",
    cache_dir: str | Path = "./fishbase",
    tables: dict[str, list[str]] = conf.TABLES,
    status_rank: dict[str, int] = conf.STATUS_RANK,
    species_cols: dict[str, str] = conf.SPECIES_COLS,
    food_cols: list[str] = conf.FOOD_COLS,
) -> pd.DataFrame:
    db: dict[str, Any] = {"version": version, "cache_dir": cache_dir}

    synonyms = load_fishbase("synonyms", tables["synonyms"], **db)
    resolved = resolve_names(names, synonyms, status_rank)
    codes = resolved["SpecCode"].dropna().unique()

    species = species_metadata(
        load_fishbase("species", [*tables["species"], *species_cols], **db),
        codes,
        species_cols,
    )
    eco = ecology_summary(load_fishbase("ecology", tables["ecology"], **db), codes)
    diet = diet_summary(
        load_fishbase("fooditems", [*tables["fooditems"], *food_cols], **db),
        load_fishbase("diet", tables["diet"], **db),
        load_fishbase("diet_items", [*tables["diet_items"], *food_cols], **db),
        codes,
        food_cols,
    )

    result = (
        resolved.merge(species, on="SpecCode", how="left")
        .merge(eco, on="SpecCode", how="left")
        .merge(diet, on="SpecCode", how="left")
        .sort_values("input_name", ignore_index=True)
    )
    return result
