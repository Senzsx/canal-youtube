from PIL import Image, ImageDraw, ImageFont
import os

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frames')
os.makedirs(out, exist_ok=True)
W,H = 1920,1080
BG = (11,28,45)
BG2 = (7,18,30)
RED = (217,58,43)
WHITE = (245,242,236)
MUTED = (160,180,195)
GREEN = (90,180,120)

def font(size, bold=False):
    names = ['arialbd.ttf','Arial Bold.ttf'] if bold else ['arial.ttf','Arial.ttf','segoeui.ttf']
    for name in names:
        p = os.path.join(r'C:\Windows\Fonts', name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def mono(size):
    for name in ['consola.ttf','consolab.ttf','cour.ttf']:
        p = os.path.join(r'C:\Windows\Fonts', name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return font(size)

def draw_bg(draw):
    for y in range(H):
        t = y/H
        r = int(BG2[0]*(1-t)+BG[0]*t)
        g = int(BG2[1]*(1-t)+BG[1]*t)
        b = int(BG2[2]*(1-t)+BG[2]*t)
        draw.line([(0,y),(W,y)], fill=(r,g,b))

def add_grain(img, accent=RED):
    d = ImageDraw.Draw(img)
    d.rectangle([0,0,W,6], fill=accent)
    d.rectangle([0,H-6,W,H], fill=accent)
    return img

def center_text(draw, y, text, f, fill):
    bbox = draw.textbbox((0,0), text, font=f)
    w = bbox[2]-bbox[0]
    draw.text(((W-w)/2, y), text, font=f, fill=fill)

def wrap_center(draw, y, text, f, fill, max_w=1500, line_h=1.3):
    words = text.split()
    lines=[]; cur=''
    for w in words:
        test = (cur+' '+w).strip()
        bbox = draw.textbbox((0,0), test, font=f)
        if bbox[2]-bbox[0] <= max_w or not cur:
            cur = test
        else:
            lines.append(cur); cur=w
    if cur: lines.append(cur)
    sizes = [draw.textbbox((0,0), l, font=f) for l in lines]
    heights = [(b[3]-b[1]) for b in sizes]
    lh = int(max(heights)*line_h) if heights else 60
    for i,l in enumerate(lines):
        center_text(draw, y + i*lh, l, f, fill)
    return y + len(lines)*lh

def scene_base(accent=RED):
    img = Image.new('RGB',(W,H),BG)
    draw = ImageDraw.Draw(img)
    draw_bg(draw)
    for x in range(0,W,120):
        draw.line([(x,0),(x,H)], fill=(20,40,60))
    for y in range(0,H,120):
        draw.line([(0,y),(W,y)], fill=(20,40,60))
    draw.rectangle([60,60,W-60,H-60], outline=(40,70,95), width=2)
    add_grain(img, accent)
    return img, ImageDraw.Draw(img)

def make_scene(name, kicker, title, lines, accent=RED, footer=None, badge=None):
    img, draw = scene_base(accent)
    fk = mono(30)
    ft = font(86, True)
    ff = mono(28)
    y = 200
    if kicker:
        center_text(draw, y, kicker.upper(), fk, accent)
        y += 80
    for part in title.split('\n'):
        center_text(draw, y, part, ft, WHITE)
        y += 100
    y += 20
    draw.rectangle([W//2-120, y, W//2+120, y+4], fill=accent)
    y += 55
    for line in lines:
        col = line.get('color', MUTED)
        f = font(line.get('size',44), line.get('bold',False))
        if line.get('mono'): f = mono(line.get('size',40))
        wrap_center(draw, y, line['text'], f, col)
        y += line.get('gap',72)
    if badge:
        bw,bh = 520,70
        bx,by = W//2-bw//2, H-235
        draw.rectangle([bx,by,bx+bw,by+bh], outline=accent, width=3)
        center_text(draw, by+18, badge, mono(32), accent)
    if footer:
        center_text(draw, H-130, footer, ff, (120,145,160))
    img.save(os.path.join(out, name))
    print('ok', name)

scenes = [
    ('s01.png','ALERTA TEMPRANA','MISILES NUCLEARES\nEN CAMINO', [
        {'text':'Es de madrugada. Estás solo frente a una pantalla.', 'size':46, 'gap':70},
        {'text':'Tienes minutos para decidir.', 'size':50, 'bold':True, 'color':WHITE, 'gap':80},
        {'text':'¿Qué harías?', 'size':64, 'bold':True, 'color':RED, 'gap':80},
    ], RED, 'Esto no es una película. Pasó en 1983.', None),
    ('s02.png','CONTEXTO','1983 · GUERRA FRÍA', [
        {'text':'Unión Soviética vs. Estados Unidos', 'size':50, 'color':WHITE, 'gap':80},
        {'text':'Desconfianza extrema. Cualquier error podía escalar en minutos.', 'size':42, 'gap':70},
    ], (80,150,220), 'Un momento real. No es ficción.', None),
    ('s03.png','EL LUGAR','SERPUKHOV-15', [
        {'text':'Búnker secreto de alerta temprana, cerca de Moscú', 'size':44, 'gap':80},
        {'text':'Stanislav Petrov', 'size':62, 'bold':True, 'color':WHITE, 'gap':70},
        {'text':'Teniente coronel · Defensa Aérea Soviética · oficial de turno', 'size':36, 'gap':60},
    ], (80,150,220), 'Su trabajo: vigilar las señales del sistema Oko', None),
    ('s04.png','EL SISTEMA','SISTEMA OKO', [
        {'text':'Satélites diseñados para detectar lanzamientos de misiles', 'size':44, 'gap':80},
        {'text':'SATÉLITE  ->  SEÑAL  ->  PANTALLA DE ALERTA', 'size':40, 'mono':True, 'color':WHITE, 'gap':80},
        {'text':'Esa noche, el sistema hizo lo que debía hacer: avisar.', 'size':40, 'gap':60},
    ], (80,150,220), 'La pregunta era otra: ¿el aviso era real?', None),
    ('s05.png','ALERTA','LANZAMIENTO DETECTADO', [
        {'text':'La computadora marcó un misil desde Estados Unidos.', 'size':46, 'color':WHITE, 'gap':90},
        {'text':'1  MISIL', 'size':96, 'bold':True, 'color':RED, 'gap':90},
        {'text':'El procedimiento exigía informar de inmediato.', 'size':40, 'gap':60},
    ], RED, 'Pero algo no encajaba.', 'ALARMA ACTIVA'),
    ('s06.png','ESCALADA','CINCO MISILES', [
        {'text':'1  ·  2  ·  3  ·  4  ·  5', 'size':92, 'bold':True, 'color':RED, 'gap':100},
        {'text':'¿Un ataque real con solo 5 misiles?', 'size':52, 'color':WHITE, 'bold':True, 'gap':80},
        {'text':'Lo lógico sería un ataque mucho más grande.', 'size':40, 'gap':60},
    ], RED, 'La presión subía. El reloj corría.', None),
    ('s07.png','LA DUDA','TRES RAZONES PARA DUDAR', [
        {'text':'¿Solo 5 misiles?  —  un primer ataque sería masivo', 'size':42, 'color':WHITE, 'gap':70},
        {'text':'Sistema nuevo  —  no era totalmente confiable', 'size':42, 'color':WHITE, 'gap':70},
        {'text':'Sin confirmación  —  los radares en tierra no veían nada', 'size':42, 'color':WHITE, 'gap':70},
    ], (255,190,80), 'Datos incompletos. Minutos para decidir.', None),
    ('s08.png','LA DECISIÓN','FALSA ALARMA', [
        {'text':'Petrov reportó: falsa alarma.', 'size':56, 'bold':True, 'color':WHITE, 'gap':90},
        {'text':'No era certeza. Era un juicio humano en medio del caos.', 'size':42, 'gap':80},
        {'text':'Pasaron los minutos. No cayó ningún misil.', 'size':44, 'color':GREEN, 'gap':60},
    ], GREEN, 'La alerta era falsa.', 'REPORTE ENVIADO'),
    ('s09.png','CAUSA PROBABLE','UN ERROR DE MÁQUINA', [
        {'text':'La luz del sol se reflejó en nubes altas (cristales de hielo)', 'size':40, 'color':WHITE, 'gap':65},
        {'text':'sobre las Grandes Llanuras de EE. UU.', 'size':40, 'color':WHITE, 'gap':65},
        {'text':'El satélite Kosmos-1382 lo interpretó como calor de misil.', 'size':40, 'color':WHITE, 'gap':80},
        {'text':'Alineación rara, cerca del equinoccio de otoño.', 'size':36, 'gap':60},
    ], (80,150,220), 'Fuente: APS News (2026) · Wikipedia: 1983 Soviet nuclear false alarm incident', None),
    ('s10.png','EPÍLOGO','ATREVERSE A DUDAR', [
        {'text':'Petrov no fue héroe público al día siguiente.', 'size':42, 'gap':70},
        {'text':'Su historia se conoció muchos años después.', 'size':42, 'gap':90},
        {'text':'A veces, la decisión más valiente no es hacer algo rápido.', 'size':42, 'color':WHITE, 'gap':70},
        {'text':'Es atreverse a dudar.', 'size':58, 'bold':True, 'color':RED, 'gap':60},
    ], RED, 'Stanislav Petrov · 26 de septiembre de 1983', None),
]

for s in scenes:
    make_scene(*s)
print('done', len(scenes))
