# 28 Pandas Projects

A collection of 28 beginner-to-intermediate projects designed to practise Python Pandas, data cleaning, aggregation, merging, time series, indexing, and visualization.

Each project is stored in its own folder with an executable `solution.py` and a short project README. The code uses local datasets when available, attempts to download selected public datasets when online, and falls back to clearly labelled sample data for offline practice.

## Quick start

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run every project with bundled offline samples
python run_all.py --offline

# 4. Or run every project and allow public datasets to download
python run_all.py

# 5. Run the smoke tests
pytest -q
```

To run one project:

```bash
python projects/01_getting_and_knowing_chipotle/solution.py
```

Visualization projects save their charts under `outputs/project_XX/`.

## Project index

| # | Project | Main Pandas skills |
|---:|---|---|
| 01 | [Getting and Knowing Your Data — Chipotle](projects/01_getting_and_knowing_chipotle/) | `read_csv`, `head`, `shape`, `groupby`, `value_counts`, numeric conversion |
| 02 | [Getting and Knowing Your Data — Occupation](projects/02_getting_and_knowing_occupation/) | Indexes, dtypes, `describe`, frequency counts |
| 03 | [Getting and Knowing Your Data — World Food Facts](projects/03_getting_and_knowing_world_food_facts/) | TSV import, columns, row/column selection, dtypes |
| 04 | [Filtering and Sorting — Chipotle](projects/04_filtering_and_sorting_chipotle/) | Boolean masks, sorting, `nunique`, aggregation |
| 05 | [Filtering and Sorting — Euro 2012](projects/05_filtering_and_sorting_euro_2012/) | Column selection, filtering, sorting |
| 06 | [Filtering and Sorting — Fictional Army](projects/06_filtering_and_sorting_fictional_army/) | `.loc`, `.iloc`, row/column slicing, boolean filters |
| 07 | [Grouping — Non-Alcoholic Beverages](projects/07_grouping_non_alcoholic_beverages/) | `groupby`, mean, median, min/max, `describe` |
| 08 | [Grouping — Occupation](projects/08_grouping_occupation/) | Grouped means, ratios, `crosstab`, multi-key grouping |
| 09 | [Grouping — Regiment](projects/09_grouping_regiment/) | GroupBy objects, multi-index groups, iteration |
| 10 | [Apply — Student Attributes](projects/10_apply_student_attributes/) | `apply`, lambda functions, copies, numeric transformations |
| 11 | [Apply — US Crime Rates](projects/11_apply_us_crime_rates/) | Datetime conversion, decade grouping, aggregation |
| 12 | [Merge — Auto MPG Cars](projects/12_merge_auto_mpg/) | Cleaning columns, concatenation, random Series |
| 13 | [Merge — Fictitious Names](projects/13_merge_fictitious_names/) | `concat`, inner/outer joins, merge keys |
| 14 | [Merge — Housing Market](projects/14_merge_housing_market/) | Series creation, concatenation, reindexing |
| 15 | [Stats — US Baby Names](projects/15_stats_us_baby_names/) | Grouped totals, median, standard deviation, summary statistics |
| 16 | [Stats — Wind Statistics](projects/16_stats_wind_statistics/) | DatetimeIndex, missing values, resampling, descriptive statistics |
| 17 | [Visualization — Chipotle](projects/17_visualization_chipotle/) | Bar charts, scatter plots, order-level aggregation |
| 18 | [Visualization — Online Retail](projects/18_visualization_online_retail/) | Data cleaning, customer aggregation, bins, multiple charts |
| 19 | [Visualization — Scores](projects/19_visualization_scores/) | Scatter plots, marker sizes, categorical grouping |
| 20 | [Visualization — Tips](projects/20_visualization_tips/) | Histograms, scatter plots, box plots, subplots |
| 21 | [Visualization — Titanic](projects/21_visualization_titanic/) | Pie charts, scatter plots, histograms, grouped rates |
| 22 | [Creating Series and DataFrames — Pokémon](projects/22_creating_series_and_dataframes_pokemon/) | Dictionaries, DataFrame construction, column ordering |
| 23 | [Time Series — Apple Stock](projects/23_time_series_apple_stock/) | DatetimeIndex, duplicate dates, monthly grouping, plotting |
| 24 | [Time Series — Getting Financial Data](projects/24_time_series_getting_financial_data/) | API data loading, concatenation, MultiIndex, weekly resampling |
| 25 | [Time Series — Investor Flow of Funds](projects/25_time_series_investor_flow_of_funds/) | Frequency inference, monthly/yearly resampling |
| 26 | [Deleting — Iris](projects/26_deleting_iris/) | Missing values, filling, dropping columns/rows, resetting index |
| 27 | [Deleting — Wine](projects/27_deleting_wine/) | Column selection, NaN assignment, filling, dropping rows |
| 28 | [Indexing — Chipotle](projects/28_indexing_chipotle/) | `.loc`, `.iloc`, `.at`, `.iat`, boolean indexing, MultiIndex |

## Important notes about the supplied exercise pack

- **Project 03:** the complete World Food Facts TSV is not bundled. Add the full file as `data/food_facts.tsv` for the original full-dataset results. The bundled 20-row, 105-column sample is only for offline code testing.
- **Projects 15 and 18:** the complete Baby Names and Online Retail datasets are large, so they are not committed. The scripts download them when online; otherwise, they use small sample files.
- **Project 24:** live Alpha Vantage data requires an API key in the `ALPHAVANTAGE_API_KEY` environment variable. Without it, the script uses explicitly labelled synthetic rows to test the Pandas transformations. Do not commit API keys.
- **Project 07:** the source exercise uses alcohol-consumption data. This version practises the same GroupBy operations using non-alcoholic beverage data.
- **Project 10:** this version uses only the school-to-guardian fields from the supplied student table and excludes alcohol-use fields. The age flag is named `is_adult`.
- **Project 28:** the supplied Indexing notebook has blank prompts for its numbered steps. This folder contains a clearly labelled replacement exercise based on the topic and the Chipotle dataset named in the source notebook.

## Repository structure

```text
28-pandas-projects/
├── common/                 # Shared data-loading and chart helpers
├── data/                   # Compact datasets and offline sample fixtures
├── projects/               # 28 separate, executable project folders
├── outputs/                # Generated charts
├── tests/                  # Offline smoke tests
├── requirements.txt
├── run_all.py
└── README.md
```

## Data sources

See [`data/README.md`](data/README.md) for dataset locations, file names, and offline sample details.
