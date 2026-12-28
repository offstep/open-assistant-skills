#!/usr/bin/env python3
"""Contrôle une page à 390 px : erreurs JS, débordement, images cassées, emojis, petits boutons. Nécessite Playwright."""
import re, sys
from playwright.sync_api import sync_playwright

if len(sys.argv)<2: sys.exit("usage : verifier_boutique.py URL [capture.png]")
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":390,"height":844}); erreurs=[]
    g.on("pageerror",lambda e:erreurs.append(str(e)))
    g.goto(sys.argv[1]); g.wait_for_timeout(2500)
    h=g.evaluate("document.body.scrollHeight")
    for y in range(0,h,600): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(80)
    g.wait_for_timeout(800)
    r=g.evaluate("""()=>({large:document.documentElement.scrollWidth,
      cassees:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),
      petits:[...document.querySelectorAll('button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.width<32||r.height<32)}).length,
      texte:document.body.innerText})""")
    g.screenshot(path=sys.argv[2] if len(sys.argv)>2 else "capture.png",full_page=True); b.close()
pb=[]
if erreurs: pb.append(f"Erreurs JS : {erreurs[:3]}")
if r["large"]>390: pb.append(f"Débordement horizontal : {r['large']} px")
if r["cassees"]: pb.append(f"Images cassées : {r['cassees'][:3]}")
if r["petits"]: pb.append(f"Boutons de moins de 32 px : {r['petits']}")
if re.search("[\U0001F300-\U0001FAFF]",r["texte"]): pb.append("Emojis dans l'interface")
print("\n".join(pb) or "Aucun problème détecté (regarder aussi la capture).")
sys.exit(1 if pb else 0)
