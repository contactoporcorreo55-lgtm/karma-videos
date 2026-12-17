# Ayudantes compartidos para los planes de planos de Ils l'ont cherché (extraídos del video McDonald's y ampliados en Dacia).
import os, sys, math
from kit_fr import *
import mg

# ---------- objetos ilustrados para los planos "héroe"
def moneybag(x, y, s=1, sym='€'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-110 Q0,-90 30,-110 L18,-80 Q70,-40 70,20 Q70,80 0,80 Q-70,80 -70,20 Q-70,-40 -18,-80Z" fill="#d9a63a" stroke="#8a6410" stroke-width="5"/>'
            f'<path d="M-24,-82 Q0,-70 24,-82" stroke="#8a6410" stroke-width="7" fill="none"/>' + f'<text y="45" text-anchor="middle" font-family="League Gothic" font-size="92" fill="#6a4a08">{sym}</text></g>')
def fries(x, y, s=1):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += ''.join(f'<rect x="{-60 + i * 16}" y="{-120 - (i % 3) * 18}" width="13" height="110" rx="4" fill="#ffd24d" stroke="#d9a200" stroke-width="2"/>' for i in range(8))
    o += '<path d="M-75,-40 L75,-40 L58,90 L-58,90Z" fill="#ff3d7f"/><path d="M-75,-40 L75,-40 L70,-10 L-70,-10Z" fill="#e02a6a"/></g>'
    return o
def building_icon(x, y, s=1, col='#0c1440'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M-110,90 H110 M-90,90 V-20 M-45,90 V-20 M0,90 V-20 M45,90 V-20 M90,90 V-20 M-110,-20 H110 L0,-100Z"/></g>'
def scale_icon(x, y, s=1, col='#0c1440'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M0,-100 V90 M-70,90 H70 M-110,-60 H110"/><path d="M-110,-60 L-150,20 H-70Z M110,-60 L70,20 H150Z"/></g>'

def hero(obj, title='', sub='', col=LIMON, ttl_col='#ffffff', extra=()):
    # objeto ilustrado bajo un reflector, con rayos que giran, brillo y título con glow (estilo del gancho de referencia)
    def f(t0, t1):
        sh = Shot(t0, t1, bgplate('stage'), [Rays(960, 600, col, .1, world=True), Hero(obj, .15)], cam=(1.0, 1.06, (.5, .52), (.5, .5)), name='hero'); sh.kind = 'stage_cards'; sh.nosplit = t1 - t0 < 6
        if title: sh.screen.append(KText(title, 150, 120, ttl_col, .1, .09, glow=8, hl=(len(title.split(' ')) - 1,), hlcol=col))
        if sub: sh.screen.append(KText(sub, 960, 54, '#f4f1ff', .7, .05, font='sgb', shadow=6))
        for e in extra: sh.screen.append(e() if callable(e) and not hasattr(e, 'draw') else e)
        return sh
    return f
def bignum(num, sub, icon='', col=LIMON, frm=0.0, scrib=False, leak=None, extra=()):
    # cifra gigante con glow sobre negro texturizado, subrayado que crece, ícono con rayos abajo a la derecha
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex('noir'), [], cam=(1.0, 1.07, (.5, .5), (.5, .5)), name='bignum'); sh.kind = 'datacard'
        lays = []
        if icon: lays += [Rays(1620, 830, col, .5, n=14, r0=40, r1=300, alpha=.35, world=True), Hero(icon, .55)]
        sh.layers += lays
        big = 300 if len(num) <= 7 else 220
        sh.screen += [LightLeak(0, 1.0, leak or col, .45), Counter(num, 960, 470, big, col, .15, .9, frm=frm, glow=12),
                      DrawLine([(660, 640), (1260, 640)], col, 1.0, .4, 8), KText(sub, 710, 44, '#f4f1ff', 1.1, .05, font='sgb', shadow=6)]
        if scrib: sh.screen.append(Scribble(960, 470, 430, 190, FRAMB, 1.4, .55))
        for e in extra: sh.screen.append(e() if callable(e) and not hasattr(e, 'draw') else e)
        return sh
    return f
def stamp_paper(title, icon_svg, stamp, sub='', col=FRAMB):
    # papel crema + ícono + sello de goma que cae con sacudida
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex('papel'), [Hero(icon_svg, .3)], cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='stamp'); sh.kind = 'paper'
        sh.screen += [KText(title, 190, 130, '#0c1440', .05, .08, shadow=0, hl=(len(title.split(' ')) - 1,), hlcol=FRAMB)]
        if sub: sh.screen.append(KText(sub, 330, 60, '#ff3d7f', .4, .05, font='serif', shadow=0))
        sh.screen += [Stamp(stamp, 1240, 760, col, .9), Shake(.95, .25, 12)]
        return sh
    return f
