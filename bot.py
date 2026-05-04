from telegram import Bot
import time
from random import uniform
from analisador import adicionar_resultado, gerar_sinal
import os

TOKEN = os.getenv("AAHDo3QA3B3oLuSFGDh5vc3fSUOSD9DDafg")
CHAT_ID = os.getenv("8279827260")

bot = Bot(token=TOKEN)

def enviar(mensagem):
    bot.send_message(chat_id=CHAT_ID, text=mensagem)

print("Bot iniciado...")

while True:
    resultado = round(uniform(1.0, 5.0), 2)

    adicionar_resultado(resultado)

    sinal = gerar_sinal()

    if sinal:
        mensagem = f"""
🚀 SINAL DETECTADO

📊 Resultado: {resultado}x
🎯 Saída sugerida: 1.80x

{sinal}
"""
        enviar(mensagem)

    time.sleep(10)