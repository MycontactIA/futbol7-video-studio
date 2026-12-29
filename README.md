# Fútbol 7 Video Studio

Open-source **6-tool video studio** to design characters, audit 7-a-side football (Fútbol 7) tactics, generate natural voiceovers and word-by-word captions, animate vertical `9:16` (`1080×1920`, `30 fps`) tactical reels, and export ready-to-post MP4s for **any amateur or semi-pro Fútbol 7 club**.

---

## The 6-Tool Ecosystem

| # | Tool | Role | Included in this Repo |
|---|---|---|---|
| 1 | **Claude + Higgsfield** | Design & generate consistent 3D Pixar/chibi players and transparent action poses | [`prompts/claude-higgsfield.md`](prompts/claude-higgsfield.md) + [`scripts/prepare_poses.py`](scripts/prepare_poses.py) |
| 2 | **Muse (Auditor)** | Audit scripts & renders against 7v7 tactical rules, visual hierarchy, and max `45 s` pacing | [`prompts/muse-auditor.md`](prompts/muse-auditor.md) + [`scripts/audit_episode.py`](scripts/audit_episode.py) + [`docs/manual-tactico-futbol7.md`](docs/manual-tactico-futbol7.md) |
| 3 | **Edge TTS** | Natural Spanish (or multilingual) voice narration | [`scripts/generate_vo.py`](scripts/generate_vo.py) |
| 4 | **Faster-Whisper** | Exact word-by-word timestamps for always-on kinetic captions | [`scripts/generate_vo.py`](scripts/generate_vo.py) |
| 5 | **FFmpeg** | Voice loudness normalization (`loudnorm`), stadium bass bed, transition whooshes & whistle SFX | [`scripts/mix_audio.py`](scripts/mix_audio.py) |
| 6 | **HyperFrames** | Deterministic HTML/CSS/GSAP `1080×1920` animation, visual QA snapshots, and MP4 rendering | `templates/` + [`scripts/apply_team_config.py`](scripts/apply_team_config.py) + [`scripts/render_episode.py`](scripts/render_episode.py) |

```text
config/team.json (Colors, Crest, Roster, Voice)
        │
        ├──▶ Claude + Higgsfield ──▶ assets/poses/*.png ──▶ prepare_poses.py
        │
        ├──▶ Script + Manual Táctico ──▶ Muse Auditor (audit_episode.py)
        │
        └──▶ Edge TTS + FFmpeg + Whisper ──▶ HyperFrames Templates ──▶ MP4 (9:16, <=45s)
```

---

## Quick Start (5 Minutes)

### 1. Install toolchain
```bash
chmod +x setup.sh
./setup.sh
```

### 2. Configure your club
Edit `config/team.json` (auto-copied from [`config/team.example.json`](config/team.example.json)) with your club name, colors, league, venue, voice, and squad numbers.

### 3. Generate a new episode from a template
Choose one of the 3 production-tested formats:
- `01-pizarra-tactica` — Animated 3/4 pitch board (`Hook -> Common Mistake -> Referee Rewind -> 3 Options by Opponent Pressure -> Golden Rule -> Share CTA`)
- `02-top-5-errores` — Fast-paced 5 Error→Fix checklist with animated mini-pitch + dynamic character pose swaps
- `03-previa-partido` — Matchday fixture cards + dated stats banner + closing CTA

```bash
python3 scripts/apply_team_config.py --template 01-pizarra-tactica --slug 01-el-5-marcado
```

### 4. Generate voiceover, captions, and mixed audio
```bash
python3 scripts/generate_vo.py \
  --slug 01-el-5-marcado \
  --text "Si tu 5 está marcado y se la pasas igual, el gol en contra ya viene..."

python3 scripts/mix_audio.py \
  --vo voiceovers/01-el-5-marcado.mp3 \
  --out projects/01-el-5-marcado/assets/audio-master.mp3 \
  --duration 42.0 \
  --whooshes 4.8,11.2,24.5 \
  --whistle 11.4
```

### 5. Audit, QA snapshot, and render MP4
```bash
python3 scripts/render_episode.py projects/01-el-5-marcado
```

---

## Built-In Editorial & Tactical Standards
- **Fútbol 7 tactical discipline:** The `#5` connects, turns, and assists — never finishes; the `#9` or arriving winger finishes.
- **Unobstructed cover titles:** Bold display headlines sit cleanly above characters so thumbnails are 100% readable on Instagram Reels, TikTok, and WhatsApp Status.
- **Clean crest presentation:** Club crest rendered unmodified inside a crisp white medal on cover & outro, hidden during pitch scenes.
- **No fake match scores:** Tactical pitch boards display `PIZARRA FÚTBOL 7` instead of confusing `1 - 1` scoreboards.
- **Dated stats & clean video:** Any stat shown on screen carries an explicit date; external links belong in post copy, never baked into the video.

---

## License
MIT — free for any amateur or community Fútbol 7 team to adapt and publish.
