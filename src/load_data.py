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
