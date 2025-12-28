from diarize import diarize
from roles import identify_roles
from detect_blocks import detect_doubt_blocks
from cut_merge import remove_blocks
from voice_changes import voice_changes

VIDEO = "input_videos/lecture.mp4"
OUTPUT = "output_videos/clean_lecture.mp4"

segments = diarize(VIDEO)
teacher, students = identify_roles(segments)

blocks = detect_doubt_blocks(segments, teacher, students)
changes = voice_changes(segments)

remove_blocks(VIDEO, blocks, OUTPUT)

print("\nVoice change timestamps:")
for t, f, to in changes:
    print(f"{t:.2f}s : {f} → {to}")

print("\nRemoved Q&A blocks:")
for b in blocks:
    print(f"{b[0]:.2f}s → {b[1]:.2f}s")
