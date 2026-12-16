# Sonido Se Lo Buscaron: efectos estéreo sincronizados con cada motion graphic + música propia (cambia en cada video).
import numpy as np, wave
from scipy import signal
import importlib, os as _os; build = importlib.import_module(_os.environ.get("SL", "shotlist")).build
from engine import split_long, Layer, SubShot, Fn
import mg
_S = importlib.import_module(_os.environ.get("SL", "shotlist"))
SR = 48000; DUR = _S.END
rng = np.random.default_rng(16)
T = lambda d: np.arange(int(d * SR)) / SR

def bp(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, min(hi, SR / 2 - 100)], 'bandpass', fs=SR, output='sos'); return signal.sosfilt(sos, x)
def lp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, order=2): return signal.sosfilt(signal.butter(order, f, 'highpass', fs=SR, output='sos'), x)
def env(n, a=.005, r=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
def norm(x, v): m = np.abs(x).max(); return x / m * v if m > 0 else x
def st(x, pan=0.0):
    """mono -> estéreo con paneo (-1 izq, 1 der); pan puede ser un arreglo (movimiento)."""
    p = (np.asarray(pan) + 1) / 2
    return np.stack([x * np.cos(p * np.pi / 2), x * np.sin(p * np.pi / 2)], 1)

# reverberación corta (sala) por convolución con ruido decreciente
_ir = rng.normal(0, 1, (int(1.1 * SR), 2)) * np.exp(-np.arange(int(1.1 * SR)) / SR / .28)[:, None]
_ir[:int(.012 * SR)] = 0; _ir /= np.abs(_ir).sum(0) ** .5 * 6
def verb(x, wet=.25):
    w = np.stack([signal.fftconvolve(x[:, c], _ir[:, c])[:len(x)] for c in range(2)], 1)
    return x + w * wet

# ---------------- efectos ----------------
def whoosh(d=.45, lo=250, hi=4500, vol=.3, pan0=-.7, pan1=.7, rise=True):
    n = int(d * SR); x = rng.normal(0, 1, n); t = np.linspace(0, 1, n)
    a, b = bp(x, lo, lo * 3), bp(x, hi / 3, hi)
    k = t if rise else 1 - t
    y = a * (1 - k) * 1.6 + b * k
    e = np.sin(np.pi * np.clip(t, 0, 1)) ** 1.6 * (0.6 + .4 * t)
    return verb(st(norm(y * e, vol), np.linspace(pan0, pan1, n)), .18)
def impact(vol=.55):
    t = T(1.4); f = 70 * np.exp(-t * 6) + 38
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .002, .35)
    nz = lp(rng.normal(0, 1, len(t)), 1800) * env(len(t), .001, .05)
    return verb(st(norm(sub + nz * .5, vol)), .35)
def shimmer(vol=.16):
    """Subida corta para titulares que se encienden (enfoque)."""
    d = .55; t = T(d); n = len(t)
    nz = hp(rng.normal(0, 1, n), 3500) * (t / d) ** 2.2
    ch = sum(np.sin(2 * np.pi * f * t) for f in (587.3, 880, 1174.7)) * (t / d) ** 3 * .25
    y = norm(nz * .5 + ch, vol)
    tink = np.sin(2 * np.pi * 2349 * T(.5)) * env(int(.5 * SR), .001, .12) * vol * .5
    out = np.zeros(n + len(tink)); out[:n] += y; out[n - 200:n - 200 + len(tink)] += tink
    return verb(st(out), .4)
def scribble(d=.5, vol=.2):
    """Plumón dibujando el círculo."""
    t = T(d); x = bp(rng.normal(0, 1, len(t)), 1800, 6500)
    am = .5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t + rng.uniform(0, 3))) * (1 + .3 * rng.normal(0, 1, len(t)).clip(-1, 1))
    e = np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06)
    return st(norm(x * am * e, vol), np.linspace(-.3, .3, len(t)))
def tick(vol=.1, f=3200):
    n = int(.03 * SR); return st(bp(rng.normal(0, 1, n), f * .8, f * 1.3) * env(n, .0005, .006) * vol * 4)
def pop(f=700, vol=.16, pan=0.0):
    t = T(.16); fr = f * (1 + 1.2 * np.exp(-t * 60))
    y = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(len(t), .001, .045)
    return verb(st(norm(y, vol), pan), .2)
