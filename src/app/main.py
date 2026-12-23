"""MarketPulse dashboard: application entry point."""

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.performance import normalize_base_100
from src.app.components import create_kpi_cards
from src.data.data_format import load_data

DATA_PATH = "data/sample_prices.csv"

SERIES_NAMES = {
    "instrument_a": "BlackRock (BLK)",
    "instrument_b": "Blackstone (BX)",
    "benchmark": "S&P 500 (^GSPC)",
}

# Number of months to display for each choice (0 means the full period).
PERIOD_OPTIONS = [
    {"label": "1 month", "value": 1},
    {"label": "3 months", "value": 3},
    {"label": "6 months", "value": 6},
    {"label": "Full period", "value": 0},
]

rows = load_data(DATA_PATH)
start_date = rows[0]["date"]
end_date = rows[-1]["date"]

prices = pd.DataFrame(rows).set_index("date")
prices.index = pd.to_datetime(prices.index)


def filter_period(data, months):
    """Keep the last given number of months, or everything if months is 0."""
    if months == 0:
        return data
    start = data.index[-1] - pd.DateOffset(months=months)
    return data.loc[data.index >= start]


def create_figure(selected_prices):
    """Return the base-100 chart of the three series."""
    normalized = normalize_base_100(selected_prices)
    figure = go.Figure()
    for column, name in SERIES_NAMES.items():
        figure.add_trace(go.Scatter(x=normalized.index, y=normalized[column], name=name))
    figure.update_layout(
        title="Comparative performance (sample data)",
        xaxis_title="Date",
        yaxis_title="Performance (base 100)",
        legend_title="Series",
        hovermode="x unified",
    )
    return figure


app = Dash(__name__, title="MarketPulse")

app.layout = html.Main(
    [
        html.H1("MarketPulse"),
        html.P("Comparison of two financial instruments against a benchmark."),
        html.H2("Instruments"),
        html.Ul(
            [
                html.Li("Instrument A: BlackRock Inc. (BLK)"),
                html.Li("Instrument B: Blackstone Inc. (BX)"),
                html.Li("Benchmark: S&P 500 (^GSPC)"),
            ]
        ),
        html.H2("Data"),
        html.Ul(
            [
                html.Li(f"Available period: {start_date} to {end_date}"),
                html.Li("Frequency: Daily (1d)"),
                html.Li("Source: sample data (fictional, not real market prices)"),
            ]
        ),
        html.H2("Performance"),
        html.Label("Select a period", htmlFor="period-selector"),
        dcc.Dropdown(id="period-selector", options=PERIOD_OPTIONS, value=0, clearable=False),
        html.Div(
            id="kpi-cards",
            style={"display": "flex", "flexWrap": "wrap", "gap": "12px", "marginTop": "16px"},
        ),
        html.P("%: performance over the period. pp: percentage points versus the benchmark."),
        dcc.Graph(id="performance-chart"),
    ],
    style={"fontFamily": "Arial", "maxWidth": "900px", "margin": "auto", "padding": "24px"},
)


@app.callback(Output("performance-chart", "figure"), Input("period-selector", "value"))
def update_chart(months):
    """Filter the prices first, then normalize them again from 100."""
    return create_figure(filter_period(prices, months))


@app.callback(Output("kpi-cards", "children"), Input("period-selector", "value"))
def update_kpis(months):
    """Recalculate the KPIs for the selected period."""
    return create_kpi_cards(filter_period(prices, months))


if __name__ == "__main__":
    app.run(debug=True)
