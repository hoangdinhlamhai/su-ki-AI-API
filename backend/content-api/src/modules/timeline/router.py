from fastapi import APIRouter
from ...database import get_supabase

router = APIRouter()


@router.get("/")
async def get_timelines():
    """Lấy danh sách các thời kỳ lịch sử."""
    supabase = get_supabase()
    result = supabase.table("time_line").select("*").order("sort_order").execute()
    return result.data


@router.get("/{slug}")
async def get_timeline_detail(slug: str):
    """Lấy chi tiết 1 thời kỳ kèm danh sách detail."""
    supabase = get_supabase()
    timeline = (
        supabase.table("time_line")
        .select("*")
        .eq("slug", slug)
        .single()
        .execute()
    )
    details = (
        supabase.table("time_line_detail")
        .select("*")
        .eq("time_line_id", timeline.data["id"])
        .order("created_at")
        .execute()
    )
    return {**timeline.data, "details": details.data}


@router.get("/{slug}/details")
async def get_timeline_details(slug: str):
    """Lấy danh sách chi tiết của 1 thời kỳ."""
    supabase = get_supabase()
    timeline = (
        supabase.table("time_line")
        .select("id")
        .eq("slug", slug)
        .single()
        .execute()
    )
    result = (
        supabase.table("time_line_detail")
        .select("*")
        .eq("time_line_id", timeline.data["id"])
        .order("created_at")
        .execute()
    )
    return result.data
