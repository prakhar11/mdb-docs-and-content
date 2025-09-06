// Grocery Store Management System - Frontend JavaScript

// Global variables
let products = [];
let currentProduct = null;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadDashboardStats();
    loadProducts();
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    // Product form
    document.getElementById('product-form').addEventListener('submit', function(e) {
        e.preventDefault();
        saveProduct();
    });
    
    // Inventory form
    document.getElementById('inventory-form').addEventListener('submit', function(e) {
        e.preventDefault();
        adjustInventory();
    });
    
    // Sales form
    document.getElementById('sales-form').addEventListener('submit', function(e) {
        e.preventDefault();
        recordSale();
    });
    
    // Product selection for sales
    document.getElementById('sale-product').addEventListener('change', function() {
        updateSalePrice();
    });
    
    // Quantity change for sales
    document.getElementById('sale-quantity').addEventListener('input', function() {
        updateTotalAmount();
    });
    
    // Product selection for inventory adjustment
    document.getElementById('adjust-product').addEventListener('change', function() {
        updateAdjustmentInfo();
    });
}

// Navigation functions
function showSection(sectionName) {
    // Hide all sections
    const sections = document.querySelectorAll('.section');
    sections.forEach(section => {
        section.style.display = 'none';
    });
    
    // Show selected section
    document.getElementById(sectionName + '-section').style.display = 'block';
    
    // Update navigation
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Load section-specific data
    switch(sectionName) {
        case 'dashboard':
            loadDashboardStats();
            break;
        case 'products':
            loadProducts();
            break;
        case 'inventory':
            loadInventoryData();
            break;
        case 'sales':
            loadSalesData();
            break;
        case 'reports':
            loadSalesReport();
            break;
    }
}

// Dashboard functions
async function loadDashboardStats() {
    try {
        const response = await fetch('/api/dashboard/stats');
        const stats = await response.json();
        
        document.getElementById('total-products').textContent = stats.total_products;
        document.getElementById('low-stock').textContent = stats.low_stock;
        document.getElementById('today-sales').textContent = '$' + stats.today_sales.toFixed(2);
        document.getElementById('inventory-value').textContent = '$' + stats.inventory_value.toFixed(2);
    } catch (error) {
        showAlert('Error loading dashboard stats: ' + error.message, 'danger');
    }
}

