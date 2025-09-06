#!/usr/bin/env python3
"""
Setup script for Grocery Store Management System
This script helps with initial setup and database configuration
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

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_mysql_connection():
    """Check MySQL connection and create database if needed"""
    print("\n🗄️ Checking MySQL connection...")
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    host = os.getenv('MYSQL_HOST', 'localhost')
    user = os.getenv('MYSQL_USER', 'root')
    password = os.getenv('MYSQL_PASSWORD', '')
    database = os.getenv('MYSQL_DB', 'grocery_store')
    
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        if connection.is_connected():
            print(f"✅ Connected to MySQL server: {host}")
            
            # Check if database exists
            cursor = connection.cursor()
            cursor.execute("SHOW DATABASES")
            databases = [db[0] for db in cursor.fetchall()]
            
            if database not in databases:
                print(f"📝 Creating database: {database}")
                cursor.execute(f"CREATE DATABASE {database}")
                print(f"✅ Database '{database}' created successfully")
            else:
                print(f"✅ Database '{database}' already exists")
            
            cursor.close()
            connection.close()
            return True
            
    except Error as e:
        print(f"❌ MySQL connection error: {e}")
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure MySQL server is running")
        print("2. Check your credentials in .env file")
        print("3. Install MySQL if not already installed")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists('.env'):
        print("\n📝 Creating .env file...")
        env_content = """# MySQL Database Configuration
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=grocery_store

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
"""
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ .env file created")
        print("⚠️  Please update the MySQL credentials in .env file")
    else:
        print("✅ .env file already exists")

def run_initial_setup():
    """Run the Flask app to initialize database tables"""
    print("\n🚀 Running initial setup...")
    try:
        # Import and run the app initialization
        from app import init_db
        init_db()
        print("✅ Database tables initialized successfully")
        return True
    except Exception as e:
        print(f"❌ Error during initial setup: {e}")
        return False

def main():
    """Main setup function"""
    print("🏪 Grocery Store Management System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Check MySQL connection
    if not check_mysql_connection():
        print("\n⚠️  Please fix MySQL connection issues before continuing")
        response = input("Continue anyway? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Run initial setup
    if not run_initial_setup():
        print("\n⚠️  Initial setup failed, but you can still try running the app")
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Update MySQL credentials in .env file if needed")
    print("2. Run the application: python app.py")
    print("3. Open your browser: http://localhost:5000")
    print("\n📚 For more information, check the README.md file")

if __name__ == "__main__":
    main()