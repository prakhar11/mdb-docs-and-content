# Grocery Store Management System

A comprehensive web-based grocery store management system built with Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap.

## Features

### 🏪 Dashboard
- Real-time statistics overview
- Total products count
- Low stock alerts
- Today's sales summary
- Total inventory value
- Quick action buttons

### 📦 Product Management
- Add, edit, and delete products
- Product categorization (Fruits, Vegetables, Dairy, etc.)
- Price and stock quantity management
- Minimum stock level alerts
- Product descriptions

### 📊 Inventory Management
- Real-time stock tracking
- Inventory adjustments (stock in/out)
- Low stock alerts and notifications
- Inventory change logging
- Reason tracking for adjustments

### 🛒 Sales Management
- Record sales transactions
- Automatic stock deduction
- Price calculation
- Recent sales history
- Sales validation (stock availability)

### 📈 Reports & Analytics
- Comprehensive sales reports
- Product-wise sales tracking
- Date-based filtering
- Export capabilities
- Performance metrics

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Database Driver**: PyMySQL

## Installation & Setup

### Prerequisites
- Python 3.7+
- MySQL 5.7+
- pip (Python package manager)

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

#### Create MySQL Database
```sql
CREATE DATABASE grocery_store;
```

#### Configure Database Connection
1. Copy `.env.example` to `.env`
2. Update the database configuration in `.env`:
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

## Database Schema

### Products Table
- `id`: Primary key
- `name`: Product name
- `category`: Product category
- `price`: Unit price
- `stock_quantity`: Current stock
- `min_stock_level`: Minimum stock threshold
- `description`: Product description
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Sales Table
- `id`: Primary key
- `product_id`: Foreign key to products
- `quantity`: Quantity sold
- `unit_price`: Price per unit
- `total_amount`: Total sale amount
- `sale_date`: Sale timestamp

### Inventory Logs Table
- `id`: Primary key
- `product_id`: Foreign key to products
- `action_type`: Type of action (stock_in, stock_out, adjustment)
- `quantity_change`: Change in quantity
- `previous_quantity`: Stock before change
- `new_quantity`: Stock after change
- `reason`: Reason for change
- `created_at`: Timestamp

## API Endpoints

### Products
- `GET /api/products` - Get all products
- `POST /api/products` - Add new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product

### Sales
- `POST /api/sales` - Record a sale

### Inventory
- `POST /api/inventory/adjust` - Adjust inventory levels

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics

### Reports
- `GET /api/reports/sales` - Get sales report

## Usage Guide

### Adding Products
1. Navigate to the Products section
2. Click "Add Product" button
3. Fill in product details:
   - Name, category, price
   - Initial stock quantity
   - Minimum stock level
   - Description (optional)
4. Click "Save Product"

### Recording Sales
1. Go to the Sales section
2. Select a product from the dropdown
3. Enter the quantity sold
4. The system will automatically calculate the total
5. Click "Record Sale"

### Managing Inventory
1. Access the Inventory section
2. Select a product to adjust
3. Enter quantity change (positive for stock in, negative for stock out)
4. Add a reason for the adjustment
5. Click "Adjust Inventory"

### Viewing Reports
1. Navigate to the Reports section
2. View comprehensive sales data
3. Analyze product performance
4. Track sales trends

## Features in Detail

### Low Stock Alerts
- Automatic detection of products below minimum stock level
- Visual indicators in the product list
- Dedicated low stock section in inventory management
- Dashboard summary of low stock items

### Real-time Updates
- Dashboard statistics update automatically
- Product stock levels reflect changes immediately
- Sales data updates in real-time
- Inventory adjustments are logged and tracked

### Responsive Design
- Mobile-friendly interface
- Bootstrap-based responsive layout
- Touch-friendly controls
- Optimized for various screen sizes

### Data Validation
- Form validation on both frontend and backend
- Stock availability checks before sales
- Input sanitization and error handling
- User-friendly error messages

## Customization

### Adding New Categories
Edit the category options in `templates/index.html`:
```html
<option value="New Category">New Category</option>
```

### Modifying UI Colors
Update the CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

### Database Configuration
Modify the database settings in `app.py` or use environment variables in `.env`.

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify MySQL is running
   - Check database credentials in `.env`
   - Ensure database exists

2. **Port Already in Use**
   - Change the port in `app.py`
   - Kill existing processes on port 5000

3. **Module Not Found**
   - Install requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Permission Errors**
   - Ensure proper file permissions
   - Check database user permissions

### Logs and Debugging
- Enable Flask debug mode in `.env`
- Check browser console for JavaScript errors
- Monitor MySQL logs for database issues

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
- Multi-store support
- Advanced reporting and analytics
- Barcode scanning integration
- Supplier management
- Purchase order system
- Customer management
- Loyalty programs
- Mobile app development
- API rate limiting
- Data backup and restore
- Multi-language support