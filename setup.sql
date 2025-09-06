-- Grocery Store Management System Database Setup
-- Run this script to create the database and initial data

-- Create database
CREATE DATABASE IF NOT EXISTS grocery_store;
USE grocery_store;

-- Create products table
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT NOT NULL DEFAULT 0,
    min_stock_level INT NOT NULL DEFAULT 5,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Create sales table
CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- Create inventory_logs table
CREATE TABLE IF NOT EXISTS inventory_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    action_type ENUM('stock_in', 'stock_out', 'adjustment') NOT NULL,
    quantity_change INT NOT NULL,
    previous_quantity INT NOT NULL,
    new_quantity INT NOT NULL,
    reason VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- Insert sample data
INSERT INTO products (name, category, price, stock_quantity, min_stock_level, description) VALUES
('Apples', 'Fruits', 2.99, 50, 10, 'Fresh red apples'),
('Bananas', 'Fruits', 1.99, 30, 15, 'Yellow bananas'),
('Oranges', 'Fruits', 3.49, 25, 8, 'Sweet oranges'),
('Carrots', 'Vegetables', 1.49, 40, 12, 'Fresh carrots'),
('Lettuce', 'Vegetables', 2.99, 20, 5, 'Crisp lettuce'),
('Tomatoes', 'Vegetables', 2.49, 35, 10, 'Ripe tomatoes'),
('Milk', 'Dairy', 3.99, 15, 5, 'Whole milk 1 gallon'),
('Cheese', 'Dairy', 4.99, 20, 8, 'Cheddar cheese'),
('Yogurt', 'Dairy', 1.99, 25, 10, 'Greek yogurt'),
('Chicken Breast', 'Meat', 6.99, 12, 5, 'Fresh chicken breast'),
('Ground Beef', 'Meat', 5.99, 8, 3, 'Ground beef 1lb'),
('Bread', 'Bakery', 2.49, 15, 5, 'White bread loaf'),
('Croissants', 'Bakery', 3.99, 10, 3, 'Buttery croissants'),
('Coca Cola', 'Beverages', 1.99, 30, 10, '12 pack cans'),
('Orange Juice', 'Beverages', 3.49, 12, 5, 'Fresh orange juice'),
('Chips', 'Snacks', 2.99, 25, 8, 'Potato chips'),
('Cookies', 'Snacks', 3.49, 18, 6, 'Chocolate chip cookies'),
('Canned Beans', 'Canned Goods', 1.49, 20, 8, 'Black beans'),
('Canned Corn', 'Canned Goods', 1.29, 15, 6, 'Sweet corn'),
('Frozen Pizza', 'Frozen', 4.99, 8, 3, 'Pepperoni pizza');

-- Create indexes for better performance
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_stock ON products(stock_quantity);
CREATE INDEX idx_sales_date ON sales(sale_date);
CREATE INDEX idx_sales_product ON sales(product_id);
CREATE INDEX idx_inventory_logs_date ON inventory_logs(created_at);
CREATE INDEX idx_inventory_logs_product ON inventory_logs(product_id);

-- Create a view for low stock products
CREATE VIEW low_stock_products AS
SELECT id, name, category, stock_quantity, min_stock_level, price
FROM products
WHERE stock_quantity <= min_stock_level;

-- Create a view for daily sales summary
CREATE VIEW daily_sales_summary AS
SELECT 
    DATE(sale_date) as sale_date,
    COUNT(*) as total_transactions,
    SUM(quantity) as total_quantity_sold,
    SUM(total_amount) as total_revenue
FROM sales
GROUP BY DATE(sale_date)
ORDER BY sale_date DESC;

-- Create a view for product sales performance
CREATE VIEW product_sales_performance AS
SELECT 
    p.id,
    p.name,
    p.category,
    p.price,
    p.stock_quantity,
    COALESCE(SUM(s.quantity), 0) as total_sold,
    COALESCE(SUM(s.total_amount), 0) as total_revenue,
    COALESCE(COUNT(s.id), 0) as sale_count
FROM products p
LEFT JOIN sales s ON p.id = s.product_id
GROUP BY p.id, p.name, p.category, p.price, p.stock_quantity
ORDER BY total_revenue DESC;