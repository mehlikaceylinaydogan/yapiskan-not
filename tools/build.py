# Not Kâğıdı: masaustu not kagidi widget'ini (Rainmeter skin) uretir ve .rmskin olarak paketler.
# Kullanim: python3 build.py   (DEST ile hedef klasor degistirilebilir)
import os, shutil, zipfile, struct, io, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tema
from rozet import rozet
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get('FONTS', '/mnt/project-files/masaustu-ortak/web/fonts')
NAME = 'Not Kâğıdı'
SK = 'YapiskanNot'
out = '/tmp/yn/out'
shutil.rmtree(out, ignore_errors=True)
base = f'{out}/{SK}'
R = '@Resources'
os.makedirs(f'{base}/{R}/Images'); os.makedirs(f'{base}/{R}/Fonts')
for f in os.listdir(FONTS):
    shutil.copy(f'{FONTS}/{f}', f'{base}/{R}/Fonts/{f}')


def w16(path, text):
    open(path, 'w', encoding='utf-16', newline='').write(text.replace('\r\n', '\n').replace('\n', '\r\n'))


# ---------- words: (Turkce, English) ----------
STR = {
    'Title': ('Notlarım', 'My Notes'),
    'CountFmt': ('{n} not', '{n} to do'),
    'Empty': ('boş', 'empty'),
    'Add': ('✎  Yazmak için dokun, Enter ile ekle', '✎  Tap to write, press Enter to add'),
    'Full': ('Kâğıt doldu. Birkaçını silince yer açılır.', 'The note is full. Delete a few to make room.'),
    'SaveFail': ('Not kaydedilemedi.', 'Could not save the note.'),
    'DelArm': ('Sil?', 'Delete?'),
    'DelTip': ('Sil (iki kez dokun)', 'Delete (tap twice)'),
    'DoneTip': ('Bitti / bitmedi', 'Done / not done'),
    'EditTip': ('Düzenlemek için dokun. Yazıyı silip Enter: not kalkar.', 'Tap to edit. Clear the text and press Enter to remove it.'),
    'Clear': ('Bitenleri temizle', 'Clear done'),
    'ClearArm': ('Emin misin? Dokun', 'Sure? Tap again'),
    'SizeTip': ('Boyut: %100 / %125 / %150', 'Size: 100% / 125% / 150%'),
    'Collapse': ('Küçült', 'Hide'),
    'Expand': ('Aç', 'Open'),
    'LangName': ('TR', 'EN'),
    'LangTip': ('Dil: Türkçe / English', 'Language: English / Türkçe'),
    'C1': ('Renk 1', 'Colour 1'), 'C2': ('Renk 2', 'Colour 2'), 'C3': ('Renk 3', 'Colour 3'), 'C4': ('Renk 4', 'Colour 4'), 'C5': ('Renk 5', 'Colour 5'),
    'StyTip': ('Tasarım: Pastel / Sade', 'Style: Pastel / Minimal'),
    'ModeTip': ('Açık / koyu görünüm', 'Light / dark mode'),
    'Hello1': ('Bana dokun, yazımı değiştir', 'Tap me to change my text'),
    'Hello2': ('♡ ile işaretle, × ile sil', 'Tick with ♡, delete with ×'),
    'Hello3': ('Tutup sürükleyerek taşıyabilirsin', 'Drag me anywhere on the desktop'),
}
for lang, li in (('tr', 0), ('en', 1)):
    w16(f'{base}/{R}/Dil-{lang}.inc', '[Variables]\n' + ''.join(f'T_{k}={v[li]}\n' for k, v in STR.items()))

w16(f'{base}/{R}/Variables.inc', '[Variables]\nLang=tr\nCollapsed=0\n'
    '; boyut: 100, 125 ya da 150\nSize=\n'
    # ç/ğ/ş gibi harfli Windows kullanıcı adlarında Lua dosya açamazsa kayıtlar burada durur, güncellemede korunur
    + ''.join(f'KV_{SK}_{k}_txt=\n' for k in ('notlar', 'tema')))

