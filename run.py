#!/usr/bin/env python3
"""
Grocery Store Management System
Startup script for the application
"""

import os
import sys
from app import app, db

def setup_database():
    """Initialize the database with tables and sample data"""
    print("Setting up database...")
    
    # Create all tables
    with app.app_context():
        db.create_all()
        
        # Check if admin user exists
        from app import User, Category
        
        if not User.query.filter_by(username='admin').first():
            print("Creating default admin user...")
            admin = User(username='admin', email='admin@grocerystore.com', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            
            # Create default categories
            categories = [
                Category(name='Fruits & Vegetables', description='Fresh fruits and vegetables'),
                Category(name='Dairy Products', description='Milk, cheese, yogurt, etc.'),
                Category(name='Meat & Poultry', description='Fresh meat and poultry products'),
                Category(name='Bakery', description='Bread, pastries, and baked goods'),
                Category(name='Beverages', description='Drinks, juices, and beverages'),
                Category(name='Snacks', description='Chips, cookies, and snack items'),
                Category(name='Household', description='Cleaning supplies and household items'),
                Category(name='Personal Care', description='Health and beauty products')
            ]
            
            for category in categories:
                db.session.add(category)
            
            db.session.commit()
            print("Database setup completed!")
        else:
            print("Database already initialized.")

def main():
    """Main function to run the application"""
    print("=" * 50)
    print("Grocery Store Management System")
    print("=" * 50)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("Warning: .env file not found. Using default configuration.")
        print("Please create a .env file with your database credentials.")
    
    # Setup database
    setup_database()
    
    print("\nStarting the application...")
    print("Access the application at: http://localhost:5000")
    print("Default login credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 50)
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()