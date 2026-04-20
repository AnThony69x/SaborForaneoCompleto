"""
Script de diagnóstico para identificar problemas con Gemini
"""
import os
import sys

print("=" * 60)
print("🔍 DIAGNÓSTICO DEL AGENTE DE RECETAS")
print("=" * 60)

# 1. Verificar variables de entorno
print("\n1️⃣ Verificando archivo .env...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("   ✅ Archivo .env cargado correctamente")
except Exception as e:
    print(f"   ❌ Error al cargar .env: {e}")
    sys.exit(1)

# 2. Verificar API Key
print("\n2️⃣ Verificando API Key...")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    print(f"   ✅ API Key encontrada")
    print(f"   📝 Primeros caracteres: {GEMINI_API_KEY[:10]}...")
    print(f"   📝 Últimos caracteres: ...{GEMINI_API_KEY[-5:]}")
    print(f"   📏 Longitud: {len(GEMINI_API_KEY)} caracteres")
    
    if GEMINI_API_KEY == "PEGA_TU_NUEVA_API_KEY_AQUI":
        print("   ⚠️  WARNING: La API Key no ha sido reemplazada!")
else:
    print("   ❌ API Key NO encontrada en .env")
    sys.exit(1)

# 3. Verificar instalación de google-genai
print("\n3️⃣ Verificando instalación de google-genai...")
try:
    from google import genai
    print("   ✅ Módulo google.genai importado correctamente")
except ImportError as e:
    print(f"   ❌ Error al importar google.genai: {e}")
    sys.exit(1)

# 4. Verificar conexión con Gemini
print("\n4️⃣ Probando conexión con Gemini API...")
try:
    client = genai.Client(api_key=GEMINI_API_KEY)
    print("   ✅ Cliente Gemini creado")
except Exception as e:
    print(f"   ❌ Error al crear cliente: {e}")
    sys.exit(1)

# 5. Probar generación de contenido
print("\n5️⃣ Probando generación de contenido...")
try:
    print("   🔄 Enviando petición a Gemini...")
    response = client.models.generate_content(
        model='models/gemini-2.5-flash',
        contents="Di solo 'Hola, funciono correctamente'"
    )
    print(f"   ✅ Respuesta recibida: {response.text}")
except Exception as e:
    print(f"   ❌ Error al generar contenido: {e}")
    print(f"\n   📋 Detalles del error:")
    print(f"   Tipo: {type(e).__name__}")
    print(f"   Mensaje: {str(e)}")
    
    # Verificar si es error de API Key
    if "API key not valid" in str(e) or "INVALID_ARGUMENT" in str(e):
        print("\n   ⚠️  PROBLEMA IDENTIFICADO: API Key inválida")
        print("   💡 Solución: Crea una nueva API Key en:")
        print("      https://aistudio.google.com/apikey")
    elif "RESOURCE_EXHAUSTED" in str(e) or "quota" in str(e).lower():
        print("\n   ⚠️  PROBLEMA IDENTIFICADO: Cuota excedida")
        print("   💡 Solución: Espera un tiempo o crea una nueva API Key")
    
    sys.exit(1)

# 6. Verificar módulos de la app
print("\n6️⃣ Verificando módulos de la aplicación...")
try:
    from app.config.settings import GEMINI_API_KEY as APP_KEY
    print(f"   ✅ app.config.settings cargado")
    print(f"   📝 API Key desde settings: {APP_KEY[:10]}...{APP_KEY[-5:]}")
except Exception as e:
    print(f"   ❌ Error al importar settings: {e}")

try:
    from app.services.gemini_service import generate
    print("   ✅ app.services.gemini_service cargado")
except Exception as e:
    print(f"   ❌ Error al importar gemini_service: {e}")

try:
    from app.agent.recipe_agent import process
    print("   ✅ app.agent.recipe_agent cargado")
except Exception as e:
    print(f"   ❌ Error al importar recipe_agent: {e}")

# 7. Prueba completa del agente
print("\n7️⃣ Probando el agente completo...")
try:
    from app.agent.recipe_agent import process
    resultado = process("Tengo huevos y jamón")
    print(f"   ✅ Agente funciona correctamente!")
    print(f"   📝 Respuesta: {resultado[:100]}...")
except Exception as e:
    print(f"   ❌ Error en el agente: {e}")

print("\n" + "=" * 60)
print("✅ DIAGNÓSTICO COMPLETADO")
print("=" * 60)
