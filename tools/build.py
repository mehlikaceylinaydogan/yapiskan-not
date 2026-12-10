# Yapiskan Not: masaustu not kagidi widget'ini (Rainmeter skin) uretir ve .rmskin olarak paketler.
# Kullanim: python3 build.py   (DEST ile hedef klasor degistirilebilir)
import os, shutil, zipfile, struct, io, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = '/mnt/project-files/ders-defteri/github-repo/rainmeter/DersDefteri/@Resources/Fonts'
NAME = 'Yapışkan Not'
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
    'ClearArm': ('Emin misin? Bir daha dokun', 'Sure? Tap again'),
    'Collapse': ('Küçült', 'Hide'),
    'Expand': ('Aç', 'Open'),
    'LangName': ('TR', 'EN'),
    'LangTip': ('Dil: Türkçe / English', 'Language: English / Türkçe'),
    'C1': ('Pembe', 'Pink'), 'C2': ('Sarı', 'Yellow'), 'C3': ('Mavi', 'Blue'), 'C4': ('Yeşil', 'Green'), 'C5': ('Lila', 'Lilac'),
    'Hello1': ('Bana dokun, yazımı değiştir', 'Tap me to change my text'),
    'Hello2': ('♡ ile işaretle, × ile sil', 'Tick with ♡, delete with ×'),
    'Hello3': ('Tutup sürükleyerek taşıyabilirsin', 'Drag me anywhere on the desktop'),
}
for lang, li in (('tr', 0), ('en', 1)):
    w16(f'{base}/{R}/Dil-{lang}.inc', '[Variables]\n' + ''.join(f'T_{k}={v[li]}\n' for k, v in STR.items()))

w16(f'{base}/{R}/Variables.inc', '[Variables]\nLang=tr\nCollapsed=0\n'
    # ç/ğ/ş gibi harfli Windows kullanıcı adlarında Lua dosya açamazsa kayıtlar burada durur, güncellemede korunur
    + ''.join(f'KV_{SK}_{k}_txt=\n' for k in ('notlar', 'tema')))

PAL = {
    'pembe': dict(Note='255,232,240', Tape='250,230,170', Line='244,205,221', Ink='90,42,62', HeadInk='58,16,39', Accent='185,85,127', Mute='160,113,134', Red='194,24,91', Soft='255,246,250', Fold='246,200,218'),
    'sari': dict(Note='255,243,186', Tape='247,198,217', Line='238,220,148', Ink='84,66,28', HeadInk='60,44,10', Accent='176,132,30', Mute='150,130,90', Red='200,72,48', Soft='255,250,226', Fold='240,218,132'),
    'mavi': dict(Note='222,236,252', Tape='250,230,170', Line='196,216,240', Ink='40,58,88', HeadInk='22,38,66', Accent='74,120,178', Mute='112,132,160', Red='200,62,82', Soft='241,247,255', Fold='190,214,244'),
    'yesil': dict(Note='224,244,228', Tape='224,208,244', Line='196,226,204', Ink='44,72,52', HeadInk='24,48,32', Accent='74,140,96', Mute='112,144,120', Red='196,72,72', Soft='243,251,245', Fold='192,226,202'),
    'lila': dict(Note='238,228,252', Tape='200,232,208', Line='218,204,240', Ink='70,48,92', HeadInk='46,26,68', Accent='128,92,180', Mute='136,118,160', Red='196,40,110', Soft='249,245,255', Fold='214,198,244'),
}
THEMES = ['pembe', 'sari', 'mavi', 'yesil', 'lila']
DOTS = ['236,160,190', '244,210,100', '140,182,228', '142,198,158', '184,156,224']
# keep the Lua palette in step with this one
lua = open(f'{HERE}/YapiskanNot.lua', encoding='utf-8').read()
for th, p in PAL.items():
    for k, v in p.items():
        assert f"{k}='{v}'" in lua.split(f'  {th} ')[1].split('\n')[0], (th, k)
w16(f'{base}/{R}/YapiskanNot.lua', lua)
w16(f'{base}/{R}/Tema.inc', '[Variables]\nTheme=pembe\nImgSfx=\n' + ''.join(f'{k}={v}\n' for k, v in PAL['pembe'].items()))


def rgb(s): return tuple(int(x) for x in s.split(','))


# ---------- tiny post-it icon for the header ----------
def icon(theme):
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
    return im.resize((30, 30), Image.LANCZOS)


for th in THEMES:
    sfx = '' if th == 'pembe' else '-' + th
    icon(th).save(f'{base}/{R}/Images/not{sfx}.png')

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
            'AddTxt': '', 'AddCol': '160,113,134', 'ClearTxt': '', 'ClearCol': '185,85,127', 'NewText': ''})
