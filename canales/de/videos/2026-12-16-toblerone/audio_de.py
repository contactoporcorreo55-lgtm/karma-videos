# Sonidos y música propios de Selbst Schuld (sintetizados, sin licencias de terceros).
# Juego de sonidos DE: golpe grave, máquina de escribir, caja registradora, metal grave, "tape-stop" para el karma,
# firma final de piano grave (dos notas). Música: cama oscura de documental (piano menor + drone + pulso), distinta por video.
import sys, os, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlist as S
from engine import split_long, Layer, SubShot
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SR = 48000; DUR = S.END
rng = np.random.default_rng(16)

def env(n, a=.004, r=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
def band(n, lo, hi):
    x = rng.normal(0, 1, n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X[(f < lo) | (f > hi)] = 0
    x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)
def whoosh(d=.4, lo=250, hi=3500, vol=.3, rev=False):
    n = int(d * SR); t = np.linspace(0, 1, n); e = (t ** 2.2) if rev else np.sin(np.pi * t) ** 2
    return band(n, lo, hi) * e * vol
def hit(vol=.5, f0=48):                      # golpe grave con cuerpo
    n = int(1.4 * SR); t = np.arange(n) / SR; f = f0 + 70 * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .5)
    return (body + band(n, 60, 900) * env(n, .001, .05) * .5) * vol
def key(vol=.18):                            # tecla de máquina de escribir
    n = int(.06 * SR); return (band(n, 1800, 7000) * env(n, .0005, .008) + np.sin(2 * np.pi * 420 * np.arange(n) / SR) * env(n, .001, .012) * .4) * vol
def typing(k, vol=.14):
    out = np.zeros(int((k * .065 + .2) * SR))
    for i in range(k):
        s = key(vol * rng.uniform(.7, 1.1)); st = int((i * .065 + rng.uniform(0, .015)) * SR); out[st:st + len(s)] += s
    return out
def register(vol=.25):                        # caja registradora: clic + campana
    n = int(1.2 * SR); t = np.arange(n) / SR
    bellv = sum(np.sin(2 * np.pi * 2093 * k * t) / k for k in (1, 2.4, 4.1)) * env(n, .002, .35)
    out = bellv * .8; out[:int(.05 * SR)] += band(int(.05 * SR), 1500, 6000) * env(int(.05 * SR), .0005, .01) * 1.5
    return out * vol
def brass(vol=.3, f=55):                      # metal grave (stab)
    n = int(1.1 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t + k) * (1 / k) for k in range(1, 9)) * env(n, .03, .45)
    return np.tanh(s * 1.6) * vol
def tick(vol=.12, f=1600):
    n = int(.04 * SR); return np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, .0005, .01) * vol
def tapestop(vol=.35):                        # tono que se frena (karma)
    n = int(1.3 * SR); t = np.arange(n) / SR; f = 220 * np.maximum(.05, 1 - t / 1.3) ** 1.5
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return s * np.minimum(1, t / .01) * (1 - t / 1.3) * vol
def piano(f, d=2.5, vol=.3):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * (.6 ** (k - 1)) for k in range(1, 7))
    return s * env(n, .003, d / 3.2) * vol
def signature(vol=.45):                        # firma: dos notas graves de piano + golpe
    out = np.zeros(int(4 * SR)); a = piano(110.0, 3.5, vol); b = piano(103.83, 3.5, vol)
    out[:len(a)] += a; st = int(.42 * SR); out[st:st + len(b)] += b; h = hit(vol * .6, 40); out[st:st + len(h)] += h
    return out

trk = np.zeros(int(DUR * SR) + SR * 5, np.float32)
def add(t, sig):
    i = max(0, int(t * SR)); m = min(len(sig), len(trk) - i)
    if m > 0: trk[i:i + m] += sig[:m]

shots = S.build(); subs = split_long(shots)
for s in subs:
    if isinstance(s, SubShot):
        if s.t0 > s.parent.t0 + .1: add(s.t0 - .1, whoosh(.25, 900, 5500, .08)); continue
        s = s.parent
    kind = getattr(s, 'kind', '')
    if kind == 'real':
        add(max(0, s.t0 - .15), whoosh(.32, 300, 3000, .14))
    elif getattr(s, 'flash', False):
        add(max(0, s.t0 - .45), whoosh(.5, 150, 2200, .32, rev=True)); add(s.t0, hit(.42))
    else:
        add(max(0, s.t0 - .2), whoosh(.4, 350, 4200, .17))
    if kind in ('chapter',): add(s.t0 + .05, brass(.3)); add(s.t0 + .6, typing(10))
    if kind == 'paper': add(s.t0 + .25, typing(6, .1))
    for L in list(getattr(s, 'layers', [])) + list(s.screen):
        if not isinstance(L, Layer) or getattr(L, 'tile', None) is None: continue
        t = s.t0 + L.t_in
        if L.anim == 'stamp': add(t, hit(.26, 60)); add(t, key(.3))
        elif L.anim == 'slam': add(t, hit(.3, 55)); add(t - .08, whoosh(.12, 1500, 7000, .1, rev=True))
        elif L.anim == 'pop': add(t, tick(.11, rng.choice([1200, 1500, 1800])))
        elif L.anim == 'wipe': add(t, whoosh(.45, 1500, 7000, .08))
        elif L.anim == 'up': add(t, whoosh(.2, 2000, 7000, .05))
    h = s.hud or {}
    if 'counter' in h: add(s.t0 + h['counter'][2], typing(5, .1))
    if 'lower' in h: add(s.t0 + .3, whoosh(.3, 1200, 6500, .06))
    if kind == 'black' and getattr(s, 'is_count', False): add(s.t0 + 1.4, register(.22))
    if kind == 'countdown':
        for j in range(3): add(s.t0 + j * .53, tick(.25, 900)); add(s.t0 + j * .53, hit(.15, 70))

