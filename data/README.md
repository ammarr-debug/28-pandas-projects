# Data files

Compact datasets required by the exercises are included in this folder. The `samples/` directory contains small fixtures used to keep all scripts executable offline. Sample results are demonstrations, not replacements for results calculated on the complete source datasets.

## Included compact source datasets

- `Euro_2012_stats_TEAM.csv` — Euro 2012 team statistics.
- `US_Crime_Rates_1960_2014.csv` — US crime statistics, 1960–2014.
- `cars1.csv` and `cars2.csv` — Auto MPG split datasets.
- `student_attributes.csv` — the school-to-guardian portion of the supplied student dataset; alcohol-use fields are excluded.
- `wind.data` and `wind.desc` — wind statistics dataset and description.
- `tips.csv` — tips dataset.
- `titanic_train.csv` — Titanic training dataset.
- `apple_stock.csv` — Apple historical stock prices supplied with the exercise pack.

## Datasets downloaded when online

The scripts cache downloaded files under `data/downloaded/` (ignored by Git):

- Chipotle TSV: `chipotle.tsv` — used by Projects 01, 04, 17 and 28.
- MovieLens users: `u.user` — used by Projects 02 and 08.
- US Baby Names: `US_Baby_Names_right.csv` — used by Project 15.
- Online Retail: `Online_Retail.csv` — used by Project 18.
- Investor Flow of Funds: `weekly.csv` — used by Project 25.

If the download is unavailable, a small sample in `samples/` is used instead.

## World Food Facts

For exact results in Project 03, download the complete World Food Facts TSV from the dataset page and save it as:

```text
data/food_facts.tsv
```

The included `samples/food_facts_sample.tsv` has 20 rows and 105 columns and is only intended to test the code structure offline.

## API-dependent data

Project 24 can retrieve daily stock data through `pandas-datareader` and Alpha Vantage. Set `ALPHAVANTAGE_API_KEY` in your local environment before running the script. Keep the key private and do not commit it. Without a key, the project uses a clearly labelled synthetic sample to test the DataFrame transformations.