for i in range(1, MAX + 1):
    var.update({f'N{i}': '', f'H{i}': '♡', f'HC{i}': '160,113,134', f'TC{i}': '90,42,62', f'IS{i}': 'Weight | 700',
                f'DX{i}': '×', f'DC{i}': '160,113,134', f'RY{i}': 0, f'LY{i}': 0})
for i in range(1, 6):
    var[f'Sw{i}A'] = 0

head = ('[Rainmeter]\nUpdate=1000\nAccurateText=1\nDynamicWindowSize=1\n\n'
        f'[Metadata]\nName={NAME}\nAuthor=Mehlika\n'
        'Information=Masaüstünde yapışkan not kâğıdı. Dokun, yaz, Enter: not eklenir. ♡ ile işaretle, × ile sil.\nVersion=1.0\n\n'
        '[Variables]\n' + ''.join(f'{k}={v}\n' for k, v in var.items()))

sec('MeasureScript', Measure='Script', ScriptFile='#@#YapiskanNot.lua')
sec('MeasureInput', Measure='Plugin', Plugin='InputText', X=16, Y=200, W=268, H=24, FontFace='Nunito', FontSize=10,
    FontColor='#Ink#', SolidColor='#Soft#', FocusDismiss=1, DynamicVariables=1, DefaultValue='',
    Command1='[!SetVariable NewText """$UserInput$"""]' + act('Commit()'))
# note: FocusDismiss must stay 1. While an InputText box is open the whole skin stops reacting.

sec('StyTxt', FontFace='Nunito', FontWeight=700, FontSize=10, FontColor='#Ink#', AntiAlias=1, DynamicVariables=1)

# ---------- paper ----------
H_ = '#PanelH#'
sec('MeterBg', Meter='Shape', X=0, Y=0, DynamicVariables=1,
    Shape=f'Rectangle 7,17,{W - 10},({H_}-20),6 | Fill Color #Accent#,14 | StrokeWidth 0',
    Shape2=f'Rectangle 6,15,{W - 10},({H_}-20),6 | Fill Color #Accent#,18 | StrokeWidth 0',
    Shape3='Path Body | Fill Color #Note# | StrokeWidth 0',
    Body=f'4,12 | LineTo {W - 8},12 | LineTo {W - 8},({H_}-30) | LineTo {W - 30},({H_}-8) | LineTo 4,({H_}-8) | ClosePath 1',
    Shape4='Path Fold | Fill Color #Fold# | StrokeWidth 0',
    Fold=f'{W - 8},({H_}-30) | LineTo {W - 30},({H_}-30) | LineTo {W - 30},({H_}-8) | ClosePath 1',
    Shape5=f'Rectangle {W // 2 - 38},2,76,22 | Fill Color #Tape#,200 | StrokeWidth 0 | Rotate -4',
    Shape6='Line 16,58,284,58 | Stroke Color #Line# | StrokeWidth 1.5 | StrokeDashes 3,3 | StrokeDashCap Round')

sec('MeterIcon', Meter='Image', ImageName='#@#Images\\not#ImgSfx#.png', X=14, Y=24, W=26, H=26, AntiAlias=1, DynamicVariables=1)
sec('MeterTitle', Meter='String', MeterStyle='StyTxt', X=46, Y=20, FontFace='Cormorant Garamond', StringStyle='Italic',
    FontSize=19, FontColor='#HeadInk#', Text='#T_Title#')
sec('MeterCount', Meter='String', MeterStyle='StyTxt', X='8R', Y='13r', FontSize=8.5, FontWeight=800, FontColor='#Mute#',
    Text='#CountTxt#')
sec('MeterColBg', Meter='Shape', X=W - 46, Y=23,
    Shape='Ellipse 13,13,12 | Fill Color #Soft# | Stroke Color #Line# | StrokeWidth 1.5',
    MouseOverAction='[!SetOption MeterColBg Shape "Ellipse 13,13,12 | Fill Color #Fold# | Stroke Color #Line# | StrokeWidth 1.5"][!UpdateMeter MeterColBg][!Redraw]',
    MouseLeaveAction='[!SetOption MeterColBg Shape "Ellipse 13,13,12 | Fill Color #Soft# | Stroke Color #Line# | StrokeWidth 1.5"][!UpdateMeter MeterColBg][!Redraw]',
    LeftMouseUpAction=act('ToggleCollapse()'), ToolTipText='#CollapseTip#', DynamicVariables=1)
sec('MeterCol', Meter='String', MeterStyle='StyTxt', X=W - 33, Y=36, StringAlign='CenterCenter', FontSize=12, FontWeight=900,
    FontColor='#Accent#', Text='#CollapseTxt#')