PAL = {th: {k: tema.rgb(v) for k, v in tema.pal('pastel', 'acik', th).items()} for th in tema.TONES}
THEMES = tema.TONES
DOTS = [tema.rgb(c) for c in tema.DOTS['pastel']]
lua = open(f'{HERE}/YapiskanNot.lua', encoding='utf-8').read()
assert '-- @PALETTES@' in lua
w16(f'{base}/{R}/YapiskanNot.lua', lua.replace('-- @PALETTES@', tema.lua_table()))
w16(f'{base}/{R}/Tema.inc', '[Variables]\n' + ''.join(f'{k}={v}\n' for k, v in tema.tema_vars('pastel', 'acik', 'pembe').items()))


def rgb(s): return tuple(int(x) for x in s.split(','))


# ---------- tiny post-it icon for the header ----------
def icon(theme, size=26):
    p = PAL[theme]
    S = 8
    W = H = 30 * S
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((5 * S, 7 * S, 28 * S, 29 * S), fill=rgb(p['Accent']) + (80,))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.4 * S)))
    d = ImageDraw.Draw(im)
    d.polygon([(3 * S, 5 * S), (27 * S, 5 * S), (27 * S, 21 * S), (19 * S, 28 * S), (3 * S, 28 * S)], fill=rgb(DOTS[THEMES.index(theme)]))
    d.polygon([(27 * S, 21 * S), (19 * S, 21 * S), (19 * S, 28 * S)], fill=rgb(p['Fold']))
    for yy in (13, 18):
        d.line((7 * S, yy * S, 22 * S if yy == 13 else 17 * S, yy * S), fill=rgb(p['Soft']) + (255,), width=int(1.6 * S))
    tape = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(tape).rectangle((9 * S, 1 * S, 21 * S, 8 * S), fill=rgb(p['Tape']) + (225,))
    im.alpha_composite(tape.rotate(-6, center=(15 * S, 4 * S), resample=Image.BICUBIC))
    # tam ekran boyutu (26x26): Rainmeter kucultmesin, simge keskin kalsin
    return im.resize((size, size), Image.LANCZOS)


# her boyut (%100 / %125 / %150) icin resimler kendi klasorunde, tam o boyutta cizilir (bkz. boyut.py)
import boyut
for key, z in boyut.SIZES:
    d = f'{base}/{R}/Images' + ('' if key == '100' else key)
    os.makedirs(d, exist_ok=True)
    for th in THEMES:
        sfx = '' if th == 'pembe' else '-' + th
        icon(th, boyut.rpx(26, z)).save(f'{d}/not{sfx}.png')
        # sade (Grafit) baslik rozeti
        for md in ('acik', 'koyu'):
            rozet('not', tema.FILL[th], boyut.rpx(26, z)).save(f'{d}/not-sade-{md}-{th}.png')

# ---------- ini ----------
S = []


def sec(name, **kv):
    S.append(f'[{name}]\n' + '\n'.join(f'{k}={v}' for k, v in kv.items()) + '\n')


def act(f): return f'[!CommandMeasure MeasureScript "{f}"]'


MAX = 12
W = 300
var = dict(Sk=SK, Lang='tr', Collapsed='0')
var.update({'@Include': '#@#Variables.inc', '@Include2': '#@#Tema.inc', '@Include3': '#@#Dil-#Lang#.inc',
            'PanelH': 300, 'AddY': 200, 'FootY': 240, 'CountTxt': '', 'CollapseTxt': '–', 'CollapseTip': '',
            'AddTxt': '', 'AddCol': '160,113,134', 'ClearTxt': '', 'ClearCol': '185,85,127', 'NewText': '', 'StyGlyph': '▢', 'ModeGlyph': '☾', 'SzNow': '%100'})
for i in range(1, MAX + 1):
    var.update({f'N{i}': '', f'H{i}': '♡', f'HC{i}': '160,113,134', f'TC{i}': '90,42,62', f'IS{i}': 'Weight | 700',
                f'DX{i}': '×', f'DC{i}': '160,113,134', f'RY{i}': 0, f'LY{i}': 0, f'BF{i}': '0,0,0,0', f'BS{i}': '0,0,0,0'})
for i in range(1, 6):
    var[f'Sw{i}A'] = 0

head = ('[Rainmeter]\nUpdate=1000\nAccurateText=1\nDynamicWindowSize=1\n\n'
        f'[Metadata]\nName={NAME}\nAuthor=Mehlika\n'
        'Information=Masaüstünde yapışkan not kâğıdı. Dokun, yaz, Enter: not eklenir. ♡ ile işaretle, × ile sil.\nVersion=1.0\n\n'
        '[Variables]\n' + ''.join(f'{k}={v}\n' for k, v in var.items()))

