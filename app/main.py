from fastapi import FastAPI
from pydantic import BaseModel
from nltk.sentiment import SentimentIntensityAnalyzer

app = FastAPI(title="Sentiment App", version="0.2")

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Sentiment App", version="0.2")

# enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # allow all HTTP methods
    allow_headers=["*"],  # allow all headers
)


@app.get("/")
def home():
    return {"status": "ok", "message": "API is running ✅"}

class TextIn(BaseModel):
    text: str

# initialize VADER (do this once when app starts)
sia = SentimentIntensityAnalyzer()

@app.post("/analyze")
def analyze_text(payload: TextIn):
    text = payload.text or ""

    # get sentiment scores
    scores = sia.polarity_scores(text)
    compound = scores["compound"]

    # decide sentiment label
    if compound >= 0.05:
        sentiment = "positive"
    elif compound <= -0.05:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {"text": text, "sentiment": sentiment, "scores": scores}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

