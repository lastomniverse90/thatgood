# THATGOOD

A personal album diary that runs as a Home Screen web app: five daily picks, a dice roll, half-star ratings, reviews, listen later, a pinned top 5, an activity calendar and recommendations tuned by your ratings. Everything is saved on the device, with a backup file you can keep in iCloud Drive.

## Install on iPhone

Open the site in Safari, tap Share, then **Add to Home Screen**. It opens full screen with its own icon.

## Files

- `page.html` and `albums.json`: the app source. `python3 build.py` builds `index.html` from them.
- `covers/`: album cover art, one file per album.
- `manifest.webmanifest`, `icon-*.png`, `sw.js`: Home Screen name, icon and offline support.
- `icon-source.html`: draws the icon; open it in a browser to see it.

## Album data

Scores and genres: Album of the Year user scores, from the public "AOTY 5000 highest user-rated albums" dataset (2024 snapshot), plus the original crate. Covers: Deezer and Apple Music.
