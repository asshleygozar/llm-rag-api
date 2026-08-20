from enum import Enum
from pydantic import BaseModel


class Sentiment(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    MIXED = "mixed"

class Theme(BaseModel):
    theme: str
    confidence: int
    sentiment: str
    

class FeedbackResponse(BaseModel):
    overall_sentiment: Sentiment
    summary: str
    top_praises: list[str]
    top_concerns: list[str]
    confidence: int
    themes: list[Theme]
