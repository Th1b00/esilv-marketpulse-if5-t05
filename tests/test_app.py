import pandas as pd
import pytest

from src.app import main

PRICES = pd.DataFrame(
    {
        "instrument_a": [100.0, 110.0, 121.0],
        "instrument_b": [200.0, 190.0, 210.0],
        "benchmark": [50.0, 52.0, 55.0],
    },
    index=pd.to_datetime(["2026-01-05", "2026-03-05", "2026-03-20"]),
)


def get_kpi_texts(prices):
    return [card.children[1].children for card in main.create_kpi_cards(prices)]


def test_live_data_is_not_labelled_as_sample(monkeypatch):
    monkeypatch.setattr(main, "load_prices", lambda: (PRICES, "yahoo"))
    page = str(main.build_app().layout)
    assert "Source: Yahoo Finance" in page
    assert "fictional" not in page


def test_sample_data_is_clearly_identified(monkeypatch):
    monkeypatch.setattr(main, "load_prices", lambda: (PRICES, "sample"))
    page = str(main.build_app().layout)
    assert "Yahoo Finance is unavailable" in page
    assert "Source: Sample data (fictional" in page


@pytest.mark.parametrize("error", [OSError, ValueError])
def test_error_page_when_no_data_is_available(monkeypatch, error):
    def fail():
        raise error("No data")

    monkeypatch.setattr(main, "load_prices", fail)
    assert "No data available" in str(main.build_app().layout)


def test_kpi_values():
    assert get_kpi_texts(PRICES) == ["+21.00 %", "+5.00 %", "+10.00 %", "+11.00 pp", "-5.00 pp"]


@pytest.mark.parametrize("months", [0, 1])
def test_chart_and_kpis_are_consistent(months):
    selected = main.filter_period(PRICES, months)
    figure = main.create_figure(selected, "yahoo")
    assert [trace.y[0] for trace in figure.data] == [100, 100, 100]
    expected = [f"{trace.y[-1] - 100:+.2f} %" for trace in figure.data]
    assert get_kpi_texts(selected)[:3] == expected


def test_period_filter_keeps_only_recent_dates():
    assert len(main.filter_period(PRICES, 1)) == 2
