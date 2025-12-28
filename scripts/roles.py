from collections import defaultdict

def identify_roles(segments):
    durations = defaultdict(float)

    for s in segments:
        if "speaker" in s:
            durations[s["speaker"]] += s["end"] - s["start"]

    if not durations:
        raise RuntimeError("No speakers detected")

    teacher = max(durations, key=durations.get)
    students = [s for s in durations if s != teacher]

    return teacher, students
