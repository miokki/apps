"""Generator pionowych filmów 1080x1920 ze scenariusza JSON.

Użycie (z katalogu repo):
  .venv/bin/python -I src/make_video.py SCENARIUSZ.json KATALOG_WYJŚCIOWY [--voice-dir DIR] [--stills]

  --voice-dir DIR  zamiast syntezatora użyj własnych nagrań: DIR/scene_01.wav, scene_02.wav ...
                   (mono/stereo, dowolne sr; czas sceny = długość nagrania + pauza)
  --stills         zamiast filmu zapisz po jednej klatce PNG z każdej sceny (podgląd)

Wynik: film.mp4, napisy.srt, timing.json, lektor.wav
"""
import json
import os
import re
import subprocess
import sys
import time
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image  # noqa: E402

import vidlib  # noqa: E402
from vidlib import W, H, FPS, Captions, placeholder_badge  # noqa: E402
import akta  # noqa: E402
import obraz  # noqa: E402

KINDS = {}
KINDS.update(akta.KINDS)
KINDS.update(obraz.KINDS)

SCENE_GAP = 0.45   # pauza po scenie (s)
SENT_GAP = 0.14    # pauza między zdaniami (s)
SR = 22050


def split_sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", text.strip())
    return [p for p in parts if p]


def chunk_words(sentence, max_words=5):
    w = sentence.split()
    out, cur = [], []
    for x in w:
        cur.append(x)
        if len(cur) >= max_words or re.search(r"[,:;–]$", x):
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def read_wav_mono(path):
    with wave.open(path, "rb") as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16 if sw == 2 else np.int32)
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    data = data.astype(np.float32) / (32768.0 if sw == 2 else 2 ** 31)
    if sr != SR:  # proste przepróbkowanie liniowe
        n = int(len(data) * SR / sr)
        data = np.interp(np.linspace(0, len(data) - 1, n), np.arange(len(data)), data).astype(np.float32)
    return data


def build_audio(script, voice_dir=None):
    """Zwraca (próbki float32, lista scen z czasami, lista napisów)."""
    import tts_pl
    rate = script.get("tts_rate", 170)
    audio, scenes, caps = [], [], []
    t = 0.0
    for i, sc in enumerate(script["scenes"]):
        start = t
        text = sc.get("voice", "").strip()
        if voice_dir:
            path = os.path.join(voice_dir, f"scene_{i + 1:02d}.wav")
            seg = read_wav_mono(path)
            audio.append(seg)
            dur = len(seg) / SR
            # napisy: proporcjonalnie do długości tekstu
            chunks = [c for s in split_sentences(text) for c in chunk_words(s)]
            tot = sum(len(c) for c in chunks) or 1
            tt = t
            for c in chunks:
                d = dur * len(c) / tot
                caps.append((tt, tt + d, c))
                tt += d
            t += dur
        else:
            for s in split_sentences(text):
                pcm, sr = tts_pl.synth_pcm(s, rate=rate)
                seg = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
                # obcięcie ciszy na końcu
                nz = np.nonzero(np.abs(seg) > 0.01)[0]
                if len(nz):
                    seg = seg[: nz[-1] + int(0.05 * sr)]
                d = len(seg) / sr
                chunks = chunk_words(s)
                tot = sum(len(c) for c in chunks) or 1
                tt = t
                for c in chunks:
                    cd = d * len(c) / tot
                    caps.append((tt, tt + cd, c))
                    tt += cd
                audio.append(seg)
                audio.append(np.zeros(int(SENT_GAP * SR), np.float32))
                t += d + SENT_GAP
        min_d = sc.get("min_dur", 2.5)
        pad = max(SCENE_GAP, min_d - (t - start))
        audio.append(np.zeros(int(pad * SR), np.float32))
        t += pad
        scenes.append({"i": i, "kind": sc["kind"], "start": round(start, 3), "dur": round(t - start, 3)})
    return np.concatenate(audio), scenes, caps


