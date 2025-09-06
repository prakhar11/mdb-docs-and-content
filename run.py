#!/usr/bin/env python3
"""
Simple runner script for the Grocery Store Management System
This script provides an easy way to start the application.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_requirements():
    """Check if required packages are installed"""
    try:
        import flask
        import pymysql
        import dotenv
        print("✓ All required packages are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing required package: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        return False

def check_database():
    """Check database connection"""
    try:
        from dotenv import load_dotenv
        import pymysql
        
        load_dotenv()
        
        config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'user': os.getenv('DB_USER', 'root'),
            'password': os.getenv('DB_PASSWORD', ''),
            'database': os.getenv('DB_NAME', 'grocery_store'),
            'charset': 'utf8mb4'
        }
        
        connection = pymysql.connect(**config)
        connection.close()
        print("✓ Database connection successful")
        return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        print("Please check your database configuration in .env file")
        return False

def main():
    """Main function to run the application"""
    print("Grocery Store Management System")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("✗ app.py not found. Please run this script from the project root directory.")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check database
    if not check_database():
        print("\nWould you like to continue anyway? (y/N): ", end="")
        response = input().strip().lower()
        if response != 'y':
            sys.exit(1)
    
    print("\nStarting the application...")
    print("The application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 40)
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user")
    except Exception as e:
        print(f"\n✗ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()