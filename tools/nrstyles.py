#!/usr/bin/env python3
"""Real styles for new releases, once a day after newrel.py. Apple only says "Alternative" or "Hip-Hop/Rap".

MusicBrainz: the album itself (same title and artist), the genres listeners voted for.
Nothing is ever worked out from the artist's other albums (owner's rule: no guessed album data). Albums MusicBrainz has no
genres for keep Apple's label. Only styles the catalog already uses are kept.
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
    for i in range(6):   # it is often busy for a few seconds
        w = 1.1 - (time.time() - last[0])
        if w > 0: time.sleep(w)
        last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request("https://musicbrainz.org/ws/2/" + path, headers={"User-Agent": UA}), timeout=20) as r: return json.load(r)
        except Exception as e:
            if "404" in str(e): return {}
            time.sleep(3 * (i + 1))
    return None   # no answer, which is not the same as "no genres"
ALIAS = {"hiphop": "hip-hop", "rnb": "r&b", "contemporaryrnb": "contemporary r&b", "electronica": "electronic", "edm": "edm", "rap": "hip-hop", "poprap": "pop rap", "randb": "r&b", "dnb": "drum and bass", "neosoul": "neo-soul"}
# West Coast, East Coast and Southern hip hop mean the sound, not where someone is from (owner's rule), so they are never taken from a vote
PLACE = {"west coast hip hop", "east coast hip hop", "southern hip hop"}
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
    def find(self, L):   # several albums in one question -> {apple id: release group, or None when it isn't there}; None = no answer
        P, qs = [], []
        for m in L:
            lead = re.split(r",| & | feat\.? ", m[3])[0]; P.append((m, ntitle(m[2]), norm(m[3]), norm(lead)))
            qs.append(f'(releasegroup:"{re.sub(chr(34), "", re.sub(r"\s*[-(\[].*$", "", m[2]) or m[2])}" AND artist:"{lead.replace(chr(34), "")}")')
        j = mb("release-group?" + urllib.parse.urlencode({"query": " OR ".join(qs), "fmt": "json", "limit": 100}))
        if not j or "release-groups" not in j: return None
        out = {}
        for m, t, a, lead in P:
            H = [x for x in j["release-groups"] if t and ntitle(x["title"]) == t and any(norm(c.get("name", "")) in (a, lead) for c in x.get("artist-credit", []) if isinstance(c, dict))]
            out[str(m[0])] = next((x for x in H if x.get("tags")), H[0] if H else None)
        return out
    def genres(self, rg):   # -> list, None = no answer
        d = mb(f"release-group/{rg['id']}?inc=genres&fmt=json")
        if not d or "genres" not in d: return None
        G = sorted(d.get("genres", []), key=lambda g: -g.get("count", 0)); top = G[0]["count"] if G else 0
        out = []
        for g in G:
            w = self.word(g["name"])
            if w and w not in PLACE and w not in out and g["count"] >= max(1, top * .34): out.append(w)
        fine = [w for w in out if w not in WIDE]          # exact names first, the wide ones only when nothing better
        return (fine or out)[:4]
def main():
    a = sys.argv; mins = float(a[a.index("--minutes") + 1]) if "--minutes" in a else 14
    S = Styles(json.load(open(os.path.join(ROOT, "albums.json")))); p = os.path.join(ROOT, "data", "styles.json"); old = json.load(open(p)) if os.path.exists(p) else {}
    old = {k: v for k, v in old.items() if v[1] != "a"}   # guesses made before Dec 28
    for v in old.values(): v[0] = ", ".join(x for x in v[0].split(", ") if x not in PLACE)
    day = int(time.time() // 86400); N = {}
    for g in json.load(open(os.path.join(ROOT, "newrel.json")))["g"].values():
        for m in g: N[str(m[0])] = m
    # MusicBrainz answers are kept two weeks, everything else is asked again each run, oldest check first
    todo = sorted([m for k, m in N.items() if k not in old or day - old[k][2] >= (14 if old[k][1] == "m" else 0)], key=lambda m: old.get(str(m[0]), [0, 0, 0])[2]); t0 = time.time()
    miss = 0
    for i in range(0, len(todo), 8):
        if (time.time() - t0) / 60 > mins: break
        F = S.find(todo[i:i + 8])
        if F is None: miss += len(todo[i:i + 8]); continue   # no answer: left as it was, asked again next time
        for m in todo[i:i + 8]:
            k = str(m[0]); rg = F[k]; s = S.genres(rg) if rg and rg.get("tags") else []
            if s is None: miss += 1; continue
            if s: old[k] = [", ".join(s), "m", day]
            elif old.get(k, ["", ""])[1] == "m": old[k][2] = day
            else: old[k] = ["", "", day]
    json.dump(old, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
    c = collections.Counter(old[k][1] if k in old else "-" for k in N); print("new albums", len(N), "| MusicBrainz", c["m"], "| none yet, Apple's label", c[""], "| not checked yet", c["-"], "| no answer this time", miss)
if __name__ == "__main__": main()
