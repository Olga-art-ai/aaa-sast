from fastapi import APIRouter, Request, HTTPException

router = APIRouter(prefix="/cart", tags=["cart"])

# Добавляет товар в корзину и обновляет список последних просмотренных товаров
# Возвращает сообщение об успешном добавлении
@router.post("/add/{item_id}")
async def add_to_cart(request: Request, item_id: int):
    # Обновляем корзину
    cart = request.session.get("cart", [])  #Получаем текущую корзину из сессии
    cart.append(item_id)# Добавляем новый ID товара
    request.session["cart"] = cart # Сохраняем обновлённую корзину

    # Обновляем последние просмотренные
    last_viewed = request.session.get("last_viewed", [])
    if item_id in last_viewed:
        last_viewed.remove(item_id)
    last_viewed.insert(0, item_id)
    if len(last_viewed) > 3:  # Ограничиваем количество
        last_viewed = last_viewed[:3]
    request.session["last_viewed"] = last_viewed

    return {"message": "Товар добавлен в корзину"}

# Возвращает текущее состояние корзины и список последних просмотренных товаров
@router.get("/view")
async def view_cart(request: Request):
    return {
        "cart": request.session.get("cart", []),
        "last_viewed": request.session.get("last_viewed", [])
    }

# Возвращает только список последних просмотренных товаров
@router.get("/last_viewed")
async def get_last_viewed(request: Request):
    return {"last_viewed": request.session.get("last_viewed", [])}

# Удаляет товар из корзины по его ID
# Возвращает сообщение об успешном удалении или 404 ошибку, если товар не найден
@router.delete("/remove/{item_id}")
async def remove_from_cart(request: Request, item_id: int):
    cart = request.session.get("cart", [])
    if item_id in cart:
        cart.remove(item_id)
        request.session["cart"] = cart
        return {"message": f"Товар {item_id} удален"}
    raise HTTPException(status_code=404, detail="Товар не найден в корзине")

# Полностью очищает корзину
# Возвращает сообщение об успешной очистке
@router.post("/clear")
async def clear_cart(request: Request):
    request.session.pop("cart", None)
    return {"message": "Корзина очищена"}