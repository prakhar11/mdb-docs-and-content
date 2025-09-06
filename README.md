# Grocery Store Management System

A comprehensive grocery store management system built with Python Flask, MySQL, HTML, CSS, JavaScript, and Bootstrap. This system provides a complete solution for managing inventory, sales, and reporting for grocery stores.

## Features

### 🏪 Core Features
- **Dashboard**: Real-time overview of store performance
- **Product Management**: Add, edit, delete, and track inventory
- **Point of Sale (POS)**: Modern checkout system with receipt printing
- **Sales Management**: Complete sales history and transaction tracking
- **Category Management**: Organize products by categories
- **Reports & Analytics**: Comprehensive reporting with charts and graphs
- **User Authentication**: Secure login system with role-based access

### 📊 Dashboard Features
- Total products count
- Low stock alerts
- Daily sales summary
- Revenue tracking
- Recent sales history
- Interactive charts

### 🛒 POS System Features
- Product search and filtering
- Category-based product browsing
- Shopping cart management
- Multiple payment methods (Cash, Card, Digital)
- Tax calculation
- Receipt generation and printing
- Real-time stock updates

### 📈 Reporting Features
- Sales trend analysis
- Top-selling products
- Payment method distribution
- Category performance
- Daily, weekly, and monthly reports
- Export functionality

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Charts**: Chart.js
- **Icons**: Font Awesome
- **Authentication**: Flask-Login

## Installation & Setup

### Prerequisites
- Python 3.7+
- MySQL 5.7+
- pip (Python package manager)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd grocery-store-management
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup
1. Start MySQL service
2. Create database and tables:
```bash
mysql -u root -p < database_setup.sql
```

### 4. Environment Configuration
Update the `.env` file with your database credentials:
```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=mysql+pymysql://username:password@localhost/grocery_store
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Default Login Credentials

- **Username**: admin
- **Password**: admin123

## Usage Guide

### 1. Login
- Access the application at `http://localhost:5000`
- Use the default credentials to login
- Change the default password after first login

### 2. Dashboard
- View store performance metrics
- Access quick actions for common tasks
- Monitor recent sales and alerts

### 3. Product Management
- Add new products with details like name, price, cost, stock
- Organize products by categories
- Set minimum stock levels for alerts
- Track inventory in real-time

### 4. Point of Sale
- Select products from the grid or search
- Add items to cart with quantity
- Choose payment method
- Process sales and print receipts
- Automatic stock updates

### 5. Sales Management
- View complete sales history
- Filter sales by date, amount, or payment method
- View detailed transaction information
- Reprint receipts

### 6. Reports & Analytics
- View sales trends and performance
- Identify top-selling products
- Analyze payment method preferences
- Generate and export reports

## Database Schema

### Tables
- **user**: Store user accounts and authentication
- **category**: Product categories
- **product**: Product information and inventory
- **sale**: Sales transactions
- **sale_item**: Individual items in each sale
- **supplier**: Supplier information

## API Endpoints

### Authentication
- `POST /login` - User login
- `GET /logout` - User logout

### Products
- `GET /products` - List all products
- `POST /add_product` - Add new product
- `PUT /update_product/<id>` - Update product
- `DELETE /delete_product/<id>` - Delete product

### Sales
- `GET /pos` - Point of sale interface
- `POST /process_sale` - Process new sale
- `GET /sales` - List sales history

### Categories
- `GET /categories` - List categories
- `POST /add_category` - Add new category

### Reports
- `GET /reports` - View reports and analytics

## Customization

### Adding New Features
1. Create new routes in `app.py`
2. Add corresponding templates in `templates/`
3. Update navigation in `base.html`
4. Add database models if needed

### Styling
- Modify CSS in `templates/base.html`
- Use Bootstrap classes for responsive design
- Customize color scheme in the CSS variables

### Database
- Add new tables in `database_setup.sql`
- Update models in `app.py`
- Run migrations for existing installations

## Security Considerations

- Change default admin password
- Use strong SECRET_KEY in production
- Implement HTTPS in production
- Regular database backups
- Input validation and sanitization
- SQL injection prevention (using SQLAlchemy ORM)

## Production Deployment

### Environment Variables
```env
SECRET_KEY=your-very-secure-secret-key
DATABASE_URL=mysql+pymysql://user:password@host:port/database
FLASK_ENV=production
```

### Database
- Use a production MySQL server
- Set up regular backups
- Configure proper user permissions

### Web Server
- Use Gunicorn or uWSGI for production
- Configure Nginx as reverse proxy
- Enable SSL/TLS certificates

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
- Create an issue in the repository
- Check the documentation
- Review the code comments

## Future Enhancements

- Multi-store support
- Advanced inventory management
- Supplier management
- Customer management
- Loyalty programs
- Mobile app
- API for third-party integrations
- Advanced analytics and AI insights