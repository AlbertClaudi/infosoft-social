"""Render 1080x1080 Instagram posts with brand illustrations.
Usage: python3 gen_illustrated.py OUT_DIR [brand ...]
Edit POSTS below for new headlines; ILLUS holds the SVG art per brand."""
import asyncio, sys, os, base64
from playwright.async_api import async_playwright

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;font-family:'Inter',sans-serif;background:%(bg)s;color:%(fg)s;position:relative;overflow:hidden}
.art{position:absolute;right:-10px;bottom:-10px;width:620px;height:620px}
.glow{position:absolute;right:-120px;bottom:-120px;width:760px;height:760px;border-radius:50%%;background:%(accent)s;opacity:.13}
.wrap{position:absolute;left:80px;top:80px;bottom:80px;width:600px;display:flex;flex-direction:column}
.brand{font-family:'Inter Display','Inter';font-weight:800;font-size:44px;letter-spacing:-1px;display:flex;align-items:center;gap:16px}
.dot{width:22px;height:22px;border-radius:6px;background:%(accent)s}
.tag{margin-top:56px;align-self:flex-start;background:%(accent)s;color:%(tagfg)s;font-weight:700;font-size:25px;padding:12px 24px;border-radius:999px}
h1{font-family:'Inter Display','Inter';font-weight:800;font-size:%(h1size)s;line-height:1.03;letter-spacing:-2.5px;margin-top:30px}
ul{list-style:none;margin-top:38px;display:flex;flex-direction:column;gap:14px}
li{font-size:28px;font-weight:500;display:flex;gap:14px;align-items:center}
li:before{content:'';width:12px;height:12px;border-radius:50%%;background:%(accent)s;flex:none}
.foot{margin-top:auto}
.url{font-size:32px;font-weight:700;background:%(fg)s;color:%(bg)s;display:inline-block;padding:16px 28px;border-radius:14px}"""

ILLUS = {
"hyrjet": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="hyF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6A27E"/><stop offset="1" stop-color="#EE8A68"/></linearGradient></defs>
<!-- sun top left -->
<circle cx="70" cy="80" r="44" fill="#FFE9C2"/><circle cx="70" cy="80" r="28" fill="#FFD481"/>
<ellipse cx="310" cy="598" rx="300" ry="12" fill="#E9CDBA"/>
<!-- brown neighbour building, far right -->
<g transform="translate(528,330)"><rect width="82" height="264" rx="8" fill="#A9765E"/><g fill="#F3DCCB"><rect x="14" y="22" width="22" height="24" rx="4"/><rect x="46" y="22" width="22" height="24" rx="4"/><rect x="14" y="64" width="22" height="24" rx="4"/><rect x="46" y="64" width="22" height="24" rx="4"/><rect x="14" y="106" width="22" height="24" rx="4"/><rect x="46" y="106" width="22" height="24" rx="4"/><rect x="14" y="148" width="22" height="24" rx="4"/><rect x="46" y="148" width="22" height="24" rx="4"/></g></g>
<!-- apartment block, centre -->
<g transform="translate(220,170)">
 <rect x="-10" y="0" width="210" height="26" rx="10" fill="#B65A3E"/><rect x="0" y="22" width="190" height="402" rx="12" fill="url(#hyF)"/>
 <g>
  <rect x="18" y="44" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="18" y="72" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="76" y="44" width="38" height="34" rx="6" fill="#FFD27A"/><rect x="76" y="72" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="134" y="44" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="134" y="72" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="18" y="100" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="18" y="128" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="76" y="100" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="76" y="128" width="38" height="6" rx="3" fill="#E8553A"/>
  <rect x="134" y="100" width="38" height="34" rx="6" fill="#FFD27A"/><rect x="134" y="128" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="18" y="156" width="38" height="34" rx="6" fill="#FFD27A"/><rect x="18" y="184" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="76" y="156" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="76" y="184" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="134" y="156" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="134" y="184" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="18" y="212" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="18" y="240" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="76" y="212" width="38" height="34" rx="6" fill="#FFD27A"/><rect x="76" y="240" width="38" height="6" rx="3" fill="#7BBF6A"/>
  <rect x="134" y="212" width="38" height="34" rx="6" fill="#FFE4A8"/><rect x="134" y="240" width="38" height="6" rx="3" fill="#E8553A"/>
 </g>
 <!-- shop (lokal) with awning and garage door -->
 <path d="M10 284h80l-8 22H18z" fill="#E8553A"/><rect x="18" y="306" width="64" height="118" rx="4" fill="#FFE4A8"/><rect x="26" y="318" width="48" height="50" rx="4" fill="#FFF3D6"/>
 <rect x="104" y="316" width="72" height="108" rx="6" fill="#5A2F25"/><g stroke="#7A4536" stroke-width="5"><path d="M108 336h64M108 356h64M108 376h64M108 396h64"/></g>
</g>
<!-- tree -->
<g transform="translate(150,430)"><rect x="-6" y="40" width="12" height="124" rx="5" fill="#8A5A44"/><circle cx="0" cy="20" r="46" fill="#7BBF6A"/><circle cx="-26" cy="48" r="30" fill="#6AAE5A"/><circle cx="26" cy="46" r="30" fill="#8CCB7A"/></g>
<!-- bank building, top right -->
<g transform="translate(440,60)">
 <path d="M0 50 L75 10 L150 50 Z" fill="#8CA3D6"/><rect x="0" y="50" width="150" height="12" fill="#6F88C2"/>
 <g fill="#FFFFFF"><rect x="14" y="68" width="16" height="70" rx="3"/><rect x="50" y="68" width="16" height="70" rx="3"/><rect x="84" y="68" width="16" height="70" rx="3"/><rect x="120" y="68" width="16" height="70" rx="3"/></g>
 <rect x="-6" y="138" width="162" height="14" rx="4" fill="#6F88C2"/>
 <text x="75" y="44" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="22" fill="#FFFFFF">€</text>
</g>
<!-- wall calendar with circled due date, left -->
<g transform="translate(34,196) rotate(-6)">
 <rect x="6" y="8" width="150" height="170" rx="16" fill="#3B2A26" opacity=".14"/>
 <rect width="150" height="170" rx="16" fill="#FFFFFF"/>
 <rect width="150" height="42" rx="16" fill="#E8553A"/><rect y="26" width="150" height="16" fill="#E8553A"/>
 <circle cx="38" cy="-2" r="7" fill="#5A2F25"/><circle cx="112" cy="-2" r="7" fill="#5A2F25"/>
 <g fill="#F1DCCB">
  <rect x="14" y="56" width="20" height="18" rx="4"/><rect x="40" y="56" width="20" height="18" rx="4"/><rect x="66" y="56" width="20" height="18" rx="4"/><rect x="92" y="56" width="20" height="18" rx="4"/><rect x="118" y="56" width="20" height="18" rx="4"/>
  <rect x="14" y="82" width="20" height="18" rx="4"/><rect x="40" y="82" width="20" height="18" rx="4"/><rect x="66" y="82" width="20" height="18" rx="4"/><rect x="92" y="82" width="20" height="18" rx="4"/><rect x="118" y="82" width="20" height="18" rx="4"/>
  <rect x="14" y="108" width="20" height="18" rx="4"/><rect x="40" y="108" width="20" height="18" rx="4"/><rect x="66" y="108" width="20" height="18" rx="4"/><rect x="118" y="108" width="20" height="18" rx="4"/>
  <rect x="14" y="134" width="20" height="18" rx="4"/><rect x="40" y="134" width="20" height="18" rx="4"/><rect x="66" y="134" width="20" height="18" rx="4"/><rect x="92" y="134" width="20" height="18" rx="4"/>
 </g>
 <rect x="92" y="108" width="20" height="18" rx="4" fill="#E8553A"/>
 <circle cx="102" cy="117" r="17" fill="none" stroke="#E8553A" stroke-width="4"/>
</g>
<!-- mailboxes row by the tree -->
<g transform="translate(12,496) scale(.85)">
 <rect x="0" y="0" width="120" height="96" rx="8" fill="#B65A3E"/>
 <g fill="#FFE4A8"><rect x="8" y="8" width="32" height="24" rx="4"/><rect x="44" y="8" width="32" height="24" rx="4"/><rect x="80" y="8" width="32" height="24" rx="4"/>
 <rect x="8" y="36" width="32" height="24" rx="4"/><rect x="44" y="36" width="32" height="24" rx="4"/><rect x="80" y="36" width="32" height="24" rx="4"/>
 <rect x="8" y="64" width="32" height="24" rx="4"/><rect x="44" y="64" width="32" height="24" rx="4"/><rect x="80" y="64" width="32" height="24" rx="4"/></g>
 <g fill="#5A2F25"><rect x="16" y="18" width="16" height="4" rx="2"/><rect x="52" y="18" width="16" height="4" rx="2"/><rect x="88" y="18" width="16" height="4" rx="2"/><rect x="16" y="46" width="16" height="4" rx="2"/><rect x="52" y="46" width="16" height="4" rx="2"/><rect x="88" y="46" width="16" height="4" rx="2"/><rect x="16" y="74" width="16" height="4" rx="2"/><rect x="52" y="74" width="16" height="4" rx="2"/><rect x="88" y="74" width="16" height="4" rx="2"/></g>
</g>
<!-- payment request card with due date, bottom right -->
<g transform="translate(392,432) rotate(4)">
 <rect x="5" y="7" width="186" height="96" rx="18" fill="#3B2A26" opacity=".12"/>
 <rect width="186" height="96" rx="18" fill="#FFFFFF"/>
 <circle cx="40" cy="48" r="24" fill="#E8553A"/>
 <text x="40" y="57" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="26" fill="#FFFFFF">€</text>
 <g fill="#E9CDBA"><rect x="78" y="28" width="86" height="10" rx="5"/><rect x="78" y="46" width="64" height="8" rx="4"/></g>
 <rect x="78" y="62" width="50" height="12" rx="6" fill="#FFD27A"/><circle cx="146" cy="68" r="9" fill="none" stroke="#E8553A" stroke-width="3"/><path d="M146 63v5h4" stroke="#E8553A" stroke-width="2.5" fill="none" stroke-linecap="round"/>
</g>
<!-- envelopes flying to the building -->
<g transform="translate(188,118) rotate(-12)"><rect width="56" height="38" rx="6" fill="#FFFFFF" stroke="#E8553A" stroke-width="3"/><path d="M3 4 L28 22 L53 4" stroke="#E8553A" stroke-width="3" fill="none" stroke-linejoin="round"/></g>
<g transform="translate(150,152) rotate(-20) scale(.6)"><rect width="56" height="38" rx="6" fill="#FFFFFF" stroke="#E8553A" stroke-width="3"/><path d="M3 4 L28 22 L53 4" stroke="#E8553A" stroke-width="3" fill="none" stroke-linejoin="round"/></g>
</svg>""",
"krehu": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- phone with booking slots -->
<g transform="translate(190,40)">
 <rect x="0" y="0" width="240" height="440" rx="36" fill="#2F2B27"/>
 <rect x="14" y="40" width="212" height="370" rx="14" fill="#FAF7F2"/>
 <rect x="90" y="16" width="60" height="10" rx="5" fill="#57504A"/>
 <rect x="30" y="58" width="180" height="34" rx="8" fill="#B4532A"/>
 <g fill="#E9E1D3"><rect x="30" y="108" width="84" height="40" rx="8"/><rect x="126" y="108" width="84" height="40" rx="8"/>
 <rect x="30" y="160" width="84" height="40" rx="8"/><rect x="30" y="212" width="84" height="40" rx="8"/><rect x="126" y="212" width="84" height="40" rx="8"/>
 <rect x="126" y="264" width="84" height="40" rx="8"/><rect x="30" y="316" width="84" height="40" rx="8"/></g>
 <rect x="126" y="160" width="84" height="40" rx="8" fill="#1C1917"/>
 <path d="M150 180 l10 10 l22 -22" fill="none" stroke="#B4532A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
 <rect x="30" y="264" width="84" height="40" rx="8" fill="#1C1917"/>
 <path d="M54 284 l10 10 l22 -22" fill="none" stroke="#B4532A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<!-- barber pole -->
