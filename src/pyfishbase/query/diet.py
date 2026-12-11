from __future__ import annotations

from typing import TYPE_CHECKING

import pandas as pd

if TYPE_CHECKING:
    from collections.abc import Collection


def join_unique(s: pd.Series) -> str | None:
    joined = "; ".join(sorted(s.dropna().unique())) or None
    return joined


def diet_summary(
    fooditems: pd.DataFrame,
    diet: pd.DataFrame,
    diet_items: pd.DataFrame,
    codes: Collection[int],
    food_cols: list[str],
) -> pd.DataFrame:
    diet_items = diet_items.merge(
        diet.rename(columns={"Speccode": "SpecCode"}), on="DietCode"
    )
    food = pd.concat([fooditems, diet_items[["SpecCode", *food_cols]]])
    food = food[food["SpecCode"].isin(codes)]
    food[food_cols] = food[food_cols].apply(lambda s: s.str.lower())
    diet_sum = food.groupby("SpecCode")[food_cols].agg(join_unique).reset_index()
    return diet_sum
