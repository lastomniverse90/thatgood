#!/usr/bin/env python3
"""Real styles for new releases, once a day after newrel.py. Apple only says "Alternative" or "Hip-Hop/Rap".

1. MusicBrainz: the album itself (same title and artist), the genres listeners voted for.
2. Nothing there yet: the styles this artist's own albums in the catalog share (two or more albums have to agree).
Only styles the catalog already uses are kept. Albums with neither keep Apple's label.
Writes data/styles.json {apple album id: [styles, source, day checked]} and keeps old entries. Standard library only.
"""
import json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "music-tag-lookup/1.0"; last = [0.0]
def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower()); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\(.*?\)|\[.*?\]", "", s).replace("&", "and"); return re.sub(r"[^a-z0-9]+", " ", s).strip()
def ntitle(s): return norm(re.sub(r"\s*-\s*(single|ep)$", "", str(s), flags=re.I))
flat = lambda s: re.sub(r"[^a-z0-9&]+", "", str(s).lower().replace("and", "&"))
def mb(path):
    for i in range(3):
        w = 1.1 - (time.time() - last[0])
        if w > 0: time.sleep(w)
        last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request("https://musicbrainz.org/ws/2/" + path, headers={"User-Agent": UA}), timeout=25) as r: return json.load(r)
        except Exception as e:
            if "404" in str(e): return {}
            time.sleep(5 * (i + 1))
    return None
ALIAS = {"hiphop": "hip-hop", "rnb": "r&b", "contemporaryrnb": "contemporary r&b", "electronica": "electronic", "edm": "edm", "rap": "hip-hop", "poprap": "pop rap", "randb": "r&b", "dnb": "drum and bass", "neosoul": "neo-soul"}
WIDE = {"alternative", "electronic", "pop", "rock", "hip-hop", "r&b", "soul", "metal", "jazz", "folk", "country", "dance", "experimental", "punk", "classical", "indie", "funk", "blues", "latin", "alternative rock", "world"}
class Styles:
    def __init__(self, rows):
        n = collections.Counter(s.strip().lower() for r in rows for f in (r[5], r[6]) for s in str(f or "").split(",") if s.strip())
        self.voc = {}
        for s, c in n.most_common(): self.voc.setdefault(flat(s), s)
        self.art = collections.defaultdict(list)
        for r in rows: self.art[norm(r[1])].append(r)
    def word(self, g):
        f = flat(g); return self.voc.get(f) or self.voc.get(flat(ALIAS.get(f, "")))
    def album(self, title, artist):   # -> list, [] = found with no genres, None = not found
        t, a = ntitle(title), norm(artist)
        if not t: return None
        lead = re.split(r",| & | feat\.? ", artist)[0]
        q = f'releasegroup:"{re.sub(chr(34), "", re.sub(r"\s*[-(\[].*$", "", title) or title)}" AND artist:"{lead.replace(chr(34), "")}"'
        j = mb("release-group?" + urllib.parse.urlencode({"query": q, "fmt": "json", "limit": 8}))
        if j is None: return None
        L = [x for x in j.get("release-groups", []) if ntitle(x["title"]) == t and any(norm(c.get("name", "")) in (a, norm(lead)) for c in x.get("artist-credit", []) if isinstance(c, dict))]
        if not L: return None
        d = mb(f"release-group/{L[0]['id']}?inc=genres&fmt=json") or {}
        G = sorted(d.get("genres", []), key=lambda g: -g.get("count", 0)); top = G[0]["count"] if G else 0
        out = []
        for g in G:
            w = self.word(g["name"])
            if w and w not in out and g["count"] >= max(1, top * .34): out.append(w)
        fine = [w for w in out if w not in WIDE]          # exact names first, the wide ones only when nothing better
        return (fine or out)[:4]
    def artist_own(self, artist, skip=None, year=0):
        L = [r for r in self.art.get(norm(artist), []) if ntitle(r[0]) != skip]
        if len(L) < 2: return []
        L = sorted(L, key=lambda r: -(int(r[2]) if str(r[2]).isdigit() else 0))[:4]; c = collections.Counter(); w = 0
        for i, r in enumerate(L):
            k = 1 if i < 2 else .6; w += k
            for s in {x.strip().lower() for f in (r[5], r[6]) for x in str(f or "").split(",") if x.strip()}: c[s] += k
        out = [s for s, v in c.most_common() if v >= max(1.6, w * .5)]; fine = [s for s in out if s not in WIDE]
        return (fine or out)[:3]
def main():
    a = sys.argv; mins = float(a[a.index("--minutes") + 1]) if "--minutes" in a else 14
    S = Styles(json.load(open(os.path.join(ROOT, "albums.json")))); p = os.path.join(ROOT, "data", "styles.json"); old = json.load(open(p)) if os.path.exists(p) else {}
    day = int(time.time() // 86400); N = {}
    for g in json.load(open(os.path.join(ROOT, "newrel.json")))["g"].values():
        for m in g: N[str(m[0])] = m
    # MusicBrainz answers are kept two weeks, everything else is asked again each day, oldest check first
    todo = sorted([m for k, m in N.items() if k not in old or day - old[k][2] >= (14 if old[k][1] == "m" else 1)], key=lambda m: old.get(str(m[0]), [0, 0, 0])[2]); t0 = time.time()
    for m in todo:
        if (time.time() - t0) / 60 > mins: break
        k = str(m[0]); s = S.album(m[2], m[3]); src = "m"
        if not s:
            if old.get(k, ["", ""])[1] == "m": old[k][2] = day; continue
            s, src = S.artist_own(m[3], ntitle(m[2])), "a"
        old[k] = [", ".join(s), src if s else "", day]
    json.dump(old, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
    c = collections.Counter(old[k][1] if k in old else "-" for k in N); print("new albums", len(N), "| MusicBrainz", c["m"], "| from the artist's own albums", c["a"], "| neither", c[""], "| not checked yet", c["-"])
if __name__ == "__main__": main()
