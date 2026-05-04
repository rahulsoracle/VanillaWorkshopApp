/* main.js – Handles SPA‑like interactions using Fetch API */

document.addEventListener('DOMContentLoaded', () => {
    const path = window.location.pathname;

    // Global helpers ---------------------------------------------------------
    const showToast = (message, type = 'info') => {
        const toastEl = document.getElementById('toast');
        const bodyEl = document.getElementById('toast-body');
        bodyEl.textContent = message;
        toastEl.classList.remove('text-bg-success', 'text-bg-danger', 'text-bg-info');
        if (type === 'success') toastEl.classList.add('text-bg-success');
        else if (type === 'error') toastEl.classList.add('text-bg-danger');
        else toastEl.classList.add('text-bg-info');
        const toast = new bootstrap.Toast(toastEl);
        toast.show();
    };

    const apiFetch = (url, options = {}) => {
        const defaults = {
            credentials: 'same-origin',
            headers: {
                'Content-Type': 'application/json',
            },
        };
        return fetch(url, Object.assign(defaults, options)).then(res => {
            if (!res.ok) return res.json().then(err => Promise.reject(err));
            return res.json();
        });
    };

    // Authentication ---------------------------------------------------------
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', e => {
            e.preventDefault();
            const username = document.getElementById('username-input').value.trim();
            if (!username) return;
            apiFetch('/api/login', {
                method: 'POST',
                body: JSON.stringify({ username })
            })
                .then(() => {
                    showToast('Logged in successfully', 'success');
                    setTimeout(() => location.reload(), 1000);
                })
                .catch(err => showToast(err.error || 'Login failed', 'error'));
        });
    }

    const logoutLink = document.getElementById('logout-link');
    if (logoutLink) {
        logoutLink.addEventListener('click', e => {
            e.preventDefault();
            apiFetch('/api/logout', { method: 'POST' })
                .then(() => {
                    showToast('Logged out', 'success');
                    setTimeout(() => location.reload(), 500);
                })
                .catch(err => showToast(err.error || 'Logout failed', 'error'));
        });
    }

    // Home page --------------------------------------------------------------
    if (path === '/' || path === '/index.html') {
        const grid = document.getElementById('products-grid');
        const searchInput = document.getElementById('search-input');

        const renderProducts = products => {
            grid.innerHTML = '';
            products.forEach(p => {
                const col = document.createElement('div');
                col.className = 'col-md-4 mb-4';
                col.innerHTML = `
                <div class="card h-100">
                    <img src="${p.image_url}" class="card-img-top" alt="${p.name}">
                    <div class="card-body d-flex flex-column">
                        <h5 class="card-title">${p.name}</h5>
                        <p class="card-text text-muted">$${p.price.toFixed(2)}</p>
                        <p class="card-text">Rating: ${'⭐'.repeat(Math.round(p.rating))}</p>
                        <p class="card-text flex-grow-1">${p.description.substring(0, 80)}...</p>
                        <div class="mt-2">
                            <a href="/product/${p.id}" class="btn btn-outline-primary btn-sm me-2">View Details</a>
                            <button class="btn btn-success btn-sm buy-now-btn" data-id="${p.id}">Buy Now</button>
                        </div>
                    </div>
                </div>`;
                grid.appendChild(col);
            });

            // Attach buy‑now handlers
            document.querySelectorAll('.buy-now-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    apiFetch('/api/buy-now', {
                        method: 'POST',
                        body: JSON.stringify({ product_id: +btn.dataset.id, quantity: 1 })
                    })
                        .then(res => showToast(`Order #${res.order_id} placed`, 'success'))
                        .catch(err => showToast(err.error || 'Purchase failed', 'error'));
                });
            });
        };

        const loadProducts = (search = '') => {
            let url = '/api/products';
            if (search) url += `?search=${encodeURIComponent(search)}`;
            apiFetch(url).then(renderProducts).catch(err => showToast(err.error || 'Failed to load products', 'error'));
        };

        loadProducts();

        if (searchInput) {
            let timeout;
            searchInput.addEventListener('input', () => {
                clearTimeout(timeout);
                timeout = setTimeout(() => loadProducts(searchInput.value.trim()), 300);
            });
        }
        const searchBtn = document.getElementById('search-btn');
        if (searchBtn) {
            searchBtn.addEventListener('click', () => {
                if (searchInput) {
                    loadProducts(searchInput.value.trim());
                }
            });
        }
    }

    // Product Detail page ----------------------------------------------------
    if (path.startsWith('/product/')) {
        const pid = parseInt(document.body.dataset.productId || window.location.pathname.split('/').pop());
        const img = document.getElementById('product-image');
        const nameEl = document.getElementById('product-name');
        const priceEl = document.getElementById('product-price');
        const ratingEl = document.getElementById('product-rating');
        const descEl = document.getElementById('product-description');

        apiFetch(`/api/products/${pid}`).then(p => {
            img.src = p.image_url;
            nameEl.textContent = p.name;
            priceEl.textContent = `$${p.price.toFixed(2)}`;
            ratingEl.textContent = `Rating: ${'⭐'.repeat(Math.round(p.rating))}`;
            descEl.textContent = p.description;
        }).catch(err => showToast(err.error || 'Product not found', 'error'));

        // Load feedback
        const feedbackList = document.getElementById('feedback-list');
        const loadFeedback = () => {
            apiFetch(`/api/feedback/${pid}`).then(list => {
                feedbackList.innerHTML = '';
                if (list.length === 0) {
                    feedbackList.innerHTML = '<p class="text-muted">No reviews yet.</p>';
                    return;
                }
                list.forEach(fb => {
                    const div = document.createElement('div');
                    div.className = 'mb-2';
                    div.innerHTML = `
                        <strong>${fb.username}</strong> – ${'⭐'.repeat(fb.rating)}<br>
                        <small class="text-muted">${new Date(fb.created_at).toLocaleString()}</small>
                        <p>${fb.comment}</p>`;
                    feedbackList.appendChild(div);
                });
            }).catch(err => showToast(err.error || 'Failed to load feedback', 'error'));
        };
        loadFeedback();

        // Buy now from detail page
        const buyNowBtn = document.getElementById('buy-now-btn');
        if (buyNowBtn) {
            buyNowBtn.addEventListener('click', () => {
                const qty = Math.max(1, parseInt(document.getElementById('quantity-input').value));
                apiFetch('/api/buy-now', {
                    method: 'POST',
                    body: JSON.stringify({ product_id: pid, quantity: qty })
                })
                    .then(res => showToast(`Order #${res.order_id} placed`, 'success'))
                    .catch(err => showToast(err.error || 'Purchase failed', 'error'));
            });
        }

        // Submit feedback
        const feedbackForm = document.getElementById('feedback-form');
        if (feedbackForm) {
            feedbackForm.addEventListener('submit', e => {
                e.preventDefault();
                const rating = document.getElementById('rating-select').value;
                const comment = document.getElementById('comment-text').value.trim();
                if (!rating || !comment) {
                    showToast('All fields are required', 'error');
                    return;
                }
                apiFetch('/api/feedback', {
                    method: 'POST',
                    body: JSON.stringify({ product_id: pid, rating: +rating, comment })
                })
                    .then(() => {
                        showToast('Feedback submitted', 'success');
                        feedbackForm.reset();
                        loadFeedback();
                    })
                    .catch(err => showToast(err.error || 'Failed to submit feedback', 'error'));
            });
        }
    }

    // Orders page -------------------------------------------------------------
    if (path.startsWith('/orders')) {
        const tbody = document.querySelector('#orders-table tbody');
        apiFetch('/api/orders')
            .then(orders => {
                tbody.innerHTML = '';
                orders.forEach(o => {
                    const row = document.createElement('tr');
                    const itemsHtml = o.items.map(i => `${i.name} ×${i.quantity}`).join('<br>');
                    row.innerHTML = `
                        <td>${o.id}</td>
                        <td>${new Date(o.created_at).toLocaleString()}</td>
                        <td>${o.status}</td>
                        <td>${itemsHtml}</td>
                        <td>${o.total.toFixed(2)}</td>`;
                    tbody.appendChild(row);
                });
            })
            .catch(err => showToast(err.error || 'Failed to load orders', 'error'));
    }

    // Feedback page -----------------------------------------------------------
    if (path.startsWith('/feedback')) {
        const productSelect = document.getElementById('product-select');
        // Populate product dropdown
        apiFetch('/api/products')
            .then(products => {
                products.forEach(p => {
                    const opt = document.createElement('option');
                    opt.value = p.id;
                    opt.textContent = p.name;
                    productSelect.appendChild(opt);
                });
            })
            .catch(err => showToast('Failed to load products', 'error'));

        const feedbackForm = document.getElementById('feedback-form');
        if (feedbackForm) {
            feedbackForm.addEventListener('submit', e => {
                e.preventDefault();
                const productId = productSelect.value;
                const rating = document.getElementById('rating-select').value;
                const comment = document.getElementById('comment-text').value.trim();
                if (!productId || !rating || !comment) {
                    showToast('All fields are required', 'error');
                    return;
                }
                apiFetch('/api/feedback', {
                    method: 'POST',
                    body: JSON.stringify({
                        product_id: +productId,
                        rating: +rating,
                        comment
                    })
                })
                    .then(() => {
                        showToast('Feedback submitted', 'success');
                        feedbackForm.reset();
                    })
                    .catch(err => showToast(err.error || 'Failed to submit feedback', 'error'));
            });
        }
    }
});