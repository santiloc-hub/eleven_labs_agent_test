import os
import signal
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from dotenv import load_dotenv

load_dotenv()
# ⚡ Pega aquí tu agente y API key
AGENT_ID = os.getenv("AGENT_ID") or "TU_AGENT_ID"
API_KEY  = os.getenv("ELEVENLABS_API_KEY") or None  # solo si el agente es privado

print(f"Usando AGENT_ID: {AGENT_ID}, API_KEY: {API_KEY}")

# Cliente
client = ElevenLabs(api_key=API_KEY)
NEW_PROMPT = "Eres un asistente conversacional amigable que responde de manera clara y breve."
NEW_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Ejemplo: Rachel

# Actualizar agente
updated_agent = client.conversational_ai.agents.update(
    agent_id=AGENT_ID,
    prompt=NEW_PROMPT,
    voice=NEW_VOICE_ID
)
# Configuración de la conversación
conv = Conversation(
    client,
    AGENT_ID,
    requires_auth=bool(API_KEY),
    audio_interface=DefaultAudioInterface(),  # Usa micro y parlantes por defecto
    callback_agent_response=lambda text: print(f"\n🤖 Agente: {text}"),
    callback_user_transcript=lambda text: print(f"🗣️ Tú: {text}"),
)

# Inicia la sesión
conv.start_session()

# Finaliza con Ctrl+C
signal.signal(signal.SIGINT, lambda *_: conv.end_session())

# Espera hasta que termine la sesión
conversation_id = conv.wait_for_session_end()
print("✅ Sesión terminada. Conversation ID:", conversation_id)

