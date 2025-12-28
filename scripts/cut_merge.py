import subprocess

def remove_blocks(video, blocks, output):
    if not blocks:
        subprocess.run(["ffmpeg", "-y", "-i", video, "-c", "copy", output])
        return

    blocks = sorted(blocks)
    keep = []
    last = 0

    for start, end in blocks:
        if start > last:
            keep.append((last, start))
        last = end

    keep.append((last, None))

    vf_parts = []
    af_parts = []

    for k in keep:
        if k[1] is None:
            vf_parts.append(f"gte(t,{k[0]})")
            af_parts.append(f"gte(t,{k[0]})")
        else:
            vf_parts.append(f"between(t,{k[0]},{k[1]})")
            af_parts.append(f"between(t,{k[0]},{k[1]})")

    vf = "+".join(vf_parts)
    af = "+".join(af_parts)

    subprocess.run([
        "ffmpeg", "-y",
        "-i", video,
        "-vf", f"select='{vf}',setpts=N/FRAME_RATE/TB",
        "-af", f"aselect='{af}',asetpts=N/SR/TB",
        output
    ])
