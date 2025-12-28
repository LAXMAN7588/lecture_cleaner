import torch
import typing
from omegaconf.listconfig import ListConfig
from omegaconf.base import ContainerMetadata

# ✅ Final allowlist for WhisperX + pyannote on PyTorch ≥ 2.6
torch.serialization.add_safe_globals([
    ListConfig,
    ContainerMetadata,
    typing.Any,
    list
])


import whisperx
import os

device = "cuda" if torch.cuda.is_available() else "cpu"

def diarize(video_path):
    # Load audio
    audio = whisperx.load_audio(video_path)

    # Load Whisper model (CPU-safe)
    model = whisperx.load_model(
        "base",
        device,
        compute_type="float32"
    )

    # Transcribe
    result = model.transcribe(audio)

    # Alignment model
    align_model, metadata = whisperx.load_align_model(
        language_code=result["language"],
        device=device,
        compute_type="float32"
    )

    result = whisperx.align(
        result["segments"],
        align_model,
        metadata,
        audio,
        device
    )

    # Speaker diarization (HF token from ENV)
    diarize_model = whisperx.DiarizationPipeline(
        use_auth_token=os.getenv("HF_TOKEN"),
        device=device
    )

    diarization = diarize_model(audio)
    result = whisperx.assign_word_speakers(diarization, result)

    segments = result["segments"]
    segments.sort(key=lambda x: x["start"])

    return segments
