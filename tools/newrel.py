#!/usr/bin/env python3
"""New releases for THATGOOD's genre pages, rebuilt once a day by .github/workflows/newrel.yml.

Sources, all public and keyless:
  * every artist in the catalog (albums.json): their albums from the last 120 days on Apple Music
  * each genre's Deezer album chart: recent albums, matched to Apple Music
Writes newrel.json: {"t": date, "g": {genre: [apple album meta, ...]}}, newest first.
Caches Apple artist ids in data/apple-artists.json so later runs make few calls. Standard library only.
"""
import json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "THATGOOD/1.0"
DAYS = 120
CUT = (date.today() - timedelta(days=DAYS)).isoformat()
TODAY = date.today().isoformat()
CACHE = os.path.join(ROOT, "data", "apple-artists.json")

BROAD = [("electronic", r"electro|house|techno|trance|\bbass\b|club|edm|electronic|indietronica|hardstyle|hard dance|gabber|ebm|synthwave|chillwave|vaporwave|wonky|garage|dariacore|digicore|plunderphonics|sampledelia|mashup|downtempo|ambient|idm|breakbeat|drum and bass|dubstep|future funk|jersey club|complextro|witch house|new rave"),
  ("pop", r"\bpop\b|electropop|synthpop|hyperpop|j-pop|art pop|dance-pop|glitch pop|bubblegum pop|k-pop"),
  ("hiphop", r"hip hop|hip-hop|\brap\b|pop rap|rap rock|trap|drill|\brage\b|grime|boom bap|hip house"),
  ("rnb", r"r&b|soul"), ("funk", r"funk|disco|boogie"), ("rock", r"rock|punk|shoegaze|grunge|psychedelia|post-punk"),
  ("metal", r"metal|metalcore|deathcore|hardcore punk"), ("jazz", r"jazz"),
  ("folk", r"folk|singer-songwriter|singer/songwriter|country|americana|bluegrass"),
  ("experimental", r"experimental|noise|avant-garde|drone|industrial|musique concr|sound collage"),
  ("ambient", r"ambient|downtempo|chillout|chillwave|new age|lo-fi"),
  ("classical", r"classical|soundtrack|score|chamber music|minimalism|opera|orchestral"),
  ("dance", r"(?<!witch )\bhouse\b|techno|trance|\bedm\b|^dance|, dance\b|uk garage|drum and bass|dubstep|eurodance|amapiano|jungle|hardstyle|nu-disco"),
  ("latin", r"latin|reggaeton|bossa|samba|afrobeat|afro|reggae|\bdub\b|cumbia|mpb|tropic|world")]
DZG = {"hiphop": [116], "pop": [132], "rock": [85, 152], "electronic": [106, 113], "dance": [113, 106], "rnb": [165, 169], "jazz": [129], "folk": [466, 84],
       "metal": [464], "latin": [197, 122], "classical": [98], "funk": [169]}


# Apple's own genre for the album has to fit the page it lands on (catches namesakes and stray chart picks)
GOK = {"hiphop": r"hip-hop|hip hop|rap|trap|drill|dirty south", "pop": r"pop|dance|singer", "rock": r"rock|alternative|punk|indie|metal|grunge",
       "electronic": r"electronic|dance|house|techno|ambient|electronica|drum|dubstep", "rnb": r"r&b|soul", "funk": r"r&b|soul|funk|disco|dance", "dance": r"dance|house|techno|trance|dubstep|garage|drum|electronic",
       "metal": r"metal|rock|hardcore", "jazz": r"jazz", "folk": r"folk|country|singer|americana|bluegrass", "ambient": r"ambient|electronic|new age|classical",
       "classical": r"classical|soundtrack|score|opera", "latin": r"latin|urbano|reggae|world|brazil|mexican|mexicana|salsa|tropical|afro|cumbia",
       "experimental": r"electronic|alternative|experimental|avant|rock|hip-hop|rap|ambient|noise|industrial|jazz"}
REISSUE = re.compile(r"anniversary|remaster|tiny desk|\blive\b|christmas|holiday|expanded edition|greatest hits|best of|karaoke|instrumental", re.I)
def fits(m, k): return not REISSUE.search(str(m[2])) and bool(re.search(GOK.get(k, "."), str(m[5]).lower()))

def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower()); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\(.*?\)|\[.*?\]", "", s).replace("&", "and"); return re.sub(r"[^a-z0-9]+", " ", s).strip()

def ntitle(s): return norm(re.sub(r"\s*-\s*(single|ep)$", "", str(s), flags=re.I))

last = [0.0]
def get(url, apple=False, tries=4):
    for i in range(tries):
        if apple:
            wait = 3.2 - (time.time() - last[0])
            if wait > 0: time.sleep(wait)
            last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 500, 502, 503): time.sleep(20 * (i + 1)); continue
            return {}
        except Exception:
            time.sleep(5 * (i + 1))
    return {}

