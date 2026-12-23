"""Reusable dashboard components."""

from dash import html

from src.analytics.performance import cumulative_performance, relative_performance

CARD_STYLE = {
    "flex": "1 1 150px",
    "border": "1px solid #d0d7de",
    "borderRadius": "8px",
    "padding": "12px",
}


def create_kpi_card(title, value, unit):
    """Return a card showing a title and a signed value with its unit."""
    return html.Div(
        [html.Div(title), html.Strong(f"{value:+.2f} {unit}", style={"fontSize": "22px"})],
        style=CARD_STYLE,
    )


def create_kpi_cards(prices):
    """Return the five KPI cards for the selected prices."""
    performance = cumulative_performance(prices).iloc[-1] * 100
    relative = relative_performance(prices).iloc[-1]
    return [
        create_kpi_card("BlackRock (BLK)", performance["instrument_a"], "%"),
        create_kpi_card("Blackstone (BX)", performance["instrument_b"], "%"),
        create_kpi_card("S&P 500 (^GSPC)", performance["benchmark"], "%"),
        create_kpi_card("BLK vs S&P 500", relative["instrument_a"], "pp"),
        create_kpi_card("BX vs S&P 500", relative["instrument_b"], "pp"),
    ]