<g transform="translate(40,160)">
 <rect x="20" y="0" width="70" height="24" rx="10" fill="#B8B0A4"/>
 <rect x="28" y="24" width="54" height="300" fill="#FAF7F2"/>
 <g fill="#C8423B"><path d="M28 24 L82 64 L82 104 L28 64 Z"/><path d="M28 124 L82 164 L82 204 L28 164 Z"/><path d="M28 224 L82 264 L82 304 L28 264 Z"/></g>
 <g fill="#2F5DA8"><path d="M28 74 L82 114 L82 134 L28 94 Z"/><path d="M28 174 L82 214 L82 234 L28 194 Z"/></g>
 <rect x="20" y="324" width="70" height="24" rx="10" fill="#B8B0A4"/>
</g>
<!-- scissors -->
<g transform="translate(470,330) rotate(-30)">
 <path d="M0 0 L95 -18 L100 -8 Z" fill="#C9CED4"/><path d="M0 0 L95 18 L100 8 Z" fill="#AEB4BB"/>
 <circle cx="-30" cy="-26" r="24" fill="none" stroke="#B4532A" stroke-width="12"/>
 <circle cx="-30" cy="26" r="24" fill="none" stroke="#B4532A" stroke-width="12"/>
 <circle cx="0" cy="0" r="7" fill="#57504A"/>
