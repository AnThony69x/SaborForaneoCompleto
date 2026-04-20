"""
Lógica principal del agente de recetas
"""
from app.agent.prompts import SYSTEM_PROMPT
from app.services.gemini_service import generate


def process(message: str) -> str:
    """
    Procesa el mensaje del usuario y genera una respuesta con sugerencias de recetas
    
    Args:
        message: Mensaje del usuario con ingredientes o consulta
        
    Returns:
        str: Respuesta del agente con recomendaciones de recetas
    """
    # Construir el prompt completo combinando el system prompt con el mensaje del usuario
    prompt = f"""
{SYSTEM_PROMPT}

---

Ingredientes o mensaje del usuario:
{message}

---

Responde de manera útil y amigable:
"""
    
    # Generar respuesta usando Gemini
    response = generate(prompt)
    
    return response
