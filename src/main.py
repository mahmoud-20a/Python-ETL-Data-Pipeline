from src.extract import extract_data
from src.transform import transform_data
from src.validate import (
validate_customer_emails,
validate_product_prices,
validate_sales,
validate_foreign_keys,
)
import pandas as pd
from config.config import REPORTS_DIR
from src.load import (
    create_connection,
    load_customers,
    load_products,
    load_sales,
)


def main():

    customers_df, products_df, sales_df = extract_data()

    customers_df, products_df, sales_df = transform_data(
    customers_df,
    products_df,
    sales_df,
    )

    customers_df, invalid_customers = validate_customer_emails(customers_df)

    products_df, invalid_products = validate_product_prices(products_df)

    sales_df, invalid_sales = validate_sales(sales_df)

    sales_df, invalid_fk = validate_foreign_keys(sales_df, customers_df, products_df)

    print("\nInvalid Customers")
    print(invalid_customers)

    print("\nInvalid Products")
    print(invalid_products)

    print("\nInvalid Sales")
    print(invalid_sales)

    print("\nCustomers")
    print(customers_df)

    print("\nProducts")
    print(products_df)

    print("\nSales")
    print(sales_df)

    print("\nForeign Key Errors")
    print(invalid_fk)

    # Add source column
    invalid_customers["source"] = "customers"
    invalid_products["source"] = "products"
    invalid_sales["source"] = "sales"
    invalid_fk["source"] = "sales"

    # Combine all invalid records
    invalid_records = pd.concat(
    [
    invalid_customers,
    invalid_products,
    invalid_sales,
    invalid_fk,
    ],
    ignore_index=True,
    sort=False,
    )

    # Save validation report
    invalid_records.to_csv(
    REPORTS_DIR / "invalid_records.csv",
    index=False,
    )

    print("\nValidation report saved to reports/invalid_records.csv")

    print("\n========== ETL SUMMARY ==========")
    print(f"Valid Customers : {len(customers_df)}")
    print(f"Valid Products  : {len(products_df)}")
    print(f"Valid Sales     : {len(sales_df)}")
    print(f"Invalid Records : {len(invalid_records)}")
    print("=================================")

    conn = create_connection()
    load_customers(conn, customers_df)
    load_products(conn, products_df)
    load_sales(conn, sales_df)
    conn.close()

if __name__ == "__main__":
        main()
