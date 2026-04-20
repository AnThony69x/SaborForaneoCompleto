"""
Schemas (DTOs) para las peticiones y respuestas de la API
"""
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Request para enviar mensaje al agente"""
    message: str = Field(..., description="Mensaje del usuario con ingredientes o consulta")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Tengo pollo, arroz y tomate. ¿Qué puedo cocinar?"
            }
        }


class ChatResponse(BaseModel):
    """Response con la respuesta del agente"""
    reply: str = Field(..., description="Respuesta del agente con sugerencias de recetas")
    
    class Config:
        json_schema_extra = {
            "example": {
                "reply": "¡Genial! Con esos ingredientes puedes hacer:\n\n1. Arroz con pollo al tomate\n2. Pollo guisado con arroz\n..."
            }
        }
