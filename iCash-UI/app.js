
window.onerror = function (message, source, lineno, colno, error) {
    console.error('Global error:', message, source, lineno, colno, error);
    return true;
};

window.addEventListener('unhandledrejection', function (event) {
    console.error('Unhandled promise rejection:', event.reason);
    event.preventDefault();
});

const CONFIG = {
    API_BASE_URL: 'http://localhost:8000',
    AVAILABLE_ITEMS: [
        'Apple', 'Banana', 'Bread', 'Butter', 'Cheese',
        'Chicken', 'Eggs', 'Milk', 'Orange', 'Rice'
    ]
};

const state = {
    managerToken: localStorage.getItem('icash_manager_token') || null,
    isManagerAuthenticated: false,
    currentPage: 0,
    selectedItems: [],
    isLoading: false
};

const elements = {
    appContainer: document.getElementById('appContainer'),

    managerLoginModal: document.getElementById('managerLoginModal'),
    managerLoginForm: document.getElementById('managerLoginForm'),
    managerLoginError: document.getElementById('managerLoginError'),
    closeManagerLogin: document.getElementById('closeManagerLogin'),

    serviceStatus: document.getElementById('serviceStatus'),
    managerAuthIndicator: document.getElementById('managerAuthIndicator'),
    managerLogoutBtn: document.getElementById('managerLogoutBtn'),

    navTabs: document.querySelectorAll('.nav-tab'),
    managerTab: document.querySelector('.nav-tab[data-tab="manager"]'),
    tabContents: document.querySelectorAll('.tab-content'),

    serviceHealthValue: document.getElementById('serviceHealthValue'),
    dbStatusValue: document.getElementById('dbStatusValue'),
    recentPurchasesValue: document.getElementById('recentPurchasesValue'),


    checkoutForm: document.getElementById('checkoutForm'),
    itemsGrid: document.getElementById('itemsGrid'),
    selectedCount: document.getElementById('selectedCount'),
    selectedItemsList: document.getElementById('selectedItemsList'),
    checkoutResult: document.getElementById('checkoutResult'),
    checkoutSubmit: document.getElementById('checkoutSubmit'),
    newCheckoutBtn: document.getElementById('newCheckoutBtn'),
    resultCustomerId: document.getElementById('resultCustomerId'),
    resultSupermarket: document.getElementById('resultSupermarket'),
    resultTimestamp: document.getElementById('resultTimestamp'),
    resultTotal: document.getElementById('resultTotal'),

    historyLimit: document.getElementById('historyLimit'),
    historyTableBody: document.getElementById('historyTableBody'),
    refreshHistory: document.getElementById('refreshHistory'),
    prevPage: document.getElementById('prevPage'),
    nextPage: document.getElementById('nextPage'),
    currentPage: document.getElementById('currentPage'),

    managerUniqueCount: document.getElementById('managerUniqueCount'),
    managerProductsList: document.getElementById('managerProductsList'),
    managerLoyalList: document.getElementById('managerLoyalList'),
    loyalLimit: document.getElementById('loyalLimit'),
    refreshUniqueCount: document.getElementById('refreshUniqueCount'),
    refreshManagerProducts: document.getElementById('refreshManagerProducts'),
    refreshManagerLoyal: document.getElementById('refreshManagerLoyal'),

    toastContainer: document.getElementById('toastContainer')
};


