-- ==========================================
-- Query 1: Complete Sales Report
-- ==========================================
SELECT
    s.sale_id,
    c.name AS customer_name,
    p.product_name,
    s.quantity,
    p.price,
    (s.quantity * p.price) AS total_amount,
    s.sale_date,
    s.branch
FROM
    sales s
    JOIN customers c ON s.customer_id = c.customer_id
    JOIN products p ON s.product_id = p.product_id;

-- ==========================================
-- Query 2: Revenue by Branch
-- ==========================================
SELECT
    s.branch,
    SUM(s.quantity * p.price) AS total_revenue
FROM
    sales s
    JOIN products p ON s.product_id = p.product_id
GROUP BY
    s.branch
ORDER BY
    total_revenue DESC;

-- ==========================================
-- Query 3: Top Selling Products
-- ==========================================
SELECT
    p.product_name,
    SUM(s.quantity) AS total_quantity_sold
FROM
    sales s
    JOIN products p ON s.product_id = p.product_id
GROUP BY
    p.product_name
ORDER BY
    total_quantity_sold DESC;

-- ==========================================
-- Query 4: Revenue by Product
-- ==========================================
SELECT
    p.product_name,
    SUM(s.quantity * p.price) AS revenue
FROM
    sales s
    JOIN products p ON s.product_id = p.product_id
GROUP BY
    p.product_name
ORDER BY
    revenue DESC;

-- ==========================================
-- Query 5: Sales by Customer
-- ==========================================
SELECT
    c.name,
    COUNT(s.sale_id) AS total_orders,
    SUM(s.quantity * p.price) AS total_spent
FROM
    customers c
    JOIN sales s ON c.customer_id = s.customer_id
    JOIN products p ON s.product_id = p.product_id
GROUP BY
    c.name
ORDER BY
    total_spent DESC;

-- ==========================================
-- Query 6: Average Order Value
-- ==========================================
SELECT
    AVG(s.quantity * p.price) AS average_order_value
FROM
    sales s
    JOIN products p ON s.product_id = p.product_id;

-- ==========================================
-- Query 7: Quantity Sold by Branch
-- ==========================================
SELECT
    branch,
    SUM(quantity) AS total_quantity
FROM
    sales
GROUP BY
    branch
ORDER BY
    total_quantity DESC;

-- ==========================================
-- Query 8: Customers by City
-- ==========================================
SELECT
    city,
    COUNT(*) AS total_customers
FROM
    customers
GROUP BY
    city
ORDER BY
    total_customers DESC;