sec('MeasureScript', Measure='Script', ScriptFile='#@#YapiskanNot.lua')
sec('MeasureInput', Measure='Plugin', Plugin='InputText', X=28, Y=203, W=244, H=22, FontFace='#FontBody#', FontSize=10,
    FontColor='#Ink#', SolidColor='#Soft#', FocusDismiss=1, DynamicVariables=1, DefaultValue='',
    Command1='[!SetVariable NewText """$UserInput$"""]' + act('Commit()'))
# note: FocusDismiss must stay 1. While an InputText box is open the whole skin stops reacting.

sec('StyTxt', FontFace='#FontBody#', FontWeight='#W7#', FontSize=10, FontColor='#Ink#', AntiAlias=1, DynamicVariables=1)

# ---------- paper ----------
H_ = '#PanelH#'
sec('MeterBg', Meter='Shape', X=0, Y=0, DynamicVariables=1,
    Shape=f'Rectangle 7,17,{W - 10},({H_}-20),6 | Fill Color #ShCol#,#ShA# | StrokeWidth 0',
    Shape2=f'Rectangle 6,15,{W - 10},({H_}-20),6 | Fill Color #ShCol#,#ShA2# | StrokeWidth 0',
    # pastel: katlanan kose ve kagit bandi (PathA); sade (Grafit): yuvarlak koseli kart (RectA) ve koyu baslik seridi (HeadA)
    Shape3='Path Body | Fill Color #Note#,#PathA# | StrokeWidth 0',
    Body=f'4,12 | LineTo {W - 8},12 | LineTo {W - 8},({H_}-8-#Cut#) | LineTo ({W - 8}-#Cut#),({H_}-8) | LineTo 4,({H_}-8) | ClosePath 1',
    Shape4=f'Rectangle 4.5,12.5,{W - 13},({H_}-21),10 | Fill Color #Note#,#RectA# | Stroke Color #Line#,#RectA# | StrokeWidth 1',
    Shape5=f'Rectangle 5,13,{W - 14},45,9.5 | Fill Color #HeadBg#,#HeadA# | StrokeWidth 0',
    Shape6=f'Rectangle 5,40,{W - 14},18 | Fill Color #HeadBg#,#HeadA# | StrokeWidth 0',
    Shape7='Path Fold | Fill Color #Fold#,#FoldA# | StrokeWidth 0',
    Fold=f'{W - 8},({H_}-30) | LineTo {W - 30},({H_}-30) | LineTo {W - 30},({H_}-8) | ClosePath 1',
    Shape8=f'Rectangle {W // 2 - 38},2,76,22 | Fill Color #Tape#,#TapeA# | StrokeWidth 0 | Rotate -4',
    Shape9='Line 16,58,284,58 | Stroke Color #Line#,#PathA# | StrokeWidth 1.5 | StrokeDashes #Dash# | StrokeDashCap Round',
    Shape10=f'Line 5,58.5,{W - 9},58.5 | Stroke Color #HeadLine#,#HeadA# | StrokeWidth 1')

sec('MeterIcon', Meter='Image', ImageName='#@#Images\\not#ImgSfx#.png', X=14, Y=24, W=26, H=26, AntiAlias=1, DynamicVariables=1,
    Hidden='#IconHide#')
sec('MeterTitle', Meter='String', MeterStyle='StyTxt', X='#TitleX#', Y=37, StringAlign='LeftCenter', FontFace='#FontHead#', StringStyle='#HeadStyle#',
    FontWeight='#W7#', FontSize='#HeadSize#', FontColor='#HeadFg#', Text='#T_Title#')
sec('MeterCount', Meter='String', MeterStyle='StyTxt', X='8R', Y=40, StringAlign='LeftCenter', FontSize=8.5, FontWeight='#W8#', FontColor='#HeadMute#',
    FontFace='#FontMono#', StringCase='#Case#', Text='#CountTxt#')
