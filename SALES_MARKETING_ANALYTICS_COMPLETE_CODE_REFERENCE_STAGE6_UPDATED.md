# Sales & Marketing Analytics --- Code Reference Handbook

**Project:** `sales_marketing_analytics`\
**Repository:** `n-saramad/sales_marketing_analytics`\
**Working directory:** `~/Project0/sales_marketing_analytics`\
**Environment:** WSL Ubuntu + Conda environment `python-dev`\
**Current Git branch:** `master`

Original Sections 1--46 retained and updated with the Power BI implementation progress recorded on December 8, 2026. This handbook is designed as a
searchable, practical reference. Each topic explains what a command or
validation does and places the relevant code directly underneath it.

> **Status note:** The Python validation checks below reflect the checks
> developed in our conversation. Checks 1--19 were reported as passing
> (Check 18 and 19 were verbally confirmed); later checks were added but
> not all outputs were shared. Run the full script to confirm the
> current result. The snippets are reference patterns and should be
> integrated carefully into the existing `src/validate_data.py`, not
> pasted repeatedly as duplicate code.

------------------------------------------------------------------------

# Table of Contents

1.  [Project Overview and Folder
    Structure](#1-project-overview-and-folder-structure)
2.  [Terminal and Conda Commands](#2-terminal-and-conda-commands)
3.  [Git and GitHub Command
    Reference](#3-git-and-github-command-reference)
4.  [Python Data Generation](#4-python-data-generation)
5.  [Python Validation --- Setup and CSV
    Loading](#5-python-validation--setup-and-csv-loading)
6.  [Lead Data Validations](#6-lead-data-validations)
    -   [6.1 Duplicate lead IDs](#61-check-for-duplicate-lead-ids)
    -   [6.2 Missing lead IDs](#62-check-for-missing-lead-ids)
    -   [6.3 Valid lead statuses](#63-check-valid-lead-statuses)
    -   [6.4 Nonnegative response
        times](#64-check-nonnegative-response-times)
    -   [6.5 Numeric response times](#65-check-numeric-response-times)
    -   [6.6 Valid lead creation
        dates](#66-check-valid-lead-creation-dates)
    -   [6.7 Valid conversion dates](#67-check-valid-conversion-dates)
7.  [Sales Data Validations](#7-sales-data-validations)
    -   [7.1 Sales reference existing
        leads](#71-check-sales-reference-existing-leads)
    -   [7.2 Converted leads have
        sales](#72-check-converted-leads-have-sales)
    -   [7.3 Non-converted leads have no
        sales](#73-check-non-converted-leads-have-no-sales)
    -   [7.4 Duplicate sale IDs](#74-check-duplicate-sale-ids)
    -   [7.5 Missing sale IDs](#75-check-missing-sale-ids)
    -   [7.6 Positive deal values](#76-check-positive-deal-values)
    -   [7.7 Numeric deal values](#77-check-numeric-deal-values)
    -   [7.8 Finite deal values](#78-check-finite-deal-values)
    -   [7.9 Valid closing dates](#79-check-valid-closing-dates)
    -   [7.10 Closing date is not before lead
        creation](#710-check-closing-date-is-not-before-lead-creation)
    -   [7.11 Conversion date matches closing
        date](#711-check-conversion-date-matches-closing-date)
    -   [7.12 At most one sale per
        lead](#712-check-at-most-one-sale-per-lead)
8.  [Campaign Data Validations](#8-campaign-data-validations)
    -   [8.1 Leads reference existing
        campaigns](#81-check-leads-reference-existing-campaigns)
    -   [8.2 Duplicate campaign IDs](#82-check-duplicate-campaign-ids)
    -   [8.3 Missing campaign IDs](#83-check-missing-campaign-ids)
    -   [8.4 Nonnegative campaign
        budgets](#84-check-nonnegative-campaign-budgets)
    -   [8.5 Numeric campaign
        budgets](#85-check-numeric-campaign-budgets)
    -   [8.6 Finite campaign budgets](#86-check-finite-campaign-budgets)
    -   [8.7 Missing campaign names](#87-check-missing-campaign-names)
    -   [8.8 Unique campaign names](#88-check-unique-campaign-names)
    -   [8.9 Valid marketing
        channels](#89-check-valid-marketing-channels)
9.  [Python Concepts Used in the Validation
    Code](#9-python-concepts-used-in-the-validation-code)
10. [Git Workflow for Saving Project
    Progress](#10-git-workflow-for-saving-project-progress)
11. [Python, PostgreSQL, and SQL --- Which Tool Does
    What?](#11-python-postgresql-and-sql--which-tool-does-what)
12. [SQL Validation Examples for the Database
    Stage](#12-sql-validation-examples-for-the-database-stage)
13. [Business Terms and Metrics](#13-business-terms-and-metrics)
14. [Troubleshooting](#14-troubleshooting)
15. [Project Status and Next Steps](#15-project-status-and-next-steps)
16. [PostgreSQL Installation and
    Configuration](#16-postgresql-installation-and-configuration)
17. [Database Creation and User
    Setup](#17-database-creation-and-user-setup)
18. [Database Schema --- Complete Table
    Definitions](#18-database-schema--complete-table-definitions)
19. [Python Environment Variables and Database
    Connection](#19-python-environment-variables-and-database-connection)
20. [Loading CSV Files into
    PostgreSQL](#20-loading-csv-files-into-postgresql)
21. [Verifying the Imported Data](#21-verifying-the-imported-data)
22. [SQL Data Quality Checks --- Actual Project
    Tables](#22-sql-data-quality-checks--actual-project-tables)
23. [Python Module Execution and Import-Path
    Troubleshooting](#23-python-module-execution-and-import-path-troubleshooting)
24. [Updated Project Status and Next
    Steps](#24-updated-project-status-and-next-steps)
25. [SQL Analytics Query Patterns](#25-sql-analytics-query-patterns)
26. [Marketing KPIs --- CPL, CAC, and Spend-Based
    Return](#26-marketing-kpis--cpl-cac-and-spend-based-return)
27. [Sales Funnel and Sales Representative
    Analysis](#27-sales-funnel-and-sales-representative-analysis)
28. [Revenue and Time-Based
    Analysis](#28-revenue-and-time-based-analysis)
29. [Python Analysis with Pandas](#29-python-analysis-with-pandas)
30. [A/B Testing and Statistical
    Analysis](#30-ab-testing-and-statistical-analysis)
31. [Revenue Forecasting](#31-revenue-forecasting)
32. [API Data Retrieval Reference
    Template](#32-api-data-retrieval-reference-template)
33. [Power BI Data Model and DAX
    Reference](#33-power-bi-data-model-and-dax-reference)
34. [Testing, Debugging, and
    Reproducibility](#34-testing-debugging-and-reproducibility)
35. [GitHub Publication and Final Project
    Checklist](#35-github-publication-and-final-project-checklist)
36. [Advertising Spend vs. Marketing Spend](#36-advertising-spend-vs-marketing-spend)
37. [Marketing Channels and Activity Classification](#37-marketing-channels-and-activity-classification)
38. [Business KPI Dictionary and Formulas](#38-business-kpi-dictionary-and-formulas)
39. [SQL Marketing Performance by Channel](#39-sql-marketing-performance-by-channel)
40. [SQL Sales Representative Performance](#40-sql-sales-representative-performance)
41. [SQL Response Time vs. Conversion Rate](#41-sql-response-time-vs-conversion-rate)
42. [SQL Regional Performance](#42-sql-regional-performance)
43. [SQL Company Size Performance](#43-sql-company-size-performance)
44. [SQL Campaign Performance](#44-sql-campaign-performance)
45. [SQL Monthly Sales and Revenue Trends](#45-sql-monthly-sales-and-revenue-trends)
46. [KPI Interpretation, Limitations, and Reporting Rules](#46-kpi-interpretation-limitations-and-reporting-rules)
47. [Power BI Stage 6 Implementation Log](#47-power-bi-stage-6-implementation-log)

------------------------------------------------------------------------

# 1. Project Overview and Folder Structure

The project is a synthetic sales and marketing analytics portfolio
project. It is intended to demonstrate data preparation, validation,
database design, SQL analysis, Python analysis, and Power BI reporting.

``` text
sales_marketing_analytics/
├── data/
│   ├── campaigns.csv
│   ├── marketing_leads.csv
│   └── sales.csv
├── database/
├── powerbi/
├── screenshots/
├── src/
│   ├── data_generator.py
│   └── validate_data.py
├── tests/
├── .gitignore
└── README.md
```

Some directories are reserved for later stages and may currently be
empty.

## Planned seven stages

1.  Project setup and Git baseline
2.  Generate and prepare datasets
3.  PostgreSQL database and validation
4.  SQL sales and marketing analytics
5.  Python statistical analysis and forecasting
6.  Power BI dashboards
7.  Testing, documentation, and GitHub publication

------------------------------------------------------------------------

# 2. Terminal and Conda Commands

Run these commands from the WSL Ubuntu terminal.

## Go to the project directory

``` bash
cd ~/Project0/sales_marketing_analytics
```

## Display the current directory

``` bash
pwd
```

## List files, including hidden files

``` bash
ls -la
```

## Find files in the project

``` bash
find . -maxdepth 3 -type f -not -path './.git/*'
```

## Activate the Conda environment

``` bash
conda activate python-dev
```

## Check the Python version

``` bash
python --version
```

## Run the data generator

``` bash
python src/data_generator.py
```

## Run the validation script

``` bash
python src/validate_data.py
```

**Important:** Include `.py` in the script name.
`python src/validate_data` is not the correct filename.

------------------------------------------------------------------------

# 3. Git and GitHub Command Reference

Git stores the history of changes to the project. A commit is a
checkpoint in the local repository. Pushing sends local commits to
GitHub.

## Check the current Git status

``` bash
git status
```

Use this to see modified files, untracked files, staged changes, and
whether the working tree is clean.

## Stage all project changes

``` bash
git add .
```

## Stage one specific file

``` bash
git add src/validate_data.py
```

## Commit staged changes

``` bash
git commit -m "Add CSV data validation checks"
```

A commit saves the staged changes in local Git history.

## View commit history

``` bash
git log --oneline
```

## Check the GitHub remote

``` bash
git remote -v
```

## Push the first time and set upstream

``` bash
git push -u origin master
```

## Push later commits

``` bash
git push
```

## See files tracked by Git

``` bash
git ls-files
```

## View `.gitignore`

``` bash
cat .gitignore
```

## Typical workflow after making changes

``` bash
git status
git add .
git commit -m "Describe the change"
git push
```

## Common `.gitignore` entries

``` gitignore
__pycache__/
*.pyc
.env
.venv/
.ipynb_checkpoints/
```

Do not commit `.env` files containing passwords, tokens, or other
secrets. Use `.env.example` with placeholder values when documenting
required environment variables.

### Git vocabulary

  Term                Meaning
  ------------------- ---------------------------------------------
  Working directory   The project files currently being edited
  Staging area        The changes selected using `git add`
  Commit              A checkpoint in local Git history
  Repository          Project files plus Git history
  Remote              A linked repository, such as GitHub
  Push                Send local commits to the remote repository
  Pull                Fetch and integrate remote changes
  `.gitignore`        Rules for files Git should ignore

**Remember the difference:** - Saving a file saves the edit to disk. -
`git commit` records staged changes in local Git history. - `git push`
sends committed changes to GitHub.

------------------------------------------------------------------------

# 4. Python Data Generation

The synthetic data generator is:

``` text
src/data_generator.py
```

Run it from the project root:

``` bash
python src/data_generator.py
```

## Generated datasets

  CSV file                  Rows excluding header What it contains
  ----------------------- ----------------------- --------------------------------------------
  `campaigns.csv`                              10 Marketing campaign definitions and budgets
  `marketing_leads.csv`                     5,000 Generated potential customers/leads
  `sales.csv`                                 909 Sales associated with converted leads

Expected line counts including the header: - `campaigns.csv`: 11 -
`marketing_leads.csv`: 5,001 - `sales.csv`: 910

Observed simulated conversion rate:

``` text
909 / 5000 = 18.18%
```

This is a result of the synthetic generator. It is not a real-world
industry benchmark.

## Business relationship between the datasets

``` text
Campaign  →  Lead  →  Sale  →  Revenue
```

-   `campaigns.csv` defines marketing campaigns.
-   `marketing_leads.csv` stores all leads.
-   `sales.csv` stores successful sales only.
-   `lead_id` connects a sale to the lead that generated it.

A lead is generally a person or organization with identifiable interest
and a way for the company to follow up. A website click alone is not
necessarily a lead.

## Synthetic-data assumptions to document

-   The data is synthetic, not real customer or campaign data.
-   The generator adds an 8-percentage-point conversion boost when
    response time is under two hours. This is an arbitrary simulation
    assumption, not a verified industry statistic.
-   Non-converted statuses are assigned synthetically and do not
    necessarily represent a sequential sales funnel.
-   A/B experiment groups are randomly assigned. No treatment effect was
    intentionally designed, so do not claim an A/B test result without
    improving the experiment design.
-   Campaign budgets are campaign-level amounts, not daily or monthly
    spend allocations. Use care when calculating time-based CPL, CAC, or
    ROI.
-   Email and Referral are marketing channels/initiatives, not paid
    advertising platforms.
-   In the current synthetic data, `conversion_date` and `close_date`
    are generated to represent the same event. In a real business, these
    dates can represent different events.

------------------------------------------------------------------------

# 5. Python Validation --- Setup and CSV Loading

All current CSV validation checks are being developed in:

``` text
src/validate_data.py
```

Run the checks:

``` bash
python src/validate_data.py
```

## Imports

Place these imports at the top of the file:

``` python
import csv
import math
from datetime import date
from pathlib import Path
```

  -----------------------------------------------------------------------
  Import                              Why it is used
  ----------------------------------- -----------------------------------
  `csv`                               Read CSV files

  `math`                              Check for finite numbers such as
                                      excluding `NaN` and `Infinity`

  `date`                              Parse and compare dates

  `Path`                              Build file paths safely
  -----------------------------------------------------------------------

## Build paths relative to the project

``` python
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
```

`__file__` refers to the current Python file. `parent.parent` moves from
`src/` to the project root. `DATA_DIR` then points to the `data/`
folder.

## Load the three CSV files

``` python
with open(DATA_DIR / "marketing_leads.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    leads = list(reader)

with open(DATA_DIR / "sales.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    sales = list(reader)

with open(DATA_DIR / "campaigns.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    campaigns = list(reader)
```

`csv.DictReader` reads each CSV row as a dictionary. The column headers
become dictionary keys, so a row can be accessed like this:

``` python
lead["lead_id"]
lead["created_date"]
lead["campaign_id"]
```

------------------------------------------------------------------------

# 6. Lead Data Validations

The following examples use the `leads` list loaded from
`marketing_leads.csv`.

## 6.1 Check for duplicate lead IDs

**Purpose:** Every lead should have a unique `lead_id`.

``` python
lead_ids = [lead["lead_id"] for lead in leads]

if len(lead_ids) == len(set(lead_ids)):
    print("PASS: No duplicate lead IDs.")
else:
    print("FAIL: Duplicate lead IDs found.")
```

**Concept:** `set()` keeps unique values. If the list has more items
than its set, duplicates exist.

## 6.2 Check for missing lead IDs

**Purpose:** Every lead must have an ID.

``` python
missing_lead_ids = [
    lead for lead in leads
    if not lead["lead_id"].strip()
]

if not missing_lead_ids:
    print("PASS: No missing lead IDs.")
else:
    print(f"FAIL: {len(missing_lead_ids)} leads have missing IDs.")
```

**Concept:** `.strip()` removes surrounding whitespace. An empty string
after stripping is treated as missing.

## 6.3 Check valid lead statuses

**Purpose:** Ensure every status belongs to the approved set.

``` python
valid_statuses = {"New", "Contacted", "Qualified", "Lost", "Converted"}

invalid_statuses = [
    lead for lead in leads
    if lead["lead_status"] not in valid_statuses
]

if not invalid_statuses:
    print("PASS: All lead statuses are valid.")
else:
    print(f"FAIL: {len(invalid_statuses)} leads have invalid statuses.")
```

The allowed values must match the project's business rules and
generator.

## 6.4 Check nonnegative response times

**Purpose:** A response time cannot be negative.

``` python
invalid_response_times = [
    lead for lead in leads
    if float(lead["response_time_hours"]) < 0
]

if not invalid_response_times:
    print("PASS: All response times are nonnegative.")
else:
    print(f"FAIL: {len(invalid_response_times)} leads have invalid response times.")
```

**Note:** This simple version assumes the value can already be converted
to a float. The robust version later in this guide combines parsing and
range checks to prevent malformed text from crashing the script.

## 6.5 Check numeric response times

**Purpose:** Ensure response-time values can be converted to numbers.

``` python
invalid_response_time_values = []

for lead in leads:
    try:
        float(lead["response_time_hours"])
    except ValueError:
        invalid_response_time_values.append(lead)

if not invalid_response_time_values:
    print("PASS: All response times are numeric.")
else:
    print(
        f"FAIL: {len(invalid_response_time_values)} "
        "leads have nonnumeric response times."
    )
```

Examples: - `"1.5"` → numeric - `"24"` → numeric - `"abc"` → not
numeric - `""` → not numeric

## 6.6 Check valid lead creation dates

**Purpose:** Every `created_date` must be a real date in ISO format
(`YYYY-MM-DD`).

``` python
invalid_created_dates = []

for lead in leads:
    try:
        date.fromisoformat(lead["created_date"])
    except ValueError:
        invalid_created_dates.append(lead)

if not invalid_created_dates:
    print("PASS: All lead creation dates are valid.")
else:
    print(
        f"FAIL: {len(invalid_created_dates)} "
        "leads have invalid creation dates."
    )
```

`date.fromisoformat()` parses an ISO-formatted date string into a Python
`date` object. It also rejects impossible dates such as `2025-02-30`.

## 6.7 Check valid conversion dates

**Purpose:** Every converted lead should have a valid conversion date.

``` python
invalid_conversion_dates = []

for lead in leads:
    if lead["lead_status"] == "Converted":
        try:
            date.fromisoformat(lead["conversion_date"])
        except ValueError:
            invalid_conversion_dates.append(lead)

if not invalid_conversion_dates:
    print("PASS: All conversion dates for converted leads are valid.")
else:
    print(
        f"FAIL: {len(invalid_conversion_dates)} "
        "converted leads have invalid conversion dates."
    )
```

This check is limited to converted leads because a non-converted lead
should not have a conversion date under the current data model.

------------------------------------------------------------------------

# 7. Sales Data Validations

The following examples use the `sales` list loaded from `sales.csv`.

## 7.1 Check sales reference existing leads

**Purpose:** Every sale's `lead_id` must exist in `marketing_leads.csv`.

``` python
lead_id_set = set(lead_ids)

invalid_sales = [
    sale for sale in sales
    if sale["lead_id"] not in lead_id_set
]

if not invalid_sales:
    print("PASS: All sales reference existing leads.")
else:
    print(f"FAIL: {len(invalid_sales)} sales reference missing leads.")
```

This is a referential-integrity check between two CSV files.

## 7.2 Check converted leads have sales

**Purpose:** Every converted lead should have a corresponding sale in
the current synthetic model.

``` python
sale_lead_ids = {sale["lead_id"] for sale in sales}

converted_lead_ids = {
    lead["lead_id"]
    for lead in leads
    if lead["lead_status"] == "Converted"
}

converted_without_sales = converted_lead_ids - sale_lead_ids

if not converted_without_sales:
    print("PASS: All converted leads have corresponding sales.")
else:
    print(
        f"FAIL: {len(converted_without_sales)} "
        "converted leads have no sales."
    )
```

`A - B` for sets returns values that are in set A but not in set B.

## 7.3 Check non-converted leads have no sales

**Purpose:** Under the current data model, a lead that is not converted
should not have a sale.

``` python
non_converted_with_sales = sale_lead_ids - converted_lead_ids

if not non_converted_with_sales:
    print("PASS: No non-converted leads have sales.")
else:
    print(
        f"FAIL: {len(non_converted_with_sales)} "
        "non-converted leads have sales."
    )
```

## 7.4 Check duplicate sale IDs

**Purpose:** Every `sale_id` must be unique.

``` python
sale_ids = [sale["sale_id"] for sale in sales]

if len(sale_ids) == len(set(sale_ids)):
    print("PASS: No duplicate sale IDs.")
else:
    print("FAIL: Duplicate sale IDs found.")
```

## 7.5 Check missing sale IDs

**Purpose:** Every sales record must have a non-empty `sale_id`.

``` python
missing_sale_ids = [
    sale for sale in sales
    if not sale["sale_id"].strip()
]

if not missing_sale_ids:
    print("PASS: No missing sale IDs.")
else:
    print(f"FAIL: {len(missing_sale_ids)} sales have missing IDs.")
```

## 7.6 Check positive deal values

**Purpose:** A sale's deal value must be greater than zero.

``` python
invalid_deal_values = [
    sale for sale in sales
    if float(sale["deal_value"]) <= 0
]

if not invalid_deal_values:
    print("PASS: All deal values are positive.")
else:
    print(f"FAIL: {len(invalid_deal_values)} sales have invalid deal values.")
```

**Note:** This simple version assumes deal values are numeric. Use the
robust numeric-validation pattern in Section 9 for malformed input.

## 7.7 Check numeric deal values

**Purpose:** Ensure each deal value can be converted to a number.

``` python
invalid_deal_value_types = []

for sale in sales:
    try:
        float(sale["deal_value"])
    except ValueError:
        invalid_deal_value_types.append(sale)

if not invalid_deal_value_types:
    print("PASS: All deal values are numeric.")
else:
    print(
        f"FAIL: {len(invalid_deal_value_types)} "
        "sales have nonnumeric deal values."
    )
```

## 7.8 Check finite deal values

**Purpose:** Reject values such as `NaN`, `Infinity`, and `-Infinity`.

``` python
non_finite_deal_values = []

for sale in sales:
    deal_value = float(sale["deal_value"])

    if not math.isfinite(deal_value):
        non_finite_deal_values.append(sale)

if not non_finite_deal_values:
    print("PASS: All deal values are finite.")
else:
    print(
        f"FAIL: {len(non_finite_deal_values)} "
        "sales have non-finite deal values."
    )
```

`math.isfinite()` returns `True` for ordinary finite numbers and `False`
for `NaN` or infinity.

## 7.9 Check valid sales closing dates

**Purpose:** Every `close_date` must be a real ISO date.

``` python
invalid_close_dates = []

for sale in sales:
    try:
        date.fromisoformat(sale["close_date"])
    except ValueError:
        invalid_close_dates.append(sale)

if not invalid_close_dates:
    print("PASS: All sales closing dates are valid.")
else:
    print(
        f"FAIL: {len(invalid_close_dates)} "
        "sales have invalid closing dates."
    )
```

## 7.10 Check closing date is not before lead creation

**Purpose:** A sale cannot close before its lead was created.

``` python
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
    print(
        "PASS: All sales closing dates are on or after "
        "lead creation dates."
    )
else:
    print(
        f"FAIL: {len(invalid_date_relationships)} sales have "
        "closing dates before lead creation dates."
    )
```

This assumes the date-format and lead-reference checks have already
passed. In a robust final validator, dependent checks should not run on
records that failed prerequisite checks.

## 7.11 Check conversion date matches closing date

**Purpose:** In this synthetic dataset, `conversion_date` and
`close_date` represent the same generated event, so they should match.

``` python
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
    print(
        f"FAIL: {len(mismatched_dates)} sales have mismatched "
        "conversion and closing dates."
    )
```

**Business note:** This equality is a rule of our synthetic model, not a
universal business rule. In a real CRM, a conversion date, opportunity
close date, contract date, and payment date may all differ.

## 7.12 Check at most one sale per lead

**Purpose:** Our current synthetic model assumes one sale per converted
lead.

``` python
sale_lead_id_list = [sale["lead_id"] for sale in sales]

if len(sale_lead_id_list) == len(set(sale_lead_id_list)):
    print("PASS: Each lead has at most one sale.")
else:
    print("FAIL: Some leads have multiple sales.")
```

Example:

  sale_id   lead_id     deal_value
  --------- --------- ------------
  S001      L001              3500
  S002      L001              4200

Here, the sale IDs are unique, but the same lead is associated with two
sales. This violates the current one-sale-per-lead assumption. Other
businesses may allow multiple purchases per customer, so this rule must
match the actual business model.

------------------------------------------------------------------------

# 8. Campaign Data Validations

The following examples use the `campaigns` list loaded from
`campaigns.csv`.

## 8.1 Check leads reference existing campaigns

**Purpose:** Every lead's `campaign_id` must exist in `campaigns.csv`.

``` python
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
    print(
        f"FAIL: {len(invalid_campaign_references)} "
        "leads reference missing campaigns."
    )
```

## 8.2 Check duplicate campaign IDs

**Purpose:** Campaign IDs should be unique.

``` python
campaign_id_list = [campaign["campaign_id"] for campaign in campaigns]

if len(campaign_id_list) == len(set(campaign_id_list)):
    print("PASS: No duplicate campaign IDs.")
else:
    print("FAIL: Duplicate campaign IDs found.")
```

## 8.3 Check missing campaign IDs

**Purpose:** Every campaign must have an ID.

``` python
missing_campaign_ids = [
    campaign for campaign in campaigns
    if not campaign["campaign_id"].strip()
]

if not missing_campaign_ids:
    print("PASS: No missing campaign IDs.")
else:
    print(
        f"FAIL: {len(missing_campaign_ids)} "
        "campaigns have missing IDs."
    )
```

## 8.4 Check nonnegative campaign budgets

**Purpose:** A campaign budget cannot be negative. Zero is allowed for
unpaid channels such as Organic Search.

``` python
invalid_budgets = [
    campaign for campaign in campaigns
    if float(campaign["budget"]) < 0
]

if not invalid_budgets:
    print("PASS: All campaign budgets are nonnegative.")
else:
    print(
        f"FAIL: {len(invalid_budgets)} "
        "campaigns have negative budgets."
    )
```

## 8.5 Check numeric campaign budgets

**Purpose:** Ensure budget values can be converted to numbers.

``` python
invalid_budget_values = []

for campaign in campaigns:
    try:
        float(campaign["budget"])
    except ValueError:
        invalid_budget_values.append(campaign)

if not invalid_budget_values:
    print("PASS: All campaign budgets are numeric.")
else:
    print(
        f"FAIL: {len(invalid_budget_values)} "
        "campaigns have nonnumeric budgets."
    )
```

## 8.6 Check finite campaign budgets

**Purpose:** Reject `NaN`, `Infinity`, and `-Infinity`.

``` python
non_finite_budgets = []

for campaign in campaigns:
    budget = float(campaign["budget"])

    if not math.isfinite(budget):
        non_finite_budgets.append(campaign)

if not non_finite_budgets:
    print("PASS: All campaign budgets are finite.")
else:
    print(
        f"FAIL: {len(non_finite_budgets)} "
        "campaigns have non-finite budgets."
    )
```

## 8.7 Check missing campaign names

**Purpose:** Every campaign should have a non-empty name.

``` python
missing_campaign_names = [
    campaign for campaign in campaigns
    if not campaign["campaign_name"].strip()
]

if not missing_campaign_names:
    print("PASS: No missing campaign names.")
else:
    print(
        f"FAIL: {len(missing_campaign_names)} "
        "campaigns have missing names."
    )
```

## 8.8 Check unique campaign names

**Purpose:** Detect campaign names that are duplicated even if their
capitalization or surrounding spaces differ.

``` python
campaign_names = [
    campaign["campaign_name"].strip().lower()
    for campaign in campaigns
]

if len(campaign_names) == len(set(campaign_names)):
    print("PASS: All campaign names are unique.")
else:
    print("FAIL: Duplicate campaign names found.")
```

For example, `"Google Ads"`, `" google ads "`, and `"GOOGLE ADS"` all
normalize to `"google ads"`.

## 8.9 Check valid marketing channels

**Purpose:** Every campaign's channel should belong to the set of
channels used by the generator.

``` python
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
    print(
        f"FAIL: {len(invalid_channels)} "
        "campaigns have invalid channels."
    )
```

Use the exact approved channel names from the data model. If the
business introduces a new channel, update the allowed set deliberately.

------------------------------------------------------------------------

# 9. Python Concepts Used in the Validation Code

## List comprehension

``` python
[lead for lead in leads if not lead["lead_id"].strip()]
```

Builds a new list from items that meet a condition.

## List extraction

``` python
[sale["lead_id"] for sale in sales]
```

Extracts the `lead_id` from every sale row. For two rows with `L001` and
`L001`, the result is:

``` python
["L001", "L001"]
```

To extract sale IDs instead:

``` python
[sale["sale_id"] for sale in sales]
```

## Set

``` python
unique_ids = set(lead_ids)
```

A set stores unique values and is useful for detecting duplicates and
checking membership.

## Dictionary comprehension

``` python
lead_creation_dates = {
    lead["lead_id"]: date.fromisoformat(lead["created_date"])
    for lead in leads
}
```

Creates a dictionary where each lead ID maps to its creation date.

## `try` and `except`

``` python
try:
    amount = float(raw_value)
except ValueError:
    print("This value is not numeric.")
```

Runs code that may raise an expected error and handles that error rather
than stopping unexpectedly.

## `float()`

``` python
amount = float("250.50")
```

Converts numeric text into a floating-point number.

## `date.fromisoformat()`

``` python
date.fromisoformat("2025-03-15")
```

Parses an ISO date string (`YYYY-MM-DD`) into a Python `date` object. It
rejects impossible dates.

## `math.isfinite()`

``` python
math.isfinite(250.50)
```

Returns `True` for finite numbers and `False` for `NaN` or infinity.

## `.strip()` and `.lower()`

``` python
normalized_name = campaign["campaign_name"].strip().lower()
```

-   `.strip()` removes whitespace at the beginning and end.
-   `.lower()` converts letters to lowercase.

------------------------------------------------------------------------

# 10. Git Workflow for Saving Project Progress

After a change is complete and tested:

``` bash
git status
git add src/validate_data.py
git commit -m "Add CSV data quality validation"
git push
```

If you also want to add this handbook to the project, save or copy it
into the project root as `REFERENCE_GUIDE.md`, then stage it:

``` bash
git add REFERENCE_GUIDE.md
```

You can stage both files together:

``` bash
git add src/validate_data.py REFERENCE_GUIDE.md
```

Do not commit until the validation script has been reviewed and its
output confirmed.

------------------------------------------------------------------------

# 11. Python, PostgreSQL, and SQL --- Which Tool Does What?

A professional workflow uses Python and PostgreSQL together. Each has a
different responsibility.

  -----------------------------------------------------------------------
  Tool                                Typical responsibility
  ----------------------------------- -----------------------------------
  Python                              Read API/CSV data, clean it,
                                      validate it, prepare it for loading

  PostgreSQL                          Store data and enforce database
                                      integrity rules

  SQL                                 Query, validate, join, aggregate,
                                      and transform stored data

  Power BI                            Build dashboards and reports
  -----------------------------------------------------------------------

## Python pre-load validation

Use Python to identify malformed dates, missing values, nonnumeric
values, duplicates, and records that need correction or quarantine
before loading.

## PostgreSQL constraints

Use database constraints to protect the database even if a record is
inserted by a different application or script.

  Requirement                 PostgreSQL feature
  --------------------------- ------------------------------------
  Unique row identifier       `PRIMARY KEY`
  Unique value                `UNIQUE`
  Required value              `NOT NULL`
  Allowed numeric range       `CHECK`
  Allowed status              `CHECK`
  Reference to a parent row   `FOREIGN KEY`
  Date or numeric storage     Types such as `DATE` and `NUMERIC`

------------------------------------------------------------------------

# 12. SQL Validation Examples for the Database Stage

The queries in this original section are illustrative patterns using
generic table names. The actual project tables are named `campaigns`,
`leads`, and `sales`; use the project-specific queries in Section 22 for
the current database.

## Find duplicate lead IDs

``` sql
SELECT
    lead_id,
    COUNT(*) AS record_count
FROM marketing_leads
GROUP BY lead_id
HAVING COUNT(*) > 1;
```

## Find sales without a matching lead

``` sql
SELECT s.*
FROM sales AS s
LEFT JOIN marketing_leads AS l
    ON s.lead_id = l.lead_id
WHERE l.lead_id IS NULL;
```

## Find converted leads without sales

``` sql
SELECT l.*
FROM marketing_leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status = 'Converted'
  AND s.lead_id IS NULL;
```

## Find non-converted leads that have sales

``` sql
SELECT l.lead_id, l.lead_status, s.sale_id
FROM marketing_leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status <> 'Converted';
```

## Example sales table with constraints

This is an illustrative pattern. The referenced `marketing_leads` table
must exist first, with `lead_id` declared as a primary or unique key.

``` sql
CREATE TABLE sales (
    sale_id VARCHAR(20) PRIMARY KEY,
    lead_id VARCHAR(20) NOT NULL,
    deal_value NUMERIC(12, 2) NOT NULL CHECK (deal_value > 0),
    close_date DATE,
    FOREIGN KEY (lead_id)
        REFERENCES marketing_leads(lead_id)
);
```

------------------------------------------------------------------------

# 13. Business Terms and Metrics

  -----------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- -----------------------------------
  Lead                                A potential customer with
                                      identifiable interest and a way to
                                      follow up

  Campaign                            A specific marketing initiative

  Channel                             The broader source or medium, such
                                      as Google Ads, Organic, Email, or
                                      Referral

  Sales representative                The employee responsible for
                                      following up and closing a lead

  Conversion                          A lead becoming a customer,
                                      according to the project's defined
                                      rule

  Deal value                          The value/revenue associated with a
                                      sale

  Response time                       Time between lead creation and the
                                      sales team's first response

  Sales cycle                         Time between a defined starting
                                      event and a defined closing event

  CPL                                 Cost per Lead = marketing spend /
                                      leads generated

  CAC                                 Customer Acquisition Cost =
                                      acquisition cost / new customers
                                      acquired

  Conversion rate                     Converted leads / total leads for a
                                      clearly defined cohort and period

  ROI                                 Return on Investment; the formula
                                      and included costs must be defined
  -----------------------------------------------------------------------

**Metric caution:** Before calculating a KPI, define its numerator,
denominator, date range, and attribution rules. Campaign-level budgets
that are not allocated by date should not be treated as daily or monthly
spend.

------------------------------------------------------------------------

# 14. Troubleshooting

  -----------------------------------------------------------------------------
  Problem                                   What to check
  ----------------------------------------- -----------------------------------
  `python: can't open file`                 Check the path and include `.py`

  `ModuleNotFoundError`                     Activate the correct Conda
                                            environment and check installed
                                            packages

  `FileNotFoundError` for CSV               Run from the project root and
                                            verify the filename in `data/`

  `ValueError` from `float()`               Inspect the value for text, blank
                                            strings, `NaN`, or malformed
                                            numeric data

  `ValueError` from `date.fromisoformat()`  Inspect the date; confirm
                                            `YYYY-MM-DD` and a real calendar
                                            date

  `nothing to commit, working tree clean`   Git sees no uncommitted changes

  `Changes not staged for commit`           Run `git add <filename>` or
                                            `git add .`

  `Untracked files`                         Decide whether the files belong in
                                            the repository; stage them if
                                            appropriate

  Push rejected                             Inspect branch and remote status;
                                            do not force-push as the first
                                            response
  -----------------------------------------------------------------------------

------------------------------------------------------------------------

# 15. Project Status and Next Steps

This section records the project status at the time the original
handbook was created. For the latest status, see Section 24.

## Work completed at that point

-   Project folder structure created.
-   Git repository initialized and connected to GitHub.
-   Synthetic generator created.
-   Three CSV datasets generated.
-   `src/validate_data.py` created.
-   Multiple Python data-quality checks added and tested.

## Validation checks

The first group of checks was run successfully, including: - lead and
sale ID checks; - lead/sale relationship checks; - positive deal
values; - nonnegative response times; - valid statuses; - valid lead,
conversion, and closing dates; - date relationship checks; - campaign
references and campaign ID checks; - campaign budget checks.

Later checks were added for campaign names/channels, numeric and finite
values, and multiple sales per lead. Their latest results should be
confirmed by running the complete script.

## How to use this handbook

Search for a keyword such as `duplicate lead IDs`, `date.fromisoformat`,
`git commit`, `FOREIGN KEY`, `campaign_spend`, `load_csv`, or
`ModuleNotFoundError`. Each section gives the purpose and the relevant
code or command.

------------------------------------------------------------------------

------------------------------------------------------------------------

# 16. PostgreSQL Installation and Configuration

This project uses PostgreSQL 16.15 on WSL Ubuntu. The database service
must be running before Python can connect.

## Check whether PostgreSQL is accepting connections

``` bash
pg_isready
```

A successful response looks similar to:

``` text
/var/run/postgresql:5432 - accepting connections
```

## Check the installed PostgreSQL version

``` bash
psql --version
```

## Open the PostgreSQL command-line client

``` bash
sudo -u postgres psql
```

This opens `psql` as the PostgreSQL administrative user. Commands
entered at the `postgres=#` prompt are SQL or `psql` meta-commands.

------------------------------------------------------------------------

# 17. Database Creation and User Setup

The project database and application login used in this project are:

  Setting            Value
  ------------------ -----------------------------
  Database           `sales_marketing_analytics`
  Application user   `sales_analytics_user`
  Host               `localhost`
  Port               `5432`

Do not put the database password in this handbook, GitHub, screenshots,
or chat messages.

## Create the application login

Run inside the administrative `psql` session:

``` sql
CREATE ROLE sales_analytics_user WITH LOGIN PASSWORD 'SET_A_PRIVATE_PASSWORD';
```

Replace the placeholder with a private password when running the
command. Do not save the real password in a tracked file.

## Create the database

``` sql
CREATE DATABASE sales_marketing_analytics;
```

## Assign database ownership

``` sql
ALTER DATABASE sales_marketing_analytics OWNER TO sales_analytics_user;
```

## Exit the administrative session

``` sql
\q
```

## Connect as the application user

Run from the WSL terminal:

``` bash
psql -h localhost -U sales_analytics_user -d sales_marketing_analytics
```

PostgreSQL prompts for the password. Enter it privately.

## Useful `psql` commands

  Command             Purpose
  ------------------- --------------------------------------------------
  `\q`                Exit `psql`
  `\l`                List databases
  `\dt`               List tables in the current schema
  `\d campaigns`      Describe the campaigns table
  `\d leads`          Describe the leads table
  `\d sales`          Describe the sales table
  `\conninfo`         Show current connection information
  `\pset pager off`   Disable the output pager for the current session

------------------------------------------------------------------------

# 18. Database Schema --- Complete Table Definitions

The project has three relational tables. Create the parent table
`campaigns` first, then `leads`, then `sales`, because foreign keys
refer to parent records.

Connect to the project database before running the following SQL.

## 18.1 Create `campaigns`

``` sql
CREATE TABLE campaigns (
    campaign_id VARCHAR(10) PRIMARY KEY,
    campaign_name VARCHAR(100) NOT NULL UNIQUE,
    channel VARCHAR(50) NOT NULL,
    campaign_spend NUMERIC(12,2) NOT NULL
        CHECK (campaign_spend >= 0)
);
```

Key rules: - `campaign_id` uniquely identifies each campaign. -
`campaign_name` is required and unique. - `campaign_spend` is numeric
and cannot be negative. - Zero spend is allowed, for example for an
organic campaign.

## 18.2 Create `leads`

``` sql
CREATE TABLE leads (
    lead_id VARCHAR(10) PRIMARY KEY,
    created_date DATE NOT NULL,
    channel VARCHAR(50) NOT NULL,
    campaign_id VARCHAR(10) NOT NULL,
    region VARCHAR(50),
    company_size VARCHAR(20),
    lead_status VARCHAR(20) NOT NULL,
    sales_rep VARCHAR(50),
    response_time_hours NUMERIC(8,2) NOT NULL
        CHECK (response_time_hours >= 0),
    experiment_group CHAR(1),
    conversion_date DATE,
    CONSTRAINT fk_leads_campaign
        FOREIGN KEY (campaign_id)
        REFERENCES campaigns(campaign_id),
    CONSTRAINT chk_experiment_group
        CHECK (experiment_group IN ('A', 'B')),
    CONSTRAINT chk_lead_status
        CHECK (lead_status IN (
            'New', 'Contacted', 'Qualified', 'Lost', 'Converted'
        ))
);
```

Key rules: - `lead_id` is the primary key. - `campaign_id` must refer to
an existing campaign. - `response_time_hours` cannot be negative. -
`experiment_group` accepts `A` or `B` when provided. - `lead_status`
must be one of the five listed values. - `region`, `company_size`,
`sales_rep`, `experiment_group`, and `conversion_date` may be `NULL`
because they are not declared `NOT NULL`.

## 18.3 Create `sales`

``` sql
CREATE TABLE sales (
    sale_id VARCHAR(10) PRIMARY KEY,
    lead_id VARCHAR(10) NOT NULL UNIQUE,
    sales_rep VARCHAR(50),
    close_date DATE NOT NULL,
    deal_value NUMERIC(12,2) NOT NULL
        CHECK (deal_value > 0),
    CONSTRAINT fk_sales_lead
        FOREIGN KEY (lead_id)
        REFERENCES leads(lead_id)
);
```

Key rules: - `sale_id` is the primary key. - `lead_id` must refer to an
existing lead. - `UNIQUE` on `lead_id` enforces at most one sale per
lead in this project's current model. - `deal_value` must be greater
than zero.

## 18.4 Inspect the created tables

``` sql
\dt
\d campaigns
\d leads
\d sales
```

The database schema enforces structural rules even if records are
inserted by a tool other than the project's Python loader.

------------------------------------------------------------------------

# 19. Python Environment Variables and Database Connection

Python reads the database connection settings from a local `.env` file.
The `.env` file contains a password and must remain untracked by Git.

## 19.1 Install the Python dependencies

If the packages are not already installed in the active Conda
environment:

``` bash
pip install "psycopg[binary]" python-dotenv
```

Check the active environment:

``` bash
conda activate python-dev
python --version
```

## 19.2 `.env` file

Create `.env` in the project root:

``` text
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_marketing_analytics
DB_USER=sales_analytics_user
DB_PASSWORD=YOUR_PRIVATE_PASSWORD
```

Replace `YOUR_PRIVATE_PASSWORD` locally. Never commit the real `.env`
file.

## 19.3 Confirm `.env` is ignored by Git

The project's `.gitignore` should include:

``` gitignore
__pycache__/
*.pyc
.env
.venv/
.ipynb_checkpoints/
```

Check that Git ignores the file:

``` bash
git check-ignore .env
```

Expected output:

``` text
.env
```

If the command prints nothing, stop and fix `.gitignore` before staging
project files.

## 19.4 Create `database/connection.py`

Complete file:

``` python
import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
```

Explanation: - `os` reads environment variables. - `psycopg` provides
the PostgreSQL connection. - `load_dotenv()` loads values from the local
`.env` file. - `get_connection()` creates and returns a database
connection. - `os.getenv()` reads each setting without hard-coding
credentials in Python source code.

## 19.5 Test the database connection

Run from the project root:

``` bash
python -c "from database.connection import get_connection; conn = get_connection(); print('Connected to:', conn.info.dbname); conn.close()"
```

Expected output:

``` text
Connected to: sales_marketing_analytics
```

This confirms that Python can load the connection settings and connect
to the selected database.

------------------------------------------------------------------------

# 20. Loading CSV Files into PostgreSQL

The loader is saved at:

``` text
src/load_data.py
```

It loads the three CSV files in foreign-key dependency order:

1.  `campaigns.csv` → `campaigns`
2.  `marketing_leads.csv` → `leads`
3.  `sales.csv` → `sales`

## 20.1 Complete `src/load_data.py`

``` python
import csv
from pathlib import Path

from database.connection import get_connection


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_csv(cursor, filename, table_name, columns):
    file_path = DATA_DIR / filename

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    column_names = ", ".join(columns)
    placeholders = ", ".join(["%s"] * len(columns))

    query = f"""
        INSERT INTO {table_name} ({column_names})
        VALUES ({placeholders})
    """

    values = [
        tuple(row[column] if row[column] != "" else None for column in columns)
        for row in rows
    ]

    cursor.executemany(query, values)

    print(f"Loaded {len(rows)} records into {table_name}.")


def main():
    with get_connection() as conn:
        with conn.cursor() as cursor:

            load_csv(
                cursor,
                "campaigns.csv",
                "campaigns",
                ["campaign_id", "campaign_name", "channel", "campaign_spend"]
            )

            load_csv(
                cursor,
                "marketing_leads.csv",
                "leads",
                [
                    "lead_id", "created_date", "channel", "campaign_id",
                    "region", "company_size", "lead_status", "sales_rep",
                    "response_time_hours", "experiment_group", "conversion_date"
                ]
            )

            load_csv(
                cursor,
                "sales.csv",
                "sales",
                ["sale_id", "lead_id", "sales_rep", "close_date", "deal_value"]
            )


if __name__ == "__main__":
    main()
```

## 20.2 How `DictReader` reads each CSV row

``` python
with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
```

`csv.DictReader` uses the CSV header row as dictionary keys. For
example, a campaign row can be accessed using:

``` python
row["campaign_id"]
row["campaign_name"]
row["campaign_spend"]
```

`list(reader)` reads the records into a list so the loader can prepare
and insert them.

## 20.3 Build the SQL column list

``` python
column_names = ", ".join(columns)
```

If `columns` is:

``` python
["campaign_id", "campaign_name", "channel", "campaign_spend"]
```

then `column_names` becomes:

``` text
campaign_id, campaign_name, channel, campaign_spend
```

## 20.4 Build parameter placeholders

``` python
placeholders = ", ".join(["%s"] * len(columns))
```

-   `len(columns)` counts the columns.
-   `["%s"] * len(columns)` repeats the placeholder once per column.
-   `", ".join(...)` joins the placeholders with commas.

For four columns, the result is:

``` text
%s, %s, %s, %s
```

`%s` is Psycopg's parameter placeholder. It is not Python's string
interpolation operator in this query.

## 20.5 Convert CSV rows into tuples and handle empty fields

``` python
values = [
    tuple(row[column] if row[column] != "" else None for column in columns)
    for row in rows
]
```

This is a nested comprehension: - The outer loop processes each CSV
row. - The inner loop follows the column order. - `row[column]`
retrieves a field. - An empty string `""` becomes Python `None`. -
Psycopg adapts Python `None` to SQL `NULL`.

This matters for `conversion_date`: an empty CSV field for a
non-converted lead should be stored as SQL `NULL`, not as an invalid
empty date string.

Do not use this conversion to silently accept missing required fields.
Required fields should be validated before loading.

## 20.6 Execute the insert

``` python
cursor.executemany(query, values)
```

`executemany()` executes the parameterized insert for the supplied rows.
Values are passed separately from the SQL statement, rather than
concatenated into SQL text.

The table and column identifiers in this project are fixed in the
loader's own calls. Do not change them to untrusted external input.

## 20.7 Why the load order matters

The `leads` table has a foreign key to `campaigns`. The `sales` table
has a foreign key to `leads`.

Therefore, insert parent records before child records. Loading sales
before leads, or leads before campaigns, would violate the foreign-key
constraints.

## 20.8 Run the loader as a module

From the project root:

``` bash
python -m src.load_data
```

Expected output for the current generated files:

``` text
Loaded 10 records into campaigns.
Loaded 5000 records into leads.
Loaded 909 records into sales.
```

**Important:** The successful command in this project is
`python -m src.load_data`. Running `python src/load_data.py` produced
`ModuleNotFoundError: No module named 'database'` because of how Python
set the import search path for direct script execution. Running with
`-m` from the project root allowed Python to resolve the root-level
`database` package.

## 20.9 Transaction behavior and repeat runs

The loader uses nested connection and cursor context managers. With
Psycopg, the connection context commits the transaction on successful
exit and rolls it back if an exception occurs.

The current loader is designed for the initial import into empty tables.
It does not implement an upsert or duplicate-handling policy. Running it
again against already populated tables will normally fail on primary-key
or unique constraints. Do not add `ON CONFLICT DO NOTHING` merely to
suppress that error; first decide whether the desired process is a
one-time load, a full refresh, or an incremental load.

------------------------------------------------------------------------

# 21. Verifying the Imported Data

After the loader completes, verify the actual PostgreSQL row counts.

## 21.1 Connect to the database

``` bash
psql -h localhost -U sales_analytics_user -d sales_marketing_analytics
```

## 21.2 Count rows in each table

``` sql
SELECT COUNT(*) FROM campaigns;
SELECT COUNT(*) FROM leads;
SELECT COUNT(*) FROM sales;
```

Expected results for the current dataset:

  Table           Expected row count
  ------------- --------------------
  `campaigns`                     10
  `leads`                      5,000
  `sales`                        909

These counts were confirmed after the successful import in the current
project session.

## 21.3 Check all counts in one result

``` sql
SELECT 'campaigns' AS table_name, COUNT(*) AS row_count FROM campaigns
UNION ALL
SELECT 'leads', COUNT(*) FROM leads
UNION ALL
SELECT 'sales', COUNT(*) FROM sales;
```

## 21.4 Exit `psql`

``` sql
\q
```

If the counts do not match, do not immediately delete or truncate
records. Inspect the loader output, table contents, and transaction
state first.

------------------------------------------------------------------------

# 22. SQL Data Quality Checks --- Actual Project Tables

These queries use the actual table names and columns created for this
project.

## 22.1 Check duplicate lead IDs

``` sql
SELECT
    lead_id,
    COUNT(*) AS record_count
FROM leads
GROUP BY lead_id
HAVING COUNT(*) > 1;
```

Because `lead_id` is a primary key, this query should return no rows if
the schema is intact.

## 22.2 Check duplicate sale IDs

``` sql
SELECT
    sale_id,
    COUNT(*) AS record_count
FROM sales
GROUP BY sale_id
HAVING COUNT(*) > 1;
```

## 22.3 Check sales without a matching lead

``` sql
SELECT s.*
FROM sales AS s
LEFT JOIN leads AS l
    ON s.lead_id = l.lead_id
WHERE l.lead_id IS NULL;
```

The foreign key should prevent these orphan sales from being inserted.

## 22.4 Check leads without a matching campaign

``` sql
SELECT l.*
FROM leads AS l
LEFT JOIN campaigns AS c
    ON l.campaign_id = c.campaign_id
WHERE c.campaign_id IS NULL;
```

The foreign key should prevent these orphan leads from being inserted.

## 22.5 Check converted leads without sales

``` sql
SELECT l.lead_id, l.lead_status
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status = 'Converted'
  AND s.lead_id IS NULL;
```

Under the current synthetic model, this should return no rows.

## 22.6 Check non-converted leads that have sales

``` sql
SELECT l.lead_id, l.lead_status, s.sale_id
FROM leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status <> 'Converted';
```

Under the current synthetic model, this should return no rows.

## 22.7 Check that each lead has at most one sale

``` sql
SELECT
    lead_id,
    COUNT(*) AS sale_count
FROM sales
GROUP BY lead_id
HAVING COUNT(*) > 1;
```

The `UNIQUE` constraint on `sales.lead_id` should enforce this rule.

## 22.8 Check positive deal values

``` sql
SELECT *
FROM sales
WHERE deal_value <= 0;
```

The table's `CHECK (deal_value > 0)` constraint should prevent these
rows.

## 22.9 Check nonnegative response times

``` sql
SELECT *
FROM leads
WHERE response_time_hours < 0;
```

## 22.10 Check conversion dates for non-converted leads

``` sql
SELECT *
FROM leads
WHERE lead_status <> 'Converted'
  AND conversion_date IS NOT NULL;
```

This is a business-rule check. The current table definition permits a
conversion date on any lead, so this query checks a rule not enforced by
the current DDL.

## 22.11 Check conversion date equals close date

``` sql
SELECT
    l.lead_id,
    l.conversion_date,
    s.close_date
FROM leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.conversion_date <> s.close_date;
```

This equality is specific to the current synthetic generator, not a
universal CRM rule.

------------------------------------------------------------------------

# 23. Python Module Execution and Import-Path Troubleshooting

## 23.1 Direct script execution

``` bash
python src/load_data.py
```

In this project session, this command failed with:

``` text
ModuleNotFoundError: No module named 'database'
```

## 23.2 Module execution from the project root

``` bash
python -m src.load_data
```

This command succeeded and loaded all three datasets.

## 23.3 Why the two commands behave differently

When Python executes a file directly, it sets up the import search path
based on the script's location. In this case, the script is inside
`src/`, while `database/` is a sibling directory at the project root.

The `-m` form executes the module in the package context starting from
the current project root, allowing the root-level `database` package to
be found.

## 23.4 Confirm the current working directory

``` bash
pwd
```

Expected project path:

``` text
/home/bands/Project0/sales_marketing_analytics
```

## 23.5 Confirm the folders exist

``` bash
ls
```

The project root should include both:

``` text
database/
src/
```

Do not change import statements or move folders just to work around this
error until the working directory and execution command have been
checked.

------------------------------------------------------------------------

# 24. Updated Project Status and Next Steps

This is the latest recorded project status after the PostgreSQL import.

## Completed

-   Project folder structure created.
-   Git repository initialized and connected to GitHub.
-   Synthetic datasets generated:
    -   10 campaigns;
    -   5,000 leads;
    -   909 sales.
-   Python CSV validation script created and developed.
-   PostgreSQL 16.15 installed and accepting connections.
-   Database `sales_marketing_analytics` created.
-   Login role `sales_analytics_user` created and assigned as database
    owner.
-   Tables `campaigns`, `leads`, and `sales` created with primary keys,
    foreign keys, unique constraints, and check constraints.
-   Local `.env` file created and confirmed ignored by Git.
-   `database/connection.py` created and connection tested successfully.
-   `src/load_data.py` created.
-   CSV import completed successfully using `python -m src.load_data`.
-   PostgreSQL row counts verified:
    -   `campaigns`: 10;
    -   `leads`: 5,000;
    -   `sales`: 909.

## Current stage

The CSV-to-PostgreSQL loading step is complete. The next project work is
SQL data-quality verification and then business analysis.

## Recommended next steps, in order

1.  Run the SQL checks in Section 22 and record the results.
2.  Review and, if needed, consolidate `src/validate_data.py` so
    malformed numeric values are reported safely rather than crashing
    the script.
3.  Decide and document the invalid-row handling approach (report,
    reject, or quarantine); do not silently delete invalid data.
4.  Build SQL analysis queries using the actual `campaigns`, `leads`,
    and `sales` tables.
5.  Calculate and define marketing and sales KPIs, including conversion
    rate, CPL, CAC, revenue, and ROI. Document numerator, denominator,
    period, and attribution rules for each metric.
6.  Continue with Python statistical analysis and forecasting.
7.  Add the planned API retrieval component.
8.  Build Power BI dashboards.
9.  Add tests, screenshots, and a clear GitHub README.
10. Commit and push completed, verified project milestones.

## Git checkpoint reminder

After reviewing and testing the new files, inspect the changes:

``` bash
git status
```

Stage only the files that should be part of the repository. For example:

``` bash
git add database/connection.py src/load_data.py
```

Commit with a descriptive message:

``` bash
git commit -m "Add PostgreSQL connection and CSV loader"
```

Push the commit to GitHub:

``` bash
git push
```

The `.env` file must remain ignored and must never be staged or
committed.

------------------------------------------------------------------------

# 25. SQL Analytics Query Patterns

**Status:** Reference templates for the upcoming SQL analytics stage.
These queries use the project's actual PostgreSQL tables and columns.
They have not all been run or verified against the live database.

## 25.1 Inspect the data

``` sql
SELECT * FROM campaigns LIMIT 10;
SELECT * FROM leads LIMIT 10;
SELECT * FROM sales LIMIT 10;
```

Use `LIMIT` to inspect a small sample without printing thousands of
rows.

## 25.2 Count leads by channel

``` sql
SELECT
    channel,
    COUNT(*) AS total_leads
FROM leads
GROUP BY channel
ORDER BY total_leads DESC;
```

`GROUP BY` creates one group per channel. `COUNT(*)` counts the rows in
each group.

## 25.3 Count leads by campaign

``` sql
SELECT
    c.campaign_id,
    c.campaign_name,
    c.channel,
    COUNT(l.lead_id) AS total_leads
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
GROUP BY c.campaign_id, c.campaign_name, c.channel
ORDER BY total_leads DESC;
```

A `LEFT JOIN` retains campaigns that currently have no leads.
`COUNT(l.lead_id)` returns zero for those campaigns; avoid `COUNT(*)`
here because it would count the retained campaign row.

## 25.4 Count converted leads by channel

``` sql
SELECT
    channel,
    COUNT(*) AS total_leads,
    COUNT(*) FILTER (WHERE lead_status = 'Converted') AS converted_leads
FROM leads
GROUP BY channel
ORDER BY total_leads DESC;
```

PostgreSQL's `FILTER` clause applies a condition to one aggregate
without filtering out the other rows in the group.

## 25.5 Calculate conversion rate by channel

``` sql
SELECT
    channel,
    COUNT(*) AS total_leads,
    COUNT(*) FILTER (WHERE lead_status = 'Converted') AS converted_leads,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE lead_status = 'Converted')
        / NULLIF(COUNT(*), 0),
        2
    ) AS conversion_rate_pct
FROM leads
GROUP BY channel
ORDER BY conversion_rate_pct DESC;
```

`NULLIF(denominator, 0)` prevents division by zero. Multiplying by
`100.0` calculates a percentage rather than an integer ratio.

## 25.6 Revenue by campaign

``` sql
SELECT
    c.campaign_id,
    c.campaign_name,
    c.channel,
    COUNT(s.sale_id) AS sales_count,
    COALESCE(SUM(s.deal_value), 0) AS total_revenue
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY c.campaign_id, c.campaign_name, c.channel
ORDER BY total_revenue DESC;
```

`COALESCE` changes a `NULL` aggregate result to zero for display.
Revenue here means the sum of recorded deal values; it is not
necessarily recognized accounting revenue.

## 25.7 Average deal value by channel

``` sql
SELECT
    l.channel,
    COUNT(s.sale_id) AS sales_count,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY l.channel
ORDER BY average_deal_value DESC;
```

This query includes only leads with a matching sale because it uses an
inner join.

## 25.8 Average response time by channel

``` sql
SELECT
    channel,
    COUNT(*) AS lead_count,
    ROUND(AVG(response_time_hours), 2) AS avg_response_hours,
    ROUND(
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY response_time_hours)::numeric,
        2
    ) AS median_response_hours
FROM leads
GROUP BY channel
ORDER BY avg_response_hours;
```

The median is less sensitive than the mean to unusually long response
times.

## 25.9 Monthly lead and sales counts

``` sql
SELECT
    DATE_TRUNC('month', l.created_date)::date AS lead_month,
    COUNT(DISTINCT l.lead_id) AS leads_created,
    COUNT(DISTINCT s.sale_id) AS sales_recorded
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY DATE_TRUNC('month', l.created_date)
ORDER BY lead_month;
```

This groups leads by their creation month. Sales are attributed to the
lead creation month in this query, not necessarily the sale closing
month. For a closing-month view, group by `s.close_date` instead.

## 25.10 Sales by sales representative

``` sql
SELECT
    s.sales_rep,
    COUNT(*) AS sales_count,
    ROUND(SUM(s.deal_value), 2) AS total_deal_value,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM sales AS s
GROUP BY s.sales_rep
ORDER BY total_deal_value DESC;
```

This is a sales-outcome view. To calculate each representative's
assigned lead volume, query `leads.sales_rep` separately and define how
unassigned leads should be handled.

------------------------------------------------------------------------

# 26. Marketing KPIs --- CPL, CAC, and Spend-Based Return

**Status:** Reference definitions and SQL templates. Confirm the
business definition and attribution window before presenting these as
business KPIs.

## 26.1 Cost per Lead (CPL)

Formula:

``` text
CPL = campaign spend / number of leads attributed to the campaign
```

SQL template:

``` sql
SELECT
    c.campaign_id,
    c.campaign_name,
    c.campaign_spend,
    COUNT(l.lead_id) AS total_leads,
    ROUND(
        c.campaign_spend / NULLIF(COUNT(l.lead_id), 0),
        2
    ) AS cost_per_lead
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
GROUP BY c.campaign_id, c.campaign_name, c.campaign_spend
ORDER BY cost_per_lead NULLS LAST;
```

A campaign with no leads has an undefined CPL, represented as `NULL`,
not zero.

## 26.2 Customer Acquisition Cost (CAC) --- campaign-spend proxy

A simplified campaign-level proxy for this dataset is:

``` text
Campaign acquisition cost per converted lead
= campaign spend / converted leads attributed to the campaign
```

``` sql
SELECT
    c.campaign_id,
    c.campaign_name,
    c.campaign_spend,
    COUNT(*) FILTER (WHERE l.lead_status = 'Converted') AS converted_leads,
    ROUND(
        c.campaign_spend
        / NULLIF(
            COUNT(*) FILTER (WHERE l.lead_status = 'Converted'),
            0
        ),
        2
    ) AS spend_per_conversion
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
GROUP BY c.campaign_id, c.campaign_name, c.campaign_spend
ORDER BY spend_per_conversion NULLS LAST;
```

**Terminology caution:** This is not fully loaded CAC. The available
data contains campaign spend but does not include all sales, payroll,
agency, technology, overhead, or other acquisition costs. Label it
`spend_per_conversion` or `campaign_spend_per_converted_lead` in the
portfolio.

## 26.3 Revenue and spend-based return

``` sql
WITH campaign_results AS (
    SELECT
        c.campaign_id,
        c.campaign_name,
        c.campaign_spend,
        COALESCE(SUM(s.deal_value), 0) AS revenue
    FROM campaigns AS c
    LEFT JOIN leads AS l
        ON c.campaign_id = l.campaign_id
    LEFT JOIN sales AS s
        ON l.lead_id = s.lead_id
    GROUP BY c.campaign_id, c.campaign_name, c.campaign_spend
)
SELECT
    campaign_id,
    campaign_name,
    campaign_spend,
    revenue,
    ROUND(revenue - campaign_spend, 2) AS revenue_minus_spend,
    ROUND(
        100.0 * (revenue - campaign_spend)
        / NULLIF(campaign_spend, 0),
        2
    ) AS spend_based_return_pct
FROM campaign_results
ORDER BY spend_based_return_pct DESC NULLS LAST;
```

**Important interpretation:** This is a revenue-versus-campaign-spend
comparison, not true profit ROI. Deal value is revenue-like, not profit,
and the data does not include cost of goods, salaries, overhead, or all
acquisition costs. For zero-spend campaigns, the percentage is
undefined.

## 26.4 Metric definition checklist

Before reporting a metric, document:

-   Numerator: exactly what amount or count is included?
-   Denominator: which leads, customers, or sales are included?
-   Date basis: lead creation date, conversion date, or sale close date?
-   Attribution: first-touch, last-touch, or another rule?
-   Scope: campaign, channel, region, or full business?
-   Exclusions: refunds, cancelled deals, duplicates, and missing
    values?

Campaign spend in the current table is one campaign-level amount. It is
not split by day or month. Do not repeat the full campaign spend in
every month and describe it as monthly spend.

------------------------------------------------------------------------

# 27. Sales Funnel and Sales Representative Analysis

**Status:** Reference templates. The current generated non-converted
statuses are randomly assigned; they do not represent a verified
sequential funnel.

## 27.1 Lead status distribution

``` sql
SELECT
    lead_status,
    COUNT(*) AS lead_count,
    ROUND(
        100.0 * COUNT(*) / NULLIF(SUM(COUNT(*)) OVER (), 0),
        2
    ) AS share_of_all_leads_pct
FROM leads
GROUP BY lead_status
ORDER BY lead_count DESC;
```

This is a distribution of the stored status labels. It should not be
described as stage-to-stage funnel conversion because the synthetic
statuses were not generated as sequential transitions.

## 27.2 Lead and conversion results by representative

``` sql
SELECT
    l.sales_rep,
    COUNT(*) AS assigned_leads,
    COUNT(*) FILTER (WHERE l.lead_status = 'Converted') AS converted_leads,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE l.lead_status = 'Converted')
        / NULLIF(COUNT(*), 0),
        2
    ) AS lead_conversion_rate_pct
FROM leads AS l
WHERE l.sales_rep IS NOT NULL
GROUP BY l.sales_rep
ORDER BY lead_conversion_rate_pct DESC;
```

This measures the share of leads assigned to each representative that
are marked converted. It is not a causal measure of individual
performance: lead quality, territory, channel mix, and assignment rules
can differ.

## 27.3 Sales value by representative

``` sql
SELECT
    sales_rep,
    COUNT(*) AS closed_sales,
    ROUND(SUM(deal_value), 2) AS total_deal_value,
    ROUND(AVG(deal_value), 2) AS average_deal_value
FROM sales
GROUP BY sales_rep
ORDER BY total_deal_value DESC;
```

## 27.4 Response-time bands

``` sql
SELECT
    CASE
        WHEN response_time_hours < 1 THEN 'Under 1 hour'
        WHEN response_time_hours < 2 THEN '1 to under 2 hours'
        WHEN response_time_hours < 24 THEN '2 to under 24 hours'
        ELSE '24 hours or more'
    END AS response_time_band,
    COUNT(*) AS total_leads,
    COUNT(*) FILTER (WHERE lead_status = 'Converted') AS converted_leads,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE lead_status = 'Converted')
        / NULLIF(COUNT(*), 0),
        2
    ) AS conversion_rate_pct
FROM leads
GROUP BY response_time_band
ORDER BY MIN(response_time_hours);
```

This is descriptive association. The generator deliberately adds an
8-percentage-point conversion-probability boost for response times under
two hours, so the resulting pattern is partly built into the simulation.
Do not present it as independent causal evidence.

------------------------------------------------------------------------

# 28. Revenue and Time-Based Analysis

**Status:** Reference templates for the current date fields.

## 28.1 Revenue by sale closing month

``` sql
SELECT
    DATE_TRUNC('month', close_date)::date AS close_month,
    COUNT(*) AS closed_sales,
    ROUND(SUM(deal_value), 2) AS total_revenue,
    ROUND(AVG(deal_value), 2) AS average_deal_value
FROM sales
GROUP BY DATE_TRUNC('month', close_date)
ORDER BY close_month;
```

This uses the sale closing date, which is appropriate for a
closing-month sales view.

## 28.2 Sales cycle length

``` sql
SELECT
    l.lead_id,
    l.created_date,
    s.close_date,
    (s.close_date - l.created_date) AS sales_cycle_days
FROM leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
ORDER BY sales_cycle_days DESC;
```

## 28.3 Average sales cycle by channel

``` sql
SELECT
    l.channel,
    COUNT(*) AS closed_sales,
    ROUND(AVG(s.close_date - l.created_date), 2) AS avg_sales_cycle_days
FROM leads AS l
JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY l.channel
ORDER BY avg_sales_cycle_days;
```

The current synthetic model generates a close date for successful leads.
Real sales data may need separate dates for lead qualification,
opportunity creation, contract signature, and payment.

## 28.4 Monthly revenue by channel

``` sql
SELECT
    DATE_TRUNC('month', s.close_date)::date AS close_month,
    l.channel,
    COUNT(*) AS sales_count,
    ROUND(SUM(s.deal_value), 2) AS revenue
FROM sales AS s
JOIN leads AS l
    ON s.lead_id = l.lead_id
GROUP BY DATE_TRUNC('month', s.close_date), l.channel
ORDER BY close_month, revenue DESC;
```

------------------------------------------------------------------------

# 29. Python Analysis with Pandas

**Status:** Planned reference templates. Add them to a dedicated
analysis module or notebook when the Python analysis stage begins; they
are not evidence that the analysis has already been implemented.

## 29.1 Install and import Pandas

``` bash
pip install pandas
```

``` python
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

campaigns = pd.read_csv(DATA_DIR / "campaigns.csv")
leads = pd.read_csv(DATA_DIR / "marketing_leads.csv", parse_dates=["created_date", "conversion_date"])
sales = pd.read_csv(DATA_DIR / "sales.csv", parse_dates=["close_date"])
```

`parse_dates` asks Pandas to parse the selected columns as dates during
import. Validate malformed source values explicitly rather than assuming
every parsed value is valid.

## 29.2 Inspect data

``` python
print(leads.head())
print(leads.shape)
print(leads.info())
print(leads.isna().sum())
print(leads.describe(include="all"))
```

-   `head()` displays the first rows.
-   `shape` returns row and column counts.
-   `info()` reports data types and non-null counts.
-   `isna().sum()` counts missing values by column.
-   `describe()` summarizes numeric and categorical columns.

## 29.3 Join leads to campaigns

``` python
lead_campaigns = leads.merge(
    campaigns,
    on="campaign_id",
    how="left",
    suffixes=("_lead", "_campaign"),
    validate="many_to_one"
)
```

`validate="many_to_one"` checks that many lead rows can map to one
campaign row. A merge validation error is useful evidence of duplicate
campaign keys.

## 29.4 Join sales to lead data

``` python
lead_sales = leads.merge(
    sales,
    on="lead_id",
    how="left",
    suffixes=("_lead", "_sale"),
    validate="one_to_one"
)
```

The current model assumes at most one sale per lead. If the business
model later permits multiple sales per lead, change the validation rule
and downstream calculations deliberately.

## 29.5 Conversion rate by channel

``` python
conversion_by_channel = (
    leads.assign(is_converted=leads["lead_status"].eq("Converted"))
    .groupby("channel")
    .agg(
        total_leads=("lead_id", "count"),
        converted_leads=("is_converted", "sum")
    )
)

conversion_by_channel["conversion_rate_pct"] = (
    100 * conversion_by_channel["converted_leads"]
    / conversion_by_channel["total_leads"]
)

print(conversion_by_channel.sort_values("conversion_rate_pct", ascending=False))
```

## 29.6 Revenue by channel

``` python
sales_by_channel = (
    leads[["lead_id", "channel"]]
    .merge(sales[["lead_id", "deal_value"]], on="lead_id", how="inner")
    .groupby("channel")
    .agg(
        sales_count=("lead_id", "count"),
        revenue=("deal_value", "sum"),
        average_deal_value=("deal_value", "mean")
    )
)

print(sales_by_channel.sort_values("revenue", ascending=False))
```

## 29.7 Response time and conversion --- descriptive comparison

``` python
leads["response_band"] = pd.cut(
    leads["response_time_hours"],
    bins=[-float("inf"), 2, 24, float("inf")],
    labels=["Under 2 hours", "2 to 24 hours", "Over 24 hours"],
    right=False
)

response_summary = (
    leads.assign(is_converted=leads["lead_status"].eq("Converted"))
    .groupby("response_band", observed=False)
    .agg(
        leads=("lead_id", "count"),
        conversions=("is_converted", "sum")
    )
)

response_summary["conversion_rate_pct"] = (
    100 * response_summary["conversions"] / response_summary["leads"]
)

print(response_summary)
```

The generator includes a response-time-related conversion assumption.
This analysis describes the generated data and cannot independently
establish that faster response causes higher conversion.

## 29.8 Export an analysis result

``` python
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

conversion_by_channel.to_csv(
    output_dir / "conversion_by_channel.csv"
)
```

Only add `outputs/` to Git if the exported files are intentional project
deliverables. Do not commit secrets or unnecessary temporary files.

------------------------------------------------------------------------

# 30. A/B Testing and Statistical Analysis

**Status:** Educational reference only. The current `experiment_group`
field is randomly assigned, and the generator did not intentionally
create a treatment effect. Current A/B group comparisons are therefore
exploratory and should not be presented as proof that a marketing change
worked.

## 30.1 Define an experiment before collecting data

A valid experiment should specify:

-   Hypothesis and the exact treatment being tested.
-   Control group and treatment group.
-   Random assignment unit (for example, one lead or one account).
-   Primary outcome (for example, conversion within a fixed period).
-   Eligibility criteria and experiment dates.
-   Sample-size rationale and stopping rule.
-   Treatment exposure and any exclusions.

Avoid assigning the same customer to both groups. Define the conversion
window consistently for both groups.

## 30.2 Summarize the current groups descriptively

``` sql
SELECT
    experiment_group,
    COUNT(*) AS total_leads,
    COUNT(*) FILTER (WHERE lead_status = 'Converted') AS converted_leads,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE lead_status = 'Converted')
        / NULLIF(COUNT(*), 0),
        2
    ) AS conversion_rate_pct
FROM leads
GROUP BY experiment_group
ORDER BY experiment_group;
```

This query describes the generated groups. It does not make the current
data a designed experiment.

## 30.3 Two-proportion z-test template in Python

Use this only after a properly designed experiment and after checking
the test assumptions.

``` python
from statsmodels.stats.proportion import proportions_ztest

# Replace these example variables with observed experiment results.
conversions = [120, 135]   # [control conversions, treatment conversions]
sample_sizes = [1000, 1000]  # [control sample size, treatment sample size]

z_stat, p_value = proportions_ztest(
    count=conversions,
    nobs=sample_sizes,
    alternative="two-sided"
)

print("Z statistic:", z_stat)
print("P-value:", p_value)
```

Install the package if needed:

``` bash
pip install statsmodels
```

Interpretation: - The null hypothesis is that the two population
conversion proportions are equal. - A small p-value indicates that the
observed difference would be unusual under the null model, subject to
the test assumptions. - A p-value does not measure business impact or
the probability that the null hypothesis is true. - Report the
conversion rates, absolute percentage-point difference, sample sizes,
confidence interval, and p-value. - Statistical significance is not the
same as practical or commercial significance.

Do not copy the example counts into a project result. They are
placeholders, not observed project outcomes.

------------------------------------------------------------------------

# 31. Revenue Forecasting

**Status:** Planned baseline reference. The current synthetic dataset
covers a limited generated period and should not support strong
seasonality or long-range forecasting claims.

## 31.1 Aggregate revenue by month

``` sql
SELECT
    DATE_TRUNC('month', close_date)::date AS month,
    SUM(deal_value) AS revenue
FROM sales
GROUP BY DATE_TRUNC('month', close_date)
ORDER BY month;
```

Export this result or retrieve it from PostgreSQL in Python before
forecasting.

## 31.2 Build a simple baseline forecast with Pandas

``` python
import pandas as pd

monthly_revenue = pd.read_csv(
    "outputs/monthly_revenue.csv",
    parse_dates=["month"]
)

monthly_revenue = monthly_revenue.sort_values("month")
monthly_revenue["revenue"] = pd.to_numeric(
    monthly_revenue["revenue"],
    errors="raise"
)

# A simple baseline: average of the observed monthly revenue.
baseline_forecast = monthly_revenue["revenue"].mean()

print("Baseline monthly revenue forecast:", round(baseline_forecast, 2))
```

This constant-average baseline is intentionally simple. It is a
comparison point, not a sophisticated forecasting model.

## 31.3 Time-based train/test split

Do not randomly shuffle time-series rows. Train on earlier periods and
evaluate on later periods.

``` python
split_index = int(len(monthly_revenue) * 0.8)

train = monthly_revenue.iloc[:split_index].copy()
test = monthly_revenue.iloc[split_index:].copy()

baseline_value = train["revenue"].mean()
test["baseline_prediction"] = baseline_value

mae = (test["revenue"] - test["baseline_prediction"]).abs().mean()

print("Test MAE:", round(mae, 2))
```

With very few monthly observations, the test result will be unstable.
Add more realistic historical periods before claiming reliable forecast
performance.

## 31.4 Forecasting checklist

-   Use a chronological train/test split.
-   Compare against a simple baseline.
-   Report the forecast horizon and evaluation metric.
-   Avoid leakage from future data.
-   Inspect missing months and unusual one-off values.
-   Do not claim seasonality from a short series.
-   Explain that synthetic data is for demonstration, not a real
    business forecast.

------------------------------------------------------------------------

# 32. API Data Retrieval Reference Template

**Status:** Planned component. No API provider or endpoint has been
selected for this project yet. The code below is a generic template, not
an implemented integration.

## 32.1 Install Requests

``` bash
pip install requests
```

## 32.2 Make a basic GET request

``` python
import requests

url = "https://api.example.com/v1/resource"

response = requests.get(
    url,
    timeout=30
)

response.raise_for_status()
payload = response.json()

print(payload)
```

`api.example.com` is a placeholder domain. Replace it only after
selecting a real API and reviewing its documentation.

## 32.3 API request with an environment-based token

``` python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_token = os.getenv("API_TOKEN")
if not api_token:
    raise RuntimeError("API_TOKEN is not configured.")

headers = {
    "Authorization": f"Bearer {api_token}",
    "Accept": "application/json"
}

response = requests.get(
    "https://api.example.com/v1/resource",
    headers=headers,
    timeout=30
)
response.raise_for_status()

records = response.json()
```

Store the token in `.env`, add `.env` to `.gitignore`, and never print
or commit the token.

## 32.4 Handle common request failures

``` python
import requests

try:
    response = requests.get(
        "https://api.example.com/v1/resource",
        timeout=30
    )
    response.raise_for_status()
    payload = response.json()

except requests.exceptions.Timeout:
    print("The API request timed out.")

except requests.exceptions.HTTPError as error:
    print("The API returned an unsuccessful HTTP status:", error)

except requests.exceptions.RequestException as error:
    print("The request failed:", error)

except ValueError:
    print("The response body was not valid JSON.")
```

For a production integration, also review authentication, pagination,
rate limits, retry policy, API terms, data privacy, schema changes, and
logging. Do not retry every error indiscriminately; for example,
authentication and validation errors usually require a fix rather than a
retry.

------------------------------------------------------------------------

# 33. Power BI Data Model and DAX Reference

**Status as of December 8, 2026:** Power BI Desktop is connected to the
local PostgreSQL database in Import mode. The three project tables were
imported and the initial data model and Executive Overview page have
been started. See Section 47 for the implementation log and the items
that remain unverified or incomplete.

## 33.1 Recommended relationship model

Use the three PostgreSQL tables:

``` text
campaigns (1) ──────── (*) leads (1) ──────── (0..1) sales
 campaign_id             lead_id                 lead_id
```

The imported Power BI table names appear as `public campaigns`,
`public leads`, and `public sales` because the PostgreSQL tables are in
the default `public` schema. This schema prefix does not mean the data
is publicly accessible on the internet.

Relationships confirmed during the project session:
- `public campaigns[campaign_id]` → `public leads[campaign_id]`:
  one-to-many, active, single-direction filtering.
- `public leads[lead_id]` ↔ `public sales[lead_id]`:
  one-to-one, active. Duplicate-key checks returned no rows for the
  relevant lead IDs. Both-direction filtering was selected for this
  relationship so channel attributes from leads can filter sales.

The relationship settings above reflect the current imported model.
Recheck them if the database schema or cardinality changes.

For a more scalable star schema, create dedicated date and other
dimension tables when the reporting requirements justify them.

## 33.2 Starter DAX measures

Create measures in Power BI after loading the tables.

The current Power BI model uses the imported table names with the
PostgreSQL schema prefix. Create these as **measures** using
**Modeling → New measure** (not New column):

```dax
Total Leads =
COUNTROWS('public leads')
```

```dax
Total Sales =
COUNTROWS('public sales')
```

```dax
Total Revenue =
SUM('public sales'[deal_value])
```

```dax
Conversion Rate =
DIVIDE(
    [Total Sales],
    [Total Leads],
    0
)
```

```dax
Average Deal Value =
DIVIDE(
    [Total Revenue],
    [Total Sales],
    0
)
```

The measures above are the KPI measures used for the four Executive
Overview cards, with Average Deal Value retained for later report pages.
The `Conversion Rate` in this dashboard is sales divided by leads.
For the current synthetic dataset, the overall ratio is 909 / 5,000 =
18.18%. This is a synthetic-data result, not an industry benchmark.

Recommended measure formats in Power BI:
- `Total Leads`: Whole number, thousands separator.
- `Total Sales`: Whole number, thousands separator.
- `Total Revenue`: Currency, 2 decimal places.
- `Conversion Rate`: Percentage, 2 decimal places.
- `Average Deal Value`: Currency, 2 decimal places.

Measures display a calculator icon in the Data pane. A date column such
as `close_date` is a column, not a measure. Select the measure itself
before changing its measure format in the Measure tools ribbon.

A prior circular-dependency error occurred during measure creation.
If it recurs, confirm that the object was created with **New measure**
and inspect the exact formula; do not create a calculated column as a
workaround.

``` dax
Total Campaign Spend =
SUM(campaigns[campaign_spend])
```

``` dax
Cost per Lead =
DIVIDE(
    [Total Campaign Spend],
    [Total Leads]
)
```

``` dax
Spend per Converted Lead =
DIVIDE(
    [Total Campaign Spend],
    [Converted Leads]
)
```

The last two measures require careful filter-context and attribution
interpretation. A total campaign spend measure may not automatically
allocate spend to a filtered date range because the current campaign
spend is not periodized.

## 33.3 Suggested report pages

The agreed three-page report structure is:
1.  **Executive Overview:** headline KPIs and monthly revenue trend.
2.  **Marketing Performance:** channel and campaign lead volume,
    conversions, spend, and campaign effectiveness.
3.  **Sales Performance:** monthly revenue, deal values, and sales
    representative performance.

Lead-response and data-quality visuals can be added where they support
the business questions, but they are not currently separate committed
report pages.

## 33.4 Dashboard design cautions

-   Display the reporting date basis clearly.
-   Label synthetic data as synthetic.
-   Do not imply campaign spend is monthly when it is a single
    campaign-level value.
-   Do not present randomly assigned experiment groups as a proven A/B
    test.
-   Do not call revenue-minus-spend profit.
-   Use consistent definitions across SQL, Python, and DAX.

------------------------------------------------------------------------

# 34. Testing, Debugging, and Reproducibility

**Status:** Reference patterns for the testing stage. The snippets below
are examples; they do not mean a complete test suite currently exists.

## 34.1 Run the existing validation script

From the project root:

``` bash
python src/validate_data.py
```

Review the full output. A previous successful run does not prove that
later edits still pass.

## 34.2 Compile Python files for syntax errors

``` bash
python -m compileall database src tests
```

This checks Python syntax by compiling files. It does not prove that the
code behaves correctly.

## 34.3 Check whitespace in Git changes

``` bash
git diff --check
git diff --cached --check
```

The first checks unstaged changes; the second checks staged changes.

## 34.4 Basic pytest example

Install pytest:

``` bash
pip install pytest
```

Example file `tests/test_basic_metrics.py`:

``` python
def conversion_rate(converted, total):
    if total == 0:
        return 0
    return converted / total


def test_conversion_rate():
    assert conversion_rate(25, 100) == 0.25


def test_zero_leads():
    assert conversion_rate(0, 0) == 0
```

Run tests from the project root:

``` bash
pytest -q
```

This example tests a small standalone function. If the project later
introduces a production metrics module, move the function there and
import it into the test rather than maintaining duplicate
implementations.

## 34.5 Debugging sequence

When a command fails:

1.  Read the complete traceback from the bottom upward.
2.  Identify the exception type and the line in your code.
3.  Inspect the actual value and data type involved.
4.  Reproduce the issue with the smallest input possible.
5.  Fix the cause rather than suppressing the exception.
6.  Rerun the failing check and the relevant full test suite.
7.  Inspect `git diff` before committing.

Useful commands:

``` bash
git status
git diff
git diff --check
python --version
which python
```

## 34.6 Reproducibility

-   Record package dependencies in a requirements file when the
    environment is stable.
-   Keep credentials in `.env`, not in source control.
-   Keep the data generator's random seed fixed if repeatable synthetic
    datasets are required.
-   Document assumptions and generated-data limitations.
-   Record the exact command used to generate, validate, load, and
    analyze data.

------------------------------------------------------------------------

# 35. GitHub Publication and Final Project Checklist

**Status:** Checklist for the final publication stage. Complete each
item only after verifying it.

## 35.1 Inspect repository state

``` bash
git status
git branch --show-current
git remote -v
git log --oneline -5
```

## 35.2 Review files before staging

``` bash
find . -maxdepth 3 -type f -not -path './.git/*'
git status --short
```

Confirm that: - `.env` is not tracked. - Passwords, API tokens, and
private information are not present. - Generated data is clearly labeled
as synthetic. - Temporary files, caches, and local virtual environments
are excluded. - README instructions match the current project state.

## 35.3 Confirm ignored secrets

``` bash
git check-ignore .env
git ls-files
```

If `.env` appears in `git ls-files`, it is already tracked and
`.gitignore` alone will not untrack it. Stop and remove it from Git
tracking carefully; do not expose its contents.

## 35.4 Review and commit a completed milestone

``` bash
git status
git diff
git diff --check
git add <specific-files>
git diff --cached
git diff --cached --check
git commit -m "Describe the completed milestone"
git push
```

Replace `<specific-files>` with the exact files intended for the commit.
Review staged changes before committing.

## 35.5 README publication checklist

The repository README should explain: - Project purpose and business
questions. - Synthetic-data disclaimer. - Dataset descriptions and row
counts. - Database schema and relationships. - Setup instructions and
dependencies. - How to configure `.env` using placeholders. - Commands
to generate, validate, and load data. - SQL/Python/Power BI analysis
outputs. - KPI definitions and limitations. - Screenshots of completed
dashboards, once they exist. - Known limitations and future
improvements.

## 35.6 Suggested final repository structure

This is a target structure, not a claim that every file already exists:

``` text
sales_marketing_analytics/
├── data/
│   ├── campaigns.csv
│   ├── marketing_leads.csv
│   └── sales.csv
├── database/
│   └── connection.py
├── outputs/
├── powerbi/
├── screenshots/
├── sql/
│   └── data_quality_checks.sql
├── src/
│   ├── data_generator.py
│   ├── load_data.py
│   └── validate_data.py
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

Only add folders and files when they are actually needed and
implemented. Do not create empty placeholder files solely to make the
repository look larger.

## 35.7 Current project status --- do not overstate completion

**Last documented update: December 8, 2026.**

### Completed and recorded
- Project structure and GitHub repository established.
- Synthetic datasets generated: 10 campaigns, 5,000 leads, and 909 sales.
- PostgreSQL database, role, and three tables created.
- CSV import completed and row counts verified.
- SQL analytics work completed for the documented project queries.
- Python analysis modules and forecasting work completed for Stage 5.
- Seven pytest tests passed; Python compilation checks passed.
- Stage 5 Git commit `6613c33` was pushed, and the branch was reported
  synchronized with `origin/master`.
- Power BI Desktop connected to the local PostgreSQL database in Import
  mode. The three tables were imported.
- Power BI model relationships were configured and reviewed:
  campaigns-to-leads one-to-many; leads-to-sales one-to-one.
- The `Sales_Marketing_Analytics.pbix` report was saved.
- The `Executive Overview` report page was created.
- Four KPI cards were added: Total Revenue, Total Leads, Total Sales,
  and Conversion Rate. Card typography and visual formatting were
  adjusted, with Format Painter used to copy visual styling.
- A page title, `Executive Overview`, was added.
- A monthly revenue line chart was configured using sales `close_date`
  at Year and Month level and `deal_value` aggregated as Sum.

### Stage 6 in progress
- Executive Overview layout and chart formatting still require a final
  visual review.
- A Leads by Marketing Channel clustered bar chart was started.
- A Sales by Marketing Channel chart was proposed but its final
  completion and displayed values have not been confirmed.
- The remaining Marketing Performance and Sales Performance pages have
  not been confirmed as created.
- Final sorting, number formatting, interactions, and screenshot
  capture remain to be checked.

### Stage 7 pending
- Final end-to-end validation and documentation review.
- Confirm that the PBIX file is stored in the repository's intended
  `powerbi/` folder and is included in Git only if appropriate.
- Capture final dashboard screenshots.
- Update the repository README to match the finished report.
- Review `git status`, `git diff`, tests, and secret handling before
  committing and pushing the final milestone.

**Important:** This handbook records what was reported or completed in
the conversation. It does not independently inspect the current local
repository or PBIX file. Any item explicitly marked unconfirmed must be
verified before being described as complete in the portfolio.

------------------------------------------------------------------------

# 36. Advertising Spend vs. Marketing Spend

## 36.1 Advertising spend

Advertising spend is the cost of buying paid promotional placements or
paid distribution. Examples include Google Search Ads, Meta Ads,
LinkedIn Sponsored Ads, display ads, and paid video placements.

Depending on the company's accounting policy, creative production,
agency fees, and ad-management fees may be recorded separately rather
than inside the media-placement amount.

## 36.2 Marketing spend

Marketing spend is broader. It can include advertising plus non-advertising
marketing activities and the resources required to attract, acquire, and
retain customers. Examples include:

- Paid advertising placements.
- Search engine optimization (SEO) and organic search work.
- Content creation, blogs, guides, podcasts, and educational videos.
- Email marketing platforms and campaign operations.
- Organic social media content and community management.
- Referral-program rewards and administration.
- Public relations, events, webinars, and trade shows.
- Marketing staff, agencies, research, and marketing software, depending
  on the company's cost-allocation policy.

Advertising is therefore one component of the broader marketing
function. The exact boundary depends on the organization's accounting
and management-reporting definitions.

## 36.3 Example

If a company spends $8,000 on paid advertising and another $5,000 on
SEO, content, email software, and marketing operations, then:

- Advertising spend = $8,000.
- Broader marketing spend = $13,000, assuming all listed costs are
  included in the company's marketing-cost definition.

Do not compare a ROAS calculated using only media spend with a marketing
ROI calculated using a broader cost base as if they were the same KPI.

## 36.4 Implication for this project

The `campaigns.campaign_spend` field stores a campaign-level spend value
for each synthetic campaign. It does not identify whether the amount is
media-only spend or fully loaded marketing cost. The dataset includes
paid and non-paid channels, so use neutral labels such as
`campaign_spend` and `revenue_to_spend_ratio` unless the cost definition
has been explicitly established.

------------------------------------------------------------------------

# 37. Marketing Channels and Activity Classification

The following are practical classifications. Real organizations may
classify some activities differently depending on the payment model and
accounting policy.

| Activity | Typical classification | Notes |
|---|---|---|
| Google Search Ads | Paid advertising | Paid search placement |
| Meta Ads | Paid advertising | Paid social placement |
| LinkedIn Sponsored Ads | Paid advertising | Paid social/professional placement |
| Organic Search / SEO | Non-paid marketing | Website visibility from unpaid search results; SEO work still costs money |
| Organic social posts | Non-paid marketing | Unboosted posts; staff and production costs may still apply |
| Email newsletters | Direct marketing | Software and staff costs may apply |
| Referral program | Referral marketing | Rewards and administration may create costs |
| Public relations | Earned-media / communications | PR agencies and events may still cost money |
| Trade shows and webinars | Event / field marketing | Venue, staffing, travel, and production costs may apply |
| Paid influencer placement | Paid partnership / paid marketing | May be advertising depending on placement and disclosure arrangement |
| Customer reviews earned organically | Earned advocacy | Incentivized reviews require separate treatment and policy checks |

## 37.1 Current synthetic channel mapping

| Project channel | Suggested reporting category |
|---|---|
| Google Ads | Paid advertising |
| Meta Ads | Paid advertising |
| LinkedIn | Paid advertising in the current synthetic campaign setup |
| Organic | Organic / non-paid acquisition channel |
| Email | Direct / lifecycle marketing |
| Referral | Referral marketing |

The classification above describes this project's model, not a universal
rule. For example, LinkedIn can also represent organic company posts,
and email can be paid or operationally costly even though it is not a
paid ad placement.

------------------------------------------------------------------------

# 38. Business KPI Dictionary and Formulas

A KPI is useful only when its definition is explicit. For every KPI,
record its numerator, denominator, reporting period, population, cost
scope, and attribution method.

## 38.1 Marketing KPIs

| KPI | Formula | Interpretation |
|---|---|---|
| Total marketing spend | Sum of included marketing costs | Overall marketing investment under the chosen cost policy |
| Total advertising spend | Sum of paid media-placement costs | Paid advertising investment |
| Total leads | Count of distinct eligible leads | Lead volume |
| Cost per Lead (CPL) | Marketing spend / leads | Cost to generate one lead; specify whether spend is advertising-only or broader marketing spend |
| Cost per Click (CPC) | Advertising spend / clicks | Average paid cost per click |
| Click-Through Rate (CTR) | Clicks / impressions * 100 | Share of impressions that generated clicks |
| Cost per Thousand Impressions (CPM) | Advertising spend / impressions * 1,000 | Cost per thousand ad impressions |
| Lead conversion rate | Converted leads / eligible leads * 100 | Share of leads that converted |
| Cost per Acquisition (CPA) | Defined acquisition spend / acquisitions | Cost per specified acquisition event |
| ROAS | Attributed advertising revenue / advertising spend | Revenue attributed per advertising dollar |
| Marketing ROI | (Incremental profit attributable to marketing - marketing investment) / marketing investment * 100 | Return after the defined cost base; requires profit and defensible attribution |

## 38.2 Sales KPIs

| KPI | Formula | Interpretation |
|---|---|---|
| Total sales | Count of completed sales | Number of successful transactions |
| Total revenue | Sum of deal values | Recorded sales revenue in the dataset |
| Average deal value | Revenue / completed sales | Average value per recorded sale |
| Sales conversion rate | Converted leads / eligible leads * 100 | Share of leads that converted; define cohort and period |
| Sales cycle length | Average(close date - lead created date) | Average time from lead creation to close |
| Revenue per sales representative | Revenue / sales representatives in scope | Revenue productivity; define active-rep denominator |
| Win rate | Won closed opportunities / all closed opportunities * 100 | Share of closed opportunities won; requires opportunity outcomes |
| Sales target attainment | Actual sales / sales target * 100 | Progress against a defined target |

## 38.3 Financial and customer KPIs

| KPI | Formula | Data requirements / caution |
|---|---|---|
| Gross profit | Revenue - cost of goods sold | Requires COGS |
| Gross profit margin | Gross profit / revenue * 100 | Requires consistent revenue and COGS definitions |
| Net profit | Revenue - all applicable expenses | Requires complete expense data and accounting rules |
| Net profit margin | Net profit / revenue * 100 | Not calculable from revenue and campaign spend alone |
| Customer Acquisition Cost (CAC) | Defined sales and marketing acquisition costs / new customers acquired | Requires customer counts and a defined acquisition-cost scope |
| Customer Lifetime Value (CLV/LTV) | Expected cumulative customer contribution over the relationship | Requires customer-level history, retention, margin, and assumptions |
| LTV:CAC ratio | LTV / CAC | Requires reliable LTV and CAC values |
| Retention rate | Customers retained from starting cohort / customers in starting cohort * 100 | Requires customer identity and cohort history |
| Churn rate | Customers lost during period / customers at period start * 100 | Define customer status and period boundaries |
| Repeat purchase rate | Customers with more than one purchase / customers * 100 | Requires customer-level purchase history |
| CSAT | Satisfied survey responses / valid survey responses * 100 | Requires survey data and a defined satisfaction threshold |
| NPS | Percentage of promoters - percentage of detractors | Requires standard 0--10 recommendation survey responses |

## 38.4 Funnel and operational KPIs

| KPI | Formula | Data requirements / caution |
|---|---|---|
| Lead-to-opportunity rate | Opportunities / leads * 100 | Requires opportunity records and lead linkage |
| Opportunity win rate | Won opportunities / closed opportunities * 100 | Requires opportunity stages and outcomes |
| Pipeline value | Sum of open opportunity values | Requires open opportunities and values |
| Pipeline coverage | Pipeline value / sales target | Target and pipeline must use comparable periods and definitions |
| Lead response time | First meaningful contact timestamp - lead created timestamp | Requires timestamps, not just a precomputed duration, for full auditability |
| Sales velocity | Opportunities * win rate * average deal value / sales cycle length | All inputs must use compatible cohorts and time units |
| Employee productivity | Defined output / employees or labor hours | Output and denominator depend on the function |
| Error rate | Invalid or erroneous transactions / total transactions * 100 | Requires a defined error taxonomy |

## 38.5 Forecasting and data-quality KPIs

| KPI | Formula | Notes |
|---|---|---|
| Month-over-month growth | (Current month value - prior month value) / prior month value * 100 | Handle zero or missing prior-month values |
| Year-over-year growth | (Current year value - prior year value) / prior year value * 100 | Compare equivalent periods |
| Budget variance | Actual spend - budgeted spend | Positive/negative interpretation depends on cost or revenue metric |
| Budget variance percent | (Actual - budget) / budget * 100 | Guard against zero budget |
| Forecast error | Actual - forecast | Signed error shows direction |
| Mean absolute error (MAE) | Average(abs(actual - forecast)) | Requires forecast and actual pairs |
| Data completeness | Populated required values / required values * 100 | Define required fields and eligible records |
| Duplicate rate | Duplicate records / total records * 100 | Define the business key and duplicate rule |
| Invalid record rate | Invalid records / total records * 100 | Define validation rules and treatment |
| Data freshness | Current time - latest successful data update | Requires pipeline refresh timestamps |

## 38.6 Which KPIs are supported by the current project?

Available from the current campaigns, leads, and sales tables:

- Total campaign spend, total leads, converted leads, conversion rate.
- CPL and campaign spend per converted lead.
- Recorded sales count, recorded revenue, and average deal value.
- Revenue-to-campaign-spend ratio, with careful labeling.
- Response-time analysis, sales representative analysis, regional
  analysis, company-size analysis, and campaign analysis.
- Sales cycle duration using lead creation and sale close dates, subject
  to the synthetic model's date assumptions.

Not currently supported without additional data:

- True ROI or net profit: missing complete cost and profit data.
- Fully defined CAC: missing complete acquisition-cost scope and a
  customer-level new-customer definition.
- LTV, retention, churn, and repeat purchase: missing customer history
  and stable customer identifiers.
- CPC, CTR, and CPM: missing clicks and impressions.
- Pipeline value and opportunity win rate: missing opportunity pipeline
  and open/closed opportunity records.
- Forecast accuracy: requires stored forecasts matched to actuals.

------------------------------------------------------------------------

# 39. SQL Marketing Performance by Channel

**File:** `sql/marketing_performance.sql`  
**Status:** Query was run in the project conversation and output was
reviewed. Re-run locally if the database has changed.

```sql
WITH lead_metrics AS (
    SELECT
        channel,
        COUNT(*) AS total_leads,
        COUNT(*) FILTER (
            WHERE lead_status = 'Converted'
        ) AS converted_leads
    FROM leads
    GROUP BY channel
),
sales_metrics AS (
    SELECT
        l.channel,
        COUNT(s.sale_id) AS total_sales,
        COALESCE(SUM(s.deal_value), 0) AS total_revenue
    FROM leads AS l
    LEFT JOIN sales AS s
        ON l.lead_id = s.lead_id
    GROUP BY l.channel
),
campaign_spend AS (
    SELECT
        channel,
        SUM(campaign_spend) AS total_spend
    FROM campaigns
    GROUP BY channel
)
SELECT
    lm.channel,
    lm.total_leads,
    lm.converted_leads,
    sm.total_sales,
    cs.total_spend,
    sm.total_revenue,
    ROUND(cs.total_spend / NULLIF(lm.total_leads, 0), 2) AS cost_per_lead,
    ROUND(cs.total_spend / NULLIF(sm.total_sales, 0), 2) AS cost_per_conversion,
    ROUND(sm.total_revenue / NULLIF(cs.total_spend, 0), 2)
        AS revenue_to_marketing_spend_ratio
FROM lead_metrics AS lm
LEFT JOIN sales_metrics AS sm
    ON lm.channel = sm.channel
LEFT JOIN campaign_spend AS cs
    ON lm.channel = cs.channel
ORDER BY sm.total_revenue DESC;
```

### Explanation

- Each common table expression (CTE) after `WITH` calculates one
  intermediate result: lead counts, sales/revenue, and spend.
- `COUNT(*) FILTER (WHERE ...)` counts only rows meeting the condition.
- `LEFT JOIN` keeps channels even if a matching sales/spend row is absent.
- `COALESCE` changes a NULL revenue total to zero.
- `NULLIF(denominator, 0)` prevents division by zero by returning NULL
  when the denominator is zero.
- The ratio is revenue divided by campaign spend. It is not profit,
  ROI, or necessarily ROAS because the table includes non-advertising
  channels and does not establish media-only spend.

------------------------------------------------------------------------

# 40. SQL Sales Representative Performance

**File:** `sql/sales_rep_performance.sql`  
**Status:** The query output was shared and reviewed in the project
conversation.

```sql
SELECT
    l.sales_rep,
    COUNT(DISTINCT l.lead_id) AS total_leads,
    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,
    COUNT(DISTINCT s.sale_id) AS total_sales,
    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,
    ROUND(AVG(l.response_time_hours), 2) AS average_response_time_hours,
    COALESCE(SUM(s.deal_value), 0) AS total_revenue,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY l.sales_rep
ORDER BY total_revenue DESC;
```

### Key concepts

- `GROUP BY l.sales_rep` produces one result row per representative.
- The conversion-rate numerator counts converted distinct leads.
- The denominator counts all distinct leads assigned to that rep.
- `NULLIF(..., 0)` protects against a zero-lead group.
- `AVG(l.response_time_hours)` measures the mean recorded response
  duration; it does not measure the distribution or median.
- `AVG(s.deal_value)` ignores NULL values, so it averages successful
  sales only.
- Use `COUNT(DISTINCT ...)` defensively when joins could multiply rows.
  In this schema, `sales.lead_id` is unique, so each lead can match at
  most one sale.

### Interpretation caution

A higher observed conversion rate or revenue does not prove that a
representative caused better outcomes. Lead mix, territory, assignment,
experience, and sample size may differ. The current synthetic data is
not a controlled performance evaluation.

------------------------------------------------------------------------

# 41. SQL Response Time vs. Conversion Rate

**Suggested file:** `sql/response_time_analysis.sql`  
**Status:** Query provided in the conversation; execution output was not
confirmed.

```sql
SELECT
    CASE
        WHEN l.response_time_hours < 2 THEN 'Under 2 hours'
        WHEN l.response_time_hours < 6 THEN '2-6 hours'
        WHEN l.response_time_hours < 24 THEN '6-24 hours'
        ELSE '24+ hours'
    END AS response_time_group,
    COUNT(DISTINCT l.lead_id) AS total_leads,
    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,
    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY response_time_group
ORDER BY
    CASE response_time_group
        WHEN 'Under 2 hours' THEN 1
        WHEN '2-6 hours' THEN 2
        WHEN '6-24 hours' THEN 3
        WHEN '24+ hours' THEN 4
    END;
```

### Explanation

- `CASE` assigns each lead to a response-time band.
- `COUNT(DISTINCT l.lead_id)` counts all leads in the band.
- `FILTER` counts only converted leads without removing other leads
  from the denominator.
- Conversion rate = converted leads / all leads in the band * 100.
- `AVG(s.deal_value)` averages deal values for converted leads only;
  NULL deal values from non-converted leads are ignored.
- `GROUP BY response_time_group` calculates each metric separately
  for each response-time band.
- The final `CASE` in `ORDER BY` sorts the labels in business order
  rather than alphabetically.

### Critical synthetic-data limitation

The project's data generator deliberately adds 8 percentage points to
the conversion probability for leads whose response time is under two
hours. A relationship in this dataset is therefore partly built into
the simulation. It is not evidence that fast response causes higher
conversion in a real company. A real analysis would also consider lead
source, lead quality, time of day, sales representative, and cohort.

------------------------------------------------------------------------

# 42. SQL Regional Performance

**Suggested file:** `sql/regional_performance.sql`  
**Status:** Query provided; execution output was not confirmed.

```sql
SELECT
    l.region,
    COUNT(DISTINCT l.lead_id) AS total_leads,
    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,
    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,
    COUNT(DISTINCT s.sale_id) AS total_sales,
    COALESCE(SUM(s.deal_value), 0) AS total_revenue,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY l.region
ORDER BY total_revenue DESC;
```

### Business use

Compare lead volume, conversion rate, total recorded revenue, and
average deal value across regions. High revenue may reflect more leads,
higher conversion, or larger deals; inspect all metrics before drawing
conclusions. Regional differences are descriptive, not causal.

------------------------------------------------------------------------

# 43. SQL Company Size Performance

**Suggested file:** `sql/company_size_analysis.sql`  
**Status:** Query provided; execution output was not confirmed.

```sql
SELECT
    l.company_size,
    COUNT(DISTINCT l.lead_id) AS total_leads,
    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,
    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,
    COUNT(DISTINCT s.sale_id) AS total_sales,
    COALESCE(SUM(s.deal_value), 0) AS total_revenue,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY l.company_size
ORDER BY total_revenue DESC;
```

### Business use

Compare segments such as Small, Medium, and Large companies. A segment
with the highest revenue may simply have more leads; conversion rate
and average deal value provide additional context. The dataset's
company-size labels are categorical and do not include exact employee
counts or revenue bands.

------------------------------------------------------------------------

# 44. SQL Campaign Performance

**File:** `sql/campaign_performance.sql`  
**Status:** Query was run in the project conversation. The output shared
showed eight of the ten campaign rows; the final two rows were not
included in the pasted output.

```sql
SELECT
    c.campaign_id,
    c.campaign_name,
    c.channel,
    c.campaign_spend,
    COUNT(DISTINCT l.lead_id) AS total_leads,
    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,
    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,
    COUNT(DISTINCT s.sale_id) AS total_sales,
    COALESCE(SUM(s.deal_value), 0) AS total_revenue,
    ROUND(
        c.campaign_spend / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS cost_per_lead,
    ROUND(
        c.campaign_spend / NULLIF(COUNT(DISTINCT s.sale_id), 0),
        2
    ) AS cost_per_conversion,
    ROUND(
        SUM(s.deal_value) / NULLIF(c.campaign_spend, 0),
        2
    ) AS revenue_to_spend_ratio
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
GROUP BY
    c.campaign_id,
    c.campaign_name,
    c.channel,
    c.campaign_spend
ORDER BY total_revenue DESC;
```

### Explanation and cautions

- Starting from `campaigns` and using `LEFT JOIN` retains campaigns with
  no leads or sales.
- The campaign-level `GROUP BY` produces one row per campaign.
- `COUNT(DISTINCT ...)` avoids counting duplicated IDs if joins multiply
  rows. The current schema has a unique `sales.lead_id`, so one lead can
  match at most one sale.
- `cost_per_lead` = campaign spend / leads.
- `cost_per_conversion` = campaign spend / successful sales.
- `revenue_to_spend_ratio` = recorded revenue / campaign spend.
- A zero-spend campaign returns NULL for revenue-to-spend ratio because
  division by zero is undefined. A displayed $0 cost per conversion
  for a zero-spend campaign is mathematically the result of zero spend
  divided by a positive sales count, but it should not be interpreted
  as proof that the channel has no operating cost.
- Campaign spend is a single campaign-level amount in this dataset,
  not daily or monthly spend. The ratio is not profit, ROI, or a
  definitive ROAS measure.

------------------------------------------------------------------------

# 45. SQL Monthly Sales and Revenue Trends

**Suggested file:** `sql/monthly_sales_trends.sql`  
**Status:** Query provided; execution output was not confirmed.

```sql
SELECT
    DATE_TRUNC('month', s.close_date)::DATE AS sales_month,
    COUNT(s.sale_id) AS total_sales,
    SUM(s.deal_value) AS total_revenue,
    ROUND(AVG(s.deal_value), 2) AS average_deal_value
FROM sales AS s
GROUP BY DATE_TRUNC('month', s.close_date)
ORDER BY sales_month;
```

### Explanation

- `DATE_TRUNC('month', close_date)` maps every close date to the first
  day of its month, allowing monthly aggregation.
- `::DATE` casts the timestamp result to a date value.
- `COUNT` counts sales, `SUM` totals deal values, and `AVG` calculates
  average deal value for that month.
- `GROUP BY` aggregates records by month; `ORDER BY` sorts chronologically.

### Monthly growth extension

To calculate month-over-month revenue growth, first aggregate revenue
by month, then use `LAG` to retrieve the prior month's revenue:

```sql
WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', close_date)::DATE AS sales_month,
        SUM(deal_value) AS total_revenue
    FROM sales
    GROUP BY DATE_TRUNC('month', close_date)
),
revenue_with_previous_month AS (
    SELECT
        sales_month,
        total_revenue,
        LAG(total_revenue) OVER (ORDER BY sales_month)
            AS previous_month_revenue
    FROM monthly_revenue
)
SELECT
    sales_month,
    total_revenue,
    previous_month_revenue,
    ROUND(
        (total_revenue - previous_month_revenue) * 100.0
        / NULLIF(previous_month_revenue, 0),
        2
    ) AS revenue_mom_growth_percent
FROM revenue_with_previous_month
ORDER BY sales_month;
```

`LAG` is a window function that returns a value from the preceding row
within the ordered result. The first month has no prior month and its
growth is NULL. If a month has no sales rows at all, this query will
not generate a row for that month; a calendar table or `generate_series`
would be needed to display zero-sales months.

**Time-period caution:** The synthetic campaign spend values are not
monthly allocations. Do not divide monthly revenue by the full
campaign-level spend and label it monthly ROAS without a defensible
spend-allocation method.

------------------------------------------------------------------------

# 46. KPI Interpretation, Limitations, and Reporting Rules

## 46.1 ROI vs. ROAS vs. revenue-to-spend ratio

**ROAS** is typically attributed advertising revenue divided by paid
advertising spend. It is a revenue multiple, not a profit percentage.

**ROI** should use a defined return or profit measure relative to a
defined investment cost. A common simplified form is:

```text
ROI (%) = (Net profit attributable to the investment / Investment cost) * 100
```

Some organizations use `(incremental profit - investment) / investment`
when the return measure is defined as a benefit before deducting the
investment. State the convention explicitly and avoid mixing formulas.

**Revenue-to-spend ratio** is simply revenue divided by the spend field
available in the dataset. It is not automatically ROI or ROAS.

Example: $1,000,000 recorded revenue / $2,000 campaign spend = 500.0x
revenue-to-spend. This does not mean $998,000 profit. The dataset does
not include all delivery, labor, sales, service, and operating costs.

## 46.2 Why the project cannot currently calculate true ROI or CAC

The tables do not contain complete marketing and sales labor costs,
agency and technology costs, cost of goods sold, customer-level
acquisition history, or a fully specified new-customer definition.
Therefore:

- Do not label revenue minus campaign spend as profit.
- Do not label campaign spend divided by converted leads as fully loaded
  CAC; it is a campaign cost per conversion proxy.
- Do not label every channel's revenue-to-spend ratio as ROAS.
- Do not report ROI until the profit numerator and investment-cost
  denominator have been defined and populated.

## 46.3 Attribution and cohort rules

Before comparing channels or campaigns, define which campaign receives
credit for a conversion (first-touch, last-touch, multi-touch, or a
specific business rule). This dataset links each lead to one campaign,
so it behaves like a simplified single-campaign attribution model.
Real customer journeys may involve multiple touchpoints.

Use consistent cohort and reporting windows. A lead created near the
end of a reporting period may convert later. Comparing leads created in
one month with sales closed in the same month can misstate conversion
performance unless the cohort logic is explicit.

## 46.4 Synthetic-data assumptions

The project data is simulated. Specific generator rules influence the
observed results, including the higher conversion probability assigned
to leads with response times under two hours. Experiment groups A and B
were randomly assigned without a designed treatment effect. They do not
constitute a valid experiment proving a causal effect.

Treat query results as demonstrations of analytical methods, not as
real-world evidence or business benchmarks.

## 46.5 Recommended reporting checklist

For each KPI or dashboard visual, document:

1. Business definition and intended decision.
2. Numerator and denominator.
3. Eligible population and exclusions.
4. Reporting date (lead created, conversion, or sale close date).
5. Attribution model and lookback window.
6. Cost scope (media-only, campaign spend, or fully loaded marketing).
7. Currency, rounding, and treatment of NULL/zero values.
8. Whether the metric is actual, estimated, forecast, or synthetic.
9. Data-quality checks and known limitations.

## 46.6 SQL execution command and PostgreSQL authentication

Run SQL files from the project root. Use TCP localhost so PostgreSQL
uses the configured password authentication rather than local peer
authentication:

```bash
psql -h localhost -p 5432 -U sales_analytics_user \
    -d sales_marketing_analytics -f sql/campaign_performance.sql
```

Replace the SQL filename as needed. If the command omits `-h localhost`,
a local Unix-socket connection may use Peer Authentication and fail
when the Linux account name does not match the PostgreSQL role.

Never put the database password directly in a command, handbook, or
Git-tracked file. Enter it at the password prompt or use a secure local
credential mechanism.

------------------------------------------------------------------------



# 47. Power BI Stage 6 Implementation Log

**Last updated:** December 8, 2026  
**Project:** `sales_marketing_analytics`  
**Power BI file:** `Sales_Marketing_Analytics.pbix`

## 47.1 PostgreSQL connection and imported tables

Power BI Desktop connected to the local PostgreSQL instance using
Import mode. The local development connection initially displayed an
SSL certificate validation error. The connection was completed after
changing the local data-source permission to disable encryption for
this local development connection. This is a local setup workaround;
review the security requirements before applying similar settings to
a production or remote database.

Imported tables and row counts confirmed in Power BI:
| Power BI table | Imported rows |
|---|---:|
| `public campaigns` | 10 |
| `public leads` | 5,000 |
| `public sales` | 909 |

The `public` prefix is the PostgreSQL schema name.

## 47.2 Data model

The model contains these relationships:
| One side | Many/related side | Cardinality | Filter direction | Status |
|---|---|---|---|---|
| `public campaigns[campaign_id]` | `public leads[campaign_id]` | One-to-many | Single | Active |
| `public leads[lead_id]` | `public sales[lead_id]` | One-to-one | Both | Active |

The leads-to-sales relationship is one-to-one for this synthetic
dataset because `sales.lead_id` is unique. Do not generalize this
cardinality to a real CRM without checking whether a lead can produce
multiple sales.

## 47.3 DAX measures used by the Executive Overview

Create each formula using **Modeling → New measure**.

```dax
Total Leads =
COUNTROWS('public leads')
```

```dax
Total Sales =
COUNTROWS('public sales')
```

```dax
Total Revenue =
SUM('public sales'[deal_value])
```

```dax
Conversion Rate =
DIVIDE([Total Sales], [Total Leads], 0)
```

```dax
Average Deal Value =
DIVIDE([Total Revenue], [Total Sales], 0)
```

Recommended formats:
| Measure | Format |
|---|---|
| Total Leads | Whole number, thousands separator |
| Total Sales | Whole number, thousands separator |
| Total Revenue | Currency, 2 decimals |
| Conversion Rate | Percentage, 2 decimals |
| Average Deal Value | Currency, 2 decimals |

`Conversion Rate` here is calculated as total sales divided by total
leads. If the business later requires a different definition (for
example, converted leads divided by eligible leads), update the measure
and KPI dictionary together.

## 47.4 Executive Overview page

Confirmed page name and title: `Executive Overview`.

Four KPI cards were added:
1. Total Revenue
2. Total Leads
3. Total Sales
4. Conversion Rate

The card styling work used a consistent enterprise-style hierarchy:
- KPI value: Segoe UI, approximately 28 pt, bold, dark charcoal
  (`#1F2937`).
- Label: Segoe UI, approximately 14 pt, semibold, slate
  (`#64748B`).
- White card background, subtle light-gray border, restrained corner
  rounding, and no unnecessary shadow.
- Four cards arranged in one horizontal row.

These are design settings selected during the build, not a universal
Power BI standard. The measure's numeric format must be set separately
from the card's font styling.

A text box with the page title `Executive Overview` was added at the
top of the page.

## 47.5 Monthly Revenue Trend visual

The line chart uses:
| Visual field | Power BI field |
|---|---|
| X-axis | `public sales[close_date]` Date Hierarchy: Year and Month |
| Y-axis | Sum of `public sales[deal_value]` |
| Chart type | Line chart |
| Title | Monthly Revenue Trend |

Use both Year and Month in the date hierarchy. Do not leave Quarter or
Day in the hierarchy for this monthly view. Confirm that the displayed
months are chronological and that the year is retained so January in
different years is not combined.

Recommended visual styling:
- Chart title: Segoe UI, 16 pt, bold.
- Line width: approximately 3 px.
- Markers: on, approximately 5 px.
- Legend: off for a single revenue series.
- Y-axis display units: Thousands (K), if it improves readability.

## 47.6 Marketing channel visuals

A **Leads by Marketing Channel** clustered bar chart was started with:
- Category axis: `public leads[channel]`.
- Value: count of `public leads[lead_id]`.
- Title: `Leads by Marketing Channel`.

A **Sales by Marketing Channel** clustered bar chart was then proposed:
- Category axis: `public leads[channel]`.
- Value: count of `public sales[lead_id]`.
- Title: `Sales by Marketing Channel`.

The second chart's completion and displayed values have not been
confirmed. Verify that the leads-to-sales relationship filters the
sales measure by channel. Do not count the lead-side `lead_id` for the
sales value; use the sales table's `lead_id` or a dedicated Total Sales
measure.

## 47.7 Remaining Stage 6 work

1. Verify the Executive Overview line chart and channel chart values.
2. Complete or correct the Sales by Marketing Channel chart.
3. Review the Executive Overview layout at the report-page size.
4. Create the Marketing Performance page.
5. Create the Sales Performance page.
6. Apply consistent titles, fonts, number formats, axis formats, and
   spacing across pages.
7. Verify interactions, filters, and chronological sorting.
8. Save the PBIX file in the intended project folder.
9. Capture report screenshots for the repository.
10. Update the README and run final repository checks.

## 47.8 Power BI troubleshooting notes

- If a DAX expression cannot resolve `leads` or `sales`, check the
  actual imported table names. In this model they appear as
  `'public leads'` and `'public sales'`.
- Create a KPI calculation with **New measure**, not **New column**.
- Measures show a calculator icon in the Data pane.
- If a circular dependency appears, inspect the exact formula and
  verify that the measure does not reference itself.
- Use Format Painter to copy visual styling between cards. It does not
  replace the need to format each measure's number format separately.
- Select the measure itself before changing its format in Measure tools.
  Selecting `close_date` selects a date column and exposes column/date
  formatting instead.
- If the local PostgreSQL certificate warning appears again, do not
  blindly disable encryption for a production connection. Confirm the
  intended server and certificate configuration first.

------------------------------------------------------------------------
