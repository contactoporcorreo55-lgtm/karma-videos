# Fábricas comunes de planos (extraídas del video de Crumbl) para Se Lo Buscaron.
from piezas_crumbl import *
import mg
import dinamica as DN

# ------------------------------------------------------------------ fábricas cortas
def E(bg, actors=(), props=(), screen=(), cam=None, name='', over=()):
    return lambda a, b: escena(a, b, bg, actors, over=over, screen=screen, cam=cam, name=name, props=props)

def I(items=(), extra=(), screen=(), cam=None, name='', rays=True, head=''):
    def f(a, b):
        it = list(items)
        if head: it.insert(0, (head_txt(head), .05, 'focus'))
        sh = inserto(a, b, it, screen=screen, name=name, **({'cam': cam} if cam else {}))
        sh.layers += list(extra)
        if rays: sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.16, col=(255, 200, 225), r=1200))
        return sh
    return f

def G(items=(), extra=(), name='cuadricula', head=''):
    def f(a, b):
        it = list(items)
        if head: it.insert(0, (marker(head, 960, 140, 84), .05, 'wipe'))
        return grid_shot(a, b, it, extra, name=name)
    return f

def PP(bg, keys=(), screen=(), name='', **kw):
    kw = {k: v for k, v in kw.items() if k in ('top', 'style', 'hair', 'hair_col')}
    return lambda a, b: primer_plano(a, b, bg, keys=keys, screen=screen, name=name, **kw)

def PAPER(lines=(), items=(), pol=(), name='papel'):
    return lambda a, b: paper_shot(a, b, serif_lines=lines, items=items, polaroids=pol, name=name)

def PN(*a, **k): return lambda t0, t1: panel_number(t0, t1, *a, **k)
def PI(*a, **k): return lambda t0, t1: panel_icon(t0, t1, *a, **k)
def PB(*a, **k): return lambda t0, t1: panel_bars(t0, t1, *a, **k)
def PQ(*a, **k): return lambda t0, t1: panel_quote(t0, t1, *a, **k)
def PC(*a, **k): return lambda t0, t1: panel_compare(t0, t1, *a, **k)
def PF(*a, **k): return lambda t0, t1: panel_fall(t0, t1, *a, **k)
def US(*a, **k): return lambda t0, t1: panel_us(t0, t1, *a, **k)
def MX(*a, **k): return lambda t0, t1: panel_mx(t0, t1, *a, **k)
def LD(*a, **k): return lambda t0, t1: lupe_dark(t0, t1, *a, **k)
def LY(*a, **k): return lambda t0, t1: lupe_day(t0, t1, *a, **k)

def bigcheck(x, y, r=110): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#2ca58d"/><path d="M{x-r*.45},{y} L{x-r*.1},{y+r*.36} L{x+r*.5},{y-r*.36}" stroke="#fff" stroke-width="{r*.24}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def xmark(x, y, r=60): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#d61f7f"/><path d="M{x-r*.42},{y-r*.42} L{x+r*.42},{y+r*.42} M{x+r*.42},{y-r*.42} L{x-r*.42},{y+r*.42}" stroke="#fff" stroke-width="{r*.22}" stroke-linecap="round"/></g>'
def qmark_big(x, y, s=1, col='#a646ff'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{int(260*s)}" fill="{col}">?</text>'
def sale_sign(x, y, txt='SE VENDE'): return f'<g transform="rotate(-6 {x} {y})"><rect x="{x-100}" y="{y-36}" width="200" height="72" rx="6" fill="#ffffff" stroke="#d61f7f" stroke-width="5"/><text x="{x}" y="{y+16}" text-anchor="middle" font-family="SLB Display" font-size="42" fill="#d61f7f">{txt}</text></g>'
def tag_price(x, y, txt, rot=-8, col='#ff2d95'):
    w = len(txt) * 44 + 80
    return f'<g transform="rotate({rot} {x} {y})"><path d="M{x-w/2},{y-60} H{x+w/2} V{y+60} H{x-w/2} L{x-w/2-50},{y}Z" fill="{col}"/><circle cx="{x-w/2-14}" cy="{y}" r="12" fill="#fff"/><text x="{x+10}" y="{y+28}" text-anchor="middle" font-family="SLB Display" font-size="84" fill="#fff">{txt}</text></g>'
def gear(x, y, r=120, col='#7b4dff'):
    teeth = ''.join(f'<rect x="{-22}" y="{-r-30}" width="44" height="50" rx="8" fill="{col}" transform="rotate({k*30})"/>' for k in range(12))
    return f'<g transform="translate({x},{y})">{teeth}<circle r="{r}" fill="{col}"/><circle r="{r*.4}" fill="#f5eeff"/></g>'
def thermo(x, y, s=1, lvl=.2):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-320" width="80" height="360" rx="40" fill="#ffffff" stroke="#1e1a2e" stroke-width="8"/>'
            f'<circle cy="60" r="70" fill="#5aa9e6" stroke="#1e1a2e" stroke-width="8"/><rect x="-20" y="{40-300*lvl}" width="40" height="{300*lvl+20}" fill="#5aa9e6"/>'
            + ''.join(f'<path d="M40,{-260+i*60} h30" stroke="#1e1a2e" stroke-width="6"/>' for i in range(5)) + '</g>')
