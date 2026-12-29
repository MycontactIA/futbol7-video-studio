#!/usr/bin/env python3
"""
Mix voiceover with stadium bass pulse, transition whooshes, and referee whistle SFX.
"""
import argparse, os, subprocess

def main():
    ap = argparse.ArgumentParser(description="FFmpeg audio master mixer for Fútbol 7 episodes.")
    ap.add_argument("--vo", required=True, help="Normalized voiceover MP3")
    ap.add_argument("--out", required=True, help="Output MP3 (e.g. projects/<slug>/assets/audio-master.mp3)")
    ap.add_argument("--duration", type=float, required=True, help="Target total duration in seconds (<= 45.0)")
    ap.add_argument("--whooshes", default="", help="Comma-separated timestamps in seconds (e.g. 4.8,11.2,24.5)")
    ap.add_argument("--whistle", type=float, default=-1.0, help="Optional referee whistle timestamp in seconds")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    whoosh_ts = [float(x.strip()) for x in args.whooshes.split(",") if x.strip()]

    inputs = [
        "-i", args.vo,
        "-f", "lavfi", "-i", f"sine=f=55:d={args.duration},volume=0.055,tremolo=f=2.0:d=0.45",
    ]
    filters = [
        f"[0:a]apad=whole_dur={args.duration},volume=1.0[v]",
        f"[1:a]afade=t=in:d=0.4,afade=t=out:st={max(0.5, args.duration - 1.2)}:d=1.2[bed]",
    ]
    mix_labels = ["[v]", "[bed]"]
    next_idx = 2

    if whoosh_ts:
        inputs += ["-f", "lavfi", "-i", "anoisesrc=d=0.22:c=pink:a=0.14,bandpass=f=900:w=600,afade=t=in:d=0.05,afade=t=out:st=0.10:d=0.12"]
        if len(whoosh_ts) == 1:
            ms = int(whoosh_ts[0] * 1000)
            filters.append(f"[{next_idx}:a]adelay={ms}|{ms}[w0]")
            mix_labels.append("[w0]")
        else:
            splits = "".join(f"[ws{i}]" for i in range(len(whoosh_ts)))
            filters.append(f"[{next_idx}:a]asplit={len(whoosh_ts)}{splits}")
            for i, t in enumerate(whoosh_ts):
                ms = int(t * 1000)
                filters.append(f"[ws{i}]adelay={ms}|{ms}[wd{i}]")
                mix_labels.append(f"[wd{i}]")
        next_idx += 1

    if args.whistle >= 0:
        inputs += ["-f", "lavfi", "-i", "sine=f=2750:d=0.32,tremolo=f=28:d=0.55,afade=t=in:d=0.02,afade=t=out:st=0.22:d=0.10,volume=0.12"]
        ms = int(args.whistle * 1000)
        filters.append(f"[{next_idx}:a]adelay={ms}|{ms}[wh]")
        mix_labels.append("[wh]")

    filters.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0,alimiter=limit=0.92[aout]")
    subprocess.run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-ar", "48000", "-ac", "2", "-b:a", "192k", args.out],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"OK! Mixed {args.out} ({args.duration}s)")

if __name__ == "__main__":
    main()
