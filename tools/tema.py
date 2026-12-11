import re
# Yapiskan Not paletleri (tasarim x mod x renk): (stil, mod, ton) -> degiskenler. Hem web hem Rainmeter bundan uretilir.
KEYS=['Note','Tape','Line','Ink','HeadInk','Accent','Mute','Red','Soft','Fold']
TONES=['pembe','sari','mavi','yesil','lila']
P={}
P['pastel','acik']={
 'pembe':'ffe8f0 fae6aa f4cddd 5a2a3e 3a1027 b9557f a07186 c2185b fff6fa f6c8da',
 'sari':'fff3ba f7c6d9 eedc94 54421c 3c2c0a b0841e 96825a c84830 fffae2 f0da84',
 'mavi':'deecfc fae6aa c4d8f0 283a58 162642 4a78b2 7084a0 c83e52 f1f7ff bed6f4',
 'yesil':'e0f4e4 e0d0f4 c4e2cc 2c4834 183020 4a8c60 709078 c44848 f3fbf5 c0e2ca',
 'lila':'eee4fc c8e8d0 dacef0 46305c 2e1a44 805cb4 8876a0 c4286e f9f5ff d6c6f4'}
P['pastel','koyu']={
 'pembe':'3a2431 8c7a52 5a3a4a f5dce7 fff0f6 f29bc0 bf91a6 ff7fae 2c1b25 5e3b4c',
 'sari':'3a321c 8a5e70 5a4c28 f4e8c2 fff8e0 ecc55c b8a476 ff8a6a 2c2614 5e5028',
 'mavi':'1e2b3f 8c7a52 34475f dbe7f7 f0f6ff 8eb7ec 8a9bb5 ff7f92 162030 354c6a',
 'yesil':'1f3229 6e5f8a 365243 d8efdf eefaf2 86cc9c 88a492 ff8a8a 172820 36573f',
 'lila':'2d2440 5f8068 4a3b62 e7dcfa f7f2ff b99aec 9d8fb6 ff7fb8 221b33 4c3c6a'}
# Sade (Grafit): antrasit zemin, tek canli vurgu rengi. Ton adlari ayni kalir: pembe=limon, sari=kehribar, mavi=turkuaz, yesil=nane, lila=mor
P['sade','acik']={
 'pembe':'ffffff e2e2dd e2e2dd 1d1f23 121316 4d6b00 74777e d6382b ebebe7 e2e2dd',
 'sari':'ffffff e2e2dd e2e2dd 1d1f23 121316 8f6200 74777e d6382b ebebe7 e2e2dd',
 'mavi':'ffffff e2e2dd e2e2dd 1d1f23 121316 00709a 74777e d6382b ebebe7 e2e2dd',
 'yesil':'ffffff e2e2dd e2e2dd 1d1f23 121316 0d7a4a 74777e d6382b ebebe7 e2e2dd',
 'lila':'ffffff e2e2dd e2e2dd 1d1f23 121316 6a4fc9 74777e d6382b ebebe7 e2e2dd'}
P['sade','koyu']={
 'pembe':'1c1e22 2b2e34 2b2e34 e7e6e1 f4f3ee c6ef4e 7d8189 ff6b5e 23262b 2b2e34',
 'sari':'1c1e22 2b2e34 2b2e34 e7e6e1 f4f3ee f5b83d 7d8189 ff6b5e 23262b 2b2e34',
 'mavi':'1c1e22 2b2e34 2b2e34 e7e6e1 f4f3ee 5ec8f2 7d8189 ff6b5e 23262b 2b2e34',
 'yesil':'1c1e22 2b2e34 2b2e34 e7e6e1 f4f3ee 5ee0a0 7d8189 ff6b5e 23262b 2b2e34',
 'lila':'1c1e22 2b2e34 2b2e34 e7e6e1 f4f3ee b49cff 7d8189 ff6b5e 23262b 2b2e34'}
FILL={'pembe':'c6ef4e', 'sari':'f5b83d', 'mavi':'5ec8f2', 'yesil':'5ee0a0', 'lila':'b49cff'}
GRAFIT={'acik':dict(HeadBg='18191c',HeadFg='f4f3ee',HeadLine='18191c'),'koyu':dict(HeadBg='141518',HeadFg='f4f3ee',HeadLine='2b2e34')}
def rgb(h): return ','.join(str(int(h[i:i+2],16)) for i in (0,2,4))
def pal(style,mode,tone):
    return dict(zip(KEYS,P[style,mode][tone].split()))
