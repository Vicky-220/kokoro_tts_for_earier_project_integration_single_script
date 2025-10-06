import re
import numpy as np
import pyaudio
import threading
import warnings
from kokoro import KPipeline
from queue import Queue

# warnings.filterwarnings("ignore", message='dropout option adds dropout after all last recurrent layer.*')
# warnings.filterwarnings("ignore", message='.*torch.nn.utils.weights_norms.*is deprecated.*')

REPO_ID = "hexgrad/Kokoro-82M"
LANG_CODE = 'a'
VOICE = 'af_bella'
SPEED = 1
SAMPLE_RATE = 24000
FRAMES_PER_BUFFER = 1024
PIPELINE = KPipeline(lang_code=LANG_CODE, repo_id=REPO_ID, device= 'cuda') # add argument [device = 'cuda'] only if you want to use GPU which should also must has CUDA support.

def split_into_sentences(text):
    if not text or not text.strip():
        return []
    parts = re.split(r'(?<!\w-\w)(?<=[.!?])\s+(?=[A-Z])', text.strip())
    return [p.strip() for p in parts if p.strip()]

def group_sentences(sentences, block_size = 5):
    for i in range(0, len(sentences), block_size):
        yield ' '.join(sentences[i:i + block_size])

def speak(text, voice = VOICE, base_speed = SPEED, fast_speed = SPEED + 0.3, block_size = 5, initial_buffer_blocks = 1):
    sentences = split_into_sentences(text)

    if not sentences:
        print("No valid sentences to process speech.")
        return False
    
    audio_queue = Queue(maxsize = initial_buffer_blocks + 2)
    done_sentinel = object()

    def producer():
        for idx, block in enumerate(group_sentences(sentences, block_size)):
            speed = fast_speed if idx == 0 else base_speed  
            print(f'[gen] Block {idx+1}: "{block[:50]}…" @ speed {speed}')
            chunk_list = []
            # kokoro yields (graphemes, phonemes, audio) tuples
            for _, _, audio in PIPELINE(block, voice=voice, speed=speed):
                chunk_list.append(np.array(audio.tolist(), dtype=np.float32))
            if chunk_list:
                full_block = np.concatenate(chunk_list)
                audio_queue.put(full_block)
        audio_queue.put(done_sentinel)

    def consumer():
        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paFloat32, channels=1, rate=SAMPLE_RATE, output=True, frames_per_buffer=FRAMES_PER_BUFFER)

        try:
            # Wait for initial buffer of N blocks
            print(f"[play] Buffering {initial_buffer_blocks} block(s)…")
            for _ in range(initial_buffer_blocks):
                blk = audio_queue.get()
                if blk is done_sentinel:
                    return
                stream.write(blk.tobytes())

            # Now drain the rest as they come
            while True:
                blk = audio_queue.get()
                if blk is done_sentinel:
                    break
                stream.write(blk.tobytes())
        finally:
            stream.stop_stream()
            stream.close()
            p.terminate()
            print("[play] Playback complete")

    prod_thread = threading.Thread(target=producer, daemon=True)
    cons_thread = threading.Thread(target=consumer, daemon=True)
    prod_thread.start()
    cons_thread.start()
    prod_thread.join()
    cons_thread.join()

    return True

if __name__ == "__main__":
    test_text = (
        "Hello! This is a test of the Kokoro text-to-speech system. "
        "We are testing the streaming capabilities. "
        "This should allow for smoother playback. "
        "Let's see how well it handles longer texts. "
        "Finally, we hope you enjoy the voice quality!"
    )
    print("Starting TTS...")
    speak(test_text)
    print("Done!")
