# 🍳 Recipe Agent - Backend

Agente de recetas con IA usando **Google Gemini + FastAPI**

## 🧠 Stack Tecnológico

- **LLM**: Google Gemini (gemini-1.5-flash)
- **Backend**: Python 3.10+ + FastAPI
- **Librerías**: google-generativeai, pydantic, uvicorn

## 🚀 Configuración

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar API Key de Gemini

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Inicia sesión con tu cuenta Google
3. Crea un API Key
4. Copia `.env.example` a `.env`
5. Pega tu API Key en el archivo `.env`

```powershell
# Windows PowerShell
Copy-Item .env.example .env
# Luego edita .env y agrega tu GEMINI_API_KEY
```

**Archivo `.env`:**
```env
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
HOST=0.0.0.0
PORT=8000
```

### 3. Ejecutar servidor

```bash
uvicorn app.main:app --reload
```

El servidor estará en: `http://localhost:8000`

## 📚 Documentación API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🔌 Endpoints

### POST /chat

Enviar mensaje al agente de recetas

**Request:**
```json
{
  "message": "Tengo pollo, arroz y tomate. ¿Qué puedo cocinar?"
}
```

**Response:**
```json
{
  "reply": "¡Hola! Con esos ingredientes puedes preparar:\n\n1. **Arroz con pollo al tomate** (30 min)...\n"
}
```

### GET /

Información básica de la API

### GET /health

Health check del servidor

## 📁 Estructura del Proyecto

```
ChatAgent/
├── app/
│   ├── main.py              # Entry point FastAPI
│   ├── api/
│   │   └── chat.py          # Endpoint /chat
│   ├── agent/
│   │   ├── recipe_agent.py  # Lógica del agente
│   │   └── prompts.py       # System prompt
│   ├── services/
│   │   └── gemini_service.py # Cliente Gemini
│   ├── models/
│   │   └── schemas.py       # Request/Response DTOs
│   ├── config/
│   │   └── settings.py      # Configuración y env vars
│   └── utils/
├── requirements.txt
├── .env.example
└── README.md
```

## 🧪 Probar el Agente

### Usando cURL

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Tengo huevos, jamón y queso"}'
```

### Usando Python (requests)

```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Tengo pasta y tomate"}
)

print(response.json()["reply"])
```

### Desde Android (Retrofit)

```kotlin
interface RecipeApiService {
    @POST("chat")
    suspend fun sendMessage(
        @Body request: ChatRequest
    ): ChatResponse
}

data class ChatRequest(val message: String)
data class ChatResponse(val reply: String)
```

## 🔒 Seguridad

⚠️ **IMPORTANTE**: 
- **NUNCA** pongas la `GEMINI_API_KEY` en el código de Android
- La API Key solo debe estar en el backend (archivo `.env`)
- Android se comunica con tu FastAPI, NO directamente con Gemini

## 🌐 Flujo de la Aplicación

```
Usuario escribe ingredientes
         ↓
    Chat UI (Android)
         ↓
   FastAPI (/chat)
         ↓
   Recipe Agent (Python)
         ↓
   Gemini LLM (Google)
         ↓
   Respuesta con recetas
         ↓
    Usuario ve sugerencias
```

## 🚀 Despliegue

Para desplegar en producción, puedes usar:
- **Render**: Despliegue gratuito de FastAPI
- **Railway**: Soporte para Python
- **Google Cloud Run**: Integración nativa con Gemini
- **Heroku**: Con Procfile

## 📝 Licencia

MIT

**Response:**
```json
{
  "reply": "¡Perfecto! Con esos ingredientes puedo sugerirte..."
}
```

## 🏗️ Estructura

```
chat-agent/
├── app/
│   ├── main.py              # FastAPI app
│   ├── api/
│   │   └── chat.py          # Endpoint /chat
│   ├── agent/
│   │   ├── recipe_agent.py  # Lógica del agente
│   │   └── prompts.py       # Prompts del sistema
│   ├── services/
│   │   └── gemini_service.py # Cliente Gemini
│   ├── models/
│   │   └── schemas.py       # DTOs
│   └── config/
│       └── settings.py      # Variables de entorno
├── requirements.txt
└── .env
```

## 🧪 Probar

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Tengo huevos y pan"}'
```

## 📱 Integración con Android

Desde tu app Android, usa Retrofit para llamar a este backend:

```kotlin
@POST("chat")
suspend fun sendMessage(
    @Body request: ChatRequest
): ChatResponse
```

## 🔐 Seguridad

⚠️ **NUNCA** pongas el API Key de Gemini en Android  
✅ Siempre llama a este backend desde la app