</g>
<!-- comb -->
<g transform="translate(330,520) rotate(-8)">
 <rect x="0" y="0" width="230" height="34" rx="12" fill="#B4532A"/>
 <g fill="#B4532A"><rect x="10" y="28" width="9" height="46" rx="4"/><rect x="28" y="28" width="9" height="46" rx="4"/><rect x="46" y="28" width="9" height="46" rx="4"/><rect x="64" y="28" width="9" height="46" rx="4"/><rect x="82" y="28" width="9" height="46" rx="4"/><rect x="100" y="28" width="9" height="46" rx="4"/><rect x="118" y="28" width="9" height="46" rx="4"/><rect x="136" y="28" width="9" height="46" rx="4"/><rect x="154" y="28" width="9" height="46" rx="4"/><rect x="172" y="28" width="9" height="46" rx="4"/><rect x="190" y="28" width="9" height="46" rx="4"/><rect x="208" y="28" width="9" height="46" rx="4"/></g>
</g>
</svg>""",
"tapline": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- conical fermenter -->
<g transform="translate(330,30)">
 <rect x="0" y="0" width="200" height="300" rx="30" fill="#B8C0C8"/>
 <path d="M0 270 L200 270 L120 400 L80 400 Z" fill="#9AA3AD"/>
 <rect x="85" y="400" width="30" height="40" rx="6" fill="#6E7781"/>
 <rect x="20" y="30" width="22" height="220" rx="11" fill="#fff" opacity=".35"/>
 <g stroke="#6E7781" stroke-width="10"><line x1="20" y1="300" x2="-10" y2="460"/><line x1="180" y1="300" x2="210" y2="460"/></g>
 <circle cx="140" cy="90" r="26" fill="#1B1410"/><circle cx="140" cy="90" r="16" fill="#FBF3E4"/>
 <line x1="140" y1="90" x2="150" y2="80" stroke="#1B1410" stroke-width="4" stroke-linecap="round"/>
 <rect x="60" y="150" width="80" height="34" rx="8" fill="#F2A541"/>
</g>
<!-- crate of bottles -->
<g transform="translate(30,380)">
 <g fill="#5B2C0E">
  <rect x="30" y="0" width="34" height="110" rx="10"/><rect x="40" y="-40" width="14" height="50" rx="5"/>
  <rect x="90" y="0" width="34" height="110" rx="10"/><rect x="100" y="-40" width="14" height="50" rx="5"/>
  <rect x="150" y="0" width="34" height="110" rx="10"/><rect x="160" y="-40" width="14" height="50" rx="5"/>
  <rect x="210" y="0" width="34" height="110" rx="10"/><rect x="220" y="-40" width="14" height="50" rx="5"/>
 </g>
 <g fill="#F2A541"><rect x="38" y="-46" width="18" height="10" rx="3"/><rect x="98" y="-46" width="18" height="10" rx="3"/><rect x="158" y="-46" width="18" height="10" rx="3"/><rect x="218" y="-46" width="18" height="10" rx="3"/></g>
 <rect x="0" y="60" width="280" height="150" rx="14" fill="#C48A52"/>
 <rect x="0" y="60" width="280" height="22" rx="8" fill="#A8713E"/>
 <rect x="100" y="120" width="80" height="40" rx="10" fill="#1B1410" opacity=".55"/>
</g>
<!-- hop cone -->
<g transform="translate(70,90)">
 <path d="M60 0 C40 20 40 40 60 50 C80 40 80 20 60 0Z" fill="#7CB342"/>
 <path d="M60 30 C30 50 30 80 60 95 C90 80 90 50 60 30Z" fill="#8BC34A"/>
 <path d="M60 70 C35 90 35 120 60 135 C85 120 85 90 60 70Z" fill="#7CB342"/>
 <path d="M60 0 q-10 -30 30 -40" stroke="#558B2F" stroke-width="6" fill="none"/>
</g>
<!-- can -->
<g transform="translate(200,200)">
 <rect x="0" y="0" width="90" height="160" rx="14" fill="#F2A541"/>
 <rect x="0" y="0" width="90" height="16" rx="6" fill="#D0D6DC"/><rect x="0" y="144" width="90" height="16" rx="6" fill="#D0D6DC"/>
 <path d="M20 60 h50 M20 80 h36" stroke="#1B1410" stroke-width="8" stroke-linecap="round"/>
 <rect x="12" y="24" width="10" height="110" rx="5" fill="#fff" opacity=".3"/>
</g>
</svg>""",

