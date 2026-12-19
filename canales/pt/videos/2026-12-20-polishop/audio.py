import numpy as np, wave, json, subprocess
from shotlist_pol import build
from engine import split_long, Layer, SubShot
SR = 48000; DUR = 1079.0
rng = np.random.default_rng(3)
def env(n, a=.005, r=.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def whoosh(d=.45, lo=300, hi=3000, vol=.35):
    n = int(d * SR); x = rng.normal(0, 1, n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X[(f < lo) | (f > hi)] *= .05; x = np.fft.irfft(X, n)
    t = np.linspace(0, 1, n); e = np.sin(np.pi * t) ** 2
    return x / np.abs(x).max() * e * vol
def pop(f=880, d=.12, vol=.28):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.01 * t)) * env(n, .002, .04) * vol
def wood(vol=.22):
    n = int(.08 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1250 * t) * env(n, .001, .015) * vol
def boom(vol=.6):
    n = int(1.2 * SR); t = np.arange(n) / SR
    f = 55 * np.exp(-t * 1.5) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .45) * vol
def bell(vol=.25):
    n = int(1.6 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * 1320 * k * t) / k for k in (1, 2.76, 5.4)) * env(n, .002, .5) * vol
def sting(vol=.35):
    out = np.zeros(int(1.8 * SR))
    for i, f in enumerate((587.3, 440.0)):
        n = int(.9 * SR); t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2 * t) + .25 * np.sin(2 * np.pi * f * 3 * t)) * env(n, .003, .35) * vol
        st = int(i * .28 * SR); out[st:st + n] += s
    return out
def bandnoise(n, lo, hi):
    x = rng.normal(0, 1, n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X[(f < lo) | (f > hi)] = 0; x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)
def sweep(d=.45, f0=300, f1=4000, vol=.3, shape='bell'):
    # whoosh com varredura de frequência (8 faixas encadeadas) — soa mais "produzido"
    n = int(d * SR); out = np.zeros(n); k = 8
    for j in range(k):
        lo = f0 * (f1 / f0) ** (j / k); hi = lo * 2.2
        b = bandnoise(n, lo, hi); c = (j + .5) / k
        t = np.linspace(0, 1, n); w = np.exp(-((t - c) / .16) ** 2)
        out += b * w
    t = np.linspace(0, 1, n)
    e = np.sin(np.pi * t) ** 2 if shape == 'bell' else t ** 2.2 * (t < .97) + (t >= .97) * (1 - (t - .97) / .03)
    return out / (np.abs(out).max() + 1e-9) * e * vol
def impact(vol=.5):
    n = int(1.4 * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 3) + 34; sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .35)
    click = bandnoise(n, 2500, 9000) * env(n, .0005, .012) * .7
    body = bandnoise(n, 120, 900) * env(n, .001, .08) * .5
    tail = bandnoise(n, 300, 4000) * env(n, .01, .5) * .08
    x = sub + click + body + tail; return x / np.abs(x).max() * vol
def glitch(vol=.22):
    n = int(.32 * SR); out = np.zeros(n)
    for j in range(5):
        st = int(rng.uniform(0, .26) * SR); m = int(rng.uniform(.015, .05) * SR)
        sq = np.sign(np.sin(2 * np.pi * rng.uniform(200, 1800) * np.arange(m) / SR)) * .6 + rng.normal(0, .5, m)
        sq = np.round(sq * 4) / 4
        out[st:st + m] += sq[:n - st]
    return out / (np.abs(out).max() + 1e-9) * vol
def riser(d=.9, vol=.22):
    n = int(d * SR); t = np.linspace(0, 1, n)
    s = sweep(d, 200, 7000, 1.0, 'rise'); tone = np.sin(2 * np.pi * np.cumsum(220 + 660 * t ** 2) / SR) * t ** 2 * .35
    x = s + tone; return x / np.abs(x).max() * vol
def crunch(d=1.0, vol=.08):
    n = int(d * SR); out = np.zeros(n)
    for _ in range(int(d * 18)):
        st = int(rng.uniform(0, d - .05) * SR); m = int(.03 * SR)
        out[st:st + m] += bandnoise(m, 1500, 7000) * env(m, .0005, .006)
    return out / (np.abs(out).max() + 1e-9) * vol
def tick(f, vol=.12):
    n = int(.05 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * bandnoise(n, 3000, 9000)) * env(n, .0008, .012) * vol
def typing(t0, n=9, gap=.055, vol=.07):
    for j in range(n): add(t0 + j * gap + rng.uniform(0, .015), tick(rng.choice([2400, 2700, 3100]), vol))
trk = np.zeros(int(DUR * SR) + SR * 3, np.float32)
_last = {}
def add2(kind, t, sig, gap=.09):
    if t - _last.get(kind, -9) < gap: return
    _last[kind] = t; add(t, sig)
def add(t, sig):
    i = int(t * SR); trk[i:i + len(sig)] += sig[:len(trk) - i]
