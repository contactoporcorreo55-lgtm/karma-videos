import time; t=time.time()
from scenes_de import *
S=[
 stage(0,4,'DEUTLICH TEURER','DIESELBE SCHOKOLADE • WENIGER INHALT',left=('VORHER','170 g','klassischer Riegel',GREEN,.3),right=('NACHHER','150 g','gleicher Preis',RED,.6)),
 city(0,4,'DUTY FREE',lower=('FLUGHAFEN','ABFLUGHALLE • 06:40'),corner='SZENE 01 • REISE'),
 mapa(0,4,hi=('CH','SK'),route=('Bern','Bratislava'),pins=('Bern','Bratislava'),title='BERN → BRATISLAVA',sub='PRODUKTION WANDERT AB • 2022'),
 iso(0,4,'GEWICHT DES RIEGELS',[('2015',170,PURPLE),('2016',150,PURPLE)],card=('WENIGER','-12 %','gleicher Preis'),pill='10 % WENIGER SCHOKOLADE'),
 paper(0,4,'DER BERG WIRD VERKAUFT',kicker='FEHLER NUMMER ZWEI',items=[(mountain(960,820,1.2),.3,'pop')],stamp=('VERKAUFT',1250,700)),
 black(0,4,'337,5 MIO. €',sub='EU-KARTELLSTRAFE • MAI 2024',items=[(money_bag(1500,820,1),.6,'pop')]),
 grid(0,4,items=[(tob(560,640,1.1,gaps=True),.2,'pop')],title='DIE LÜCKEN',sticker=('Fahrradständer?',1400,820)),
 quote(0,4,'Eklatant illegal.','Margrethe Vestager, EU-Kommissarin','EU-Kommission, Mai 2024'),
 chapter(0,4,'EINS','DIE LÜCKEN',bg='black'),
 closeup(0,4,'focus',neural=True,hud={'counter':('9,5 KG','SCHOKOLADE PRO KOPF / JAHR',.2,160)}),
 figs(0,4,[(700,880,1.3,ORANGE,{}),(1200,880,1.3,RED,{'face':'smile'})],title='WER VERDIENT?'),
 headline(0,4,['TOBLERONE NICHT MEHR','SCHWEIZERISCH GENUG'],outlet='SCHLAGZEILEN WELTWEIT'),
]
fr=[s.frame(2.5,0) for s in S]
print('t',round(time.time()-t,1))
sm=[cv2.resize(f,(640,360)) for f in fr]
rows=[np.hstack(sm[i:i+3]) for i in range(0,12,3)]
cv2.imwrite('/home/claude/de/test1.jpg',np.vstack(rows))
