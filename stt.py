# Import library to record audio from microphone
import sounddevice as sd

# Import function to save recorded audio as a WAV file
from scipy.io.wavfile import write

# Import Sarvam AI library
from sarvamai import SarvamAI

# Store Sarvam API Key
API_KEY = "AP_KEY_HERE"

# Recording duration in seconds
duration = 5

# Audio quality (16000 Hz is commonly used for speech)
sample_rate = 16000

print("Speak now...")

# Start recording audio from microphone
audio = sd.rec(
    int(duration * sample_rate),  # Total audio samples
    samplerate=sample_rate,       # Sample rate
    channels=1                    # Mono audio
)

# Wait until recording is complete
sd.wait()

# Save recorded audio into a file
write("audio.wav", sample_rate, audio)

print("Recording completed")

# Create Sarvam AI client
client = SarvamAI(
    api_subscription_key=API_KEY
)

# Send audio file to Sarvam Speech-to-Text API
response = client.speech_to_text.transcribe(
    file=open("audio.wav", "rb"),
    model="saaras:v3",
    mode="transcribe"
)

# Display the converted text
print("\nTranscribed Text:")
print(response.transcript)