"""Lokalny polski TTS (ZASTĘPSTWO lektora) – espeak-ng przez ctypes.

Biblioteka i dane głosów pochodzą z pakietu PyPI `espeakng-loader`
(instalowanego wyłącznie w venv projektu). Brak wywołań sieciowych.
Docelowo lektor = nagranie autora; ten moduł służy tylko do prototypów
i wyznaczania czasu scen.

Użycie jako biblioteka:
    from tts_pl import synth_to_wav
    dur = synth_to_wav("Tekst.", "out.wav", rate=150)
"""
import ctypes
import wave
import struct
import sys

import espeakng_loader

AUDIO_OUTPUT_SYNCHRONOUS = 0x02  # zwraca próbki do callbacku, bez odtwarzania
espeakCHARS_UTF8 = 1
POS_CHARACTER = 1
espeakRATE = 1
espeakVOLUME = 2
espeakPITCH = 3
espeakRANGE = 4

_lib = None
_rate = None
_buf = []

CALLBACK = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short),
                            ctypes.c_int, ctypes.c_void_p)


@CALLBACK
def _cb(wav, n, events):
    if n > 0 and wav:
        _buf.append(ctypes.string_at(wav, n * 2))
    return 0


def _init():
    global _lib, _rate
    if _lib is not None:
        return
    _lib = ctypes.CDLL(espeakng_loader.get_library_path())
    data = espeakng_loader.get_data_path().encode()
    _lib.espeak_Initialize.restype = ctypes.c_int
    _rate = _lib.espeak_Initialize(AUDIO_OUTPUT_SYNCHRONOUS, 0, ctypes.c_char_p(data), 0)
    if _rate <= 0:
        raise RuntimeError("espeak_Initialize nie powiódł się")
    _lib.espeak_SetSynthCallback(_cb)
    if _lib.espeak_SetVoiceByName(b"pl") != 0:
        raise RuntimeError("Brak głosu 'pl' w danych espeak-ng")


def synth_pcm(text, rate=150, pitch=40, rng=40):
    """Zwraca (bytes PCM s16le mono, sample_rate)."""
    _init()
    _lib.espeak_SetParameter(espeakRATE, int(rate), 0)
    _lib.espeak_SetParameter(espeakPITCH, int(pitch), 0)
    _lib.espeak_SetParameter(espeakRANGE, int(rng), 0)
    _buf.clear()
    b = text.encode("utf-8")
    err = _lib.espeak_Synth(ctypes.c_char_p(b), len(b) + 1, 0, POS_CHARACTER, 0,
                            espeakCHARS_UTF8, None, None)
    if err != 0:
        raise RuntimeError(f"espeak_Synth błąd {err}")
    _lib.espeak_Synchronize()
    return b"".join(_buf), _rate


def write_wav(pcm, sr, path):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm)


def silence(seconds, sr):
    return b"\x00\x00" * int(seconds * sr)


def synth_to_wav(text, path, rate=150):
    pcm, sr = synth_pcm(text, rate=rate)
    write_wav(pcm, sr, path)
    return len(pcm) / 2 / sr


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("użycie: python -I tts_pl.py 'tekst' wyjscie.wav")
        sys.exit(1)
    d = synth_to_wav(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[2]}: {d:.2f} s")