def dice(x, y, s=1, rot=0):
    pips = ((-40, -40), (40, 40), (0, 0), (40, -40), (-40, 40))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-90" width="180" height="180" rx="30" fill="#ffffff" stroke="#1e1a2e" stroke-width="8"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="16" fill="#d61f7f"/>' for a, b in pips) + '</g>'
def chair(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-380" width="220" height="230" rx="40" fill="#1e1a2e"/><rect x="-130" y="-160" width="260" height="60" rx="20" fill="#2a2440"/>'
            '<path d="M0,-100 V-20 M-90,10 L0,-20 L90,10" stroke="#5b5f6e" stroke-width="14" fill="none"/><circle cx="-90" cy="20" r="14" fill="#5b5f6e"/><circle cx="90" cy="20" r="14" fill="#5b5f6e"/></g>')
def soda_machine(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-460" width="400" height="460" rx="24" fill="#e9ecf2" stroke="#9aa1ad" stroke-width="8"/>'
            f'<rect x="-170" y="-430" width="340" height="120" rx="12" fill="{ROSA}"/><text x="0" y="-352" text-anchor="middle" font-family="SLB Display" font-size="48" fill="#fff">SODAS</text>'
            + ''.join(f'<rect x="{-150+i*80}" y="-290" width="50" height="90" rx="10" fill="{c}"/><path d="M{-125+i*80},-200 V-160" stroke="#5b5f6e" stroke-width="10"/>' for i, c in enumerate(('#7a3b2e', '#ff7a3d', '#2ce5c3', '#7b4dff')))
            + '<rect x="-170" y="-120" width="340" height="80" rx="10" fill="#c9ced8"/></g>')
def flour(x, y, s=1, txt='INGREDIENTES'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130,-200 Q-150,0 -120,120 H120 Q150,0 130,-200 Q0,-240 -130,-200Z" fill="#f2ead8" stroke="#c9b48a" stroke-width="7"/>'
            f'<rect x="-100" y="-60" width="200" height="90" rx="10" fill="{ROSA}"/><text x="0" y="0" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#fff">{txt}</text></g>')
def truck(x, y, s=1, label='PROVEEDORA'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-300" y="-260" width="420" height="230" rx="12" fill="#ffffff" stroke="#c9b8c0" stroke-width="6"/>'
            f'<text x="-90" y="-130" text-anchor="middle" font-family="SLB Display" font-size="52" fill="{ROSA_D}">{label}</text>'
            '<path d="M120,-200 H220 L290,-120 V-30 H120Z" fill="#7b4dff"/><rect x="150" y="-185" width="70" height="60" fill="#cfe8f6"/>'
            '<circle cx="-180" cy="-20" r="46" fill="#25222e"/><circle cx="-180" cy="-20" r="18" fill="#bdbac8"/><circle cx="200" cy="-20" r="46" fill="#25222e"/><circle cx="200" cy="-20" r="18" fill="#bdbac8"/></g>')
