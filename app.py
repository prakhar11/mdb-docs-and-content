from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_mysqldb import MySQL
from flask_cors import CORS
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# MySQL Configuration
app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD', '')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB', 'grocery_store')

mysql = MySQL(app)
CORS(app)

# Initialize database tables
def init_db():
    try:
        with app.app_context():
            cur = mysql.connection.cursor()
            
            # Create products table
            cur.execute('''
                CREATE TABLE IF NOT EXISTS products (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    category VARCHAR(100) NOT NULL,
                    price DECIMAL(10,2) NOT NULL,
                    stock_quantity INT NOT NULL DEFAULT 0,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            ''')
            
            # Create categories table
            cur.execute('''
                CREATE TABLE IF NOT EXISTS categories (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL UNIQUE,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create sales table
            cur.execute('''
                CREATE TABLE IF NOT EXISTS sales (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    product_id INT NOT NULL,
                    quantity INT NOT NULL,
                    unit_price DECIMAL(10,2) NOT NULL,
                    total_amount DECIMAL(10,2) NOT NULL,
                    sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            ''')
            
            # Create suppliers table
            cur.execute('''
                CREATE TABLE IF NOT EXISTS suppliers (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    contact_person VARCHAR(255),
                    phone VARCHAR(20),
                    email VARCHAR(255),
                    address TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Insert sample categories
            cur.execute('''
                INSERT IGNORE INTO categories (name, description) VALUES
                ('Fruits & Vegetables', 'Fresh fruits and vegetables'),
                ('Dairy Products', 'Milk, cheese, yogurt, etc.'),
                ('Meat & Poultry', 'Fresh meat and poultry products'),
                ('Bakery', 'Bread, pastries, and baked goods'),
                ('Beverages', 'Drinks, juices, and soft drinks'),
                ('Snacks', 'Chips, cookies, and other snacks'),
                ('Canned Goods', 'Canned vegetables, fruits, and soups'),
                ('Frozen Foods', 'Frozen vegetables, meals, and desserts')
            ''')
            
            # Insert sample products
            cur.execute('''
                INSERT IGNORE INTO products (name, category, price, stock_quantity, description) VALUES
                ('Apples', 'Fruits & Vegetables', 2.99, 50, 'Fresh red apples'),
                ('Bananas', 'Fruits & Vegetables', 1.99, 75, 'Yellow bananas'),
                ('Milk', 'Dairy Products', 3.49, 30, 'Whole milk 1 gallon'),
                ('Bread', 'Bakery', 2.49, 25, 'White sandwich bread'),
                ('Chicken Breast', 'Meat & Poultry', 5.99, 20, 'Fresh chicken breast'),
                ('Orange Juice', 'Beverages', 4.99, 15, 'Fresh orange juice 64oz'),
                ('Potato Chips', 'Snacks', 3.99, 40, 'Classic potato chips'),
                ('Canned Tomatoes', 'Canned Goods', 1.99, 60, 'Diced tomatoes in juice')
            ''')
            
            mysql.connection.commit()
            cur.close()
            print("Database initialized successfully!")
            
    except Exception as e:
        print(f"Error initializing database: {e}")

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/sales')
def sales():
    return render_template('sales.html')

@app.route('/inventory')
def inventory():
    return render_template('inventory.html')

@app.route('/reports')
def reports():
    return render_template('reports.html')

# API Routes
@app.route('/api/products', methods=['GET'])
def get_products():
    try:
        cur = mysql.connection.cursor()
        cur.execute('''
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category = c.name 
            ORDER BY p.name
        ''')
        products = cur.fetchall()
        cur.close()
        
        product_list = []
        for product in products:
            product_list.append({
                'id': product[0],
                'name': product[1],
                'category': product[2],
                'price': float(product[3]),
                'stock_quantity': product[4],
                'description': product[5],
                'created_at': product[6].strftime('%Y-%m-%d %H:%M:%S') if product[6] else None,
                'updated_at': product[7].strftime('%Y-%m-%d %H:%M:%S') if product[7] else None
            })
        
        return jsonify(product_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def add_product():
    try:
        data = request.get_json()
        cur = mysql.connection.cursor()
        
        cur.execute('''
            INSERT INTO products (name, category, price, stock_quantity, description)
            VALUES (%s, %s, %s, %s, %s)
        ''', (data['name'], data['category'], data['price'], data['stock_quantity'], data['description']))
        
        mysql.connection.commit()
        cur.close()
        
        return jsonify({'message': 'Product added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    try:
        data = request.get_json()
        cur = mysql.connection.cursor()
        
        cur.execute('''
            UPDATE products 
            SET name=%s, category=%s, price=%s, stock_quantity=%s, description=%s
            WHERE id=%s
        ''', (data['name'], data['category'], data['price'], data['stock_quantity'], data['description'], product_id))
        
        mysql.connection.commit()
        cur.close()
        
        return jsonify({'message': 'Product updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    try:
        cur = mysql.connection.cursor()
        cur.execute('DELETE FROM products WHERE id=%s', (product_id,))
        mysql.connection.commit()
        cur.close()
        
        return jsonify({'message': 'Product deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/categories', methods=['GET'])
def get_categories():
    try:
        cur = mysql.connection.cursor()
        cur.execute('SELECT * FROM categories ORDER BY name')
        categories = cur.fetchall()
        cur.close()
        
        category_list = []
        for category in categories:
            category_list.append({
                'id': category[0],
                'name': category[1],
                'description': category[2]
            })
        
        return jsonify(category_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sales', methods=['GET'])
def get_sales():
    try:
        cur = mysql.connection.cursor()
        cur.execute('''
            SELECT s.*, p.name as product_name 
            FROM sales s 
            JOIN products p ON s.product_id = p.id 
            ORDER BY s.sale_date DESC
        ''')
        sales = cur.fetchall()
        cur.close()
        
        sales_list = []
        for sale in sales:
            sales_list.append({
                'id': sale[0],
                'product_id': sale[1],
                'product_name': sale[6],
                'quantity': sale[2],
                'unit_price': float(sale[3]),
                'total_amount': float(sale[4]),
                'sale_date': sale[5].strftime('%Y-%m-%d %H:%M:%S') if sale[5] else None
            })
        
        return jsonify(sales_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sales', methods=['POST'])
def add_sale():
    try:
        data = request.get_json()
        cur = mysql.connection.cursor()
        
        # Check if product has enough stock
        cur.execute('SELECT stock_quantity FROM products WHERE id=%s', (data['product_id'],))
        result = cur.fetchone()
        
        if not result or result[0] < data['quantity']:
            return jsonify({'error': 'Insufficient stock'}), 400
        
        # Add sale record
        cur.execute('''
            INSERT INTO sales (product_id, quantity, unit_price, total_amount)
            VALUES (%s, %s, %s, %s)
        ''', (data['product_id'], data['quantity'], data['unit_price'], data['total_amount']))
        
        # Update stock quantity
        cur.execute('''
            UPDATE products 
            SET stock_quantity = stock_quantity - %s 
            WHERE id = %s
        ''', (data['quantity'], data['product_id']))
        
        mysql.connection.commit()
        cur.close()
        
        return jsonify({'message': 'Sale recorded successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/summary', methods=['GET'])
def get_summary_report():
    try:
        cur = mysql.connection.cursor()
        
        # Total products
        cur.execute('SELECT COUNT(*) FROM products')
        total_products = cur.fetchone()[0]
        
        # Total sales amount
        cur.execute('SELECT SUM(total_amount) FROM sales')
        total_sales = cur.fetchone()[0] or 0
        
        # Low stock products (less than 10)
        cur.execute('SELECT COUNT(*) FROM products WHERE stock_quantity < 10')
        low_stock = cur.fetchone()[0]
        
        # Recent sales (last 7 days)
        cur.execute('''
            SELECT COUNT(*), SUM(total_amount) 
            FROM sales 
            WHERE sale_date >= DATE_SUB(NOW(), INTERVAL 7 DAY)
        ''')
        recent_sales = cur.fetchone()
        
        cur.close()
        
        return jsonify({
            'total_products': total_products,
            'total_sales': float(total_sales),
            'low_stock_products': low_stock,
            'recent_sales_count': recent_sales[0],
            'recent_sales_amount': float(recent_sales[1] or 0)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)