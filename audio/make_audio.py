"""Turn a lecture script into an MP3 with the Kokoro speech engine.

Usage: python make_audio.py MODEL_DIR SCRIPT.txt OUTPUT.mp3 [VOICE]

Needs: pip install kokoro-onnx soundfile, ffmpeg, and the two Kokoro model
files (kokoro-v1.0.onnx, voices-v1.0.bin) in MODEL_DIR.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

# Paragraphs after which the listener gets time to think, in seconds.
THINKING_TIME = {"Have a go.": 5.0, "Work it out before I tell you.": 5.0, "What's the coverage?": 5.0}
PARAGRAPH_GAP = 0.5
SPEED = 1.05
# A voice may be a blend of two, such as "bf_emma+af_heart": half of each.
DEFAULT_VOICE = "bf_emma+af_heart"

# Words the engine gets wrong, written in its phoneme alphabet.
PRONUNCIATIONS = {
    "bacteriochlorophyll": "bak\u02cct\u026a\u0259\u0279\u026a\u0259\u028akl\u02c8\u0252\u0279\u0259f\u02cc\u026al",
    "chlorophyll": "kl\u02c8\u0252\u0279\u0259f\u02cc\u026al",
    "chloroplasts": "kl\u02c8\u0252\u0279\u0259pl\u02cc\u0251\u02d0sts",
    "ribosomes": "\u0279\u02c8a\u026ab\u0259s\u02cc\u0259\u028amz",
    "Sanger": "s\u02c8a\u014b\u0259",
    "nucleotides": "nj\u02c8u\u02d0kl\u026a\u0259t\u02cca\u026adz",
    "nucleotide": "nj\u02c8u\u02d0kl\u026a\u0259t\u02cca\u026ad",
    "carotenoids": "k\u0259\u0279\u02c8\u0252t\u026an\u02cc\u0254\u026adz",
    "denaturation": "di\u02d0n\u02cce\u026at\u0283\u0259\u0279\u02c8e\u026a\u0283\u0259n",
    "cytoplasm": "s\u02c8a\u026at\u0259\u028apl\u02ccaz\u0259m",
    "helices": "h\u02c8i\u02d0l\u026as\u02cci\u02d0z",
    "ribosome": "\u0279\u02c8a\u026ab\u0259s\u02cc\u0259\u028am",
    "telomerase": "t\u026al\u02c8\u0252m\u0259\u0279\u02cce\u026az",
    "telomeres": "t\u02c8\u025bl\u0259m\u02cc\u026a\u0259z",
    "polymerase": "p\u02c8\u0252l\u026am\u0259\u0279\u02cce\u026az",
    "Okazaki": "\u02cc\u0259\u028ak\u0259z\u02c8\u0251\u02d0ki",
    "Poisson": "pw\u02c8\u0251\u02d0s\u0252n",
    "Hochberg": "h\u02c8\u0252kb\u025c\u02d0\u0261",
    "contigs": "k\u02c8\u0252nt\u026a\u0261z",
    "nanopore": "n\u02c8an\u0259\u028ap\u02cc\u0254\u02d0",
    "proteome": "p\u0279\u02c8\u0259\u028ati\u02d0\u02cc\u0259\u028am",
    "phylogenetic": "f\u02cca\u026al\u0259\u028ad\u0292\u0259n\u02c8\u025bt\u026ak",
    "ultraviolet": "\u02cc\u028clt\u0279\u0259v\u02c8a\u026a\u0259l\u0259t",
    "rebuild": "\u0279\u02cci\u02d0b\u02c8\u026ald",
    "rebuilt": "\u0279\u02cci\u02d0b\u02c8\u026alt",
    "exons": "\u02c8\u025bks\u0252nz",
    "exon": "\u02c8\u025bks\u0252n",
    "E coli": "\u02c8i\u02d0 k\u02c8\u0259\u028ala\u026a",
    "de novo": "de\u026a n\u02c8\u0259\u028av\u0259\u028a",
    "fasta": "f\u02c8ast\u02cce\u026a",
    "D E seq two": "d\u02c8i\u02d0 \u02c8i\u02d0 s\u02c8i\u02d0k t\u02c8u\u02d0",
}


def voice_style(kokoro, name):
    styles = [kokoro.get_voice_style(part) for part in name.split("+")]
    return sum(styles) / len(styles)


def phonemes(kokoro, text):
    """Phonemize a paragraph, then swap in the corrected pronunciations."""
    result = kokoro.tokenizer.phonemize(text, "en-gb")
    for word, correct in PRONUNCIATIONS.items():
        wanted = len(re.findall(rf"\b{word}\b", text, flags=re.IGNORECASE))
        if not wanted:
            continue
        default = kokoro.tokenizer.phonemize(word, "en-gb")
        found = result.count(default)
        result = result.replace(default, correct)
        if found < wanted:
            print(f"warning: could not correct '{word}' in: {text[:60]}")
    return result


def main(model_dir, script, output, voice=DEFAULT_VOICE):
    models = Path(model_dir)
    kokoro = Kokoro(str(models / "kokoro-v1.0.onnx"), str(models / "voices-v1.0.bin"))
    paragraphs = [p.strip() for p in Path(script).read_text(encoding="utf-8").split("\n\n") if p.strip()]

    style = voice_style(kokoro, voice)
    audio, rate = [], None
    for text in paragraphs:
        samples, rate = kokoro.create(phonemes(kokoro, text), voice=style, speed=SPEED,
                                      lang="en-gb", is_phonemes=True)
        pause = next((s for end, s in THINKING_TIME.items() if text.endswith(end)), PARAGRAPH_GAP)
        if text.startswith(("One. ", "Two. ", "Three. ")):
            pause = 3.0
        audio += [samples, np.zeros(int(rate * pause), dtype=samples.dtype)]

    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "lecture.wav"
        sf.write(wav, np.concatenate(audio), rate)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                        "-codec:a", "libmp3lame", "-qscale:a", "5", str(output)], check=True)
    print(f"{output}: {sum(len(a) for a in audio) / rate / 60:.1f} minutes")


if __name__ == "__main__":
    main(*sys.argv[1:])
