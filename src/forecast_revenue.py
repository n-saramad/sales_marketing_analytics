import pandas as pd
import numpy as np

from src.extract_data import extract_all_data
from src.revenue_trends import analyze_monthly_revenue


def prepare_monthly_data(sales):
    """Prepare monthly revenue data and exclude the incomplete month."""

    monthly_revenue = analyze_monthly_revenue(sales)

    # Exclude the month containing the last recorded sale.
    last_month = pd.to_datetime(sales["close_date"]).max().to_period("M")

    monthly_revenue = monthly_revenue[
        monthly_revenue.index.to_period("M") < last_month
    ].copy()

    return monthly_revenue["total_revenue"].astype(float)


def evaluate_forecasts(actual, predictions):
    """Calculate forecast accuracy metrics."""

    errors = actual - predictions

    mae = errors.abs().mean()
    rmse = np.sqrt((errors ** 2).mean())

    nonzero_actual = actual != 0
    mape = (
        (errors[nonzero_actual].abs() / actual[nonzero_actual]).mean()
        * 100
    )

    return {
        "MAE": mae,
        "RMSE": rmse,
        "MAPE_percent": mape,
    }


def compare_forecasts(revenue):
    """Compare naive and three-month moving-average forecasts."""

    train = revenue.iloc[:-3]
    test = revenue.iloc[-3:]

    results = []

    for month, actual in test.items():

        history = revenue.loc[revenue.index < month]

        naive_prediction = history.iloc[-1]

        moving_average_prediction = history.iloc[-3:].mean()

        results.append({
            "month": month,
            "actual_revenue": actual,
            "naive_forecast": naive_prediction,
            "moving_average_forecast": moving_average_prediction,
        })

    comparison = pd.DataFrame(results).set_index("month")

    naive_metrics = evaluate_forecasts(
        comparison["actual_revenue"],
        comparison["naive_forecast"]
    )

    moving_average_metrics = evaluate_forecasts(
        comparison["actual_revenue"],
        comparison["moving_average_forecast"]
    )

    return comparison, naive_metrics, moving_average_metrics


def forecast_next_month(revenue):
    """Forecast the next month using the latest three complete months."""

    return revenue.iloc[-3:].mean()


def main():

    datasets = extract_all_data()

    revenue = prepare_monthly_data(datasets["sales"])

    comparison, naive_metrics, moving_average_metrics = (
        compare_forecasts(revenue)
    )

    print("\nFORECAST COMPARISON")
    print("=" * 80)

    print(comparison.to_string(
        formatters={
            "actual_revenue": "${:,.2f}".format,
            "naive_forecast": "${:,.2f}".format,
            "moving_average_forecast": "${:,.2f}".format,
        }
    ))

    print("\nFORECAST ACCURACY")
    print("=" * 80)

    print("\nNaive Forecast:")
    for metric, value in naive_metrics.items():
        print(f"{metric}: {value:,.2f}")

    print("\nThree-Month Moving Average:")
    for metric, value in moving_average_metrics.items():
        print(f"{metric}: {value:,.2f}")

    next_forecast = forecast_next_month(revenue)

    print("\nNEXT MONTH REVENUE FORECAST")
    print("=" * 80)
    print(f"Forecast for February 2026: ${next_forecast:,.2f}")


if __name__ == "__main__":
    main()