def bubble(x, y, txt, w=None, col='#ffffff', fg='#1e1a2e', size=40):
    w = w or len(txt) * size * .58 + 60
    return f'<g><rect x="{x-w/2}" y="{y-50}" width="{w}" height="100" rx="30" fill="{col}" stroke="#1e1a2e" stroke-width="5"/><path d="M{x-30},{y+48} L{x-50},{y+90} L{x+5},{y+48}" fill="{col}" stroke="#1e1a2e" stroke-width="5"/><text x="{x}" y="{y+14}" text-anchor="middle" font-family="SLB UI" font-size="{size}" fill="{fg}">{txt}</text></g>'
def post_card(x, y, txt1, txt2='', who='Usuario', w=640, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2+8}" y="-112" width="{w}" height="230" rx="20" fill="#000" opacity=".12"/><rect x="{-w/2}" y="-120" width="{w}" height="230" rx="20" fill="#ffffff"/>'
            f'<circle cx="{-w/2+60}" cy="-60" r="30" fill="#1e1a2e"/><text x="{-w/2+110}" y="-50" font-family="SLB UI" font-size="28" fill="#1e1a2e">{who}</text>'
            f'<text x="{-w/2+40}" y="20" font-family="SLB UI Semi" font-size="34" fill="#1e1a2e">{txt1}</text><text x="{-w/2+40}" y="70" font-family="SLB UI Semi" font-size="34" fill="#1e1a2e">{txt2}</text></g>')
def bank_app(amount='-$1,000', label='CARGO AUTOMÁTICO'):
    return (f'<rect x="-136" y="-282" width="272" height="70" fill="#1e1238"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">MI BANCO</text>'
            f'<text x="0" y="-120" text-anchor="middle" font-family="SLB UI Semi" font-size="22" fill="#6b6680">{label}</text>'
            f'<text x="0" y="-40" text-anchor="middle" font-family="SLB Display" font-size="68" fill="#d61f7f">{amount}</text>'
            + ''.join(f'<rect x="-110" y="{20+i*60}" width="220" height="44" rx="10" fill="#f1ecfb"/>' for i in range(3)))
def app_order():
    return ('<rect x="-136" y="-282" width="272" height="70" fill="#e8649c"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">TU PEDIDO</text>'
            + cookie(-60, -140, .32) + cookie(60, -140, .32, 'rosa') +
            '<text x="-116" y="-20" font-family="SLB UI Semi" font-size="22" fill="#1e1a2e">Galletas</text><text x="116" y="-20" text-anchor="end" font-family="SLB UI" font-size="22" fill="#1e1a2e">$ $ $</text>'
            '<rect x="-126" y="10" width="252" height="50" rx="8" fill="#ffe066"/><text x="-116" y="44" font-family="SLB UI Semi" font-size="21" fill="#1e1a2e">Cargo de servicio</text><text x="116" y="44" text-anchor="end" font-family="SLB UI" font-size="22" fill="#d61f7f">~3 %</text>'
            '<rect x="-116" y="170" width="232" height="56" rx="28" fill="#2ce5c3"/><text x="0" y="207" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#0b2a26">PAGAR</text>')
def posts_grid():
    o = ''
    for r in range(4):
        for c in range(5):
            x, y = 520 + c * 180, 300 + r * 170
            soda = (r, c) == (2, 3)
            o += f'<rect x="{x-80}" y="{y-75}" width="160" height="150" rx="12" fill="{"#ffe066" if soda else "#ffffff"}" stroke="#e2cfd8" stroke-width="4"/>'
            o += soda_cup(x, y + 40, .28) if soda else cookie(x, y, .45, ('choco', 'rosa', 'oscura', 'blanca')[(r + c) % 4])
    return o
def cake(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-180" width="400" height="180" rx="20" fill="{ROSA}"/><rect x="-170" y="-300" width="340" height="130" rx="20" fill="#ffd3e4"/>'
            '<path d="M-170,-250 Q-120,-210 -80,-250 Q-40,-210 0,-250 Q40,-210 80,-250 Q120,-210 170,-250" stroke="#ffffff" stroke-width="16" fill="none"/>'
            '<rect x="-8" y="-380" width="16" height="80" fill="#ffe066"/><path d="M0,-400 q14,-20 0,-40 q-14,20 0,40" fill="#ff7a3d"/><rect x="-240" y="-10" width="480" height="24" rx="10" fill="#e9ecf2"/></g>')