def seqgrid(title, items, col=AZUL):
    # cuadrícula synthwave + íconos que aparecen en secuencia con ráfaga ("PRIMERO… LUEGO… LUEGO…")
    def f(t0, t1):
        n = len(items); dur = t1 - t0; step = min(1.2, max(.5, (dur - 1) / n))
        lays = []
        scr = [KText(title, 120, 96, '#ffffff', .05, .12, glow=6)]
        for i, (svg, lab) in enumerate(items):
            x = 960 + (i - (n - 1) / 2) * (1500 / max(n, 1)); ti = .4 + i * step
            lays.append(Hero(svg(x) if callable(svg) else svg.replace('XX', str(x)), ti))
            scr += [Burst(x, 470, LIMON, ti + .05, 150), KText(lab, 640, 50, LIMON, ti + .15, .04, font='sgb', x=x, shadow=6)]
        sh = Shot(t0, t1, bgplate('grid'), [Rays(960, 470, col, 0, alpha=.15, world=True)] + lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='seq'); sh.kind = 'board'; sh.cuts = []; sh.nosplit = True
        sh.screen += scr
        return sh
    return f

REAL = {}   # num -> dict para la lista de material
def RM(num, fname, desc, buscar, ref, prio='imprescindible', ov=lambda: [], encima='', extra=''):
    REAL[num] = dict(num=num, fname=fname, desc=desc, buscar=buscar, ref=ref, prio=prio, encima=encima, extra=extra)
    def f(t0, t1):
        sh = real_slot(t0, t1, num, fname, desc, overlay=ov()); sh.kind = 'real_slot'; sh.ov_desc = encima; return sh
    return f

# ---------- piezas reutilizables
def T(txt, y=540, size=200, col='#ffffff', t_in=.1, anim='stamp', glow=0):
    # texto cinético palabra por palabra (motion graphics) sobre las tomas del editor
    import re as _r; txt = _r.sub(r'(\d) (\d)', '\\1\u00a0\\2', txt)
    n = len(txt.split(' '))
    return KText(txt, y, size, col, t_in, .08, glow=glow, shadow=14, hl=((n - 1,) if (n > 1 and col == '#ffffff') else ()), style='pop' if n == 1 else 'up')
def add(f, *layers):
    # agrega capas de motion graphics (en pantalla) a una fábrica de plano
    def g(t0, t1):
        sh = f(t0, t1)
        for l in layers: sh.screen.append(l() if callable(l) and not hasattr(l, 'draw') else l)
        return sh
    return g
