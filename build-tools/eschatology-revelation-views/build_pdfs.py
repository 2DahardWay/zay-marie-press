"""Builds the three free PDFs for "How the Four Views Read Revelation".

Run from the repo root:  python3 -I build-tools/eschatology-revelation-views/build_pdfs.py
(-I blocks the script directory, so the script adds nothing to sys.path.)

Reads overview-data/vv.json and overview-data/lib.json (the same data that feeds the page).
Writes to assets/:
  revelation-four-views-verse-by-verse-overview.pdf
  revelation-four-views-at-a-glance.pdf
  revelation-four-views-reference-library.pdf
Roboto only, the studies' page size and margins, centered footer, free-use imprint.
"""
import json, re, os, sys
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                KeepTogether, PageBreak, ListFlowable, ListItem)

ROOT = os.getcwd()
DATA = os.path.join(ROOT, 'build-tools/eschatology-revelation-views/overview-data')
OUT = os.path.join(ROOT, 'assets')
for n, f in (('Roboto', 'Regular'), ('Roboto-Bold', 'Bold'), ('Roboto-Italic', 'Italic'), ('Roboto-BoldItalic', 'BoldItalic')):
    pdfmetrics.registerFont(TTFont(n, os.path.join(ROOT, 'fonts', 'Roboto-%s.ttf' % f)))
pdfmetrics.registerFontFamily('Roboto', normal='Roboto', bold='Roboto-Bold', italic='Roboto-Italic', boldItalic='Roboto-BoldItalic')

from reportlab import rl_config
rl_config.canvas_basefontname = 'Roboto'   # no Helvetica reference in the file
W, H = 483.846, 725.754            # 9677 x 14515 twips
LM = RM = 1031 / 20.0
TM = 864 / 20.0
BM = 1224 / 20.0
NAVY = HexColor('#1B3350')
SCHOOLS = ['Preterist', 'Historicist', 'Futurist', 'Idealist']
IMPRINT = ('Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. '
           'Free for the personal use of the reader; no part may be reproduced or distributed without permission.')

BODY = ParagraphStyle('b', fontName='Roboto', fontSize=10, leading=13, spaceAfter=6, spaceBefore=0, alignment=TA_LEFT, textColor=black)
SMALL = ParagraphStyle('s', parent=BODY, fontSize=8, leading=10.5, spaceAfter=0)
H1 = ParagraphStyle('h1', parent=BODY, fontName='Roboto-Bold', fontSize=17, leading=21, textColor=NAVY, spaceBefore=12, spaceAfter=8, keepWithNext=1)
H2 = ParagraphStyle('h2', parent=BODY, fontName='Roboto-Bold', fontSize=12, leading=15, textColor=NAVY, spaceBefore=10, spaceAfter=5, keepWithNext=1)
REF = ParagraphStyle('ref', parent=BODY, fontName='Roboto-Bold', fontSize=10, leading=13, textColor=NAVY, spaceBefore=4, spaceAfter=3, keepWithNext=1)
SEC = ParagraphStyle('sec', parent=BODY, fontName='Roboto-Italic', fontSize=9, leading=12, spaceBefore=8, spaceAfter=2, keepWithNext=1)
LIST = ParagraphStyle('li', parent=BODY, spaceAfter=0)
SCH = ParagraphStyle('sch', parent=BODY, leftIndent=0, spaceAfter=4)


def clean(t):
    """Roboto has no Hebrew letters or arrow; keep the meaning without them."""
    t = t or ''
    t = t.replace('(Neron Qesar, 666 = רסק ןורנ)', '(Neron Qesar, 666 in Hebrew letter values)')
    t = t.replace('(Neron Qesar, רסק ןורנ)', '(Neron Qesar)')
    t = t.replace('OT Israel → NT Church', 'OT Israel to NT Church')
    t = t.replace('→', ' to ')
    t = re.sub(r'[֐-׿]+', '', t)
    return re.sub(r'  +', ' ', t).strip()


def P(t, st=BODY):
    return Paragraph(escape(clean(t)), st)


def PB(lead, t, st=BODY):
    return Paragraph('<b>%s</b> %s' % (escape(clean(lead)), escape(clean(t))), st)


def bullets(items):
    return ListFlowable([ListItem(P(x, LIST), leftIndent=14, bulletColor=black) for x in items],
                        bulletType='bullet', start='•', leftIndent=14, bulletFontName='Roboto', bulletFontSize=9)


def make(path, title, story_fn, doc_title):
    state = {}

    def footer(c, d):
        c.saveState()
        c.setFont('Roboto', 7)
        c.setFillColor(HexColor('#555555'))
        c.drawCentredString(W / 2.0, 475 / 20.0 + 4, 'ZAY-MARIE PRESS FREE RESOURCES • %d' % d.page)
        c.restoreState()

    doc = BaseDocTemplate(path, pagesize=(W, H), leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                          title=doc_title, author='Alexander S. Marien', subject='Zay-Marie Press free resource')
    fr = Frame(LM, BM, W - LM - RM, H - TM - BM, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='p', frames=[fr], onPage=footer)])
    story = story_fn()
    story += [Spacer(1, 14), Paragraph(escape(IMPRINT), SMALL)]
    doc.build(story)
    return doc


