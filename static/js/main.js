// Main JavaScript file for Grocery Store Management System

$(document).ready(function() {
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

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

    // Add loading states to buttons
    $('button[type="submit"]').click(function() {
        var $btn = $(this);
        var originalText = $btn.html();
        $btn.html('<i class="fas fa-spinner fa-spin me-2"></i>Loading...');
        $btn.prop('disabled', true);
        
        // Re-enable button after 3 seconds (fallback)
        setTimeout(function() {
            $btn.html(originalText);
            $btn.prop('disabled', false);
        }, 3000);
    });

    // Format currency inputs
    $('input[type="number"][step="0.01"]').on('blur', function() {
        var value = parseFloat($(this).val());
        if (!isNaN(value)) {
            $(this).val(value.toFixed(2));
        }
    });

    // Auto-calculate totals
    $('.quantity-input, .price-input').on('input', function() {
        var $row = $(this).closest('tr');
        var quantity = parseFloat($row.find('.quantity-input').val()) || 0;
        var price = parseFloat($row.find('.price-input').val()) || 0;
        var total = quantity * price;
        $row.find('.total-input').val(total.toFixed(2));
    });

    // Search functionality
    $('.search-input').on('keyup', function() {
        var searchTerm = $(this).val().toLowerCase();
        var $table = $(this).closest('.card').find('table');
        
        $table.find('tbody tr').each(function() {
            var rowText = $(this).text().toLowerCase();
            if (rowText.indexOf(searchTerm) === -1) {
                $(this).hide();
            } else {
                $(this).show();
            }
        });
    });

    // Confirm delete actions
    $('.delete-btn').click(function(e) {
        e.preventDefault();
        var itemName = $(this).data('item-name') || 'this item';
        
        if (confirm('Are you sure you want to delete ' + itemName + '? This action cannot be undone.')) {
            // Proceed with deletion
            var deleteUrl = $(this).attr('href');
            if (deleteUrl) {
                window.location.href = deleteUrl;
            }
        }
    });

    // Form validation
    $('form').on('submit', function(e) {
        var $form = $(this);
        var isValid = true;
        
        // Check required fields
        $form.find('[required]').each(function() {
            if (!$(this).val().trim()) {
                $(this).addClass('is-invalid');
                isValid = false;
            } else {
                $(this).removeClass('is-invalid');
            }
        });
        
        // Check email format
        $form.find('input[type="email"]').each(function() {
            var email = $(this).val();
            var emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (email && !emailRegex.test(email)) {
                $(this).addClass('is-invalid');
                isValid = false;
            }
        });
        
        // Check number ranges
        $form.find('input[type="number"]').each(function() {
            var value = parseFloat($(this).val());
            var min = parseFloat($(this).attr('min'));
            var max = parseFloat($(this).attr('max'));
            
            if (!isNaN(value)) {
                if (min !== undefined && value < min) {
                    $(this).addClass('is-invalid');
                    isValid = false;
                }
                if (max !== undefined && value > max) {
                    $(this).addClass('is-invalid');
                    isValid = false;
                }
            }
        });
        
        if (!isValid) {
            e.preventDefault();
            showNotification('Please correct the errors in the form', 'danger');
        }
    });

    // Real-time stock validation
    $('.stock-input').on('input', function() {
        var stock = parseInt($(this).val());
        var $row = $(this).closest('tr');
        
        if (stock < 10) {
            $row.addClass('table-warning');
        } else if (stock === 0) {
            $row.addClass('table-danger');
        } else {
            $row.removeClass('table-warning table-danger');
        }
    });

    // Auto-save functionality (for forms with auto-save class)
    $('.auto-save').on('change', function() {
        var $form = $(this).closest('form');
        var formData = $form.serialize();
        
        // Show saving indicator
        var $indicator = $form.find('.save-indicator');
        if ($indicator.length === 0) {
            $indicator = $('<small class="save-indicator text-muted ms-2"><i class="fas fa-save me-1"></i>Saving...</small>');
            $form.append($indicator);
        }
        
        // Simulate auto-save (replace with actual API call)
        setTimeout(function() {
            $indicator.html('<i class="fas fa-check me-1"></i>Saved');
            setTimeout(function() {
                $indicator.fadeOut();
            }, 2000);
        }, 1000);
    });

    // Keyboard shortcuts
    $(document).keydown(function(e) {
        // Ctrl+N for new item
        if (e.ctrlKey && e.keyCode === 78) {
            e.preventDefault();
            $('.btn-primary[data-bs-toggle="modal"]').first().click();
        }
        
        // Ctrl+F for search
        if (e.ctrlKey && e.keyCode === 70) {
            e.preventDefault();
            $('.search-input').first().focus();
        }
        
        // Escape to close modals
        if (e.keyCode === 27) {
            $('.modal.show').modal('hide');
        }
    });

    // Data table enhancements
    $('.data-table').each(function() {
        var $table = $(this);
        
        // Add row numbers
        $table.find('tbody tr').each(function(index) {
            $(this).find('td:first').prepend('<span class="row-number">' + (index + 1) + '. </span>');
        });
        
        // Add zebra striping
        $table.find('tbody tr:even').addClass('table-light');
    });

    // Print functionality
    $('.print-btn').click(function() {
        window.print();
    });

    // Export functionality (CSV)
    $('.export-btn').click(function() {
        var $table = $(this).closest('.card').find('table');
        var csv = tableToCSV($table);
        downloadCSV(csv, 'export.csv');
    });

    // Initialize charts if Chart.js is available
    if (typeof Chart !== 'undefined') {
        initializeCharts();
    }
});

