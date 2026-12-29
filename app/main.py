# fastapi
from fastapi import FastAPI, Request

# seguridad (corss, middlewares)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# rate limiter
from slowapi import _rate_limit_exceeded_handler  # el handler del error
from slowapi.errors import RateLimitExceeded  # el tipo de error especifico

# variables de entorno
from app.config import Settings
from app.limiter import limiter

# routers
from app.routers import orders, products, users  # fastapi

# instanciamos settings
settings = Settings()

# instanciamos la app con docs sin respuesta
app = FastAPI(
    docs_url=None if settings.ENVIRONMENT == "production" else "/docs",
    redoc_url=None if settings.ENVIRONMENT == "production" else "/redoc",
    openapi_url=None if settings.ENVIRONMENT == "production" else "/openapi.json",
)
otra_var = "gola"

# le agregamos a la app el limitador
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded, _rate_limit_exceeded_handler
)  # se para el handler y el tipo de error que arrojara la app en caso de que se llegue al limite


"""
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
"""

"""
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")
"""
# ------------------------- Logica middleware ----------------------------------


@app.middleware("http")
async def log_and_security_middleware(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"

    # Falta HSTS (se pasa en prod)
    if settings.ENVIRONMENT == "production":
        response.headers["Strict-Transport-Security"] = (
            "max-age=31536000; includeSubDomains"
        )

    return response


# añadir la utilidad de trusted host

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS,
)

# ojo, corsmiddleware va al final
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Process-Time", "X-Request-ID", "HX-Redirect", "HX-Trigger"],
)


# ------------------------------ logica routing enpoints ------------------------------

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
