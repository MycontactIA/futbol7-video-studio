#!/usr/bin/env python3
"""
Generate Spanish voiceover (Edge TTS), normalize audio (FFmpeg),
and extract exact word-by-word timestamps (Faster-Whisper).
"""
import argparse, json, os, subprocess
from faster_whisper import WhisperModel

def main():
    ap = argparse.ArgumentParser(description="Edge TTS + FFmpeg + Whisper voiceover generator.")
    ap.add_argument("--slug", required=True, help="Episode slug (e.g. 01-el-5-marcado)")
    ap.add_argument("--text", required=True, help="Spoken script text")
    ap.add_argument("--config", default="config/team.json", help="Team config JSON (falls back to team.example.json)")
    ap.add_argument("--voice", default="", help="Override Edge TTS voice")
    ap.add_argument("--rate", default="", help="Override Edge TTS rate (e.g. +18%)")
    ap.add_argument("--language", default="", help="Whisper language code (default from config or 'es')")
    ap.add_argument("--whisper-model", default="small", help="Faster-Whisper model size")
    args = ap.parse_args()

    cfg_path = args.config if os.path.exists(args.config) else "config/team.example.json"
    cfg = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else {}
    voice = args.voice or cfg.get("tts_voice", "es-CO-GonzaloNeural")
    rate = args.rate or cfg.get("tts_rate", "+18%")
    lang = args.language or cfg.get("language", "es")

    os.makedirs("voiceovers", exist_ok=True)
    os.makedirs("transcripts", exist_ok=True)
    raw_mp3 = f"voiceovers/{args.slug}-raw.mp3"
    clean_mp3 = f"voiceovers/{args.slug}.mp3"
    out_json = f"transcripts/{args.slug}.json"

    print(f"[1/3] Edge TTS ({voice}, rate={rate}) -> {raw_mp3}")
    subprocess.run(["edge-tts", "--voice", voice, f"--rate={rate}", "--text", args.text, "--write-media", raw_mp3], check=True)

    print(f"[2/3] FFmpeg normalize -> {clean_mp3}")
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_mp3,
        "-af", "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,loudnorm=I=-15:TP=-1.5:LRA=9",
        "-ar", "48000", "-ac", "2", "-b:a", "192k", clean_mp3
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print(f"[3/3] Whisper ({args.whisper_model}, lang={lang}) -> {out_json}")
    model = WhisperModel(args.whisper_model, device="cpu", compute_type="int8")
    segs, info = model.transcribe(clean_mp3, language=lang, word_timestamps=True)
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
    out = {"slug": args.slug, "duration": round(info.duration, 2), "words": words}
    json.dump(out, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"OK! {clean_mp3} ({out['duration']}s, {len(words)} words) -> {out_json}")

if __name__ == "__main__":
    main()
