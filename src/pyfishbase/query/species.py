from __future__ import annotations

from typing import TYPE_CHECKING

from .per_species import per_species

if TYPE_CHECKING:
    from collections.abc import Collection

    import pandas as pd


def species_metadata(
    species: pd.DataFrame, codes: Collection[int], cols: list[str]
) -> pd.DataFrame:
    selected = per_species(species, codes, ["SpecCode", "Genus", "Species", *cols])
    metadata = selected.assign(
        valid_name=selected["Genus"] + " " + selected["Species"]
    )[["SpecCode", "valid_name", *cols]]
    return metadata
