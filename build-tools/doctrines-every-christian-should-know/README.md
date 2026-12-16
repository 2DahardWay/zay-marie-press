# Doctrines Every Christian Should Know (free resource PDF)

Source of the three-page PDF at `assets/doctrines-every-christian-should-know.pdf` (Master Standard v1.237).

- `gen.py` writes `index.html` from the text (entries, Key Scriptures lines, closing material); `style.css` holds the layout.
- `render.py` prints it with headless Chrome (`google-chrome --headless --print-to-pdf`, letter, no header/footer). Run `python3 gen.py && python3 render.py` in a scratch copy of this folder; the PDF is `out.pdf`.
- Roboto (variable) must be installed; the PDF embeds Roboto only. The link on page 3 points to https://zaymariepress.com/full-framework.html.
- Edit text in `gen.py`, never in the PDF. Check afterwards: three pages, no clipping, text diff against the previous PDF, link annotation present.
