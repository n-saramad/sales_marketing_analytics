import pandas as pd

from database.connection import get_connection


def fetch_table(table_name):
    """Retrieve a database table and return it as a pandas DataFrame."""

    allowed_tables = {"campaigns", "leads", "sales"}

    if table_name not in allowed_tables:
        raise ValueError(f"Unsupported table: {table_name}")

    query = f"SELECT * FROM {table_name}"

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)

            rows = cursor.fetchall()
            columns = [description.name for description in cursor.description]

    return pd.DataFrame(rows, columns=columns)


def extract_all_data():
    """Extract all analytical tables from PostgreSQL."""

    return {
        "campaigns": fetch_table("campaigns"),
        "leads": fetch_table("leads"),
        "sales": fetch_table("sales"),
    }


if __name__ == "__main__":
    datasets = extract_all_data()

    for table_name, dataframe in datasets.items():
        print(f"\n{table_name.upper()}")
        print(f"Rows: {len(dataframe)}")
        print(f"Columns: {len(dataframe.columns)}")
        print(dataframe.head())
