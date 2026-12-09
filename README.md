# Sales & Marketing Analytics

**An end-to-end business intelligence project using Python, PostgreSQL, SQL, and Power BI.**

This portfolio project demonstrates how sales and marketing data can be generated, validated, stored, analyzed, and presented through interactive dashboards. It covers campaign performance, lead generation, sales activity, conversion metrics, and revenue trends.

> **Data:** Synthetic | **Core tools:** Python · PostgreSQL · SQL · Power BI

## Project at a Glance

| Dataset | Records | Description |
|---|---:|---|
| Campaigns | 10 | Campaign names, marketing channels, and simulated spend |
| Leads | 5,000 | Acquisition channels, campaigns, regions, response times, and lead status |
| Sales | 909 | Converted leads, sales representatives, closing dates, and deal values |

The generated dataset contains 909 sales associated with 5,000 leads, representing a sales-per-lead ratio of **18.18%**. This is a descriptive result from the synthetic dataset, not an industry benchmark.

## Analytics Workflow

```text
Synthetic CSV Data
        ↓
Python — Data Generation, Validation & Processing
        ↓
PostgreSQL — Relational Data Storage
        ↓
SQL — Joins, Aggregations & Business Metrics
        ↓
Python — Statistical Analysis & Forecasting
        ↓
Power BI — Interactive Dashboards
```

## Power BI Dashboard

The report contains three analytical pages.

### 1. Executive Overview

Provides a high-level view of sales and marketing performance through key metrics and visual summaries.

![Executive Overview](screenshots/executive_overview.png)

### 2. Marketing Performance

Explores lead generation across marketing channels and campaigns.

![Marketing Performance](screenshots/marketing_performance.png)

### 3. Sales Performance

Examines revenue trends, sales representative performance, and deal values.

![Sales Performance](screenshots/sales_performance.png)

**Power BI report:** [Sales_Marketing_Analytics.pbix](powerbi/Sales_Marketing_Analytics.pbix)

Download the PBIX file and open it using Power BI Desktop. A PostgreSQL connection configured for your environment may be required to refresh the data.

## Business Questions

This project explores questions relevant to sales and marketing teams:

- How are leads distributed across campaigns and marketing channels?
- Which campaigns generate the most leads?
- How many leads are associated with recorded sales?
- How does revenue change over time?
- How do deal values vary across sales representatives?
- What relationship appears between lead response time and conversion in the simulated dataset?

## Technical Implementation

| Technology | Application |
|---|---|
| **Python** | Synthetic data generation, validation, processing, statistical analysis, and forecasting |
| **PostgreSQL** | Relational data storage and database constraints |
| **SQL** | Joins, aggregations, campaign analysis, revenue trends, and data-quality checks |
| **Power BI** | Data modeling, DAX measures, KPI cards, filters, and dashboards |
| **pytest** | Automated tests for analytical functions |
| **Git & GitHub** | Version control and project documentation |

### Main Python Modules

- `src/data_generator.py` — Generates synthetic campaign, lead, and sales data.
- `src/validate_data.py` — Performs data-quality checks.
- `src/load_data.py` — Loads CSV records into PostgreSQL.
- `src/extract_data.py` — Retrieves database data for analysis.
- `src/analyze_data.py` — Performs core sales and conversion analysis.
- `src/channel_analysis.py` — Analyzes marketing-channel performance.
- `src/correlation_analysis.py` — Examines relationships between selected variables.
- `src/revenue_trends.py` — Analyzes monthly revenue trends.
- `src/forecast_revenue.py` — Performs exploratory revenue forecasting.

## Repository Structure

```text
sales_marketing_analytics/
├── data/
├── database/
│   └── connection.py
├── powerbi/
│   └── Sales_Marketing_Analytics.pbix
├── screenshots/
│   ├── company_size_deal_value.png
│   ├── executive_overview.png
│   ├── marketing_performance.png
│   ├── monthly_revenue_trend.png
│   ├── response_time_conversion.png
│   └── sales_performance.png
├── sql/
│   ├── campaign_performance.sql
│   ├── company_size_analysis.sql
│   ├── data_quality_checks.sql
│   ├── marketing_performance.sql
│   ├── monthly_revenue_growth.sql
│   ├── monthly_sales_trends.sql
│   ├── regional_performance.sql
│   ├── response_time_analysis.sql
│   └── sales_rep_performance.sql
├── src/
│   ├── analyze_data.py
│   ├── channel_analysis.py
│   ├── correlation_analysis.py
│   ├── data_generator.py
│   ├── extract_data.py
│   ├── forecast_revenue.py
│   ├── load_data.py
│   ├── revenue_trends.py
│   └── validate_data.py
├── tests/
│   └── test_analysis.py
├── .gitignore
├── README.md
└── SALES_MARKETING_ANALYTICS_COMPLETE_CODE_REFERENCE_STAGE6_UPDATED.md
```

## Run Locally

### Prerequisites

- Python 3.11 or compatible
- PostgreSQL
- Git
- Power BI Desktop (optional; required to open the PBIX report)

### 1. Clone the repository

```bash
git clone https://github.com/n-saramad/sales_marketing_analytics.git
cd sales_marketing_analytics
```

### 2. Create and activate a virtual environment

**Linux / macOS / WSL**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
python -m pip install pandas numpy matplotlib pytest "psycopg[binary]" python-dotenv
```

### 4. Configure PostgreSQL

Create a PostgreSQL database and user. Then create a local `.env` file in the project root using the connection variables expected by `database/connection.py`:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Create the required database tables before loading the CSV data. Refer to the complete code reference for database schema and setup instructions.

**Security:** Keep real credentials in your local `.env` file. Never commit passwords or other secrets to GitHub.

### 5. Generate and validate the data

Run from the project root:

```bash
python src/data_generator.py
python src/validate_data.py
```

### 6. Load data into PostgreSQL

After configuring the database and creating the required tables:

```bash
python src/load_data.py
```

### 7. Run the tests

```bash
python -m pytest -q
```

### 8. Open the Power BI report

Open `powerbi/Sales_Marketing_Analytics.pbix` in Power BI Desktop. Configure the PostgreSQL connection for your environment and refresh the data if required.

## Data Assumptions and Limitations

- All records are synthetic and do not represent real customers, campaigns, or company performance.
- The data generator uses predefined channel-specific conversion probabilities. It also adds an artificial 8-percentage-point increase for leads with response times under two hours. Observed patterns are therefore influenced by the simulation and do not establish real-world causation.
- Campaign spend is simulated and does not represent a complete time-based advertising-cost model. The project does not support verified ROI, ROAS, CAC, or profitability conclusions.
- The 18.18% sales-per-lead ratio describes this generated dataset; it is not an industry benchmark.
- Revenue forecasts are exploratory outputs based on synthetic historical data, not operational business forecasts.

## Skills Demonstrated

Python · Data Processing · Data Validation · PostgreSQL · SQL Analytics · Exploratory Data Analysis · Correlation Analysis · Revenue Forecasting · Power BI · DAX · Dashboard Design · pytest · Git

## Detailed Documentation

For database setup, SQL examples, validation logic, DAX measures, terminal commands, and implementation notes, see:

[Sales & Marketing Analytics — Complete Code Reference](SALES_MARKETING_ANALYTICS_COMPLETE_CODE_REFERENCE_STAGE6_UPDATED.md)

## Author

**Neda Saramad**
Business Intelligence | Python | SQL | Data Analytics
