#!/usr/bin/env python3
"""
Validate, catalog, and generate a visual contact sheet for 3D character poses
generated with Claude + Higgsfield before staging them into episodes.
"""
import argparse, glob, json, os
from PIL import Image, ImageDraw

def main():
    ap = argparse.ArgumentParser(description="Validate RGBA poses and build JSON catalog + contact sheet.")
    ap.add_argument("poses_dir", help="Folder containing transparent PNG poses (e.g. assets/poses)")
    ap.add_argument("--catalog", default="config/poses-catalog.json", help="Output JSON catalog path")
    ap.add_argument("--sheet", default="", help="Optional contact sheet JPG output path")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.poses_dir, "*.png")))
    catalog, warnings = [], []
    for fp in files:
        im = Image.open(fp)
        has_alpha = im.mode in ("RGBA", "LA") or ("transparency" in im.info)
        w, h = im.size
        stem = os.path.splitext(os.path.basename(fp))[0]
        parts = stem.split("-", 1)
        catalog.append({
            "file": os.path.basename(fp),
            "character": parts[0],
            "action": parts[1] if len(parts) > 1 else "default",
            "width": w, "height": h, "transparent": has_alpha,
        })
        if not has_alpha:
            warnings.append(f"{os.path.basename(fp)}: missing alpha transparency")
        if min(w, h) < 600:
            warnings.append(f"{os.path.basename(fp)}: low resolution ({w}x{h})")

    os.makedirs(os.path.dirname(args.catalog) or ".", exist_ok=True)
    json.dump({"total_poses": len(catalog), "warnings": warnings, "poses": catalog},
              open(args.catalog, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Cataloged {len(catalog)} poses -> {args.catalog} (warnings: {len(warnings)})")

    if args.sheet and files:
        cols = 5
        rows = (len(files) + cols - 1) // cols
        tw, th = 240, 260
        sheet = Image.new("RGB", (cols * tw, rows * th), (10, 28, 78))
        draw = ImageDraw.Draw(sheet)
        for idx, fp in enumerate(files):
            im = Image.open(fp).convert("RGBA")
            im.thumbnail((tw - 16, th - 36), Image.LANCZOS)
            r, c = divmod(idx, cols)
            sheet.paste(im, (c * tw + (tw - im.width) // 2, r * th + (th - 28 - im.height) // 2), im)
            draw.rectangle([c * tw, (r + 1) * th - 26, (c + 1) * tw, (r + 1) * th], fill=(4, 13, 41))
            draw.text((c * tw + 6, (r + 1) * th - 21), os.path.basename(fp)[:28], fill=(255, 241, 1))
        os.makedirs(os.path.dirname(args.sheet) or ".", exist_ok=True)
        sheet.save(args.sheet, quality=90)
        print(f"Saved contact sheet -> {args.sheet}")

if __name__ == "__main__":
    main()
