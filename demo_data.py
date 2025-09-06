#!/usr/bin/env python3
"""
Demo data script for Grocery Store Management System
This script adds sample data to demonstrate the system functionality
"""

import os
import sys
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load environment variables
load_dotenv()

def get_database_connection():
    """Get database connection"""
    try:
        connection = mysql.connector.connect(
            host=os.getenv('MYSQL_HOST', 'localhost'),
            user=os.getenv('MYSQL_USER', 'root'),
            password=os.getenv('MYSQL_PASSWORD', ''),
            database=os.getenv('MYSQL_DB', 'grocery_store')
        )
        return connection
    except Error as e:
        print(f"❌ Database connection failed: {e}")
        return None

def add_demo_products():
    """Add demo products to the database"""
    connection = get_database_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        # Demo products data
        demo_products = [
            # Fruits & Vegetables
            ('Organic Bananas', 'Fruits & Vegetables', 1.99, 100, 'Fresh organic bananas from local farms'),
            ('Red Apples', 'Fruits & Vegetables', 2.49, 75, 'Crisp red apples, perfect for snacking'),
            ('Carrots', 'Fruits & Vegetables', 1.29, 50, 'Fresh carrots, great for cooking'),
            ('Spinach', 'Fruits & Vegetables', 2.99, 30, 'Organic baby spinach leaves'),
            ('Tomatoes', 'Fruits & Vegetables', 3.49, 40, 'Vine-ripened tomatoes'),
            
            # Dairy Products
            ('Whole Milk', 'Dairy Products', 3.99, 25, 'Fresh whole milk, 1 gallon'),
            ('Greek Yogurt', 'Dairy Products', 4.99, 20, 'Creamy Greek yogurt, vanilla flavor'),
            ('Cheddar Cheese', 'Dairy Products', 5.99, 15, 'Sharp cheddar cheese, 8 oz block'),
            ('Butter', 'Dairy Products', 4.49, 18, 'Unsalted butter, 1 lb'),
            ('Eggs', 'Dairy Products', 2.99, 12, 'Farm-fresh eggs, dozen'),
            
            # Meat & Poultry
            ('Chicken Breast', 'Meat & Poultry', 6.99, 20, 'Boneless chicken breast, per lb'),
            ('Ground Beef', 'Meat & Poultry', 5.99, 15, 'Lean ground beef, 80/20, per lb'),
            ('Salmon Fillet', 'Meat & Poultry', 12.99, 8, 'Fresh Atlantic salmon fillet, per lb'),
            ('Pork Chops', 'Meat & Poultry', 7.99, 12, 'Bone-in pork chops, per lb'),
            ('Turkey Breast', 'Meat & Poultry', 8.99, 10, 'Fresh turkey breast, per lb'),
            
            # Bakery
            ('Whole Wheat Bread', 'Bakery', 2.99, 25, 'Fresh whole wheat bread loaf'),
            ('Croissants', 'Bakery', 3.99, 20, 'Buttery croissants, 6 pack'),
            ('Bagels', 'Bakery', 4.49, 15, 'Everything bagels, 6 pack'),
            ('Muffins', 'Bakery', 5.99, 12, 'Blueberry muffins, 4 pack'),
            ('Donuts', 'Bakery', 6.99, 8, 'Assorted donuts, 6 pack'),
            
            # Beverages
            ('Orange Juice', 'Beverages', 4.99, 20, 'Fresh squeezed orange juice, 64 oz'),
            ('Coffee Beans', 'Beverages', 8.99, 15, 'Premium coffee beans, 1 lb bag'),
            ('Green Tea', 'Beverages', 3.99, 30, 'Organic green tea, 20 bags'),
            ('Sparkling Water', 'Beverages', 1.99, 50, 'Sparkling water, 12 pack'),
            ('Energy Drink', 'Beverages', 2.49, 25, 'Energy drink, 12 oz can'),
            
            # Snacks
            ('Potato Chips', 'Snacks', 3.99, 40, 'Classic potato chips, family size'),
            ('Chocolate Cookies', 'Snacks', 4.99, 30, 'Chocolate chip cookies, 24 pack'),
            ('Mixed Nuts', 'Snacks', 7.99, 20, 'Premium mixed nuts, 16 oz'),
            ('Granola Bars', 'Snacks', 5.99, 35, 'Oat granola bars, 12 pack'),
            ('Popcorn', 'Snacks', 2.99, 25, 'Microwave popcorn, 12 pack'),
            
            # Canned Goods
            ('Canned Tomatoes', 'Canned Goods', 1.99, 60, 'Diced tomatoes in juice, 14.5 oz'),
            ('Black Beans', 'Canned Goods', 1.49, 45, 'Black beans, 15 oz can'),
            ('Chicken Broth', 'Canned Goods', 2.49, 30, 'Low sodium chicken broth, 32 oz'),
            ('Tuna', 'Canned Goods', 2.99, 25, 'Albacore tuna in water, 5 oz'),
            ('Corn', 'Canned Goods', 1.29, 40, 'Sweet corn, 15 oz can'),
            
            # Frozen Foods
            ('Frozen Pizza', 'Frozen Foods', 6.99, 15, 'Pepperoni pizza, 12 inch'),
            ('Frozen Vegetables', 'Frozen Foods', 2.99, 35, 'Mixed frozen vegetables, 16 oz'),
            ('Ice Cream', 'Frozen Foods', 4.99, 20, 'Vanilla ice cream, 1.5 quart'),
            ('Frozen Berries', 'Frozen Foods', 3.99, 25, 'Mixed frozen berries, 12 oz'),
            ('Frozen Waffles', 'Frozen Foods', 3.49, 18, 'Buttermilk waffles, 10 count')
        ]
        
        # Insert demo products
        insert_query = """
            INSERT INTO products (name, category, price, stock_quantity, description)
            VALUES (%s, %s, %s, %s, %s)
        """
        
        cursor.executemany(insert_query, demo_products)
        connection.commit()
        
        print(f"✅ Added {len(demo_products)} demo products")
        cursor.close()
        connection.close()
        return True
        
    except Error as e:
        print(f"❌ Failed to add demo products: {e}")
        return False

