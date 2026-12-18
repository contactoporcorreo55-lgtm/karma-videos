# Biblioteca de íconos tipo sticker — Ya Les Tocó (paleta roja). Dibujados a mano en SVG (caja 300x300), sin logos de marcas.
# Uso: sticker(nombre, tamaño_px) -> BGRA con borde crema y sombra; ICO(nombre, x, y, ...) -> Layer listo para la escena.
import numpy as np, cv2
from engine import rsvg_np, Layer, blend

R, C, CR, M, V, T, K, W = '#FF3448', '#C4142A', '#FFF1E0', '#FFCB2E', '#27D36A', '#1CB5A6', '#141414', '#FFFFFF'
BUN, MEAT, LET, CHE = '#E9A23B', '#6B3420', '#5BC44F', '#FFC21A'
o = f'stroke="{K}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'

I = {
 'burger': f'<path d="M45 140 Q45 55 150 55 Q255 55 255 140 Z" fill="{BUN}" {o}/><circle cx="110" cy="95" r="5" fill="{CR}"/><circle cx="160" cy="80" r="5" fill="{CR}"/><circle cx="200" cy="105" r="5" fill="{CR}"/>'
           f'<path d="M35 150 Q80 175 150 152 Q220 175 265 150 L262 168 Q150 190 38 168Z" fill="{LET}" {o}/><path d="M40 170 H260 L252 186 H48Z" fill="{CHE}" {o}/>'
           f'<rect x="42" y="186" width="216" height="34" rx="16" fill="{MEAT}" {o}/><path d="M45 226 H255 Q255 262 220 262 H80 Q45 262 45 226Z" fill="{BUN}" {o}/>',
 'fries': f'<g {o}><rect x="85" y="40" width="26" height="140" rx="6" fill="{M}" transform="rotate(-8 98 110)"/><rect x="120" y="25" width="26" height="150" rx="6" fill="{M}"/><rect x="155" y="35" width="26" height="145" rx="6" fill="{M}" transform="rotate(6 168 110)"/><rect x="188" y="50" width="26" height="130" rx="6" fill="{M}" transform="rotate(12 200 115)"/></g>'
          f'<path d="M70 120 H230 L210 270 H90Z" fill="{R}" {o}/><path d="M110 170 Q150 200 190 170" stroke="{CR}" stroke-width="12" fill="none" stroke-linecap="round"/>',
 'soda': f'<path d="M85 80 H215 L195 270 H105Z" fill="{R}" {o}/><rect x="75" y="60" width="150" height="26" rx="10" fill="{CR}" {o}/><path d="M160 60 L185 15" {o} fill="none"/><path d="M100 150 H200" stroke="{CR}" stroke-width="10"/>',
 'ticket': f'<path d="M70 25 H230 V265 L210 250 L190 265 L170 250 L150 265 L130 250 L110 265 L90 250 L70 265Z" fill="{CR}" {o}/>'
           f'<path d="M95 65 H205 M95 100 H180 M95 135 H195 M95 170 H160" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M95 215 H205" stroke="{R}" stroke-width="16" stroke-linecap="round"/>',
 'bills': f'<g transform="rotate(-10 150 150)"><rect x="40" y="80" width="220" height="120" rx="12" fill="{V}" {o}/><rect x="55" y="95" width="190" height="90" rx="8" fill="none" stroke="{K}" stroke-width="5"/><circle cx="150" cy="140" r="30" fill="{CR}" {o}/>'
          f'<text x="150" y="156" text-anchor="middle" font-family="YLT Display" font-size="48" fill="{K}">$</text></g>',
 'coin': f'<circle cx="150" cy="150" r="110" fill="{M}" {o}/><circle cx="150" cy="150" r="82" fill="none" stroke="{K}" stroke-width="6"/><text x="150" y="190" text-anchor="middle" font-family="YLT Display" font-size="130" fill="{K}">$</text>',
 'bag': f'<path d="M95 95 Q60 60 100 40 H200 Q240 60 205 95Z" fill="{M}" {o}/><path d="M95 95 Q30 170 60 240 Q80 275 150 275 Q220 275 240 240 Q270 170 205 95Z" fill="{M}" {o}/><text x="150" y="225" text-anchor="middle" font-family="YLT Display" font-size="110" fill="{K}">$</text>',
 'register': f'<path d="M40 150 H260 V260 H40Z" fill="{R}" {o}/><path d="M60 150 L80 70 H220 L240 150Z" fill="{CR}" {o}/><rect x="95" y="25" width="110" height="50" rx="8" fill="{K}" {o}/><text x="150" y="62" text-anchor="middle" font-family="IBM Plex Mono" font-weight="700" font-size="30" fill="{V}">$$$</text>'
             f'<path d="M100 95 h20 M140 95 h20 M180 95 h20 M95 120 h20 M140 120 h20 M185 120 h20" stroke="{K}" stroke-width="10" stroke-linecap="round"/><rect x="70" y="195" width="160" height="30" rx="6" fill="{C}" {o}/>',
 'chart_down': f'<rect x="30" y="30" width="240" height="240" rx="24" fill="{CR}" {o}/><path d="M60 80 L115 130 L155 105 L240 215" stroke="{R}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M190 215 H245 V160" stroke="{R}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'chart_up': f'<rect x="30" y="30" width="240" height="240" rx="24" fill="{CR}" {o}/><path d="M60 220 L115 170 L155 195 L240 85" stroke="{V}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M190 85 H245 V140" stroke="{V}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'store': f'<path d="M40 120 H260 V265 H40Z" fill="{CR}" {o}/><path d="M30 120 L55 50 H245 L270 120Z" fill="{R}" {o}/><path d="M85 50 L75 120 M125 50 L120 120 M175 50 L180 120 M215 50 L225 120" stroke="{CR}" stroke-width="10"/>'
          f'<rect x="120" y="175" width="60" height="90" fill="{K}"/><rect x="60" y="160" width="45" height="45" fill="{T}" {o}/><rect x="195" y="160" width="45" height="45" fill="{T}" {o}/>',
 'building': f'<path d="M60 40 H200 V270 H60Z" fill="{CR}" {o}/><path d="M200 110 H250 V270 H200Z" fill="{C}" {o}/>'
             + ''.join(f'<rect x="{x}" y="{y}" width="28" height="30" fill="{T}"/>' for y in (65, 115, 165) for x in (85, 140)) + f'<rect x="110" y="215" width="40" height="55" fill="{K}"/>',
 'house': f'<path d="M50 140 L150 50 L250 140 V265 H50Z" fill="{CR}" {o}/><path d="M30 150 L150 40 L270 150" stroke="{R}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="125" y="185" width="50" height="80" fill="{C}" {o}/>',
 'key': f'<circle cx="95" cy="150" r="60" fill="{M}" {o}/><circle cx="95" cy="150" r="22" fill="{CR}" {o}/><path d="M150 150 H265 M230 150 V190 M200 150 V180" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M150 150 H265 M230 150 V190 M200 150 V180" stroke="{M}" stroke-width="10" stroke-linecap="round"/>',
 'gear': f'<path d="M150 30 l20 0 l8 32 l25 10 l28 -18 l14 14 l-18 28 l10 25 l32 8 v20 l-32 8 l-10 25 l18 28 l-14 14 l-28 -18 l-25 10 l-8 32 h-20 l-8 -32 l-25 -10 l-28 18 l-14 -14 l18 -28 l-10 -25 l-32 -8 v-20 l32 -8 l10 -25 l-18 -28 l14 -14 l28 18 l25 -10z" fill="{R}" {o} transform="translate(-10,0)"/><circle cx="150" cy="150" r="40" fill="{CR}" {o}/>',
 'factory': f'<path d="M30 265 V140 L95 175 V140 L160 175 V140 L225 175 V60 H265 V265Z" fill="{CR}" {o}/><rect x="60" y="205" width="40" height="30" fill="{R}"/><rect x="130" y="205" width="40" height="30" fill="{R}"/><rect x="200" y="205" width="40" height="30" fill="{R}"/><circle cx="245" cy="35" r="18" fill="#c8c0c0"/>',
 'phone': f'<rect x="80" y="20" width="140" height="260" rx="24" fill="{K}" {o}/><rect x="95" y="50" width="110" height="190" rx="8" fill="{CR}"/><rect x="108" y="70" width="84" height="40" rx="8" fill="{R}"/><rect x="108" y="122" width="84" height="22" rx="6" fill="{M}"/><rect x="108" y="154" width="60" height="22" rx="6" fill="{T}"/><circle cx="150" cy="258" r="9" fill="{CR}"/>',
 'chip': f'<rect x="70" y="70" width="160" height="160" rx="18" fill="{K}" {o}/>' + ''.join(f'<path d="M{p} 40 V70 M{p} 230 V260 M40 {p} H70 M230 {p} H260" stroke="{K}" stroke-width="12" stroke-linecap="round"/>' for p in (105, 150, 195))
         + f'<text x="150" y="172" text-anchor="middle" font-family="YLT Display" font-size="68" fill="{T}">IA</text>',
 'robot': f'<rect x="65" y="85" width="170" height="140" rx="30" fill="{CR}" {o}/><circle cx="115" cy="150" r="20" fill="{R}"/><circle cx="185" cy="150" r="20" fill="{R}"/><path d="M120 195 H180" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M150 85 V45" {o}/><circle cx="150" cy="38" r="14" fill="{M}" {o}/><rect x="40" y="130" width="25" height="45" rx="8" fill="{T}" {o}/><rect x="235" y="130" width="25" height="45" rx="8" fill="{T}" {o}/>',
 'germ': f'<g {o}>' + ''.join(f'<path d="M150 150 L{150+105*np.cos(a):.0f} {150+105*np.sin(a):.0f}"/><circle cx="{150+110*np.cos(a):.0f}" cy="{150+110*np.sin(a):.0f}" r="12" fill="{V}"/>' for a in np.linspace(0, 2*np.pi, 9)[:-1]) + '</g>'
         f'<circle cx="150" cy="150" r="72" fill="{V}" {o}/><circle cx="125" cy="135" r="12" fill="#147a3a"/><circle cx="170" cy="170" r="16" fill="#147a3a"/><circle cx="175" cy="125" r="8" fill="#147a3a"/>',
 'onion': f'<path d="M150 40 Q260 120 235 205 Q215 265 150 265 Q85 265 65 205 Q40 120 150 40Z" fill="#E7C6E8" {o}/><path d="M150 50 Q200 140 180 262 M150 50 Q100 140 120 262" stroke="#b08ab4" stroke-width="7" fill="none"/><path d="M150 40 Q140 15 125 20 M150 40 Q165 12 180 18" {o} fill="none"/>',
 'hospital': f'<rect x="40" y="70" width="220" height="195" rx="12" fill="{CR}" {o}/><rect x="125" y="95" width="50" height="130" fill="{R}"/><rect x="85" y="135" width="130" height="50" fill="{R}"/><rect x="40" y="70" width="220" height="30" fill="{C}" {o}/>',
 'skull': f'<path d="M60 140 Q60 45 150 45 Q240 45 240 140 Q240 185 205 200 V245 H95 V200 Q60 185 60 140Z" fill="{CR}" {o}/><circle cx="115" cy="140" r="26" fill="{K}"/><circle cx="185" cy="140" r="26" fill="{K}"/><path d="M150 170 l-14 26 h28z" fill="{K}"/><path d="M120 245 V220 M150 245 V220 M180 245 V220" stroke="{K}" stroke-width="8"/>',
 'star': f'<path d="M150 25 L185 110 L275 115 L205 172 L230 262 L150 212 L70 262 L95 172 L25 115 L115 110Z" fill="{M}" {o}/>',
 'star_empty': f'<path d="M150 25 L185 110 L275 115 L205 172 L230 262 L150 212 L70 262 L95 172 L25 115 L115 110Z" fill="#5a4a4e" {o}/>',
 'medal_last': f'<path d="M100 20 L130 130 M200 20 L170 130" stroke="{R}" stroke-width="30"/><circle cx="150" cy="185" r="85" fill="#8a6a5a" {o}/><circle cx="150" cy="185" r="60" fill="none" stroke="{K}" stroke-width="6"/><text x="150" y="215" text-anchor="middle" font-family="YLT Display" font-size="80" fill="{CR}">ÚLT.</text>',
 'sock': f'<path d="M110 30 H200 V170 Q200 200 230 215 Q270 235 255 265 Q245 285 200 270 L120 245 Q85 232 95 195Z" fill="{V}" {o}/><path d="M110 30 H200 V75 H110Z" fill="{CR}" {o}/><path d="M100 140 H200 M98 180 H205" stroke="{R}" stroke-width="12"/>',
 'f1car': f'<path d="M20 190 L60 165 H120 L150 130 H190 L200 165 H250 L280 175 V200 H20Z" fill="{R}" {o}/><rect x="235" y="140" width="40" height="22" fill="{K}" {o}/><circle cx="80" cy="205" r="32" fill="{K}" {o}/><circle cx="230" cy="205" r="32" fill="{K}" {o}/><circle cx="80" cy="205" r="12" fill="{CR}"/><circle cx="230" cy="205" r="12" fill="{CR}"/><path d="M160 160 H185" stroke="{CR}" stroke-width="10"/>',
 'calendar': f'<rect x="40" y="60" width="220" height="200" rx="18" fill="{CR}" {o}/><path d="M40 60 H260 V120 H40Z" fill="{R}" {o}/><path d="M95 35 V85 M205 35 V85" stroke="{K}" stroke-width="16" stroke-linecap="round"/>'
             + ''.join(f'<rect x="{x}" y="{y}" width="30" height="26" rx="4" fill="#d8c8b8"/>' for y in (140, 185) for x in (70, 120, 170, 220) if x < 230),
 'gavel': f'<g transform="rotate(-35 150 150)"><rect x="70" y="60" width="160" height="70" rx="14" fill="{C}" {o}/><rect x="135" y="130" width="30" height="140" rx="8" fill="#8a5a2e" {o}/></g><rect x="40" y="235" width="150" height="30" rx="8" fill="#8a5a2e" {o}/>',
 'news': f'<rect x="35" y="45" width="230" height="210" rx="10" fill="{CR}" {o}/><rect x="60" y="70" width="180" height="34" fill="{K}"/><rect x="60" y="120" width="80" height="70" fill="{R}"/><path d="M155 128 H240 M155 152 H240 M155 176 H230 M60 210 H240 M60 232 H200" stroke="{K}" stroke-width="8" stroke-linecap="round"/>',
 'people': ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {o}/><path d="M{x-r*1.5} {y+r*3.6} Q{x-r*1.5} {y+r*1.4} {x} {y+r*1.3} Q{x+r*1.5} {y+r*1.4} {x+r*1.5} {y+r*3.6}Z" fill="{c}" {o}/>'
                   for x, y, r, c in ((80, 115, 26, T), (220, 115, 26, M), (150, 95, 32, R))),
 'family': ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {o}/><path d="M{x-r*1.4} {y+r*4} Q{x-r*1.4} {y+r*1.4} {x} {y+r*1.3} Q{x+r*1.4} {y+r*1.4} {x+r*1.4} {y+r*4}Z" fill="{c}" {o}/>'
                   for x, y, r, c in ((75, 85, 28, T), (165, 80, 30, R), (235, 160, 20, M), (120, 170, 18, V))),
 'clock': f'<circle cx="150" cy="150" r="115" fill="{CR}" {o}/><path d="M150 75 V150 L200 180" stroke="{R}" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="150" cy="150" r="10" fill="{K}"/>',
 'pin': f'<path d="M150 270 Q60 170 60 115 Q60 30 150 30 Q240 30 240 115 Q240 170 150 270Z" fill="{R}" {o}/><circle cx="150" cy="115" r="38" fill="{CR}" {o}/>',
 'percent': f'<circle cx="150" cy="150" r="120" fill="{R}" {o}/><text x="150" y="200" text-anchor="middle" font-family="YLT Display" font-size="150" fill="{CR}">%</text>',
 'up_arrow': f'<path d="M150 30 L255 150 H195 V270 H105 V150 H45Z" fill="{R}" {o}/>',
 'down_arrow': f'<path d="M150 270 L255 150 H195 V30 H105 V150 H45Z" fill="{R}" {o}/>',
 'question': f'<circle cx="150" cy="150" r="120" fill="{M}" {o}/><text x="150" y="215" text-anchor="middle" font-family="YLT Display" font-size="190" fill="{K}">?</text>',
 'warning': f'<path d="M150 35 L275 255 H25Z" fill="{M}" {o}/><path d="M150 105 V175" stroke="{K}" stroke-width="22" stroke-linecap="round"/><circle cx="150" cy="215" r="13" fill="{K}"/>',
 'nuggets': ''.join(f'<path d="M{x-38} {y} Q{x-40} {y-34} {x} {y-30} Q{x+42} {y-36} {x+40} {y} Q{x+38} {y+30} {x} {y+28} Q{x-36} {y+32} {x-38} {y}Z" fill="#E4A13A" {o}/>' for x, y in ((100, 120), (195, 110), (150, 195), (75, 215), (225, 205))),
 'sandwich': f'<path d="M40 130 Q40 70 150 70 Q260 70 260 130Z" fill="{BUN}" {o}/><path d="M35 140 H265 L255 175 H45Z" fill="#E4A13A" {o}/><path d="M40 175 Q100 195 150 178 Q200 195 260 175" stroke="{LET}" stroke-width="16" fill="none"/><path d="M45 195 H255 Q255 235 215 235 H85 Q45 235 45 195Z" fill="{BUN}" {o}/>',
 'magnifier': f'<circle cx="125" cy="125" r="80" fill="#bfe9e4" {o}/><path d="M185 185 L260 260" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M185 185 L260 260" stroke="{R}" stroke-width="18" stroke-linecap="round"/>',
 'handshake': f'<path d="M20 120 L90 95 L150 125 L210 95 L280 120 V185 L215 215 L150 190 L85 215 L20 185Z" fill="{M}" {o}/><path d="M110 150 L150 180 L190 150" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>',
 'lock_price': f'<rect x="60" y="130" width="180" height="140" rx="20" fill="{R}" {o}/><path d="M95 130 V95 Q95 40 150 40 Q205 40 205 95 V130" stroke="{K}" stroke-width="22" fill="none"/><text x="150" y="232" text-anchor="middle" font-family="YLT Display" font-size="90" fill="{CR}">$</text>',
 'crown': f'<path d="M40 230 L60 90 L110 150 L150 70 L190 150 L240 90 L260 230Z" fill="{M}" {o}/><rect x="40" y="230" width="220" height="30" fill="{M}" {o}/><circle cx="150" cy="185" r="14" fill="{R}"/>',
 'broken_heart': f'<path d="M150 260 L45 150 Q10 100 50 65 Q100 25 150 85 Q200 25 250 65 Q290 100 255 150Z" fill="{R}" {o}/><path d="M150 85 L130 135 L165 165 L140 215 L150 260" stroke="{K}" stroke-width="10" fill="none" stroke-linejoin="round"/>',
 'cycle': f'<path d="M150 50 A100 100 0 1 1 55 120" stroke="{R}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M25 95 L60 150 L95 100Z" fill="{R}" {o}/>',
 'plane_world': f'<circle cx="150" cy="150" r="115" fill="{T}" {o}/><path d="M70 90 Q120 110 110 160 Q95 200 130 230 M190 60 Q170 110 215 130 Q250 150 230 200" stroke="{V}" stroke-width="26" fill="none" stroke-linecap="round"/>',
 'line_queue': ''.join(f'<circle cx="{x}" cy="105" r="22" fill="{c}" {o}/><path d="M{x-30} 210 Q{x-30} 140 {x} 135 Q{x+30} 140 {x+30} 210Z" fill="{c}" {o}/>' for x, c in ((60, T), (125, R), (190, M), (255, '#5a4a4e'))),
 'empty_chair': f'<path d="M90 40 V250 M90 150 H210 V250 M90 150 V40 H120" stroke="{K}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M90 40 V250 M90 150 H210 V250" stroke="#8a5a2e" stroke-width="10" fill="none" stroke-linecap="round"/>',
 'mx_flag': f'<rect x="20" y="70" width="260" height="160" rx="10" fill="{CR}" {o}/><rect x="20" y="70" width="87" height="160" fill="#1f9a50"/><rect x="193" y="70" width="87" height="160" fill="{C}"/><circle cx="150" cy="150" r="22" fill="#8a5a2e"/><rect x="20" y="70" width="260" height="160" rx="10" fill="none" {o}/>',
 'us_flag': f'<rect x="20" y="70" width="260" height="160" rx="10" fill="{CR}" {o}/>' + ''.join(f'<rect x="20" y="{70+i*32}" width="260" height="16" fill="{C}"/>' for i in range(5)) + f'<rect x="20" y="70" width="110" height="86" fill="#2a3a7a"/><rect x="20" y="70" width="260" height="160" rx="10" fill="none" {o}/>',
 'pizza': f'<circle cx="150" cy="150" r="120" fill="#C9822E" {o}/><circle cx="150" cy="150" r="98" fill="#F2B23A"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="#B3202A" {o}/>' for x, y in ((110, 105), (190, 95), (205, 175), (130, 200), (95, 160), (160, 145))) + f'<path d="M150 52 V248 M65 100 L235 200 M65 200 L235 100" stroke="#8a5a1e" stroke-width="5" opacity=".7"/>',
 'slice': f'<path d="M150 270 L45 70 Q150 20 255 70Z" fill="#F2B23A" {o}/><path d="M45 70 Q150 20 255 70 L262 50 Q150 -5 38 50Z" fill="#C9822E" {o}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#B3202A" {o}/>' for x, y in ((120, 100), (180, 110), (150, 165), (140, 225))) + f'<path d="M95 150 q0 40 10 55" stroke="#F2B23A" stroke-width="12" fill="none" stroke-linecap="round"/>',
 'pizza_box': f'<path d="M30 150 L150 205 L270 150 L270 205 L150 260 L30 205Z" fill="#E8D2A8" {o}/><path d="M30 150 L150 95 L270 150 L150 205Z" fill="#F6E7CF" {o}/><path d="M110 140 L150 122 L190 140 L150 158Z" fill="{R}"/>',
 'roof': f'<rect x="55" y="165" width="190" height="100" fill="{CR}" {o}/><path d="M20 170 L75 85 H225 L280 170Z" fill="#E3202F" {o}/><path d="M75 85 L95 55 H205 L225 85Z" fill="{C}" {o}/><path d="M80 195 h35 v40 h-35z M185 195 h35 v40 h-35z" fill="#ffcf8a" {o}/><rect x="130" y="200" width="40" height="65" fill="{K}"/>',
 'scooter': f'<circle cx="75" cy="220" r="38" fill="{K}" {o}/><circle cx="230" cy="220" r="38" fill="{K}" {o}/><circle cx="75" cy="220" r="14" fill="{CR}"/><circle cx="230" cy="220" r="14" fill="{CR}"/><path d="M75 220 L120 150 H200 L230 220" stroke="{R}" stroke-width="26" fill="none" stroke-linejoin="round"/><path d="M200 150 L215 80 H245" stroke="{K}" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="60" y="60" width="95" height="80" rx="10" fill="{R}" {o}/><path d="M78 88 H137" stroke="{CR}" stroke-width="9" stroke-linecap="round"/>',
 'coffin': f'<path d="M110 25 H190 L235 90 L200 280 H100 L65 90Z" fill="#6B3420" {o}/><path d="M150 85 V200 M115 125 H185" stroke="{CR}" stroke-width="16" stroke-linecap="round"/>',
 'dumbbell': f'<rect x="85" y="138" width="130" height="24" rx="8" fill="#8a8a8a" {o}/><rect x="45" y="85" width="40" height="130" rx="10" fill="{K}" {o}/><rect x="215" y="85" width="40" height="130" rx="10" fill="{K}" {o}/><rect x="20" y="110" width="25" height="80" rx="8" fill="{R}" {o}/><rect x="255" y="110" width="25" height="80" rx="8" fill="{R}" {o}/>',
 'book': f'<path d="M150 70 Q100 40 35 55 V245 Q100 230 150 260 Q200 230 265 245 V55 Q200 40 150 70Z" fill="{CR}" {o}/><path d="M150 70 V260" {o}/><path d="M60 95 Q100 85 130 100 M60 135 Q100 125 130 140 M170 100 Q200 85 240 95 M170 140 Q200 125 240 135" stroke="{T}" stroke-width="8" fill="none" stroke-linecap="round"/>',
 'certificate': f'<rect x="30" y="55" width="240" height="175" rx="10" fill="{CR}" {o}/><rect x="48" y="72" width="204" height="141" rx="6" fill="none" stroke="{M}" stroke-width="6"/><path d="M80 110 H220 M95 140 H205" stroke="{K}" stroke-width="9" stroke-linecap="round"/><circle cx="210" cy="215" r="34" fill="{R}" {o}/><path d="M195 245 L188 285 L210 270 L232 285 L225 245" fill="{R}" {o}/>',
 'tv': f'<rect x="30" y="55" width="240" height="160" rx="16" fill="{K}" {o}/><rect x="48" y="72" width="204" height="126" rx="8" fill="{T}"/><path d="M110 260 H190 M150 215 V260" {o}/>',
 'watch': f'<rect x="110" y="20" width="80" height="60" rx="10" fill="{K}" {o}/><rect x="110" y="220" width="80" height="60" rx="10" fill="{K}" {o}/><rect x="80" y="70" width="140" height="160" rx="34" fill="{CR}" {o}/><rect x="98" y="90" width="104" height="120" rx="20" fill="{K}"/><path d="M150 115 V150 L175 165" stroke="{V}" stroke-width="10" stroke-linecap="round" fill="none"/>',
 'car': f'<path d="M30 200 V165 L70 100 H210 L260 160 L275 170 V200Z" fill="{T}" {o}/><path d="M85 110 L65 158 H140 V110Z M155 110 V158 H235 L200 110Z" fill="{CR}" {o}/><circle cx="85" cy="205" r="30" fill="{K}" {o}/><circle cx="220" cy="205" r="30" fill="{K}" {o}/>',
 'museum': f'<path d="M30 110 L150 40 L270 110Z" fill="{CR}" {o}/><rect x="40" y="110" width="220" height="20" fill="{CR}" {o}/>' + ''.join(f'<rect x="{x}" y="130" width="24" height="100" fill="{CR}" {o}/>' for x in (60, 115, 165, 215)) + f'<rect x="30" y="230" width="240" height="30" fill="{CR}" {o}/>',
 'taco': f'<path d="M30 200 Q30 70 150 70 Q270 70 270 200Z" fill="#F2C14E" {o}/><path d="M60 180 Q70 110 150 100 Q230 110 240 180" stroke="{V}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M80 175 Q150 120 220 175" stroke="#B3202A" stroke-width="16" fill="none" stroke-linecap="round"/>',
 'es_flag': f'<rect x="20" y="70" width="260" height="160" rx="10" fill="{M}" {o}/><rect x="20" y="70" width="260" height="40" fill="{C}"/><rect x="20" y="190" width="260" height="40" fill="{C}"/><rect x="20" y="70" width="260" height="160" rx="10" fill="none" {o}/>',
 'cn_flag': f'<rect x="20" y="70" width="260" height="160" rx="10" fill="{C}" {o}/><path d="M75 100 l9 26 h27 l-22 16 l8 26 l-22 -16 l-22 16 l8 -26 l-22 -16 h27z" fill="{M}"/>',
 'uk_flag': f'<rect x="20" y="70" width="260" height="160" rx="10" fill="#2a3a7a" {o}/><path d="M20 70 L280 230 M280 70 L20 230" stroke="{CR}" stroke-width="30"/><path d="M20 70 L280 230 M280 70 L20 230" stroke="{C}" stroke-width="10"/><path d="M150 70 V230 M20 150 H280" stroke="{CR}" stroke-width="44"/><path d="M150 70 V230 M20 150 H280" stroke="{C}" stroke-width="24"/><rect x="20" y="70" width="260" height="160" rx="10" fill="none" {o}/>',
 'airport': f'<path d="M150 30 Q165 30 165 60 V120 L265 175 V200 L165 170 V230 L195 255 V270 L150 258 L105 270 V255 L135 230 V170 L35 200 V175 L135 120 V60 Q135 30 150 30Z" fill="{CR}" {o}/>',
 'cardboard': f'<path d="M50 80 H250 V240 H50Z" fill="#C9A06A" {o}/><path d="M70 120 Q110 100 150 125 T230 120 M70 170 Q120 150 160 175 T230 170" stroke="#8a6a3a" stroke-width="8" fill="none"/>',
 'trophy': f'<path d="M95 50 H205 V120 Q205 185 150 185 Q95 185 95 120Z" fill="{M}" {o}/><path d="M95 70 H50 Q45 130 100 140 M205 70 H250 Q255 130 200 140" stroke="{K}" stroke-width="10" fill="none"/><rect x="135" y="185" width="30" height="45" fill="{M}" {o}/><rect x="95" y="230" width="110" height="35" rx="6" fill="{K}" {o}/>',
 'store_small': f'<path d="M80 130 H220 V265 H80Z" fill="{CR}" {o}/><path d="M70 130 L85 90 H215 L230 130Z" fill="{M}" {o}/><rect x="125" y="185" width="50" height="80" fill="{K}"/>'
}
NAMES = sorted(I)

