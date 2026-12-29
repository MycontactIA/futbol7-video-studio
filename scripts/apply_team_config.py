#!/usr/bin/env python3
"""
Scaffold a new Fútbol 7 episode project from one of the 3 studio templates
and inject club colors, name, league, venue, and roster from config/team.json.
"""
import argparse, json, os, shutil

def main():
    ap = argparse.ArgumentParser(description="Create a branded episode project from a template + team.json.")
    ap.add_argument("--template", required=True, choices=["01-pizarra-tactica", "02-top-5-errores", "03-previa-partido"])
    ap.add_argument("--slug", required=True, help="New project folder name under projects/ (e.g. 01-mi-salida)")
    ap.add_argument("--config", default="config/team.json", help="Path to team config JSON")
    args = ap.parse_args()

    cfg_path = args.config if os.path.exists(args.config) else "config/team.example.json"
    cfg = json.load(open(cfg_path, encoding="utf-8"))

    src_dir = os.path.join("templates", args.template)
    dst_dir = os.path.join("projects", args.slug)
    os.makedirs(os.path.join(dst_dir, "assets"), exist_ok=True)

    html = open(os.path.join(src_dir, "index.html"), encoding="utf-8").read()

    # Inject team identity tokens
    colors = cfg.get("colors", {})
    replacements = {
        "{{CLUB_NAME}}": cfg.get("club_name", "Mi Club FC"),
        "{{SERIES_NAME}}": cfg.get("series_name", "Escuela Fútbol 7"),
        "{{LEAGUE}}": cfg.get("league", "Liga Fútbol 7"),
        "{{VENUE}}": cfg.get("venue", "Cancha Central"),
        "{{CITY}}": cfg.get("city", "Tu Ciudad"),
        "{{PRIMARY_DEEP}}": colors.get("primary_deep", "#07194a"),
        "{{PRIMARY_MID}}": colors.get("primary_mid", "#0e2e82"),
        "{{PRIMARY_BRIGHT}}": colors.get("primary_bright", "#2d3191"),
        "{{ACCENT_COLOR}}": colors.get("accent", "#fff101"),
        "{{DANGER_COLOR}}": colors.get("danger", "#eb1f24"),
    }
    for k, v in replacements.items():
        html = html.replace(k, str(v))

    # Inject roster by role id (gk1, cb1, cb2, dm5, wb1, wb2, st9, ref0)
    for player in cfg.get("roster", []):
        pid = player.get("id", "").upper()
        html = html.replace(f"{{{{{pid}_NAME}}}}", player.get("name", pid))
        html = html.replace(f"{{{{{pid}_NUM}}}}", str(player.get("number", "0")))

    out_html = os.path.join(dst_dir, "index.html")
    open(out_html, "w", encoding="utf-8").write(html)

    # Copy club crest if present, otherwise copy demo placeholder crest SVG
    crest_src = cfg.get("crest", {}).get("file", "")
    if crest_src and os.path.exists(crest_src):
        shutil.copy2(crest_src, os.path.join(dst_dir, "assets", "logo.png"))
        print(f"Copied club crest: {crest_src} -> {dst_dir}/assets/logo.png")
    else:
        placeholder = os.path.join(src_dir, "assets", "logo.svg")
        if os.path.exists(placeholder):
            shutil.copy2(placeholder, os.path.join(dst_dir, "assets", "logo.svg"))
        print(f"Note: place your club crest at {dst_dir}/assets/logo.png (or set crest.file in {cfg_path})")

    print(f"Scaffolded {out_html} from template '{args.template}' using '{cfg_path}'!")

if __name__ == "__main__":
    main()
