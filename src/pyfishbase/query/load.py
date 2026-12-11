from __future__ import annotations

import urllib.request
from pathlib import Path
from typing import TYPE_CHECKING

import pandas as pd

from .. import conf

if TYPE_CHECKING:
    from collections.abc import Iterable


def load_fishbase(
    table: str,
    columns: Iterable[str],
    version: str,
    cache_dir: str | Path,
    url: str = conf.FISHBASE_URL,
) -> pd.DataFrame:
    path = Path(cache_dir).expanduser() / version / f"{table}.parquet"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(
            f"{url.format(version=version)}/{table}.parquet", path
        )
    table_df = pd.read_parquet(path, columns=list(dict.fromkeys(columns)))
    return table_df
