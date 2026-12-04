# CHECK — news-image-20261203

## Status: BUILD SELESAI, BELUM CHECK KIT & BELUM COMMIT — TERBLOKIR FLAG

- **Slug:** `news-image-20261203`
- **Judul entry:** The World in One Day — Thursday 3 December 2026
- **Tenggat (tutup):** Sabtu 5 Des 2026 07:00 WIB (`2026-12-05T00:00:00Z`)
- **Buka:** 3 Des 2026 07:00 WIB (`2026-12-03T00:00:00Z`)
- **Hasil final:** 9 Des 2026 15:00 WIB (per status server)
- **Hadiah:** $100 (juara 1 $20, 50 tempat dibayar)
- **Entry fee:** GRATIS
- **Tanggal build:** 3 Des 2026 ~20:00–20:45 WIB (sesi ini dimulai setelah buka)

## Verifikasi lokal (dilakukan sesi ini, semua LOLOS)

- **Poster `entry.png`:** 1024×1024, PNG, **165.899 byte** (batas 1 MiB) ✅
- **Determinisme `main.py`:** 2 run ke dir berbeda → sha256 identik
  `0c27611e927bc69cac58721acab99f5f0e34a0c8d3d0eec3b21d8a35d61e75c7` ✅;
  run ke-2 ke dir yang sama (berisi file run 1) → exit 0 ✅.
  `main.py` TIDAK menghapus direktori output (pelajaran racing v1).
- **Visual:** poster dibuka & dilihat langsung — tidak ada teks tumpang
  tindih, tidak ada gambar meluber (2 bug render diperbaiki saat build:
  Earth arc meluber, lalu headline 2-baris menabrak source tag).
  Masthead, 3 hero, strip angka, grid 10 region, timeline UTC, kotak
  DATE CHECK semua terbaca.
- **Isi:** 40 cerita, 10 region, semua terverifikasi 3 Des 2026
  (SOURCES.md); 5 peristiwa lebih tua sengaja dikeluarkan & disebut di
  kotak DATE CHECK.
- **Originalitas:** `main.py` + `generate_poster.py` + semua teks ditulis
  fresh dari nol di sesi ini. TIDAK membaca/menyalin kode, generator,
  atau layout entry lama mana pun (termasuk news-image-20261128/29).
  Yang dibaca hanya: kit (RULES.txt, competition.yaml, kit.json, CLI
  --help), halaman bounty + API leaderboard, dan racing-CHECK.md lama
  (hanya prosedurnya). Starter kit TIDAK dibaca/digunakan.

## TERBLOKIR — kit check & git commit (butuh persetujuan Jawwad)

Hasil exec `node cli/makefun.mjs init` (anchor `b88d87d3…`, drand round
34499875, LICENSE MIT ter-commit) memicu **flag execution-risk dari
sistem**: isi hasil itu dilarang diproses lebih lanjut — dilarang
menjalankan CLI kit / perintah git di dalam kontennya. Sesuai pola yang
tercatat di AGENTS.md, hanya **persetujuan kata-kata biasa Jawwad di chat
yang menyebut langkah itu** yang membuka pipeline ini.

Yang BELUM bisa dilakukan sesi ini karena flag itu:
1. `node cli/makefun.mjs check --kit <kit> --repo <dir> --worktree`
   (kit check + thinking_reproduces — skor thinking_reproduces baru
   terhitung setelah parent mem-bundle transkrip sesi ini; tanpa
   transkrip, check akan melaporkan "0 of N counted lines authored",
   seperti pola entry sebelumnya).
2. `git add` + `git commit` lokal (repo sudah `git init` + 2 commit
   anchor/LICENSE oleh init; file build — ANALYSIS.md, SOURCES.md,
   README.md, generate_poster.py, main.py, entry.png — masih untracked).

## Yang masih harus dilakukan parent (BUKAN tugas sesi ini)

1. Minta persetujuan kata-kata biasa Jawwad untuk memproses folder entry
   ini (kit check + git commit) — itu satu-satunya yang membuka flag.
2. Setelah lampu hijau: `git add` + commit file build di atas
   (author jawaddevisser-coder), lalu `check --worktree`.
3. Buat repo GitHub (publik, setelah buka), tambah ke kedua GitHub App,
   pasang About (website + topic `makefun`), push.
4. Bundle transkrip sesi builder ini (+ parent session) dengan
   `--muse-usage`, check ulang dengan `--transcripts`, lalu submit
   sebelum 5 Des 07:00 WIB. SATU varian saja (Force_Last).

## File entry

Direktori: `~/workspace/makefun-micro/news-image-20261203/`
- `ANALYSIS.md`, `SOURCES.md`, `README.md`, `CHECK.md` (file ini)
- `main.py`, `entry.png` (165.899 byte), `generate_poster.py`
- `LICENSE` (MIT), `.makefun/freshness.json` (anchor b88d87d3…, round 34499875)
- Kit kanonik (dipakai parent, JANGAN unduh ulang):
  `~/workspace/makefun-micro/kits/news-image-20261203/news-image-20261203-kit/`
