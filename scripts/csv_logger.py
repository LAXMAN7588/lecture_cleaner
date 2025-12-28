import csv
import os

CSV_FILE = "output_videos/timestamps.csv"

def init_csv():
    os.makedirs("output_videos", exist_ok=True)
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "video",
                "block_type",
                "start_sec",
                "end_sec",
                "speaker"
            ])

def log_block(video, start, end):
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            video,
            "doubt+reply",
            f"{start:.2f}",
            f"{end:.2f}",
            "student+teacher"
        ])

def log_voice_change(video, time, frm, to):
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            video,
            "voice_change",
            f"{time:.2f}",
            "",
            f"{frm}->{to}"
        ])