_cache = {}
def sticker(name, size=200, border=10, shadow=True, rot=0):
    """Ícono como sticker: borde crema + sombra suave. Devuelve BGRA."""
    k = (name, size, border, shadow, rot)
    if k in _cache: return _cache[k]
    pad = border + 18
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size + 2 * pad}" height="{size + 2 * pad}" viewBox="{-pad * 300 / size} {-pad * 300 / size} {300 + 2 * pad * 300 / size} {300 + 2 * pad * 300 / size}">'
           f'<g transform="rotate({rot} 150 150)">{I[name]}</g></svg>')
    im = rsvg_np(svg, size + 2 * pad, size + 2 * pad)
    a = im[..., 3]
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * border + 1, 2 * border + 1))
    da = cv2.dilate(a, ker); da = cv2.GaussianBlur(da, (0, 0), 1.0)
    out = np.zeros((im.shape[0] + 14, im.shape[1] + 14, 4), np.uint8)
    if shadow:
        sh = cv2.GaussianBlur(da, (0, 0), 6); out[12:12 + sh.shape[0], 10:10 + sh.shape[1], 3] = (sh * .45).astype(np.uint8)
    base = np.zeros_like(im); base[..., :3] = (224, 241, 255); base[..., 3] = da
    blend(out, base, 0, 0); blend(out, im, 0, 0)
    _cache[k] = out
    return out

