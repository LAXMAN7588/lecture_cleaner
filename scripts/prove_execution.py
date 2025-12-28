print("STEP 1: script started")

import whisperx
print("STEP 2: whisperx imported")

import torch
print("STEP 3: torch imported")

device = "cuda" if torch.cuda.is_available() else "cpu"
print("STEP 4: device =", device)

model = whisperx.load_model("base", device)
print("STEP 5: model loaded")

audio = whisperx.load_audio("input_videos/lecture.mp4")
print("STEP 6: audio loaded")

result = model.transcribe(audio)
print("STEP 7: transcription done")

print("SEGMENTS:", len(result["segments"]))
