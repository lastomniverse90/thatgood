#!/usr/bin/env python3
"""Extra albums for subgenres the AOTY catalog barely covers. Writes extra.json: {subgenre: [apple album meta, ...]}.
Each artist's albums come from Apple Music; Deezer's fan counts pick the best-known ones. Run by hand when the lists change."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newrel import itunes, deezer, meta, norm, ntitle, ROOT
import urllib.parse

LISTS = {"memphis rap": [
  # Memphis, the originators
  ("Three 6 Mafia", 25), ("DJ Paul", 15), ("Juicy J", 20), ("Project Pat", 18), ("Gangsta Boo", 12), ("La Chat", 8), ("Koopsta Knicca", 10), ("Lord Infamous", 10),
  ("Crunchy Black", 6), ("Tommy Wright III", 12), ("Kingpin Skinny Pimp", 10), ("Playa Fly", 8), ("8Ball & MJG", 14), ("8Ball", 6), ("MJG", 5), ("Al Kapone", 8),
  ("Lil Wyte", 10), ("Frayser Boy", 6), ("Indo G", 5), ("Gangsta Pat", 6), ("DJ Squeeky", 6), ("DJ Spanish Fly", 5), ("Princess Loko", 4), ("Tela", 5), ("Lil Noid", 5),
  ("Kingpin Skinny Pimp & DJ Zirk", 3), ("DJ Zirk", 5), ("Skinny Pimp", 4),
  # Memphis, the next waves
  ("Yo Gotti", 18), ("Young Dolph", 18), ("Key Glock", 14), ("Duke Deuce", 8), ("Pooh Shiesty", 6), ("Big30", 5), ("Moneybagg Yo", 14), ("GloRilla", 6), ("BlocBoy JB", 6),
  ("NLE Choppa", 8), ("Big Scarr", 4), ("Blac Youngsta", 8), ("Young Buck", 8), ("42 Dugg", 5), ("Snootie Wild", 4),
  # the Gucci side of the sound
  ("Gucci Mane", 30), ("OJ da Juiceman", 12), ("Waka Flocka Flame", 10), ("Young Scooter", 8), ("Peewee Longway", 8), ("Shawty Lo", 4), ("Pastor Troy", 8),
  # Memphis revival and phonk
  ("Lil Ugly Mane", 8), ("SpaceGhostPurrp", 8), ("Denzel Curry", 8), ("Xavier Wulf", 8), ("Chris Travis", 8), ("$uicideboy$", 14), ("Ramirez", 6), ("Germ", 5),
  ("Robb Bank$", 5), ("Freddie Dredd", 6), ("DJ Smokey", 6), ("Haunted Mound", 3), ("Sematary", 6), ("Soudiere", 4), ("Mr. Sche", 4), ("Kordhell", 4)]}
SKIP = re.compile(r"instrumental|karaoke|chopped|screwed|slowed|sped up|a cappella|acapella|\blive\b|greatest hits|best of|\bhits\b|christmas|holiday|collection|clean version|edited", re.I)

def key(s): return ntitle(re.sub(r"\b(deluxe|expanded|bonus tracks?|edition|version|remaster(ed)?|anniversary)\b", "", str(s), flags=re.I))

def main():
    out = {}
    for sub, artists in LISTS.items():
        got, names = [], set()
        for name, cap in artists:
            a = norm(name)
            hit = next((y for y in itunes("search?term=" + urllib.parse.quote(name) + "&entity=musicArtist&limit=8") if norm(y.get("artistName", "")) == a), None)
            if not hit: print("no apple artist:", name, file=sys.stderr); continue
            fans = {}
            dz = next((x for x in deezer("search/artist?q=" + urllib.parse.quote(name) + "&limit=5").get("data", []) if norm(x["name"]) == a), None)
            if dz:
                for x in deezer(f"artist/{dz['id']}/albums?limit=200").get("data", []): fans[key(x["title"])] = max(fans.get(key(x["title"]), 0), x.get("fans", 0))
            rs = [r for r in itunes(f"lookup?id={hit['artistId']}&entity=album&limit=200") if r.get("wrapperType") == "collection" and r.get("artistId") == hit["artistId"]
                  and r.get("trackCount", 0) >= 7 and not re.search(r"-\s*(single|ep)$", r.get("collectionName", ""), re.I) and not SKIP.search(r.get("collectionName", ""))
                  and r.get("collectionType") != "Compilation" and re.search(r"hip|rap|dirty south|electronic", r.get("primaryGenreName", "").lower())]
            rs.sort(key=lambda r: (-fans.get(key(r["collectionName"]), 0), r.get("collectionExplicitness") != "explicit", str(r.get("releaseDate", ""))))
            n = 0
            for r in rs:
                k = key(r["collectionName"]) + "|" + a
                if k in names: continue
                names.add(k); got.append(meta(r)); n += 1
                if n >= cap: break
            print(f"{name}: {n}", file=sys.stderr)
        out[sub] = got
    json.dump(out, open(os.path.join(ROOT, "extra.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print({k: len(v) for k, v in out.items()}, file=sys.stderr)

if __name__ == "__main__":
    main()