"winery": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- grape leaf -->
<g transform="translate(420,40)">
 <path d="M80 0 C120 30 160 20 170 60 C140 70 150 100 170 120 C130 130 120 150 100 180 C90 150 70 150 40 170 C40 130 20 120 0 100 C30 90 30 60 10 40 C50 40 60 20 80 0Z" fill="#7BA23F"/>
 <path d="M90 175 L85 40 M88 110 L140 70 M88 120 L35 80" stroke="#5E7F2E" stroke-width="5" fill="none" stroke-linecap="round"/>
</g>
<!-- bottle lying on side -->
<g transform="translate(40,450) rotate(-12)">
 <path d="M0 30 Q0 0 30 0 L300 0 C340 0 360 18 380 18 L460 18 L460 62 L380 62 C360 62 340 80 300 80 L30 80 Q0 80 0 50Z" fill="#1E5A3A"/>
 <rect x="460" y="14" width="34" height="52" rx="6" fill="#B0254A"/>
 <rect x="90" y="6" width="150" height="68" rx="8" fill="#F6EBDD"/>
 <rect x="110" y="26" width="110" height="10" rx="5" fill="#7A1630"/><rect x="125" y="46" width="80" height="8" rx="4" fill="#7A1630" opacity=".6"/>
 <rect x="20" y="12" width="250" height="10" rx="5" fill="#fff" opacity=".18"/>
