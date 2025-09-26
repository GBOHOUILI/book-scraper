# backend/supabase_test.py
from supabase import create_client, Client
import os
from dotenv import load_dotenv
from scraper import scrape_books

load_dotenv()
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_ANON_KEY")
supabase: Client = create_client(supabase_url, supabase_key)

def insert_books_to_supabase(books):
    for book in books:
        data = {
            "title": book["title"],
            "price": book["price"],
            "availability": book["availability"],
            "rating": book["rating"],
            "image_url": book["image_url"]
        }
        try:
            response = supabase.table("books").insert(data).execute()
            print(f"Inséré : {book['title']}")
        except Exception as e:
            print(f"Erreur pour {book['title']} : {str(e)}")

if __name__ == "__main__":
    books = scrape_books()
    print(f"{len(books)} livres trouvés")
    insert_books_to_supabase(books)
    response = supabase.table("books").select("*").execute()
    print(f"Livres dans la table : {len(response.data)}")
    for book in response.data:
        print(book)