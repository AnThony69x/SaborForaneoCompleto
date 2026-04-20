"""
Script de prueba para verificar el agente de recetas
Ejecuta: python test_agent.py
"""
import requests
import json


def test_agent(message: str):
    """Envía un mensaje al agente y muestra la respuesta"""
    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": message},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n{'='*60}")
            print(f"📝 Usuario: {message}")
            print(f"{'='*60}")
            print(f"🤖 Agente:\n{result['reply']}")
            print(f"{'='*60}\n")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Respuesta: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("Asegúrate de que el servidor está corriendo en http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {str(e)}")
        return False


def test_health():
    """Verifica que el servidor esté funcionando"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Servidor funcionando correctamente")
            return True
        else:
            print(f"⚠️ Servidor respondió con código: {response.status_code}")
            return False
    except:
        print("❌ No se puede conectar al servidor")
        print("Ejecuta: python run.py")
        return False


if __name__ == "__main__":
    print("\n🧪 Iniciando pruebas del Recipe Agent...\n")
    
    # 1. Verificar que el servidor esté activo
    if not test_health():
        exit(1)
    
    print("\n" + "="*60)
    print("🍳 PRUEBAS DEL AGENTE DE RECETAS")
    print("="*60)
    
    # 2. Pruebas de ejemplo
    test_cases = [
        "Tengo pollo, arroz y tomate. ¿Qué puedo cocinar?",
        "Quiero hacer algo rápido con huevos y jamón",
        "Dame una receta mexicana con frijoles",
        "Tengo pasta, tomate y queso. Algo fácil",
    ]
    
    success_count = 0
    for test_case in test_cases:
        if test_agent(test_case):
            success_count += 1
        else:
            break
    
    print(f"\n{'='*60}")
    print(f"✅ Pruebas completadas: {success_count}/{len(test_cases)}")
    print(f"{'='*60}\n")
    
    if success_count == len(test_cases):
        print("🎉 ¡Todas las pruebas pasaron exitosamente!")
        print("\n📱 Puedes integrar con Android usando:")
        print("   Base URL: http://TU_IP:8000/")
        print("   Endpoint: POST /chat")
    else:
        print("⚠️ Algunas pruebas fallaron. Revisa los errores arriba.")