# acentos puntuales del guion
for t in (28.6, 594.5, 648.5, 33.5, 636.5):  add(t + 1.2, register(.24))       # multas / dinero
for t in (52.5, 670.3, 1010.2):                                                 # momentos de karma
    add(t - .1, tapestop(.3)); g = band(int(.35 * SR), 200, 9000) * (np.sign(np.sin(np.arange(int(.35 * SR)) / SR * 2 * np.pi * 23)) * .5 + .5) * .18; add(t - .15, g)
add(1145.0, signature(.5))

# ----------------------------------------------------------------- música propia
def music():
    bpm = 84; beat = 60 / bpm; out = np.zeros(len(trk), np.float32)
    # progresión en La menor, cambia de color por sección (gancho, errores, karma, cierre)
    prog = {'A': [(110.0, 130.81, 164.81), (87.31, 110.0, 130.81), (98.0, 123.47, 146.83), (82.41, 103.83, 123.47)],
            'B': [(110.0, 130.81, 164.81), (116.54, 146.83, 174.61), (98.0, 116.54, 146.83), (82.41, 103.83, 123.47)],
            'C': [(87.31, 110.0, 130.81), (98.0, 123.47, 146.83), (110.0, 130.81, 164.81), (82.41, 103.83, 123.47)]}
    secs = [(0, 166, 'A', .8), (166, 495, 'B', 1.0), (495, 670, 'B', 1.15), (670, 1036, 'C', 1.1), (1036, DUR + 3, 'A', .75)]
    bar = 4 * beat
    t = 0.0; i = 0
    while t < DUR + 2:
        sec = next(x for x in secs if x[0] <= t < x[1]); ch = prog[sec[2]][i % 4]; lvl = sec[3]
        # drone grave
        n = int((bar + 1) * SR); tt = np.arange(n) / SR
        dr = (np.sin(2 * np.pi * ch[0] / 2 * tt) + .35 * np.sin(2 * np.pi * ch[0] * tt + 1)) * np.minimum(1, tt / .8) * np.minimum(1, (bar + 1 - tt) / .8)
        st = int(t * SR); m = min(n, len(out) - st); out[st:st + m] += dr[:m] * .25 * lvl
        # arpegio de piano en corcheas
        for k in range(8):
            f = ch[[0, 1, 2, 1, 2, 0, 1, 2][k]] * (2 if k % 4 == 2 else 1) * 2
            p = piano(f, 1.6, .055 * lvl * (1.15 if k == 0 else .85)); st2 = int((t + k * beat / 2) * SR); m = min(len(p), len(out) - st2)
            if m > 0: out[st2:st2 + m] += p[:m]
        # pulso suave en negras (desde los errores)
        if sec[2] != 'A' or t > 60:
            for k in range(4):
                n2 = int(.25 * SR); tt2 = np.arange(n2) / SR; kk = np.sin(2 * np.pi * (45 + 40 * np.exp(-tt2 * 30)) * tt2) * env(n2, .002, .08)
                st3 = int((t + k * beat) * SR); m = min(n2, len(out) - st3)
                if m > 0: out[st3:st3 + m] += kk[:m] * .12 * lvl
        t += bar; i += 1
    # silencio de música en el cierre de firma
    a, b = int(1144.6 * SR), int(1150 * SR); out[a:b] *= np.linspace(1, 0, b - a) if b <= len(out) else 1; out[b:] = 0
    return out / (np.abs(out).max() + 1e-9) * .5

def wr(name, x):
    x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16); st = np.stack([y, y], 1)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()

os.makedirs(OUT, exist_ok=True)
pk = np.abs(trk).max(); wr(os.path.join(OUT, 'sfx.wav'), trk / max(pk, 1) * .9)
wr(os.path.join(OUT, 'musica.wav'), music())
print('ok', len(subs), 'planos; pico sfx', round(float(pk), 2))
