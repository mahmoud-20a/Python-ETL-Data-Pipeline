import pyodbc


def create_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=DataFlowETL;"
        "Trusted_Connection=yes;"
    )
    return conn


def load_customers(conn, customers_df):

    cursor = conn.cursor()

    for _, row in customers_df.iterrows():

        cursor.execute(
            """
            INSERT INTO customers
            (customer_id, name, email, city)
            VALUES (?, ?, ?, ?)
            """,
            int(row["customer_id"]),
            row["name"],
            row["email"],
            row["city"],
        )

    conn.commit()

    print("Customers loaded successfully!")
    
def load_products(conn, products_df):

    cursor = conn.cursor()

    for _, row in products_df.iterrows():

        cursor.execute(
            """
            INSERT INTO products
            (product_id, product_name, category, price)
            VALUES (?, ?, ?, ?)
            """,
            int(row["product_id"]),
            row["product_name"],
            row["category"],
            float(row["price"]),
        )

    conn.commit()

    print("Products loaded successfully!")
    
def load_sales(conn, sales_df):

    cursor = conn.cursor()

    for _, row in sales_df.iterrows():

        cursor.execute(
            """
            INSERT INTO sales
            (sale_id, customer_id, product_id, quantity, sale_date, branch)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            int(row["sale_id"]),
            int(row["customer_id"]),
            int(row["product_id"]),
            int(row["quantity"]),
            row["sale_date"],
            row["branch"],
        )

    conn.commit()

    print("Sales loaded successfully!")