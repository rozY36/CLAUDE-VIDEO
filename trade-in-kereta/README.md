# Trade-in kereta: 3 contoh (9:16, HyperFrames)

Kartun penuh dari awal sampai habis; raw footage dipakai untuk suara sahaja. Belum dirender.

- `scripts/scenes.py`: 52 scene (gambar, gerakan, bunyi). Masa = saat dalam raw.
- `scripts/kit.py`: watak, kereta, latar, prop. `scripts/anim.js`: gerakan, peralihan, kapsyen. `scripts/style.css`: rupa kapsyen.
- `transcript.json`: perkataan yang dah dibetulkan. `edl.json`, `words.json`, `cues.json`, `chapters.json`, `index.html`: dijana, jangan edit terus.
- `assets/gambar/`: tempat gambar pengguna (tak masuk git, repo ini public).

Bina semula dari raw (`RAW.MOV`), perlukan `numpy scipy`:

```
npm i hyperframes && mkdir -p assets/sfx && cp node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx/*.mp3 assets/sfx/
python3 scripts/build_voice.py RAW.MOV     # potong jeda, jelaskan suara
python3 scripts/gen.py                     # bina index.html dan cues.json
python3 scripts/build_sound.py             # efek tambahan + muzik + mix preview
python3 scripts/sfx_levels.py && python3 scripts/gen.py && python3 scripts/build_sound.py --mix
python3 scripts/preview.py                 # preview/index.html, main dalam browser tanpa render
npx hyperframes render . -q delivery -f 60 -o renders/final.mp4   # hanya bila pengguna kata boleh render
```

Bunyi: Pixabay Content License (dibundel dengan HyperFrames), selebihnya dan muzik disintesis oleh `build_sound.py`. Font: Barlow Condensed, OFL.
