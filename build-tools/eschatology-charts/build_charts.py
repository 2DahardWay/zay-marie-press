#!/usr/bin/env python3
"""Builds the five Eschatology timeline chart PDFs (one per millennial view).
Usage: python3 build_charts.py <outdir>
Roboto only (fonts/). Each chart is a single landscape page laid over the
publisher-supplied artwork in art/<file>.jpg (downsized from the 4x originals).
Edit CHARTS below to change a station, reference or footer, then rebuild."""
import sys, os, math, io
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor, Color

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'fonts')
for n in ['Regular', 'Italic', 'Bold', 'BoldItalic']:
    pdfmetrics.registerFont(TTFont('Roboto-' + n, os.path.join(FONTS, 'Roboto-%s.ttf' % n)))

W, H = 1300, 920
GOLD = HexColor('#E8B84A'); GOLD_D = HexColor('#B8871C'); NAVY = HexColor('#0B1A2E')
WHITE = HexColor('#FFFFFF'); SOFT = HexColor('#DCE3EC')

STANDARD_FOOT = ('This chart presents one family of views as its holders state it. Holders vary within each view, '
                 'and Christians differ on the timing of the Rapture, the Tribulation and the Millennium.')

CHARTS = [
 dict(file='postmillennial', title='A Biblical Timeline in a Postmillennial View',
  theme=dict(sky=('#0B1A2E', '#3A5A82'), glow=(0.30, 0.50, '#F2C45A'), hills=('#1D3552', '#2E5A3A', '#4C7C3C'), rays=False),
  bands=[('Christ reigns now; the gospel advances through the age (the thousand years is often read as an extended era)', 0, 3)],
  stations=[
   dict(h='Present Age', s='Christ Reigns', d='Christ rules now from heaven over all things.', r='Matthew 28:18–20; Psalm 110:1–2'),
   dict(h='Gospel Advance', s='The Kingdom Grows', d='The gospel spreads and shapes nations over time.', r='Matthew 13:31–33; Psalm 2:8'),
   dict(h='The Millennium', s='A Long Era of Gospel Success', d='A period of widespread blessing under Christ’s present reign.', r='Revelation 20:1–6; Isaiah 11:9'),
   dict(h='Final Rebellion', s='A Brief Release', d='Satan is released briefly before the end, as many holders read it.', r='Revelation 20:7–10'),
   dict(h='Return of Christ', s='One Return', d='Christ returns after the thousand years.', r='Matthew 25:31; 1 Thessalonians 4:16–17'),
   dict(h='Resurrection & Judgment', s='The Dead Raised, All Judged', d='The resurrection and the final judgment follow Christ’s return.', r='John 5:28–29; Revelation 20:11–15'),
   dict(h='New Heaven & New Earth', s='The New Creation', d='God makes all things new.', r='Revelation 21:1–5; 22:1–5'),
  ], foot=STANDARD_FOOT),
 dict(file='amillennial', title='A Biblical Timeline in an Amillennial View',
  theme=dict(sky=('#0B1A2E', '#2F4C73'), glow=(0.50, 0.62, '#F6E3A6'), hills=('#1A2F4A', '#2C4F6B', '#3E6A55'), rays=True),
  bands=[('The “thousand years” is the present age: Christ reigns now, with the saints who have died (Revelation 20:1–6)', 1, 2)],
  stations=[
   dict(h='Christ’s First Coming', s='Cross, Resurrection, Ascension', d='Christ’s victory is won and he is enthroned.', r='Colossians 2:13–15; Ephesians 1:20–22'),
   dict(h='The Present Age', s='Christ Reigns · Satan Bound', d='The gospel goes to the nations; Satan cannot deceive them as before.', r='Revelation 20:1–3; Matthew 12:29; 28:18–20'),
   dict(h='Tribulation Marks the Age', s='Distress Throughout', d='Trial and apostasy mark the age and may intensify before the end.', r='Matthew 24:21; 2 Thessalonians 2:3'),
   dict(h='Christ’s Return', s='One Return', d='Christ returns once, after the “thousand years.”', r='Matthew 24:30–31; 1 Thessalonians 4:16–17'),
   dict(h='Resurrection & Judgment', s='All Raised, All Judged', d='The resurrection and judgment of all follow together.', r='John 5:28–29; Matthew 25:31–46'),
   dict(h='New Heaven & New Earth', s='The New Creation', d='No future earthly age intervenes; the new creation follows.', r='Revelation 21:1–5; 2 Peter 3:10–13'),
  ], foot=STANDARD_FOOT),
 dict(file='historic-premillennial', title='A Biblical Timeline in a Historic Premillennial View',
  theme=dict(sky=('#0B1A2E', '#3A4F78'), glow=(0.60, 0.55, '#F7D77A'), hills=('#2A2536', '#3B5A44', '#5A8745'), rays=True, storm=True),
  bands=[('The church remains on earth through the tribulation', 1, 1)],
  stations=[
   dict(h='Present Age', s='The Gospel Is Proclaimed', d='The church, one people of God across both testaments, bears witness.', r='Matthew 24:14; Matthew 28:19–20'),
   dict(h='The Tribulation', s='The Church Passes Through', d='A period of great distress comes before Christ’s return.', r='Matthew 24:21–22; Revelation 7:14'),
   dict(h='Return of Christ', s='Believers Raised and Gathered', d='Christ returns, ends the tribulation, and the righteous dead are raised.', r='Matthew 24:29–31; 1 Thessalonians 4:16–17; Revelation 19:11–16'),
   dict(h='The Millennium', s='A Literal Reign on Earth', d='Christ reigns for a thousand years; Satan is bound.', r='Revelation 20:1–6'),
   dict(h='Rebellion & Final Judgment', s='Satan Defeated, the Dead Judged', d='Satan is released and defeated; the rest of the dead are raised and judged.', r='Revelation 20:7–15'),
   dict(h='New Heaven & New Earth', s='The New Creation', d='God makes all things new.', r='Revelation 21:1–5; 22:1–5'),
  ], foot=STANDARD_FOOT),
 dict(file='dispensational-premillennial', title='A Biblical Timeline in a Dispensational Premillennial View',
  theme=dict(sky=('#0B1A2E', '#3A4F78'), glow=(0.50, 0.60, '#F7D77A'), hills=('#2A2536', '#3B5A44', '#5A8745'), rays=True, storm=True),
  bands=[('Israel and the church are distinct; the church is removed before the tribulation', 0, 1)],
  stations=[
   dict(h='Present Church Age', s='The Gospel Is Proclaimed', d='The church, generally dated from Pentecost, is distinct from Israel.', r='Matthew 24:14; Acts 2'),
   dict(h='Rapture of the Church', s='Believers Gathered to Christ', d='Most holders place the Rapture before the tribulation begins.', r='1 Thessalonians 4:16–17; 1 Corinthians 15:51–52'),
   dict(h='Seven-Year Tribulation', s='Daniel’s Seventieth Week', d='A seven-year period, chiefly concerning Israel.', r='Daniel 9:27; Matthew 24:15, 21',
        subs=[('First 3½ Years', 'Early Tribulation'), ('Midpoint', 'Abomination of Desolation'), ('Final 3½ Years', 'Great Tribulation')], w=2.3),
   dict(h='Return of Christ', s='Christ Returns in Glory', d='Christ returns with his saints.', r='Revelation 19:11–16'),
   dict(h='Millennium', s='The Thousand-Year Reign', d='A literal reign from Jerusalem fulfilling the Old Testament promises to national Israel.', r='Revelation 20:1–6'),
   dict(h='Final Judgment', s='The Great White Throne', d='The rest of the dead are raised and judged.', r='Revelation 20:11–15'),
   dict(h='New Heaven & New Earth', s='The New Creation', d='God makes all things new.', r='Revelation 21:1–5; 22:1–5'),
  ], foot=STANDARD_FOOT),
 dict(file='two-program-premillennial', W=1600, title='A Biblical Timeline in a Two-Program Premillennial View',
  theme=dict(sky=('#0B1A2E', '#34507A'), glow=(0.52, 0.58, '#F7D77A'), hills=('#26233A', '#34574A', '#55813F'), rays=True, storm=True, twopath=True),
  bands=[('Israel’s Prophecy Program', 0, 2), ('Israel’s prophetic promises: future', 4, 6)],
  band2=[('The Body of Christ: the Mystery Program, from Acts 9', 1, 3)],
  stations=[
   dict(h='Acts 1–8', s='Prophecy Program', d='Israel’s Prophecy Program is operating; Pentecost belongs to this setting.', r='Acts 2:14–36; 3:19–21'),
   dict(h='Acts 9–28', s='The Overlap', d='The Mystery Program begins with Paul. Both programs operate concurrently.', r='Acts 9:15; Ephesians 3:1–9'),
   dict(h='Acts 28', s='National Suspension', d='Israel’s national prophetic operation is judicially suspended; the Mystery Program continues.', r='Acts 28:25–28'),
   dict(h='Body’s Resurrection & Catching Away', s='Before Daniel’s Seventieth Week', d='The Body is raised and caught away before the prophetic events of the Day of the Lord.', w=1.3, r='1 Thessalonians 4:16–17; 1 Corinthians 15:51–52'),
   dict(h='Daniel’s Seventieth Week', s='Seven Years, Still Future', d='Revelation’s visions are read within Israel’s Prophecy Program.', r='Daniel 9:27; Matthew 24:15, 21',
        subs=[('First 3½ Years', 'Early'), ('Midpoint', 'Abomination'), ('Final 3½ Years', 'Great Tribulation')], w=2.2),
   dict(h='Return of Christ', s='The King Returns', d='Christ returns before a literal kingdom on the earth.', r='Revelation 19:11–16'),
   dict(h='The Thousand Years', s='Davidic King at Jerusalem', d='A literal kingdom fulfilling God’s promises to Israel.', r='Revelation 20:1–6; Luke 1:32–33'),
   dict(h='Great White Throne', s='The Final Judgment', d='The rest of the dead are raised and judged.', r='Revelation 20:11–15'),
   dict(h='New Heaven & New Earth', s='The New Creation', d='God makes all things new.', r='Revelation 21:1–5; 22:1–5'),
  ], foot=('This chart presents the position of Zay-Marie Press, which is described on the Eschatology page. '
           'Christians differ on the timing of the Rapture, the Tribulation and the Millennium.')),
]


