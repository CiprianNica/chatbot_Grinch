# 🎄❌ Green Christmas Bot - El Grinch Chatbot ❌🎄

Un chatbot con IA que responde con la personalidad del Grinch: sarcástico, amargado y anti-navideño.

## 🚀 Instalación Rápida

### 1. Clonar el repositorio
```bash
cd green-christmas-bot
```

### 2. Crear entorno virtual (recomendado)
```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar API Key
Abre el archivo `.env` y añade tu clave de OpenAI:
```
OPENAI_API_KEY=sk-tu-clave-aqui
```

**¿No tienes API Key?** Consíguela en: https://platform.openai.com/api-keys

### 5. Ejecutar la aplicación
```bash
python app.py
```

Abre tu navegador en: **http://localhost:5000**

## 📁 Estructura del Proyecto

```
green-christmas-bot/
│
├── app.py               # Servidor Flask principal
├── grinch_logic.py      # Lógica de IA y personalidad del Grinch
├── .env                 # API Keys (NO subir a GitHub)
├── requirements.txt     # Dependencias Python
│
├── static/              # Archivos públicos
│   ├── style.css        # Estilos verdes y amargados
│   └── script.js        # Lógica del chat en el navegador
│
└── templates/           # HTML
    └── index.html       # Página principal del chat
```

## 🎨 Características

- ✅ Chat en tiempo real con IA
- ✅ Personalidad completamente del Grinch
- ✅ Diseño verde moco (muy navideño a la inversa)
- ✅ Respuestas sarcásticas e inteligentes
- ✅ Interfaz responsiva (funciona en móviles)

## 🛠️ Tecnologías

- **Backend**: Python + Flask
- **IA**: OpenAI GPT-3.5-turbo
- **Frontend**: HTML5 + CSS3 + Vanilla JavaScript
- **Gestión de Secrets**: python-dotenv

## 💡 Prueba Rápida del Cerebro

Si quieres probar solo la lógica del Grinch sin levantar el servidor:

```bash
python grinch_logic.py
```

Esto ejecutará algunas preguntas de prueba directamente.

## 📝 Personalización

### Cambiar el modelo de IA
En `grinch_logic.py`, línea ~60:
```python
model="gpt-3.5-turbo",  # Cambia a "gpt-4" para mejor calidad
```

### Ajustar la personalidad
Edita el `GRINCH_SYSTEM_PROMPT` en `grinch_logic.py` para cambiar cómo responde el Grinch.

### Modificar colores
Edita `static/style.css` - busca `#32CD32` (verde lima) y cámbialo.

## ⚠️ Importante

- **NO subas** el archivo `.env` a GitHub (ya está en `.gitignore`)
- Las API keys de OpenAI cuestan dinero (pero GPT-3.5-turbo es barato)
- Este bot NO tiene filtros de contenido extra - ¡es el Grinch!

## 🎯 Para el Hackathon

**Puntos fuertes para presentar:**
1. Integración real con IA (no respuestas hardcodeadas)
2. Diseño temático completo
3. Funciona en tiempo real
4. Código limpio y bien estructurado
5. Fácil de personalizar

**Demo en vivo:** Solo necesitas internet y la API key configurada.

## 🐛 Troubleshooting

**Error: "Import 'openai' could not be resolved"**
```bash
pip install -r requirements.txt
```

**Error: "Invalid API key"**
- Verifica que tu API key en `.env` sea correcta
- Asegúrate de tener créditos en tu cuenta de OpenAI

**El servidor no inicia:**
```bash
# Verifica que el puerto 5000 no esté ocupado
lsof -i :5000
```

## 📄 Licencia

Proyecto para hackathon - Úsalo como quieras 💚

---

**¡BAH!** Ahora ve y molesta al Grinch 🎄❌
