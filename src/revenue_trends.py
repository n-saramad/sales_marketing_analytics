import pandas as pd
import matplotlib.pyplot as plt

from src.extract_data import extract_all_data


def analyze_monthly_revenue(sales):
    """Calculate monthly sales and revenue trends."""

    sales = sales.copy()

    sales["deal_value"] = pd.to_numeric(
        sales["deal_value"],
        errors="raise"
    )

    sales["close_date"] = pd.to_datetime(
        sales["close_date"]
    )

    monthly_revenue = (
        sales.set_index("close_date")
        .resample("MS")
        .agg(
            total_sales=("sale_id", "count"),
            total_revenue=("deal_value", "sum"),
            average_deal_value=("deal_value", "mean")
        )
    )

    monthly_revenue["previous_month_revenue"] = (
        monthly_revenue["total_revenue"].shift(1)
    )

    monthly_revenue["revenue_growth_percent"] = (
        (
            monthly_revenue["total_revenue"]
            - monthly_revenue["previous_month_revenue"]
        )
        / monthly_revenue["previous_month_revenue"]
    ) * 100

    return monthly_revenue

def create_revenue_chart(monthly_revenue):
    """Create and save a monthly revenue chart."""

    plt.figure(figsize=(11, 6))

    monthly_revenue["total_revenue"].plot(
        kind="line",
        marker="o",
        title="Monthly Revenue Trend"
    )

    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("screenshots/monthly_revenue_trend.png")
    plt.close()

    print("\nRevenue chart saved successfully.")


def main():
    datasets = extract_all_data()

    sales = datasets["sales"]

    monthly_revenue = analyze_monthly_revenue(sales)

    print("\nMONTHLY REVENUE ANALYSIS")
    print("=" * 90)

    print(
        monthly_revenue.to_string(
            formatters={
                "total_revenue": "${:,.2f}".format,
                "average_deal_value": "${:,.2f}".format,
                "previous_month_revenue": (
                    lambda value: (
                        f"${value:,.2f}" if pd.notna(value) else "N/A"
                    )
                ),
                "revenue_growth_percent": (
                    lambda value: (
                        f"{value:.2f}%" if pd.notna(value) else "N/A"
                    )
                )
            }
        )
    )

    create_revenue_chart(monthly_revenue)


if __name__ == "__main__":
    main()

