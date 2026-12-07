import pandas as pd

from src.extract_data import extract_all_data


def analyze_sales(sales):
    """Calculate descriptive statistics for sales."""

    sales["deal_value"] = pd.to_numeric(sales["deal_value"])

    statistics = {
        "total_sales": len(sales),
        "total_revenue": sales["deal_value"].sum(),
        "average_deal_value": sales["deal_value"].mean(),
        "median_deal_value": sales["deal_value"].median(),
        "standard_deviation": sales["deal_value"].std(),
        "minimum_deal_value": sales["deal_value"].min(),
        "maximum_deal_value": sales["deal_value"].max(),
    }

    return statistics


def analyze_conversion(leads):
    """Calculate the overall lead conversion rate."""

    total_leads = len(leads)

    converted_leads = (
        leads["lead_status"] == "Converted"
    ).sum()

    conversion_rate = (
        converted_leads / total_leads
    ) * 100 if total_leads else 0

    return {
        "total_leads": total_leads,
        "converted_leads": converted_leads,
        "conversion_rate_percent": conversion_rate,
    }


def main():
    datasets = extract_all_data()

    sales_stats = analyze_sales(datasets["sales"])
    conversion_stats = analyze_conversion(datasets["leads"])

    print("\nSALES STATISTICS")
    print("-" * 40)

    for metric, value in sales_stats.items():
        print(f"{metric}: {value:,.2f}")

    print("\nLEAD CONVERSION STATISTICS")
    print("-" * 40)

    for metric, value in conversion_stats.items():
        print(f"{metric}: {value:,.2f}")


if __name__ == "__main__":
    main()
