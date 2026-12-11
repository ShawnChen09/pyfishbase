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

Output, `results.csv`: one row per input name:

| input_name | name_status | synonymy | n_candidates | SpecCode | valid_name | common_name | habitat_zone | migration | DepthRangeShallow | DepthRangeDeep | feeding_type | diet_troph | food_troph | FoodI | FoodII | FoodIII |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amphiprion ocellaris | accepted name | senior synonym | 1 | 6509 | Amphiprion ocellaris | Clown anemonefish | reef-associated | non-migratory | 1 | 15 | variable | | 3.11 | detritus; nekton; plants; zoobenthos; zooplankton | benth. crust.; cnidarians; … | amphipods; benth. copepods; … |

## Configuration

Default settings are in `src/pyfishbase/conf/`.

Edit those to change the defaults, or override the column settings per call by keyword, e.g., `species_cols={"FBname": "common_name", "Length": "max_length_cm", ...}`.

## Links

- [FishBase parquet dataset on Hugging Face](https://huggingface.co/datasets/cboettig/fishbase)
