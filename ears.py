from collections import deque
import numpy as np
import sounddevice as sd
import speech_recognition as sr

SAMPLE_RATE = 16000
LANGUAGE = "en-IN"     # try "en-US" and keep whichever hears you better
CHUNK = 0.1            # seconds per slice
SILENCE_END = 1.0      # stop after this much silence
MAX_SECONDS = 8        # longest single phrase
WAIT_SECONDS = 6       # how long to wait for you to start talking

rec = sr.Recognizer()
_threshold = None

def _rms(chunk):
    return float(np.sqrt(np.mean(chunk.astype(np.float32) ** 2)))

def calibrate(seconds=1.0):
    global _threshold
    print("Calibrating... stay quiet for a second")
    audio = sd.rec(int(seconds * SAMPLE_RATE), samplerate=SAMPLE_RATE,
                   channels=1, dtype="int16")
    sd.wait()
    noise = _rms(audio)
    _threshold = max(noise * 3, 300)
    print(f"(noise {noise:.0f}, speech threshold {_threshold:.0f})")

def _record():
    if _threshold is None:
        calibrate()
    n = int(CHUNK * SAMPLE_RATE)
    pre = deque(maxlen=3)          # keeps 0.3s before you start, so word 1 isn't clipped
    frames, started, silent, waited = [], False, 0, 0
    print("Listening...")
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="int16") as stream:
        while True:
            chunk, _ = stream.read(n)
            loud = _rms(chunk) > _threshold
            if not started:
                pre.append(chunk)
                waited += 1
                if loud:
                    started = True
                    frames.extend(pre)
                elif waited > int(WAIT_SECONDS / CHUNK):
                    return None
            else:
                frames.append(chunk)
                silent = 0 if loud else silent + 1
                if silent >= int(SILENCE_END / CHUNK) or len(frames) >= int(MAX_SECONDS / CHUNK):
                    break
    return np.concatenate(frames)

def listen_all():
    """Returns a list of possible transcripts, best guess first."""
    audio = _record()
    if audio is None:
        return []
    data = sr.AudioData(audio.tobytes(), SAMPLE_RATE, 2)
    try:
        result = rec.recognize_google(data, language=LANGUAGE, show_all=True)
    except sr.UnknownValueError:
        print("(couldn't understand that)")
        return []
    except sr.RequestError:
        print("(no internet for speech recognition)")
        return []
    if not result or "alternative" not in result:
        return []
    return [a["transcript"].lower() for a in result["alternative"] if "transcript" in a]

def listen(seconds=None):
    alts = listen_all()
    return alts[0] if alts else ""

if __name__ == "__main__":
    print("Alternatives:", listen_all())