</g>
<!-- two glasses toasting -->
<g transform="translate(110,120) rotate(-10)">
 <path d="M0 0 L150 0 C155 110 125 170 75 175 C25 170 -5 110 0 0Z" fill="#FFFFFF" opacity=".22"/>
 <path d="M5 60 L145 60 C142 135 115 170 75 172 C35 170 8 135 5 60Z" fill="#B0254A"/>
 <ellipse cx="75" cy="60" rx="70" ry="11" fill="#C93A61"/>
 <rect x="68" y="174" width="14" height="120" fill="#FFFFFF" opacity=".35"/>
 <ellipse cx="75" cy="298" rx="60" ry="12" fill="#FFFFFF" opacity=".35"/>
</g>
<g transform="translate(290,110) rotate(12)">
 <path d="M0 0 L150 0 C155 110 125 170 75 175 C25 170 -5 110 0 0Z" fill="#FFFFFF" opacity=".22"/>
 <path d="M5 60 L145 60 C142 135 115 170 75 172 C35 170 8 135 5 60Z" fill="#E8B4C0"/>
 <ellipse cx="75" cy="60" rx="70" ry="11" fill="#F2CCD5"/>
 <rect x="68" y="174" width="14" height="120" fill="#FFFFFF" opacity=".35"/>
 <ellipse cx="75" cy="298" rx="60" ry="12" fill="#FFFFFF" opacity=".35"/>
</g>
<!-- sparkle -->
<g fill="#F6EBDD"><path d="M290 70 l8 22 l22 8 l-22 8 l-8 22 l-8 -22 l-22 -8 l22 -8z"/><circle cx="250" cy="50" r="6"/><circle cx="340" cy="45" r="5"/></g>
<!-- small grape bunch + cork -->
<g transform="translate(460,280) scale(.7)">
 <g fill="#6A1B4D"><circle cx="40" cy="0" r="24"/><circle cx="85" cy="0" r="24"/><circle cx="130" cy="0" r="24"/>
 <circle cx="62" cy="40" r="24"/><circle cx="108" cy="40" r="24"/><circle cx="85" cy="80" r="24"/></g>
 <g fill="#fff" opacity=".3"><circle cx="32" cy="-8" r="6"/><circle cx="77" cy="-8" r="6"/><circle cx="54" cy="32" r="6"/></g>
 <path d="M85 -24 q5 -30 30 -36" stroke="#6B8E23" stroke-width="7" fill="none"/>
