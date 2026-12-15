import win32com.client

VOICE_INDEX = 0   # change to pick a different voice
RATE = 1          # -10 (slow) to 10 (fast), 0 is normal

_voice = win32com.client.Dispatch("SAPI.SpVoice")
_voices = _voice.GetVoices()
if VOICE_INDEX < _voices.Count:
    _voice.Voice = _voices.Item(VOICE_INDEX)
_voice.Rate = RATE
_voice.Volume = 100

def speak(text):
    print("Agent:", text)
    _voice.Speak(text)

if __name__ == "__main__":
    for i in range(_voices.Count):
        print(i, _voices.Item(i).GetDescription())
    speak("Hello! This is how I sound. Do you like this voice?")