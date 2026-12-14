import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pandas as pd
from config.config import PROCESSED_DATA_DIR


def save_processed_data(customers_df, products_df, sales_df):

    PROCESSED_DATA_DIR.mkdir(exist_ok=True)

    customers_df.to_csv(
        PROCESSED_DATA_DIR / "customers_clean.csv",
        index=False
    )

    products_df.to_csv(
        PROCESSED_DATA_DIR / "products_clean.csv",
        index=False
    )

    sales_df.to_csv(
        PROCESSED_DATA_DIR / "sales_clean.csv",
        index=False
    )

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows."""
    return df.drop_duplicates()


def remove_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows where all values are missing."""
    return df.dropna(how="all")


def normalize_text(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Capitalize text and remove extra spaces."""
    for column in columns:
        if column in df.columns:
            df[column] = (
                df[column]
                .astype("string")
                .str.strip()
                .str.title()
            )
    return df


def standardize_dates(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Convert dates to YYYY-MM-DD format."""

    if column in df.columns:
        # Normalize separators first
        df[column] = df[column].astype(str).str.replace("/", "-", regex=False)

        # Parse dates safely
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce",
            format="mixed"
        ).dt.strftime("%Y-%m-%d")

    return df


def fill_missing_city(customers_df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing city values."""
    customers_df["city"] = customers_df["city"].fillna("Unknown")
    return customers_df


def transform_data(customers_df, products_df, sales_df):

    # Remove duplicates
    customers_df = remove_duplicates(customers_df)
    products_df = remove_duplicates(products_df)
    sales_df = remove_duplicates(sales_df)

    # Remove empty rows
    customers_df = remove_empty_rows(customers_df)
    products_df = remove_empty_rows(products_df)
    sales_df = remove_empty_rows(sales_df)

    # Normalize text
    customers_df = normalize_text(customers_df, ["name", "city"])
    products_df = normalize_text(products_df, ["product_name", "category"])
    sales_df = normalize_text(sales_df, ["branch"])

    # Fill missing values
    customers_df = fill_missing_city(customers_df)

    # Standardize dates
    sales_df = standardize_dates(sales_df, "sale_date")

    save_processed_data(
    customers_df,
    products_df,
    sales_df
)

    return customers_df, products_df, sales_df


