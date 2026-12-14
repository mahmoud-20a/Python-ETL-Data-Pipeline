import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from config.config import (
    CUSTOMERS_FILE,
    PRODUCTS_FILE,
    SALES_FILE,
)


def extract_data():
    """Read all raw CSV files and return them as DataFrames."""

    customers_df = pd.read_csv(CUSTOMERS_FILE)
    products_df = pd.read_csv(PRODUCTS_FILE)
    sales_df = pd.read_csv(SALES_FILE)

    return customers_df, products_df, sales_df

if __name__ == "__main__":
    customers, products, sales = extract_data()

    print(customers.head())
    print(products.head())
    print(sales.head())