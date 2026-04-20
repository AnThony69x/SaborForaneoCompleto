# 🚀 Guía de Inicio Rápido - Recipe Agent

## ✅ Requisitos Previos

- Python 3.10 o superior instalado
- Cuenta de Google
- Editor de texto (VS Code recomendado)

## 📋 Pasos de Configuración

### 1️⃣ Obtener API Key de Google Gemini

1. Abre tu navegador y ve a: https://makersuite.google.com/app/apikey
2. Inicia sesión con tu cuenta de Google
3. Haz clic en **"Create API Key"**
4. Selecciona un proyecto existente o crea uno nuevo
5. **Copia la API Key** que aparece (se verá así: `AIzaSyXXXXXXXXXXXXXXXX...`)
6. ⚠️ **Guarda esta clave en un lugar seguro**

### 2️⃣ Configurar el Proyecto

#### Opción A: PowerShell (Windows)

```powershell
# 1. Navegar a la carpeta del proyecto
cd "c:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent"

# 2. Crear entorno virtual (recomendado)
python -m venv venv

# 3. Activar entorno virtual
.\venv\Scripts\Activate.ps1

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Copiar archivo de configuración
Copy-Item .env.example .env

# 6. Editar archivo .env (abre con notepad)
notepad .env
```

#### Opción B: CMD (Windows)

```cmd
cd c:\ApliacionesNativas\RepodeSaborForaneo\antesDelBackend\AppSaborForaneo\ChatAgent
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
notepad .env
```

### 3️⃣ Configurar Variables de Entorno

En el archivo `.env` que se abrió, reemplaza la API Key:

```env
# Pega tu API Key aquí (la que copiaste en el paso 1)
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# Configuración del servidor (puedes dejarlas como están)
HOST=0.0.0.0
PORT=8000
```

**Guarda el archivo** (Ctrl+S) y ciérralo.

### 4️⃣ Iniciar el Servidor

```powershell
# Opción 1: Usando el script
python run.py

# Opción 2: Usando uvicorn directamente
uvicorn app.main:app --reload
```

Si todo está correcto, verás algo como:

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## 🧪 Probar el Agente

### Opción 1: Desde el Navegador (Swagger UI)

1. Abre tu navegador
2. Ve a: http://localhost:8000/docs
3. Haz clic en **POST /chat**
4. Haz clic en **"Try it out"**
5. En el campo "message" escribe:
   ```json
   {
     "message": "Tengo pollo, arroz y tomate. ¿Qué puedo cocinar?"
   }
   ```
6. Haz clic en **"Execute"**
7. ¡Verás la respuesta del agente! 🎉

### Opción 2: Usando PowerShell

```powershell
# Instalar módulo para hacer peticiones HTTP
Install-Module -Name Microsoft.PowerShell.UnixCompletion -Force

# Hacer petición al agente
$body = @{
    message = "Tengo huevos, jamón y queso"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method POST -Body $body -ContentType "application/json"
```

### Opción 3: Usando cURL

```bash
curl -X POST http://localhost:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"message\": \"Tengo pasta y tomate\"}"
```

### Opción 4: Crear un script de prueba Python

Crea un archivo `test_agent.py`:

```python
import requests

def test_agent(message):
    response = requests.post(
        "http://localhost:8000/chat",
        json={"message": message}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"🤖 Agente: {result['reply']}\n")
    else:
        print(f"❌ Error: {response.status_code}")

# Pruebas
test_agent("Tengo pollo, arroz y tomate")
test_agent("Quiero hacer algo rápido con huevos")
test_agent("Dame una receta mexicana con frijoles")
```

Ejecuta:
```powershell
python test_agent.py
```

## 📱 Integrar con Android

En tu app Android con Retrofit:

```kotlin
// 1. Define el servicio
interface RecipeApiService {
    @POST("chat")
    suspend fun sendMessage(
        @Body request: ChatRequest
    ): ChatResponse
}

// 2. Modelos
data class ChatRequest(val message: String)
data class ChatResponse(val reply: String)

// 3. Configurar Retrofit
val retrofit = Retrofit.Builder()
    .baseUrl("http://TU_IP_LOCAL:8000/")  // Ej: http://192.168.1.5:8000/
    .addConverterFactory(GsonConverterFactory.create())
    .build()

val apiService = retrofit.create(RecipeApiService::class.java)

// 4. Usar en ViewModel
viewModelScope.launch {
    try {
        val response = apiService.sendMessage(
            ChatRequest("Tengo pollo, arroz y tomate")
        )
        println(response.reply)
    } catch (e: Exception) {
        e.printStackTrace()
    }
}
```

## ⚠️ Solución de Problemas

### Error: "GEMINI_API_KEY no está configurada"

- Verifica que el archivo `.env` existe en la raíz del proyecto
- Asegúrate de haber pegado tu API Key correctamente
- No debe tener espacios antes o después

### Error: "No module named 'app'"

- Asegúrate de estar en la carpeta correcta del proyecto
- Verifica que todos los archivos `__init__.py` existen

### Error al instalar dependencias

```powershell
# Actualizar pip
python -m pip install --upgrade pip

# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### El servidor no inicia

- Verifica que el puerto 8000 no esté ocupado
- Prueba cambiar el puerto en `.env`: `PORT=8080`

## 🎯 Próximos Pasos

1. ✅ Servidor funcionando
2. ✅ Agente respondiendo
3. 📱 Integrar con Android
4. 🎨 Personalizar prompts en `app/agent/prompts.py`
5. 🚀 Desplegar en producción (Render, Railway, etc.)

## 📞 Soporte

Si tienes problemas:
1. Revisa los logs del servidor
2. Verifica tu API Key de Gemini
3. Asegúrate de tener conexión a Internet
4. Consulta la documentación de FastAPI: https://fastapi.tiangolo.com/

¡Listo! 🎉 Tu agente de recetas está funcionando.
