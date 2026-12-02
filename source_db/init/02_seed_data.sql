-- =====================================================
-- E-COMMERCE SAMPLE DATA
-- PostgreSQL 16
-- =====================================================

-- 1. CUSTOMERS
INSERT INTO customers
(first_name, last_name, email, phone, city, state, country)
VALUES
('Rahul', 'Sharma', 'rahul@example.com', '9876543210', 'Delhi', 'Delhi', 'India'),
('Priya', 'Verma', 'priya@example.com', '9876543211', 'Mumbai', 'Maharashtra', 'India'),
('Amit', 'Kumar', 'amit@example.com', '9876543212', 'Bengaluru', 'Karnataka', 'India'),
('Sneha', 'Gupta', 'sneha@example.com', '9876543213', 'Pune', 'Maharashtra', 'India'),
('Arjun', 'Singh', 'arjun@example.com', '9876543214', 'Rohtak', 'Haryana', 'India');

-- 2. CATEGORIES
INSERT INTO categories (category_name, description)
VALUES
('Electronics', 'Electronic devices and accessories'),
('Clothing', 'Fashion and apparel'),
('Home & Kitchen', 'Home appliances and kitchen products'),
('Books', 'Books and educational material');

-- 3. PRODUCTS
INSERT INTO products
(category_id, product_name, sku, description, price, cost_price)
VALUES
((SELECT category_id FROM categories WHERE category_name = 'Electronics'),
 'Wireless Headphones', 'ELEC-001', 'Bluetooth wireless headphones', 3000, 2000),

((SELECT category_id FROM categories WHERE category_name = 'Electronics'),
 'Mechanical Keyboard', 'ELEC-002', 'Mechanical computer keyboard', 1500, 900),

((SELECT category_id FROM categories WHERE category_name = 'Electronics'),
 'USB-C Cable', 'ELEC-003', 'Fast charging USB-C cable', 500, 200),

((SELECT category_id FROM categories WHERE category_name = 'Clothing'),
 'Cotton T-Shirt', 'CLO-001', 'Regular fit cotton t-shirt', 600, 300),

((SELECT category_id FROM categories WHERE category_name = 'Clothing'),
 'Denim Jeans', 'CLO-002', 'Classic blue denim jeans', 1500, 800),

((SELECT category_id FROM categories WHERE category_name = 'Home & Kitchen'),
 'Coffee Maker', 'HOME-001', 'Automatic coffee maker', 4500, 3000),

((SELECT category_id FROM categories WHERE category_name = 'Home & Kitchen'),
 'Water Bottle', 'HOME-002', 'Stainless steel water bottle', 750, 400),

((SELECT category_id FROM categories WHERE category_name = 'Books'),
 'Data Engineering Fundamentals', 'BOOK-001',
 'Introduction to modern data engineering', 550, 250);

-- 4. ORDERS
INSERT INTO orders
(order_number, customer_id, order_status, subtotal,
 tax_amount, shipping_amount, discount_amount,
 total_amount, order_date)
VALUES
('ORD-1001',
 (SELECT customer_id FROM customers WHERE email = 'rahul@example.com'),
 'delivered', 2500, 200, 100, 100, 2700,
 '2026-11-01 10:00:00+05:30'),

('ORD-1002',
 (SELECT customer_id FROM customers WHERE email = 'priya@example.com'),
 'shipped', 3000, 240, 0, 0, 3240,
 '2026-11-03 11:30:00+05:30'),

('ORD-1003',
 (SELECT customer_id FROM customers WHERE email = 'amit@example.com'),
 'cancelled', 1200, 96, 100, 0, 1396,
 '2026-11-05 14:00:00+05:30'),

('ORD-1004',
 (SELECT customer_id FROM customers WHERE email = 'rahul@example.com'),
 'delivered', 4500, 360, 0, 360, 4500,
 '2026-11-10 09:15:00+05:30'),

('ORD-1005',
 (SELECT customer_id FROM customers WHERE email = 'sneha@example.com'),
 'processing', 2000, 160, 100, 200, 2060,
 '2026-11-15 16:45:00+05:30'),

