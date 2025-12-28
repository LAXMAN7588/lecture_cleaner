import os
from diarize import diarize
from roles import identify_roles
from detect_blocks import detect_doubt_blocks
from cut_merge import remove_blocks
from voice_changes import voice_changes
from csv_logger import init_csv, log_block, log_voice_change

INPUT_DIR = "input_videos"
OUTPUT_DIR = "output_videos"

os.makedirs(OUTPUT_DIR, exist_ok=True)
init_csv()

for file in os.listdir(INPUT_DIR):
    if not file.endswith(".mp4"):
        continue

    print(f"\nProcessing {file}...")

    input_path = f"{INPUT_DIR}/{file}"
    output_path = f"{OUTPUT_DIR}/clean_{file}"

    segments = diarize(input_path)
    teacher, students = identify_roles(segments)

    # Detect doubt + reply blocks
    blocks = detect_doubt_blocks(segments, teacher, students)
    for start, end in blocks:
        log_block(file, start, end)

    # Detect voice changes
    changes = voice_changes(segments)
    for t, frm, to in changes:
        log_voice_change(file, t, frm, to)

    # Cut & merge video
    remove_blocks(input_path, blocks, output_path)

    print(f"Finished {file}")
