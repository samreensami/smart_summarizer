from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import string

app = FastAPI()

# Enable CORS so frontend can call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend URL when deploying
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic model for input
class InputText(BaseModel):
    text: str

# Serve HTML frontend
@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# Test endpoint
@app.get("/ping")
async def ping():
    return {"message": "API is running successfully!"}

# Process text endpoint
@app.post("/process-text")
async def process_text(data: InputText):
    text = data.text.strip()
    
    # Create a simple summary
    summary = text[:120] + "..." if len(text) > 120 else text
    
    # Extract keywords: words longer than 4 chars, unique, max 8
    words = [w.strip(string.punctuation).lower() for w in text.split()]
    keywords = ", ".join(list(set([w for w in words if len(w) > 4]))[:8])
    
    return {
        "summary": summary if summary else "No summary available.",
        "keywords": keywords if keywords else "No keywords found."
    }
