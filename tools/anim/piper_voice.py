"""Optional offline English narration. Set YOUTOP_PIPER to a local aligned Piper voice.

Needs piper-tts[alignment] (1.9.2). Sentence synthesis preserves the voice's prosody.
Word positions are mapped onto its actual phoneme durations, including contractions
and words that run together. No audio service or remote fallback is used.
"""
from difflib import SequenceMatcher
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re
import wave


@lru_cache(maxsize=1)
def _voice(model):
    from piper_tts import PiperVoice
    return PiperVoice.load(model, include_alignments=True)


def _tokens(voice, words, audio):
    """Locate word boundaries on the continuous stream, ignoring stress and punctuation."""
    reference, starts = [], []
    for w in words:
        starts.append(len(reference))
        reference.extend(p for s in voice.phonemize(w) for p in s if p.isalpha())
    spoken, times, sample = [], [], 0
    for p in audio.phoneme_alignments:
        if p.phoneme.isalpha():
            spoken.append(p.phoneme)
            times.append(sample)
        sample += int(p.num_samples)
    if not spoken:
        raise ValueError(f"No speech in {words}")
    times.append(sample)
    pairs = {a+i: b+i for a, b, n in SequenceMatcher(
        None, reference, spoken, autojunk=False).get_matching_blocks() for i in range(n)}
    pairs[0] = 0
    pairs[len(reference)] = len(spoken)
    # A reduced vowel in connected speech may differ from the word read alone.
    for i in starts:
        if i not in pairs:
            lo = max(j for j in pairs if j < i)
            hi = min(j for j in pairs if j > i)
            pairs[i] = round(pairs[lo] + (pairs[hi]-pairs[lo]) * (i-lo)/(hi-lo))
    for i, j in enumerate(starts):
        t0 = times[pairs[j]]
        t1 = times[pairs[starts[i+1]]] if i+1 < len(starts) else sample
        if t1 <= t0:
            raise ValueError(f"Check alignment near {words[i]} in {words}")
        yield t0, t1


def synthesize(text, model, cache, pace=1.11):
    from piper_tts import SynthesisConfig
    path = Path(model).resolve()
    stat = path.stat()
    key = sha256(str((text, path, stat.st_mtime_ns, pace, 1)).encode()).hexdigest()[:22]
    wav, meta = cache / (key + ".wav"), cache / (key + ".json")
    if wav.is_file() and meta.is_file():
        return wav, json.loads(meta.read_text())
    voice = _voice(model)
    rate = voice.config.sample_rate
    config = SynthesisConfig(length_scale=pace, noise_scale=.51, noise_w_scale=.48)
    data, result = bytearray(), []
    for sentence in re.split(r"(?<=[.?!]) +", text):
        spoken = sentence.replace("Fallot", "Fah low")
        chunks = list(voice.synthesize(spoken, syn_config=config, include_alignments=True))
        if len(chunks) != 1 or not chunks[0].phoneme_alignments:
            raise ValueError(f"Expected one aligned sentence for {sentence!r}")
        chunk = chunks[0]
        if result:
            data.extend(bytes(2 * int(rate * .32)))
        base = len(data) // 2
        words = [w.rstrip(".,?!") for w in sentence.split()]
        for w, (start, end) in zip(words, _tokens(voice, words, chunk)):
            result.append(dict(text=w, t=round((start+base)/rate, 4), d=round((end-start)/rate, 4)))
        data.extend(chunk.audio_int16_bytes)
    with wave.open(str(wav), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", ""))
        out.writeframes(data)
    meta.write_text(json.dumps(result))
    return wav, result
