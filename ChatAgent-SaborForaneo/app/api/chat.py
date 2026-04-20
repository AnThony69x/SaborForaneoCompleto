"""
Endpoints de la API - Chat con el agente de recetas
"""
from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.agent.recipe_agent import process

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Endpoint para chatear con el agente de recetas
    
    Envía un mensaje con ingredientes o consultas y recibe sugerencias de recetas.
    
    Args:
        request: ChatRequest con el mensaje del usuario
        
    Returns:
        ChatResponse con la respuesta del agente
    """
    try:
        # Procesar mensaje con el agente
        reply = process(request.message)
        
        return ChatResponse(reply=reply)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al procesar la solicitud: {str(e)}"
        )