// Utility functions
function showNotification(message, type = 'info') {
    var alertClass = 'alert-' + type;
    var iconClass = getIconClass(type);
    
    var notification = `
        <div class="alert ${alertClass} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;" role="alert">
            <i class="${iconClass} me-2"></i>${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    $('body').append(notification);
    
    // Auto-dismiss after 5 seconds
    setTimeout(function() {
        $('.alert').alert('close');
    }, 5000);
}

function getIconClass(type) {
    var icons = {
        'success': 'fas fa-check-circle',
        'danger': 'fas fa-exclamation-circle',
        'warning': 'fas fa-exclamation-triangle',
        'info': 'fas fa-info-circle'
    };
    return icons[type] || icons['info'];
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

function tableToCSV($table) {
    var csv = [];
    var rows = $table.find('tr');
    
    rows.each(function() {
        var row = [];
        $(this).find('th, td').each(function() {
            var text = $(this).text().trim();
            // Escape commas and quotes
            text = text.replace(/"/g, '""');
            if (text.includes(',') || text.includes('"') || text.includes('\n')) {
                text = '"' + text + '"';
            }
            row.push(text);
        });
        csv.push(row.join(','));
    });
    
    return csv.join('\n');
}

function downloadCSV(csv, filename) {
    var blob = new Blob([csv], { type: 'text/csv' });
    var url = window.URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

function initializeCharts() {
    // Sales chart
    var salesCtx = document.getElementById('salesChart');
    if (salesCtx) {
        new Chart(salesCtx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Sales',
                    data: [12000, 19000, 15000, 25000, 22000, 30000],
                    borderColor: '#0d6efd',
                    backgroundColor: 'rgba(13, 110, 253, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return '$' + value.toLocaleString();
                            }
                        }
                    }
                }
            }
        });
    }
    
    // Category distribution chart
    var categoryCtx = document.getElementById('categoryChart');
    if (categoryCtx) {
        new Chart(categoryCtx, {
            type: 'doughnut',
            data: {
                labels: ['Fruits & Vegetables', 'Dairy Products', 'Meat & Poultry', 'Bakery', 'Beverages'],
                datasets: [{
                    data: [30, 20, 15, 20, 15],
                    backgroundColor: [
                        '#0d6efd',
                        '#198754',
                        '#ffc107',
                        '#dc3545',
                        '#6f42c1'
                    ]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }
}

// API helper functions
function apiCall(url, method = 'GET', data = null) {
    return $.ajax({
        url: url,
        method: method,
        contentType: 'application/json',
        data: data ? JSON.stringify(data) : null
    });
}

function handleApiError(xhr, status, error) {
    var message = 'An error occurred';
    
    if (xhr.responseJSON && xhr.responseJSON.error) {
        message = xhr.responseJSON.error;
    } else if (xhr.status === 404) {
        message = 'Resource not found';
    } else if (xhr.status === 500) {
        message = 'Server error occurred';
    }
    
    showNotification(message, 'danger');
    console.error('API Error:', xhr, status, error);
}

// Local storage helpers
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
    } catch (e) {
        console.error('Failed to save to localStorage:', e);
    }
}

function loadFromLocalStorage(key) {
    try {
        var data = localStorage.getItem(key);
        return data ? JSON.parse(data) : null;
    } catch (e) {
        console.error('Failed to load from localStorage:', e);
        return null;
    }
}

// Debounce function for search
function debounce(func, wait) {
    var timeout;
    return function executedFunction() {
        var later = function() {
            clearTimeout(timeout);
            func();
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}