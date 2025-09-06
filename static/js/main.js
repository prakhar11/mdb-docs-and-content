// Main JavaScript for Grocery Store Management System

// Global variables
let currentUser = null;
let notifications = [];

// Initialize the application
$(document).ready(function() {
    initializeApp();
});

function initializeApp() {
    // Add fade-in animation to main content
    $('main').addClass('fade-in');
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Add loading states to buttons
    $('.btn').on('click', function() {
        if ($(this).hasClass('btn-loading')) {
            return false;
        }
    });
}

// Utility Functions
function showAlert(message, type = 'info', duration = 5000) {
    const alertId = 'alert-' + Date.now();
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;" role="alert">
            <i class="fas fa-${getAlertIcon(type)} me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    $('body').append(alertHtml);
    
    // Auto remove after duration
    setTimeout(function() {
        $(`#${alertId}`).alert('close');
    }, duration);
}

function getAlertIcon(type) {
    const icons = {
        'success': 'check-circle',
        'danger': 'exclamation-triangle',
        'warning': 'exclamation-circle',
        'info': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Loading Functions
function showLoading(element) {
    $(element).prop('disabled', true);
    $(element).addClass('btn-loading');
    const originalText = $(element).html();
    $(element).data('original-text', originalText);
    $(element).html('<span class="loading"></span> Loading...');
}

function hideLoading(element) {
    $(element).prop('disabled', false);
    $(element).removeClass('btn-loading');
    const originalText = $(element).data('original-text');
    $(element).html(originalText);
}

// Form Validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return false;
    
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

function clearFormValidation(formId) {
    const form = document.getElementById(formId);
    if (!form) return;
    
    const inputs = form.querySelectorAll('.is-invalid');
    inputs.forEach(input => {
        input.classList.remove('is-invalid');
    });
}

// Data Table Functions
function initializeDataTable(tableId, options = {}) {
    const defaultOptions = {
        responsive: true,
        pageLength: 10,
        lengthMenu: [[10, 25, 50, -1], [10, 25, 50, "All"]],
        order: [[0, 'desc']],
        language: {
            search: "Search:",
            lengthMenu: "Show _MENU_ entries",
            info: "Showing _START_ to _END_ of _TOTAL_ entries",
            paginate: {
                first: "First",
                last: "Last",
                next: "Next",
                previous: "Previous"
            }
        }
    };
    
    const mergedOptions = { ...defaultOptions, ...options };
    return $(`#${tableId}`).DataTable(mergedOptions);
}

// API Helper Functions
function apiCall(url, method = 'GET', data = null) {
    const options = {
        url: url,
        method: method,
        contentType: 'application/json',
        dataType: 'json'
    };
    
    if (data) {
        options.data = JSON.stringify(data);
    }
    
    return $.ajax(options);
}

// Error Handling
function handleApiError(xhr, status, error) {
    let errorMessage = 'An error occurred. Please try again.';
    
    if (xhr.responseJSON && xhr.responseJSON.error) {
        errorMessage = xhr.responseJSON.error;
    } else if (xhr.status === 404) {
        errorMessage = 'Resource not found.';
    } else if (xhr.status === 500) {
        errorMessage = 'Server error. Please try again later.';
    }
    
    showAlert(errorMessage, 'danger');
    console.error('API Error:', xhr, status, error);
}

// Search and Filter Functions
function setupSearch(inputId, tableId) {
    const searchInput = $(`#${inputId}`);
    const table = $(`#${tableId}`);
    
    const debouncedSearch = debounce(function() {
        const searchTerm = searchInput.val().toLowerCase();
        table.find('tbody tr').each(function() {
            const rowText = $(this).text().toLowerCase();
            if (rowText.includes(searchTerm)) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
    }, 300);
    
    searchInput.on('input', debouncedSearch);
}

// Export Functions
function exportToCSV(data, filename) {
    if (!data || data.length === 0) {
        showAlert('No data to export', 'warning');
        return;
    }
    
    const headers = Object.keys(data[0]);
    const csvContent = [
        headers.join(','),
        ...data.map(row => headers.map(header => `"${row[header] || ''}"`).join(','))
    ].join('\n');
    
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', filename);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Print Functions
function printTable(tableId) {
    const table = document.getElementById(tableId);
    if (!table) {
        showAlert('Table not found', 'danger');
        return;
    }
    
    const printWindow = window.open('', '_blank');
    printWindow.document.write(`
        <html>
            <head>
                <title>Print - Grocery Store Management</title>
                <style>
                    body { font-family: Arial, sans-serif; }
                    table { width: 100%; border-collapse: collapse; }
                    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                    th { background-color: #f2f2f2; }
                </style>
            </head>
            <body>
                <h2>Grocery Store Management System</h2>
                ${table.outerHTML}
            </body>
        </html>
    `);
    printWindow.document.close();
    printWindow.print();
}

// Statistics Functions
function calculateTotalSales(sales) {
    return sales.reduce((total, sale) => total + sale.total_price, 0);
}

function calculateAverageSale(sales) {
    if (sales.length === 0) return 0;
    return calculateTotalSales(sales) / sales.length;
}

function getTopSellingProducts(sales, limit = 5) {
    const productSales = {};
    
    sales.forEach(sale => {
        if (productSales[sale.product_name]) {
            productSales[sale.product_name] += sale.quantity;
        } else {
            productSales[sale.product_name] = sale.quantity;
        }
    });
    
    return Object.entries(productSales)
        .map(([name, quantity]) => ({ name, quantity }))
        .sort((a, b) => b.quantity - a.quantity)
        .slice(0, limit);
}

// Local Storage Functions
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
    } catch (error) {
        console.error('Error saving to localStorage:', error);
    }
}

function loadFromLocalStorage(key) {
    try {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    } catch (error) {
        console.error('Error loading from localStorage:', error);
        return null;
    }
}

// Theme Functions
function toggleTheme() {
    const currentTheme = document.body.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    document.body.setAttribute('data-theme', newTheme);
    saveToLocalStorage('theme', newTheme);
}

function loadTheme() {
    const savedTheme = loadFromLocalStorage('theme') || 'light';
    document.body.setAttribute('data-theme', savedTheme);
}

// Initialize theme on page load
loadTheme();

// Keyboard Shortcuts
$(document).keydown(function(e) {
    // Ctrl + N for new item
    if (e.ctrlKey && e.key === 'n') {
        e.preventDefault();
        $('[data-bs-toggle="modal"]').first().click();
    }
    
    // Escape to close modals
    if (e.key === 'Escape') {
        $('.modal').modal('hide');
    }
});

// Auto-refresh functions
function startAutoRefresh(interval = 30000) {
    setInterval(function() {
        // Refresh dashboard data if on dashboard page
        if (window.location.pathname === '/') {
            if (typeof loadDashboardData === 'function') {
                loadDashboardData();
            }
        }
    }, interval);
}

// Start auto-refresh (30 seconds)
startAutoRefresh();

// Performance monitoring
function measurePerformance(name, fn) {
    const start = performance.now();
    const result = fn();
    const end = performance.now();
    console.log(`${name} took ${end - start} milliseconds`);
    return result;
}

// Export functions for global use
window.GroceryStore = {
    showAlert,
    formatCurrency,
    formatDate,
    validateForm,
    clearFormValidation,
    apiCall,
    handleApiError,
    exportToCSV,
    printTable,
    calculateTotalSales,
    calculateAverageSale,
    getTopSellingProducts,
    saveToLocalStorage,
    loadFromLocalStorage,
    toggleTheme,
    measurePerformance
};