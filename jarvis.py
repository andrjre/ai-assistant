import pvporcupine
import pyaudio
import struct
import sys
#make sure to open in virtual environment

porcupine = pvporcupine.create(
    access_key='jcP+cUgSa3J7zp0Xf+PXmQATS1EVh70yo7Gske3JLxkV5Kv6r2okSA==',
    keywords=['picovoice', 'jarvis']
)

pa = pyaudio.PyAudio()
stream = pa.open(
    rate=16000,
    channels=1,
    format=pyaudio.paInt16,
    input=True,
    frames_per_buffer=porcupine.frame_length
)

def get_next_audio_frame():
    pcm = stream.read(porcupine.frame_length, exception_on_overflow=False)
    # Convert bytes to list of signed 16-bit integers
    return list(struct.unpack_from("h" * porcupine.frame_length, pcm))

try:
    print("Listening for wake words...")
    while True:
        audio_frame = get_next_audio_frame()
        keyword_index = porcupine.process(audio_frame)
        if keyword_index >= 0:
            if keyword_index == 0:
                print("Detected wake word: picovoice")
            elif keyword_index == 1:
                print("Detected wake word: jarvis")

except KeyboardInterrupt:
    print("\nStopping...")

finally:
    if stream is not None:
        stream.stop_stream()
        stream.close()
    if pa is not None:
        pa.terminate()
    if porcupine is not None:
        porcupine.delete()
