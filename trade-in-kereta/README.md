# Trade-in kereta: 3 contoh (9:16, HyperFrames)

Kartun penuh dari awal sampai habis; raw footage dipakai untuk suara sahaja. Diluluskan dan dirender Dis 2026.

- `scripts/scenes.py`: 52 scene (gambar, gerakan, bunyi). Masa = saat dalam raw.
- `scripts/kit3.py`: watak, kereta, latar dan prop sebagai gambar 3D (`kit.py`: asas SVG). `scripts/anim.js`: gerakan, peralihan, kapsyen. `scripts/style.css`: rupa kapsyen.
- `scripts/b3.py`, `parts3.py`, `bg3.py`: model 3D (Blender Cycles) untuk prop, badan, tulisan dan set. `render3.py` render apa yang scene perlukan sahaja ke `assets/3d/` (tak masuk git).
- `scripts/photo.py`: gambar pengguna yang dah dipotong (`assets/gambar/cut/*.png`: 7 kereta, 3 kepala) jadi `assets/3d/ph-*.webp`. Muka tak diubah.
- `scripts/build_music.py`: lagu asal ikut cerita, dimainkan dengan FluidR3 GM, turun sendiri bila suara masuk.
- Peralihan (`anim.js`, SCENE CHANGES): tolak tepi ke tepi, zoom, dan jalur merah untuk tukar bab (`CHAP` dalam `gen.py`). Potongan jatuh tepat pada perkataan; gerakan kecil berhenti semasa tolak supaya tak lag.
- `scripts/preview_canvas.js`: enjin lukis untuk preview dalam telefon (kanvas). Render akhir guna SVG terus.
- `transcript.json`: perkataan yang dah dibetulkan. `edl.json`, `words.json`, `cues.json`, `chapters.json`, `index.html`: dijana, jangan edit terus.
- `assets/gambar/`: tempat gambar pengguna (tak masuk git, repo ini public).

Bina semula dari raw (`RAW.MOV`), perlukan `numpy scipy pillow mido`, `bpy svgpathtools fonttools brotli` (Python 3.13) dan `apt install fluidsynth fluid-soundfont-gm`. `BC_TTF` = Barlow Condensed 900 italic versi TTF:

```
npm i hyperframes && mkdir -p assets/sfx && cp node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx/*.mp3 assets/sfx/
python3 scripts/build_voice.py RAW.MOV     # potong jeda, jelaskan suara
python3 scripts/photo.py                   # gambar kereta dan kepala
python3 scripts/gen.py                     # bina index.html, cues.json, assets/3d/manifest.json
BC_TTF=... JOBS=4 BGRES=.85 SPP=24 python3 scripts/render3.py   # gambar 3D yang belum ada (set 2-6 minit satu)
python3 scripts/build_music.py             # assets/music.mp3
python3 scripts/build_sound.py             # efek tambahan + mix preview
python3 scripts/sfx_levels.py && python3 scripts/gen.py && python3 scripts/build_sound.py --mix
python3 scripts/preview.py                 # preview/index.html, main dalam browser tanpa render
npx hyperframes render . -q delivery -f 60 -o renders/final.mp4   # hanya bila pengguna kata boleh render
```

Bunyi: Pixabay Content License (dibundel dengan HyperFrames), selebihnya disintesis oleh `build_sound.py`. Muzik: ciptaan sendiri, soundfont FluidR3 GM (MIT). Font: Barlow Condensed, OFL.