def glitch(vol=.14):
    out = np.zeros(int(.25 * SR))
    for k in range(5):
        s = int(rng.uniform(0, .2) * SR); n = int(rng.uniform(.01, .04) * SR)
        f = rng.choice([220, 440, 880, 1760, 3520]); tt = np.arange(n) / SR
        out[s:s + n] += np.sign(np.sin(2 * np.pi * f * tt)) * .5 + rng.normal(0, .3, n)
    out = np.round(out * 6) / 6
    return st(norm(out, vol), rng.uniform(-.4, .4))
def fogsnd(vol=.2):
    d = .8; t = T(d); y = lp(rng.normal(0, 1, len(t)), 900) * np.sin(np.pi * t / d) ** 2
    return verb(st(norm(y, vol), np.linspace(.5, -.5, len(t))), .3)
def sonar(vol=.07):
    t = T(.9); y = np.sin(2 * np.pi * 1318.5 * t) * env(len(t), .002, .18)
    return verb(st(y * vol), .5)
def zip_(d=1.0, vol=.08):
    t = T(d); f = 600 + 900 * t / d
    y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (np.sin(2 * np.pi * 18 * t) > 0) * .5
    return st(lp(y, 3000) * np.minimum(1, (d - t) / .1) * vol, np.linspace(-.4, .4, len(t)))
def cash(vol=.13):
    t = T(1.1); click = rng.normal(0, 1, len(t)) * env(len(t), .001, .01) * .6
    ch = sum(np.sin(2 * np.pi * f * t) / k for k, f in enumerate((2093, 2637, 3136), 1))
    ch = np.roll(ch * env(len(t), .002, .3), int(.08 * SR)); ch[:int(.08 * SR)] = 0
    return verb(st(norm(click + ch, vol)), .25)
def sting(vol=.4):
    """Remate del canal: cinco notas 'se-lo-bus-ca-ron' (campana sintetizada + sub)."""
    notes = (554.4, 659.3, 740.0, 659.3, 370.0); lens = (.16, .16, .22, .16, .9)
    out = np.zeros(int(2.6 * SR)); a = 0
    for f, d in zip(notes, lens):
        t = T(d + .9); y = sum(np.sin(2 * np.pi * f * h * t) * w for h, w in ((1, 1), (2.01, .35), (3.98, .12))) * env(len(t), .002, .32 if d < .5 else .7)
        y += np.sin(2 * np.pi * f / 4 * t) * env(len(t), .004, .25) * .5
        i0 = int(a * SR); n = min(len(y), len(out) - i0); out[i0:i0 + n] += y[:n]; a += d
    return verb(st(norm(out, vol)), .45)

trk = np.zeros((int(DUR * SR) + SR * 3, 2), np.float32)
def add(t, sig):
    i = max(0, int(t * SR)); n = min(len(sig), len(trk) - i)
    if n > 0: trk[i:i + n] += sig[:n]