('ORD-1006',
 (SELECT customer_id FROM customers WHERE email = 'arjun@example.com'),
 'delivered', 750, 60, 100, 0, 910,
 '2026-11-20 12:00:00+05:30'),

('ORD-1007',
 (SELECT customer_id FROM customers WHERE email = 'priya@example.com'),
 'refunded', 1500, 120, 100, 0, 1720,
 '2026-11-25 18:30:00+05:30'),

('ORD-1008',
 (SELECT customer_id FROM customers WHERE email = 'amit@example.com'),
 'pending', 500, 40, 100, 50, 590,
 '2026-12-01 10:30:00+05:30');

-- 5. ORDER ITEMS
INSERT INTO order_items
(order_id, product_id, product_name, sku, quantity,
 unit_price, discount_amount, line_total)
VALUES
((SELECT order_id FROM orders WHERE order_number = 'ORD-1001'),
 (SELECT product_id FROM products WHERE sku = 'ELEC-003'),
 'USB-C Cable', 'ELEC-003', 2, 500, 0, 1000),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1001'),
 (SELECT product_id FROM products WHERE sku = 'ELEC-002'),
 'Mechanical Keyboard', 'ELEC-002', 1, 1500, 0, 1500),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1002'),
 (SELECT product_id FROM products WHERE sku = 'ELEC-001'),
 'Wireless Headphones', 'ELEC-001', 1, 3000, 0, 3000),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1003'),
 (SELECT product_id FROM products WHERE sku = 'CLO-001'),
 'Cotton T-Shirt', 'CLO-001', 2, 600, 0, 1200),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1004'),
 (SELECT product_id FROM products WHERE sku = 'HOME-001'),
 'Coffee Maker', 'HOME-001', 1, 4500, 0, 4500),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1005'),
 (SELECT product_id FROM products WHERE sku = 'CLO-002'),
 'Denim Jeans', 'CLO-002', 1, 1500, 0, 1500),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1005'),
 (SELECT product_id FROM products WHERE sku = 'ELEC-003'),
 'USB-C Cable', 'ELEC-003', 1, 500, 0, 500),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1006'),
 (SELECT product_id FROM products WHERE sku = 'HOME-002'),
 'Water Bottle', 'HOME-002', 1, 750, 0, 750),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1007'),
 (SELECT product_id FROM products WHERE sku = 'ELEC-002'),
 'Mechanical Keyboard', 'ELEC-002', 1, 1500, 0, 1500),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1008'),
 (SELECT product_id FROM products WHERE sku = 'BOOK-001'),
 'Data Engineering Fundamentals', 'BOOK-001', 1, 550, 50, 500);

-- 6. PAYMENTS
INSERT INTO payments
(order_id, payment_type, payment_method, payment_status,
 amount, transaction_reference, payment_date)
VALUES
((SELECT order_id FROM orders WHERE order_number = 'ORD-1001'),
 'charge', 'upi', 'succeeded', 2700, 'TXN-1001',
 '2026-11-01 10:05:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1002'),
 'charge', 'card', 'succeeded', 3240, 'TXN-1002',
 '2026-11-03 11:35:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1003'),
 'charge', 'upi', 'failed', 1396, 'TXN-1003',
 '2026-11-05 14:05:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1004'),
 'charge', 'card', 'succeeded', 4500, 'TXN-1004',
 '2026-11-10 09:20:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1005'),
 'charge', 'upi', 'succeeded', 2060, 'TXN-1005',
 '2026-11-15 16:50:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1006'),
 'charge', 'cod', 'succeeded', 910, 'TXN-1006',
 '2026-11-20 12:05:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1007'),
 'charge', 'card', 'succeeded', 1720, 'TXN-1007',
 '2026-11-25 18:35:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1007'),
 'refund', 'card', 'succeeded', 1720, 'REF-1007',
 '2026-11-27 10:00:00+05:30'),

((SELECT order_id FROM orders WHERE order_number = 'ORD-1008'),
 'charge', 'upi', 'pending', 590, 'TXN-1008',
 '2026-12-01 10:35:00+05:30');
