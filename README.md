# Grocery Store Management System

A comprehensive web-based grocery store management system built with Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap. This system provides a complete solution for managing products, categories, sales, and inventory.

## 🚀 Features

### 📊 Dashboard
- Real-time statistics and analytics
- Recent sales overview
- Low stock alerts
- Quick action buttons

### 📦 Product Management
- Add, edit, and delete products
- Category-based organization
- Price and stock tracking
- Product descriptions

### 🏷️ Category Management
- Create and manage product categories
- Category descriptions
- Easy product categorization

### 🛒 Sales Management
- Record new sales
- Real-time stock updates
- Sales history tracking
- Revenue calculation

### 📋 Inventory Management
- Stock level monitoring
- Low stock alerts
- Bulk stock updates
- Inventory status tracking

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Additional Libraries**: jQuery, DataTables

## 📋 Prerequisites

Before running the application, make sure you have the following installed:

- Python 3.7 or higher
- MySQL 5.7 or higher
- pip (Python package installer)

## 🔧 Installation & Setup

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd grocery-store-management

# Or download and extract the ZIP file
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup

#### Option A: Using MySQL Command Line
```sql
-- Create database
CREATE DATABASE grocery_store;

-- Create user (optional)
CREATE USER 'grocery_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON grocery_store.* TO 'grocery_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Option B: Using phpMyAdmin or MySQL Workbench
1. Create a new database named `grocery_store`
2. The application will automatically create tables on first run

### 4. Configure Environment Variables
Edit the `.env` file with your MySQL credentials:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=grocery_store
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## 📁 Project Structure

```
grocery-store-management/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Dashboard
│   ├── products.html     # Products management
│   ├── categories.html   # Categories management
│   ├── sales.html        # Sales management
│   └── inventory.html    # Inventory management
└── static/               # Static files
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        └── main.js       # JavaScript functions
```

## 🎯 Usage Guide

### Dashboard
- View real-time statistics
- Monitor recent sales
- Check low stock alerts
- Access quick actions

### Managing Products
1. Navigate to "Products" from the main menu
2. Click "Add Product" to create new products
3. Fill in product details (name, category, price, stock, description)
4. Use edit/delete buttons to modify existing products

### Managing Categories
1. Go to "Categories" section
2. Click "Add Category" to create new categories
3. Provide category name and description
4. Categories can be used when adding products

### Recording Sales
1. Navigate to "Sales" section
2. Click "Record Sale"
3. Select product from dropdown
4. Enter quantity (system shows available stock)
5. Confirm the sale

### Inventory Management
1. Go to "Inventory" section
2. View current stock levels
3. Filter by status (In Stock, Low Stock, Out of Stock)
4. Click "Update" to modify stock quantities
5. Provide reason for stock changes

## 🔧 API Endpoints

### Products
- `GET /api/products` - Get all products
- `POST /api/products` - Add new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

### Categories
- `GET /api/categories` - Get all categories
- `POST /api/categories` - Add new category

### Sales
- `GET /api/sales` - Get all sales
- `POST /api/sales` - Record new sale

### Inventory
- `GET /api/inventory` - Get inventory status
- `PUT /api/inventory/<id>` - Update stock quantity

## 🎨 Customization

### Styling
- Modify `static/css/style.css` for custom styling
- Bootstrap classes can be customized
- Color scheme can be changed in CSS variables

### Functionality
- Add new features in `app.py`
- Extend JavaScript functions in `static/js/main.js`
- Create new templates in `templates/` directory

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check MySQL service is running
   - Verify credentials in `.env` file
   - Ensure database exists

2. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Or kill process using port 5000

3. **Module Not Found Error**
   - Install dependencies: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Permission Denied**
   - Ensure MySQL user has proper privileges
   - Check file permissions

### Debug Mode
Enable debug mode in `app.py`:
```python
app.run(debug=True)
```

## 📈 Future Enhancements

- [ ] User authentication and authorization
- [ ] Barcode scanning support
- [ ] Advanced reporting and analytics
- [ ] Multi-store support
- [ ] Supplier management
- [ ] Purchase order system
- [ ] Customer management
- [ ] Email notifications
- [ ] Mobile app integration
- [ ] API rate limiting
- [ ] Data backup and restore

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the documentation

## 🙏 Acknowledgments

- Bootstrap team for the excellent UI framework
- Flask community for the web framework
- Font Awesome for the icons
- All contributors and users

---

**Note**: This is a demo application. For production use, consider implementing proper security measures, user authentication, and data validation.