# ---------- note rows ----------
for i in range(1, MAX + 1):
    g = f'R{i}'
    sec(f'MeterL{i}', Meter='Shape', X=0, Y=f'#LY{i}#', Shape='Line 16,0,284,0 | Stroke Color #Line# | StrokeWidth 1',
        DynamicVariables=1, Group=g, Hidden=1)
    sec(f'MeterH{i}', Meter='String', MeterStyle='StyTxt', X=25, Y=f'(#RY{i}#-2)', W=22, H=22, StringAlign='Center',
        FontSize=12, FontWeight=900, FontColor=f'#HC{i}#', Text=f'#H{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'ToggleDone({i})'), ToolTipText='#T_DoneTip#', Group=g, Hidden=1)
    sec(f'MeterT{i}', Meter='String', MeterStyle='StyTxt', X=40, Y=f'#RY{i}#', W=224, ClipString=2, ClipStringH=58,
        FontColor=f'#TC{i}#', Text=f'#N{i}#', InlineSetting=f'#IS{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'StartEdit({i})'), ToolTipText='#T_EditTip#', Group=g, Hidden=1)
    sec(f'MeterD{i}', Meter='String', MeterStyle='StyTxt', X=W - 16, Y=f'(#RY{i}#-1)', StringAlign='Right', FontSize=10,
        FontWeight=900, FontColor=f'#DC{i}#', Text=f'#DX{i}#', SolidColor='0,0,0,1',
        LeftMouseUpAction=act(f'Del({i})'), ToolTipText='#T_DelTip#', Group=g, Hidden=1)

# ---------- add box + footer ----------
addShape = 'Rectangle 0,0,{w},28,14 | Fill Color #Soft# | Stroke Color {c} | StrokeWidth 1.5'.replace('{w}', str(W - 28))
sec('MeterAddBg', Meter='Shape', X=14, Y='#AddY#', Shape=addShape.replace('{c}', '#Line#'),
    MouseOverAction=f'[!SetOption MeterAddBg Shape "{addShape.replace("{c}", "#Accent#")}"][!UpdateMeter MeterAddBg][!Redraw]',
    MouseLeaveAction=f'[!SetOption MeterAddBg Shape "{addShape.replace("{c}", "#Line#")}"][!UpdateMeter MeterAddBg][!Redraw]',
    LeftMouseUpAction=act('StartNew()'), DynamicVariables=1, Group='Body')
sec('MeterAdd', Meter='String', MeterStyle='StyTxt', X=28, Y='(#AddY#+14)', W=W - 56, ClipString=1, StringAlign='LeftCenter',
    FontSize=9, FontWeight=800, FontColor='#AddCol#', Text='#AddTxt#', LeftMouseUpAction=act('StartNew()'), Group='Body')
for i, c in enumerate(DOTS, 1):
    sec(f'MeterSw{i}', Meter='Shape', X=16 + 20 * (i - 1), Y='#FootY#',
        Shape=f'Ellipse 8,8,6 | Fill Color {c} | Stroke Color #HeadInk#,#Sw{i}A# | StrokeWidth 1.5',
        Shape2='Rectangle 0,0,16,16 | Fill Color 0,0,0,1 | StrokeWidth 0',
        LeftMouseUpAction=act(f'SetTheme({i})'), ToolTipText=f'#T_C{i}#', DynamicVariables=1, Group='Body')
sec('MeterClear', Meter='String', MeterStyle='StyTxt', X=186, Y='(#FootY#+8)', StringAlign='CenterCenter', FontSize=8.5,
    FontWeight=800, FontColor='#ClearCol#', Text='#ClearTxt#', SolidColor='0,0,0,1', LeftMouseUpAction=act('ClearDone()'),
    Group='Body')
langShape = 'Rectangle 0,0,34,20,10 | Fill Color {f} | Stroke Color #Line# | StrokeWidth 1.2'
sec('MeterLangBg', Meter='Shape', X=W - 50, Y='(#FootY#-2)', Shape=langShape.replace('{f}', '#Soft#'),
    MouseOverAction=f'[!SetOption MeterLangBg Shape "{langShape.replace("{f}", "#Fold#")}"][!UpdateMeter MeterLangBg][!Redraw]',
    MouseLeaveAction=f'[!SetOption MeterLangBg Shape "{langShape.replace("{f}", "#Soft#")}"][!UpdateMeter MeterLangBg][!Redraw]',
    LeftMouseUpAction=act('ToggleLang()'), ToolTipText='#T_LangTip#', DynamicVariables=1, Group='Body')
sec('MeterLang', Meter='String', MeterStyle='StyTxt', X=W - 33, Y='(#FootY#+8)', StringAlign='CenterCenter', FontSize=8,
    FontWeight=900, FontColor='#Accent#', Text='#T_LangName#', Group='Body')

ini = head + '\n' + '\n'.join(S)
w16(f'{base}/{SK}.ini', ini)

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
