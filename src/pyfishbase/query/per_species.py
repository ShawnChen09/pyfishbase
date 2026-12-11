from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Collection

    import pandas as pd


def per_species(
    table: pd.DataFrame, codes: Collection[int], cols: list[str]
) -> pd.DataFrame:
    numeric = table[cols].select_dtypes("number")
    int_cols = [c for c in numeric if (numeric[c].dropna() % 1 == 0).all()]
    float_cols = [c for c in numeric.select_dtypes("float") if c not in int_cols]
    selected = (
        table.loc[table["SpecCode"].isin(codes), cols]
        .astype({c: "Int64" for c in int_cols})
        .astype({c: "float64" for c in float_cols})
        .round({c: 6 for c in float_cols})
    )
    return selected
