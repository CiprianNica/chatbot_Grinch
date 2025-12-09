"""
EL JEFE - Servidor Flask del Grinch
El portero que recibe a los visitantes molestos.
"""

from flask import Flask, render_template, request, jsonify
from grinch_logic import obtener_respuesta_grinch

app = Flask(__name__)

@app.route('/')
def home():
    """
    La puerta principal - Muestra la página del chat
    """
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    El punto donde los humanos molestos envían sus mensajes
    y reciben la amargura del Grinch.
    """
    try:
        # Obtener el mensaje del usuario
        data = request.get_json()
        mensaje_usuario = data.get('mensaje', '')
        
        if not mensaje_usuario:
            return jsonify({
                'error': 'No hay mensaje. ¿Qué esperabas, que leyera tu mente? 🤢'
            }), 400
        
        # Obtener la respuesta del Grinch
        respuesta_grinch = obtener_respuesta_grinch(mensaje_usuario)
        
        return jsonify({
            'respuesta': respuesta_grinch
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Algo salió mal: {str(e)}'
        }), 500

if __name__ == '__main__':
    print("🎄❌ EL GRINCH ESTÁ DESPIERTO Y DE MAL HUMOR 🎄❌")
    print("🌐 Abre tu navegador en: http://localhost:5001")
    print("💚 Prepárate para ser insultado...\n")
    
    # Modo debug para desarrollo (desactívalo en producción)
    app.run(debug=True, host='0.0.0.0', port=5001)
