import matplotlib.pyplot as plt
import pandas as pd

from src.extract_data import extract_all_data


def analyze_response_time_and_conversion(leads):
    """Analyze the relationship between response time and conversion."""

    leads = leads.copy()

    leads["converted"] = (
        leads["lead_status"] == "Converted"
    ).astype(int)

    correlation = leads["response_time_hours"].corr(
        leads["converted"]
    )

    response_bins = pd.cut(
        leads["response_time_hours"],
        bins=[0, 2, 6, 12, 24, 48],
        include_lowest=True
    )

    conversion_by_response = (
        leads.groupby(response_bins, observed=False)
        .agg(
            total_leads=("lead_id", "count"),
            conversion_rate=("converted", "mean")
        )
    )

    conversion_by_response["conversion_rate"] *= 100

    return correlation, conversion_by_response

def analyze_company_size_and_deal_value(leads, sales):
    """Compare deal values across company sizes."""

    sales_by_company = leads[
        ["lead_id", "company_size"]
    ].merge(
        sales[["lead_id", "deal_value"]],
        on="lead_id",
        how="inner"
    )

    results = (
        sales_by_company.groupby("company_size")
        .agg(
            total_sales=("deal_value", "count"),
            average_deal_value=("deal_value", "mean"),
            median_deal_value=("deal_value", "median"),
            total_revenue=("deal_value", "sum")
        )
        .sort_values("average_deal_value", ascending=False)
    )

    return results


def analyze_response_time_and_sales_cycle(leads, sales):
    """Analyze response time versus sales cycle duration."""

    sales_data = leads[
        ["lead_id", "created_date", "response_time_hours"]
    ].merge(
        sales[["lead_id", "close_date"]],
        on="lead_id",
        how="inner"
    )

    sales_data["created_date"] = pd.to_datetime(
        sales_data["created_date"]
    )

    sales_data["close_date"] = pd.to_datetime(
        sales_data["close_date"]
    )

    sales_data["sales_cycle_days"] = (
        sales_data["close_date"] -
        sales_data["created_date"]
    ).dt.days

    correlation = sales_data[
        "response_time_hours"
    ].corr(
        sales_data["sales_cycle_days"]
    )

    return correlation
def create_correlation_charts(response_results, company_results):
    """Create and save correlation analysis charts."""

    # Chart 1: Response time vs conversion rate
    plt.figure(figsize=(9, 5))

    response_results["conversion_rate"].plot(
        kind="bar",
        title="Conversion Rate by Lead Response Time"
    )

    plt.xlabel("Response Time")
    plt.ylabel("Conversion Rate (%)")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("screenshots/response_time_conversion.png")
    plt.close()

    # Chart 2: Company size vs average deal value
    plt.figure(figsize=(9, 5))

    company_results["average_deal_value"].plot(
        kind="bar",
        title="Average Deal Value by Company Size"
    )

    plt.xlabel("Company Size")
    plt.ylabel("Average Deal Value ($)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig("screenshots/company_size_deal_value.png")
    plt.close()

    print("\nCharts saved successfully in screenshots/")

def main():
    datasets = extract_all_data()

    leads = datasets["leads"]
    sales = datasets["sales"]

    # Analysis 1
    conversion_correlation, response_results = (
        analyze_response_time_and_conversion(leads)
    )

    print("\n1. RESPONSE TIME VS CONVERSION")
    print("=" * 60)
    print(f"Correlation: {conversion_correlation:.4f}")
    print("\nConversion rates by response time:")
    print(response_results.round(2).to_string())

    # Analysis 2
    company_results = analyze_company_size_and_deal_value(
        leads, sales
    )
    create_correlation_charts(
    response_results,
    company_results
)
    print("\n2. COMPANY SIZE VS DEAL VALUE")
    print("=" * 60)
    print(
        company_results.to_string(
            formatters={
                "average_deal_value": "${:,.2f}".format,
                "median_deal_value": "${:,.2f}".format,
                "total_revenue": "${:,.2f}".format
            }
        )
    )

    # Analysis 3
    sales_cycle_correlation = (
        analyze_response_time_and_sales_cycle(leads, sales)
    )

    print("\n3. RESPONSE TIME VS SALES CYCLE")
    print("=" * 60)
    print(f"Correlation: {sales_cycle_correlation:.4f}")


if __name__ == "__main__":
    main()