def add_demo_sales():
    """Add demo sales data"""
    connection = get_database_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        # Get some product IDs for sales
        cursor.execute("SELECT id, name, price FROM products LIMIT 10")
        products = cursor.fetchall()
        
        if not products:
            print("❌ No products found. Please add products first.")
            return False
        
        # Demo sales data
        demo_sales = []
        import random
        from datetime import datetime, timedelta
        
        # Generate sales for the last 30 days
        for i in range(50):
            product = random.choice(products)
            quantity = random.randint(1, 5)
            unit_price = float(product[2])
            total_amount = quantity * unit_price
            
            # Random date within last 30 days
            days_ago = random.randint(0, 30)
            sale_date = datetime.now() - timedelta(days=days_ago)
            
            demo_sales.append((
                product[0],  # product_id
                quantity,
                unit_price,
                total_amount,
                sale_date
            ))
        
        # Insert demo sales
        insert_query = """
            INSERT INTO sales (product_id, quantity, unit_price, total_amount, sale_date)
            VALUES (%s, %s, %s, %s, %s)
        """
        
        cursor.executemany(insert_query, demo_sales)
        connection.commit()
        
        print(f"✅ Added {len(demo_sales)} demo sales")
        cursor.close()
        connection.close()
        return True
        
    except Error as e:
        print(f"❌ Failed to add demo sales: {e}")
        return False

def main():
    """Main function"""
    print("🏪 Adding Demo Data to Grocery Store Management System")
    print("=" * 60)
    
    # Check if database exists and has tables
    connection = get_database_connection()
    if not connection:
        print("❌ Cannot connect to database. Please run setup.py first.")
        sys.exit(1)
    
    try:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        if not tables:
            print("❌ Database tables not found. Please run the main application first to create tables.")
            sys.exit(1)
        
        cursor.close()
        connection.close()
        
        # Add demo data
        print("📦 Adding demo products...")
        if add_demo_products():
            print("✅ Demo products added successfully")
        else:
            print("❌ Failed to add demo products")
            return
        
        print("\n🛒 Adding demo sales...")
        if add_demo_sales():
            print("✅ Demo sales added successfully")
        else:
            print("❌ Failed to add demo sales")
            return
        
        print("\n🎉 Demo data added successfully!")
        print("\nYou can now:")
        print("1. Run: python app.py")
        print("2. Open: http://localhost:5000")
        print("3. Explore the system with sample data!")
        
    except Error as e:
        print(f"❌ Database error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()