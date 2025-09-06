#!/usr/bin/env python3
"""
Demo data script for Grocery Store Management System
This script populates the database with sample products and sales data
"""

from app import app, db, Product, Category, Sale, SaleItem, User
from datetime import datetime, timedelta
import random

def create_demo_data():
    """Create demo data for the grocery store"""
    with app.app_context():
        print("Creating demo data...")
        
        # Get categories
        categories = Category.query.all()
        if not categories:
            print("No categories found. Please run the main application first to create categories.")
            return
        
        # Get admin user
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            print("Admin user not found. Please run the main application first.")
            return
        
        # Sample products data
        sample_products = [
            # Fruits & Vegetables
            {"name": "Organic Apples", "description": "Fresh organic red apples", "price": 3.99, "cost": 2.00, "stock": 50, "category": "Fruits & Vegetables", "barcode": "1000000001"},
            {"name": "Bananas", "description": "Fresh yellow bananas per bunch", "price": 2.49, "cost": 1.20, "stock": 30, "category": "Fruits & Vegetables", "barcode": "1000000002"},
            {"name": "Carrots", "description": "Fresh orange carrots per bag", "price": 1.99, "cost": 0.80, "stock": 40, "category": "Fruits & Vegetables", "barcode": "1000000003"},
            {"name": "Lettuce", "description": "Fresh green lettuce head", "price": 2.99, "cost": 1.50, "stock": 25, "category": "Fruits & Vegetables", "barcode": "1000000004"},
            
            # Dairy Products
            {"name": "Whole Milk", "description": "Fresh whole milk 1 gallon", "price": 3.49, "cost": 2.00, "stock": 25, "category": "Dairy Products", "barcode": "2000000001"},
            {"name": "Cheddar Cheese", "description": "Sharp cheddar cheese 8oz", "price": 4.99, "cost": 2.50, "stock": 20, "category": "Dairy Products", "barcode": "2000000002"},
            {"name": "Greek Yogurt", "description": "Plain Greek yogurt 32oz", "price": 5.99, "cost": 3.00, "stock": 15, "category": "Dairy Products", "barcode": "2000000003"},
            {"name": "Butter", "description": "Unsalted butter 1lb", "price": 3.99, "cost": 2.00, "stock": 30, "category": "Dairy Products", "barcode": "2000000004"},
            
            # Meat & Poultry
            {"name": "Chicken Breast", "description": "Fresh boneless chicken breast", "price": 6.99, "cost": 4.00, "stock": 15, "category": "Meat & Poultry", "barcode": "3000000001"},
            {"name": "Ground Beef", "description": "Fresh ground beef 1lb", "price": 5.99, "cost": 3.50, "stock": 20, "category": "Meat & Poultry", "barcode": "3000000002"},
            {"name": "Salmon Fillet", "description": "Fresh Atlantic salmon fillet", "price": 12.99, "cost": 8.00, "stock": 10, "category": "Meat & Poultry", "barcode": "3000000003"},
            
            # Bakery
            {"name": "Whole Wheat Bread", "description": "Fresh whole wheat bread loaf", "price": 2.99, "cost": 1.50, "stock": 20, "category": "Bakery", "barcode": "4000000001"},
            {"name": "Croissants", "description": "Fresh butter croissants 6-pack", "price": 4.99, "cost": 2.50, "stock": 15, "category": "Bakery", "barcode": "4000000002"},
            {"name": "Chocolate Cake", "description": "Fresh chocolate layer cake", "price": 8.99, "cost": 4.50, "stock": 5, "category": "Bakery", "barcode": "4000000003"},
            
            # Beverages
            {"name": "Coca Cola", "description": "Coca Cola 12-pack cans", "price": 5.99, "cost": 3.00, "stock": 40, "category": "Beverages", "barcode": "5000000001"},
            {"name": "Orange Juice", "description": "Fresh orange juice 64oz", "price": 4.99, "cost": 2.50, "stock": 25, "category": "Beverages", "barcode": "5000000002"},
            {"name": "Coffee Beans", "description": "Premium coffee beans 1lb", "price": 9.99, "cost": 5.00, "stock": 20, "category": "Beverages", "barcode": "5000000003"},
            
            # Snacks
            {"name": "Potato Chips", "description": "Lays original potato chips", "price": 3.99, "cost": 2.00, "stock": 35, "category": "Snacks", "barcode": "6000000001"},
            {"name": "Chocolate Cookies", "description": "Chocolate chip cookies 12-pack", "price": 4.49, "cost": 2.25, "stock": 30, "category": "Snacks", "barcode": "6000000002"},
            {"name": "Mixed Nuts", "description": "Premium mixed nuts 16oz", "price": 7.99, "cost": 4.00, "stock": 20, "category": "Snacks", "barcode": "6000000003"},
            
            # Household
            {"name": "Toilet Paper", "description": "Soft toilet paper 12-pack", "price": 8.99, "cost": 4.50, "stock": 20, "category": "Household", "barcode": "7000000001"},
            {"name": "Dish Soap", "description": "Liquid dish soap 32oz", "price": 2.99, "cost": 1.50, "stock": 25, "category": "Household", "barcode": "7000000002"},
            {"name": "Laundry Detergent", "description": "Liquid laundry detergent 64oz", "price": 6.99, "cost": 3.50, "stock": 15, "category": "Household", "barcode": "7000000003"},
            
            # Personal Care
            {"name": "Shampoo", "description": "Moisturizing shampoo 16oz", "price": 5.99, "cost": 3.00, "stock": 20, "category": "Personal Care", "barcode": "8000000001"},
            {"name": "Toothpaste", "description": "Fluoride toothpaste 6oz", "price": 3.99, "cost": 2.00, "stock": 30, "category": "Personal Care", "barcode": "8000000002"},
            {"name": "Body Lotion", "description": "Moisturizing body lotion 16oz", "price": 4.99, "cost": 2.50, "stock": 25, "category": "Personal Care", "barcode": "8000000003"},
        ]
        
        # Add products to database
        products_added = 0
        for product_data in sample_products:
            # Check if product already exists
            existing_product = Product.query.filter_by(name=product_data["name"]).first()
            if existing_product:
                continue
                
            # Find category
            category = Category.query.filter_by(name=product_data["category"]).first()
            if not category:
                continue
            
            # Create product
            product = Product(
                name=product_data["name"],
                description=product_data["description"],
                price=product_data["price"],
                cost=product_data["cost"],
                stock_quantity=product_data["stock"],
                min_stock_level=10,
                category_id=category.id,
                barcode=product_data["barcode"]
            )
            
            db.session.add(product)
            products_added += 1
        
        db.session.commit()
        print(f"Added {products_added} products to the database.")
        
        # Create sample sales data
        print("Creating sample sales data...")
        products = Product.query.all()
        if not products:
            print("No products found. Cannot create sample sales.")
            return
        
        # Create sales for the last 30 days
        sales_created = 0
        for day in range(30):
            sale_date = datetime.now() - timedelta(days=day)
            
            # Create 3-8 sales per day
            num_sales = random.randint(3, 8)
            for sale_num in range(num_sales):
                # Random time during the day
                sale_time = sale_date.replace(
                    hour=random.randint(8, 20),
                    minute=random.randint(0, 59),
                    second=random.randint(0, 59)
                )
                
                # Create sale
                sale = Sale(
                    total_amount=0,  # Will be calculated
                    tax_amount=0,    # Will be calculated
                    discount_amount=0,
                    payment_method=random.choice(['cash', 'card', 'digital']),
                    user_id=admin_user.id,
                    created_at=sale_time
                )
                
                db.session.add(sale)
                db.session.flush()  # Get sale ID
                
                # Add 1-5 items to each sale
                num_items = random.randint(1, 5)
                sale_total = 0
                selected_products = random.sample(products, min(num_items, len(products)))
                
                for product in selected_products:
                    quantity = random.randint(1, 3)
                    unit_price = product.price
                    total_price = unit_price * quantity
                    sale_total += total_price
                    
                    # Create sale item
                    sale_item = SaleItem(
                        sale_id=sale.id,
                        product_id=product.id,
                        quantity=quantity,
                        unit_price=unit_price,
                        total_price=total_price
                    )
                    
                    db.session.add(sale_item)
                
                # Update sale totals
                tax_amount = sale_total * 0.08  # 8% tax
                sale.total_amount = sale_total + tax_amount
                sale.tax_amount = tax_amount
                
                sales_created += 1
        
        db.session.commit()
        print(f"Created {sales_created} sample sales.")
        
        print("Demo data creation completed!")
        print(f"Total products: {Product.query.count()}")
        print(f"Total sales: {Sale.query.count()}")
        print(f"Total categories: {Category.query.count()}")

if __name__ == '__main__':
    create_demo_data()