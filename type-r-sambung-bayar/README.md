# Type R – jangan sambung bayar (9:16, HyperFrames)

- `index.html` – the composition, built by `python3 scripts/gen.py` (scenes and sounds in `gen.py`, look in `style.css`, motion in `anim.js`); do not edit it by hand
- `edl.json` – cut list, seconds in the raw footage
- `transcript.json` – word timings on the raw footage

Footage, photos (`assets/img/`) and sound files are not in git. To rebuild it from the raw clip (`RAW.MOV`):

```
ffmpeg -i RAW.MOV -an -vf fps=60,format=yuv420p -c:v libx264 -preset veryfast -crf 17 -g 30 -movflags +faststart assets/source.mp4
python3 scripts/build_voice.py RAW.MOV assets/voice.wav
npm i hyperframes && cp node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx/*.mp3 assets/sfx/   # mkdir -p assets/sfx first
sh scripts/build_boom.sh
npx hyperframes preview          # studio
npx hyperframes render . -q delivery -f 60 -o renders/final.mp4
```

Sound effects: Pixabay Content License (bundled with HyperFrames). Font: Barlow Condensed, OFL.
