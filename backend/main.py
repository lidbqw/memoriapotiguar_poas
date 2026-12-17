from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.responses import FileResponse

from app.config import settings
from app.api.admin import router as admin_router
from app.api.auth import router as auth_router
from app.api.content import router as content_router
from app.api.users import router as users_router

BASE_DIR = Path(__file__).resolve().parent.parent
IMG_DIR = BASE_DIR / "img"
FRONTEND_BUILD_DIR = BASE_DIR / "frontend" / "build"

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
)

# Add CORS middleware first
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else [settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/img", StaticFiles(directory=IMG_DIR), name="img")

# Include API routers under the API prefix
app.include_router(auth_router, prefix=settings.api_prefix)
app.include_router(users_router, prefix=settings.api_prefix)
app.include_router(admin_router, prefix=settings.api_prefix)
app.include_router(content_router, prefix=settings.api_prefix)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


if FRONTEND_BUILD_DIR.exists():
    assets_dir = FRONTEND_BUILD_DIR / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def frontend_spa(full_path: str):
        requested_file = (FRONTEND_BUILD_DIR / full_path).resolve()
        if requested_file.is_relative_to(FRONTEND_BUILD_DIR) and requested_file.is_file():
            return FileResponse(requested_file)
        return FileResponse(FRONTEND_BUILD_DIR / "index.html")
else:
    @app.get("/")
    def root():
        return {"message": settings.app_name, "status": "ok"}