def btn(name, x, glyph, act_, tip, size=12):
    shp = 'Rectangle 1,1,24,24,#BtnR# | Fill Color {f} | Stroke Color #BtnStroke# | StrokeWidth 1.5'
    sec(name + 'Bg', Meter='Shape', X=x, Y=24, Shape=shp.replace('{f}', '#BtnFill#'),
        MouseOverAction=f'[!SetOption {name}Bg Shape "{shp.replace("{f}", "#BtnHover#")}"][!UpdateMeter {name}Bg][!Redraw]',
        MouseLeaveAction=f'[!SetOption {name}Bg Shape "{shp.replace("{f}", "#BtnFill#")}"][!UpdateMeter {name}Bg][!Redraw]',
        LeftMouseUpAction=act(act_), ToolTipText=tip, DynamicVariables=1)
    sec(name, Meter='String', MeterStyle='StyTxt', X=x + 13, Y=37, StringAlign='CenterCenter', FontSize=size,
        FontWeight='#W9#', FontColor='#BtnInk#', Text=glyph, **({} if name == 'MeterCol' else {'FontFace': 'Segoe UI Symbol'}))


btn('MeterSty', W - 106, '#StyGlyph#', 'ToggleStyle()', '#T_StyTip#', 9)
btn('MeterMode', W - 76, '#ModeGlyph#', 'ToggleMode()', '#T_ModeTip#', 10)
btn('MeterCol', W - 46, '#CollapseTxt#', 'ToggleCollapse()', '#CollapseTip#')

