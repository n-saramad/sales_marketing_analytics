import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Marketing campaigns
campaigns = [
    ("C001", "Google Search - Brand", "Google Ads", 12000),
    ("C002", "Google Search - Generic", "Google Ads", 18000),
    ("C003", "Facebook - Awareness", "Meta Ads", 9000),
    ("C004", "LinkedIn - B2B", "LinkedIn", 15000),
    ("C005", "Organic Search", "Organic", 0),
    ("C006", "Email Campaign", "Email", 3000),
    ("C007", "Referral Program", "Referral", 2000),
    ("C008", "Facebook - Retargeting", "Meta Ads", 7000),
    ("C009", "Google Display", "Google Ads", 8000),
    ("C010", "LinkedIn - Retargeting", "LinkedIn", 6000),
]

channels = {
    "Google Ads": 0.18,
    "Meta Ads": 0.10,
    "LinkedIn": 0.20,
    "Organic": 0.16,
    "Email": 0.22,
    "Referral": 0.28,
}

sales_reps = ["Alex", "Sarah", "David", "Emma", "Michael"]
regions = ["Quebec", "Ontario", "Alberta", "British Columbia"]
company_sizes = ["Small", "Medium", "Large"]

start_date = date(2025, 1, 1)

# Generate campaign records
with open(DATA_DIR / "campaigns.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "campaign_id", "campaign_name", "channel", "campaign_spend"
    ])
    writer.writerows(campaigns)

# Generate leads and sales
leads = []
sales = []

for i in range(1, 5001):
    campaign = random.choice(campaigns)
    campaign_id = campaign[0]
    channel = campaign[2]

    created_date = start_date + timedelta(days=random.randint(0, 364))

    response_time = round(random.uniform(0.2, 48), 2)

    conversion_probability = channels[channel]

    # Faster responses improve conversion probability
    if response_time < 2:
        conversion_probability += 0.08

    converted = random.random() < conversion_probability

    lead_status = (
        "Converted" if converted
        else random.choice(["New", "Contacted", "Qualified", "Lost"])
    )

    lead_id = f"L{i:05d}"
    sales_rep = random.choice(sales_reps)

    conversion_date = ""
    if converted:
        conversion_date = (
            created_date + timedelta(days=random.randint(3, 45))
        ).isoformat()

        sales.append([
            f"S{len(sales) + 1:05d}",
            lead_id,
            sales_rep,
            conversion_date,
            round(random.uniform(1000, 15000), 2),
        ])

    leads.append([
        lead_id,
        created_date.isoformat(),
        channel,
        campaign_id,
        random.choice(regions),
        random.choice(company_sizes),
        lead_status,
        sales_rep,
        response_time,
        random.choice(["A", "B"]),
        conversion_date,
    ])

# Save leads
with open(DATA_DIR / "marketing_leads.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "lead_id", "created_date", "channel", "campaign_id",
        "region", "company_size", "lead_status", "sales_rep",
        "response_time_hours", "experiment_group", "conversion_date"
    ])
    writer.writerows(leads)

# Save sales
with open(DATA_DIR / "sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "sale_id", "lead_id", "sales_rep", "close_date", "deal_value"
    ])
    writer.writerows(sales)

print("Data generation completed.")
print(f"Campaigns: {len(campaigns)}")
print(f"Leads: {len(leads)}")
print(f"Sales: {len(sales)}")
