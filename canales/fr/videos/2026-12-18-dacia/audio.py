# Dacia · Efectos y música propios de Ils l'ont cherché (todo sintetizado; sin bancos ajenos).
# Juego del canal: clic de máquina de escribir (textos), ting de cristal (datos), tom grave (contadores),
# sub boom (revelaciones/capítulos), whoosh suave (cortes), remate de 3 notas de piano descendentes (cierre).
import numpy as np, wave, sys, os
from shotlist import build
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor', 'produccion'))
from engine import split_long, Layer, SubShot
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=.005, r=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
def bandnoise(n, lo, hi):
    x = rng.normal(0, 1, n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X[(f < lo) | (f > hi)] *= .03
    x = np.fft.irfft(X, n); return x / (np.abs(x).max() + 1e-9)
def whoosh(d=.42, lo=300, hi=3500, vol=.3):
    n = int(d * SR); t = np.linspace(0, 1, n); return bandnoise(n, lo, hi) * np.sin(np.pi * t) ** 2 * vol
def typeclick(vol=.18):
    n = int(.035 * SR); return bandnoise(n, 1800, 7000) * env(n, .0005, .006) * vol
def typing(k=4, vol=.16):
    out = np.zeros(int(.08 * SR * k + .05 * SR))
    for i in range(k):
        c = typeclick(vol * rng.uniform(.7, 1.1)); st = int(i * .075 * SR + rng.uniform(0, .01) * SR); out[st:st + len(c)] += c
    return out
def glass(vol=.16):
    n = int(1.3 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * 2093 * k * t) / (k * k) for k in (1, 2.41, 3.9)) * env(n, .001, .35) * vol
def tom(vol=.3):
    n = int(.45 * SR); t = np.arange(n) / SR; f = 110 * np.exp(-t * 6) + 70
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .12) * vol
def boom(vol=.55):
    n = int(1.4 * SR); t = np.arange(n) / SR; f = 48 * np.exp(-t * 1.3) + 28
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .5) * vol + bandnoise(n, 30, 300) * env(n, .002, .08) * vol * .3
def pluck(f, d=.9, vol=.25):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .45 * np.sin(2 * np.pi * 2 * f * t) + .18 * np.sin(2 * np.pi * 3 * f * t)) * env(n, .002, .28) * vol
def piano_sting(vol=.32):
    out = np.zeros(int(2.4 * SR))
    for i, f in enumerate((659.3, 523.3, 392.0)):
        s = pluck(f, 1.4, vol) + pluck(f / 2, 1.4, vol * .4); st = int(i * .3 * SR); out[st:st + len(s)] += s
    return out

def riser(d=1.0, vol=.14):
    n = int(d * SR); t = np.linspace(0, 1, n)
    f = 200 + 1800 * t ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    return (bandnoise(n, 800, 9000) * .6 + np.sin(ph) * .4) * t ** 2.2 * vol
def ticks(d=.8, vol=.07):
    out = np.zeros(int(d * SR) + SR // 10); t = 0.0; gap = .028
    while t < d:
        c = typeclick(vol * (1 - .5 * t / d)); i = int(t * SR); out[i:i + len(c)] += c; t += gap; gap *= 1.07
    return out
def bubble(vol=.12):
    n = int(.12 * SR); t = np.arange(n) / SR; f = 500 + 900 * t / .12
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .05) * vol
def thump(vol=.22): return tom(vol) + boom(vol * .35)[:int(.5 * SR)].tolist() * 0 if False else tom(vol)

