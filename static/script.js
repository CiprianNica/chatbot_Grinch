// 📜 LA LÓGICA DEL FRONTEND - Hacer que el chat funcione sin recargar

const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');

// Enfocar el input al cargar
userInput.focus();

// Función para añadir mensaje al chat
function addMessage(text, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'grinch-message'}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = isUser ? '👤' : '💚';
    
    const bubble = document.createElement('div');
    bubble.className = 'bubble';
    bubble.textContent = text;
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(bubble);
    chatBox.appendChild(messageDiv);
    
    // Scroll automático al último mensaje
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Función para enviar mensaje
async function sendMessage() {
    const mensaje = userInput.value.trim();
    
    if (!mensaje) {
        return; // No enviar si está vacío
    }
    
    // Añadir mensaje del usuario
    addMessage(mensaje, true);
    userInput.value = '';
    
    // Deshabilitar botón mientras espera respuesta
    sendBtn.disabled = true;
    sendBtn.textContent = 'Pensando... 🤔';
    
    try {
        // Llamar al backend
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mensaje: mensaje })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Añadir respuesta del Grinch
            addMessage(data.respuesta, false);
        } else {
            // Mostrar error
            addMessage(`Error: ${data.error || 'Algo salió mal'}`, false);
        }
        
    } catch (error) {
        addMessage('¡BAH! No puedo conectarme. Revisa el servidor. 🤢', false);
        console.error('Error:', error);
    } finally {
        // Reactivar botón
        sendBtn.disabled = false;
        sendBtn.textContent = 'Molestar al Grinch 🎄';
        userInput.focus();
    }
}

// Event listeners
sendBtn.addEventListener('click', sendMessage);

userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Easter egg: Si escribe algo sobre Navidad, vibrar (si el navegador lo soporta)
userInput.addEventListener('input', () => {
    const text = userInput.value.toLowerCase();
    if ((text.includes('navidad') || text.includes('feliz')) && navigator.vibrate) {
        navigator.vibrate(50);
    }
});