def ICO(name, x, y, size=180, t_in=.4, rot=0, anim='popbob', world=True):
    """Sticker en coordenadas 1920x1080 (centro x,y). En el mundo se escala x1.1."""
    sc = 1.1 if world else 1.0
    t = sticker(name, int(size * sc), int(10 * sc), True, rot)
    return Layer({'img': t, 'x': x * sc - t.shape[1] / 2, 'y': y * sc - t.shape[0] / 2}, t_in, anim, .4, world=world)

if __name__ == '__main__':
    tiles = [sticker(n, 160) for n in NAMES]
    cols = 9; h = max(t.shape[0] for t in tiles); w = max(t.shape[1] for t in tiles)
    rows = (len(tiles) + cols - 1) // cols
    sheet = np.zeros((rows * (h + 30), cols * w, 3), np.uint8); sheet[:] = (18, 7, 9)
    for i, (n, t) in enumerate(zip(NAMES, tiles)):
        r, c = divmod(i, cols); blend(sheet, t, c * w, r * (h + 30))
        cv2.putText(sheet, n, (c * w + 5, r * (h + 30) + h + 22), cv2.FONT_HERSHEY_SIMPLEX, .5, (200, 200, 200), 1)
    cv2.imwrite('/tmp/iconos.jpg', sheet); print(len(NAMES))