shots = build(); subs = split_long(shots)
for s in subs:
    if isinstance(s, SubShot):
        if s.prev is not None:
            add2('zoom', s.t0 - .05, sweep(.34, 900, 6000, .07)); continue
        s = s.parent
    if getattr(s, 'real', None):
        add2('cut', max(0, s.t0 - .2), sweep(.4, 300, 5000, .16))
    elif getattr(s, 'anchor', '').startswith('Erro número'):
        for j in range(3): add(s.t0 + j * .283, tick(1000, .16))
        add2('imp', s.t0 + .85, impact(.45), .2)
    elif getattr(s, 'flash', False):
        add2('rise', max(0, s.t0 - .9), riser(.9, .16), .5); add2('imp', s.t0, impact(.42), .2)
    elif getattr(s, 'trans', None) == 'glitch':
        add2('gl', s.t0, glitch(.2)); add2('cut', max(0, s.t0 - .15), sweep(.3, 600, 7000, .12))
    elif getattr(s, 'trans', None) == 'whip':
        add2('cut', max(0, s.t0 - .22), sweep(.42, 250, 6000, .3))
    else:
        add2('cut', max(0, s.t0 - .18), sweep(.38, 400, 4500, .18))
    for L in list(s.layers) + list(s.screen):
        if isinstance(L, Layer) and L.tile is not None:
            t = s.t0 + L.t_in
            if L.anim == 'stamp': add2('imp', t, impact(.3), .2)
            elif L.anim == 'pop': add2('pop', t, pop(rng.choice([660, 784, 880, 988]), .12, .15))
            elif L.anim == 'wipe': add2('wipe', t, sweep(.45, 1500, 8000, .09))
            elif L.anim == 'up': add2('up', t, sweep(.25, 2500, 9000, .05), .25)
        elif L.__class__.__name__ == 'Fn' and getattr(s, 'kind', '') == 'datacard' and 'counter_sfx' not in (s.hud or {}):
            add2('crunch', s.t0 + .1, crunch(1.0, .06), 1)
    if getattr(s, 'typing', False) or getattr(s, 'kind', '') in ('neon', 'title_card'): typing(s.t0 + .35, 12)
    elif getattr(s, 'real', None): typing(s.t0 + .3, 7, .05, .05)
    h = s.hud or {}
    for k in ('counter', 'counter2', 'counter_sfx'):
        if k in h:
            t = s.t0 + h[k][2]
            for j in range(22): add(t + j * .07, tick(900 + j * 45, .09))
            add(t + 1.6, bell(.1)); add(t + 1.6, impact(.18))
    if 'title' in h: add2('imp', s.t0 + .05, impact(.45), .2)
    if 'lower' in h: add2('low', s.t0 + .3, sweep(.35, 1000, 6000, .07))
# assinatura final
from anchors import find
add(find('Bem feito', 1060)[0] - .05, sting(.38))
# cama musical suave (pad) — trilha própria sintetizada
chords = [(82.4, 164.8, 196.0, 246.9), (65.4, 130.8, 164.8, 196.0), (98.0, 146.8, 196.0, 246.9), (73.4, 146.8, 185.0, 220.0)]  # Em-C-G-D (Polishop)
pad = np.zeros(len(trk), np.float32)
seg = int(6 * SR)  # Polishop: acorde muda a cada 6 s (Doritos: 10 s)
for i in range(0, len(trk), seg):
    ch = chords[(i // seg) % 4]; n = min(seg + SR, len(trk) - i); tt = np.arange(n) / SR
    trem = 1 + .25 * np.sin(2 * np.pi * .35 * tt)
    s = sum((np.sin(2 * np.pi * f * tt + k) + .3 * np.sin(4 * np.pi * f * tt) + .12 * np.sin(6 * np.pi * f * tt)) * (0.5 if k else 1) for k, f in enumerate(ch)) * trem
    e = np.minimum(1, tt / 1.0) * np.minimum(1, (n / SR - tt) / 1.0)
    pad[i:i + n] += s * e
pad = pad / np.abs(pad).max() * .055
# Polishop: bumbo grave só nos tempos 1 e 3 + chocalho nos contratempos (Doritos: tique a cada tempo)
beat = 60 / 104
kn = int(.18 * SR); kt = np.arange(kn) / SR
kick = np.sin(2 * np.pi * (55 + 60 * np.exp(-kt * 30)) * kt) * env(kn, .002, .12)
shn = int(.05 * SR); shaker = rng.uniform(-1, 1, shn) * env(shn, .002, .03)
for i in range(int(DUR / beat)):
    j = int(i * beat * SR)
    if j + kn >= len(pad): break
    if i % 2 == 0: pad[j:j + kn] += kick * .045
    k = int((i + .5) * beat * SR)
    if k + shn < len(pad): pad[k:k + shn] += shaker * (.010 if i * beat < 480 else .006)
# marimba sincopada (Doritos: arpejo Karplus-Strong em colcheias)
def marimba(f, d=.5):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) + .35 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 22)) * env(n, .001, .3)
mar = {}
pattern = [1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0]
step = beat / 4
for i in range(int(DUR / step)):
    if not pattern[i % 16]: continue
    t = i * step; ch = chords[int(t * SR) // seg % 4]; f = ch[1:][(i // 3) % 3] * 2
    if f not in mar: mar[f] = marimba(f)
    v = .02 * (1.0 if t < 480 else .7)
    j = int(t * SR); x = mar[f]; pad[j:j + len(x)] += x[:len(pad) - j] * v
def wr(name, x):
    x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16); st = np.stack([y, y], 1)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
wr('out/sfx.wav', trk * .9); wr('out/musica_pad.wav', pad)
print('ok', len(subs))
