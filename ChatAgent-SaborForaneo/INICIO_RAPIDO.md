# 🚀 INICIO RÁPIDO - Recipe Agent

## ⚡ 3 Pasos para Empezar

### Paso 1: Obtén tu API Key
👉 https://makersuite.google.com/app/apikey
- Crea tu key
- Cópiala

### Paso 2: Configura
```powershell
cd "c:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env  # Pega tu API Key aquí
```

### Paso 3: Ejecuta
```powershell
[notice] A new release of pip is available: 25.2 -> 25.3
[notice] To update, run: C:\Users\antho\AppData\Local\Programs\Python\Python313\python.exe -m pip install --upgrade pip
(venv) PS C:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent> python run.py
Traceback (most recent call last):
  File "C:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent\run.py", line 5, in <module>
    import uvicorn
ModuleNotFoundError: No module named 'uvicorn'
(venv) PS C:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent> 
```

🎉 ¡Listo! Ve a http://localhost:8000/docs

---

## 📡 Endpoints

### `POST /chat`
```json
{
  "message": "Tengo pollo, arroz y tomate"
}
```

### `GET /`
Información de la API

### `GET /health`
Estado del servidor

---

## 📱 Integración Android

```kotlin
// Base URL
http://TU_IP:8000/

// Retrofit
@POST("chat")
suspend fun sendMessage(@Body request: ChatRequest): ChatResponse
```

---

## 📚 Documentación Completa

- **PROYECTO_LISTO.md** - Todo lo que se creó
- **GUIA_INICIO.md** - Paso a paso detallado
- **README.md** - Documentación completa

---

## 🔧 Stack

- Python 3.10+
- FastAPI
- Google Gemini (gemini-1.5-flash)
- Uvicorn

---

## ⚠️ Importante

✅ API Key SOLO en backend (.env)
❌ NUNCA en Android
🔒 Seguro y escalable

---

🎯 **Siguiente:** Integrar con tu app Android
