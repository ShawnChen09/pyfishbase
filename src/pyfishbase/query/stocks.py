from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pandas as pd


def rank_stocks(
    table: pd.DataFrame, stocks: pd.DataFrame, level_rank: dict[str, int]
) -> pd.DataFrame:
    unranked = len(level_rank) + 1
    ranks = stocks[["StockCode"]].assign(
        _rank=stocks["Level"].str.lower().map(level_rank).fillna(unranked)
    )
    ranked = (
        table.merge(ranks, on="StockCode", how="left")
        .fillna({"_rank": unranked + 1})
        .sort_values(["SpecCode", "_rank", "StockCode"])
        .drop(columns="_rank")
    )
    return ranked


def pick_species_stock(
    table: pd.DataFrame, stocks: pd.DataFrame, level_rank: dict[str, int]
) -> pd.DataFrame:
    picked = rank_stocks(table, stocks, level_rank).drop_duplicates("SpecCode")
    return picked


def mean_species_stock(
    table: pd.DataFrame, stocks: pd.DataFrame, level_rank: dict[str, int]
) -> pd.DataFrame:
    ranked = rank_stocks(table, stocks, level_rank)
    num_cols = [
        str(c)
        for c in ranked.select_dtypes("number")
        if c not in ("SpecCode", "StockCode")
    ]
    averaged = ranked.drop_duplicates("SpecCode").set_index("SpecCode")
    averaged[num_cols] = ranked.groupby("SpecCode")[num_cols].mean().round(6)
    averaged = averaged.reset_index().drop(columns="StockCode")
    return averaged
