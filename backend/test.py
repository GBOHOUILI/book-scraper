# backend/test_insert.py
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_ANON_KEY")
supabase: Client = create_client(supabase_url, supabase_key)

data = {
    "title": "Test Book",
    "price": 10.99,
    "availability": "In stock",
    "rating": "Five",
    "image_url": "https://example.com/test.jpg"
}
response = supabase.table("books").insert(data).execute()
print(response.data)