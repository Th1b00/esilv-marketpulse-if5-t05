"""MarketPulse dashboard: application entry point."""

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.performance import normalize_base_100
from src.app.components import create_kpi_cards
from src.data.loader import load_prices

SERIES_NAMES = {
    "instrument_a": "BlackRock (BLK)",
    "instrument_b": "Blackstone (BX)",
    "benchmark": "S&P 500 (^GSPC)",
}

SOURCE_NAMES = {
    "yahoo": "Yahoo Finance",
    "sample": "Sample data (fictional, not real market prices)",
}

# Number of months to display for each choice (0 means the full period).
PERIOD_OPTIONS = [
    {"label": "1 month", "value": 1},
    {"label": "3 months", "value": 3},
    {"label": "6 months", "value": 6},
    {"label": "Full period", "value": 0},
]

PAGE_STYLE = {"fontFamily": "Arial", "maxWidth": "900px", "margin": "auto", "padding": "24px"}
WARNING_STYLE = {"backgroundColor": "#fff3cd", "padding": "12px", "borderRadius": "8px"}


def filter_period(data, months):
    """Keep the last given number of months, or everything if months is 0."""
    if months == 0:
        return data
    start = data.index[-1] - pd.DateOffset(months=months)
    return data.loc[data.index >= start]


def create_figure(selected_prices, source):
    """Return the base-100 chart of the three series."""
    normalized = normalize_base_100(selected_prices)
    figure = go.Figure()
    for column, name in SERIES_NAMES.items():
        figure.add_trace(go.Scatter(x=normalized.index, y=normalized[column], name=name))
    figure.update_layout(
        title=f"Comparative performance - {SOURCE_NAMES[source]}",
        xaxis_title="Date",
        yaxis_title="Performance (base 100)",
        legend_title="Series",
        hovermode="x unified",
    )
    return figure


def create_warning(source):
    """Return a visible warning when the sample data is used."""
    if source != "sample":
        return None
    return html.P(
        "Yahoo Finance is unavailable. The dashboard is using fictional sample data.",
        style=WARNING_STYLE,
    )


def create_layout(prices, source):
    """Return the dashboard page."""
    start_date = prices.index[0].date()
    end_date = prices.index[-1].date()
    return html.Main(
        [
            html.H1("MarketPulse"),
            html.P("Comparison of two financial instruments against a benchmark."),
            create_warning(source),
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
                    html.Li(f"Source: {SOURCE_NAMES[source]}"),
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
        style=PAGE_STYLE,
    )


def create_app(prices, source):
    """Create the dashboard from clean prices and the name of their source."""
    app = Dash(__name__, title="MarketPulse")
    app.layout = create_layout(prices, source)

    @app.callback(
        Output("kpi-cards", "children"),
        Output("performance-chart", "figure"),
        Input("period-selector", "value"),
    )
    def update_dashboard(months):
        """Use the same filtered prices for the KPIs and the chart."""
        selected_prices = filter_period(prices, months)
        return create_kpi_cards(selected_prices), create_figure(selected_prices, source)

    return app


def create_error_app():
    """Create a page explaining that no data could be loaded."""
    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P(
                "No data available: Yahoo Finance and the local sample could not be loaded. "
                "Check your connection and restart the application.",
                style=WARNING_STYLE,
            ),
        ],
        style=PAGE_STYLE,
    )
    return app


def build_app():
    """Load the prices and return the dashboard, or an error page."""
    try:
        prices, source = load_prices()
    except (OSError, ValueError):
        return create_error_app()
    return create_app(prices, source)


if __name__ == "__main__":
    build_app().run()
