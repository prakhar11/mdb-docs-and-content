from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'mysql+pymysql://root:password@localhost/grocery_store')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), default='employee')  # admin, manager, employee
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    products = db.relationship('Product', backref='category', lazy=True)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    cost = db.Column(db.Float, nullable=False)
    stock_quantity = db.Column(db.Integer, default=0)
    min_stock_level = db.Column(db.Integer, default=10)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    barcode = db.Column(db.String(50), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    total_amount = db.Column(db.Float, nullable=False)
    tax_amount = db.Column(db.Float, default=0)
    discount_amount = db.Column(db.Float, default=0)
    payment_method = db.Column(db.String(20), nullable=False)  # cash, card, digital
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    sale_items = db.relationship('SaleItem', backref='sale', lazy=True)

class SaleItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sale_id = db.Column(db.Integer, db.ForeignKey('sale.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    total_price = db.Column(db.Float, nullable=False)

class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    contact_person = db.Column(db.String(100))
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    # Dashboard statistics
    total_products = Product.query.count()
    low_stock_products = Product.query.filter(Product.stock_quantity <= Product.min_stock_level).count()
    today_sales = Sale.query.filter(db.func.date(Sale.created_at) == date.today()).count()
    total_revenue_today = db.session.query(db.func.sum(Sale.total_amount)).filter(
        db.func.date(Sale.created_at) == date.today()
    ).scalar() or 0
    
    recent_sales = Sale.query.order_by(Sale.created_at.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         total_products=total_products,
                         low_stock_products=low_stock_products,
                         today_sales=today_sales,
                         total_revenue_today=total_revenue_today,
                         recent_sales=recent_sales)

@app.route('/products')
@login_required
def products():
    page = request.args.get('page', 1, type=int)
    products = Product.query.paginate(page=page, per_page=10, error_out=False)
    categories = Category.query.all()
    return render_template('products.html', products=products, categories=categories)

@app.route('/add_product', methods=['POST'])
@login_required
def add_product():
    data = request.get_json()
    product = Product(
        name=data['name'],
        description=data['description'],
        price=float(data['price']),
        cost=float(data['cost']),
        stock_quantity=int(data['stock_quantity']),
        min_stock_level=int(data['min_stock_level']),
        category_id=int(data['category_id']),
        barcode=data.get('barcode')
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Product added successfully'})

@app.route('/update_product/<int:product_id>', methods=['PUT'])
@login_required
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    
    product.name = data['name']
    product.description = data['description']
    product.price = float(data['price'])
    product.cost = float(data['cost'])
    product.stock_quantity = int(data['stock_quantity'])
    product.min_stock_level = int(data['min_stock_level'])
    product.category_id = int(data['category_id'])
    product.barcode = data.get('barcode')
    
    db.session.commit()
    return jsonify({'success': True, 'message': 'Product updated successfully'})

@app.route('/delete_product/<int:product_id>', methods=['DELETE'])
@login_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Product deleted successfully'})

@app.route('/pos')
@login_required
def pos():
    products = Product.query.filter(Product.stock_quantity > 0).all()
    categories = Category.query.all()
    return render_template('pos.html', products=products, categories=categories)

@app.route('/process_sale', methods=['POST'])
@login_required
def process_sale():
    data = request.get_json()
    
    # Create sale record
    sale = Sale(
        total_amount=float(data['total_amount']),
        tax_amount=float(data.get('tax_amount', 0)),
        discount_amount=float(data.get('discount_amount', 0)),
        payment_method=data['payment_method'],
        user_id=current_user.id
    )
    db.session.add(sale)
    db.session.flush()  # Get the sale ID
    
    # Create sale items and update stock
    for item in data['items']:
        product = Product.query.get(item['product_id'])
        if product.stock_quantity >= item['quantity']:
            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=item['product_id'],
                quantity=item['quantity'],
                unit_price=item['unit_price'],
                total_price=item['total_price']
            )
            db.session.add(sale_item)
            
            # Update stock
            product.stock_quantity -= item['quantity']
        else:
            db.session.rollback()
            return jsonify({'success': False, 'message': f'Insufficient stock for {product.name}'})
    
    db.session.commit()
    return jsonify({'success': True, 'message': 'Sale processed successfully', 'sale_id': sale.id})

@app.route('/sales')
@login_required
def sales():
    page = request.args.get('page', 1, type=int)
    sales = Sale.query.order_by(Sale.created_at.desc()).paginate(page=page, per_page=20, error_out=False)
    return render_template('sales.html', sales=sales)

@app.route('/categories')
@login_required
def categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories)

@app.route('/add_category', methods=['POST'])
@login_required
def add_category():
    data = request.get_json()
    category = Category(name=data['name'], description=data.get('description', ''))
    db.session.add(category)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Category added successfully'})

@app.route('/reports')
@login_required
def reports():
    # Sales report for the last 30 days
    from datetime import timedelta
    thirty_days_ago = datetime.now() - timedelta(days=30)
    
    sales_data = db.session.query(
        db.func.date(Sale.created_at).label('date'),
        db.func.count(Sale.id).label('sales_count'),
        db.func.sum(Sale.total_amount).label('total_revenue')
    ).filter(Sale.created_at >= thirty_days_ago).group_by(db.func.date(Sale.created_at)).all()
    
    # Top selling products
    top_products = db.session.query(
        Product.name,
        db.func.sum(SaleItem.quantity).label('total_sold')
    ).join(SaleItem).join(Sale).filter(
        Sale.created_at >= thirty_days_ago
    ).group_by(Product.id).order_by(db.func.sum(SaleItem.quantity).desc()).limit(10).all()
    
    return render_template('reports.html', sales_data=sales_data, top_products=top_products)

@app.route('/products/<int:product_id>')
@login_required
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify({
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price,
        'cost': product.cost,
        'stock_quantity': product.stock_quantity,
        'min_stock_level': product.min_stock_level,
        'category_id': product.category_id,
        'barcode': product.barcode
    })

@app.route('/sale_details/<int:sale_id>')
@login_required
def sale_details(sale_id):
    sale = Sale.query.get_or_404(sale_id)
    return jsonify({
        'success': True,
        'sale': {
            'id': sale.id,
            'total_amount': sale.total_amount,
            'tax_amount': sale.tax_amount,
            'discount_amount': sale.discount_amount,
            'payment_method': sale.payment_method,
            'created_at': sale.created_at.isoformat(),
            'user': {'username': sale.user.username},
            'sale_items': [{
                'product': {'name': item.product.name},
                'quantity': item.quantity,
                'unit_price': item.unit_price,
                'total_price': item.total_price
            } for item in sale.sale_items]
        }
    })

@app.route('/update_category/<int:category_id>', methods=['PUT'])
@login_required
def update_category(category_id):
    category = Category.query.get_or_404(category_id)
    data = request.get_json()
    category.name = data['name']
    category.description = data.get('description', '')
    db.session.commit()
    return jsonify({'success': True, 'message': 'Category updated successfully'})

@app.route('/delete_category/<int:category_id>', methods=['DELETE'])
@login_required
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    if category.products:
        return jsonify({'success': False, 'message': 'Cannot delete category with existing products'})
    db.session.delete(category)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Category deleted successfully'})

# Initialize database
@app.before_first_request
def create_tables():
    db.create_all()
    
    # Create default admin user if it doesn't exist
    if not User.query.filter_by(username='admin').first():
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

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)