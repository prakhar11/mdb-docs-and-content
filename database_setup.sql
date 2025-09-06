-- Grocery Store Management System Database Setup
-- Run this script to create the database and tables

CREATE DATABASE IF NOT EXISTS grocery_store;
USE grocery_store;

-- Users table
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(120) NOT NULL,
    role VARCHAR(20) DEFAULT 'employee',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Categories table
CREATE TABLE IF NOT EXISTS category (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Products table
CREATE TABLE IF NOT EXISTS product (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price FLOAT NOT NULL,
    cost FLOAT NOT NULL,
    stock_quantity INT DEFAULT 0,
    min_stock_level INT DEFAULT 10,
    category_id INT NOT NULL,
    barcode VARCHAR(50) UNIQUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES category(id)
);

-- Sales table
CREATE TABLE IF NOT EXISTS sale (
    id INT AUTO_INCREMENT PRIMARY KEY,
    total_amount FLOAT NOT NULL,
    tax_amount FLOAT DEFAULT 0,
    discount_amount FLOAT DEFAULT 0,
    payment_method VARCHAR(20) NOT NULL,
    user_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user(id)
);

-- Sale items table
CREATE TABLE IF NOT EXISTS sale_item (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price FLOAT NOT NULL,
    total_price FLOAT NOT NULL,
    FOREIGN KEY (sale_id) REFERENCES sale(id),
    FOREIGN KEY (product_id) REFERENCES product(id)
);

-- Suppliers table
CREATE TABLE IF NOT EXISTS supplier (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    contact_person VARCHAR(100),
    email VARCHAR(120),
    phone VARCHAR(20),
    address TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Insert default admin user (password: admin123)
INSERT IGNORE INTO user (username, email, password_hash, role) VALUES 
('admin', 'admin@grocerystore.com', 'scrypt:32768:8:1$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4/LewdBPj4', 'admin');

-- Insert default categories
INSERT IGNORE INTO category (name, description) VALUES 
('Fruits & Vegetables', 'Fresh fruits and vegetables'),
('Dairy Products', 'Milk, cheese, yogurt, etc.'),
('Meat & Poultry', 'Fresh meat and poultry products'),
('Bakery', 'Bread, pastries, and baked goods'),
('Beverages', 'Drinks, juices, and beverages'),
('Snacks', 'Chips, cookies, and snack items'),
('Household', 'Cleaning supplies and household items'),
('Personal Care', 'Health and beauty products');

-- Insert sample products
INSERT IGNORE INTO product (name, description, price, cost, stock_quantity, min_stock_level, category_id, barcode) VALUES 
('Apples', 'Fresh red apples', 2.99, 1.50, 50, 10, 1, '1234567890123'),
('Bananas', 'Fresh yellow bananas', 1.99, 0.80, 30, 10, 1, '1234567890124'),
('Milk', 'Whole milk 1 gallon', 3.49, 2.00, 25, 5, 2, '1234567890125'),
('Bread', 'White bread loaf', 2.49, 1.20, 20, 5, 4, '1234567890126'),
('Chicken Breast', 'Fresh chicken breast', 5.99, 3.50, 15, 5, 3, '1234567890127'),
('Coca Cola', '12 pack cans', 4.99, 2.50, 40, 10, 5, '1234567890128'),
('Potato Chips', 'Lays original chips', 3.99, 2.00, 35, 10, 6, '1234567890129'),
('Toilet Paper', '4 pack toilet paper', 8.99, 5.00, 20, 5, 7, '1234567890130');