from fastapi import APIRouter
from ...database import get_supabase

router = APIRouter()


@router.get("/")
async def get_sites(featured: bool = None):
    """Lấy danh sách di tích lịch sử."""
    supabase = get_supabase()
    query = supabase.table("historical_sites").select("*")
    if featured is not None:
        query = query.eq("is_featured", featured)
    result = query.order("sort_order").execute()
    return result.data


@router.get("/{slug}")
async def get_site_detail(slug: str):
    """Lấy chi tiết 1 di tích."""
    supabase = get_supabase()
    result = (
        supabase.table("historical_sites")
        .select("*")
        .eq("slug", slug)
        .single()
        .execute()
    )
    return result.data


@router.get("/{slug}/events")
async def get_site_events(slug: str):
    """Lấy các sự kiện liên quan đến di tích."""
    supabase = get_supabase()
    site = (
        supabase.table("historical_sites")
        .select("id")
        .eq("slug", slug)
        .single()
        .execute()
    )
    result = (
        supabase.table("site_events")
        .select("*, timeline_events(*)")
        .eq("site_id", site.data["id"])
        .execute()
    )
    return result.data
