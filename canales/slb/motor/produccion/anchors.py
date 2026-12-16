import json,re,unicodedata
def n(t):
    t=unicodedata.normalize('NFKD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+",t)
W=[]
for s in json.load(open('words.json')):
    for a,b,w in s['w']:
        for tok in n(w): W.append((a,b,tok))
TOK=[x[2] for x in W]
def find(ph,after=0):
    p=n(ph)
    for i in range(len(TOK)):
        if W[i][0]>=after and TOK[i:i+len(p)]==p: return W[i][0],W[i+len(p)-1][1]
    raise ValueError(ph)