</g>
<g transform="translate(500,420) rotate(20)"><rect width="40" height="70" rx="8" fill="#C9A27A"/><ellipse cx="20" cy="0" rx="20" ry="7" fill="#B08560"/></g>
</svg>""",

"vetario": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- appointment calendar -->
<g transform="translate(370,40) rotate(-5)">
 <rect width="220" height="210" rx="20" fill="#F4F8F7"/>
 <rect width="220" height="54" rx="20" fill="#3DD6B5"/><rect y="34" width="220" height="20" fill="#3DD6B5"/>
 <rect x="44" y="-16" width="14" height="36" rx="7" fill="#0E2A2F"/><rect x="162" y="-16" width="14" height="36" rx="7" fill="#0E2A2F"/>
 <g fill="#B8C7C4"><rect x="24" y="76" width="34" height="30" rx="6"/><rect x="70" y="76" width="34" height="30" rx="6"/><rect x="116" y="76" width="34" height="30" rx="6"/><rect x="162" y="76" width="34" height="30" rx="6"/>
 <rect x="24" y="118" width="34" height="30" rx="6"/><rect x="116" y="118" width="34" height="30" rx="6"/><rect x="162" y="118" width="34" height="30" rx="6"/>
 <rect x="24" y="160" width="34" height="30" rx="6"/><rect x="70" y="160" width="34" height="30" rx="6"/><rect x="116" y="160" width="34" height="30" rx="6"/></g>
 <rect x="70" y="118" width="34" height="30" rx="6" fill="#E2445C"/>
 <path d="M77 133 l8 8 l13 -15" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<!-- dog -->
<g transform="translate(60,210)">
 <path d="M70 60 C20 60 0 150 20 230 C40 260 80 240 90 200 Z" fill="#8A5A36"/>
 <path d="M290 60 C340 60 360 150 340 230 C320 260 280 240 270 200 Z" fill="#8A5A36"/>
 <ellipse cx="180" cy="160" rx="125" ry="130" fill="#C98B5A"/>
 <ellipse cx="180" cy="235" rx="78" ry="62" fill="#F1D2B0"/>
 <ellipse cx="130" cy="140" rx="17" ry="20" fill="#1B1B1B"/><ellipse cx="230" cy="140" rx="17" ry="20" fill="#1B1B1B"/>
 <circle cx="136" cy="133" r="6" fill="#fff"/><circle cx="236" cy="133" r="6" fill="#fff"/>
 <ellipse cx="180" cy="205" rx="30" ry="22" fill="#1B1B1B"/>
 <path d="M180 227 v16 M180 243 q-22 18 -40 2 M180 243 q22 18 40 2" stroke="#1B1B1B" stroke-width="5" fill="none" stroke-linecap="round"/>
 <path d="M166 258 q14 40 28 0 Z" fill="#E86F7E"/>
</g>
<!-- stethoscope -->
<g fill="none" stroke="#3DD6B5" stroke-width="12" stroke-linecap="round">
 <path d="M400 330 C400 430 430 480 490 480 C550 480 570 430 570 380"/>
 <path d="M400 330 v-30 M570 380 v-80"/>
</g>
<circle cx="400" cy="292" r="12" fill="#B8C7C4"/><circle cx="570" cy="292" r="12" fill="#B8C7C4"/>
<g transform="translate(490,480)"><path d="M0 0 v50" stroke="#3DD6B5" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="78" r="34" fill="#B8C7C4"/><circle cx="0" cy="78" r="20" fill="#F4F8F7"/></g>
<!-- vet cross badge -->
<g transform="translate(40,50)">
 <circle cx="50" cy="50" r="50" fill="#E2445C"/>
 <rect x="40" y="20" width="20" height="60" rx="5" fill="#fff"/><rect x="20" y="40" width="60" height="20" rx="5" fill="#fff"/>
</g>
<!-- paw prints -->
<g fill="#3DD6B5" opacity=".75">
 <g transform="translate(200,70) rotate(20)"><ellipse cx="30" cy="40" rx="24" ry="20"/><circle cx="8" cy="12" r="9"/><circle cx="24" cy="2" r="9"/><circle cx="40" cy="2" r="9"/><circle cx="54" cy="14" r="9"/></g>
 <g transform="translate(290,20) rotate(30) scale(.7)"><ellipse cx="30" cy="40" rx="24" ry="20"/><circle cx="8" cy="12" r="9"/><circle cx="24" cy="2" r="9"/><circle cx="40" cy="2" r="9"/><circle cx="54" cy="14" r="9"/></g>
</g>
</svg>""",

"invall": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- growing bar chart -->
<g transform="translate(340,50)">
 <rect width="250" height="230" rx="22" fill="#FFFFFF"/>
 <g fill="#2A6FDB"><rect x="30" y="150" width="34" height="50" rx="6"/><rect x="80" y="120" width="34" height="80" rx="6"/><rect x="130" y="90" width="34" height="110" rx="6"/></g>
 <rect x="180" y="50" width="34" height="150" rx="6" fill="#FCA311"/>
 <path d="M40 120 L95 90 L145 62 L200 28" stroke="#2BB673" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path d="M186 22 L206 24 L200 44" stroke="#2BB673" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<!-- stock boxes -->
<g transform="translate(40,330)">
 <g><rect x="0" y="120" width="160" height="140" rx="8" fill="#D9A066"/><rect x="66" y="120" width="28" height="140" fill="#C48A52"/></g>
 <g><rect x="170" y="120" width="160" height="140" rx="8" fill="#E0AC75"/><rect x="236" y="120" width="28" height="140" fill="#C48A52"/></g>
 <g><rect x="85" y="-10" width="160" height="130" rx="8" fill="#E0AC75"/><rect x="151" y="-10" width="28" height="130" fill="#C48A52"/></g>
 <g fill="#14213D" opacity=".7"><rect x="14" y="230" width="40" height="8" rx="4"/><rect x="184" y="230" width="40" height="8" rx="4"/><rect x="99" y="92" width="40" height="8" rx="4"/></g>
