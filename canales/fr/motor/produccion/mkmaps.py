# Genera maps.json (Francia + vecinos, EE. UU. por estado, mundo) desde world-atlas / us-atlas (Natural Earth, dominio público).
import json, math
def decode(topo, objname):
    sc = topo['transform']['scale']; tr = topo['transform']['translate']
    arcs = []
    for a in topo['arcs']:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(r):
        out = []
        for i in r:
            p = arcs[i] if i >= 0 else arcs[~i][::-1]
            out += p if not out else p[1:]
        return out
    feats = {}
    for g in topo['objects'][objname]['geometries']:
        polys = []
        if g['type'] == 'Polygon': polys = [[ring(r) for r in g['arcs']]]
        elif g['type'] == 'MultiPolygon': polys = [[ring(r) for r in p] for p in g['arcs']]
        feats[str(g.get('id'))] = (g.get('properties', {}).get('name'), polys)
    return feats
def proj_fit(bbox, box, lat0):
    (lo0, la0, lo1, la1) = bbox; (X, Y, Wd, Hd) = box; k = math.cos(math.radians(lat0))
    sx = Wd / ((lo1 - lo0) * k); sy = Hd / (la1 - la0); s = min(sx, sy)
    ox = X + (Wd - (lo1 - lo0) * k * s) / 2; oy = Y + (Hd - (la1 - la0) * s) / 2
    return lambda lo, la: (ox + (lo - lo0) * k * s, oy + (la1 - la) * s)
def path(polys, P, clip=None):
    d = ''
    for poly in polys:
        for r in poly:
            if clip and not any(clip[0] <= lo <= clip[2] and clip[1] <= la <= clip[3] for lo, la in r): continue
            # cortar el anillo donde cruza el antimeridiano (evita líneas horizontales de lado a lado)
            segs = [[r[0]]]
            for a_, b_ in zip(r, r[1:]):
                if abs(b_[0] - a_[0]) > 180: segs.append([])
                segs[-1].append(b_)
            for sg in segs:
                if len(sg) < 2: continue
                pts = [P(lo, la) for lo, la in sg]
                d += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ('Z' if len(segs) == 1 else '')
    return d
W = json.load(open('world-atlas-2.0.2/package/countries-50m.json'))
C = decode(W, 'countries')
out = {}
# Francia metropolitana centrada a la derecha
FB = (-5.5, 41.2, 10.0, 51.3)
P = proj_fit(FB, (560, 110, 820, 860), 46.5)
out['france'] = path(C['250'][1], P, clip=FB)
out['fr_neighbors'] = ''.join(path(C[i][1], P) for i in ('724', '056', '276', '756', '380', '442', '826', '020', '528') if i in C)
cities = {'paris': (2.35, 48.86), 'creteil': (2.46, 48.79), 'vincennes': (2.44, 48.85), 'dijon': (5.04, 47.32), 'lyon': (4.84, 45.76), 'marseille': (5.37, 43.30),
          'lille': (3.06, 50.63), 'bordeaux': (-0.58, 44.84), 'toulouse': (1.44, 43.60), 'nantes': (-1.55, 47.22), 'strasbourg': (7.75, 48.58)}
out['fr_cities'] = {k: [round(v, 1) for v in P(*c)] for k, c in cities.items()}
# Mundo (para el gancho y el plano internacional)
PW = proj_fit((-170, -58, 180, 80), (60, 120, 1800, 840), 0)
out['world'] = {k: path(v[1], PW) for k, v in C.items() if v[1]}
out['world_names'] = {k: v[0] for k, v in C.items()}
out['world_pts'] = {k: [round(x, 1) for x in PW(*c)] for k, c in {'usa': (-98, 39), 'france': (2.3, 46.6), 'germany': (10.4, 51.2), 'uk': (-2, 53), 'australia': (134, -25), 'chicago': (-87.6, 41.9), 'california': (-119, 36.7)}.items()}
# EE. UU. por estado
U = json.load(open('us-atlas-3.0.1/package/states-10m.json'))
S = decode(U, 'states')
UB = (-125, 24.3, -66.9, 49.5)
PU = proj_fit(UB, (160, 160, 1600, 820), 38)
out['us'] = {v[0]: path(v[1], PU, clip=UB) for k, v in S.items() if v[0] not in ('Alaska', 'Hawaii', 'Puerto Rico', 'Guam', 'American Samoa', 'United States Virgin Islands', 'Commonwealth of the Northern Mariana Islands')}
out['us_pts'] = {k: [round(x, 1) for x in PU(*c)] for k, c in {'chicago': (-87.63, 41.88), 'fresno': (-119.79, 36.74), 'connecticut': (-72.7, 41.6), 'sanbernardino': (-117.29, 34.11), 'illinois': (-89.2, 40.0), 'anaheim': (-117.91, 33.84), 'sandiego': (-117.16, 32.72), 'plano': (-96.70, 33.02), 'purchase': (-73.71, 41.04), 'santaclara': (-121.97, 37.40)}.items()}
# Europa (Rumania, Rusia occidental, Francia, Turquía, Marruecos)
EB = (-12, 33, 42, 60)
PE = proj_fit(EB, (40, 60, 1840, 960), 47)
EUIDS = ['250', '642', '643', '276', '724', '380', '826', '056', '528', '756', '040', '616', '203', '348', '100', '792', '504', '012', '788', '620', '372', '208', '752', '578', '246', '703', '705', '191', '070', '688', '499', '807', '008', '300', '196', '498', '804', '112', '440', '428', '233', '442', '470', '268', '051', '031', '434', '818', '368', '760', '422', '400', '376']
out['eu'] = {i: path(C[i][1], PE, clip=EB) for i in EUIDS if i in C}
out['eu_pts'] = {k: [round(v, 1) for v in PE(*c)] for k, c in {'amsterdam': (4.90, 52.37), 'bruxelles': (4.35, 50.85), 'rome': (12.50, 41.90), 'madrid': (-3.70, 40.42), 'mioveni': (24.94, 44.95), 'bucarest': (26.1, 44.43), 'moscou': (37.62, 55.75), 'paris': (2.35, 48.86), 'versailles': (2.13, 48.80),
    'tanger': (-5.81, 35.76), 'bursa': (29.06, 40.18), 'gibraltar': (-5.35, 36.14), 'berlin': (13.4, 52.5), 'londres': (-0.12, 51.5)}.items()}
out['fr_cities']['versailles'] = [round(v, 1) for v in P(2.13, 48.80)]
json.dump(out, open('maps.json', 'w'))
print(len(out['france']), len(out['us']), len(out['world']))
