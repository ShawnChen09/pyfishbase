# pyfishbase

A Python package and command-line tool for querying FishBase with a list of scientific names. For each name it returns the name's status in FishBase, the valid species name, and selected species, ecology and diet fields.

Data is downloaded from versioned FishBase snapshots published as [parquet files on Hugging Face](#links).

## Installation

```sh
uv sync                  # for development: installs pyfishbase into the project's .venv
uv tool install .        # or: the `pyfishbase` command on your PATH
pip install .            # or: with pip, into the active environment
```

**Dependencies** (installed automatically with pyfishbase)

- Python >= 3.11
- pandas >= 2.1
- pyarrow >= 10

## Basic Usage

### CLI

```sh
pyfishbase species.csv
pyfishbase -h
```

Inside the project without installing the command, prefix with `uv run`.

### Python

```python
from pyfishbase import query_fishbase

df = query_fishbase(["Amphiprion ocellaris", "Salmo gairdneri"])
```

## Example

Input, `species.csv`: one name per row, in a column named `Species`:

```csv
Species
Amphiprion ocellaris
```

```sh
$ pyfishbase species.csv -o results.csv
1 names -> results.csv ({'accepted name': 1})
```

Output, `results.csv`: one row per input name, with FishBase column names:

| input_name | Status | Synonymy | n_candidates | SpecCode | valid_name | n_stocks | StockCode | Level | FBname | DemersPelag | AnaCat | DepthRangeShallow | DepthRangeDeep | Length | LTypeMaxM | Fresh | Brack | Saltwater | Vulnerability | Importance | Aquarium | Dangerous | BodyShapeI | Author | FeedingType | DietTroph | FoodTroph | Troph | seTroph | MaxLengthTL | TempPrefMin | TempPrefMean | TempPrefMax | K | IUCN_Code | Resilience | EnvTemp | FoodI | FoodII | FoodIII |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amphiprion ocellaris | accepted name | senior synonym | 1 | 6509 | Amphiprion ocellaris | 1 | 6830 | species in general | Clown anemonefish | reef-associated | non-migratory | 1 | 15 | 11.0 | TL | 0 | 0 | 1 | 10.0 | of no interest | commercial | harmless | fusiform / normal | Cuvier, 1830 | variable |  | 3.11 | 3.11 | 0.36 | 11.0 | 26.2 | 28.7 | 29.3 | 0.61 | LC | High | tropical | detritus; nekton; plants; zoobenthos; zooplankton | benth. crust.; cnidarians; … | amphipods; benth. copepods; … |

## Configuration

Default settings are in `src/pyfishbase/conf/`.

Edit those to change the defaults, or override the column settings per call by keyword, e.g., `report_cols={"species": ["FBname", "Length"], "ecology": [], "estimate": ["Troph"], "stocks": ["IUCN_Code"]}`.

## Links

- [FishBase parquet dataset on Hugging Face](https://huggingface.co/datasets/cboettig/fishbase)
