from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Collection

    import pandas as pd


def ecology_summary(ecology: pd.DataFrame, codes: Collection[int]) -> pd.DataFrame:
    eco = (
        ecology[ecology["SpecCode"].isin(codes)]
        .groupby("SpecCode")
        .agg(
            feeding_type=("FeedingType", "first"),
            diet_troph=("DietTroph", "mean"),
            food_troph=("FoodTroph", "mean"),
        )
        .reset_index()
    )
    return eco
