import sys; sys.argv=['x']
exec(open('ilc.py').read())
os.makedirs('/home/claude/fr_id',exist_ok=True); O='/home/claude/fr_id/'
frame(bg_paris(), f'<ellipse cx="700" cy="905" rx="70" ry="10" fill="#000" opacity=".35"/>'+person(700,900,1.3,BLEU,phase=1.1,arm="swing",face="neutral",scarf=FRAMB),
      lambda fr:(hud_lower(fr,"VINCENNES, VAL-DE-MARNE","MAI 2026 · 12 H 40"),hud_corner(fr,"ERREUR Nº 1")),name=O+'f1_rue.jpg')
NEU=make_neural(14,960,560,300,180,520)
frame(bg_paris(shop=False), bust(960,600,290,BLEU,"focus")+neural_svg(NEU,1.0,3.2,6),
      lambda fr:hud_counter(fr,"6,90 €","LE MÊME BIG MAC À DIJON",cy=140),blur=24,name=O+'f2_buste.jpg')
fg=''.join(person(x,900,1.15,FRAMB if i!=2 else '#b8285a',face=f,flip=fl,arm="down") for i,(x,f,fl) in enumerate([(560,'sly',False),(760,'neutral',False),(1180,'sly',True),(1370,'neutral',True)]))
frame(bg_room([4.39,5.29],['4,39 $','5,29 $'],[BLEU,FRAMB]),fg,
      lambda fr:(hud_lower(fr,"LE SIÈGE, CHICAGO","CEUX QUI FIXENT LES PRIX"),hud_corner(fr,"+40 % EN DIX ANS")),name=O+'f3_siege.jpg')
frame(bg_paris(shop=False),'',lambda fr:hud_title(fr,"ERREUR NUMÉRO UN","le prix du ticket"),blur=30,name=O+'f4_titre.jpg')
print('ok')
