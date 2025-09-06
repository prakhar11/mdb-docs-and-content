#!/usr/bin/env python3
"""
Sample Data Generator for Grocery Store Management System
This script populates the database with sample data for testing and demonstration.
"""

import pymysql
import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'grocery_store'),
    'charset': 'utf8mb4'
}

def get_db_connection():
    """Create database connection"""
    try:
        connection = pymysql.connect(**DB_CONFIG)
        return connection
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def clear_tables():
    """Clear all tables"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Clear tables in reverse order of dependencies
            cursor.execute("DELETE FROM order_items")
            cursor.execute("DELETE FROM orders")
            cursor.execute("DELETE FROM products")
            cursor.execute("DELETE FROM customers")
            cursor.execute("DELETE FROM suppliers")
        connection.commit()
        print("Tables cleared successfully")
        return True
    except Exception as e:
        print(f"Error clearing tables: {e}")
        return False
    finally:
        connection.close()

def insert_sample_products():
    """Insert sample products"""
    connection = get_db_connection()
    if not connection:
        return False
    
    products = [
        # Fruits
        ("Apple", "Fruits", 1.99, 50, "Fresh red apples"),
        ("Banana", "Fruits", 0.79, 100, "Yellow bananas"),
        ("Orange", "Fruits", 2.49, 75, "Sweet oranges"),
        ("Grapes", "Fruits", 3.99, 30, "Red seedless grapes"),
        ("Strawberry", "Fruits", 4.99, 25, "Fresh strawberries"),
        ("Mango", "Fruits", 2.99, 40, "Sweet mangoes"),
        ("Pineapple", "Fruits", 3.49, 20, "Fresh pineapple"),
        ("Watermelon", "Fruits", 5.99, 15, "Large watermelon"),
        
        # Vegetables
        ("Carrot", "Vegetables", 1.49, 60, "Fresh carrots"),
        ("Broccoli", "Vegetables", 2.99, 35, "Fresh broccoli"),
        ("Tomato", "Vegetables", 2.49, 80, "Ripe tomatoes"),
        ("Lettuce", "Vegetables", 1.99, 45, "Fresh lettuce"),
        ("Onion", "Vegetables", 1.29, 70, "Yellow onions"),
        ("Potato", "Vegetables", 1.79, 90, "Russet potatoes"),
        ("Bell Pepper", "Vegetables", 2.99, 40, "Red bell peppers"),
        ("Cucumber", "Vegetables", 1.49, 55, "Fresh cucumbers"),
        
        # Dairy
        ("Milk", "Dairy", 3.49, 25, "Whole milk 1 gallon"),
        ("Cheese", "Dairy", 4.99, 30, "Cheddar cheese"),
        ("Yogurt", "Dairy", 2.99, 40, "Greek yogurt"),
        ("Butter", "Dairy", 3.99, 20, "Unsalted butter"),
        ("Eggs", "Dairy", 2.49, 50, "Large eggs dozen"),
        ("Cream", "Dairy", 2.99, 15, "Heavy cream"),
        
        # Meat
        ("Chicken Breast", "Meat", 6.99, 20, "Boneless chicken breast"),
        ("Ground Beef", "Meat", 5.99, 25, "Ground beef 80/20"),
        ("Salmon", "Meat", 12.99, 10, "Fresh salmon fillet"),
        ("Pork Chops", "Meat", 7.99, 15, "Bone-in pork chops"),
        ("Turkey", "Meat", 4.99, 12, "Ground turkey"),
        
        # Bakery
        ("Bread", "Bakery", 2.99, 30, "Whole wheat bread"),
        ("Croissant", "Bakery", 1.99, 25, "Buttery croissants"),
        ("Bagel", "Bakery", 1.49, 40, "Everything bagels"),
        ("Muffin", "Bakery", 2.49, 20, "Blueberry muffins"),
        ("Cake", "Bakery", 15.99, 5, "Chocolate cake"),
        
        # Beverages
        ("Coffee", "Beverages", 8.99, 20, "Premium coffee beans"),
        ("Tea", "Beverages", 4.99, 35, "Green tea bags"),
        ("Juice", "Beverages", 3.99, 25, "Orange juice"),
        ("Soda", "Beverages", 1.99, 50, "Cola 12-pack"),
        ("Water", "Beverages", 0.99, 100, "Bottled water"),
        
        # Snacks
        ("Chips", "Snacks", 2.99, 40, "Potato chips"),
        ("Cookies", "Snacks", 3.99, 30, "Chocolate chip cookies"),
        ("Nuts", "Snacks", 5.99, 25, "Mixed nuts"),
        ("Crackers", "Snacks", 2.49, 35, "Saltine crackers"),
        ("Candy", "Snacks", 1.99, 60, "Assorted candy"),
        
        # Household
        ("Toilet Paper", "Household", 8.99, 20, "12-pack toilet paper"),
        ("Paper Towels", "Household", 4.99, 25, "Paper towels"),
        ("Dish Soap", "Household", 2.99, 30, "Dishwashing liquid"),
        ("Laundry Detergent", "Household", 12.99, 15, "Liquid laundry detergent"),
        ("Trash Bags", "Household", 6.99, 20, "Kitchen trash bags"),
        
        # Personal Care
        ("Shampoo", "Personal Care", 7.99, 25, "Moisturizing shampoo"),
        ("Toothpaste", "Personal Care", 3.99, 30, "Fluoride toothpaste"),
        ("Soap", "Personal Care", 2.49, 40, "Bar soap"),
        ("Deodorant", "Personal Care", 4.99, 20, "Antiperspirant deodorant"),
        ("Razor", "Personal Care", 8.99, 15, "Disposable razors")
    ]
    
    try:
        with connection.cursor() as cursor:
            for product in products:
                cursor.execute("""
                    INSERT INTO products (name, category, price, stock_quantity, description)
                    VALUES (%s, %s, %s, %s, %s)
                """, product)
        connection.commit()
        print(f"Inserted {len(products)} products")
        return True
    except Exception as e:
        print(f"Error inserting products: {e}")
        return False
    finally:
        connection.close()

def insert_sample_customers():
    """Insert sample customers"""
    connection = get_db_connection()
    if not connection:
        return False
    
    customers = [
        ("John Smith", "john.smith@email.com", "555-0101", "123 Main St, Anytown, USA"),
        ("Sarah Johnson", "sarah.j@email.com", "555-0102", "456 Oak Ave, Anytown, USA"),
        ("Mike Davis", "mike.davis@email.com", "555-0103", "789 Pine Rd, Anytown, USA"),
        ("Emily Wilson", "emily.w@email.com", "555-0104", "321 Elm St, Anytown, USA"),
        ("David Brown", "david.brown@email.com", "555-0105", "654 Maple Dr, Anytown, USA"),
        ("Lisa Garcia", "lisa.g@email.com", "555-0106", "987 Cedar Ln, Anytown, USA"),
        ("Robert Miller", "robert.m@email.com", "555-0107", "147 Birch St, Anytown, USA"),
        ("Jennifer Taylor", "jennifer.t@email.com", "555-0108", "258 Spruce Ave, Anytown, USA"),
        ("William Anderson", "william.a@email.com", "555-0109", "369 Walnut Rd, Anytown, USA"),
        ("Maria Martinez", "maria.m@email.com", "555-0110", "741 Cherry St, Anytown, USA"),
        ("James Thompson", "james.t@email.com", "555-0111", "852 Poplar Dr, Anytown, USA"),
        ("Linda White", "linda.w@email.com", "555-0112", "963 Ash Ln, Anytown, USA"),
        ("Charles Harris", "charles.h@email.com", "555-0113", "159 Hickory St, Anytown, USA"),
        ("Patricia Clark", "patricia.c@email.com", "555-0114", "357 Sycamore Ave, Anytown, USA"),
        ("Thomas Lewis", "thomas.l@email.com", "555-0115", "468 Willow Rd, Anytown, USA"),
        ("Barbara Walker", "barbara.w@email.com", "555-0116", "579 Dogwood Dr, Anytown, USA"),
        ("Christopher Hall", "chris.h@email.com", "555-0117", "680 Magnolia St, Anytown, USA"),
        ("Susan Allen", "susan.a@email.com", "555-0118", "791 Redwood Ave, Anytown, USA"),
        ("Daniel Young", "daniel.y@email.com", "555-0119", "802 Cypress Rd, Anytown, USA"),
        ("Karen King", "karen.k@email.com", "555-0120", "913 Fir Ln, Anytown, USA")
    ]
    
    try:
        with connection.cursor() as cursor:
            for customer in customers:
                cursor.execute("""
                    INSERT INTO customers (name, email, phone, address)
                    VALUES (%s, %s, %s, %s)
                """, customer)
        connection.commit()
        print(f"Inserted {len(customers)} customers")
        return True
    except Exception as e:
        print(f"Error inserting customers: {e}")
        return False
    finally:
        connection.close()

def insert_sample_suppliers():
    """Insert sample suppliers"""
    connection = get_db_connection()
    if not connection:
        return False
    
    suppliers = [
        ("Fresh Farms Co.", "John Farmer", "john@freshfarms.com", "555-1001", "100 Farm Rd, Agriculture City, USA"),
        ("Dairy Delights", "Mary Milk", "mary@dairydelights.com", "555-1002", "200 Dairy Dr, Milk Town, USA"),
        ("Meat Masters", "Bob Butcher", "bob@meatmasters.com", "555-1003", "300 Meat St, Beef City, USA"),
        ("Bakery Bliss", "Alice Baker", "alice@bakerybliss.com", "555-1004", "400 Bread Ave, Flour Town, USA"),
        ("Beverage Brothers", "Tom Tea", "tom@beveragebros.com", "555-1005", "500 Drink Dr, Soda City, USA"),
        ("Snack Solutions", "Sally Snack", "sally@snacksolutions.com", "555-1006", "600 Crunch Cr, Chip Town, USA"),
        ("Household Heroes", "Harry Home", "harry@householdheroes.com", "555-1007", "700 Clean St, Tidy City, USA"),
        ("Personal Care Plus", "Pam Pamper", "pam@personalcareplus.com", "555-1008", "800 Beauty Blvd, Groom Town, USA")
    ]
    
    try:
        with connection.cursor() as cursor:
            for supplier in suppliers:
                cursor.execute("""
                    INSERT INTO suppliers (name, contact_person, email, phone, address)
                    VALUES (%s, %s, %s, %s, %s)
                """, supplier)
        connection.commit()
        print(f"Inserted {len(suppliers)} suppliers")
        return True
    except Exception as e:
        print(f"Error inserting suppliers: {e}")
        return False
    finally:
        connection.close()

def insert_sample_orders():
    """Insert sample orders"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Get products and customers for order generation
            cursor.execute("SELECT id, price FROM products")
            products = cursor.fetchall()
            
            cursor.execute("SELECT id FROM customers")
            customers = cursor.fetchall()
            
            if not products or not customers:
                print("No products or customers found. Please insert sample data first.")
                return False
            
            # Generate 50 random orders
            for i in range(50):
                customer_id = random.choice(customers)[0]
                order_date = datetime.now() - timedelta(days=random.randint(0, 30))
                status = random.choice(['pending', 'completed', 'completed', 'completed', 'cancelled'])
                
                # Create order
                cursor.execute("""
                    INSERT INTO orders (customer_id, total_amount, status, order_date)
                    VALUES (%s, %s, %s, %s)
                """, (customer_id, 0, status, order_date))
                
                order_id = cursor.lastrowid
                
                # Add 1-5 random products to the order
                num_items = random.randint(1, 5)
                selected_products = random.sample(products, num_items)
                total_amount = 0
                
                for product_id, price in selected_products:
                    quantity = random.randint(1, 5)
                    item_total = price * quantity
                    total_amount += item_total
                    
                    cursor.execute("""
                        INSERT INTO order_items (order_id, product_id, quantity, price)
                        VALUES (%s, %s, %s, %s)
                    """, (order_id, product_id, quantity, price))
                
                # Update order total
                cursor.execute("""
                    UPDATE orders SET total_amount = %s WHERE id = %s
                """, (total_amount, order_id))
        
        connection.commit()
        print("Inserted 50 sample orders")
        return True
    except Exception as e:
        print(f"Error inserting orders: {e}")
        return False
    finally:
        connection.close()

def main():
    """Main function to populate database with sample data"""
    print("Grocery Store Management System - Sample Data Generator")
    print("=" * 50)
    
    # Ask user if they want to clear existing data
    response = input("Do you want to clear existing data? (y/N): ").strip().lower()
    if response == 'y':
        if not clear_tables():
            print("Failed to clear tables. Exiting.")
            return
    
    print("\nInserting sample data...")
    
    # Insert data in order
    if insert_sample_products():
        print("✓ Products inserted successfully")
    else:
        print("✗ Failed to insert products")
        return
    
    if insert_sample_customers():
        print("✓ Customers inserted successfully")
    else:
        print("✗ Failed to insert customers")
        return
    
    if insert_sample_suppliers():
        print("✓ Suppliers inserted successfully")
    else:
        print("✗ Failed to insert suppliers")
        return
    
    if insert_sample_orders():
        print("✓ Orders inserted successfully")
    else:
        print("✗ Failed to insert orders")
        return
    
    print("\n" + "=" * 50)
    print("Sample data insertion completed successfully!")
    print("You can now start the application and explore the system.")
    print("=" * 50)

if __name__ == "__main__":
    main()