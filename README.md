# Grocery Store Management System

A comprehensive web-based grocery store management system built with Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap. This system provides a complete solution for managing products, customers, orders, suppliers, and generating reports.

## Features

### 🏪 **Dashboard**
- Real-time statistics and key metrics
- Low stock alerts
- Recent orders overview
- Visual data representation

### 📦 **Product Management**
- Add, edit, delete products
- Category-based organization
- Stock quantity tracking
- Price management
- Product descriptions

### 👥 **Customer Management**
- Customer registration and profiles
- Contact information management
- Order history tracking
- Customer data analytics

### 🛒 **Order Management**
- Create new orders
- Order status tracking (Pending, Completed, Cancelled)
- Order item management
- Automatic stock updates
- Order history

### 🚚 **Supplier Management**
- Supplier information management
- Contact details tracking
- Supplier relationship management

### 📊 **Reports & Analytics**
- Product category distribution
- Stock level analysis
- Low stock alerts
- Top products by value
- Revenue tracking

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Charts**: Chart.js
- **Database Driver**: PyMySQL

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- MySQL 5.7 or higher
- pip (Python package installer)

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

1. **Create MySQL Database**:
   ```sql
   CREATE DATABASE grocery_store;
   ```

2. **Configure Database Connection**:
   - Edit the `.env` file with your MySQL credentials:
   ```env
   DB_HOST=localhost
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_NAME=grocery_store
   ```

### 4. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

### 5. Load Sample Data (Optional)

To populate the database with sample data for testing:

```bash
python sample_data.py
```

This will create:
- 50+ sample products across different categories
- 20 sample customers
- 8 sample suppliers
- 50 sample orders with order items

## Project Structure

```
grocery-store-management/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── sample_data.py        # Sample data generator
├── README.md            # This file
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Dashboard
│   ├── products.html    # Products management
│   ├── customers.html   # Customers management
│   ├── orders.html      # Orders management
│   ├── suppliers.html   # Suppliers management
│   └── reports.html     # Reports & analytics
└── static/              # Static files
    ├── css/
    │   └── style.css    # Custom CSS styles
    └── js/
        └── main.js      # JavaScript functionality
```

## Database Schema

### Products Table
- `id` - Primary key
- `name` - Product name
- `category` - Product category
- `price` - Product price
- `stock_quantity` - Available stock
- `description` - Product description
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Customers Table
- `id` - Primary key
- `name` - Customer name
- `email` - Customer email
- `phone` - Customer phone
- `address` - Customer address
- `created_at` - Creation timestamp

### Orders Table
- `id` - Primary key
- `customer_id` - Foreign key to customers
- `total_amount` - Order total
- `status` - Order status (pending/completed/cancelled)
- `order_date` - Order date

### Order Items Table
- `id` - Primary key
- `order_id` - Foreign key to orders
- `product_id` - Foreign key to products
- `quantity` - Item quantity
- `price` - Item price at time of order

### Suppliers Table
- `id` - Primary key
- `name` - Supplier company name
- `contact_person` - Contact person name
- `email` - Supplier email
- `phone` - Supplier phone
- `address` - Supplier address
- `created_at` - Creation timestamp

## API Endpoints

### Products
- `GET /api/products` - Get all products
- `POST /api/products` - Create new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

### Customers
- `GET /api/customers` - Get all customers
- `POST /api/customers` - Create new customer
- `PUT /api/customers/<id>` - Update customer
- `DELETE /api/customers/<id>` - Delete customer

### Orders
- `GET /api/orders` - Get all orders
- `POST /api/orders` - Create new order

### Suppliers
- `GET /api/suppliers` - Get all suppliers
- `POST /api/suppliers` - Create new supplier

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

## Usage Guide

### 1. Dashboard
- View key metrics and statistics
- Monitor low stock products
- Check recent orders

### 2. Product Management
- Click "Add Product" to create new products
- Use the edit button to modify existing products
- Delete products using the delete button
- Monitor stock levels and low stock alerts

### 3. Customer Management
- Add new customers with their contact information
- Edit customer details as needed
- View customer list and manage customer data

### 4. Order Management
- Create new orders by selecting customers and products
- Add multiple products to a single order
- Track order status and manage order lifecycle
- View order history and details

### 5. Supplier Management
- Manage supplier information and contacts
- Track supplier relationships
- Maintain supplier database

### 6. Reports & Analytics
- View product distribution by category
- Analyze stock levels and trends
- Identify low stock products
- Track top products by value

## Customization

### Adding New Categories
Edit the category options in the product form templates:
```html
<option value="New Category">New Category</option>
```

### Modifying Styles
Edit `static/css/style.css` to customize the appearance:
- Color scheme
- Layout styles
- Component styling

### Adding New Features
1. Add new routes in `app.py`
2. Create corresponding HTML templates
3. Add JavaScript functionality in `static/js/main.js`
4. Update database schema if needed

## Security Considerations

- Change the default secret key in `app.py`
- Use environment variables for sensitive data
- Implement proper authentication for production use
- Add input validation and sanitization
- Use HTTPS in production

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Check MySQL service is running
   - Verify database credentials in `.env`
   - Ensure database exists

2. **Port Already in Use**:
   - Change port in `app.py` (line: `app.run(port=5001)`)
   - Or kill the process using port 5000

3. **Module Not Found**:
   - Install missing dependencies: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Permission Errors**:
   - Ensure proper file permissions
   - Run with appropriate user privileges

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support and questions:
- Check the troubleshooting section
- Review the code comments
- Create an issue in the repository

## Future Enhancements

- User authentication and authorization
- Inventory management with reorder points
- Barcode scanning integration
- Mobile app development
- Advanced reporting and analytics
- Multi-store support
- Integration with payment systems
- Email notifications
- Backup and restore functionality

---

**Note**: This is a demonstration system. For production use, implement proper security measures, authentication, and data validation.