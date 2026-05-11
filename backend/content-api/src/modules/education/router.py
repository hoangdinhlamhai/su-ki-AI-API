from fastapi import APIRouter
from ...database import get_supabase

router = APIRouter()


@router.get("/classes")
async def get_classes():
    """Lấy danh sách khối lớp."""
    supabase = get_supabase()
    result = supabase.table("class").select("*").order("sort_order").execute()
    return result.data


@router.get("/classes/{slug}")
async def get_class_by_slug(slug: str):
    """Lấy thông tin 1 khối lớp theo slug."""
    supabase = get_supabase()
    result = supabase.table("class").select("*").eq("slug", slug).single().execute()
    return result.data


@router.get("/classes/{class_slug}/lessons")
async def get_lessons(class_slug: str):
    """Lấy danh sách bài học theo khối lớp."""
    supabase = get_supabase()
    # Lấy class_id từ slug
    cls = supabase.table("class").select("id").eq("slug", class_slug).single().execute()
    result = (
        supabase.table("lessons")
        .select("*")
        .eq("class_id", cls.data["id"])
        .order("sort_order")
        .execute()
    )
    return result.data


@router.get("/lessons/{lesson_slug}/events")
async def get_events(lesson_slug: str):
    """Lấy danh sách sự kiện theo bài học."""
    supabase = get_supabase()
    lesson = (
        supabase.table("lessons").select("id").eq("slug", lesson_slug).single().execute()
    )
    result = (
        supabase.table("timeline_events")
        .select("*")
        .eq("lesson_id", lesson.data["id"])
        .order("sort_order")
        .execute()
    )
    return result.data


@router.get("/events/{event_slug}")
async def get_event_detail(event_slug: str):
    """Lấy chi tiết 1 sự kiện."""
    supabase = get_supabase()
    result = (
        supabase.table("timeline_events")
        .select("*")
        .eq("slug", event_slug)
        .single()
        .execute()
    )
    return result.data
