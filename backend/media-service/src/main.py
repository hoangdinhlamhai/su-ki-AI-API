"""
Media Service — Worker #5
Sinh ảnh bằng Banana Nano + Export infographic.
"""

from fastapi import FastAPI

app = FastAPI(
    title="Media Service",
    description="Sinh ảnh minh họa và export infographic",
    version="1.0.0",
)


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "media-service"}


@app.post("/generate-image")
async def generate_image(title: str, summary: str):
    """Sinh ảnh minh họa từ title + summary bằng Banana Nano."""
    # TODO: Implement
    # 1. Tạo prompt từ title + summary
    # 2. Gọi Banana Nano API
    # 3. Upload ảnh lên Supabase Storage
    # 4. Trả về public URL
    return {"status": "not_implemented"}


@app.post("/export-infographic")
async def export_infographic(lesson_slug: str):
    """Export infographic cho 1 bài học."""
    # TODO: Implement
    # 1. Lấy data lesson + events từ Content API
    # 2. Render infographic template
    # 3. Export PNG/PDF
    # 4. Upload lên Supabase Storage
    # 5. Trả về download URL
    return {"status": "not_implemented"}
