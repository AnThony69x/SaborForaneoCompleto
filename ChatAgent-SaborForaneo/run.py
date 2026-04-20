# Script para iniciar el servidor de desarrollo
# Ejecuta: python run.py

if __name__ == "__main__":
    import uvicorn
    
    print("🍳 Iniciando Recipe Agent API...")
    print("📚 Documentación: http://localhost:8000/docs")
    print("🔌 API: http://localhost:8000/chat")
    print("\n✅ Presiona Ctrl+C para detener el servidor\n")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
