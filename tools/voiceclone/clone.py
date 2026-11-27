#!/usr/bin/env python3
"""Narration in the user's own (consented) voice with Chatterbox (MIT, runs locally).

Usage:
  .venv/bin/python clone.py --ref refs/me.wav --lines lines.json --out out/ [--takes 3] [--gpu]
  .venv/bin/python clone.py --text "Hello there" --out out/        # default voice, smoke test

lines.json: [{"id": "m_hook", "spoken": "...", "exaggeration": 0.5-1.0 (optional emotion), "cfg": (optional), "expect": "literal transcript if spoken is spelled for the voice" (optional), "lang": "en"|"hi" (optional)}]
Takes are ranked by Whisper (small, CPU): the take whose transcript best matches `expect` wins.
Language: Devanagari text -> multilingual model (hi); everything else -> English model (Hinglish in Latin script reads fine).
Writes out/<id>_t<N>.wav for every take and out/<id>.wav = the picked take, plus out/takes.json.
Only clone a voice you own or have explicit permission for. Chatterbox watermarks its output (PerTh).
"""
import argparse, json, re, sys
from pathlib import Path

DEVA = re.compile(r"[ऀ-ॿ]")


def lang_of(line):
    return line.get("lang") or ("hi" if DEVA.search(line["spoken"]) else "en")


def norm(t):
    return re.sub(r"[^\w\s]", "", t.lower()).split()


def score(heard, expected):
    """Word-level similarity 0..1 between what Whisper heard and what the line should say."""
    import difflib
    return difflib.SequenceMatcher(None, norm(heard), norm(expected)).ratio()


def pick(takes, words):
    """Fallback without Whisper: duration closest to ~2.4 words/s."""
    want = max(1.0, words / 2.4)
    return min(takes, key=lambda t: abs(t[1] - want))


_asr = None


def heard(path, lang):
    global _asr
    import subprocess
    import numpy as np
    from faster_whisper import WhisperModel
    if _asr is None:
        _asr = WhisperModel("small", device="cpu", compute_type="int8")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    segs, _ = _asr.transcribe(np.frombuffer(raw, np.float32), language=lang)
    return " ".join(s.text.strip() for s in segs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref")
    ap.add_argument("--lines")
    ap.add_argument("--text")
    ap.add_argument("--out", default="out")
    ap.add_argument("--takes", type=int, default=1)
    ap.add_argument("--min-score", type=float, default=0.85, help="re-generate (up to --max-takes) while Whisper scores a take below this")
    ap.add_argument("--max-takes", type=int, default=3)
    ap.add_argument("--force", action="store_true", help="re-generate lines whose wav already exists")
    ap.add_argument("--gpu", action="store_true", help="use CUDA (needs ~3 GB free VRAM; a 4 GB laptop GPU shared with the desktop is not enough)")
    ap.add_argument("--exaggeration", type=float, default=0.5)
    ap.add_argument("--cfg", type=float, default=0.5)
    a = ap.parse_args()

    import torch, torchaudio as ta
    from chatterbox.tts import ChatterboxTTS
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS

    lines = json.loads(Path(a.lines).read_text()) if a.lines else [{"id": "smoke", "spoken": a.text or "Hello, this is a test."}]
    device = "cuda" if a.gpu and torch.cuda.is_available() else "cpu"
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    models = {}

    def load(lang, dev):
        return ChatterboxTTS.from_pretrained(device=dev) if lang == "en" else ChatterboxMultilingualTTS.from_pretrained(device=torch.device(dev))

    def model(lang):
        if lang not in models:
            models[lang] = load(lang, device)
        return models[lang]

    prev = out / "takes.json"
    report = json.loads(prev.read_text()) if prev.exists() else {}
    for line in lines:
        lang = lang_of(line)
        done = out / f"{line['id']}.wav"
        exg = line.get("exaggeration", a.exaggeration)  # per-line emotion: ~0.5 neutral, 0.7-1.0 expressive
        cfg = line.get("cfg", a.cfg)
        prior = report.get(line["id"], {})
        if done.exists() and not a.force and prior.get("spoken") == line["spoken"] and prior.get("exaggeration", a.exaggeration) == exg and prior.get("cfg", a.cfg) == cfg:
            print(line["id"], "cached", flush=True)  # unchanged line: never re-generate
            continue
        m = model(lang)
        expect = line.get("expect", line["spoken"])
        takes, rated, n = [], [], 0
        try:
            # --takes up front, then extra takes only while the best is below --min-score
            while n < a.takes or (n < a.max_takes and max(score(t[2], expect) for t in rated) < a.min_score):
                n += 1
                kw = dict(audio_prompt_path=a.ref, exaggeration=exg, cfg_weight=cfg)
                wav = m.generate(line["spoken"], **kw) if lang == "en" else m.generate(line["spoken"], language_id=lang, **kw)
                p = out / f"{line['id']}_t{n}.wav"
                ta.save(str(p), wav, m.sr)
                takes.append((p, wav.shape[-1] / m.sr))
                rated.append((p, takes[-1][1], heard(p, lang)))
            best = max(rated, key=lambda t: score(t[2], expect))
            info = {"heard": best[2], "score": round(score(best[2], expect), 2), "scores": [round(score(t[2], expect), 2) for t in rated]}
        except ImportError:
            best, info = pick(takes, len(expect.split())), {}
        (out / f"{line['id']}.wav").write_bytes(best[0].read_bytes())
        report[line["id"]] = {"spoken": line["spoken"], "exaggeration": exg, "cfg": cfg, "lang": lang, "picked": best[0].name, "seconds": round(best[1], 2), "takes": [round(t[1], 2) for t in takes], **info}
        print(line["id"], report[line["id"]], flush=True)
        prev.write_text(json.dumps(report, indent=1, ensure_ascii=False))  # save as we go
    (out / "takes.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        assert pick([("a", 1.0), ("b", 4.0), ("c", 9.0)], 10)[0] == "b"  # 10 words ≈ 4.2 s
        assert score("Zipply replies in seconds.", "Zipply replies in seconds") == 1.0
        assert score("Zippy replied in seconds", "Zipply replies in seconds") < score("Zipply replies in second", "Zipply replies in seconds")
        assert lang_of({"spoken": "नमस्कार"}) == "hi" and lang_of({"spoken": "Hi there"}) == "en"
        print("selftest ok"); sys.exit()
    main()