shots = build(); subs = getattr(_S, 'split', split_long)(shots)
import dinamica as DY
for s in subs:
    if isinstance(s, SubShot):
        tn = getattr(s, 'trans', None)
        if tn == 'tr_flash': add(s.t0 - .02, impact(.16)); add(s.t0 - .1, whoosh(.22, 1200, 7000, .1, .4, -.4))
        elif tn == 'tr_shakein': add(s.t0, impact(.22))
        elif tn == 'tr_glitch': add(s.t0, glitch(.1))
        elif tn == 'move': add(s.t0 - .05, whoosh(.42, 500, 5000, .09, rng.uniform(-.7, .7), rng.uniform(-.7, .7)))
        elif tn: add(s.t0 - .12, whoosh(.26, 700, 6500, .14, rng.uniform(-.8, .8), rng.uniform(-.8, .8)))
        continue
    t0 = s.t0
    if getattr(s, 'real', None):
        add(max(0, t0 - .2), whoosh(.4, 300, 3500, .12)); continue
    if getattr(s, 'flash', False): add(max(0, t0 - .3), whoosh(.55, 200, 3000, .3)); add(t0, impact(.4))
    for L in list(s.layers) + list(s.screen):
        tr = getattr(L, 'trans', None)
        if tr == 'tr_whip': add(max(0, t0 - .12), whoosh(.42, 300, 5000, .26))
        elif tr == 'tr_zoom': add(max(0, t0 - .2), whoosh(.38, 200, 3500, .22, 0, 0))
        elif tr == 'tr_fog': add(max(0, t0 - .2), fogsnd(.2))
        elif tr == 'tr_glitch': add(t0, glitch(.13))
        elif tr == 'tr_flash': add(max(0, t0 - .25), whoosh(.3, 300, 5000, .2)); add(t0, impact(.3))
        elif tr == 'tr_push': add(max(0, t0 - .15), whoosh(.36, 250, 4500, .26, -.9, .9))
        elif tr == 'tr_spin': add(max(0, t0 - .2), whoosh(.42, 200, 4000, .24, .8, -.8)); add(t0 + .2, impact(.2))
        elif tr == 'tr_bars': add(max(0, t0 - .1), whoosh(.35, 600, 7000, .2, -.5, .5)); add(t0, tick(.12, 1800))
        elif tr == 'tr_shakein': add(max(0, t0 - .2), whoosh(.3, 200, 3000, .2, 0, 0)); add(t0, impact(.38))
        if isinstance(L, DY.Sticker):
            t = t0 + L.t_in; px = L.x / 960 - 1
            add(t, pop(rng.choice([523, 587, 659, 784, 880, 988]), .17, px * .8)); add(t - .06, whoosh(.18, 2500, 9000, .05, px, px))
            if L.kind in ('x', 'sirena', 'baja', 'enojo', 'triste'): add(t + .05, impact(.2))
            elif L.kind in ('dinero', 'bolsa', 'sube', 'check'): add(t + .2, cash(.08))
            elif L.kind == 'reloj': [add(t + q * .14, tick(.08, 2600)) for q in range(5)]
            elif L.kind == 'fuego': add(t, fogsnd(.12))
        elif isinstance(L, DY.NumBadge):
            t = t0 + L.t_in; add(t, pop(698 if L.year else 880, .16, 0)); [add(t + .05 + q * .06, tick(.05, 3200)) for q in range(8)] if not L.year else None
        elif isinstance(L, DY.Kinetic):
            add(t0 + L.t_in - .22, whoosh(.3, 300, 5000, .2, 0, 0)); add(t0 + L.t_in + .14, impact(.42))
        if getattr(L, 'exitb', False): add(s.t1 - .28, whoosh(.3, 500, 6000, .1, 0, 0, rise=False))
        if hasattr(L, 'roll'):
            ti, dur, has = L.roll
            if has:
                # tics que se frenan con la cifra (siguen la curva ease)
                k = 0
                for q in np.linspace(0, 1, 15):
                    tt = ti + dur * (np.arccos(1 - 2 * q) / np.pi if q < 1 else 1)
                    add(t0 + tt, tick(.07, 2600 + 80 * k)); k += 1
                add(t0 + ti + dur, cash(.12))
            else: add(t0 + ti, impact(.3))
        if isinstance(L, mg.HandCircle): add(t0 + L.t_in, scribble(L.dur + .05, .18))
        elif isinstance(L, mg.Rays): add(t0 + L.t_in, shimmer(.08))
        elif isinstance(L, mg.PinPulse): add(t0 + L.t_in, sonar(.06))
        elif isinstance(L, mg.Route): add(t0 + L.t_in, zip_(L.dur, .06))
        elif isinstance(L, mg.FlyWord): add(t0 + L.t_in - .08, whoosh(.38, 400, 6000, .24, -.9 if L.side == 'left' else .9, 0)); add(t0 + L.t_in + .3, impact(.18))
        elif isinstance(L, Layer) and L.tile is not None:
            t = t0 + L.t_in; px = (L.tile['x'] / (2112 if L.world else 1920)) * 2 - 1
            if L.anim == 'stamp': add(t + .08, impact(.32)); add(t + .08, pop(180, .2, px))
            elif L.anim in ('pop', 'popbob'): add(t, pop(rng.choice([587, 659, 784, 880]), .13, px * .7))
            elif L.anim == 'focus': add(t, shimmer(.12))
            elif L.anim == 'wipe': add(t, whoosh(.5, 1500, 7000, .08, -.5, .5))
            elif L.anim == 'up': add(t, whoosh(.22, 2000, 8000, .035, px, px))
    h = s.hud or {}
    for k in ('counter', 'counter2'):
        if k in h:
            t = t0 + h[k][2]
            for q in np.linspace(0, 1, 12): add(t + .9 * np.arccos(1 - 2 * q) / np.pi, tick(.06, 2900))
            add(t + .92, cash(.1))
    if 'title' in h: add(t0 + .05, impact(.42)); add(t0, shimmer(.1))
    if 'lower' in h: add(t0 + .3, whoosh(.3, 1500, 7000, .06, -.8, -.2))
    if 'corner' in h: add(t0 + .2, tick(.05, 4200))
