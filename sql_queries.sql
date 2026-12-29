CREATE DATABASE IF NOT EXISTS wholesale_pumps;
USE wholesale_pumps;

-- 1. Schema Creation
CREATE TABLE products (
    product_id VARCHAR(10) PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    unit_cost DECIMAL(10,2),
    selling_price DECIMAL(10,2),
    gst_rate INT,
    reorder_level INT
);

CREATE TABLE dealers (
    dealer_id VARCHAR(10) PRIMARY KEY,
    dealer_name VARCHAR(100),
    city VARCHAR(50),
    credit_limit DECIMAL(12,2)
);

CREATE TABLE orders (
    order_id VARCHAR(15) PRIMARY KEY,
    order_date DATE,
    dealer_id VARCHAR(10),
    product_id VARCHAR(10),
    quantity INT,
    subtotal DECIMAL(12,2),
    gst_amount DECIMAL(12,2),
    total_amount DECIMAL(12,2),
    payment_status VARCHAR(20),
    days_pending INT,
    FOREIGN KEY (dealer_id) REFERENCES dealers(dealer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE TABLE inventory (
    product_id VARCHAR(10) PRIMARY KEY,
    current_stock INT,
    last_sold_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- 2. Monthly Revenue & MoM Growth (CTE + Window Function)
WITH monthly_sales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(subtotal) AS revenue
    FROM orders
    GROUP BY 1
)
SELECT 
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS prev_month_revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY month)) * 100.0 / LAG(revenue) OVER (ORDER BY month), 2) AS mom_growth_pct
FROM monthly_sales
ORDER BY month;

-- 3. Slow-Moving / Dead Stock Alert (No sales in > 90 days)
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    i.current_stock,
    i.last_sold_date,
    (i.current_stock * p.unit_cost) AS capital_tied_up
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE DATEDIFF('2025-12-31', i.last_sold_date) > 90
ORDER BY capital_tied_up DESC;

-- 4. Stock-Out Risk Alert
SELECT 
    p.product_id,
    p.product_name,
    i.current_stock,
    p.reorder_level
FROM inventory i
JOIN products p ON i.product_id = p.product_id
WHERE i.current_stock < p.reorder_level
ORDER BY (p.reorder_level - i.current_stock) DESC;

-- 5. Dealer Payment Aging Buckets (30/60/90 Days)
SELECT 
    CASE 
        WHEN days_pending BETWEEN 1 AND 30 THEN '0-30 Days'
        WHEN days_pending BETWEEN 31 AND 60 THEN '31-60 Days'
        WHEN days_pending BETWEEN 61 AND 90 THEN '61-90 Days'
        ELSE '90+ Days'
    END AS aging_bucket,
    COUNT(order_id) AS overdue_orders,
    SUM(total_amount) AS overdue_amount
FROM orders
WHERE payment_status IN ('Pending', 'Overdue')
GROUP BY aging_bucket;
