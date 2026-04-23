from src.model import RecommendEngine
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book Recommendation API")
engine = RecommendEngine()

class filter(BaseModel):
    book: str

@app.get("/")
async def home():
    return {"message": "API is online! Go to /docs to test it, or use /recommend/{book_name}"}

@app.post("/predict/")
async def prediction(reqst: filter):
    # Unpack the two variables
    try:
        # Try to run the brain
        result = engine.recommend(reqst.book)
        return {"searched_book": reqst.book, "recommendations": result}
        
    except ValueError as e:
        # If the brain raises a ValueError, catch it and tell FastAPI
        raise HTTPException(status_code=404, detail=str(e))
