#!/usr/bin/env python3
"""
Run script for Grocery Store Management System
This script provides an easy way to start the application
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    time.sleep(1.5)
    webbrowser.open('http://localhost:5000')

def main():
    """Main run function"""
    print("🏪 Starting Grocery Store Management System...")
    print("=" * 50)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  .env file not found!")
        print("Please run setup.py first or create .env file manually")
        sys.exit(1)
    
    # Check if requirements are installed
    try:
        import flask
        import flask_mysqldb
        import flask_cors
        from dotenv import load_dotenv
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)
    
    print("✅ Dependencies checked")
    print("🚀 Starting Flask application...")
    print("📱 Application will be available at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    # Open browser automatically
    Timer(2.0, open_browser).start()
    
    # Import and run the app
    try:
        from app import app, init_db
        
        # Initialize database
        print("🗄️ Initializing database...")
        init_db()
        
        # Run the app
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()