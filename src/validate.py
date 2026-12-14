import pandas as pd
import re


def validate_customer_emails(customers_df):
    """
    Identify customers with invalid email addresses.
    """

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    invalid_mask = ~customers_df["email"].astype(str).str.match(email_pattern)

    valid = customers_df[~invalid_mask].copy()
    invalid = customers_df[invalid_mask].copy()

    if not invalid.empty:
        invalid["error"] = "Invalid Email"

    return valid, invalid


def validate_product_prices(products_df):
    """
    Identify products with negative prices.
    """

    invalid_mask = products_df["price"] < 0

    valid = products_df[~invalid_mask].copy()
    invalid = products_df[invalid_mask].copy()

    if not invalid.empty:
        invalid["error"] = "Negative Price"

    return valid, invalid

def validate_sales(sales_df):
    """
    Validate sales records for negative quantity and invalid dates.
    """

    invalid_mask = (
        (sales_df["quantity"] < 0) |
        (sales_df["sale_date"].isna())
    )

    valid = sales_df[~invalid_mask].copy()
    invalid = sales_df[invalid_mask].copy()

    if not invalid.empty:
        invalid["error"] = ""

        invalid.loc[
            invalid["quantity"] < 0,
            "error"
        ] += "Negative Quantity; "

        invalid.loc[
            invalid["sale_date"].isna(),
            "error"
        ] += "Invalid Date; "

    return valid, invalid

def validate_foreign_keys(sales_df, customers_df, products_df):
    """
    Ensure sales reference valid customers and products.
    """

    valid_customer_ids = set(customers_df["customer_id"])
    valid_product_ids = set(products_df["product_id"])

    invalid_mask = (
        ~sales_df["customer_id"].isin(valid_customer_ids)
        |
        ~sales_df["product_id"].isin(valid_product_ids)
    )

    valid = sales_df[~invalid_mask].copy()
    invalid = sales_df[invalid_mask].copy()

    if not invalid.empty:
        invalid["error"] = ""

        invalid.loc[
            ~invalid["customer_id"].isin(valid_customer_ids),
            "error"
        ] += "Missing Customer; "

        invalid.loc[
            ~invalid["product_id"].isin(valid_product_ids),
            "error"
        ] += "Missing Product; "

    return valid, invalid