from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from scraper import scrape_books
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_ANON_KEY")
supabase: Client = create_client(supabase_url, supabase_key)

app = FastAPI(title="Books Scraper API")

# Ajouter CORS pour Nuxt
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI! Le backend est prêt."}

@app.get("/scrape")
async def scrape(pages: int = 1):
    try:
        books = scrape_books(pages=pages)
        inserted_count = 0
        
        for book in books:
            data = {
                "title": book["title"],
                "price": book["price"],
                "availability": book["availability"],
                "rating": book["rating"],
                "image_url": book["image_url"]
            }
            try:
                supabase.table("books").insert(data).execute()
                inserted_count += 1
            except Exception as e:
                if "duplicate key value violates unique constraint" in str(e):
                    continue
                else:
                    raise e
        
        return {"status": "success", "books_scraped": len(books), "books_inserted": inserted_count, "pages_scraped": pages}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/books")
async def get_books():
    try:
        response = supabase.table("books").select("*").execute()
        return {"status": "success", "books": response.data}
    except Exception as e:
        return {"status": "error", "message": str(e)}