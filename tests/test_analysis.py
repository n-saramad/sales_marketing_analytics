import pandas as pd
import pytest

from src.analyze_data import analyze_sales, analyze_conversion
from src.channel_analysis import analyze_channels
from src.revenue_trends import analyze_monthly_revenue
from src.forecast_revenue import (
    prepare_monthly_data,
    evaluate_forecasts,
    forecast_next_month,
)


def test_analyze_sales():
    sales = pd.DataFrame({
        "deal_value": [100, 200]
    })

    result = analyze_sales(sales)

    assert result["total_sales"] == 2
    assert result["total_revenue"] == 300
    assert result["average_deal_value"] == 150
    assert result["median_deal_value"] == 150
    assert result["minimum_deal_value"] == 100
    assert result["maximum_deal_value"] == 200


def test_analyze_conversion():
    leads = pd.DataFrame({
        "lead_status": ["Converted", "Lost", "Converted"]
    })

    result = analyze_conversion(leads)

    assert result["total_leads"] == 3
    assert result["converted_leads"] == 2
    assert result["conversion_rate_percent"] == pytest.approx(66.67, abs=0.01)


def test_analyze_channels():
    leads = pd.DataFrame({
        "lead_id": [1, 2, 3, 4],
        "channel": ["Google", "Google", "Email", "Email"],
        "lead_status": ["Lost", "Converted", "Converted", "Converted"],
    })

    sales = pd.DataFrame({
        "lead_id": [2, 3, 4],
        "deal_value": [100, 200, 300],
    })

    result = analyze_channels(leads, sales)

    assert result.loc["Google", "total_leads"] == 2
    assert result.loc["Google", "converted_leads"] == 1
    assert result.loc["Google", "total_revenue"] == 100
    assert result.loc["Email", "total_revenue"] == 500
    assert result.loc["Email", "conversion_rate_percent"] == 100


def test_analyze_monthly_revenue():
    sales = pd.DataFrame({
        "sale_id": [1, 2, 3],
        "deal_value": [100, 200, 300],
        "close_date": pd.to_datetime([
            "2025-01-15",
            "2025-02-15",
            "2025-03-15",
        ]),
    })

    result = analyze_monthly_revenue(sales)

    assert len(result) == 3
    assert result["total_revenue"].tolist() == [100, 200, 300]
    assert result["total_sales"].tolist() == [1, 1, 1]
    assert result["revenue_growth_percent"].iloc[1] == 100


def test_prepare_monthly_data_excludes_incomplete_month():
    sales = pd.DataFrame({
        "sale_id": [1, 2, 3, 4],
        "deal_value": [100, 200, 300, 400],
        "close_date": pd.to_datetime([
            "2025-01-15",
            "2025-02-15",
            "2025-03-15",
            "2025-04-10",
        ]),
    })

    result = prepare_monthly_data(sales)

    assert len(result) == 3
    assert result.tolist() == [100, 200, 300]


def test_evaluate_forecasts():
    actual = pd.Series([100, 200])
    predictions = pd.Series([90, 220])

    result = evaluate_forecasts(actual, predictions)

    assert result["MAE"] == 15
    assert result["RMSE"] == pytest.approx(15.8114, abs=0.001)
    assert result["MAPE_percent"] == 10


def test_forecast_next_month():
    revenue = pd.Series([100, 200, 300])

    result = forecast_next_month(revenue)

    assert result == 200
