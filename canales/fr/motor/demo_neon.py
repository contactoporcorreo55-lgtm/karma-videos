exec(open('ilc.py').read())
def bg_neon():
    o='<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o+='<rect x="560" y="200" width="800" height="200" rx="16" fill="#060a20" stroke="#3de0ff" stroke-width="6" filter="url(#glow)"/>'
    o+='<text x="960" y="340" text-anchor="middle" font-family="League Gothic" font-size="120" fill="#7defff" filter="url(#glow)">MENU À 17,59 $</text>'
    o+=lamp(330,0,110)+lamp(1590,0,110)
    o+='<rect x="1560" y="640" width="400" height="22" rx="8" fill="#4f7dff" opacity=".9"/><rect x="1580" y="660" width="380" height="140" fill="#111633"/>'
    o+=f'<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".5"/>{parts(70,.45)}'
    return o
brief='<g transform="translate(1330 712)"><rect x="0" y="0" width="64" height="46" rx="6" fill="#0a0c1c" stroke="#ff3d7f" stroke-width="3"/><path d="M18,0 l0,-9 l28,0 l0,9" stroke="#ff3d7f" stroke-width="3" fill="none"/></g>'
fg='<ellipse cx="640" cy="905" rx="80" ry="12" fill="#000" opacity=".35"/>'+person(640,900,1.5,BLEU,arm="ear",armt=1,face="angry",scarf=FRAMB)
fg+='<ellipse cx="1400" cy="905" rx="80" ry="12" fill="#000" opacity=".35"/>'+person(1400,900,1.5,FRAMB,arm="down",face="sly",flip=True)+brief
frame(bg_neon(),fg,lambda fr:(hud_lower(fr,"CONNECTICUT","UN MENU BIG MAC · 2024"),hud_corner(fr,"ERREUR Nº 2")),name='/home/claude/fr_id/esc/s_neon.jpg')
print('ok')
