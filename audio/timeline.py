# Sultana picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 2.935, 2: 6.553, 3: 12.19, 4: 14.607, 5: 19.535, 6: 24.598, 7: 28.735, 8: 32.27, 9: 38.098, 10: 40.379, 11: 43.887, 12: 49.634, 13: 51.859, 14: 55.45, 15: 58.413, 16: 60.065}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[2]                       # 5.729 hook -> setting
SETTING_END = SENT[4]                    # 14.004 dangerous secret
HOOP = SENT[4]
SLIP = SENT[4]                           # nobody tested
BURST_SENT = SENT[4]                     # roll sentence (dropout)
BURST = SENT[4]                             # final list begins
NOWARN = SENT[5]
BLAST = SENT[8]                             # capsize completes
WALL = SENT[8] + 1.5
GALLONS = SENT[9]
WAVE = SENT[4]
TEA = SENT[10]
WAKE = SENT[8]
SNAP = SENT[4]
DIED2 = SENT[12]
LUCKILY = SENT[6]
UNLUCKY = SENT[7]
VAT = SENT[9]
HOOPS = SENT[10]
STRAIN = SENT[10]
BALLOON = SENT[9]
POP = SENT[11]                              # bookcase tips
AFTER = SENT[12]
CENTURY = SENT[13]
THEATRE = SENT[14]
STILL = SENT[15]
END = DUR

# music dropout: silent from the impact sentence through the deadpan start
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
