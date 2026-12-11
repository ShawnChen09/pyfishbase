from __future__ import annotations

from typing import TYPE_CHECKING

import pandas as pd

if TYPE_CHECKING:
    from collections.abc import Iterable


def norm_str(s: pd.Series) -> pd.Series:
    normed = s.str.strip().str.replace(r"\s+", " ", regex=True).str.lower()
    return normed


def resolve_names(
    names: Iterable[str], synonyms: pd.DataFrame, status_rank: dict[str, int]
) -> pd.DataFrame:
    targets = pd.DataFrame({"input_name": names})
    targets["key"] = norm_str(targets["input_name"])

    syn = synonyms.assign(
        key=norm_str(synonyms["SynGenus"] + " " + synonyms["SynSpecies"])
    )
    syn = syn[syn["key"].isin(targets["key"])]
    syn = syn.assign(
        rank=syn["Status"].str.lower().map(status_rank).fillna(len(status_rank) + 1)
    )

    matches = targets.merge(syn, on="key", how="left")
    n_candidates = (
        matches.groupby("input_name")["SpecCode"].nunique().rename("n_candidates")
    )
    resolved = (
        matches.sort_values(["input_name", "rank", "SpecCode"])
        .drop_duplicates("input_name")
        .join(n_candidates, on="input_name")
        .rename(columns={"Status": "name_status", "Synonymy": "synonymy"})
        .assign(name_status=lambda d: d["name_status"].fillna("not found"))
        .astype({"SpecCode": "Int64"})[
            ["input_name", "name_status", "synonymy", "n_candidates", "SpecCode"]
        ]
    )
    return resolved
