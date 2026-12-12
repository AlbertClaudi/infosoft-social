# Background music for reels

Put light, royalty-free songs here (.mp3/.m4a/.wav), chosen by Albert
(e.g. Pixabay Music or YouTube Audio Library, tracks that need no attribution or whose credit is listed below).
tools/make_reel.py uses them in rotation: each brand gets a different song on the same day, and the song
changes on every post day. Each song is cut to 12 s from the start (MUSIC_START=<seconds> to start later),
with fade-in/fade-out and a quiet, even volume (loudnorm -20 LUFS).
If this folder has no songs, the generated music from tools/music.py is used instead.

## Credits
| File | Title / artist | Source | License |
|---|---|---|---|
| adding-the-sun.mp3 | Adding the Sun | FreePD.com, via github.com/0lhi/FreePD (Miscellaneous/) | CC0 1.0 (public domain) |
| trip-up-north.mp3 | Trip Up North | FreePD.com, via github.com/0lhi/FreePD (Miscellaneous/) | CC0 1.0 (public domain) |
| martini-sunset.mp3 | Martini Sunset | FreePD.com, via github.com/0lhi/FreePD (Miscellaneous/) | CC0 1.0 (public domain) |
| wisdom-in-the-sun.mp3 | Wisdom in the Sun | FreePD.com, via github.com/0lhi/FreePD (Miscellaneous/) | CC0 1.0 (public domain) |
| study-and-relax.mp3 | Study and Relax | FreePD.com, via github.com/0lhi/FreePD (Miscellaneous/) | CC0 1.0 (public domain) |
