import telebot
import os

# ==========================================
# CONFIGURACIÓN
# ==========================================
# Reemplazá esto por el token que te da el BotFather en Telegram
TOKEN = "TU_TOKEN_DE_TELEGRAM_AQUI"

bot = telebot.TeleBot(TOKEN)

# ==========================================
# LÓGICA DEL BOT
# ==========================================

@bot.message_handler(commands=['start', 'help'])
def enviar_bienvenida(message):
    """
    Responde al comando /start o /help.
    """
    texto_bienvenida = (
        "¡Hola! Soy un bot de automatización programado en Python. 🤖\n\n"
        "Puedo ser configurado para gestionar bases de datos, enviar reportes "
        "o integrarme con APIs externas. ¿En qué te puedo ayudar hoy?"
    )
    bot.reply_to(message, texto_bienvenida)

@bot.message_handler(func=lambda message: True)
def hacer_eco(message):
    """
    Atrapa cualquier texto que no sea un comando y responde confirmando la recepción.
    """
    print(f"Nuevo mensaje recibido de {message.chat.username}: {message.text}")
    
    respuesta = (
        f"He recibido tu mensaje: '{message.text}'.\n\n"
        "Esta es una respuesta automática del backend. En un entorno de producción, "
        "este dato ya estaría procesado y guardado en la base de datos."
    )
    bot.reply_to(message, respuesta)

# ==========================================
# INICIO DEL SERVICIO
# ==========================================
if __name__ == "__main__":
    print("Iniciando el servidor del Bot de Telegram...")
    print("Presioná CTRL+C para detener la ejecución.")
    try:
        # infinity_polling mantiene el bot escuchando mensajes constantemente
        bot.infinity_polling()
    except Exception as e:
        print(f"Error crítico en el servidor: {e}")