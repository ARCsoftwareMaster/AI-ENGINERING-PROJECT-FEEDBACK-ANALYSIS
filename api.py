from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai 
from google.genai import types 
import os

load_dotenv()
app = FastAPI()

api_key1 = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key= api_key1)

if not api_key1:
    raise RuntimeError("GEMINI_API_KEY is not set. Check your .env file.")


class Review(BaseModel):
    text: str

class Analysis(BaseModel):
    label: str
    score: int
    themes: str

@app.post("/analyze")
def analyze(review: Review):
    response = client.models.generate_content(
        models="gemini-2.5-flash",
        contents=(
            "Analyze this customer review./n"
            "label must be 'positive', 'negative' or 'neutral'./n"
            "score must be a number from 1 (very bad) to 5 (very good)./n"
            "theme must be one lowercase word for the main topic./n"
            "(for example: delivery, taste, price, service, quality)./n"
            f"Review: {review.text}"
        ),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Analysis,
        ),
    )

    return response.parsed