# Grocery Store Management System

A comprehensive web-based grocery store management system built with Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap. This system provides complete inventory management, sales tracking, and reporting capabilities for grocery stores.

## Features

### 🏪 **Dashboard**
- Real-time overview of store metrics
- Quick action buttons for common tasks
- Recent sales history
- Low stock alerts

### 📦 **Product Management**
- Add, edit, and delete products
- Category-based organization
- Price and stock quantity tracking
- Product search and filtering

### 🛒 **Sales Management**
- Record new sales transactions
- Real-time stock validation
- Sales history tracking
- Automatic stock updates

### 📊 **Inventory Management**
- Complete inventory overview
- Stock level monitoring
- Low stock and out-of-stock alerts
- Inventory value calculations
- Stock update functionality

### 📈 **Reports & Analytics**
- Sales reports with date filtering
- Top-selling products analysis
- Category-wise sales breakdown
- Inventory reports
- Revenue and profit tracking

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (jQuery)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Charts**: Chart.js (optional)

## Prerequisites

Before running the application, make sure you have the following installed:

- Python 3.7 or higher
- MySQL 5.7 or higher
- pip (Python package installer)

## Installation & Setup

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd grocery-store-management

# Or download and extract the ZIP file
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup MySQL Database

1. **Install MySQL** (if not already installed)
   - Download from [MySQL Official Website](https://dev.mysql.com/downloads/)
   - Or use XAMPP/WAMP for easy setup

2. **Create Database**
   ```sql
   CREATE DATABASE grocery_store;
   ```

3. **Create MySQL User** (optional but recommended)
   ```sql
   CREATE USER 'grocery_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON grocery_store.* TO 'grocery_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

### 5. Configure Environment Variables

1. **Copy the environment file**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` file** with your database credentials:
   ```env
   MYSQL_HOST=localhost
   MYSQL_USER=root
   MYSQL_PASSWORD=your_mysql_password
   MYSQL_DB=grocery_store
   FLASK_ENV=development
   FLASK_DEBUG=True
   SECRET_KEY=your-secret-key-here
   ```

### 6. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Database Schema

The application automatically creates the following tables:

### Products Table
- `id` - Primary key
- `name` - Product name
- `category` - Product category
- `price` - Unit price
- `stock_quantity` - Available stock
- `description` - Product description
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Categories Table
- `id` - Primary key
- `name` - Category name
- `description` - Category description
- `created_at` - Creation timestamp

### Sales Table
- `id` - Primary key
- `product_id` - Foreign key to products
- `quantity` - Quantity sold
- `unit_price` - Price per unit
- `total_amount` - Total sale amount
- `sale_date` - Sale timestamp

### Suppliers Table
- `id` - Primary key
- `name` - Supplier name
- `contact_person` - Contact person name
- `phone` - Phone number
- `email` - Email address
- `address` - Physical address
- `created_at` - Creation timestamp

## Usage Guide

### Getting Started

1. **Access the Dashboard**
   - Open your browser and go to `http://localhost:5000`
   - You'll see the main dashboard with store overview

2. **Add Products**
   - Click "Products" in the navigation
   - Click "Add Product" button
   - Fill in product details and save

3. **Record Sales**
   - Click "Sales" in the navigation
   - Click "New Sale" button
   - Select product, enter quantity and price
   - The system will automatically update stock

4. **Monitor Inventory**
   - Click "Inventory" to view stock levels
   - Use filters to find low stock items
   - Update stock quantities as needed

5. **View Reports**
   - Click "Reports" for analytics
   - Filter by date range
   - View sales trends and top products

### Sample Data

The application comes with sample data including:
- 8 product categories
- 8 sample products with realistic prices
- Pre-configured categories for easy organization

## API Endpoints

The application provides RESTful API endpoints:

### Products
- `GET /api/products` - Get all products
- `POST /api/products` - Add new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

### Sales
- `GET /api/sales` - Get all sales
- `POST /api/sales` - Record new sale

### Categories
- `GET /api/categories` - Get all categories

### Reports
- `GET /api/reports/summary` - Get summary statistics

## Customization

### Adding New Features

1. **Backend**: Add new routes in `app.py`
2. **Frontend**: Create new templates in `templates/` folder
3. **Database**: Add new tables or columns as needed
4. **Styling**: Modify `static/css/style.css`

### Styling Customization

- Edit `static/css/style.css` for custom styles
- Modify Bootstrap classes in HTML templates
- Add custom JavaScript in `static/js/main.js`

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check MySQL service is running
   - Verify database credentials in `.env` file
   - Ensure database exists

2. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Or kill the process using port 5000

3. **Module Not Found Error**
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt`

4. **Permission Denied**
   - Check file permissions
   - Run with appropriate user privileges

### Logs and Debugging

- Enable debug mode in `.env`: `FLASK_DEBUG=True`
- Check console output for error messages
- Use browser developer tools for frontend issues

## Security Considerations

- Change default secret key in production
- Use environment variables for sensitive data
- Implement user authentication for production use
- Use HTTPS in production environment
- Regular database backups

## Production Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the documentation

## Future Enhancements

- User authentication and authorization
- Barcode scanning support
- Advanced reporting with charts
- Mobile app integration
- Multi-store support
- Supplier management
- Purchase order system
- Customer management
- Loyalty program integration

---

**Happy Managing! 🛒✨**