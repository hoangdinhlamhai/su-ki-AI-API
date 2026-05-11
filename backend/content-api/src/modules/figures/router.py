from fastapi import APIRouter
from ...database import get_supabase

router = APIRouter()


@router.get("/")
async def get_figures(featured: bool = None):
    """Lấy danh sách nhân vật lịch sử."""
    supabase = get_supabase()
    query = supabase.table("historical_figures").select("*")
    if featured is not None:
        query = query.eq("is_featured", featured)
    result = query.order("sort_order").execute()
    return result.data


@router.get("/{slug}")
async def get_figure_detail(slug: str):
    """Lấy chi tiết 1 nhân vật."""
    supabase = get_supabase()
    result = (
        supabase.table("historical_figures")
        .select("*")
        .eq("slug", slug)
        .single()
        .execute()
    )
    return result.data


@router.get("/{slug}/events")
async def get_figure_events(slug: str):
    """Lấy các sự kiện liên quan đến nhân vật."""
    supabase = get_supabase()
    figure = (
        supabase.table("historical_figures")
        .select("id")
        .eq("slug", slug)
        .single()
        .execute()
    )
    result = (
        supabase.table("figure_events")
        .select("*, timeline_events(*)")
        .eq("figure_id", figure.data["id"])
        .execute()
    )
    return result.data
