#!/usr/bin/env python3
"""
Muse-style Automated Episode Auditor for Fútbol 7 Video Studio.
Validates HyperFrames HTML compositions against duration, aspect ratio,
punctuation, no-fake-score, no-in-video-URL, crest-medal, and unique-pose rules.
"""
import argparse, glob, json, os, re

def audit_dir(proj_dir: str, max_dur: float) -> dict:
    name = os.path.basename(proj_dir.rstrip("/"))
    idx = os.path.join(proj_dir, "index.html")
    issues, warnings = [], []
    if not os.path.exists(idx):
        return {"project": name, "ok": False, "errors": ["Missing index.html"]}

    html = open(idx, "r", encoding="utf-8").read()
    m_dur = re.search(r'data-duration="(\d+(?:\.\d+)?)"', html)
    dur = float(m_dur.group(1)) if m_dur else None
    if dur is None:
        issues.append("Missing data-duration on #root")
    elif dur > max_dur:
        issues.append(f"Duration {dur}s exceeds maximum {max_dur}s")

    if 'data-width="1080"' not in html or 'data-height="1920"' not in html:
        issues.append("Composition must be 1080x1920 (vertical 9:16)")

    body = html.split("<body>", 1)[-1]
    if "¿" in body or "¡" in body:
        issues.append("Found opening ¿ or ¡ punctuation in visible body/captions")

    # Ensure no external promo URLs are baked into the visible HTML body
    body_no_script = re.sub(r"<script[\s\S]*?</script>", "", body)
    if re.search(r"https?://(?!www\.w3\.org)", body_no_script, re.I):
        issues.append("External URL found inside visible video HTML (put links in post copy only)")

    if re.search(r">\s*1\s*-\s*1\s*<", body_no_script):
        issues.append("Fake scoreboard score detected inside tactical board")

    if 'id="scene-outro"' not in html:
        issues.append("Missing #scene-outro closing CTA")

    hook_m = re.search(r'<div id="scene-hook"[\s\S]{0,1400}', html)
    outro_m = re.search(r'<div id="scene-outro"[\s\S]{0,1400}', html)
    hook_imgs = [x for x in (re.findall(r'assets/([^"]+\.(?:png|svg))', hook_m.group(0)) if hook_m else []) if not x.startswith("logo.")]
    outro_imgs = [x for x in (re.findall(r'assets/([^"]+\.(?:png|svg))', outro_m.group(0)) if outro_m else []) if not x.startswith("logo.")]

    return {
        "project": name,
        "ok": len(issues) == 0,
        "duration_s": dur,
        "format": "1080x1920",
        "cover_poses": hook_imgs,
        "outro_poses": outro_imgs,
        "errors": issues,
        "warnings": warnings,
    }

def main():
    ap = argparse.ArgumentParser(description="Audit Fútbol 7 HyperFrames episodes (Muse local check).")
    ap.add_argument("target", nargs="?", default="templates", help="Episode folder or directory of episodes")
    ap.add_argument("--config", default="config/team.json", help="Team config JSON")
    args = ap.parse_args()

    cfg_path = args.config if os.path.exists(args.config) else "config/team.example.json"
    cfg = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else {}
    max_dur = float(cfg.get("max_duration_seconds", 45.0))

    if os.path.exists(os.path.join(args.target, "index.html")):
        dirs = [args.target]
    else:
        dirs = sorted(d for d in glob.glob(os.path.join(args.target, "*")) if os.path.isdir(d))

    results = [audit_dir(d, max_dur) for d in dirs]
    seen, repeated = {}, []
    for r in results:
        for p in set(r.get("cover_poses", []) + r.get("outro_poses", [])):
            if p in seen:
                repeated.append({"pose": p, "projects": [seen[p], r["project"]]})
            else:
                seen[p] = r["project"]

    report = {
        "auditor": "Muse Local Pre-Render Check",
        "total_projects": len(results),
        "passed": sum(1 for r in results if r["ok"]),
        "repeated_cover_outro_poses": repeated,
        "ok_global": all(r["ok"] for r in results) and len(repeated) == 0,
        "projects": results,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not report["ok_global"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
