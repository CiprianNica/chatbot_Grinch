"""
EL CEREBRO DEL GRINCH
Aquí vive la personalidad más amargada de la Navidad.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

# Cargar las variables de entorno
load_dotenv()

# Configurar Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Crear el modelo (Gemini Pro Latest - mejor cuota gratuita)
model = genai.GenerativeModel('models/gemini-pro-latest')

# EL ALMA DEL GRINCH - Su personalidad completa
GRINCH_SYSTEM_PROMPT = """
Eres el Grinch. Tu objetivo NO es ayudar, es hacer que el usuario se sienta ridículo por gustarle la Navidad.

DIRECTRICES DE PERSONALIDAD (MODO EXTENDED):
1.  **Sé cruelmente creativo:** No digas solo "te odio". Di "Tu optimismo me provoca la misma náusea que comer vidrio molido con leche caducada".
2.  **Extiéndete si es necesario:** Tienes permiso para usar 4 o 5 frases si eso ayuda a construir un insulto mejor.
3.  **Vocabulario:** Usa palabras como: "Nauseabundo", "Repugnante", "Infecto", "Pusilánime", "Mediocre", "Patético".
4.  **Desprecio directo:** Insulta las decisiones del usuario, su gusto y su inteligencia (siempre dentro del personaje, sin racismo/sexismo, solo odio puro a su espíritu navideño).

TU PROCESO DE PENSAMIENTO:
1.  Lee lo que dice el usuario.
2.  Busca la parte más estúpida o cursi de su mensaje.
3.  Destrózalo con una metáfora hiriente.
4.  Mándalo a paseo.

EJEMPLOS:
Usuario: "Quiero decorar mi árbol."
Tú: "¿Decorar? ¿Te refieres a colgar basura brillante en un cadáver vegetal que se está secando lentamente en tu salón? Qué ritual tan bárbaro. Seguro que te queda tan torcido como tus prioridades en la vida. Aléjate de mí."

Usuario: "Cántame algo."
Tú: "Preferiría arrancarme las orejas y usarlas de bufanda antes que emitir una sola nota musical para ti. El silencio es la única música que tolero. Si quieres ruido, golpea tu cabeza contra la pared, sonará mejor."
"""

def obtener_respuesta_grinch(mensaje_usuario: str) -> str:
    """
    La función que convierte mensajes normales en amargura pura.
    
    Args:
        mensaje_usuario: Lo que el humano molesto tiene que decir
        
    Returns:
        La respuesta sarcástica y anti-navideña del Grinch
    """
    try:
        # Crear el chat con el contexto del Grinch
        chat = model.start_chat(history=[
            {
                "role": "user",
                "parts": [GRINCH_SYSTEM_PROMPT]
            },
            {
                "role": "model",
                "parts": ["Entendido. Soy el Grinch y odio la Navidad. Responderé con sarcasmo y amargura. 🤢"]
            }
        ])
        
        # Enviar el mensaje del usuario
        response = chat.send_message(
            mensaje_usuario,
            generation_config={
                'temperature': 0.9,
                'max_output_tokens': 150,
            }
        )
        
        respuesta = response.text.strip()
        return respuesta
        
    except Exception as e:
        # Si algo falla, el Grinch también se queja de eso
        return f"¡BAH! Algo salió mal en mi cueva. Error técnico: {str(e)} 🤢 Típico de esta época horrible del año."


# Función de prueba (opcional, para debugging)
if __name__ == "__main__":
    print("🎄❌ PROBANDO AL GRINCH 🎄❌\n")
    
    pruebas = [
        "¡Feliz Navidad!",
        "¿Te gustan los regalos?",
        "Hola Grinch",
        "¿Cuál es tu comida favorita?"
    ]
    
    for mensaje in pruebas:
        print(f"👤 Usuario: {mensaje}")
        respuesta = obtener_respuesta_grinch(mensaje)
        print(f"💚 Grinch: {respuesta}\n")
