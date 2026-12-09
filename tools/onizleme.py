# Widget'in yaklasik gorunumunu ciz (Rainmeter olmadan, tanitim icin)
import sys
sys.path.insert(0, '/tmp/yn/kaynak')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/mnt/project-files/ders-defteri/github-repo/rainmeter/DersDefteri/@Resources/Fonts/'
import importlib.util
src = open('/tmp/yn/kaynak/build.py').read()
PAL = eval(src.split('PAL = ')[1].split('\nTHEMES')[0])
DOTS = ['236,160,190', '244,210,100', '140,182,228', '142,198,158', '184,156,224']
THEMES = ['pembe', 'sari', 'mavi', 'yesil', 'lila']
K = 3
def c(s, a=255): return tuple(int(x) for x in s.split(',')) + (a,)
def font(n, pt): return ImageFont.truetype(F + n, round(pt * 1.333 * K))
NOTES = [(False, 'Fizik ödevini bitir (Cuma)'), (True, 'Kimya lab raporunu yazdır'), (False, "Ece'ye kitabını geri ver"),
         (False, 'Salı ofis saati 14:00, A-204 numaralı odada hocaya 3. soruyu sor'), (False, 'Market: süt, yumurta, çilek')]
def sym(d, xy, t, fill, pt, anchor):
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', round(pt * 1.333 * K))
    except Exception: f = font('Nunito-Black.ttf', pt)
    d.text(xy, t, fill=fill, font=f, anchor=anchor)
def note(theme, notes, collapsed=False):
    p = PAL[theme]; W = 300
    body = font('Nunito-Bold.ttf', 10); small = font('Nunito-ExtraBold.ttf', 8.5)
    # layout like the Lua
    meas = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    rows = []; y = 66
    def wrap(t):
        words, lines, cur = t.split(), [], ''
        for w in words:
            tt = (cur + ' ' + w).strip()
            if meas.textlength(tt, font=body) <= 224 * K: cur = tt
            else: lines.append(cur); cur = w
        lines.append(cur); return lines[:3]
    if not collapsed:
        for done, t in notes:
            ls = wrap(t); h = max(18, 18 * len(ls)); rows.append((y + 6, done, ls, y + h + 12)); y += h + 12
        y += 10; addY = y; footY = y + 42; H = y + 90
    else: H = 70
    im = Image.new('RGBA', (W * K + 40 * K, H * K + 40 * K), (0, 0, 0, 0))
    o = 20 * K
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((o + 8 * K, o + 18 * K, o + 296 * K, o + (H - 2) * K), 8 * K, fill=c(p['Accent'], 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * K)))
    d = ImageDraw.Draw(im)
    X = lambda v: o + v * K
    d.polygon([(X(4), X(12)), (X(292), X(12)), (X(292), X(H - 30)), (X(270), X(H - 8)), (X(4), X(H - 8))], fill=c(p['Note']))
    d.polygon([(X(292), X(H - 30)), (X(270), X(H - 30)), (X(270), X(H - 8))], fill=c(p['Fold']))
    tape = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(tape).rectangle((X(112), X(2), X(188), X(24)), fill=c(p['Tape'], 200))
    im.alpha_composite(tape.rotate(4, center=(X(150), X(13)), resample=Image.BICUBIC))
    d = ImageDraw.Draw(im)
    ic = Image.open(f'/tmp/yn/out/YapiskanNot/@Resources/Images/not{"" if theme == "pembe" else "-" + theme}.png').resize((26 * K, 26 * K), Image.LANCZOS)
    im.alpha_composite(ic, (X(14), X(24)))
    tf = font('CormorantGaramond-BoldItalic.ttf', 19)
    d.text((X(46), X(20)), 'Notlarım', fill=c(p['HeadInk']), font=tf)
    tw = d.textlength('Notlarım', font=tf)
    d.text((X(46) + tw + 8 * K, X(33)), f'{sum(1 for dn, _ in notes if not dn)} not', fill=c(p['Mute']), font=small)
    d.ellipse((X(255), X(24), X(279), X(48)), fill=c(p['Soft']), outline=c(p['Line']), width=int(1.5 * K))
    d.text((X(267), X(36)), '+' if collapsed else '–', fill=c(p['Accent']), font=font('Nunito-Black.ttf', 12), anchor='mm')
    if collapsed: return im
    for x in range(16, 284, 6): d.line((X(x), X(58), X(x + 3), X(58)), fill=c(p['Line']), width=int(1.5 * K))
    for ry, done, ls, ly in rows:
        sym(d, (X(25), X(ry + 9)), '♥' if done else '♡', c(p['Accent'] if done else p['Mute']), 11, 'mm')
        for j, l in enumerate(ls):
            d.text((X(40), X(ry + 18 * j)), l, fill=c(p['Mute'] if done else p['Ink']), font=body)
            if done:
                lw = d.textlength(l, font=body); d.line((X(40), X(ry + 18 * j + 10), X(40) + lw, X(ry + 18 * j + 10)), fill=c(p['Mute']), width=K)
        sym(d, (X(284), X(ry + 9)), '×', c(p['Mute']), 10, 'rm')
        d.line((X(16), X(ly), X(284), X(ly)), fill=c(p['Line']), width=K)
    d.rounded_rectangle((X(14), X(addY), X(286), X(addY + 28)), 14 * K, fill=c(p['Soft']), outline=c(p['Line']), width=int(1.5 * K))
    d.text((X(28), X(addY + 14)), '✎  Yazmak için dokun, Enter ile ekle'.replace('✎  ', ''), fill=c(p['Mute']), font=font('Nunito-ExtraBold.ttf', 9), anchor='lm')
    for i, dc in enumerate(DOTS):
        cx, cy = X(24 + 20 * i), X(footY + 8)
        d.ellipse((cx - 6 * K, cy - 6 * K, cx + 6 * K, cy + 6 * K), fill=c(dc), outline=c(p['HeadInk']) if THEMES[i] == theme else None, width=int(1.5 * K))
    if any(dn for dn, _ in notes):
        d.text((X(186), X(footY + 8)), 'Bitenleri temizle', fill=c(p['Accent']), font=small, anchor='mm')
    d.rounded_rectangle((X(250), X(footY - 2), X(284), X(footY + 18)), 10 * K, fill=c(p['Soft']), outline=c(p['Line']), width=int(1.2 * K))
    d.text((X(267), X(footY + 8)), 'TR', fill=c(p['Accent']), font=font('Nunito-Black.ttf', 8), anchor='mm')
    return im
a = note('pembe', NOTES); b = note('sari', [(False, 'Pazartesi: matematik quiz'), (False, 'Su iç, 8 bardak'), (True, 'Kütüphane kartını yenile')])
cc = note('mavi', NOTES[:2], collapsed=True)
pad = 30 * K
Wd = a.width + b.width + pad * 3; Hd = max(a.height, b.height + cc.height) + pad * 2
bg = Image.new('RGBA', (Wd, Hd))
g = ImageDraw.Draw(bg)
for yy in range(Hd):
    t = yy / Hd; g.line((0, yy, Wd, yy), fill=(int(253 - 8 * t), int(238 - 6 * t), int(244 + 4 * t), 255))
bg.alpha_composite(a, (pad, pad)); bg.alpha_composite(b, (pad * 2 + a.width, pad)); bg.alpha_composite(cc, (pad * 2 + a.width, pad + b.height))
bg = bg.resize((bg.width * 2 // K, bg.height * 2 // K), Image.LANCZOS)
bg.convert('RGB').save(sys.argv[1])
print(bg.size)