def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t):
    a, b = HexColor(c1), HexColor(c2)
    return Color(lerp(a.red, b.red, t), lerp(a.green, b.green, t), lerp(a.blue, b.blue, t))


def wrap(c, text, font, size, width):
    return simpleSplit(text, font, size, width)


def wrap_refs(text, font, size, width):
    items = [t.strip() for t in text.split(';')]
    lines, cur = [], ''
    for it in items:
        trial = (cur + '; ' + it) if cur else it
        if cur and pdfmetrics.stringWidth(trial + ';', font, size) > width:
            lines.append(cur + ';'); cur = it
        else:
            cur = trial
    lines.append(cur)
    return lines


def draw_text_block(c, lines, x, y, font, size, color, lead, align='center'):
    c.setFont(font, size); c.setFillColor(color)
    for ln in lines:
        if align == 'center': c.drawCentredString(x, y, ln)
        else: c.drawString(x, y, ln)
        y -= lead
    return y


def build(ch, out):
    global W, H
    from PIL import Image
    art_path = os.path.join(HERE, 'art', ch['file'] + '.jpg')
    iw, ih = Image.open(art_path).size
    W, sb = ART[ch['file']]
    H = round(W * ih / iw)
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName='Roboto-Regular', initialFontSize=12)
    c.setTitle('The End Times — ' + ch['title'].replace('A Biblical Timeline in ', ''))
    c.setAuthor('Zay-Marie Press'); c.setSubject('Eschatology timeline chart')
    c.setFillColor(HexColor('#010F23')); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.drawImage(art_path, 0, 0, width=W, height=H)
    # soft darkening at the top so the title reads over any sky
    c.saveState()
    for i in range(60):
        t = i / 59.0
        c.setFillColor(Color(0.02, 0.06, 0.13, alpha=0.62 * (1 - t) ** 1.6))
        c.rect(0, H - 0.2 * H * (i + 1) / 60.0, W, 0.2 * H / 60.0 + 1, stroke=0, fill=1)
    c.restoreState()
    c.setStrokeColor(GOLD_D); c.setLineWidth(3); c.rect(16, 16, W - 32, H - 32, stroke=1, fill=0)
    c.setLineWidth(1); c.rect(24, 24, W - 48, H - 48, stroke=1, fill=0)
    tsz = 74
    c.setFont('Roboto-Bold', tsz); c.setFillColor(HexColor('#3A2A08')); c.drawCentredString(W / 2 + 3, H - 107, 'THE END TIMES')
    c.setFillColor(GOLD); c.drawCentredString(W / 2, H - 104, 'THE END TIMES')
    c.setFont('Roboto-BoldItalic', 25); c.setFillColor(HexColor('#FFF3CF'))
    c.drawCentredString(W / 2, H - 146, ch['title'])
    c.setStrokeColor(GOLD); c.setLineWidth(1.5)
    c.line(110, H - 94, 330, H - 94); c.line(W - 330, H - 94, W - 110, H - 94)

    stations = ch['stations']; n = len(stations)
    L, R = 62, W - 62
    ws = [s_.get('w', 1.0) for s_ in stations]; tot = sum(ws)
    xs = [L]
    for w_ in ws: xs.append(xs[-1] + (R - L) * w_ / tot)
    centers = [(xs[i] + xs[i + 1]) / 2 for i in range(n)]
    line_y = H * (1 - sb) + 2
    FOOT_TOP = 118

    def stations_pass(cv, ts):
        low = line_y
        for i, s_ in enumerate(stations):
            cw = xs[i + 1] - xs[i] - 22; cx_ = centers[i]
            hsize = (25 if n <= 7 else 20) * ts
            hl = wrap(cv, s_['h'], 'Roboto-Bold', hsize, cw)
            while len(hl) > 4 or max(pdfmetrics.stringWidth(t, 'Roboto-Bold', hsize) for t in hl) > cw:
                hsize -= 0.5; hl = wrap(cv, s_['h'], 'Roboto-Bold', hsize, cw)
            y = line_y - 44 * ts
            y = draw_text_block(cv, hl, cx_, y, 'Roboto-Bold', hsize, WHITE, hsize + 3)
            y -= 5 * ts
            y = draw_text_block(cv, wrap(cv, s_['s'], 'Roboto-BoldItalic', 15 * ts, cw), cx_, y, 'Roboto-BoldItalic', 15 * ts, HexColor('#F3E3B6'), 18.5 * ts)
            y -= 5 * ts
            if s_.get('subs'):
                k = len(s_['subs']); sw = cw / k
                bot = y
                for j, (a1, a2) in enumerate(s_['subs']):
                    sx = xs[i] + 11 + sw * (j + .5)
                    if j > 0:
                        cv.setStrokeColor(Color(0.9, 0.72, 0.29, alpha=0.6)); cv.line(xs[i] + 11 + sw * j, y + 4, xs[i] + 11 + sw * j, y - 40 * ts)
                    yy = draw_text_block(cv, wrap(cv, a1, 'Roboto-Bold', 12.5 * ts, sw - 8), sx, y - 8 * ts, 'Roboto-Bold', 12.5 * ts, WHITE, 15 * ts)
                    yy = draw_text_block(cv, wrap(cv, a2, 'Roboto-Italic', 12.5 * ts, sw - 8), sx, yy - 1, 'Roboto-Italic', 12.5 * ts, SOFT, 15 * ts)
                    bot = min(bot, yy)
                y = min(y - 52 * ts, bot - 2)
            y = draw_text_block(cv, wrap(cv, s_['d'], 'Roboto-Italic', 14.5 * ts, cw), cx_, y - 3 * ts, 'Roboto-Italic', 14.5 * ts, SOFT, 18 * ts)
            y -= 7 * ts
            cv.setStrokeColor(GOLD_D); cv.setLineWidth(1); cv.line(cx_ - 26, y + 4, cx_ + 26, y + 4)
            rsz = 14 * ts
            rl = wrap_refs(s_['r'], 'Roboto-BoldItalic', rsz, cw)
            while max(pdfmetrics.stringWidth(t, 'Roboto-BoldItalic', rsz) for t in rl) > cw and rsz > 9:
                rsz -= 0.5; rl = wrap_refs(s_['r'], 'Roboto-BoldItalic', rsz, cw)
            y = draw_text_block(cv, rl, cx_, y - 13 * ts, 'Roboto-BoldItalic', rsz, GOLD, rsz + 3.5)
            low = min(low, y)
        return low

    ts = 1.0
    while ts > 0.6:
        dry = canvas.Canvas(io.BytesIO(), pagesize=(W, H), initialFontName='Roboto-Regular')
        if stations_pass(dry, ts) >= FOOT_TOP + 10: break
        ts -= 0.03
    print('  %s: scale %.2f' % (ch['file'], ts))

    def band(label, a, b, y, fill):
        bx0, bx1 = xs[a] + 6, xs[b + 1] - 6
        lines = simpleSplit(label, 'Roboto-Bold', 13, bx1 - bx0 - 20)
        hh = 10 + 16 * len(lines)
        c.setFillColor(fill); c.setStrokeColor(GOLD); c.setLineWidth(1.2)
        c.roundRect(bx0, y, bx1 - bx0, hh, 7, stroke=1, fill=1)
        yy = y + hh - 18
        c.setFont('Roboto-Bold', 13); c.setFillColor(HexColor('#FBEBC0'))
        for ln in lines:
            c.drawCentredString((bx0 + bx1) / 2, yy, ln); yy -= 16
    for lab, a, b in ch.get('bands', []):
        band(lab, a, b, line_y + 22, Color(0.03, 0.08, 0.16, alpha=0.9))
    for lab, a, b in ch.get('band2', []):
        band(lab, a, b, line_y + 66, Color(0.2, 0.12, 0.02, alpha=0.9))
    c.setStrokeColor(GOLD); c.setLineWidth(5); c.line(L - 20, line_y, R + 8, line_y)
    pp = c.beginPath(); pp.moveTo(R + 22, line_y); pp.lineTo(R + 2, line_y + 11); pp.lineTo(R + 2, line_y - 11); pp.close()
    c.setFillColor(GOLD); c.drawPath(pp, stroke=0, fill=1)
    for cx_ in centers:
        c.setFillColor(HexColor('#FFE9A8')); c.setStrokeColor(GOLD_D); c.setLineWidth(2)
        c.circle(cx_, line_y, 9, stroke=1, fill=1)
    for i in range(1, n):
        c.setStrokeColor(Color(0.9, 0.72, 0.29, alpha=0.45)); c.setLineWidth(1)
        c.line(xs[i], line_y - 24, xs[i], FOOT_TOP + 4)
    stations_pass(c, ts)
    c.setStrokeColor(GOLD_D); c.setLineWidth(1); c.line(70, FOOT_TOP - 6, W - 70, FOOT_TOP - 6)
    fl = wrap(c, ch['foot'], 'Roboto-Italic', 12.5, W - 180)
    draw_text_block(c, fl, W / 2, FOOT_TOP - 26, 'Roboto-Italic', 12.5, HexColor('#E7DFC8'), 16)
    c.setFont('Roboto-Bold', 11); c.setFillColor(GOLD)
    c.drawCentredString(W / 2, 44, 'ZAY-MARIE PRESS  ·  zaymariepress.com/eschatology.html')
    c.showPage(); c.save()


ART = {'postmillennial': (1300, 0.556), 'amillennial': (1300, 0.484), 'historic-premillennial': (1300, 0.596), 'dispensational-premillennial': (1300, 0.492), 'two-program-premillennial': (1600, 0.532)}


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for ch in CHARTS:
        p = os.path.join(out, 'zay-marie-press-end-times-chart-%s.pdf' % ch['file'])
        build(ch, p); print(p)
