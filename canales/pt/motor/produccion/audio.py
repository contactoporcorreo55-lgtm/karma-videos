import numpy as np, wave, json, subprocess
from shotlist_dor import build
from engine import split_long, Layer, SubShot
SR = 48000; DUR = 1123.0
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
trk = np.zeros(int(DUR * SR) + SR * 3, np.float32)
def add(t, sig):
    i = int(t * SR); trk[i:i + len(sig)] += sig[:len(trk) - i]
shots = build(); subs = split_long(shots)
ev = []
for s in subs:
    if isinstance(s, SubShot):
        if s.t0 > s.parent.t0 + .1: add(s.t0 - .12, whoosh(.3, 800, 5000, .12)); continue
        s = s.parent
    if getattr(s, 'flash', False): add(max(0, s.t0 - .25), whoosh(.55, 200, 2500, .42)); add(s.t0, boom(.35))
    else: add(max(0, s.t0 - .18), whoosh(.38, 400, 4000, .2))
    for L in list(s.layers) + list(s.screen):
        if isinstance(L, Layer) and L.tile is not None:
            t = s.t0 + L.t_in
            if L.anim == 'stamp': add(t, boom(.22)); add(t, pop(220, .15, .25))
            elif L.anim == 'pop': add(t, pop(rng.choice([660, 784, 880, 988]), .12, .16))
            elif L.anim == 'wipe': add(t, whoosh(.5, 1500, 6000, .1))
    h = s.hud or {}
    for k in ('counter', 'counter2', 'counter_sfx'):
        if k in h:
            t = s.t0 + h[k][2]
            for j in range(5): add(t + j * .07, wood(.14))
            add(t + .38, bell(.12))
    if 'title' in h: add(s.t0 + .05, boom(.45))
    if 'lower' in h: add(s.t0 + .3, whoosh(.35, 1000, 6000, .08))
# assinatura final
from anchors import find
add(find('Bem feito', 1110)[0] - .05, sting(.38))
# cama musical suave (pad) — trilha própria sintetizada
chords = [(73.4, 146.8, 174.6, 220.0), (58.3, 116.5, 174.6, 233.1), (87.3, 130.8, 174.6, 261.6), (65.4, 130.8, 196.0, 261.6)]  # Dm-Bb-F-C (Doritos)
pad = np.zeros(len(trk), np.float32)
seg = int(10 * SR)
for i in range(0, len(trk), seg):
    ch = chords[(i // seg) % 4]; n = min(seg + SR, len(trk) - i); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt + k) * (0.5 if k else 1) for k, f in enumerate(ch))
    e = np.minimum(1, tt / 1.5) * np.minimum(1, (n / SR - tt) / 1.5)
    pad[i:i + n] += s * e

pad = pad / np.abs(pad).max() * .06
# pulso suave (tique abafado a 96 bpm) — diferencia a cama do Doritos
beat = int(SR * 60 / 96); tk = np.sin(2 * np.pi * 60 * np.arange(int(.12 * SR)) / SR) * env(int(.12 * SR), .003, .05)
for i in range(0, len(pad) - len(tk), beat): pad[i:i + len(tk)] += tk * .035
def wr(name, x):
    x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16); st = np.stack([y, y], 1)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
wr('out/sfx.wav', trk * .9); wr('out/musica_pad.wav', pad)
print('ok', len(subs))