async function apiRequest(endpoint, options = {}) {
    const url = `${CONFIG.API_BASE_URL}${endpoint}`;
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };

    if (state.managerToken && options.useManagerAuth) {
        headers['Authorization'] = `Bearer ${state.managerToken}`;
    }

    try {
        const response = await fetch(url, {
            ...options,
            headers
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
            throw new Error(error.detail || `HTTP ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Unable to connect to the server. Please check if the iCash service is running.');
        }
        throw error;
    }
}

function showToast(type, title, message) {
    const icons = {
        success: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>',
        error: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="15" y1="9" x2="9" y2="15"></line><line x1="9" y1="9" x2="15" y2="15"></line></svg>',
        warning: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>',
        info: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
    };

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        ${icons[type]}
        <div class="toast-content">
            <div class="toast-title">${title}</div>
            ${message ? `<div class="toast-message">${message}</div>` : ''}
        </div>
        <button class="toast-close" onclick="this.parentElement.remove()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
        </button>
    `;

    elements.toastContainer.appendChild(toast);

    setTimeout(() => {
        if (toast.parentElement) {
            toast.style.animation = 'slideInRight 0.3s ease reverse';
            setTimeout(() => toast.remove(), 300);
        }
    }, 5000);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function showLoading(element) {
    element.innerHTML = '<div class="loading-skeleton"></div>';
}

function showEmptyState(element, message) {
    element.innerHTML = `
        <div class="empty-state">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="12" y1="8" x2="12" y2="12"></line>
                <line x1="12" y1="16" x2="12.01" y2="16"></line>
            </svg>
            <p>${message}</p>
        </div>
    `;
}


function showManagerLoginModal() {
    elements.managerLoginModal.classList.remove('hidden');
    elements.managerLoginError.classList.add('hidden');
    document.getElementById('managerUsername').focus();
}

function hideManagerLoginModal() {
    elements.managerLoginModal.classList.add('hidden');
    elements.managerLoginForm.reset();
    elements.managerLoginError.classList.add('hidden');
}

async function handleManagerLogin(event) {
    event.preventDefault();

    const username = document.getElementById('managerUsername').value;
    const password = document.getElementById('managerPassword').value;

    try {
        const formData = new URLSearchParams();
        formData.append('username', username);
        formData.append('password', password);

        const response = await fetch(`${CONFIG.API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: formData
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({ detail: 'Login failed' }));
            throw new Error(error.detail);
        }

        const data = await response.json();
        state.managerToken = data.access_token;
        state.isManagerAuthenticated = true;
        localStorage.setItem('icash_manager_token', state.managerToken);

        hideManagerLoginModal();
        updateManagerAuthUI();

        switchTab('manager');
        loadManagerData();

        showToast('success', 'Manager Access Granted', 'You now have access to manager features');

    } catch (error) {
        elements.managerLoginError.textContent = error.message;
        elements.managerLoginError.classList.remove('hidden');
    }
}

function handleManagerLogout() {
    state.managerToken = null;
    state.isManagerAuthenticated = false;
    localStorage.removeItem('icash_manager_token');

    updateManagerAuthUI();

    switchTab('dashboard');

    showToast('info', 'Manager Logged Out', 'Manager session ended');
}

function updateManagerAuthUI() {
    if (state.isManagerAuthenticated) {
        elements.managerAuthIndicator.classList.remove('hidden');
        elements.managerTab.classList.add('unlocked');
    } else {
        elements.managerAuthIndicator.classList.add('hidden');
        elements.managerTab.classList.remove('unlocked');
    }
}

async function verifyManagerToken() {
    if (!state.managerToken) return false;

    try {
        await apiRequest('/manager/customers/unique-count', { useManagerAuth: true });
        state.isManagerAuthenticated = true;
        updateManagerAuthUI();
        return true;
    } catch (error) {
        state.managerToken = null;
        state.isManagerAuthenticated = false;
        localStorage.removeItem('icash_manager_token');
        updateManagerAuthUI();
        return false;
    }
}


function switchTab(tabName) {
    if (tabName === 'manager' && !state.isManagerAuthenticated) {
        showManagerLoginModal();
        return;
    }

    elements.navTabs.forEach(tab => {
        tab.classList.toggle('active', tab.dataset.tab === tabName);
    });

    elements.tabContents.forEach(content => {
        content.classList.toggle('active', content.id === `${tabName}Tab`);
    });

    switch (tabName) {
        case 'dashboard':
            loadDashboardData();
            break;
        case 'checkout':
            initializeCheckoutForm();
            break;
        case 'history':
            loadPurchaseHistory();
            break;
        case 'manager':
            loadManagerData();
            break;
    }
}


function initializeDashboard() {
    checkServiceHealthWithRetry();
    loadDashboardData();
    initializeCheckoutForm();
}

async function checkServiceHealthWithRetry(retries = 3) {
    for (let i = 0; i < retries; i++) {
        try {
            await checkServiceHealth();
            return;
        } catch (e) {
            if (i < retries - 1) {
                await new Promise(r => setTimeout(r, 2000 * (i + 1)));
            }
        }
    }
}

async function checkServiceHealth() {
    try {
        const health = await apiRequest('/alive');
        elements.serviceStatus.classList.add('online');
        elements.serviceStatus.classList.remove('offline');
        elements.serviceStatus.querySelector('.status-text').textContent = 'Service Online';
        elements.serviceHealthValue.textContent = health.status || 'OK';
        elements.serviceHealthValue.style.color = 'var(--color-success)';

        try {
            const ping = await apiRequest('/ping');
            elements.dbStatusValue.textContent = ping.db === 'connected' ? 'Connected' : 'Disconnected';
            elements.dbStatusValue.style.color = ping.db === 'connected' ? 'var(--color-success)' : 'var(--color-error)';
        } catch {
            elements.dbStatusValue.textContent = 'Unavailable';
            elements.dbStatusValue.style.color = 'var(--color-error)';
        }
    } catch (error) {
        elements.serviceStatus.classList.add('offline');
        elements.serviceStatus.classList.remove('online');
        elements.serviceStatus.querySelector('.status-text').textContent = 'Service Offline';
        elements.serviceHealthValue.textContent = 'Offline';
        elements.serviceHealthValue.style.color = 'var(--color-error)';
        elements.dbStatusValue.textContent = 'Unavailable';
        elements.dbStatusValue.style.color = 'var(--color-error)';
    }
}

async function loadDashboardData() {
    loadRecentPurchasesCount();
}

async function loadRecentPurchasesCount() {
    try {
        const data = await apiRequest('/purchase/history?limit=100');
        elements.recentPurchasesValue.textContent = data.length || 0;
    } catch (error) {
        elements.recentPurchasesValue.textContent = '--';
    }
}




function initializeCheckoutForm() {
    state.selectedItems = [];
    updateSelectedItems();

    elements.itemsGrid.innerHTML = CONFIG.AVAILABLE_ITEMS.map(item => `
        <label class="item-option" data-item="${item}">
            <input type="checkbox" name="items" value="${item}">
            <div class="item-checkbox">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3">
                    <polyline points="20 6 9 17 4 12"></polyline>
                </svg>
            </div>
            <span class="item-name">${item}</span>
        </label>
    `).join('');

    document.querySelectorAll('.item-option').forEach(option => {
        option.addEventListener('click', (e) => {
            e.preventDefault();
            const item = option.dataset.item;
            toggleItemSelection(item, option);
        });
    });
}

function toggleItemSelection(item, element) {
    const index = state.selectedItems.indexOf(item);
    if (index > -1) {
        state.selectedItems.splice(index, 1);
        element.classList.remove('selected');
    } else {
        state.selectedItems.push(item);
        element.classList.add('selected');
    }
    updateSelectedItems();
}

function updateSelectedItems() {
    elements.selectedCount.textContent = state.selectedItems.length;

    if (state.selectedItems.length === 0) {
        elements.selectedItemsList.innerHTML = '<span style="color: var(--color-text-tertiary);">No items selected</span>';
    } else {
        elements.selectedItemsList.innerHTML = state.selectedItems.map(item => `
            <span class="selected-item-tag">${item}</span>
        `).join('');
    }
}

async function handleCheckout(event) {
    event.preventDefault();

    const supermarketId = document.getElementById('supermarketId').value;
    const userId = document.getElementById('userId').value.trim() || null;

    if (!supermarketId) {
        showToast('warning', 'Missing Information', 'Please select a supermarket');
        return;
    }

    if (state.selectedItems.length === 0) {
        showToast('warning', 'No Items', 'Please select at least one item');
        return;
    }

    elements.checkoutSubmit.disabled = true;
    elements.checkoutSubmit.innerHTML = '<span>Processing...</span>';

    try {
        const payload = {
            supermarket_id: supermarketId,
            items_list: state.selectedItems
        };

        if (userId) {
            payload.user_id = userId;
        }

        const result = await apiRequest('/purchase/checkout', {
            method: 'POST',
            body: JSON.stringify(payload)
        });

        elements.resultCustomerId.textContent = result.customer_id;
        elements.resultSupermarket.textContent = result.supermarket_id;
        elements.resultTimestamp.textContent = formatDate(result.timestamp);
        elements.resultTotal.textContent = formatCurrency(result.total_amount);

        elements.checkoutForm.classList.add('hidden');
        elements.checkoutResult.classList.remove('hidden');

        showToast('success', 'Checkout Complete', `Total: ${formatCurrency(result.total_amount)}`);

        loadDashboardData();

    } catch (error) {
        showToast('error', 'Checkout Failed', error.message);
    } finally {
        elements.checkoutSubmit.disabled = false;
        elements.checkoutSubmit.innerHTML = `
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M9 22V12h6v10M2 9l10-7 10 7v11a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9z"></path>
            </svg>
            <span>Process Checkout</span>
        `;
    }
}

function resetCheckout() {
    elements.checkoutResult.classList.add('hidden');
    elements.checkoutForm.classList.remove('hidden');
    elements.checkoutForm.reset();
    initializeCheckoutForm();
}


async function loadPurchaseHistory() {
    const limit = parseInt(elements.historyLimit.value);
    const offset = state.currentPage * limit;

    elements.historyTableBody.innerHTML = `
        <tr>
            <td colspan="4" class="loading-row">
                <div class="loading-skeleton"></div>
            </td>
        </tr>
    `;

    try {
        const data = await apiRequest(`/purchase/history?limit=${limit}&offset=${offset}`);

        if (!data || data.length === 0) {
            elements.historyTableBody.innerHTML = `
                <tr>
                    <td colspan="4" class="empty-state">
                        <p>No purchase history found</p>
                    </td>
                </tr>
            `;
            elements.nextPage.disabled = true;
            return;
        }

        elements.historyTableBody.innerHTML = data.map(purchase => `
            <tr>
                <td>
                    <span style="display: inline-flex; align-items: center; gap: 8px;">
                        <span style="width: 8px; height: 8px; background: var(--gradient-primary); border-radius: 50%;"></span>
                        ${purchase.supermarket_id}
                    </span>
                </td>
                <td style="font-size: 0.75rem; color: var(--color-text-secondary);" title="${purchase.customer_id}">${purchase.customer_id.substring(0, 8)}...</td>
                <td>${formatDate(purchase.timestamp)}</td>
                <td style="font-weight: 600; color: var(--color-success);">${formatCurrency(purchase.total_amount)}</td>
            </tr>
        `).join('');

        elements.currentPage.textContent = state.currentPage + 1;
        elements.prevPage.disabled = state.currentPage === 0;
        elements.nextPage.disabled = data.length < limit;

    } catch (error) {
        elements.historyTableBody.innerHTML = `
            <tr>
                <td colspan="4" class="empty-state">
                    <p>Failed to load history: ${error.message}</p>
                </td>
            </tr>
        `;
    }
}


async function loadManagerData() {
    if (!state.isManagerAuthenticated) {
        return;
    }

    loadUniqueCustomersCount();
    loadManagerTopProducts();
    const limit = parseInt(elements.loyalLimit.value);
    loadLoyalCustomers(limit);
}

async function loadUniqueCustomersCount() {
    try {
        const data = await apiRequest('/manager/customers/unique-count', { useManagerAuth: true });
        elements.managerUniqueCount.textContent = data.unique_customers;
    } catch (error) {
        elements.managerUniqueCount.textContent = '--';
        if (error.message.includes('401') || error.message.includes('Unauthorized')) {
            handleManagerLogout();
            showToast('error', 'Session Expired', 'Please login again as manager');
        }
    }
}

async function loadManagerTopProducts() {
    showLoading(elements.managerProductsList);

    try {
        const data = await apiRequest('/manager/products/top-selling', { useManagerAuth: true });
        const products = data.top_products || [];

        if (products.length === 0) {
            showEmptyState(elements.managerProductsList, 'No product data available');
            return;
        }

        elements.managerProductsList.innerHTML = products.map((product, index) => {
            const positionClass = index === 0 ? 'top-1' : index === 1 ? 'top-2' : index === 2 ? 'top-3' : '';
            return `
                <div class="ranking-item">
                    <div class="ranking-position ${positionClass}">${product.rank}</div>
                    <div class="ranking-details">
                        <h4>${product.name}</h4>
                        <p>Ranked #${product.rank} in sales</p>
                    </div>
                    <div class="ranking-stats">
                        <div class="count">${product.sales_count}</div>
                        <div class="label">Total Sales</div>
                    </div>
                </div>
            `;
        }).join('');

    } catch (error) {
        showEmptyState(elements.managerProductsList, 'Failed to load products');
    }
}

async function loadLoyalCustomers(limit = 10) {
    showLoading(elements.managerLoyalList);

    try {
        const data = await apiRequest(`/manager/customers/loyal?limit=${limit}`, { useManagerAuth: true });
        const customers = data.loyal_customers || [];

        if (customers.length === 0) {
            showEmptyState(elements.managerLoyalList, 'No loyal customers found');
            return;
        }

        elements.managerLoyalList.innerHTML = customers.map(customerId => `
            <div class="customer-card">
                <div class="customer-avatar">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                        <circle cx="12" cy="7" r="4"></circle>
                    </svg>
                </div>
                <div class="customer-info">
                    <p title="${customerId}">${customerId}</p>
                </div>
            </div>
        `).join('');

    } catch (error) {
        showEmptyState(elements.managerLoyalList, 'Failed to load customers');
    }
}


function initializeEventListeners() {
    elements.managerLoginForm.addEventListener('submit', handleManagerLogin);
    elements.closeManagerLogin.addEventListener('click', hideManagerLoginModal);
    elements.managerLogoutBtn.addEventListener('click', handleManagerLogout);

    elements.managerLoginModal.addEventListener('click', (e) => {
        if (e.target === elements.managerLoginModal) {
            hideManagerLoginModal();
        }
    });

    elements.navTabs.forEach(tab => {
        tab.addEventListener('click', () => switchTab(tab.dataset.tab));
    });



    elements.checkoutForm.addEventListener('submit', handleCheckout);
    elements.newCheckoutBtn.addEventListener('click', resetCheckout);

    elements.refreshHistory.addEventListener('click', () => {
        state.currentPage = 0;
        loadPurchaseHistory();
    });
    elements.historyLimit.addEventListener('change', () => {
        state.currentPage = 0;
        loadPurchaseHistory();
    });
    elements.prevPage.addEventListener('click', () => {
        if (state.currentPage > 0) {
            state.currentPage--;
            loadPurchaseHistory();
        }
    });
    elements.nextPage.addEventListener('click', () => {
        state.currentPage++;
        loadPurchaseHistory();
    });

    elements.refreshUniqueCount.addEventListener('click', loadUniqueCustomersCount);
    elements.refreshManagerProducts.addEventListener('click', loadManagerTopProducts);
    elements.refreshManagerLoyal.addEventListener('click', () => {
        const limit = parseInt(elements.loyalLimit.value);
        loadLoyalCustomers(limit);
    });
    elements.loyalLimit.addEventListener('change', () => {
        const limit = parseInt(elements.loyalLimit.value);
        loadLoyalCustomers(limit);
    });

    setInterval(checkServiceHealth, 30000);
}


document.addEventListener('DOMContentLoaded', async () => {
    try {
        initializeEventListeners();

        initializeDashboard();

        if (state.managerToken) {
            await verifyManagerToken();
        }
    } catch (error) {
        console.error('Application initialization error:', error);
        const container = document.getElementById('appContainer');
        if (container) {
            container.innerHTML = `
                <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:60vh;text-align:center;padding:2rem;">
                    <h2 style="color:var(--color-text-primary);margin-bottom:1rem;">Unable to initialize application</h2>
                    <p style="color:var(--color-text-secondary);margin-bottom:1.5rem;">The backend service may still be starting up. Please wait a moment and try again.</p>
                    <button onclick="location.reload()" style="padding:0.75rem 2rem;border-radius:12px;border:none;background:var(--gradient-primary);color:white;font-weight:600;cursor:pointer;">Retry</button>
                </div>
            `;
        }
    }
});
