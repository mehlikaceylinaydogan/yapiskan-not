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
# Sade: grafit, lacivert, petrol, haki, kiremit (ayni sirayla eski ton adlarina denk gelir)
P['sade','acik']={
 'pembe':'f4f5f7 d5d9df dfe3e8 2b3038 12161c 3f4a5a 868e9a b42318 ffffff dde1e6',
 'sari':'edf1f6 d5d9df d4dce7 1f2d3d 0f1b2a 2f4a6d 7a8798 b42318 f9fbfd ccd6e3',
 'mavi':'e9f1f0 d5d9df cfe0de 1e3432 0e2220 2f6b66 6f8a87 b42318 f7fbfa c9dcda',
 'yesil':'efefe6 d5d9df dcdccb 33352a 1e2017 5f6440 87896f b42318 fbfbf7 d6d6c4',
 'lila':'f4ede8 d5d9df e5d8cf 3a2c25 231812 9a4f33 8f7a6e b42318 fcf9f7 e2d2c7'}
P['sade','koyu']={
 'pembe':'23262b 4a5059 363b43 d9dde3 f2f4f7 a9b3c1 7f8793 f97066 1b1d21 2f343b',
 'sari':'1e2430 4a5059 323c4d d5deea f0f4fa 8fb0dc 7b899d f97066 171c25 2e3747',
 'mavi':'1c2726 4a5059 2f403e d3e3e1 eff7f6 7cc0b8 74908c f97066 151e1d 2b3a38',
 'yesil':'24251e 4a5059 3b3c31 dcddcc f5f5ea b8bd8e 8a8c74 f97066 1c1d17 35362c',
 'lila':'29211d 4a5059 43352e e8dbd3 f9f1ec e3987d 9a857a f97066 201915 3e312a'}
def rgb(h): return ','.join(str(int(h[i:i+2],16)) for i in (0,2,4))
def pal(style,mode,tone):
    return dict(zip(KEYS,P[style,mode][tone].split()))
# Renk dugmeleri (secim noktalari)
DOTS={'pastel':['eca0be','f4d264','8cb6e4','8ec69e','b89ce0'],'sade':['5b6573','2f4a6d','2f6b66','6b7048','a45a3c']}
NAMES={'pastel':[('Pembe','Pink'),('Sarı','Yellow'),('Mavi','Blue'),('Yeşil','Green'),('Lila','Lilac')],
       'sade':[('Grafit','Graphite'),('Lacivert','Navy'),('Petrol','Teal'),('Haki','Olive'),('Kiremit','Terracotta')]}

STYLES=['pastel','sade']
MODES=['acik','koyu']
# Tasarima gore yazi tipi, kalinlik ve susler (Rainmeter degiskenleri)
STYLE_VARS={
 'pastel':dict(FontHead='Cormorant Garamond',HeadStyle='Italic',HeadSize='19',FontBody='Nunito',W7='700',W8='800',W9='900',
               FoldA='255',TapeA='200',FrameA='0',LangR='10',BtnR='12',BoxR='14',Cut='22',Dash='3,3',TitleX='46',IconHide='0',SwR='6'),
 'sade':dict(FontHead='Inter',HeadStyle='Normal',HeadSize='14',FontBody='Inter',W7='500',W8='600',W9='600',
             FoldA='0',TapeA='0',FrameA='255',LangR='5',BtnR='5',BoxR='6',Cut='0',Dash='1,0',TitleX='18',IconHide='1',SwR='2'),
}
def tema_vars(style,mode,tone):
    v=dict(Theme=tone,Style=style,Mode=mode,ImgSfx='' if tone=='pembe' else '-'+tone)
    v.update(STYLE_VARS[style])
    v.update({k:rgb(x) for k,x in pal(style,mode,tone).items()})
    for i,c in enumerate(DOTS[style],1): v[f'Dot{i}']=rgb(c)
    v['ShA']='70' if mode=='koyu' else '14'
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
