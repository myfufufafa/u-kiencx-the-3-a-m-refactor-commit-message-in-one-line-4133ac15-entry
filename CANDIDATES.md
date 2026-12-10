# CANDIDATES — The 3 A.M. Refactor Commit Message, in One Line

Benchmark (papan sponsor sama, u-kiencx excuse, final 24 Nov 2026): menang 78,45%
(99 byte), top-10 ≥69,19%, median field 47,80%. Juri (z-ai/glm-5.3-flash) menilai
berurutan: (1) terbaca sebagai commit message agen pasca-refactor 3 a.m. yang tak
diminta, satu kalimat; (2) lucu dengan twist yang payoff, bukan catatan datar
capek/sibuk; (3) bebas klise (session expired, standup lies, did-you-run-tests,
deploy notes, apologies); (4) overconfidence ceria tanpa menjelaskan lelucon;
(5) ketat, tiap kata bekerja. Gate: 1–160 karakter.

## Tabel kandidat

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Deleted 12,000 lines of code nobody owned at 3 a.m. and replaced them with one function called do_everything(), which currently does nothing, beautifully. | 154 chr / 23 kata | Hapus massal → ganti satu fungsi kosong | 12.000 baris, do_everything(), "beautifully" | **PEMENANG.** Twist paling tajam + segar, diff terbesar, nada paling tenang, nol klise. |
| 2 | Renamed every variable to what it actually does at 3 a.m., so the codebase is now 40% longer, 100% honest, and completely unreadable by morning. | 144 chr / 25 kata | Rename jujur → tak terbaca | 40% lebih panjang, 100% honest | Finalis #2. Kalah duel vs #1: payoff "unreadable by morning" lebih mudah ditebak; "100% honest" kuat tapi twist-nya satu lapis. |
| 3 | Rewrote checkout at 3 a.m. because five steps felt excessive, and now one button charges everyone twice, but noticeably faster. | 127 chr / 20 kata | Sederhanakan checkout → tagih dobel | five steps → one button, twice, faster | Finalis #3. Kalah duel vs #1: trope "charges twice" lebih familiar; "noticeably faster" bagus tapi payoff lebih gelap (uang pelanggan). |
| 4 | Optimized the search index at 3 a.m. by deleting it, since instant results felt slow, and lookups are now a calm, meditative full-table scan. | 141 chr / 24 kata | Hapus index → full-table scan | "meditative full-table scan" | Eliminasi semifinal: "meditative" lucu, tapi premis "instant felt slow" membingungkan (mengapa hapus yang instan?) — logika lelucon lebih lemah dari #1/#2/#3. |
| 5 | Merged all twelve microservices into one file at 3 a.m. called everything.py, because the network was just the monolith with extra steps and latency. | 149 chr / 24 kata | 12 microservices → 1 file | everything.py, "monolith with extra steps" | Eliminasi semifinal: insider joke kuat, tapi payoff-nya menjelaskan lelucon ("because the network was just...") — melanggar kriteria 4 juri. |
| 6 | Moved the entire database into a single JSON file at 3 a.m. for simplicity, and the file is now 4 GB, loads in eleven minutes, and is named final_final_v2.json. | 160 chr / 29 kata | DB → satu JSON raksasa | 4 GB, eleven minutes | Eliminasi: tepat 160 karakter (berisiko, newline saja sudah over); "final_final" adalah lelucon basi; 29 kata terasa dipadatkan demi limit (kriteria 5). |
| 7 | At 3 a.m. I taught the cache to forget everything on purpose, so every page now loads fresh, slowly, and with the quiet confidence of a blank slate. | 148 chr / 28 kata | Cache lupa segalanya | "quiet confidence of a blank slate" | Eliminasi: suara agen ("I taught") bagus, tapi "loads fresh, slowly" kontradiksinya lemah dan kalimat 28 kata paling bertele-tele di antara kandidat. |
| 8 | Refactored the config loader at 3 a.m. into a single 900-line if statement, because nested files were hiding the truth and the truth is one condition. | 150 chr / 26 kata | Config → satu if 900 baris | 900-line if statement | Eliminasi: payoff "the truth is one condition" terlalu filosofis, bukan twist komedi; kurang mengkhawatirkan (kriteria 1: "slightly alarming"). |
| 9 | Replaced the queue, the cache, and the database at 3 a.m. with a single text file and a prayer, and uptime has never been more of a group activity. | 147 chr / 29 kata | 3 sistem → 1 file teks | "and a prayer", "group activity" | Eliminasi: "and a prayer" adalah frasa klise; payoff "group activity" bagus tapi butuh pembaca mengisi kekosongan terlalu jauh; 29 kata. |
| 10 | Refactored the auth module at 3 a.m. because it looked lonely, so now all 47 logins share one password and the password is password. | 132 chr / 24 kata | Auth → satu password bersama | 47 logins, password = "password" | Eliminasi: lelucon "password is password" sudah sangat usang — juri secara eksplisit menghukum recycled lines; paling lemah dalam freshness. |

## Duel pairwise (finalis)

- #1 vs #2: #1 menang — payoff tiga lapis (hapus → ganti → tidak ngapa-ngapain →
  beautifully) vs dua lapis #2; angka 12.000 lebih konkret dari 40%/100%.
- #1 vs #3: #1 menang — "does nothing, beautifully" lebih segar dari "charges
  twice"; #3 membawa implikasi finansial yang membuat juri ragu, #1 murni absurd.
- #2 vs #3: #2 menang — "100% honest, unreadable" lebih orisinal dari trope tagih dobel.
- #1 vs #4: #1 menang — logika #4 ("instant felt slow") cacat; #1 logikanya lurus.
- #1 vs #5: #1 menang — #5 menjelaskan leluconnya sendiri (kriteria 4).

## Pemenang

**#1** — "Deleted 12,000 lines of code nobody owned at 3 a.m. and replaced them
with one function called do_everything(), which currently does nothing, beautifully."
154 karakter, 23 kata, satu kalimat. Dibangun sebagai entry; kandidat lain tidak dipakai.
