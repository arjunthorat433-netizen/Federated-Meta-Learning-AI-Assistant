import sys
import json
import random
from pathlib import Path

import requests
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from personalization.service import personalize
from ai_model.nlp_preprocessing import preprocess_text

app = FastAPI(
    title="Federated Meta-Learning AI Assistant API"
)

MODEL_PATH = ROOT / "ai_model" / "models" / "ai_model.pkl"
INTENTS_PATH = ROOT / "ai_model" / "intents.json"

model_data = joblib.load(MODEL_PATH)

vectorizer = model_data["vectorizer"]
pattern_vectors = model_data["pattern_vectors"]
intent_tags = model_data["intent_tags"]

with open(INTENTS_PATH, "r", encoding="utf-8") as f:
    intents_data = json.load(f)

responses = {}

for intent in intents_data["intents"]:
    responses[intent["tag"]] = intent.get("responses", [])

KNOWN_INTENTS = {
    "greeting",
    "reminder",
    "planning"
}

VALID_PREFERENCES = {
    "Balanced",
    "Concise",
    "Detailed",
    "Step-by-step",
    "Technical"
}


def ask_ollama(user_message, preference="Balanced"):

    preference_instructions = {
        "Balanced": "Give a balanced and clear answer.",
        "Concise": "Give a short and concise answer.",
        "Detailed": "Give a detailed explanation with examples.",
        "Step-by-step": "Explain using numbered steps.",
        "Technical": "Give a technically accurate explanation."
    }

    instruction = preference_instructions.get(
        preference,
        preference_instructions["Balanced"]
    )

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "qwen2.5:3b",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI assistant. "
                            "Answer accurately and clearly. "
                            + instruction
                        )
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]

    except requests.exceptions.Timeout:
        return "The AI model is taking longer than expected. Please try again."

    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Please start Ollama and try again."

    except Exception as e:
        return f"AI error: {str(e)}"


class ChatRequest(BaseModel):
    message: str
    preference: str = "Balanced"


@app.get("/")
def home():
    return {
        "message": "AI Assistant Backend is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "ai_model": "loaded",
        "personalization": "loaded",
        "ollama": "configured"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.strip()
    preference = request.preference

    if not user_message:
        return {
            "user_message": user_message,
            "response": "Please enter a message."
        }

    if preference not in VALID_PREFERENCES:
        preference = "Balanced"

    processed_text = preprocess_text(user_message)

    query_vector = vectorizer.transform([processed_text])

    similarities = query_vector @ pattern_vectors.T

    best_index = similarities.argmax()

    best_score = float(similarities[0, best_index])

    intent = intent_tags[best_index]

    if best_score >= 0.25 and intent in KNOWN_INTENTS:

        intent_responses = responses.get(intent, [])

        if intent_responses and preference == "Balanced":
            response = random.choice(intent_responses)
        else:
            response = ask_ollama(
                user_message,
                preference
            )

    else:

        response = ask_ollama(
            user_message,
            preference
        )

        intent = "general_qa"

    return {
        "user_message": user_message,
        "intent": intent,
        "confidence": best_score,
        "preference": preference,
        "response": response
    }


class FeedbackItem(BaseModel):
    features: list[float] = Field(
        min_length=8,
        max_length=8
    )
    liked: int = Field(ge=0, le=1)


class PersonalizeRequest(BaseModel):
    feedback: list[FeedbackItem]
    candidates: list[list[float]]


@app.post("/personalize")
def personalize_user(request: PersonalizeRequest):

    scores = personalize(
        [item.model_dump() for item in request.feedback],
        request.candidates
    )

    return {
        "personalization_scores": scores
    }