add(DUR - 3.2, sting(.42))

# ---------------- música: Se Lo Buscaron · prueba Kavak — fa# menor, 96 bpm (F#m - D - A - E), arpegio pulsado + pad + bombo/palmada ----------------
bpm = 102; beat = 60 / bpm; bar = beat * 4
N = len(trk); tt = np.arange(N) / SR
roots = [36.71, 58.27, 43.65, 32.70]   # Re m - Si b - Fa - Do (pista propia de Kavak)
arps = [(293.66, 349.23, 440.0, 587.33), (233.08, 293.66, 349.23, 466.16), (261.63, 349.23, 440.0, 523.25), (261.63, 329.63, 392.0, 523.25)]
mus = np.zeros((N, 2), np.float32)
nb = int(np.ceil(DUR / bar)) + 1
def pluck(f, d):
    t = T(d); y = sum(np.sin(2 * np.pi * f * h * t) / h ** 1.4 for h in (1, 2, 3, 4)) * env(len(t), .002, .16)
    return lp(y, 2800)
for b in range(nb):
    a = int(b * bar * SR)
    if a >= N: break
    n = min(int(bar * SR) + int(.5 * SR), N - a); ci = b % 4
    blk = np.zeros((n, 2))
    # bajo sostenido con ligera saturación
    t = np.arange(n) / SR
    bass = np.tanh(1.6 * np.sin(2 * np.pi * roots[ci] * t)) * np.minimum(1, t / .02) * np.exp(-t / 1.6) * .55
    blk += bass[:, None]
    # arpegio en semicorcheas, paneado de lado a lado
    for q in range(16):
        s0 = int(q * beat / 4 * SR)
        if s0 >= n: break
        f = arps[ci][(q * 3) % 4] * (2 if q % 8 == 7 else 1)
        y = pluck(f, .35); m = min(len(y), n - s0); pan = .55 * np.sin(q * np.pi / 4)
        blk[s0:s0 + m] += st(y[:m] * (.16 if q % 4 == 0 else .1), pan)
    # pad suave
    pad = sum(signal.sawtooth(2 * np.pi * (f / 2 + dt) * t) for f in arps[ci][:3] for dt in (-.4, .4))
    blk += (lp(pad, 700) * .018 * np.minimum(1, t / .8) * np.minimum(1, (n / SR - t) / .5))[:, None]
    # bombo en 1 y 3.5, palmada en 2 y 4, shaker en corcheas
    for q in (0, 2.5):
        s0 = int(q * beat * SR); m = min(int(.35 * SR), n - s0)
        if m > 0:
            tk = np.arange(m) / SR; blk[s0:s0 + m] += (np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-tk * 35)) / SR) * env(m, .001, .11) * .6)[:, None]
    for q in (1, 3):
        s0 = int(q * beat * SR); m = min(int(.2 * SR), n - s0)
        if m > 0: blk[s0:s0 + m] += st(bp(rng.normal(0, 1, m), 900, 3500) * env(m, .001, .05) * .22, .1)
    for q in range(8):
        s0 = int(q * beat / 2 * SR); m = min(int(.06 * SR), n - s0)
        if m > 0: blk[s0:s0 + m] += st(hp(rng.normal(0, 1, m), 6500) * env(m, .004, .02) * (.07 if q % 2 else .04), -.35)
    mus[a:a + n] += blk.astype(np.float32)
fade = np.clip((DUR + 1 - tt) / 5, 0, 1) * np.clip(tt / 1.5, 0, 1); mus *= fade[:, None]
mus = mus / np.abs(mus).max() * .5

def wr(name, x):
    x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
trk = trk / max(1, np.abs(trk).max() / .95)
wr('out/kavak3/efectos.wav', trk); wr('out/kavak3/musica.wav', mus)
print('ok', len(subs))
