from diarize import diarize

segments = diarize("input_videos/lecture.mp4")

for s in segments[:15]:
    print(
        f"{s['start']:.2f} → {s['end']:.2f}",
        s.get("speaker"),
        ":", s["text"]
    )
