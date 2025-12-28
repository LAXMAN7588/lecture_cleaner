import whisperx
import torch
import os

device = "cuda" if torch.cuda.is_available() else "cpu"

def diarize(video_path):
    audio = whisperx.load_audio(video_path)

    model = whisperx.load_model(
        "base",
        device,
        compute_type="float16" if device == "cuda" else "float32",
        download_root="./models"
    )

    result = model.transcribe(audio)

    align_model, metadata = whisperx.load_align_model(
        language_code=result["language"],
        device=device,
        compute_type="float16" if device == "cuda" else "float32"
    )

    result = whisperx.align(
        result["segments"],
        align_model,
        metadata,
        audio,
        device
    )

    diarize_model = whisperx.DiarizationPipeline(
        use_auth_token=os.getenv("HF_TOKEN"),
        device=device
    )

    diarization = diarize_model(audio)
    result = whisperx.assign_word_speakers(diarization, result)

    segments = result["segments"]
    segments.sort(key=lambda x: x["start"])

    return segments
