#!/usr/bin/env python3
"""
Grocery Store Management System - Main Application Runner
This script provides an easy way to run the application with proper setup.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✓ Python version: {sys.version.split()[0]}")

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'flask', 'flask_cors', 'pymysql', 'python-dotenv'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✓ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package} is missing")
    
    if missing_packages:
        print(f"\nInstalling missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✓ All packages installed successfully")
        except subprocess.CalledProcessError:
            print("Error: Failed to install packages")
            print("Please run: pip install -r requirements.txt")
            sys.exit(1)

def check_env_file():
    """Check if .env file exists and create from example if needed"""
    env_file = Path('.env')
    env_example = Path('.env.example')
    
    if not env_file.exists():
        if env_example.exists():
            print("Creating .env file from .env.example")
            with open(env_example, 'r') as src, open(env_file, 'w') as dst:
                dst.write(src.read())
            print("✓ .env file created")
            print("⚠️  Please update the database configuration in .env file")
        else:
            print("⚠️  No .env file found. Please create one with your database configuration")
    else:
        print("✓ .env file exists")

def check_directories():
    """Check if required directories exist"""
    required_dirs = ['templates', 'static/css', 'static/js']
    
    for dir_path in required_dirs:
        if not Path(dir_path).exists():
            print(f"Creating directory: {dir_path}")
            Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"✓ Directory {dir_path} exists")

def main():
    """Main function to run the application"""
    print("🏪 Grocery Store Management System")
    print("=" * 40)
    
    # Pre-flight checks
    print("\n🔍 Running pre-flight checks...")
    check_python_version()
    check_dependencies()
    check_env_file()
    check_directories()
    
    print("\n🚀 Starting the application...")
    print("The application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("-" * 40)
    
    # Import and run the Flask app
    try:
        from app import app, init_database
        
        # Initialize database
        if init_database():
            print("✓ Database initialized successfully")
        else:
            print("⚠️  Database initialization failed - check your database configuration")
        
        # Run the application
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"Error importing app: {e}")
        print("Make sure all files are in the correct location")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error running application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()