</g>
<!-- project / offer sheet with signature -->
<g transform="translate(60,40) rotate(-6)">
 <rect width="220" height="270" rx="16" fill="#FFFFFF"/>
 <rect x="24" y="26" width="90" height="16" rx="8" fill="#14213D"/>
 <g fill="#D8D2C4"><rect x="24" y="64" width="170" height="10" rx="5"/><rect x="24" y="86" width="150" height="10" rx="5"/><rect x="24" y="108" width="170" height="10" rx="5"/><rect x="24" y="130" width="110" height="10" rx="5"/></g>
 <path d="M30 210 c20 -40 35 20 55 -10 s25 -30 40 5 s30 -10 60 -15" stroke="#2A6FDB" stroke-width="5" fill="none" stroke-linecap="round"/>
 <rect x="24" y="226" width="170" height="4" rx="2" fill="#14213D" opacity=".4"/>
</g>
<!-- coins -->
<g transform="translate(450,440)">
 <g fill="#F0A800"><ellipse cx="70" cy="120" rx="70" ry="20"/><rect x="0" y="30" width="140" height="90"/></g>
 <ellipse cx="70" cy="30" rx="70" ry="20" fill="#FCA311"/>
 <g stroke="#14213D" stroke-width="3" opacity=".3"><line x1="0" y1="60" x2="140" y2="60"/><line x1="0" y1="90" x2="140" y2="90"/></g>
 <text x="70" y="42" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#14213D">€</text>
</g>
</svg>""",

"ontexi": """<svg viewBox="0 0 620 620" xmlns="http://www.w3.org/2000/svg">
<!-- tower crane -->
<g>
 <rect x="80" y="70" width="34" height="420" fill="#FFC233"/>
 <g stroke="#1F2933" stroke-width="5" opacity=".55">
  <line x1="80" y1="110" x2="114" y2="150"/><line x1="114" y1="150" x2="80" y2="190"/><line x1="80" y1="190" x2="114" y2="230"/><line x1="114" y1="230" x2="80" y2="270"/><line x1="80" y1="270" x2="114" y2="310"/><line x1="114" y1="310" x2="80" y2="350"/><line x1="80" y1="350" x2="114" y2="390"/><line x1="114" y1="390" x2="80" y2="430"/><line x1="80" y1="430" x2="114" y2="470"/>
 </g>
 <rect x="20" y="56" width="440" height="24" rx="4" fill="#FFC233"/>
 <rect x="20" y="80" width="50" height="40" rx="4" fill="#9AA3AD"/>
 <rect x="96" y="30" width="6" height="30" fill="#FFC233"/>
 <path d="M99 30 L20 60 M99 30 L440 60" stroke="#FFC233" stroke-width="4"/>
 <line x1="370" y1="80" x2="370" y2="200" stroke="#9AA3AD" stroke-width="4"/>
 <path d="M362 200 h16 v10 q0 18 -12 18" stroke="#9AA3AD" stroke-width="5" fill="none"/>
 <rect x="310" y="226" width="120" height="30" rx="4" fill="#C8553D"/>
</g>
<!-- clock -->
<g transform="translate(330,280)">
 <circle cx="110" cy="110" r="110" fill="#F7F7F2"/>
 <circle cx="110" cy="110" r="92" fill="none" stroke="#FFC233" stroke-width="10"/>
 <g fill="#1F2933"><rect x="105" y="30" width="10" height="20" rx="3"/><rect x="105" y="170" width="10" height="20" rx="3"/><rect x="30" y="105" width="20" height="10" rx="3"/><rect x="170" y="105" width="20" height="10" rx="3"/></g>
 <line x1="110" y1="110" x2="150" y2="86" stroke="#1F2933" stroke-width="10" stroke-linecap="round"/>
 <line x1="110" y1="110" x2="160" y2="140" stroke="#E2445C" stroke-width="7" stroke-linecap="round"/>
 <circle cx="110" cy="110" r="11" fill="#1F2933"/>
</g>
<!-- bricks -->
<g fill="#C8553D">
 <rect x="0" y="520" width="110" height="42" rx="4"/><rect x="116" y="520" width="110" height="42" rx="4"/><rect x="232" y="520" width="110" height="42" rx="4"/>
 <rect x="58" y="568" width="110" height="42" rx="4"/><rect x="174" y="568" width="110" height="42" rx="4"/><rect x="290" y="568" width="110" height="42" rx="4"/>
</g>
<!-- hard hat -->
<g transform="translate(140,400) scale(.62)">
 <path d="M30 120 C30 40 90 0 160 0 C230 0 290 40 290 120 Z" fill="#FFC233"/>
 <rect x="0" y="115" width="330" height="34" rx="17" fill="#F0A800"/>
 <rect x="140" y="-6" width="40" height="126" rx="12" fill="#F0A800"/>
</g>
<!-- wrench -->
<g transform="translate(470,520) rotate(-35)">
 <rect x="0" y="-10" width="130" height="20" rx="10" fill="#9AA3AD"/>
 <circle cx="0" cy="0" r="26" fill="#9AA3AD"/><rect x="-30" y="-8" width="30" height="16" fill="#1F2933"/>
