from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv
import os
import sounddevice as sd
import soundfile as sf
import io

load_dotenv()

AGENT_ID = os.getenv("AGENT_ID") or "TU_AGENT_ID"
API_KEY  = os.getenv("ELEVENLABS_API_KEY") or None  # solo si el agente es privado
VOICE_ID = os.getenv("VOICE_ID") # ID de la voz, por ejemplo: Rachel
client = ElevenLabs(api_key=API_KEY)

texto = "Hola, este es un ejemplo de texto a voz usando Eleven Labs."

# El convert devuelve un generador de chunks de audio
audio_stream = client.text_to_speech.convert(
    voice_id=VOICE_ID,   # ID de la voz
    model_id="eleven_multilingual_v2", # Modelo recomendado
    text=texto
)

# Unir todos los chunks en memoria
audio_bytes = b"".join([chunk for chunk in audio_stream if chunk])

# Leer el audio desde memoria y reproducirlo
data, samplerate = sf.read(io.BytesIO(audio_bytes), dtype='float32')
sd.play(data, samplerate)
sd.wait()  # espera a que termine de reproducir