# ---------- note rows ----------
for i in range(1, MAX + 1):
    g = f'R{i}'
    sec(f'MeterL{i}', Meter='Shape', X=0, Y=f'#LY{i}#', Shape='Line 16,0,284,0 | Stroke Color #Line# | StrokeWidth 1',
        DynamicVariables=1, Group=g, Hidden=1)
    sec(f'MeterB{i}', Meter='Shape', X=17, Y=f'(#RY{i}#+1)', Shape=f'Rectangle 0.75,0.75,14,14,3 | Fill Color #BF{i}# | Stroke Color #BS{i}# | StrokeWidth 1.5',
        DynamicVariables=1, Group=g, Hidden=1)
    sec(f'MeterH{i}', Meter='String', MeterStyle='StyTxt', X=25, Y=f'(#RY{i}#-2)', W=22, H=22, StringAlign='Center',
        FontSize=12, FontWeight='#W9#', FontColor=f'#HC{i}#', Text=f'#H{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'ToggleDone({i})'), ToolTipText='#T_DoneTip#', Group=g, Hidden=1)
    sec(f'MeterT{i}', Meter='String', MeterStyle='StyTxt', X=40, Y=f'#RY{i}#', W=224, ClipString=2, ClipStringH=58,
        FontColor=f'#TC{i}#', Text=f'#N{i}#', InlineSetting=f'#IS{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'StartEdit({i})'), ToolTipText='#T_EditTip#', Group=g, Hidden=1)
    sec(f'MeterD{i}', Meter='String', MeterStyle='StyTxt', X=W - 16, Y=f'(#RY{i}#-1)', StringAlign='Right', FontSize=10,
        FontWeight='#W9#', FontColor=f'#DC{i}#', Text=f'#DX{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'Del({i})'), ToolTipText='#T_DelTip#', Group=g, Hidden=1)

# ---------- add box + footer ----------
addShape = 'Rectangle 0,0,{w},28,#BoxR# | Fill Color #Soft# | Stroke Color {c} | StrokeWidth 1.5'.replace('{w}', str(W - 28))
sec('MeterAddBg', Meter='Shape', X=14, Y='#AddY#', Shape=addShape.replace('{c}', '#Line#'),
    MouseOverAction=f'[!SetOption MeterAddBg Shape "{addShape.replace("{c}", "#Accent#")}"][!UpdateMeter MeterAddBg][!Redraw]',
    MouseLeaveAction=f'[!SetOption MeterAddBg Shape "{addShape.replace("{c}", "#Line#")}"][!UpdateMeter MeterAddBg][!Redraw]',
    LeftMouseUpAction=act('StartNew()'), DynamicVariables=1, Group='Body')
sec('MeterAdd', Meter='String', MeterStyle='StyTxt', X=28, Y='(#AddY#+14)', W=W - 56, ClipString=1, StringAlign='LeftCenter',
    FontSize=9, FontWeight='#W8#', FontColor='#AddCol#', Text='#AddTxt#', LeftMouseUpAction=act('StartNew()'), Group='Body')
for i in range(1, 6):
    sec(f'MeterSw{i}', Meter='Shape', X=16 + 20 * (i - 1), Y='#FootY#',
        Shape=f'Rectangle 2,2,12,12,#SwR# | Fill Color #Dot{i}# | Stroke Color #HeadInk#,#Sw{i}A# | StrokeWidth 1.5',
        Shape2='Rectangle 0,0,16,16 | Fill Color 0,0,0,1 | StrokeWidth 0',
        LeftMouseUpAction=act(f'SetTheme({i})'), ToolTipText=f'#T_C{i}#', DynamicVariables=1, Group='Body')
sec('MeterClear', Meter='String', MeterStyle='StyTxt', X=162, Y='(#FootY#+8)', StringAlign='CenterCenter', FontSize=8, FontFace='#FontMono#', StringCase='#Case#',
    FontWeight='#W8#', FontColor='#ClearCol#', Text='#ClearTxt#', SolidColor='0,0,0,1', LeftMouseUpAction=act('ClearDone()'),
    Group='Body')
# boyut: dokundukca %100 > %125 > %150
szShape = 'Rectangle 0,0,38,20,#LangR# | Fill Color {f} | Stroke Color #Line# | StrokeWidth 1.2'
sec('MeterSzBg', Meter='Shape', X=W - 94, Y='(#FootY#-2)', Shape=szShape.replace('{f}', '#Soft#'),
    MouseOverAction=f'[!SetOption MeterSzBg Shape "{szShape.replace("{f}", "#Fold#")}"][!UpdateMeter MeterSzBg][!Redraw]',
    MouseLeaveAction=f'[!SetOption MeterSzBg Shape "{szShape.replace("{f}", "#Soft#")}"][!UpdateMeter MeterSzBg][!Redraw]',
    LeftMouseUpAction=act('CycleSize()'), ToolTipText='#T_SizeTip#', DynamicVariables=1, Group='Body')
sec('MeterSz', Meter='String', MeterStyle='StyTxt', X=W - 75, Y='(#FootY#+8)', StringAlign='CenterCenter', FontSize=7.5, FontFace='#FontMono#',
    FontWeight='#W9#', FontColor='#Accent#', Text='#SzNow#', Group='Body')
langShape = 'Rectangle 0,0,34,20,#LangR# | Fill Color {f} | Stroke Color #Line# | StrokeWidth 1.2'
sec('MeterLangBg', Meter='Shape', X=W - 50, Y='(#FootY#-2)', Shape=langShape.replace('{f}', '#Soft#'),
    MouseOverAction=f'[!SetOption MeterLangBg Shape "{langShape.replace("{f}", "#Fold#")}"][!UpdateMeter MeterLangBg][!Redraw]',
    MouseLeaveAction=f'[!SetOption MeterLangBg Shape "{langShape.replace("{f}", "#Soft#")}"][!UpdateMeter MeterLangBg][!Redraw]',
    LeftMouseUpAction=act('ToggleLang()'), ToolTipText='#T_LangTip#', DynamicVariables=1, Group='Body')
sec('MeterLang', Meter='String', MeterStyle='StyTxt', X=W - 33, Y='(#FootY#+8)', StringAlign='CenterCenter', FontSize=8, FontFace='#FontMono#',
    FontWeight='#W9#', FontColor='#Accent#', Text='#T_LangName#', Group='Body')

ini = head + '\n' + '\n'.join(S)
for sfx, txt_ in boyut.variants(ini, crlf=False).items():
    w16(f'{base}/{SK}{sfx}.ini', txt_)

# ---------- package ----------
dest = os.environ.get('DEST', '/tmp/yn')
rmskin_ini = (f'[rmskin]\nName={NAME}\nAuthor=Mehlika\nVersion=1.0\nMinimumRainmeter=4.5.0\n'
              f'LoadType=Skin\nLoad={SK}\\{SK}.ini\nVariableFiles={SK}\\@Resources\\Variables.inc\n').replace('\n', '\r\n')
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('RMSKIN.ini', rmskin_ini.encode('utf-16'))
    for root, _, files in os.walk(base):
        for f in sorted(files):
            p = os.path.join(root, f)
            z.write(p, 'Skins/' + os.path.relpath(p, out).replace(os.sep, '/'))
data = buf.getvalue()
open(f'{dest}/{SK}.rmskin', 'wb').write(data + struct.pack('<q', len(data)) + b'\x00RMSKIN\x00')
print('ok', len(data), len(S))
