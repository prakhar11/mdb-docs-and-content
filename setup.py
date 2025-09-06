#!/usr/bin/env python3
"""
Setup script for Grocery Store Management System
This script helps with initial setup and database initialization
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required Python packages"""
    try:
        print("📦 Installing Python packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def check_mysql_connection():
    """Check MySQL connection and create database if needed"""
    print("🔍 Checking MySQL connection...")
    
    # Get database credentials from environment or prompt user
    host = os.getenv('MYSQL_HOST', 'localhost')
    user = os.getenv('MYSQL_USER', 'root')
    password = os.getenv('MYSQL_PASSWORD', '')
    database = os.getenv('MYSQL_DB', 'grocery_store')
    
    if not password:
        password = input("Enter MySQL root password (or press Enter if no password): ")
    
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if connection.is_connected():
            print("✅ Connected to MySQL server")
            
            # Create database if it doesn't exist
            cursor = connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
            print(f"✅ Database '{database}' created/verified")
            
            cursor.close()
            connection.close()
            return True
            
    except Error as e:
        print(f"❌ MySQL connection failed: {e}")
        print("Please ensure MySQL is installed and running")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists('.env'):
        print("📝 Creating .env file...")
        
        host = input("MySQL Host (default: localhost): ") or "localhost"
        user = input("MySQL User (default: root): ") or "root"
        password = input("MySQL Password: ")
        database = input("Database Name (default: grocery_store): ") or "grocery_store"
        secret_key = input("Secret Key (default: auto-generated): ") or "your-secret-key-change-in-production"
        
        env_content = f"""# MySQL Database Configuration
MYSQL_HOST={host}
MYSQL_USER={user}
MYSQL_PASSWORD={password}
MYSQL_DB={database}

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY={secret_key}
"""
        
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print("✅ .env file created")
    else:
        print("✅ .env file already exists")

def main():
    """Main setup function"""
    print("🏪 Grocery Store Management System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Check MySQL connection
    if not check_mysql_connection():
        print("\n⚠️  MySQL setup failed. Please:")
        print("1. Install MySQL server")
        print("2. Start MySQL service")
        print("3. Update .env file with correct credentials")
        print("4. Run this setup script again")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Open: http://localhost:5000")
    print("3. Start managing your grocery store!")
    
    # Ask if user wants to start the application
    start_app = input("\nWould you like to start the application now? (y/n): ").lower()
    if start_app in ['y', 'yes']:
        print("🚀 Starting the application...")
        try:
            subprocess.run([sys.executable, "app.py"])
        except KeyboardInterrupt:
            print("\n👋 Application stopped by user")

if __name__ == "__main__":
    main()