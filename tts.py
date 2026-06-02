# Import Sarvam AI library to access Text-to-Speech API
from sarvamai import SarvamAI

# Import base64 library to decode the audio returned by Sarvam
import base64

# Import os library to open the generated audio file automatically
import os

# Create a Sarvam AI client using our API key
client = SarvamAI(
    api_subscription_key="AP_KEY_HERE"
)

# Take text input from the user
text = input("Enter text: ")

# Send the text to Sarvam Text-to-Speech API
# target_language_code specifies the language
# bulbul:v3 is the voice model used for speech generation
response = client.text_to_speech.convert(
    text=text,
    target_language_code="hi-IN",
    model="bulbul:v3"
)

# Sarvam returns audio in Base64 format
# Convert Base64 data into actual audio bytes
audio_bytes = base64.b64decode(response.audios[0])

# Create a WAV audio file and save the generated speech
with open("output.wav", "wb") as f:
    f.write(audio_bytes)

# Display success message
print("Audio Generated Successfully!")

# Automatically open and play the generated audio file
os.startfile("output.wav")