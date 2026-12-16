# Элитный Магазин

Небольшой учебный интернет-магазин на FastAPI: каталог товаров, добавление в корзину,
«недавно просмотренные» и страница корзины. Данные хранятся в памяти, корзина — в сессии браузера.

## Что где находится

- `main.py` — точка входа: создание FastAPI-приложения, подключение статики, шаблонов и роутеров.
- `app/products/router.py` — API товаров (`/api/products`).
- `app/cart.py` — API корзины (`/cart/...`).
- `templates/` — HTML-шаблоны Jinja2 (`base.html`, `index.html`, `cart.html`).
- `static/` — стили, скрипты и изображения товаров.

## Запуск

Откройте PowerShell в папке проекта:

```powershell
cd C:\Users\olga\Downloads\aaa
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

После запуска откройте в браузере:

- главная страница — http://localhost:8001
- корзина — http://localhost:8001/cart
- документация API — http://localhost:8001/docs

Остановить сервер: `Ctrl+C` в терминале.

### Альтернатива: классическая активация окружения

```powershell
.\.venv\Scripts\Activate.ps1
python main.py
```

Если PowerShell запрещает запуск скриптов активации, используйте вариант с прямым вызовом
`.\.venv\Scripts\python.exe main.py` выше.

## Важно

- Товары и корзина хранятся в памяти/сессии, поэтому после перезапуска сервера они сбрасываются.
- Виртуальное окружение `.venv` создано на Python 3.13. Старое нерабочее окружение сохранено
  в `.venv-broken` и для работы не используется.
