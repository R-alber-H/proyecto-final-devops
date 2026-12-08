import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEBEX_MESSAGES_URL = "https://webexapis.com/v1/messages"


def enviar_mensaje_webex(texto):
    token = os.getenv("WEBEX_BOT_TOKEN")
    room_id = os.getenv("WEBEX_ROOM_ID")

    if not token or not room_id:
        print("Error: faltan WEBEX_BOT_TOKEN o WEBEX_ROOM_ID en .env")
        return False

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    payload = {
        "roomId": room_id,
        "markdown": texto
    }

    try:
        respuesta = requests.post(
            WEBEX_MESSAGES_URL,
            headers=headers,
            json=payload,
            timeout=15
        )
        respuesta.raise_for_status()
        return True
    except requests.RequestException as error:
        print(f"Error al enviar mensaje a Webex: {error}")
        return False


if __name__ == "__main__":
    mensaje_prueba = (
        "**Prueba DevOps Idat - Webex API**\n\n"
        "- Estado: Conexion verificada desde DEVASC VM\n"
        "- Modulo: `webex_notifier.py`"
    )
    if enviar_mensaje_webex(mensaje_prueba):
        print("Mensaje enviado correctamente a Webex.")