def pad_music(n, chords, gain=0.05, seed=0):
    """Własne tło dźwiękowe (syntezowane): wolne akordy sinusoidalne z obwiednią."""
    tt = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    seg = 8.0
    for k in range(int(n / SR / seg) + 1):
        freqs = chords[k % len(chords)]
        s0 = int(k * seg * SR)
        s1 = min(n, int((k + 1) * seg * SR + 2 * SR))
        if s0 >= n:
            break
        x = tt[s0:s1] - k * seg
        env = np.clip(x / 2.0, 0, 1) * np.clip((seg + 2 - x) / 2.0, 0, 1)
        for f in freqs:
            out[s0:s1] += (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x)) * env / len(freqs)
    fade = np.clip(np.minimum(tt / 1.5, (tt[-1] - tt) / 2.0), 0, 1)
    return (out * gain * fade).astype(np.float32)


CHORDS = {
    "akta": [[110.0, 130.81, 164.81], [98.0, 116.54, 146.83], [87.31, 110.0, 130.81], [98.0, 123.47, 146.83]],
    "obraz": [[130.81, 164.81, 196.0], [110.0, 130.81, 164.81], [87.31, 110.0, 130.81], [98.0, 123.47, 146.83]],
}


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def srt_time(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    spath, outdir = args[0], args[1]
    voice_dir = args[args.index("--voice-dir") + 1] if "--voice-dir" in args else None
    stills = "--stills" in args
    os.makedirs(outdir, exist_ok=True)
    with open(spath, encoding="utf-8") as f:
        script = json.load(f)
    T0 = time.time()
    voice, scenes, caps = build_audio(script, voice_dir)
    total = len(voice) / SR
    music = pad_music(len(voice), CHORDS.get(script.get("style", "akta"), CHORDS["akta"]),
                      gain=script.get("music_gain", 0.045))
    peak = np.max(np.abs(voice)) or 1
    mix = voice / peak * 0.85 + music
    write_wav(os.path.join(outdir, "lektor.wav"), mix)
    t_audio = time.time() - T0

    with open(os.path.join(outdir, "napisy.srt"), "w", encoding="utf-8") as f:
        for k, (a, b, c) in enumerate(caps, 1):
            f.write(f"{k}\n{srt_time(a)} --> {srt_time(b)}\n{c}\n\n")

    objs = []
    for sc, meta in zip(script["scenes"], scenes):
        cls = KINDS[sc["kind"]]
        objs.append(cls(sc.get("params", {}), meta["dur"], seed=100 + meta["i"]))
    badge = placeholder_badge() if not voice_dir else None
    capr = Captions()

    def render(tg):
        k = 0
        while k + 1 < len(scenes) and tg >= scenes[k + 1]["start"]:
            k += 1
        lt = tg - scenes[k]["start"]
        img = objs[k].frame(lt)
        # przejście: krótkie przenikanie do następnej sceny
        nxt = k + 1
        if nxt < len(scenes):
            rem = scenes[nxt]["start"] - tg
            if rem < 0.25:
                img2 = objs[nxt].frame(0.0)
                img = Image.blend(img, img2, 1 - rem / 0.25)
        cap = ""
        for (a, b, c) in caps:
            if a <= tg < b:
                cap = c
                break
        capr.draw(img, cap)
        if badge is not None:
            img.alpha_composite(badge, (24, 24))
        return img.convert("RGB")

    T1 = time.time()
    if stills:
        for meta in scenes:
            render(meta["start"] + meta["dur"] * 0.7).save(os.path.join(outdir, f"klatka_{meta['i'] + 1:02d}.png"))
        print(f"klatki zapisane w {outdir}")
        return
    nframes = int(np.ceil(total * FPS))
    out_mp4 = os.path.join(outdir, "film.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", os.path.join(outdir, "lektor.wav"),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(nframes):
        proc.stdin.write(render(fi / FPS).tobytes())
        if fi % 300 == 0:
            print(f"  klatka {fi}/{nframes}", flush=True)
    proc.stdin.close()
    proc.wait()
    t_render = time.time() - T1
    timing = {"duration_s": round(total, 2), "frames": nframes, "audio_s": round(t_audio, 1),
              "render_encode_s": round(t_render, 1), "total_wall_s": round(time.time() - T0, 1),
              "scenes": scenes, "voice": "own recordings" if voice_dir else "espeak-ng pl (placeholder)"}
    with open(os.path.join(outdir, "timing.json"), "w", encoding="utf-8") as f:
        json.dump(timing, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in timing.items() if k != "scenes"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