def itunes(path): return get("https://itunes.apple.com/" + path + ("&" if "?" in path else "?") + "country=us", apple=True).get("results", [])
def deezer(path): time.sleep(0.12); return get("https://api.deezer.com/" + path)

def meta(r):
    return [r["collectionId"], r.get("artistId"), r["collectionName"], r["artistName"], str(r.get("releaseDate", ""))[:10], r.get("primaryGenreName", ""),
            r.get("collectionViewUrl", "").split("?")[0], r.get("artworkUrl100", ""), r.get("trackCount", 0), 1 if r.get("collectionType") == "Compilation" else 0]

def is_release(r):
    n = r.get("collectionName", "")
    return (r.get("wrapperType") == "collection" and CUT <= str(r.get("releaseDate", ""))[:10] <= TODAY and r.get("trackCount", 0) >= 5
            and not re.search(r"-\s*single$", n, re.I) and r.get("collectionType") != "Compilation")


def main():
    rows = json.load(open(os.path.join(ROOT, "albums.json")))
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {"art": {}, "seen": []}
    art, seen = cache["art"], set(map(str, cache["seen"]))
    # genres of each catalog artist
    gen = {}
    for r in rows:
        t = (str(r[5]) + ", " + str(r[6])).lower()
        for k, rx in BROAD:
            if re.search(rx, t): gen.setdefault(norm(r[1]), set()).add(k)
    # Apple artist ids, from the catalog's own Apple links (one lookup covers many albums)
    need = {}
    for r in rows:
        m = re.search(r"/(\d+)(?:\?|$)", str(r[8] or ""))
        if m and norm(r[1]) not in art and m.group(1) not in seen: need[m.group(1)] = norm(r[1])
    ids = list(need)
    for i in range(0, len(ids), 150):
        for x in itunes("lookup?id=" + ",".join(ids[i:i + 150])):
            a = need.get(str(x.get("collectionId")))
            if a and x.get("artistId") and (norm(x.get("artistName", "")) == a or a not in art): art[a] = x["artistId"]
        seen.update(ids[i:i + 150]); print(f"artist ids {min(i + 150, len(ids))}/{len(ids)}", file=sys.stderr)
    found = {}   # collectionId -> (meta, genres)
    def add(r, gs):
        c = r["collectionId"]
        if c in found: found[c][1].update(gs)
        else: found[c] = (meta(r), set(gs))
    # recent albums by every catalog artist, a dozen artists per call
    byid = {}
    for a, i in art.items():
        if a in gen: byid.setdefault(i, set()).update(gen[a])
    aids = list(byid)
    for i in range(0, len(aids), 12):
        for x in itunes("lookup?id=" + ",".join(map(str, aids[i:i + 12])) + "&entity=album&sort=recent&limit=15"):
            if is_release(x) and x.get("artistId") in byid: add(x, byid[x["artistId"]])
        if i % 240 == 0: print(f"catalog artists {i}/{len(aids)}", file=sys.stderr)
    # what's charting in each genre on Deezer, matched to Apple through the artist
    for k, gids in DZG.items():
        for g in gids:
            for x in deezer(f"chart/{g}/albums?limit=60").get("data", [])[:60]:
                if x.get("record_type") == "single" or not x.get("artist") or re.search(r"various artists", x["artist"]["name"], re.I): continue
                d = deezer(f"album/{x['id']}")
                if not (CUT <= d.get("release_date", "") <= TODAY) or d.get("nb_tracks", 0) < 5: continue
                a = norm(d["artist"]["name"])
                if a not in art:
                    hit = next((y for y in itunes("search?term=" + urllib.parse.quote(d["artist"]["name"]) + "&entity=musicArtist&limit=5") if norm(y.get("artistName", "")) == a), None)
                    art[a] = hit["artistId"] if hit else 0
                if not art[a]: continue
                t = ntitle(d["title"])
                for y in itunes(f"lookup?id={art[a]}&entity=album&sort=recent&limit=25"):
                    if is_release(y) and (ntitle(y["collectionName"]) == t or ntitle(y["collectionName"]).startswith(t)): add(y, [k]); break
        print(f"chart {k} done", file=sys.stderr)
    out = {}
    for m, gs in found.values():
        for k in gs:
            if fits(m, k): out.setdefault(k, []).append(m)
    for k in out:
        out[k].sort(key=lambda m: m[4], reverse=True)
        # one entry per album: drop the clean twin of an explicit release
        keep, names = [], set()
        for m in out[k]:
            key = ntitle(m[2]) + "|" + norm(m[3])
            if key not in names: names.add(key); keep.append(m)
        out[k] = keep
    json.dump({"t": TODAY, "days": DAYS, "g": out}, open(os.path.join(ROOT, "newrel.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    cache["art"], cache["seen"] = art, sorted(seen)
    json.dump(cache, open(CACHE, "w"), separators=(",", ":"))
    print({k: len(v) for k, v in out.items()}, file=sys.stderr)

if __name__ == "__main__":
    main()
