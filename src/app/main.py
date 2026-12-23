"""MarketPulse dashboard: application entry point."""

from dash import Dash, html

from src.data.data_format import load_data

DATA_PATH = "data/sample_prices.csv"

rows = load_data(DATA_PATH)
start_date = rows[0]["date"]
end_date = rows[-1]["date"]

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
                html.Li(f"Period: {start_date} to {end_date}"),
                html.Li("Frequency: Daily (1d)"),
                html.Li("Source: sample data (fictional, not real market prices)"),
            ]
        ),
    ],
    style={"fontFamily": "Arial", "maxWidth": "900px", "margin": "auto", "padding": "24px"},
)

if __name__ == "__main__":
    app.run(debug=True)
