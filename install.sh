#!/bin/bash

echo "=========================================="
echo "Grocery Store Management System Installer"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is not installed. Please install pip3."
    exit 1
fi

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "Warning: MySQL is not installed. Please install MySQL 5.7 or higher."
    echo "You can install it using:"
    echo "  Ubuntu/Debian: sudo apt-get install mysql-server"
    echo "  CentOS/RHEL: sudo yum install mysql-server"
    echo "  macOS: brew install mysql"
fi

echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "=========================================="
echo "Installation completed!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Make sure MySQL is running"
echo "2. Create a database named 'grocery_store'"
echo "3. Update the .env file with your database credentials"
echo "4. Run the application: python3 run.py"
echo ""
echo "Default login credentials:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
echo "Access the application at: http://localhost:5000"
echo "=========================================="