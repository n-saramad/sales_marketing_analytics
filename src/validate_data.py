import csv
from pathlib import Path
from datetime import date
import math

BASE_DIR =Path(__file__).resolve().parent.parent
DATA_DIR =BASE_DIR/"data"

with open(DATA_DIR/"marketing_leads.csv", "r", newline="") as file:
	reader= csv.DictReader(file)
	leads= list(reader)

with open(DATA_DIR/ "sales.csv", "r", newline="") as file:
    reader= csv.DictReader(file)
    sales= list(reader)

with open(DATA_DIR / "campaigns.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    campaigns = list(reader)

lead_ids = [lead["lead_id"] for lead in leads]

if len(lead_ids) == len(set(lead_ids)):
    print("PASS: No duplicate lead IDs.")
else:
    print("FAIL: Duplicate lead IDs found.")

missing_lead_ids = [
    lead for lead in leads
    if not lead["lead_id"].strip()
]

if not missing_lead_ids:
    print("PASS: No missing lead IDs.")
else:
    print(f"FAIL: {len(missing_lead_ids)} leads have missing IDs.")

lead_id_set = set(lead_ids)

invalid_sales = [
    sale for sale in sales
    if sale["lead_id"] not in lead_id_set
]

if not invalid_sales:
    print("PASS: All sales reference existing leads.")
else:
    print(f"FAIL: {len(invalid_sales)} sales reference missing leads.")

sale_lead_ids = {sale["lead_id"] for sale in sales}

converted_lead_ids = {
    lead["lead_id"]
    for lead in leads
    if lead["lead_status"] == "Converted"
}

converted_without_sales = converted_lead_ids - sale_lead_ids

non_converted_with_sales = sale_lead_ids - converted_lead_ids

if not converted_without_sales:
    print("PASS: All converted leads have corresponding sales.")
else:
    print(f"FAIL: {len(converted_without_sales)} converted leads have no sales.")

if not non_converted_with_sales:
    print("PASS: No non-converted leads have sales.")
else:
    print(f"FAIL: {len(non_converted_with_sales)} non-converted leads have sales.")

sale_ids = [sale["sale_id"] for sale in sales]

if len(sale_ids) == len(set(sale_ids)):
    print("PASS: No duplicate sale IDs.")
else:
    print("FAIL: Duplicate sale IDs found.")

missing_sale_ids = [
    sale for sale in sales
    if not sale["sale_id"].strip()
]

if not missing_sale_ids:
    print("PASS: No missing sale IDs.")
else:
    print(f"FAIL: {len(missing_sale_ids)} sales have missing IDs.")

invalid_deal_values = [
    sale for sale in sales
    if float(sale["deal_value"]) <= 0
]

if not invalid_deal_values:
    print("PASS: All deal values are positive.")
else:
    print(f"FAIL: {len(invalid_deal_values)} sales have invalid deal values.")

invalid_response_times = [
    lead for lead in leads
    if float(lead["response_time_hours"]) < 0
]

if not invalid_response_times:
    print("PASS: All response times are nonnegative.")
else:
    print(f"FAIL: {len(invalid_response_times)} leads have invalid response times.")

valid_statuses = {"New", "Contacted", "Qualified", "Lost", "Converted"}

invalid_statuses = [
    lead for lead in leads
    if lead["lead_status"] not in valid_statuses
]

if not invalid_statuses:
    print("PASS: All lead statuses are valid.")
else:
    print(f"FAIL: {len(invalid_statuses)} leads have invalid statuses.")

invalid_created_dates = []

for lead in leads:
    try:
        date.fromisoformat(lead["created_date"])
    except ValueError:
        invalid_created_dates.append(lead)

if not invalid_created_dates:
    print("PASS: All lead creation dates are valid.")
else:
    print(f"FAIL: {len(invalid_created_dates)} leads have invalid creation dates.")


invalid_conversion_date=[]

for lead in leads:
    if lead["lead_status"]=="Converted":
        try:
            date.fromisoformat(lead["conversion_date"])
        except ValueError:
            invalid_conversion_date.append(lead)

if not invalid_conversion_date:
    print("PASS: All conversion dates for converted leads are valid.")
else:
    print(f"FAIL: {len(invalid_conversion_date)} converted leads have invalid conversion dates.")

invalid_close_dates = []

for sale in sales:
    try:
        date.fromisoformat(sale["close_date"])
    except ValueError:
        invalid_close_dates.append(sale)

if not invalid_close_dates:
    print("PASS: All sales closing dates are valid.")
else:
    print(f"FAIL: {len(invalid_close_dates)} sales have invalid closing dates.")

lead_creation_dates = {
    lead["lead_id"]: date.fromisoformat(lead["created_date"])
    for lead in leads
}

invalid_date_relationships = []

for sale in sales:
    created_date = lead_creation_dates[sale["lead_id"]]
    close_date = date.fromisoformat(sale["close_date"])

    if close_date < created_date:
        invalid_date_relationships.append(sale)

if not invalid_date_relationships:
    print("PASS: All sales closing dates are on or after lead creation dates.")
else:
    print(f"FAIL: {len(invalid_date_relationships)} sales have closing dates before lead creation dates.")

lead_conversion_dates = {
    lead["lead_id"]: date.fromisoformat(lead["conversion_date"])
    for lead in leads
    if lead["lead_status"] == "Converted"
}

mismatched_dates = []

for sale in sales:
    conversion_date = lead_conversion_dates[sale["lead_id"]]
    close_date = date.fromisoformat(sale["close_date"])

    if conversion_date != close_date:
        mismatched_dates.append(sale)

if not mismatched_dates:
    print("PASS: All conversion dates match their sales closing dates.")
else:
    print(f"FAIL: {len(mismatched_dates)} sales have mismatched conversion and closing dates.")

campaign_ids = {
    campaign["campaign_id"]
    for campaign in campaigns
}

invalid_campaign_references = [
    lead for lead in leads
    if lead["campaign_id"] not in campaign_ids
]

if not invalid_campaign_references:
    print("PASS: All leads reference existing campaigns.")
else:
    print(f"FAIL: {len(invalid_campaign_references)} leads reference missing campaigns.")

campaign_id_list = [campaign["campaign_id"] for campaign in campaigns]

if len(campaign_id_list) == len(set(campaign_id_list)):
    print("PASS: No duplicate campaign IDs.")
else:
    print("FAIL: Duplicate campaign IDs found.")

missing_campaign_ids = [
    campaign for campaign in campaigns
    if not campaign["campaign_id"].strip()
]

if not missing_campaign_ids:
    print("PASS: No missing campaign IDs.")
else:
    print(f"FAIL: {len(missing_campaign_ids)} campaigns have missing IDs.")

invalid_budgets = [
    campaign for campaign in campaigns
    if float(campaign["campaign_spend"]) < 0
]

if not invalid_budgets:
    print("PASS: All campaign budgets are nonnegative.")
else:
    print(f"FAIL: {len(invalid_budgets)} campaigns have negative budgets.")

invalid_budget_values = []

for campaign in campaigns:
    try:
        float(campaign["campaign_spend"])
    except ValueError:
        invalid_budget_values.append(campaign)

if not invalid_budget_values:
    print("PASS: All campaign budgets are numeric.")
else:
    print(f"FAIL: {len(invalid_budget_values)} campaigns have nonnumeric budgets.")

missing_campaign_names = [
    campaign for campaign in campaigns
    if not campaign["campaign_name"].strip()
]

if not missing_campaign_names:
    print("PASS: No missing campaign names.")
else:
    print(f"FAIL: {len(missing_campaign_names)} campaigns have missing names.")

valid_channels = {
    "Google Ads",
    "Meta Ads",
    "LinkedIn",
    "Organic",
    "Email",
    "Referral"
}

invalid_channels = [
    campaign for campaign in campaigns
    if campaign["channel"] not in valid_channels
]

if not invalid_channels:
    print("PASS: All campaign channels are valid.")
else:
    print(f"FAIL: {len(invalid_channels)} campaigns have invalid channels.")

invalid_response_time_values = []

for lead in leads:
    try:
        float(lead["response_time_hours"])
    except ValueError:
        invalid_response_time_values.append(lead)

if not invalid_response_time_values:
    print("PASS: All response times are numeric.")
else:
    print(f"FAIL: {len(invalid_response_time_values)} leads have nonnumeric response times.")

invalid_deal_value_types = []

for sale in sales:
    try:
        float(sale["deal_value"])
    except ValueError:
        invalid_deal_value_types.append(sale)

if not invalid_deal_value_types:
    print("PASS: All deal values are numeric.")
else:
    print(f"FAIL: {len(invalid_deal_value_types)} sales have nonnumeric deal values.")

non_finite_budgets = []

for campaign in campaigns:
    budget = float(campaign["campaign_spend"])

    if not math.isfinite(budget):
        non_finite_budgets.append(campaign)

if not non_finite_budgets:
    print("PASS: All campaign budgets are finite.")
else:
    print(f"FAIL: {len(non_finite_budgets)} campaigns have non-finite budgets.")

non_finite_deal_values = []

for sale in sales:
    deal_value = float(sale["deal_value"])

    if not math.isfinite(deal_value):
        non_finite_deal_values.append(sale)

if not non_finite_deal_values:
    print("PASS: All deal values are finite.")
else:
    print(f"FAIL: {len(non_finite_deal_values)} sales have non-finite deal values.")

sale_lead_id_list = [sale["lead_id"] for sale in sales]

if len(sale_lead_id_list) == len(set(sale_lead_id_list)):
    print("PASS: Each lead has at most one sale.")
else:
    print("FAIL: Some leads have multiple sales.")