def title_block(title, sub, paras):
    t = [Paragraph(escape(title), ParagraphStyle('t', parent=H1, fontSize=20, leading=24, spaceBefore=0, spaceAfter=4)),
         Paragraph(escape(sub), ParagraphStyle('st', parent=BODY, fontName='Roboto-Italic', fontSize=11, leading=14, spaceAfter=10))]
    t += [P(x) for x in paras]
    return t


NOTE_OVERVIEW = ('These are summaries of how each approach reads each passage in general terms. They are not tied to a verified source '
                 'for each passage, and none of the four approaches is marked as correct. Scripture is cited by reference only; '
                 'read the passage in your own Bible alongside.')


def build_vbv(vv, lib):
    themes = {r['ch']: r['theme'] for r in lib['overview']['rows']}

    def story():
        s = title_block('How the Four Views Read Revelation',
                        'Verse-by-Verse Overview, Revelation 1–22',
                        ['For every passage in Revelation, this overview sets out how the Preterist, Historicist, Futurist and Idealist '
                         'approaches read it, in that order each time, so the four can be compared line by line.',
                         NOTE_OVERVIEW,
                         'How to use it: find the passage, read the four lines, and note where the approaches agree and where they part. '
                         'The interactive page adds the source-checked readings, the writers behind each view and the questions on which interpreters differ.'])
        for n in range(1, 23):
            rows = vv[str(n)]
            s.append(PageBreak() if n > 1 else Spacer(1, 4))
            s.append(Paragraph('Revelation %d' % n, H1))
            if themes.get(n):
                s.append(Paragraph(escape(clean(themes[n])), ParagraphStyle('th', parent=BODY, fontName='Roboto-Italic', spaceAfter=6, keepWithNext=1)))
            last = None
            for r in rows:
                blk = []
                if r.get('s') and r['s'] != last:
                    blk.append(Paragraph(escape(clean(r['s'])), SEC)); last = r['s']
                blk.append(Paragraph('Revelation ' + escape(r['r']), REF))
                for i, sc in enumerate(SCHOOLS):
                    blk.append(PB(sc + '.', r['v'][i], SCH))
                s.append(KeepTogether(blk[:3]))   # keep heading with the first two views, let the rest flow
                s.extend(blk[3:])
                s.append(Spacer(1, 3))
        return s
    return story


def build_glance(lib):
    o = lib['overview']

    def story():
        s = title_block('How the Four Views Read Revelation',
                        'The Four Approaches at a Glance',
                        ['This sheet gives each approach in brief, then each chapter of Revelation in one line per approach.',
                         NOTE_OVERVIEW])
        s.append(Paragraph('The four approaches in brief', H1))
        for i, sc in enumerate(SCHOOLS):
            txt = o['lens'][i]
            m = re.match(r'Focus:\s*(.*?)\s*Anchor:\s*(.*?)\s*Millennium:\s*(.*)$', txt)
            blk = [Paragraph(sc, H2)]
            if m:
                blk += [PB('Focus:', m.group(1)), PB('Anchor:', m.group(2)), PB('Millennium:', m.group(3))]
            else:
                blk.append(P(txt))
            s.append(KeepTogether(blk))
        s.append(PageBreak())
        s.append(Paragraph('Chapter by chapter', H1))
        for r in o['rows']:
            blk = [Paragraph('Revelation %d (%s): %s' % (r['ch'], escape(r['ref']), escape(clean(r['theme']))), REF)]
            for i, sc in enumerate(SCHOOLS):
                blk.append(PB(sc + '.', r['v'][i], SCH))
            s.append(KeepTogether(blk))
            s.append(Spacer(1, 3))
        return s
    return story


def rec(name, pairs):
    """one record: bold name, then label: text lines"""
    blk = [Paragraph(escape(clean(name)), REF)]
    for lab, tx in pairs:
        if tx:
            blk.append(PB(lab + ':', tx, SCH))
    return blk


