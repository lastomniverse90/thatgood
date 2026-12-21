# THATGOOD

A personal album diary that runs as a Home Screen web app: five daily picks, a dice roll, half-star ratings, reviews, listen later, a pinned top 5, an activity calendar and recommendations tuned by your ratings. Everything is saved on the device, with a backup file you can keep in iCloud Drive and an optional automatic backup to your own private GitHub repo.

## Install on iPhone

Open the site in Safari, tap Share, then **Add to Home Screen**. It opens full screen with its own icon.

## Files

- `page.html` and `albums.json`: the app source. `python3 build.py` builds `index.html` from them.
- `covers/`: album cover art, one file per album.
- `manifest.webmanifest`, `icon-*.png`, `sw.js`: Home Screen name, icon and offline support.
- `icon.svg`: the icon artwork.
- `BUILDS.md`: every build, newest first.

## Album data

Scores and genres: Album of the Year user scores, from the public "AOTY 5000 highest user-rated albums" dataset (2024 snapshot), plus the original crate. Covers: Deezer and Apple Music.

Album ratings (`data/ratings.json`): AOTY top user albums by year (1955–2024), Metacritic best albums of all time, and Rate Your Music top 5,000, from public datasets. Artist followers (`data/spfans.json`): a public Spotify artists dataset; Deezer fans where it has none.
