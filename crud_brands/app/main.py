from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import brands, status

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Brands CRUD API",
    description="API REST para gestión de marcas - Proyecto SENA",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


templates = Jinja2Templates(directory="templates")

app.include_router(brands.router, prefix="/api/brands", tags=["Brands"])
app.include_router(status.router, prefix="/api/status", tags=["Status"])


@app.get("/", include_in_schema=False)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
