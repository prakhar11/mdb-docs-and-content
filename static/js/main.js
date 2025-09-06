// Main JavaScript file for Grocery Store Management System

// Global variables
let currentPage = 'dashboard';

// Initialize the application
$(document).ready(function() {
    initializeApp();
});

function initializeApp() {
    // Set up global error handling
    setupGlobalErrorHandling();
    
    // Initialize tooltips
    initializeTooltips();
    
    // Set up navigation highlighting
    setupNavigation();
    
    // Initialize alerts
    initializeAlerts();
}

function setupGlobalErrorHandling() {
    // Global AJAX error handler
    $(document).ajaxError(function(event, xhr, settings, thrownError) {
        console.error('AJAX Error:', thrownError);
        if (xhr.status === 0) {
            showAlert('Network error. Please check your connection.', 'danger');
        } else if (xhr.status === 500) {
            showAlert('Server error. Please try again later.', 'danger');
        } else if (xhr.status === 404) {
            showAlert('Resource not found.', 'warning');
        }
    });
}

function initializeTooltips() {
    // Initialize Bootstrap tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

function setupNavigation() {
    // Highlight current page in navigation
    const currentPath = window.location.pathname;
    $('.navbar-nav .nav-link').each(function() {
        const href = $(this).attr('href');
        if (href === currentPath || (currentPath === '/' && href === '/')) {
            $(this).addClass('active');
        }
    });
}

function initializeAlerts() {
    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut();
    }, 5000);
}

// Utility Functions
function showAlert(message, type = 'info') {
    const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    // Remove existing alerts
    $('.alert').remove();
    
    // Add new alert at the top of the container
    $('.container-fluid').prepend(alertHtml);
    
    // Auto-hide after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut();
    }, 5000);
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
        day: 'numeric'
    });
}

function formatDateTime(dateString) {
    return new Date(dateString).toLocaleString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePhone(phone) {
    const re = /^[\+]?[1-9][\d]{0,15}$/;
    return re.test(phone.replace(/\s/g, ''));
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

// Form validation helpers
function validateRequired(value) {
    return value && value.trim().length > 0;
}

function validateNumber(value, min = 0, max = Infinity) {
    const num = parseFloat(value);
    return !isNaN(num) && num >= min && num <= max;
}

function validateInteger(value, min = 0, max = Infinity) {
    const num = parseInt(value);
    return !isNaN(num) && Number.isInteger(num) && num >= min && num <= max;
}

// Data table helpers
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
    
    const finalOptions = { ...defaultOptions, ...options };
    return $(`#${tableId}`).DataTable(finalOptions);
}

// Modal helpers
function showModal(modalId) {
    $(`#${modalId}`).modal('show');
}

function hideModal(modalId) {
    $(`#${modalId}`).modal('hide');
}

function resetModalForm(modalId) {
    $(`#${modalId} form`)[0].reset();
    $(`#${modalId} .form-control`).removeClass('is-invalid');
    $(`#${modalId} .invalid-feedback`).remove();
}

// Loading states
function showLoading(element) {
    $(element).prop('disabled', true);
    $(element).html('<i class="fas fa-spinner fa-spin me-2"></i>Loading...');
}

function hideLoading(element, originalText) {
    $(element).prop('disabled', false);
    $(element).html(originalText);
}

// Search and filter helpers
function filterTable(tableId, searchTerm) {
    $(`#${tableId} tbody tr`).each(function() {
        const rowText = $(this).text().toLowerCase();
        const matches = rowText.includes(searchTerm.toLowerCase());
        $(this).toggle(matches);
    });
}

// Export functions
function exportToCSV(data, filename) {
    const csv = convertToCSV(data);
    downloadCSV(csv, filename);
}

function convertToCSV(data) {
    if (data.length === 0) return '';
    
    const headers = Object.keys(data[0]);
    const csvContent = [
        headers.join(','),
        ...data.map(row => headers.map(header => `"${row[header] || ''}"`).join(','))
    ].join('\n');
    
    return csvContent;
}

function downloadCSV(csv, filename) {
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.URL.revokeObjectURL(url);
}

// Chart helpers
function createChart(canvasId, type, data, options = {}) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    return new Chart(ctx, {
        type: type,
        data: data,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            ...options
        }
    });
}

// Local storage helpers
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
    } catch (e) {
        console.error('Error saving to localStorage:', e);
    }
}

function loadFromLocalStorage(key) {
    try {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    } catch (e) {
        console.error('Error loading from localStorage:', e);
        return null;
    }
}

// Print helpers
function printElement(elementId) {
    const element = document.getElementById(elementId);
    const printWindow = window.open('', '_blank');
    printWindow.document.write(`
        <html>
            <head>
                <title>Print</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
                <style>
                    @media print {
                        .no-print { display: none !important; }
                        .page-break { page-break-before: always; }
                    }
                </style>
            </head>
            <body>
                ${element.outerHTML}
            </body>
        </html>
    `);
    printWindow.document.close();
    printWindow.print();
}

// Notification helpers
function showNotification(message, type = 'info', duration = 3000) {
    const notification = $(`
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body">${message}</div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `);
    
    $('.toast-container').append(notification);
    const toast = new bootstrap.Toast(notification[0], { delay: duration });
    toast.show();
    
    // Remove toast element after it's hidden
    notification.on('hidden.bs.toast', function() {
        $(this).remove();
    });
}

// Initialize toast container if it doesn't exist
if (!$('.toast-container').length) {
    $('body').append('<div class="toast-container position-fixed top-0 end-0 p-3"></div>');
}

// Global error handler for unhandled promises
window.addEventListener('unhandledrejection', function(event) {
    console.error('Unhandled promise rejection:', event.reason);
    showAlert('An unexpected error occurred. Please try again.', 'danger');
});

// Export global functions
window.GroceryStore = {
    showAlert,
    formatCurrency,
    formatDate,
    formatDateTime,
    validateEmail,
    validatePhone,
    validateRequired,
    validateNumber,
    validateInteger,
    showModal,
    hideModal,
    resetModalForm,
    showLoading,
    hideLoading,
    filterTable,
    exportToCSV,
    createChart,
    saveToLocalStorage,
    loadFromLocalStorage,
    printElement,
    showNotification
};