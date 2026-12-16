from fastapi import APIRouter, HTTPException
from typing import List, Dict

router = APIRouter(prefix="/api/products", tags=["products"])

# Имитация базы данных продуктов (в памяти)
products_db = [
    {"id": 1, "name": "Вишня", "price": 10.99, "image": "/static/images/product1.jpg"},
    {"id": 2, "name": "Груша", "price": 20.50, "image": "/static/images/product2.jpg"}
]

# Возвращает список всех продуктов в формате JSON
@router.get("/", response_model=List[Dict])
async def get_products():
    return products_db

# Возвращает продукт по указанному ID или 404 ошибку, если продукт не найден
@router.get("/{product_id}", response_model=Dict)
async def get_product(product_id: int):
    product = next((p for p in products_db if p["id"] == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# Создает новый продукт на основе переданных данных и возвращает созданный продукт
# Автоматически генерирует новый ID и устанавливает изображение по умолчанию
@router.post("/", response_model=Dict)
async def create_product(product: Dict):
    new_id = max(p["id"] for p in products_db) + 1 if products_db else 1
    new_product = {
        "id": new_id,
        "name": product["name"],
        "price": product["price"],
        "image": "/static/images/placeholder.jpg"
    }
    products_db.append(new_product)
    return new_product

# Обновляет данные продукта по указанному ID и возвращает обновленный продукт
# Возвращает 404 ошибку, если продукт не найден
@router.put("/{product_id}", response_model=Dict)
async def update_product(product_id: int, product: Dict):
    index = next((i for i, p in enumerate(products_db) if p["id"] == product_id), None)
    if index is None:
        raise HTTPException(status_code=404, detail="Product not found")

    products_db[index]["name"] = product["name"]
    products_db[index]["price"] = product["price"]
    return products_db[index]

# Удаляет продукт по указанному ID и возвращает сообщение об успешном удалении
@router.delete("/{product_id}")
async def delete_product(product_id: int):
    global products_db
    products_db = [p for p in products_db if p["id"] != product_id]
    return {"message": "Product deleted"}