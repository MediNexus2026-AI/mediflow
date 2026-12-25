from supabase import create_client
from backend.app.config import SUPABASE_URL, SUPABASE_KEY

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing from .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)