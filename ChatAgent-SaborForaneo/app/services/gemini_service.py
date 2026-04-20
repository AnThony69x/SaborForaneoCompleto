"""
Servicio de Google Gemini para generación de respuestas
"""
from google import genai
from app.config.settings import GEMINI_API_KEY

# Crear cliente de Gemini
client = genai.Client(api_key=GEMINI_API_KEY)


def generate(prompt: str) -> str:
    """
    Genera una respuesta usando Google Gemini
    
    Args:
        prompt: El prompt completo a enviar al modelo
        
    Returns:
        str: Respuesta generada por Gemini
    """
    try:
        response = client.models.generate_content(
            model='models/gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        raise Exception(f"Error al generar respuesta con Gemini: {str(e)}")
