def detect_doubt_blocks(segments, teacher, students):
    blocks = []
    in_block = False
    start = None
    teacher_speech_time = 0

    for seg in segments:
        spk = seg.get("speaker")

        if spk in students and not in_block:
            start = seg["start"]
            in_block = True
            teacher_speech_time = 0

        elif spk == teacher and in_block:
            teacher_speech_time += seg["end"] - seg["start"]

            # Teacher has spoken enough → likely answered
            if teacher_speech_time >= 8:
                blocks.append((start, seg["end"]))
                in_block = False

    if in_block:
        blocks.append((start, segments[-1]["end"]))

    return blocks
