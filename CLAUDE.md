# Gaya video (dah diluluskan: Type R FL5, Dis 2026)

Setiap video jualan kereta dalam repo ini ikut gaya di bawah dari preview pertama, tanpa perlu diminta semula. Contoh siap: `type-r-sambung-bayar/`. Balas pengguna dalam Bahasa Melayu santai (aku/kau).

## Cara kerja
1. Transcribe dulu, baru rancang. Semak nombor, harga dan nama part dengan caption asal dalam video.
2. Buang ayat berulang, salah cakap dan jeda janggal. Cari ayat paling kuat untuk 3 saat pertama.
3. Render **preview** (720p, 60fps), semak sendiri, hantar untuk review. **Render final hanya bila pengguna kata "render final" / "boleh render".**
4. Final: 1080x1920, 60fps, `-q delivery`.

## Rupa
- 9:16, hype, laju. Lebih separuh video ialah overlay animasi; raw video untuk tunjuk kereta, harga dan mods sebenar.
- Setiap poin yang dicakap dapat scene kartun skrin penuh yang **kena dengan maksudnya**: orang = watak kartun, bank = bangunan, accident = kereta berlanggar, mileage = meter, "siapa cepat" = lumba rebut kunci. Guna `tools/cartoon_kit.py`.
- **Hook:** dua watak kartun + kereta sebenar yang dijual (cutout dari gambar pengguna) di depan, tajuk besar, kemudian BOOM dengan letupan komik. Kereta dalam hook mesti kereta video itu, bukan kereta kartun umum.
- **Tajuk kereta:** nama penuh dengan kod model dan tahun (contoh "Honda Civic FL5 Type R 2023"), huruf italic lebar yang bergerak, cutout kereta, lampu menyala. Jangan kotak-kotak.
- **Penutup:** gambar showroom pengguna sebagai latar, bukan hitam. Nama kereta, harga, gred, mileage, warranty, cara hubungi.
- Font: Barlow Condensed 900 italic (kartun, caption), Archivo lebar italic (tajuk). Garis hitam tebal, warna rata terang.
- Caption di atas (y sekitar 290), perkataan yang sedang disebut jadi kuning. Teks penting dalam x 120-888, y 288-1248.
- Tapis perkataan sensitif macam caption asal: B@NK, LO@N, ACCID3NT, S0LD.
- Bunyi: boom untuk hentaman besar, whoosh untuk peralihan, pop/click untuk benda kecil. Suara mesti sentiasa jelas.

## Peralihan (jangan ulang silap ini)
- Animasi ke raw dan sebaliknya: satu sapuan serong merah putih, 0.34s (`TR` dalam `scripts/gen.py`).
- Sapuan keluar mula **selepas** shot baru dan caption baru dah ada di bawah. Ukur dengan `tools/shot_changes.py`, kalau tidak shot lama terkelip dan nampak lag.
- Raw tidak dizoom atau dicrop masa peralihan.
- Scene kartun tak pernah kaku: ada gerakan perlahan sampai sapuan habis.

## Semakan sebelum hantar
`hyperframes lint` tanpa error; helaian frame demi frame untuk setiap peralihan (`tools/sheet.sh`); `freezedetect` dan `blackdetect` kosong; peak bawah 0 dBFS; transcribe semula audio siap untuk pastikan tiada perkataan terpotong. Beritahu pengguna bunyi diukur, bukan didengar.

## Alat
- `tools/transcribe.py`, `tools/align.py`: perlu `sherpa-onnx onnxruntime soundfile numpy`. Model dari https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models dalam folder `$MODELS`: `silero_vad.onnx`, `turbo/` (sherpa-onnx-whisper-turbo), `omni/` (sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8).
- Projek baru: salin `scripts/`, `assets/fonts/`, `assets/gsap.min.js` dari `type-r-sambung-bayar/`, kemudian tukar `edl.json`, `transcript.json` dan senarai scene. `python3 scripts/gen.py` bina `index.html`; jangan edit `index.html` terus.
- Render laju: empat bahagian serentak dengan `--start/--end -w 1` dan `HYPERFRAMES_RENDER_LOCK=off`, dalam satu proses yang tunggu (`wait`) sampai habis.

## Jangan commit
Repo ini public. Raw video, gambar pengguna, bunyi dan hasil render kekal di luar git (lihat `.gitignore` projek).
