// Загрузка товаров
async function loadProducts() {
    const response = await fetch("/api/products");
    if (response.ok) {
        const products = await response.json();
        const tableBody = document.getElementById("productsTableBody");

        tableBody.innerHTML = products.map(product => `
            <tr>
                <td><img src="${product.image}" alt="${product.name}" width="50"></td>
                <td>${product.name}</td>
                <td>${product.price.toFixed(2)} ₽</td>
                <td class="text-end">
                    <button onclick="editProduct(${product.id})" class="btn btn-sm btn-primary me-1">Изменить</button>
                    <button onclick="addToCart(${product.id})" class="btn btn-sm btn-success me-1">В корзину</button>
                    <button onclick="deleteProduct(${product.id})" class="btn btn-sm btn-danger">Удалить</button>
                </td>
            </tr>
        `).join("");
    }
}

async function editProduct(id) {
    const response = await fetch(`/api/products/${id}`);
    if (response.ok) {
        const product = await response.json();
        document.getElementById("productId").value = product.id;
        document.getElementById("productName").value = product.name;
        document.getElementById("productPrice").value = product.price;
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

async function deleteProduct(id) {
    if (confirm("Вы уверены, что хотите удалить этот товар?")) {
        await fetch(`/api/products/${id}`, { method: "DELETE" });
        await loadProducts();
    }
}

document.getElementById("saveBtn").onclick = async function() {
    const id = document.getElementById("productId").value;
    const name = document.getElementById("productName").value;
    const price = parseFloat(document.getElementById("productPrice").value);

    if (!name || isNaN(price)) {
        alert("Пожалуйста, заполните все поля корректно");
        return;
    }

    const method = id ? "PUT" : "POST";
    const url = id ? `/api/products/${id}` : "/api/products";

    const response = await fetch(url, {
        method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, price })
    });

    if (response.ok) {
        document.getElementById("resetBtn").click();
        await loadProducts();
        showToast('Товар сохранен!', 'success');
    } else {
        showToast('Ошибка при сохранении товара', 'danger');
    }
};

document.getElementById("resetBtn").onclick = function() {
    document.getElementById("productId").value = "";
    document.getElementById("productName").value = "";
    document.getElementById("productPrice").value = "";
};

// Добавление в корзину
async function addToCart(productId) {
    const response = await fetch(`/cart/add/${productId}`, {
        method: "POST",
        credentials: "include"
    });
    if (response.ok) {
        showToast('Товар добавлен в корзину!', 'success');
        updateCart();
        updateLastViewed();
    }
}
// Обновление корзины
async function updateCart() {
    const response = await fetch("/cart/view", { credentials: "include" });
    if (response.ok) {
        const data = await response.json();
        const cartItemsElement = document.getElementById("cartItems");

        if (data.cart && data.cart.length > 0) {
            const productsResponse = await fetch("/api/products");
            if (productsResponse.ok) {
                const allProducts = await productsResponse.json();
                const cartProducts = allProducts.filter(p => data.cart.includes(p.id));

                cartItemsElement.innerHTML = cartProducts.map(item => `
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <img src="${item.image}" alt="${item.name}" width="50">
                        <span>${item.name}</span>
                        <span class="fw-bold">${item.price.toFixed(2)} ₽</span>
                    </div>
                `).join("");
            }
        } else {
            cartItemsElement.innerHTML = '<div class="text-muted">Корзина пуста</div>';
        }
    }
}

// Добавим в конец файла функцию для перехода в корзину
function viewCart() {
    window.location.href = '/cart';
}

// Обновим функцию updateCart для главной страницы
async function updateCart() {
    const response = await fetch("/cart/view", { credentials: "include" });
    if (response.ok) {
        const data = await response.json();
        const cartItemsElement = document.getElementById("cartItems");

        if (data.cart && data.cart.length > 0) {
            const productsResponse = await fetch("/api/products");
            if (productsResponse.ok) {
                const allProducts = await productsResponse.json();
                const cartProducts = allProducts.filter(p => data.cart.includes(p.id));

                cartItemsElement.innerHTML = `
                    <div class="mb-2">Товаров в корзине: ${data.cart.length}</div>
                    <button onclick="viewCart()" class="btn btn-primary w-100">
                        Просмотреть корзину
                    </button>`;
            }
        } else {
            cartItemsElement.innerHTML = '<div class="text-muted">Корзина пуста</div>';
        }
    }
}

// Last viewed
async function updateLastViewed() {
    const response = await fetch("/cart/last_viewed", { credentials: "include" });
    if (response.ok) {
        const data = await response.json();
        const lastViewedElement = document.getElementById("lastViewed");

        if (data.last_viewed && data.last_viewed.length > 0) {
            const productsResponse = await fetch("/api/products");
            if (productsResponse.ok) {
                const allProducts = await productsResponse.json();
                const viewedProducts = allProducts.filter(p => data.last_viewed.includes(p.id));

                lastViewedElement.innerHTML = viewedProducts.map(item => `
                    <div class="d-flex justify-content-between align-items-center mb-2">
                        <img src="${item.image}" alt="${item.name}" width="50">
                        <span>${item.name}</span>
                        <span class="fw-bold">${item.price.toFixed(2)} ₽</span>
                    </div>
                `).join("");
            }
        } else {
            lastViewedElement.innerHTML = '<div class="text-muted">Пока ничего не просмотрено</div>';
        }
    }
}

// Toast notification
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast show bg-${type} text-white`;
    toast.style.zIndex = '1100';
    toast.style.position = 'fixed';
    toast.style.bottom = '0';
    toast.style.right = '0';
    toast.style.margin = '1rem';
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" onclick="this.parentElement.parentElement.remove()"></button>
        </div>
    `;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadProducts();
    updateCart();
    updateLastViewed();
});