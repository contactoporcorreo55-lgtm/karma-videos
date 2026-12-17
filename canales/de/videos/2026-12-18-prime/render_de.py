# Render de bloques de animación (entre huecos de material real). Uso: python3 render_de.py <worker> <nworkers> <outdir>
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlist as S
from engine import split_long, encode, FPS

def blocks():
    shots = S.build(); out = []; cur = []
    for s in shots:
        if getattr(s, 'real', None):
            if cur: out.append(cur); cur = []
            out.append([s])
        else: cur.append(s)
    if cur: out.append(cur)
    res = []; na = 0; nr = 0
    for b in out:
        f0, f1 = round(b[0].t0 * FPS), round(b[-1].t1 * FPS)
        if getattr(b[0], 'real', None):
            nr += 1; r = b[0].real; r['num'] = nr; r['fname'] = f'{nr:02d}_' + r['fname'].split('_', 1)[1]
            import scenes_de as _sd
            b[0].plate = _sd.real(b[0].t0, b[0].t1, nr, r['fname'], r['desc']).plate
            res.append(dict(kind='real', f0=f0, f1=f1, num=nr, fname=r['fname'], shot=b[0]))
        else:
            na += 1; res.append(dict(kind='anim', f0=f0, f1=f1, num=na, fname=f'A{na:02d}_{f0/FPS:07.2f}.mp4', shots=b))
    return res

if __name__ == '__main__':
    w, nw, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    allb = blocks(); bl = [b for b in allb if b['kind'] == 'anim']
    if '--standins' in sys.argv:
        import standins, json
        st = {round(x.t0, 2): x for x in standins.standin_shots([b['shot'] for b in allb if b['kind'] == 'real'], json.load(open('/home/claude/de/prime/words_fix.json')))}
        for b in allb:
            if b['kind'] == 'real':
                b2 = dict(kind='si', f0=b['f0'], f1=b['f1'], num=b['num'], fname=f"E{b['num']:02d}_{b['f0']/FPS:07.2f}.mp4", shots=[st[round(b['shot'].t0, 2)]])
                bl.append(b2)
    import mg, engine
    engine.FX[0] = mg.make_fx([s for b in allb for s in (b['shots'] if b['kind'] == 'anim' else [b['shot']])], S.KARMA_T)
    load = [0] * nw; mine = []
    for b in sorted(bl, key=lambda b: -(b['f1'] - b['f0'])):
        k = load.index(min(load)); load[k] += b['f1'] - b['f0']
        if k == w: mine.append(b)
    for b in sorted(mine, key=lambda b: b['f0']):
        out = os.path.join(od if b['kind'] == 'anim' else od.rstrip('/').rsplit('/', 1)[0] + '/escenas_respaldo', b['fname'])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if os.path.exists(out + '.done'): continue
        sh = split_long(b['shots'])
        encode(sh, out, t_start=b['f0'] / FPS, t_end=b['f1'] / FPS, crf=18)
        open(out + '.done', 'w').write('ok'); print('done', b['fname'], flush=True)
