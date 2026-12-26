from fastapi import FastAPI, Request
from app.routers import users,products,orders
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from app.config import Settings
'''
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
'''
settings = Settings()


app = FastAPI(docs_url=None if settings.ENVIRONMENT == "production" else "/docs"
              ,redoc_url=None if settings.ENVIRONMENT == "production" else "/redoc"
              ,openapi_url=None if settings.ENVIRONMENT == "production" else "/openapi.json",)

'''
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")
'''
#------------------------- Logica middleware ----------------------------------

@app.middleware("http")
async def log_and_security_middleware(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"

    # Falta HSTS (se pasa en prod)
    if settings.ENVIRONMENT == "production":
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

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


#------------------------------ logica routing enpoints ------------------------------

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)






