import argparse

import pandas as pd

from .main import query_fishbase


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(
        description="Look up name status, species metadata and diet in FishBase."
    )
    p.add_argument("input", help="CSV file path with one species name per row")
    p.add_argument(
        "-c",
        "--column",
        default="Species",
        help="species name column (default: Species)",
    )
    p.add_argument(
        "-o",
        "--output",
        default="fishbase_results.csv",
        help="output CSV (default: fishbase_results.csv)",
    )
    p.add_argument(
        "--db-version",
        dest="version",
        default="v25.04",
        help="FishBase release, e.g. v25.04 (default: v25.04)",
    )
    p.add_argument(
        "--cache-dir",
        default="./fishbase",
        help="download cache; each release goes in <cache-dir>/<version> (default: ./fishbase)",
    )
    p.add_argument(
        "--species-rows",
        choices=["single", "single_avg", "all"],
        default="single",
        help="`single`: one row per name; `single_avg`: one row per name, numbers averaged over stocks; `all`: one row per name and stock (default: single)",
    )
    args = vars(p.parse_args(argv))
    input_csv, column, output = (
        args.pop("input"),
        args.pop("column"),
        args.pop("output"),
    )

    names = pd.read_csv(input_csv)[column].dropna().to_list()
    df = query_fishbase(names, **args)
    df.to_csv(output, index=False)
    print(f"{len(df)} names -> {output} ({df['Status'].value_counts().to_dict()})")


if __name__ == "__main__":
    main()