def line_ppl(x0, n, y=975, s=1.75, walk=False, t0=0.0):
    acts = []
    for i in range(n):
        kw = FAN[i % len(FAN)]
        if walk: acts.append(Actor(x0 + i * 190 + 700, y, s, walk=(x0 + i * 190 + 700, x0 + i * 190, t0 + i * .1, t0 + 1.6 + i * .1), keys=((0, dict(expr='happy', arm_r='hold' if i % 2 else 'down')),), view='left', **kw))
        else: acts.append(P(x0 + i * 190, s, y, view='left', keys=((0, dict(expr=('happy', 'neutral', 'happy', 'smug')[i % 4], arm_r=('hold', 'down', 'front', 'down')[i % 4])),), **kw))
    return acts

def endcard_dark(a, b):
    sh = panel_shot(a, b, [(f'<text x="960" y="250" text-anchor="middle" font-family="SLB Display" font-size="170" fill="#f5eeff" letter-spacing="4">SE LO BUSCARON</text>', .1, 'focus'),
                           (lupe(960, 600, .95, 'smug', ang=-12), .3, 'popbob')], name='cierre')
    sh.layers.insert(0, mg.Rays(960, 600, t_in=.05, amt=.3, r=1100)); sh.screen.append(btn_layer('sub', 1.0)); return sh

def bills(sh, n=8):
    sh.layers.insert(1, Falling(n, 140, 560, 1100, t_in=0, seed=3)); sh.layers.insert(1, Falling(n, 1360, 1780, 1100, t_in=0, seed=8)); return sh

def with_btn(fn, kind='sub', t=.5):
    def f(a, b):
        sh = fn(a, b); sh.screen.append(btn_layer(kind, t)); return sh
    return f


# ------------------------------------------------------------------ reencuadres suaves
import dinamica as _DN
PUNCH_INS = [(1.04, 1.08, (.5, .52), (.5, .5)), (1.08, 1.05, (.48, .5), (.52, .5)), (1.06, 1.1, (.5, .5), (.5, .53)), (1.03, 1.08, (.52, .5), (.49, .51))]
PUNCH_ESC = [(1.12, 1.17, (.44, .55), (.46, .55)), (1.18, 1.14, (.58, .52), (.56, .53)), (1.08, 1.12, (.5, .5), (.5, .52)),
             (1.2, 1.24, (.5, .58), (.5, .57)), (1.15, 1.1, (.4, .53), (.42, .53)), (1.18, 1.22, (.6, .5), (.58, .51))]
def split(shots, maxd=2.9, target=2.15, hook=120.0, hook_target=1.5, hook_maxd=2.0):
    """Como dinamica.split_fast, pero con reencuadres suaves que nunca cortan títulos ni objetos."""
    import math
    from engine import ease
    out = []; k = 0; j = 0
    for s_ in shots:
        d = s_.t1 - s_.t0
        md, tg = (hook_maxd, hook_target) if s_.t0 < hook else (maxd, target)
        if d <= md or getattr(s_, 'nosplit', False):
            out.append(s_); continue
        n = int(math.ceil(d / tg)); step = d / n; s_.t1_full = s_.t1
        kind = getattr(s_, 'kind', '')
        cams = _DN.PUNCH_PANEL if kind == 'panel' else PUNCH_INS if kind in ('papel', 'inserto') else PUNCH_ESC
        z0, z1, c0, c1 = s_.cam; p = ease(step / d)
        prev = (z0 + (z1 - z0) * p, (c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p))
        for i in range(n):
            a, b = s_.t0 + i * step, s_.t0 + (i + 1) * step
            if i == 0: sub = _DN.SubT(s_, a, b, s_.cam, cont=True); sub.flash = s_.flash
            else:
                cam = cams[k % len(cams)]; k += 1; j += 1
                tr = _DN.SUB_TR[j % len(_DN.SUB_TR)] if j % 4 == 0 else None
                sub = _DN.SubT(s_, a, b, cam, tr=tr, prev=prev); sub.trans = tr.__name__ if tr else 'move'
                prev = (cam[1], cam[3])
            out.append(sub)
    return out