// Product management functions
async function loadProducts() {
    try {
        const response = await fetch('/api/products');
        products = await response.json();
        
        const tbody = document.querySelector('#products-table tbody');
        tbody.innerHTML = '';
        
        products.forEach(product => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td><span class="badge bg-secondary">${product.category}</span></td>
                <td>$${parseFloat(product.price).toFixed(2)}</td>
                <td class="${product.stock_quantity <= product.min_stock_level ? 'status-low' : 'status-normal'}">
                    ${product.stock_quantity}
                </td>
                <td>${product.min_stock_level}</td>
                <td>
                    <button class="btn btn-sm btn-outline-primary btn-action" onclick="editProduct(${product.id})">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-sm btn-outline-danger btn-action" onclick="deleteProduct(${product.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(row);
        });
        
        // Update product selectors
        updateProductSelectors();
    } catch (error) {
        showAlert('Error loading products: ' + error.message, 'danger');
    }
}

function updateProductSelectors() {
    const selectors = ['sale-product', 'adjust-product'];
    
    selectors.forEach(selectorId => {
        const selector = document.getElementById(selectorId);
        const currentValue = selector.value;
        
        selector.innerHTML = '<option value="">Select a product</option>';
        
        products.forEach(product => {
            const option = document.createElement('option');
            option.value = product.id;
            option.textContent = `${product.name} (Stock: ${product.stock_quantity})`;
            option.dataset.price = product.price;
            option.dataset.stock = product.stock_quantity;
            selector.appendChild(option);
        });
        
        if (currentValue) {
            selector.value = currentValue;
        }
    });
}

function editProduct(productId) {
    const product = products.find(p => p.id === productId);
    if (!product) return;
    
    currentProduct = product;
    
    document.getElementById('productModalTitle').textContent = 'Edit Product';
    document.getElementById('product-id').value = product.id;
    document.getElementById('product-name').value = product.name;
    document.getElementById('product-category').value = product.category;
    document.getElementById('product-price').value = product.price;
    document.getElementById('product-stock').value = product.stock_quantity;
    document.getElementById('product-min-stock').value = product.min_stock_level;
    document.getElementById('product-description').value = product.description || '';
    
    const modal = new bootstrap.Modal(document.getElementById('productModal'));
    modal.show();
}

async function deleteProduct(productId) {
    if (!confirm('Are you sure you want to delete this product?')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/products/${productId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showAlert('Product deleted successfully', 'success');
            loadProducts();
            loadDashboardStats();
        } else {
            const error = await response.json();
            showAlert('Error deleting product: ' + error.error, 'danger');
        }
    } catch (error) {
        showAlert('Error deleting product: ' + error.message, 'danger');
    }
}

async function saveProduct() {
    const productData = {
        name: document.getElementById('product-name').value,
        category: document.getElementById('product-category').value,
        price: parseFloat(document.getElementById('product-price').value),
        stock_quantity: parseInt(document.getElementById('product-stock').value),
        min_stock_level: parseInt(document.getElementById('product-min-stock').value),
        description: document.getElementById('product-description').value
    };
    
    try {
        const productId = document.getElementById('product-id').value;
        const url = productId ? `/api/products/${productId}` : '/api/products';
        const method = productId ? 'PUT' : 'POST';
        
        const response = await fetch(url, {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(productData)
        });
        
        if (response.ok) {
            showAlert(productId ? 'Product updated successfully' : 'Product added successfully', 'success');
            bootstrap.Modal.getInstance(document.getElementById('productModal')).hide();
            document.getElementById('product-form').reset();
            document.getElementById('product-id').value = '';
            currentProduct = null;
            loadProducts();
            loadDashboardStats();
        } else {
            const error = await response.json();
            showAlert('Error saving product: ' + error.error, 'danger');
        }
    } catch (error) {
        showAlert('Error saving product: ' + error.message, 'danger');
    }
}

// Inventory management functions
async function loadInventoryData() {
    await loadProducts(); // Ensure products are loaded
    
    // Load low stock items
    const lowStockItems = products.filter(p => p.stock_quantity <= p.min_stock_level);
    const lowStockList = document.getElementById('low-stock-list');
    
    if (lowStockItems.length === 0) {
        lowStockList.innerHTML = '<p class="text-success">No low stock items!</p>';
    } else {
        lowStockList.innerHTML = '';
        lowStockItems.forEach(item => {
            const alert = document.createElement('div');
            alert.className = 'alert alert-warning alert-dismissible fade show';
            alert.innerHTML = `
                <strong>${item.name}</strong> - Stock: ${item.stock_quantity} (Min: ${item.min_stock_level})
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            `;
            lowStockList.appendChild(alert);
        });
    }
}

function updateAdjustmentInfo() {
    const productId = document.getElementById('adjust-product').value;
    const product = products.find(p => p.id == productId);
    
    if (product) {
        // You could show current stock info here
        console.log(`Current stock for ${product.name}: ${product.stock_quantity}`);
    }
}

async function adjustInventory() {
    const productId = document.getElementById('adjust-product').value;
    const quantityChange = parseInt(document.getElementById('quantity-change').value);
    const reason = document.getElementById('adjust-reason').value;
    
    if (!productId || !quantityChange) {
        showAlert('Please select a product and enter quantity change', 'warning');
        return;
    }
    
    try {
        const response = await fetch('/api/inventory/adjust', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                product_id: parseInt(productId),
                quantity_change: quantityChange,
                reason: reason
            })
        });
        
        if (response.ok) {
            showAlert('Inventory adjusted successfully', 'success');
            document.getElementById('inventory-form').reset();
            loadProducts();
            loadDashboardStats();
            loadInventoryData();
        } else {
            const error = await response.json();
            showAlert('Error adjusting inventory: ' + error.error, 'danger');
        }
    } catch (error) {
        showAlert('Error adjusting inventory: ' + error.message, 'danger');
    }
}

