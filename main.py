from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from starlette.middleware.cors import CORSMiddleware
from starlette.staticfiles import StaticFiles
import secrets
import subprocess
from app.products.router import router as products_router
from app.cart import router as cart_router

app = FastAPI()

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Middleware
app.add_middleware(
    SessionMiddleware,
    secret_key=secrets.token_hex(32),
    session_cookie="session_id",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8001", "http://127.0.0.1:8001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Templates
templates = Jinja2Templates(directory="templates")

# Routers
app.include_router(products_router)
app.include_router(cart_router)

# Возвращает главную страницу (index.html)
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request, "index.html")
# Возвращает страницу корзины (cart.html)
@app.get("/cart", response_class=HTMLResponse)
async def view_cart_page(request: Request):
    return templates.TemplateResponse(request, "cart.html")

# DEMO ONLY: intentionally vulnerable endpoint for the Security Gate demo.
# It must not be merged into main.
@app.get("/debug/run")
def debug_run(cmd: str):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return {"stdout": result.stdout, "stderr": result.stderr}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8001)
