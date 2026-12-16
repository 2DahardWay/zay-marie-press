# Who Do You Say That I Am? (free monograph) — build files
- `content_v3.py`: the approved text (content_v2.py and content.py are earlier drafts). Edit here, never in the PDF.
- `build_prod.py`: builds the production PDF (tagged, Roboto only, footer overlaid in Roboto) to /tmp/deity/prod; copy to `assets/Who_Do_You_Say_That_I_Am.pdf`. `build3_2.py` is the same with the review-copy line.
- `kjvlib.py` needs `kjv_all.txt`: copy it from `build-tools/parables/` into this folder before building.
- `gen_page.py`: regenerates `who-do-you-say-that-i-am.html` from the How Jesus Rightly Divided page template (run from the repo root).
- Cover images are page 1 of the PDF rendered at 1024 px (jpg and webp in assets/).