// Sales management functions
async function loadSalesData() {
    await loadProducts(); // Ensure products are loaded
    
    // Load recent sales
    try {
        const response = await fetch('/api/reports/sales');
        const sales = await response.json();
        
        const tbody = document.querySelector('#recent-sales-table tbody');
        tbody.innerHTML = '';
        
        sales.slice(0, 10).forEach(sale => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${sale.name}</td>
                <td>${sale.quantity}</td>
                <td>$${parseFloat(sale.total_amount).toFixed(2)}</td>
                <td>${new Date(sale.sale_date).toLocaleDateString()}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        showAlert('Error loading sales data: ' + error.message, 'danger');
    }
}

function updateSalePrice() {
    const productId = document.getElementById('sale-product').value;
    const product = products.find(p => p.id == productId);
    
    if (product) {
        document.getElementById('sale-price').value = product.price;
        updateTotalAmount();
    } else {
        document.getElementById('sale-price').value = '';
        document.getElementById('total-amount').value = '';
    }
}

function updateTotalAmount() {
    const quantity = parseInt(document.getElementById('sale-quantity').value) || 0;
    const price = parseFloat(document.getElementById('sale-price').value) || 0;
    const total = quantity * price;
    
    document.getElementById('total-amount').value = total.toFixed(2);
}

async function recordSale() {
    const productId = document.getElementById('sale-product').value;
    const quantity = parseInt(document.getElementById('sale-quantity').value);
    
    if (!productId || !quantity) {
        showAlert('Please select a product and enter quantity', 'warning');
        return;
    }
    
    try {
        const response = await fetch('/api/sales', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                product_id: parseInt(productId),
                quantity: quantity
            })
        });
        
        if (response.ok) {
            showAlert('Sale recorded successfully', 'success');
            document.getElementById('sales-form').reset();
            loadProducts();
            loadDashboardStats();
            loadSalesData();
        } else {
            const error = await response.json();
            showAlert('Error recording sale: ' + error.error, 'danger');
        }
    } catch (error) {
        showAlert('Error recording sale: ' + error.message, 'danger');
    }
}

// Reports functions
async function loadSalesReport() {
    try {
        const response = await fetch('/api/reports/sales');
        const sales = await response.json();
        
        const tbody = document.querySelector('#sales-report-table tbody');
        tbody.innerHTML = '';
        
        sales.forEach(sale => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${sale.name}</td>
                <td><span class="badge bg-secondary">${sale.category}</span></td>
                <td>${sale.quantity}</td>
                <td>$${parseFloat(sale.unit_price).toFixed(2)}</td>
                <td>$${parseFloat(sale.total_amount).toFixed(2)}</td>
                <td>${new Date(sale.sale_date).toLocaleString()}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        showAlert('Error loading sales report: ' + error.message, 'danger');
    }
}

// Utility functions
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container');
    const alertId = 'alert-' + Date.now();
    
    const alert = document.createElement('div');
    alert.id = alertId;
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.appendChild(alert);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        const alertElement = document.getElementById(alertId);
        if (alertElement) {
            alertElement.remove();
        }
    }, 5000);
}

// Reset product modal when closed
document.getElementById('productModal').addEventListener('hidden.bs.modal', function() {
    document.getElementById('product-form').reset();
    document.getElementById('product-id').value = '';
    document.getElementById('productModalTitle').textContent = 'Add Product';
    currentProduct = null;
});