-- Grocery Store Management System Database Schema
-- This file contains the complete database schema for the application

-- Create database
CREATE DATABASE IF NOT EXISTS grocery_store;
USE grocery_store;

-- Categories table
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products table
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT NOT NULL DEFAULT 0,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_category (category),
    INDEX idx_name (name),
    INDEX idx_stock (stock_quantity)
);

-- Sales table
CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    quantity INT NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE SET NULL,
    INDEX idx_sale_date (sale_date),
    INDEX idx_product (product_id)
);

-- Suppliers table (for future use)
CREATE TABLE IF NOT EXISTS suppliers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    contact_person VARCHAR(255),
    phone VARCHAR(20),
    email VARCHAR(255),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Users table (for future authentication)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'manager', 'employee') DEFAULT 'employee',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Purchase orders table (for future use)
CREATE TABLE IF NOT EXISTS purchase_orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_id INT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10,2) DEFAULT 0,
    status ENUM('pending', 'ordered', 'received', 'cancelled') DEFAULT 'pending',
    notes TEXT,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(id) ON DELETE SET NULL
);

-- Purchase order items table (for future use)
CREATE TABLE IF NOT EXISTS purchase_order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    purchase_order_id INT,
    product_id INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (purchase_order_id) REFERENCES purchase_orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- Insert sample categories
INSERT IGNORE INTO categories (name, description) VALUES
('Fruits & Vegetables', 'Fresh fruits and vegetables'),
('Dairy Products', 'Milk, cheese, yogurt, and other dairy items'),
('Meat & Poultry', 'Fresh meat and poultry products'),
('Bakery', 'Bread, pastries, and baked goods'),
('Beverages', 'Drinks, juices, and beverages'),
('Snacks', 'Chips, cookies, and snack items'),
('Frozen Foods', 'Frozen vegetables, meals, and desserts'),
('Household', 'Cleaning supplies and household items'),
('Health & Beauty', 'Personal care and health products'),
('Baby Care', 'Baby food, diapers, and care products');

-- Insert sample products
INSERT IGNORE INTO products (name, category, price, stock_quantity, description) VALUES
-- Fruits & Vegetables
('Apples', 'Fruits & Vegetables', 2.99, 50, 'Fresh red apples, per lb'),
('Bananas', 'Fruits & Vegetables', 1.99, 75, 'Yellow bananas, per bunch'),
('Oranges', 'Fruits & Vegetables', 3.49, 40, 'Fresh oranges, per lb'),
('Carrots', 'Fruits & Vegetables', 1.49, 60, 'Fresh carrots, per lb'),
('Lettuce', 'Fruits & Vegetables', 2.49, 25, 'Fresh lettuce head'),
('Tomatoes', 'Fruits & Vegetables', 2.99, 35, 'Fresh tomatoes, per lb'),

-- Dairy Products
('Milk', 'Dairy Products', 3.49, 30, 'Whole milk, 1 gallon'),
('Cheese', 'Dairy Products', 4.99, 20, 'Cheddar cheese, 8 oz'),
('Yogurt', 'Dairy Products', 1.99, 45, 'Greek yogurt, 6 oz'),
('Butter', 'Dairy Products', 3.99, 15, 'Unsalted butter, 1 lb'),
('Eggs', 'Dairy Products', 2.99, 24, 'Large eggs, dozen'),

-- Meat & Poultry
('Chicken Breast', 'Meat & Poultry', 8.99, 20, 'Fresh chicken breast, per lb'),
('Ground Beef', 'Meat & Poultry', 6.99, 15, 'Ground beef, per lb'),
('Salmon', 'Meat & Poultry', 12.99, 8, 'Fresh salmon fillet, per lb'),
('Pork Chops', 'Meat & Poultry', 7.99, 12, 'Pork chops, per lb'),

-- Bakery
('Bread', 'Bakery', 2.49, 25, 'White sandwich bread'),
('Croissants', 'Bakery', 3.99, 18, 'Fresh croissants, 6 pack'),
('Bagels', 'Bakery', 2.99, 20, 'Everything bagels, 6 pack'),
('Muffins', 'Bakery', 4.99, 15, 'Blueberry muffins, 6 pack'),

