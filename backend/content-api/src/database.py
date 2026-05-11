from supabase import create_client, Client
from .config import get_settings


def get_supabase() -> Client:
    """Tạo Supabase client dùng chung cho tất cả modules."""
    settings = get_settings()
    return create_client(settings.supabase_url, settings.supabase_service_key)
