"""Local English narration with word cues from Kokoro's own predicted durations.

The v1.0 graph computes a frame count for every token. Expose those counts in
a separate, local model copy once. The audio path and model weights stay intact.
See docs/animation-guide.md for setup and model versions.
"""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
import wave

RATE = 24000
STYLE = {"af_heart": .68, "af_bella": .22, "af_sarah": .10}
# Kokoro US pronunciation symbols. Keep spelling intact in the captions.
READ = {
    "aorta": "ˌAˈɔɹtə", "aortic": "ˌAˈɔɹtɪk",
    "arteries": "ˈɑɹtəɹiz", "artery": "ˈɑɹtəɹi", "atrial": "ˈAtɹiəl", "atrium": "ˈAtɹiəm",
    "nikaidoh": "nˌikˈIdO", "fallot": "fəlˈO", "primum": "pɹˈIməm",
    "cava": "kˈAvə", "caval": "kˈAvəl", "atria": "ˈAtɹiə",
    "confluence": "kˈɑnfluəns", "sutureless": "sˈuʧəɹləs",
    "arterioles": "ɑɹtˈɪɹiˌOlz", "pulmonary": "pˈʊlmənˌɛɹi",
    "tricuspid": "tɹIkˈʌspɪd", "cyanosis": "sˌIənˈOsɪs",
    "cannula": "kˈænjələ", "close": "klˈOz", "lead": "lˈid",
    "a": "ə", "an": "ən", "of": "əv", "to": "tə", "and": "ənd",
    "for": "fəɹ", "from": "fɹəm", "can": "kən", "than": "ðən",
}


def instrument(source, dest):
    import onnx
    if dest.exists() or dest.resolve() == source.resolve():
        raise FileExistsError(f"Choose a new file for the timed model: {dest}")
    model = onnx.load(source)
    name = "/encoder/Clip_output_0"
    if not any(n.op_type == "Clip" and name in n.output for n in model.graph.node):
        raise ValueError("Expected the Kokoro v1.0 duration predictor")
    model.graph.output.append(onnx.helper.make_tensor_value_info(
        name, onnx.TensorProto.FLOAT, [1, "tokens_in_sentence"]))
    onnx.save(model, dest)


@lru_cache(maxsize=1)
def lexicon():
    from importlib.resources import files
    from misaki.espeak import EspeakFallback
    lex = {}
    for part in ["silver", "gold"]:
        lex.update(json.loads(files("misaki.data").joinpath(f"us_{part}.json").read_text()))
    return {**lex, **READ}, EspeakFallback(british=False)


@lru_cache(maxsize=2048)
def pronounce(word):
    lex, fallback = lexicon()
    value = lex.get(word)
    if isinstance(value, dict):
        value = value.get("DEFAULT")
    if not value:
        value, _ = fallback(SimpleNamespace(text=word))
    if not value:
        raise ValueError(f"Spell out {word!r} for the narrator")
    return value.replace("ɾ", "T").replace("ʔ", "t")


def phonemes(words):
    parts = []
    for i, word in enumerate(words):
        key = word.lower().rstrip(",.:;?!").replace("’", "'")
        tail = word[len(key):]
        prev = words[i-1].lower().strip(",.:;?!") if i else ""
        if key == "a" and prev in {"option", "answer", "cannon", "letter"}:
            ph = "ˈA"
        elif key == "the":
            vowel = i + 1 < len(words) and words[i+1][0].lower() in "aeiou"
            ph = "ði" if vowel and not words[i+1].lower().startswith("aort") else "ðə"
        else:
            ph = " ".join(pronounce(piece) for piece in key.split("-"))
        parts.append(ph + tail)
    return parts


@lru_cache(maxsize=1)
def engine(model, voices):
    import numpy as np
    import onnxruntime as ort
    from kokoro_onnx.config import DEFAULT_VOCAB
    options = ort.SessionOptions()
    options.intra_op_num_threads = 3
    session = ort.InferenceSession(str(model), sess_options=options, providers=["CPUExecutionProvider"])
    with np.load(voices, allow_pickle=False) as bank:
        style = sum(weight * bank[name] for name, weight in STYLE.items())
    return session, style, DEFAULT_VOCAB


def synthesize(text, model, cache, speed=.925):
    import numpy as np
    model = Path(model).resolve()
    voices = model.with_name("voices-v1.0.bin")
    stamp = [(str(f), f.stat().st_mtime_ns) for f in [model, voices]]
    words = text.split()
    parts = phonemes(words)
    key = sha256(repr((text, stamp, STYLE, parts, speed, 1)).encode()).hexdigest()[:24]
    wav, meta = cache / (key + ".wav"), cache / (key + ".json")
    if wav.exists() and meta.exists():
        return wav, json.loads(meta.read_text())
    session, style, vocab = engine(model, voices)
    # Speak a whole thought at once so the voice carries across word boundaries.
    seq = " ".join(parts)
    extra = set(seq) - set(vocab)
    if extra or len(seq) > 510:
        raise ValueError(f"Check the pronunciation ({len(seq)} symbols, unknown {extra}): {seq}")
    tokens = [vocab[c] for c in seq]
    audio, frames = session.run(None, dict(tokens=np.array([[0, *tokens, 0]], dtype=np.int64),
        style=style[len(tokens)-1], speed=np.array([speed], dtype=np.float32)))
    audio = audio.ravel()
    frames = frames.ravel()
    if len(frames) != len(seq)+2 or not np.all(frames > 0) or not np.isfinite(audio).all():
        raise ValueError("Invalid timing or samples from Kokoro")
    edges = np.rint(np.cumsum(frames) * (len(audio)/frames.sum())).astype(int)
    # Retain a short lead before the first consonant, plus the whole release.
    start = max(0, int(edges[0]) - round(.09 * RATE))
    times = (edges-start) / RATE
    pos, result = 0, []
    for w, p in zip(words, parts):
        t0 = times[pos]
        t1 = times[pos+len(p)]
        result.append(dict(text=w.rstrip(",.;:?!"), t=round(float(t0), 4), d=round(float(t1-t0), 4)))
        pos += len(p) + 1
    audio = audio[start:]
    audio *= .93 / max(.93, float(np.max(np.abs(audio))))
    with wave.open(str(wav), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", ""))
        out.writeframes((audio * 32767).astype("<i2").tobytes())
    meta.write_text(json.dumps(result))
    return wav, result


if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser(description="Expose word timing in a local Kokoro v1.0 model copy")
    cli.add_argument("source", type=Path)
    cli.add_argument("destination", type=Path)
    args = cli.parse_args()
    instrument(args.source, args.destination)
