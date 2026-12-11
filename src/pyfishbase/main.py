from __future__ import annotations

from typing import TYPE_CHECKING

from . import conf
from .query import (
    diet_summary,
    load_fishbase,
    mean_species_stock,
    per_species,
    pick_species_stock,
    resolve_names,
    species_metadata,
)

if TYPE_CHECKING:
    from collections.abc import Iterable
    from pathlib import Path
    from typing import Any, Literal

    import pandas as pd

NAME_COLS = [
    "input_name",
    "Status",
    "Synonymy",
    "n_candidates",
    "SpecCode",
    "valid_name",
]
STOCK_COLS = ["n_stocks", "StockCode", "Level"]
SPECIES_ROWS = ("single", "single_avg", "all")


def output_columns(
    report_cols: dict[str, list[str]], food_cols: list[str]
) -> list[str]:
    columns = [
        *NAME_COLS,
        *STOCK_COLS,
        *report_cols["species"],
        *report_cols["ecology"],
        *report_cols["estimate"],
        *report_cols["stocks"],
        *food_cols,
    ]
    duplicates = sorted({c for c in columns if columns.count(c) > 1})
    if duplicates:
        raise ValueError(f"Column names reported more than once: {duplicates}")
    return columns


def query_fishbase(
    names: Iterable[str],
    *,
    version: str = "v25.04",
    cache_dir: str | Path = "./fishbase",
    species_rows: Literal["single", "single_avg", "all"] = "single",
    tables: dict[str, list[str]] = conf.TABLES,
    status_rank: dict[str, int] = conf.STATUS_RANK,
    level_rank: dict[str, int] = conf.LEVEL_RANK,
    report_cols: dict[str, list[str]] = conf.REPORT_COLS,
    food_cols: list[str] = conf.FOOD_COLS,
) -> pd.DataFrame:
    if species_rows not in SPECIES_ROWS:
        raise ValueError(
            f"species_rows must be one of {SPECIES_ROWS}, not {species_rows!r}"
        )
    columns = output_columns(report_cols, food_cols)
    db: dict[str, Any] = {"version": version, "cache_dir": cache_dir}

    synonyms = load_fishbase("synonyms", tables["synonyms"], **db)
    resolved = resolve_names(names, synonyms, status_rank)
    codes = resolved["SpecCode"].dropna().unique()

    species = species_metadata(
        load_fishbase("species", [*tables["species"], *report_cols["species"]], **db),
        codes,
        report_cols["species"],
    )
    estimate_cols = [*tables["estimate"], *report_cols["estimate"]]
    estimate = per_species(
        load_fishbase("estimate", estimate_cols, **db), codes, estimate_cols
    )
    stock_cols = [*tables["stocks"], *report_cols["stocks"]]
    stocks = per_species(load_fishbase("stocks", stock_cols, **db), codes, stock_cols)
    ecology_cols = [*tables["ecology"], *report_cols["ecology"]]
    ecology = per_species(
        load_fishbase("ecology", ecology_cols, **db), codes, ecology_cols
    )
    diet = diet_summary(
        load_fishbase("fooditems", [*tables["fooditems"], *food_cols], **db),
        load_fishbase("diet", tables["diet"], **db),
        load_fishbase("diet_items", [*tables["diet_items"], *food_cols], **db),
        codes,
        food_cols,
    )

    n_stocks = stocks.groupby("SpecCode").size().rename("n_stocks").reset_index()

    if species_rows == "single":
        ecology = pick_species_stock(ecology, stocks, level_rank).drop(
            columns="StockCode"
        )
        stocks = pick_species_stock(stocks, stocks, level_rank)
        ecology_keys = ["SpecCode"]
    elif species_rows == "single_avg":
        ecology = mean_species_stock(ecology, stocks, level_rank)
        stocks = mean_species_stock(stocks, stocks, level_rank).drop(columns="Level")
        ecology_keys = ["SpecCode"]
    else:
        ecology_keys = ["SpecCode", "StockCode"]

    result = (
        resolved.merge(species, on="SpecCode", how="left")
        .merge(n_stocks, on="SpecCode", how="left")
        .assign(n_stocks=lambda d: d["n_stocks"].fillna(0).astype("Int64"))
        .merge(stocks, on="SpecCode", how="left")
        .merge(ecology, on=ecology_keys, how="left")
        .merge(estimate, on="SpecCode", how="left")
        .merge(diet, on="SpecCode", how="left")
        .reindex(columns=columns)
        .sort_values(["input_name", "StockCode"], ignore_index=True)
    )
    return result
