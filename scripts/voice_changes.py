def voice_changes(segments):
    changes = []
    prev = segments[0]["speaker"]

    for seg in segments[1:]:
        if seg["speaker"] != prev:
            changes.append((seg["start"], prev, seg["speaker"]))
            prev = seg["speaker"]

    return changes
