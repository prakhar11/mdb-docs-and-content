from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pymysql
import os
from dotenv import load_dotenv
from datetime import datetime
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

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

def init_database():
    """Initialize database tables"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Create products table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    category VARCHAR(100) NOT NULL,
                    price DECIMAL(10,2) NOT NULL,
                    stock_quantity INT NOT NULL DEFAULT 0,
                    min_stock_level INT NOT NULL DEFAULT 5,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Create sales table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sales (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    product_id INT NOT NULL,
                    quantity INT NOT NULL,
                    unit_price DECIMAL(10,2) NOT NULL,
                    total_amount DECIMAL(10,2) NOT NULL,
                    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)
            
            # Create inventory_logs table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS inventory_logs (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    product_id INT NOT NULL,
                    action_type ENUM('stock_in', 'stock_out', 'adjustment') NOT NULL,
                    quantity_change INT NOT NULL,
                    previous_quantity INT NOT NULL,
                    new_quantity INT NOT NULL,
                    reason VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)
            
            connection.commit()
            return True
    except Exception as e:
        print(f"Database initialization error: {e}")
        return False
    finally:
        connection.close()

# Routes
@app.route('/')
def index():
    """Serve the main dashboard"""
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM products ORDER BY name")
            products = cursor.fetchall()
            return jsonify(products)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/products', methods=['POST'])
def add_product():
    """Add a new product"""
    data = request.get_json()
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO products (name, category, price, stock_quantity, min_stock_level, description)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (data['name'], data['category'], data['price'], 
                  data.get('stock_quantity', 0), data.get('min_stock_level', 5), 
                  data.get('description', '')))
            connection.commit()
            return jsonify({'message': 'Product added successfully', 'id': cursor.lastrowid})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Update a product"""
    data = request.get_json()
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE products 
                SET name=%s, category=%s, price=%s, stock_quantity=%s, 
                    min_stock_level=%s, description=%s
                WHERE id=%s
            """, (data['name'], data['category'], data['price'], 
                  data['stock_quantity'], data['min_stock_level'], 
                  data.get('description', ''), product_id))
            connection.commit()
            return jsonify({'message': 'Product updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete a product"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
            connection.commit()
            return jsonify({'message': 'Product deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/sales', methods=['POST'])
def record_sale():
    """Record a sale"""
    data = request.get_json()
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            # Check if product exists and has enough stock
            cursor.execute("SELECT stock_quantity, price FROM products WHERE id=%s", (data['product_id'],))
            product = cursor.fetchone()
            
            if not product:
                return jsonify({'error': 'Product not found'}), 404
            
            if product[0] < data['quantity']:
                return jsonify({'error': 'Insufficient stock'}), 400
            
            # Record the sale
            total_amount = data['quantity'] * product[1]
            cursor.execute("""
                INSERT INTO sales (product_id, quantity, unit_price, total_amount)
                VALUES (%s, %s, %s, %s)
            """, (data['product_id'], data['quantity'], product[1], total_amount))
            
            # Update stock quantity
            new_quantity = product[0] - data['quantity']
            cursor.execute("""
                UPDATE products SET stock_quantity=%s WHERE id=%s
            """, (new_quantity, data['product_id']))
            
            # Log inventory change
            cursor.execute("""
                INSERT INTO inventory_logs (product_id, action_type, quantity_change, 
                                          previous_quantity, new_quantity, reason)
                VALUES (%s, 'stock_out', %s, %s, %s, 'Sale')
            """, (data['product_id'], -data['quantity'], product[0], new_quantity))
            
            connection.commit()
            return jsonify({'message': 'Sale recorded successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/inventory/adjust', methods=['POST'])
def adjust_inventory():
    """Adjust inventory levels"""
    data = request.get_json()
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            # Get current stock
            cursor.execute("SELECT stock_quantity FROM products WHERE id=%s", (data['product_id'],))
            result = cursor.fetchone()
            
            if not result:
                return jsonify({'error': 'Product not found'}), 404
            
            current_quantity = result[0]
            new_quantity = current_quantity + data['quantity_change']
            
            if new_quantity < 0:
                return jsonify({'error': 'Cannot have negative stock'}), 400
            
            # Update stock
            cursor.execute("""
                UPDATE products SET stock_quantity=%s WHERE id=%s
            """, (new_quantity, data['product_id']))
            
            # Log inventory change
            action_type = 'stock_in' if data['quantity_change'] > 0 else 'stock_out'
            cursor.execute("""
                INSERT INTO inventory_logs (product_id, action_type, quantity_change, 
                                          previous_quantity, new_quantity, reason)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (data['product_id'], action_type, data['quantity_change'], 
                  current_quantity, new_quantity, data.get('reason', 'Manual adjustment')))
            
            connection.commit()
            return jsonify({'message': 'Inventory adjusted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            # Total products
            cursor.execute("SELECT COUNT(*) FROM products")
            total_products = cursor.fetchone()[0]
            
            # Low stock products
            cursor.execute("SELECT COUNT(*) FROM products WHERE stock_quantity <= min_stock_level")
            low_stock = cursor.fetchone()[0]
            
            # Today's sales
            cursor.execute("""
                SELECT COALESCE(SUM(total_amount), 0) FROM sales 
                WHERE DATE(sale_date) = CURDATE()
            """)
            today_sales = cursor.fetchone()[0]
            
            # Total inventory value
            cursor.execute("""
                SELECT COALESCE(SUM(price * stock_quantity), 0) FROM products
            """)
            inventory_value = cursor.fetchone()[0]
            
            return jsonify({
                'total_products': total_products,
                'low_stock': low_stock,
                'today_sales': float(today_sales),
                'inventory_value': float(inventory_value)
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

@app.route('/api/reports/sales', methods=['GET'])
def get_sales_report():
    """Get sales report"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("""
                SELECT p.name, p.category, s.quantity, s.unit_price, s.total_amount, s.sale_date
                FROM sales s
                JOIN products p ON s.product_id = p.id
                ORDER BY s.sale_date DESC
                LIMIT 100
            """)
            sales = cursor.fetchall()
            return jsonify(sales)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        connection.close()

if __name__ == '__main__':
    # Initialize database
    if init_database():
        print("Database initialized successfully")
    else:
        print("Failed to initialize database")
    
    app.run(debug=True, host='0.0.0.0', port=5000)