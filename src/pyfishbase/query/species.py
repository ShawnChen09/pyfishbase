from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Collection

    import pandas as pd


def species_metadata(
    species: pd.DataFrame, codes: Collection[int], species_cols: dict[str, str]
) -> pd.DataFrame:
    numeric = species.select_dtypes("number")
    int_cols = [c for c in numeric if (numeric[c].dropna() % 1 == 0).all()]
    species = species[species["SpecCode"].isin(codes)]
    metadata = (
        species.astype({c: "Int64" for c in int_cols})
        .assign(valid_name=species["Genus"] + " " + species["Species"])
        .rename(columns=species_cols)[
            ["SpecCode", "valid_name", *species_cols.values()]
        ]
    )
    return metadata
