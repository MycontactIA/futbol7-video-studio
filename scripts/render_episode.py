#!/usr/bin/env python3
"""
Run HyperFrames QA check, capture visual QA snapshots, render MP4 (1080x1920, 30fps),
and verify the exported file with ffprobe.
"""
import argparse, json, os, subprocess

def main():
    ap = argparse.ArgumentParser(description="QA check, snapshot, and render a Fútbol 7 HyperFrames episode.")
    ap.add_argument("project_dir", help="Project folder (e.g. projects/01-el-5-marcado)")
    ap.add_argument("--out", default="", help="Output MP4 path (default exports/<project>.mp4)")
    ap.add_argument("--snapshots", default="2.0,15.0,30.0,38.0", help="Comma-separated snapshot timestamps")
    ap.add_argument("--skip-render", action="store_true", help="Only run audit + HyperFrames check + snapshots")
    args = ap.parse_args()

    slug = os.path.basename(args.project_dir.rstrip("/"))
    out_mp4 = args.out or f"exports/{slug}.mp4"
    snap_dir = f"exports/qa-{slug}"
    os.makedirs("exports", exist_ok=True)

    print(f"[1/4] Muse local audit -> {args.project_dir}")
    subprocess.run(["python3", "scripts/audit_episode.py", args.project_dir], check=True)

    print(f"[2/4] HyperFrames check -> {args.project_dir}")
    chk = subprocess.run(["npx", "--yes", "hyperframes", "check", args.project_dir, "--json"], capture_output=True, text=True)
    if chk.stdout.strip().startswith("{"):
        d = json.loads(chk.stdout)
        print("  HyperFrames check OK:", d.get("ok"), "issues:", len(d.get("issues", [])))
        if not d.get("ok"):
            print(json.dumps(d.get("issues", [])[:10], indent=2))
            raise SystemExit(1)

    print(f"[3/4] Capturing QA snapshots -> {snap_dir}")
    subprocess.run(["npx", "--yes", "hyperframes", "snapshot", args.project_dir, "--at", args.snapshots, "--no-end", "--out", snap_dir], check=True)

    if args.skip_render:
        print("Skip-render enabled. Inspect", os.path.join(snap_dir, "contact-sheet.jpg"))
        return

    print(f"[4/4] Rendering MP4 -> {out_mp4}")
    subprocess.run(["npx", "--yes", "hyperframes", "render", args.project_dir, "--output", out_mp4], check=True)
    probe = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size:stream=codec_name,width,height,pix_fmt,r_frame_rate",
        "-of", "default=noprint_wrappers=1", out_mp4
    ]).decode().strip()
    print(f"\nExported cleanly: {out_mp4}\n{probe}")

if __name__ == "__main__":
    main()