def ST(txt, x, y, bg=LIMON, col='#04050d', t_in=.5, rot=-6, size=54): return ov_sticker(txt, x, y, bg=bg, col=col, t_in=t_in, rot=rot, size=size)
def IC(kind, x, y, t_in=.4, size=190): return ov_icon(kind, x, y, t_in, size)
def LW(t, s): return ov_lower(t, s)
def btn(kind, t_in=.3): return btn_layer(kind, t_in)
def svgtxt(x, y, txt, size=60, col='#f4f1ff', font='Sora', weight=800, anchor='middle', ls=0):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{col}" letter-spacing="{ls}">{txt}</text>'
def LG(x, y, txt, size=200, col='#f4f1ff'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="League Gothic" font-size="{size}" fill="{col}">{txt}</text>'
def chip(x, y, txt, col='#4f7dff', size=44):
    w = len(txt) * size * .62 + 60
    return f'<g><rect x="{x-w/2}" y="{y-size*1.1}" width="{w}" height="{size*1.6}" rx="{size*.4}" fill="#070a1c" stroke="{col}" stroke-width="4" filter="url(#glow2)"/>' + svgtxt(x, y + size * .1, txt, size, '#f4f1ff') + '</g>'
def wb(bg, title='', kicker='', texts=(), stickers=(), slots=(), flash=False):
    return lambda t0, t1: board(t0, t1, bg=bg, title=title, kicker=kicker, texts=texts, stickers=stickers, slots=slots, flash=flash)
def sc(bg, actors=(), svg=(), hud=None, flash=False, blur=0):
    return lambda t0, t1: scene(t0, t1, bg, actors=actors, svg=svg, hud=hud, flash=flash, blur=blur)
def cu(expr='focus', neural=False, hud=None, svg=(), bg='resto', shirt=BLEU):
    return lambda t0, t1: closeup(t0, t1, bg=bg, expr=expr, shirt=shirt, neural=neural, hud=hud, svg=svg)
def cards(l, r, title='', kicker='', mascot=None, flash=False, extra=()):
    def f(t0, t1):
        sh = stage_cards(t0, t1, l, r, title=title, kicker=kicker, mascot=mascot, flash=flash)
        for e in extra: sh.screen.append(e)
        return sh
    return f
def mascot_stage(title='', kicker='', expr='smug', svg=(), screen=(), flash=False):
    def f(t0, t1):
        lays = [Fn(mascot_fn(expr))]
        mgl = []
        if title: mgl.append(KText(title, 205, 170, '#ffffff', .05, .1, glow=6, style='pop', hl=((len(title.split(' ')) - 1,) if len(title.split(' ')) > 1 else ())))
        if kicker: mgl.append(KText(kicker, 372, 32, '#aabeff', .45, .05, font='sgb', shadow=6))
        for s, ti, an in svg: lays.append(L(s, ti, an))
        sh = Shot(t0, t1, bgplate('stage'), lays, cam=(1.0, 1.07, (.5, .5), (.5, .47)), flash=flash, name='stage'); sh.kind = 'stage_cards'; sh.nosplit = True
        sh.screen += mgl + [Sweep(.25, .8)]
        for e in screen: sh.screen.append(e() if callable(e) else e)
        return sh
    return f
def dc(kicker, big, label, source, col=FRAMB, flash=False): return lambda t0, t1: datacard(t0, t1, kicker, big, label, source, bigcol=col, flash=flash)
def nn(icon, l1, l2, col2=FRAMB): return lambda t0, t1: neon(t0, t1, icon, l1, l2, col2=col2)
def ttl(txt, bg='street', flash=True): return lambda t0, t1: title_card(t0, t1, txt, bg=bg, flash=flash)
def cycle(labels, center='LE CERCLE'):
    def f(t0, t1):
        n = len(labels); lays = []
        lays.append(L('<circle cx="960" cy="560" r="330" fill="none" stroke="#4f7dff" stroke-width="6" stroke-dasharray="14 18" filter="url(#glow2)"/>', 0, 'fade'))
        lays.append(L(LG(960, 600, center, 120, '#ffffff'), .1, 'stamp'))
        dur = t1 - t0
        for i, (txt, col) in enumerate(labels):
            a = -math.pi / 2 + 2 * math.pi * i / n; x = 960 + 330 * math.cos(a); y = 560 + 330 * math.sin(a)
            lays.append(L(chip(x, y + 12, txt, col, 38), .3 + i * min(.9, dur / (n + 1)), 'pop'))
        sh = Shot(t0, t1, plate_tex('noir'), lays, cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='cycle'); sh.kind = 'board'; sh.cuts = []
        return sh
    return f
def walk(bg, x0, x1, y=900, s=1.3, shirt=BLEU, face='neutral', extra='', hud=None, svg=(), others=()):
    return sc(bg, actors=[Walker(x0, x1, y, s, shirt, 0, None, face=face, extra=extra)] + list(others), svg=svg, hud=hud)
def stand(bg, x=960, s=1.4, shirt=BLEU, face='neutral', arm='down', extra='', hud=None, svg=(), others=(), flip=False):
    return sc(bg, actors=[Stander(x, 960 if s >= 1.4 else 900, s, shirt, face=face, arm=arm, extra=extra, flip=flip)] + list(others), svg=svg, hud=hud)

