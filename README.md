# MarketPulse

Did these two stocks do better than their market, and at what risk?

![MarketPulse dashboard](docs/images/dashboard.png)

MarketPulse compares two stocks with a reference index over one year of daily prices. It shows the
result in an interactive dashboard and in the terminal.

School project, ESILV, team *G06 - T05*: Benjamin Pecoraro, Hugo Pinheiro, Martin Pasquier and
Sarah Percio. The full scope is in [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## What the app does

| Market | Default stocks | Reference index | Also available |
|---|---|---|---|
| US tech | Microsoft, NVIDIA | NASDAQ Composite | Alphabet, Amazon |
| France | LVMH, TotalEnergies | CAC 40 | Airbus, L'Oréal, Sanofi |

Choose a market, two stocks and a period (1, 3, 6 or 12 months). The dashboard has four pages:

- *Dashboard*: performance of the two stocks against the index, RSI, key figures, and what an
  amount invested on the first day would be worth.
- *Analytics*: volatility, Sharpe ratio, drawdown, beta, correlation, VaR and ES.
- *Data*: source of the prices, every closing price, CSV download.
- *About*: the formulas and their limits.

## Install

You need Python 3.12 or newer. The setup installs the dependencies listed in requirements.txt.

*Linux and macOS*

bash
git clone https://github.com/Hugo-27/esilv-marketpulse-g06-t05.git
cd esilv-marketpulse-g06-t05
make setup


*Windows (PowerShell)*

powershell
git clone https://github.com/Hugo-27/esilv-marketpulse-g06-t05.git
cd esilv-marketpulse-g06-t05
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt -e ".[dev]"


## Run

| | Linux and macOS | Windows |
|---|---|---|
| Dashboard | make run | .venv\Scripts\marketpulse serve |
| Terminal report | make report | .venv\Scripts\marketpulse report |
| Tests | make check | .venv\Scripts\python -m pytest |

The dashboard opens on <http://127.0.0.1:8050>. Stop it with Ctrl+C.

To run it without Internet on Linux or macOS:

bash
.venv/bin/marketpulse serve --offline


## Data and limits

- Prices come from Yahoo Finance. If it does not answer, the app uses the prices saved in the
  project and says so on screen. Saved prices are not live data.
- Only the days when the three series have a price are kept.
- Dividends are not counted.
- Past performance does not predict future results. This is not investment advice.