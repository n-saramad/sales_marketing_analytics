import pandas as pd

from src.extract_data import extract_all_data


def analyze_channels(leads, sales):
    """Analyze marketing channel performance."""

    channel_leads = (
        leads.groupby("channel")
        .agg(
            total_leads=("lead_id", "count"),
            converted_leads=(
                "lead_status",
                lambda status: (status == "Converted").sum()
            )
        )
    )

    channel_sales = (
        leads[["lead_id", "channel"]]
        .merge(sales[["lead_id", "deal_value"]], on="lead_id", how="inner")
        .groupby("channel")
        .agg(
            total_revenue=("deal_value", "sum"),
            average_deal_value=("deal_value", "mean")
        )
    )

    results = channel_leads.join(channel_sales)

    results["conversion_rate_percent"] = (
        results["converted_leads"] / results["total_leads"] * 100
    )

    return results.sort_values(
        by="total_revenue",
        ascending=False
    )

def main():
    datasets = extract_all_data()

    results = analyze_channels(
        datasets["leads"],
        datasets["sales"]
    )

    print("\nMARKETING CHANNEL ANALYSIS")
    print("=" * 90)

    print(
        results.to_string(
            formatters={
                "total_revenue": "${:,.2f}".format,
                "average_deal_value": "${:,.2f}".format,
                "conversion_rate_percent": "{:.2f}%".format
            }
        )
    )


if __name__ == "__main__":
    main()
