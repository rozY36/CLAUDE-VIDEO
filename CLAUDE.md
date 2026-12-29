# Gaya video kereta

**Gaya utama: animasi 3D penuh** (diluluskan Dis 2026, contoh siap `trade-in-kereta/`). Setiap video pengguna tentang kereta ikut gaya ini dari preview pertama, tanpa perlu diminta semula. Gaya lama campur raw (`type-r-sambung-bayar/`, bahagian "Gaya campur raw" di bawah) hanya bila pengguna nak rakaman kereta sebenar ditunjukkan. Balas pengguna dalam Bahasa Melayu santai (aku/kau).

## Gaya utama: animasi 3D penuh
- Raw dipakai untuk **suara sahaja**; gambar kartun 3D dari awal sampai habis, 9:16. Potong jeda dan lag, jelaskan suara, ikut naik turun suara: bahagian kuat gambar menghentam, bahagian perlahan gambar tenang.
- **Kereta:** gambar sebenar dari pengguna, dipotong latar. Minta gambar kalau tak ada; jangan guna kereta umum. Lampu menyala, bayang di bawah.
- **Orang:** muka dan kepala dari gambar pengguna, badan 3D dengan nama di baju. Muka tak diubah langsung; emosi ditunjuk dengan prop (titik peluh, "!!") dan gerakan. Tak ada gambar = kepala kartun 3D.
- **Set, prop dan tulisan 3D** dari Blender (`parts3.py`, `bg3.py`): lebuh raya, showroom, bengkel, bank bermata, pentas contoh, dacing, tag harga, jubin duit. Setiap poin dapat scene yang kena dengan maksudnya, lebih kurang 3 saat satu.
- **Kereta masuk** dengan muncung dulu, dari sisinya sendiri, dan berhenti lembut. Dua kereta jangan bersilang.
- **Peralihan:** tiga sahaja, iaitu tolak tepi ke tepi, zoom, dan jalur merah putih kuning untuk tukar bab. Potongan jatuh tepat pada perkataan, dengan whoosh. Jangan guna gambar bertindih lutsinar atau bulatan membuka.
- **Lagu:** gubahan sendiri (`build_music.py`) yang ikut situasi cerita, lebih kurang 13 dB bawah suara. Jangan hantar preview tanpa lagu.
- **Sari kata:** bawah tengah (y sekitar 1330-1560), putih garis hitam tebal, perkataan yang disebut jadi kuning. Jarak antara perkataan guna margin, bukan ruang kosong.
- **Penutup:** Rozy di showroom, dua kereta, "Kereta recon Jepun", waranti seperti yang disebut dalam video, "Berminat? Roger!".
- **Preview:** halaman web interaktif peribadi (`preview.py`), diuji untuk iPhone. Gambar pengguna, `assets/3d/` dan bunyi tiada dalam git, jadi minta semula gambar dan jalankan `render3.py` dalam sesi baru.

## Cara kerja
1. Transcribe dulu, baru rancang. Semak nombor, harga dan nama part dengan caption asal dalam video.
2. Buang ayat berulang, salah cakap dan jeda janggal. Cari ayat paling kuat untuk 3 saat pertama.
3. Buat **preview** (gaya utama: halaman web; gaya campur raw: video 720p, 60fps), semak sendiri, hantar untuk review. **Render final hanya bila pengguna kata "render final" / "boleh render".**
4. Final: 1080x1920, 60fps, `-q delivery`.

## Gaya campur raw: rupa
- 9:16, hype, laju. Lebih separuh video ialah overlay animasi; raw video untuk tunjuk kereta, harga dan mods sebenar.
- Setiap poin yang dicakap dapat scene kartun skrin penuh yang **kena dengan maksudnya**: orang = watak kartun, bank = bangunan, accident = kereta berlanggar, mileage = meter, "siapa cepat" = lumba rebut kunci. Guna `tools/cartoon_kit.py`.
- **Hook:** dua watak kartun + kereta sebenar yang dijual (cutout dari gambar pengguna) di depan, tajuk besar, kemudian BOOM dengan letupan komik. Kereta dalam hook mesti kereta video itu, bukan kereta kartun umum.
- **Tajuk kereta:** nama penuh dengan kod model dan tahun (contoh "Honda Civic FL5 Type R 2023"), huruf italic lebar yang bergerak, cutout kereta, lampu menyala. Jangan kotak-kotak.
- **Penutup:** gambar showroom pengguna sebagai latar, bukan hitam. Nama kereta, harga, gred, mileage, warranty, cara hubungi.
- Font: Barlow Condensed 900 italic (kartun, caption), Archivo lebar italic (tajuk). Garis hitam tebal, warna rata terang.
- Caption di atas (y sekitar 290), perkataan yang sedang disebut jadi kuning. Teks penting dalam x 120-888, y 288-1248.
- Tapis perkataan sensitif macam caption asal: B@NK, LO@N, ACCID3NT, S0LD.
- Bunyi: boom untuk hentaman besar, whoosh untuk peralihan, pop/click untuk benda kecil. Suara mesti sentiasa jelas.

## Gaya campur raw: peralihan (jangan ulang silap ini)
- Animasi ke raw dan sebaliknya: satu sapuan serong merah putih, 0.34s (`TR` dalam `scripts/gen.py`).
- Sapuan keluar mula **selepas** shot baru dan caption baru dah ada di bawah. Ukur dengan `tools/shot_changes.py`, kalau tidak shot lama terkelip dan nampak lag.
- Raw tidak dizoom atau dicrop masa peralihan.
- Scene kartun tak pernah kaku: ada gerakan perlahan sampai sapuan habis.

## Semakan sebelum hantar
`hyperframes lint` tanpa error; helaian frame demi frame untuk setiap peralihan (`tools/sheet.sh`); `freezedetect` dan `blackdetect` kosong; peak bawah 0 dBFS; transcribe semula audio siap untuk pastikan tiada perkataan terpotong. Beritahu pengguna bunyi diukur, bukan didengar.

## Alat
- `tools/transcribe.py`, `tools/align.py`: perlu `sherpa-onnx onnxruntime soundfile numpy`. Model dari https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models dalam folder `$MODELS`: `silero_vad.onnx`, `turbo/` (sherpa-onnx-whisper-turbo), `omni/` (sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8).
- Projek baru: salin `scripts/`, `assets/fonts/`, `assets/gsap.min.js` dari `trade-in-kereta/` (gaya campur raw: `type-r-sambung-bayar/`), kemudian tukar `edl.json`, `transcript.json` dan senarai scene. Langkah penuh dalam `README.md` projek. `python3 scripts/gen.py` bina `index.html`; jangan edit `index.html` terus.
- Render laju: empat bahagian serentak dengan `--start/--end -w 1` dan `HYPERFRAMES_RENDER_LOCK=off`, dalam satu proses yang tunggu (`wait`) sampai habis.

## Jangan commit
Repo ini public. Raw video, gambar pengguna, bunyi dan hasil render kekal di luar git (lihat `.gitignore` projek).