-- Beverages
('Orange Juice', 'Beverages', 4.99, 15, 'Fresh orange juice, 64 oz'),
('Coffee', 'Beverages', 8.99, 10, 'Ground coffee, 12 oz'),
('Tea', 'Beverages', 3.99, 20, 'Green tea bags, 20 count'),
('Soda', 'Beverages', 1.99, 50, 'Cola, 12 pack'),

-- Snacks
('Potato Chips', 'Snacks', 3.99, 40, 'Classic potato chips, 8 oz'),
('Cookies', 'Snacks', 2.99, 35, 'Chocolate chip cookies, 12 oz'),
('Nuts', 'Snacks', 5.99, 25, 'Mixed nuts, 16 oz'),
('Crackers', 'Snacks', 2.49, 30, 'Saltine crackers, 16 oz'),

-- Frozen Foods
('Frozen Pizza', 'Frozen Foods', 6.99, 12, 'Pepperoni frozen pizza'),
('Ice Cream', 'Frozen Foods', 4.99, 20, 'Vanilla ice cream, 1 qt'),
('Frozen Vegetables', 'Frozen Foods', 2.99, 25, 'Mixed vegetables, 16 oz'),
('Frozen Meals', 'Frozen Foods', 3.99, 18, 'Frozen dinner, single serve'),

-- Household
('Dish Soap', 'Household', 2.99, 20, 'Dishwashing liquid, 25 oz'),
('Paper Towels', 'Household', 4.99, 15, 'Paper towels, 2 pack'),
('Trash Bags', 'Household', 3.99, 12, 'Garbage bags, 20 count'),
('Laundry Detergent', 'Household', 8.99, 8, 'Laundry detergent, 64 oz');

-- Insert sample sales (optional - for demonstration)
INSERT IGNORE INTO sales (product_id, quantity, total_price) VALUES
(1, 2, 5.98),  -- Apples
(2, 1, 1.99),  -- Bananas
(7, 1, 3.49),  -- Milk
(11, 1, 2.49), -- Bread
(15, 1, 4.99), -- Orange Juice
(19, 2, 7.98), -- Potato Chips
(23, 1, 6.99), -- Frozen Pizza
(1, 3, 8.97),  -- Apples again
(3, 2, 6.98),  -- Oranges
(8, 1, 4.99);  -- Cheese

-- Create views for common queries
CREATE OR REPLACE VIEW product_sales_summary AS
SELECT 
    p.id,
    p.name,
    p.category,
    p.price,
    p.stock_quantity,
    COALESCE(SUM(s.quantity), 0) as total_sold,
    COALESCE(SUM(s.total_price), 0) as total_revenue,
    CASE 
        WHEN p.stock_quantity = 0 THEN 'Out of Stock'
        WHEN p.stock_quantity < 10 THEN 'Low Stock'
        ELSE 'In Stock'
    END as stock_status
FROM products p
LEFT JOIN sales s ON p.id = s.product_id
GROUP BY p.id, p.name, p.category, p.price, p.stock_quantity;

-- Create view for daily sales
CREATE OR REPLACE VIEW daily_sales AS
SELECT 
    DATE(sale_date) as sale_date,
    COUNT(*) as total_sales,
    SUM(quantity) as total_quantity,
    SUM(total_price) as total_revenue
FROM sales
GROUP BY DATE(sale_date)
ORDER BY sale_date DESC;

-- Create indexes for better performance
CREATE INDEX idx_products_stock_low ON products(stock_quantity) WHERE stock_quantity < 10;
CREATE INDEX idx_sales_date_product ON sales(sale_date, product_id);
CREATE INDEX idx_products_category_stock ON products(category, stock_quantity);

-- Grant permissions (adjust as needed for your setup)
-- GRANT ALL PRIVILEGES ON grocery_store.* TO 'grocery_user'@'localhost';
-- FLUSH PRIVILEGES;