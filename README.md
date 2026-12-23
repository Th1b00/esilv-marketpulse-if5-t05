# MarketPulse

Dash dashboard that compares BlackRock (BLK) and Blackstone (BX) to the S&P 500 over the last year.

Final project for the Python, Git and Linux course, ESILV, team IF5-T05.

## Run the app

You need Linux (or a Codespace) and Python 3.12.

```bash
git clone https://github.com/Th1b00/esilv-marketpulse-if5-t05.git
cd esilv-marketpulse-if5-t05
bash scripts/run.sh
```

The script creates the venv, installs the packages and starts the app on http://127.0.0.1:8050. In a Codespace, open port 8050 from the Ports tab.

To do it by hand:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.app.main
```

## Run the tests

With the venv activated:

```bash
ruff check .
ruff format --check .
pytest -q
```

The same checks run on every pull request. Tests don't need an internet connection.

## Data

Daily prices come from Yahoo Finance (yfinance). We use the close price adjusted for splits, without dividends, and we drop the dates where a price is missing.

If Yahoo doesn't respond, the app uses `data/sample_prices.csv` instead. These prices are made up, and the dashboard shows a warning.

The file format is described in [docs/data_format.md](docs/data_format.md) and the project scope in [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Limits

- Prices are loaded when the app starts, so restart it to update them.
- Dividends and transaction fees are not included.
- Only two stocks and one index.

## Team

- Thibault Michel (@Th1b00): project scope, calculations
- Yanis Messas (@Yanismss): repo structure, CI, launch script, README
- Nassim Slaouti (@Nassim27272727): data
- Khelil Mehiri (@khelilmehiri): dashboard