</g>
</svg>""",
}

POSTS = {
 "vetario": dict(design="10-kartela-pacientit.png",photo="kitten.jpg",bg="#0E2A2F",fg="#F4F8F7",accent="#3DD6B5",tagfg="#0E2A2F",name="Vetario",
   tag="Për klinikat veterinare",
   head="Më pak letra.<br>Më shumë<br>kujdes.", h1size="70px",
   items=["Pacientët dhe pronarët","Terminet e ditës","Faturat","Raportet"], url="vetario.ca"),
 "invall": dict(design="09-pagat.png",design_colors=dict(bg="#0A3329",fg="#FFFFFF",accent="#4FE0B5",tagfg="#0A3329"),photo="calculator-receipts.jpg",bg="#F5F3EE",fg="#14213D",accent="#FCA311",tagfg="#14213D",name="Invall",
   tag="Provoje 14 ditë FALAS",
   head="Pagat, banka,<br>pagesat.<br>Në rregull.", h1size="70px",
   items=["Pagat","Banka dhe pagesat","Shpenzimet","TVSH dhe raportet"], url="invall.ca"),
 "ontexi": dict(photo="hardhat.jpg",bg="#1F2933",fg="#F7F7F2",accent="#FFC233",tagfg="#1F2933",name="Ontexi",
   tag="New year, one platform",
   head="Start 2027<br>on solid<br>ground.", h1size="74px",
   items=["All-in-one business platform","Crew clock in / clock out","Hours tracked per worker","For Canadian construction"], url="canada.infosofttech.ca"),
 "tapline": dict(photo="pour-wood-taps.jpg",bg="#1B1410",fg="#FBF3E4",accent="#F2A541",tagfg="#1B1410",name="TapLine",
   tag="Brewery management, Canada",
   head="Every pint<br>has a back<br>office.", h1size="76px",
   items=["Staff in one place","Production on track","Deliveries organised","CA$29/month or CA$290/year"], url="tapline.ca"),
 "winery": dict(photo="tanks.jpg",bg="#3A0F1E",fg="#FBF1F3",accent="#E8B4C0",tagfg="#3A0F1E",name="Winery Suite",
   tag="The all-in-one winery platform",
   head="A calmer<br>season starts<br>here.", h1size="74px",
   items=["Everything in one platform","Start with 90 days free","Then CA$30/month","Or CA$300/year"], url="winery.infosofttech.ca"),
 "krehu": dict(photo="brown-chairs.jpg",bg="#17130F",fg="#FAF7F2",accent="#B4532A",tagfg="#FAF7F2",name="Krehu",
   tag="Fillimi me Krehu",
   head="Gati për<br>rreth 5<br>minuta.", h1size="82px",
   items=["Shto shërbimet dhe çmimet","Shto punëtorët dhe oraret","Ndaje linkun e rezervimit","14 ditë falas, pa kartelë"], url="krehu.com"),
 "hyrjet": dict(style="illus",bg="#FFEFE1",fg="#3B2A26",accent="#E8553A",tagfg="#FFFFFF",name="Hyrjet",logo="hyrjet-logo.png",
   tag="Kërkesa e pagesës me afat",
   head="Një kërkesë.<br>Gjithë<br>hyrja.", h1size="80px",
   items=["Kërkesë pagese me afat","Për gjithë hyrjen njëherësh","Borxhi llogaritet vetë","Bilanci në portalin e banorit"], url="hyrjet.com"),
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def brand_html(k, v, height):
    """Logo image if POSTS[k]['logo'] is set (file in assets/logos/<brand>/), else dot + name."""
    if v.get("logo"):
        f = os.path.join(ROOT, "assets", "logos", k, v["logo"])
        data = base64.b64encode(open(f, "rb").read()).decode()
        return f'<img src="data:image/png;base64,{data}" style="height:{height}px;display:block" alt="{v["name"]}">'
    return f'<span class="dot"></span>{v["name"]}'

HTML = """<html><head><style>%(css)s</style></head><body>
<div class="glow"></div><div class="art">%(art)s</div>
<div class="wrap"><div class="brand">%(brandhtml)s</div>
<div class="tag">%(tag)s</div><h1>%(head)s</h1><ul>%(items)s</ul>
<div class="foot"><div class="url">%(url)s →</div></div></div></body></html>"""

async def main(out, brands):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1080})
        for k in brands:
            v = dict(POSTS[k]); v.setdefault("h1size","76px"); v["css"] = CSS % v; v["art"] = ILLUS[k]
            v["items"] = "".join(f"<li>{i}</li>" for i in v["items"]); v["brandhtml"] = brand_html(k, v, 64)
            await pg.set_content(HTML % v)
            await pg.screenshot(path=f"{out}/{k}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2:] or list(POSTS)))