# Renk dugmeleri (secim noktalari)
DOTS={'pastel':['eca0be','f4d264','8cb6e4','8ec69e','b89ce0'],'sade':['c6ef4e','f5b83d','5ec8f2','5ee0a0','b49cff']}
NAMES={'pastel':[('Pembe','Pink'),('Sarı','Yellow'),('Mavi','Blue'),('Yeşil','Green'),('Lila','Lilac')],
       'sade':[('Limon','Lime'),('Kehribar','Amber'),('Turkuaz','Cyan'),('Nane','Mint'),('Mor','Violet')]}

STYLES=['pastel','sade']
MODES=['acik','koyu']
# Tasarima gore yazi tipi, kalinlik ve susler (Rainmeter degiskenleri)
STYLE_VARS={
 'pastel':dict(FontHead='Cormorant Garamond',HeadStyle='Italic',HeadSize='19',FontBody='Nunito',W7='700',W8='800',W9='900',
               FoldA='255',TapeA='200',FrameA='0',LangR='10',BtnR='12',BoxR='14',Cut='22',Dash='3,3',TitleX='46',IconHide='0',SwR='6',
               FontMono='Nunito',Case='None',PathA='255',RectA='0',HeadA='0'),
 'sade':dict(FontHead='Space Grotesk',HeadStyle='Normal',HeadSize='14',FontBody='Space Grotesk',FontMono='JetBrains Mono',Case='Upper',W7='500',W8='600',W9='600',
             FoldA='0',TapeA='0',FrameA='0',LangR='5',BtnR='6',BoxR='6',Cut='0',Dash='1,0',TitleX='50',IconHide='0',SwR='5',PathA='0',RectA='255',HeadA='255'),
}
# Kose ve dugme sekilleri her tasarimda ayni (Pastel'deki gibi yuvarlak); Sade yalnizca renk ve yaziyi degistirir
for _k in [k for k in STYLE_VARS['pastel'] if re.fullmatch(r'[A-Z][A-Za-z]*R2?', k) and k in STYLE_VARS['sade']]:
    STYLE_VARS['sade'][_k] = STYLE_VARS['pastel'][_k]
def tema_vars(style,mode,tone):
    v=dict(Theme=tone,Style=style,Mode=mode,ImgSfx='' if tone=='pembe' else '-'+tone)
    v.update(STYLE_VARS[style])
    pl=pal(style,mode,tone)
    v.update({k:rgb(x) for k,x in pl.items()})
    if style=='sade':
        g=GRAFIT[mode]
        ex=dict(HeadBg=g['HeadBg'],HeadFg=g['HeadFg'],HeadLine=g['HeadLine'],HeadMute='8a8e96',BtnFill=g['HeadBg'],BtnHover='26292e',BtnStroke='3a3d44',BtnInk=g['HeadFg'],Fill=FILL[tone],OnAcc='141518')
        v['ImgSfx']=f'-sade-{mode}-{tone}'
    else:
        ex=dict(HeadBg=pl['Note'],HeadFg=pl['HeadInk'],HeadLine=pl['Line'],HeadMute=pl['Mute'],BtnFill=pl['Soft'],BtnHover=pl['Fold'],BtnStroke=pl['Line'],BtnInk=pl['Accent'],Fill=pl['Accent'],OnAcc=pl['Soft'])
    v.update({k:rgb(x) for k,x in ex.items()})
    for i,c in enumerate(DOTS[style],1): v[f'Dot{i}']=rgb(c)
    v['ShCol']=v['Accent'] if style=='pastel' else '0,0,0'
    v['ShA']=('70' if mode=='koyu' else '14') if style=='pastel' else ('110' if mode=='koyu' else '26')
    v['ShA2']='90' if mode=='koyu' else '18'
    return v
def lua_table():
    out=['PALETTES = {']
    for s in STYLES:
        for m in MODES:
            for t in TONES:
                v=tema_vars(s,m,t)
                out.append(f"  ['{s}/{m}/{t}'] = {{"+', '.join(f"{k}='{x}'" for k,x in v.items())+'},')
    out.append('}')
    return '\n'.join(out)