def make(out_dir='out'):
    os.makedirs(out_dir, exist_ok=True)
    shots = build(); subs = split_long(shots); DUR = shots[-1].t1
    trk = np.zeros(int(DUR * SR) + SR * 3, np.float32)
    def add(t, sig):
        i = max(0, int(t * SR)); trk[i:i + len(sig)] += sig[:len(trk) - i]
    for s in subs:
        if isinstance(s, SubShot):
            if s.t0 > s.parent.t0 + .1: add(s.t0 - .1, whoosh(.28, 900, 5000, .09))
            continue
        if getattr(s, 'real', None):
            add(max(0, s.t0 - .18), whoosh(.36, 400, 4000, .16))
        elif getattr(s, 'flash', False):
            add(max(0, s.t0 - 1.0), riser(1.0, .12)); add(max(0, s.t0 - .25), whoosh(.55, 200, 2500, .36)); add(s.t0, boom(.42))
        else:
            add(max(0, s.t0 - .18), whoosh(.38, 400, 4000, .18))
        for L in list(s.layers) + list(s.screen):
            if isinstance(L, Layer) and L.tile is not None:
                t = s.t0 + L.t_in
                if L.anim == 'stamp': add(t, boom(.2)); add(t, tom(.18))
                elif L.anim == 'pop': add(t, typing(3, .12))
                elif L.anim == 'up': add(t, typeclick(.12))
                elif L.anim == 'wipe': add(t, whoosh(.45, 1500, 6000, .08))
        for L in list(s.layers) + list(s.screen):
            cn = type(L).__name__
            if cn == 'Counter': t = s.t0 + L.t_in; add(t, ticks(L.dur, .07)); add(t + L.dur, tom(.28)); add(t + L.dur + .05, glass(.12))
            elif cn == 'KText':
                for wi in range(len(L.txt.split(' '))): add(s.t0 + L.t_in + wi * L.stagger, typeclick(.11))
            elif cn == 'Burst': add(s.t0 + L.t_in, bubble(.1)); add(s.t0 + L.t_in, boom(.12))
            elif cn == 'Wipe': add(s.t0, whoosh(.5, 300, 6000, .24))
            elif cn == 'Stinger':
                add(s.t0 + .45, whoosh(.4, 600, 6000, .2))
                if L.label == 'ABONNEZ-VOUS': add(max(0, s.t0 - .6), riser(.6, .09)); add(s.t0 + .2, boom(.3)); add(s.t0 + .22, glass(.1))
            elif cn == 'DrawLine': add(s.t0 + L.t_in, whoosh(L.dur + .1, 2000, 8000, .06))
            elif cn == 'TagIn': add(s.t0 + L.t_in, whoosh(.3, 1500, 7000, .08))
            elif cn == '_L' or cn == 'Layer' and getattr(L, 'anim', '') == 'pop' and not getattr(L, 'world', True): add(s.t0 + getattr(L, 't_in', 0), bubble(.09))
        h = s.hud or {}
        for k in ('counter', 'counter2'):
            if k in h: t = s.t0 + h[k][2]; add(t, ticks(.8, .06)); add(t + .8, tom(.3)); add(t + .85, glass(.12))
        if getattr(s, 'kind', '') == 'datacard': add(s.t0 + .35, glass(.14))
        if 'title' in h: add(s.t0 + .05, boom(.45))
        if 'lower' in h: add(s.t0 + h['lower'][2] + .1, typing(5, .08))
    # sello sonoro del canal al inicio y en cada capítulo: riser corto + golpe grave + ting
    import shotlist as SL, anchors as AN
    AN._last[0] = 0
    for anc, _ in SL.CHAP_AT:
        t = AN.find(anc)[0]
        if t > 1: add(max(0, t - .9), riser(.9, .1)); add(t, boom(.38)); add(t + .08, glass(.1))
    AN._last[0] = 0
    add(0.0, boom(.5)); add(.05, glass(.12))
    add(DUR - 3.0, piano_sting(.34))
    # música Dacia: re menor (Re m – Si♭ – Sol m – La), 104 BPM, pulso tipo motor (bombo suave + hi-hat) — distinta de McDonald's (La m 92 BPM, arpegio)
    prog = [(146.8, 174.6, 220.0), (116.5, 146.8, 174.6), (98.0, 116.5, 146.8), (110.0, 138.6, 164.8)]
    mus = np.zeros(len(trk), np.float32); beat = 60 / 104
    nb = int(len(trk) / SR / beat)
    kick = tom(.05); hat = bandnoise(int(.04 * SR), 6000, 14000) * env(int(.04 * SR), .0005, .012) * .025
    for b in range(nb):
        ch = prog[(b // 8) % 4]; t0 = b * beat; i = int(t0 * SR)
        n = ch[(b * 2) % 3] * 2
        s = pluck(n, beat * 1.2, .035); mus[i:i + len(s)] += s[:len(mus) - i]
        j = int((t0 + beat / 2) * SR); s2 = pluck(ch[(b * 2 + 1) % 3] * 2, beat, .022); mus[j:j + len(s2)] += s2[:len(mus) - j]
        if b % 2 == 0: mus[i:i + len(kick)] += kick[:len(mus) - i]
        mus[j:j + len(hat)] += hat[:len(mus) - j]
        if b % 8 == 0:
            n2 = int(beat * 8 * SR); tt = np.arange(n2) / SR
            pad = sum(np.sin(2 * np.pi * f / 2 * tt) for f in ch) / 3 * np.minimum(1, tt / .4) * np.minimum(1, (n2 / SR - tt) / .4) * .045
            mus[i:i + n2] += pad[:len(mus) - i]
    k = int(1.5 * SR); mus[:k] *= np.linspace(0, 1, k)
    def wr(name, x):
        x = np.clip(x, -1, 1); y = (x * 32767).astype(np.int16); st = np.stack([y, y], 1)
        w = wave.open(os.path.join(out_dir, name), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
    wr('efectos_sfx.wav', trk * .9); wr('musica.wav', mus)
    # sonidos sueltos del canal para el editor
    for nm, sig in (('whoosh', whoosh(.45)), ('maquina_escribir', typing(6)), ('ting_cristal', glass(.3)), ('tom_contador', tom(.5)), ('golpe_grave', boom(.7)), ('remate_piano_cierre', piano_sting(.4)), ('riser_capitulo', riser(1.0, .3))):
        wr(f'sfx_{nm}.wav', sig / max(1e-9, np.abs(sig).max()) * .8)
    return DUR
if __name__ == '__main__':
    print('ok', make(sys.argv[1] if len(sys.argv) > 1 else 'out'))