def build_library(lib):
    def story():
        s = title_block('How the Four Views Read Revelation',
                        'Reference Library',
                        ['Five disputed passages across nine modern scholars; the classical and modern writers behind each approach; '
                         'each approach’s core premise and where its own interpreters agree and disagree; a symbol dictionary; and, '
                         'kept apart at the end, a separate reading (Right Division and the Acts Overlap) that is not one of the four approaches.',
                         'These entries describe how writers and traditions read Revelation. They are not statements of what the text itself says, '
                         'and none is marked as correct.'])
        # 1 disputed
        s.append(Paragraph('Disputed Passages: Nine Scholars Compared', H1))
        s.append(P('Five of the most debated passages, each set out across nine modern interpreters with the work cited.'))
        for d in lib['disputed']:
            s.append(Paragraph(escape(clean(d['title'])), H2))
            s.append(P(d['lead']))
            s.append(Paragraph('The questions', REF))
            s.append(bullets(d['qs'])); s.append(Spacer(1, 6))
            cols = d['cols']
            for row in d['rows']:
                s.append(KeepTogether(rec(row[0], list(zip(cols[1:], row[1:])))[:3]))
                # remaining lines flow
                rest = rec(row[0], list(zip(cols[1:], row[1:])))[3:]
                s.extend(rest); s.append(Spacer(1, 4))
        # 2 writers
        s.append(PageBreak())
        s.append(Paragraph('Classical and Modern Writers by View', H1))
        s.append(P('Historical and modern interpreters grouped by approach, with key works and emphasis.'))
        for grp, key in (('Classical and historical writers', 'classical'), ('Modern writers', 'modern')):
            s.append(Paragraph(grp, H2))
            for g in lib[key]:
                s.append(Paragraph(escape(clean(g['title'])), REF))
                s.append(PB('Core focus:', g['focus']))
                cols = g['cols']
                for row in g['rows']:
                    blk = rec(row[0], list(zip(cols[1:], row[1:])))
                    s.append(KeepTogether(blk[:2])); s.extend(blk[2:]); s.append(Spacer(1, 3))
        # 3 debates
        s.append(PageBreak())
        s.append(Paragraph('Scholars and Debates Across the Four Views', H1))
        s.append(P('For each approach: its core premise, key proponents, and where its own interpreters agree and disagree.'))
        D = lib['debates']
        for v in D['views']:
            s.append(Paragraph(escape(clean(v['title'])), H2))
            s.append(PB('Core premise:', v['premise']))
            s.append(Paragraph('Classical and historical proponents', REF)); s.append(bullets(v['proponents'])); s.append(Spacer(1, 6))
            s.append(Paragraph(escape(clean(v['agreeH'])), REF)); s.append(bullets(v['agree'])); s.append(Spacer(1, 6))
            s.append(Paragraph(escape(clean(v['disH'])), REF)); s.append(bullets(v['disagree'])); s.append(Spacer(1, 6))
        s.append(Paragraph(escape(clean(D['summaryTitle'])), H2)); s.append(bullets(D['summary'])); s.append(Spacer(1, 6))
        # 4 symbols
        s.append(PageBreak())
        s.append(Paragraph('Symbol Dictionary', H1))
        s.append(P('Revelation’s major symbols, with how each approach reads them. The last line of each entry belongs to a separate reading, '
                   'Right Division / Acts Overlap, described in the final section. It is not one of the four approaches.'))
        for y in lib['symbols']:
            nm = y['sym'] + (' (' + y['ref'] + ')' if y.get('ref') else '')
            blk = [Paragraph(escape(clean(nm)), REF)]
            for i, sc in enumerate(SCHOOLS):
                blk.append(PB(sc + '.', y['v'][i], SCH))
            blk.append(PB('Right Division (a separate reading).', y['rd'], SCH))
            s.append(KeepTogether(blk[:3])); s.extend(blk[3:]); s.append(Spacer(1, 3))
        # 5 separate reading
        s.append(PageBreak())
        s.append(Paragraph('A Separate Reading: Right Division and the Acts Overlap', H1))
        s.append(P('The four approaches differ on timing and method. This section sets out a different kind of reading: one that places Revelation '
                   'under Israel’s prophetic program, distinct from the program given through Paul. It is not one of the four approaches and is shown on its own.'))
        R = lib['rd']
        for title, key in (('Right Division compared with the four views', 'overlap'), ('The seven churches (Revelation 2–3)', 'churches'), ('Revelation 4–22', 'late')):
            s.append(Paragraph(title, H2))
            ul = []
            def flush():
                if ul:
                    s.append(bullets(list(ul))); s.append(Spacer(1, 6)); ul[:] = []
            for b in R[key]:
                if b['k'] == 'b':
                    ul.append(b['t']); continue
                flush()
                if b['k'] == 'p':
                    s.append(P(b['t']))
                elif b['k'] == 'h':
                    s.append(Paragraph(escape(clean(b['t'])), REF))
                elif b['k'] == 't':
                    for row in b['rows']:
                        blk = rec(row[0], list(zip(b['cols'][1:], row[1:])))
                        s.append(KeepTogether(blk[:2])); s.extend(blk[2:]); s.append(Spacer(1, 3))
            flush()
        return s
    return story


def main():
    vv = json.load(open(os.path.join(DATA, 'vv.json'), encoding='utf-8'))
    lib = json.load(open(os.path.join(DATA, 'lib.json'), encoding='utf-8'))
    jobs = [('revelation-four-views-verse-by-verse-overview.pdf', build_vbv(vv, lib), 'How the Four Views Read Revelation: Verse-by-Verse Overview'),
            ('revelation-four-views-at-a-glance.pdf', build_glance(lib), 'How the Four Views Read Revelation: The Four Approaches at a Glance'),
            ('revelation-four-views-reference-library.pdf', build_library(lib), 'How the Four Views Read Revelation: Reference Library')]
    for fn, st, ti in jobs:
        make(os.path.join(OUT, fn), ti, st, ti)
        print('built', fn)


if __name__ == '__main__':
    main()
