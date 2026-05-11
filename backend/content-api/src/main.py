from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .modules.education.router import router as education_router
from .modules.figures.router import router as figures_router
from .modules.sites.router import router as sites_router
from .modules.timeline.router import router as timeline_router

app = FastAPI(
    title="Sử Ký Toàn Thư API",
    description="API phục vụ dữ liệu lịch sử Việt Nam",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(education_router, prefix="/api/education", tags=["Education"])
app.include_router(figures_router, prefix="/api/figures", tags=["Figures"])
app.include_router(sites_router, prefix="/api/sites", tags=["Sites"])
app.include_router(timeline_router, prefix="/api/timeline", tags=["Timeline"])


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": "content-api"}
