"""Listar modelos disponibles en Gemini"""
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

print("📋 Modelos disponibles en Gemini:\n")
try:
    models = client.models.list()
    for model in models:
        print(f"  ✅ {model.name}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"     Métodos: {model.supported_generation_methods}")
except Exception as e:
    print(f"❌ Error: {e}")
