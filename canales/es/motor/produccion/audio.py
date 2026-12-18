# Sonido Ya Les Tocó v2: efectos estéreo sincronizados con cada motion graphic + música propia (pulso oscuro en re menor).
import numpy as np, wave
from scipy import signal
from shotlist2 import build
from engine import split_long, Layer, SubShot, Fn
import mg
import shotlist2 as _S
SR = 48000; DUR = _S.END
rng = np.random.default_rng(3)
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
    out = np.zeros(int(2.4 * SR))
    for i, f in enumerate((196.0, 146.8)):
        t = T(1.4); s = sum(np.sin(2 * np.pi * f * h * t) / h for h in (1, 2, 3)) * env(len(t), .003, .45)
        a = int(i * .3 * SR); out[a:a + len(t)] += s
    return verb(st(norm(out, vol)), .45)

trk = np.zeros((int(DUR * SR) + SR * 3, 2), np.float32)
def add(t, sig):
    i = max(0, int(t * SR)); n = min(len(sig), len(trk) - i)
    if n > 0: trk[i:i + n] += sig[:n]

shots = build(); subs = split_long(shots)
for s in subs:
    if isinstance(s, SubShot):
        if not s.cont and s.t0 > s.parent.t0 + .1: add(s.t0 - .1, whoosh(.25, 900, 6000, .07, .3, -.3))
        continue
    t0 = s.t0
    if getattr(s, 'real', None):
        add(max(0, t0 - .2), whoosh(.4, 300, 3500, .12)); add(t0 + .1, shimmer(.07))
        for L in s.screen:
            if isinstance(L, Layer) and L.tile is not None:
                if L.anim in ('focus', 'focusn'): add(t0 + L.t_in, shimmer(.09))
                elif L.anim in ('pop', 'popbob'): add(t0 + L.t_in, pop(rng.choice([660, 740, 880]), .09))
        continue
    if hasattr(s, 'strike'):
        n_, per_ = s.strike
        for i_ in range(n_): add(t0 + .4 + per_ * i_, pop(660, .1)); add(t0 + .4 + per_ * i_ + per_ * .55, scribble(.22, .16))
        add(t0 + .4 + per_ * n_, impact(.3)); add(t0 + .4 + per_ * n_, shimmer(.1))
    if getattr(s, 'kind', '') == 'ticket':
        n_ = sum(1 for _ in range(6))
        for q in range(int(18 * 1.2)): add(t0 + .2 + q * .055, tick(.05, 1800 + (q % 3) * 400))
    if getattr(s, 'flash', False): add(max(0, t0 - .3), whoosh(.55, 200, 3000, .3)); add(t0, impact(.4))
    for L in list(s.layers) + list(s.screen):
        tr = getattr(L, 'trans', None)
        if tr == 'tr_whip': add(max(0, t0 - .12), whoosh(.42, 300, 5000, .26))
        elif tr == 'tr_zoom': add(max(0, t0 - .2), whoosh(.38, 200, 3500, .22, 0, 0))
        elif tr == 'tr_fog': add(max(0, t0 - .2), fogsnd(.2))
        elif tr == 'tr_glitch': add(t0, glitch(.13))
        elif tr == 'tr_sweep': add(max(0, t0 - .15), whoosh(.42, 900, 8000, .22, -.8, .8)); add(t0 + .12, shimmer(.1))
        elif tr == 'tr_slice': add(t0, glitch(.15)); add(t0 + .05, whoosh(.25, 600, 6000, .12, .5, -.5))
        if isinstance(L, mg.Chip):
            for q in range(min(10, len(L.txt))): add(t0 + L.t_in + q * .022, tick(.03, 3600 + 120 * (q % 3)))
        if isinstance(L, mg.EchoWords):
            for i_, (bg_, (x_, y_)) in enumerate(L.items): add(t0 + L.t_in + .35 * i_, pop(rng.choice([523, 659, 784]), .14, (x_ / 1920) * 2 - 1)); add(t0 + L.t_in + .35 * i_, impact(.12))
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
            elif L.anim == 'pop': add(t, pop(rng.choice([587, 659, 784, 880]), .12, px * .7))
            elif L.anim == 'popbob': add(t, pop(rng.choice([784, 880, 988, 1046]), .075, px * .7))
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

# ---------------- música: pulso oscuro 104 bpm, sol menor (Gm - Eb - Bb - F) · Pizza Hut ----------------
bpm = 104; beat = 60 / bpm; bar = beat * 4
N = len(trk); tt = np.arange(N) / SR
roots = [98.0, 77.78, 58.27, 87.31]; chords = [(392.0, 466.2, 587.3), (311.1, 392.0, 466.2), (293.7, 349.2, 466.2), (349.2, 440.0, 523.3)]
mus = np.zeros((N, 2), np.float32)
nb = int(np.ceil(DUR / bar)) + 1
for b in range(nb):
    a = int(b * bar * SR); n = int(bar * SR);
    if a >= N: break
    n = min(n + int(.4 * SR), N - a); t = np.arange(n) / SR; ci = (b // 2) % 4
    # bajo (seno + 2º armónico), entra en cada tiempo 1 y 3
    bass = np.zeros(n)
    for q in (0, 2):
        s0 = int(q * beat * SR)
        if s0 < n:
            m = n - s0; tq = np.arange(m) / SR
            bass[s0:] += (np.sin(2 * np.pi * roots[ci] * tq) + .3 * np.sin(4 * np.pi * roots[ci] * tq)) * env(m, .01, .9)
    # pad: sierras desafinadas con filtro pasa-bajos
    pad = np.zeros(n)
    for f in chords[ci]:
        for dt in (-.6, .6):
            pad += signal.sawtooth(2 * np.pi * (f / 2 + dt) * t)
    pad = lp(pad, 900) * np.minimum(1, t / .6) * np.minimum(1, (n / SR - t) / .4)
    # bombo suave en 1 y 3, hi-hat en corcheas
    kick = np.zeros(n); hat = np.zeros(n)
    for q in (0, 2):
        s0 = int(q * beat * SR); m = min(int(.4 * SR), n - s0)
        if m > 0:
            tk = np.arange(m) / SR; kick[s0:s0 + m] += np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-tk * 30)) / SR) * env(m, .001, .12)
    for q in range(8):
        s0 = int(q * beat / 2 * SR); m = min(int(.05 * SR), n - s0)
        if m > 0: hat[s0:s0 + m] += hp(rng.normal(0, 1, m), 7000) * env(m, .0005, .012) * (1 if q % 2 else .5)
    mono = bass * .5 + pad * .05 + kick * .55 + hat * .12
    mus[a:a + n, 0] += mono + hat * .05; mus[a:a + n, 1] += mono - hat * .05
# la música baja en el cierre
fade = np.clip((DUR + 1 - tt) / 6, 0, 1); mus *= fade[:, None]
mus = mus / np.abs(mus).max() * .5

def wr(name, x):
    x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
trk = trk / max(1, np.abs(trk).max() / .95)
wr('out/efectos.wav', trk); wr('out/musica.wav', mus)
print('ok', len(subs))
