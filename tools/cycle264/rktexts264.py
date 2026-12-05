"""Cycle 264 (PREREG264, I-406): SPACE-KEEPING running-key texts for the 27-cell groups.
Symbols A-Z plus '_' (word space). Each text is cyclic with one '_' closing the wrap (end -> start reads '..LAST_FIRST..').
Carved plaintexts with the published word splits (hand-written below; asserted letter-for-letter equal to case 229's
letters-only texts in texts243.txt). Books: same files and cleaning as cycle 243 (rktexts243.py) except that, instead of
deleting non-letters, apostrophes are removed inside words and every other run of non-letters becomes one '_'.
Ciphertext texts and the KA tableau have no word spaces and are not repeated here (case 229 covers them).
Writes texts264.txt: 'name<TAB>TEXT' lines; forward and reversed."""
import re
K0 = "VIRTUALLY INVISIBLE DIGETAL INTERPRETATIT SHADOW FORCES LUCID MEMORY T IS YOUR POSITION SOS RQ"
K1 = "BETWEEN SUBTLE SHADING AND THE ABSENCE OF LIGHT LIES THE NUANCE OF IQLUSION"
K2a = ("IT WAS TOTALLY INVISIBLE HOWS THAT POSSIBLE THEY USED THE EARTHS MAGNETIC FIELD X THE INFORMATION WAS GATHERED "
       "AND TRANSMITTED UNDERGRUUND TO AN UNKNOWN LOCATION X DOES LANGLEY KNOW ABOUT THIS THEY SHOULD ITS BURIED OUT THERE "
       "SOMEWHERE X WHO KNOWS THE EXACT LOCATION ONLY WW THIS WAS HIS LAST MESSAGE X THIRTY EIGHT DEGREES FIFTY SEVEN "
       "MINUTES SIX POINT FIVE SECONDS NORTH SEVENTY SEVEN DEGREES EIGHT MINUTES FORTY FOUR SECONDS WEST")
K2c = K2a + " ID BY ROWS"
K2f = K2a + " X LAYER TWO"
K3 = ("SLOWLY DESPARATLY SLOWLY THE REMAINS OF PASSAGE DEBRIS THAT ENCUMBERED THE LOWER PART OF THE DOORWAY WAS REMOVED "
      "WITH TREMBLING HANDS I MADE A TINY BREACH IN THE UPPER LEFT HAND CORNER AND THEN WIDENING THE HOLE A LITTLE I "
      "INSERTED THE CANDLE AND PEERED IN THE HOT AIR ESCAPING FROM THE CHAMBER CAUSED THE FLAME TO FLICKER BUT PRESENTLY "
      "DETAILS OF THE ROOM WITHIN EMERGED FROM THE MIST X CAN YOU SEE ANYTHING Q")
sp = lambda s: s.replace(" ", "_")
carved = {"K0morse": K0, "K1pt": K1, "K2pt_carved": K2c, "K2pt_fixed": K2f, "K3pt": K3,
          "K123pt": " ".join([K1, K2f, K3]), "K123pt_K0": " ".join([K0, K1, K2f, K3])}
def clean(s):
    s = re.sub(r"[¬\-]\s*\n\s*", "", s)
    s = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", "", s)
    s = re.sub("[^A-Z]+", "_", s.upper())
    return s.strip("_")
if __name__ == "__main__":
    old = dict(l.split() for l in open("texts243.txt") if l.strip())
    for n, t in carved.items():
        assert t.replace(" ", "") == old[n], n
    c = clean(open("carter1.txt", encoding="utf-8", errors="ignore").read())
    g = open("smith59783.txt", encoding="utf-8", errors="ignore").read()
    g = g[g.find("*** START"):g.find("*** END")]; g = g[g.find("\n"):]
    s = clean(g)
    out = []
    for n, t in list(carved.items()) + [("carter1", c), ("smith", s)]:
        t = sp(t) + "_"                       # cyclic, one space at the wrap
        out.append((n, t)); out.append((n + "_rev", t[-2::-1] + "_"))
    with open("texts264.txt", "w") as f:
        for n, t in out: f.write(f"{n}\t{t}\n")
    for n, t in out: print(n, len(t), t.count("_"), t[:50])
    print("letters-only carter1 == case 229:", c.replace("_", "") == old["carter1"], len(c.replace('_','')), len(old["carter1"]))
    print("letters-only smith == case 229:", s.replace("_", "") == old["smith"], len(s.replace('_','')), len(old["smith"]))
