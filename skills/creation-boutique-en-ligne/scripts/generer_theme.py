#!/usr/bin/env python3
"""Propose un thème éloigné de ceux déjà enregistrés (bibliothèque standard seulement)."""
import argparse, colorsys, json, pathlib, random, sys

AXES = {
 "accueil": ["bannière plein écran","grille magazine","vitrine à une pièce","mosaïque de catégories","défilé vidéo"],
 "carte": ["photo pleine avec étiquette","bord fin","ticket découpé","polaroïd","liste horizontale"],
 "navigation": ["barre flottante","onglets collés","bouton rond","en-tête à catégories"],
 "formes": ["angles vifs","arrondi 8 px","très arrondi","arches","coupes en biais"],
 "titres": ["Archivo","Fraunces","Bebas Neue","Nunito","Space Mono","DM Serif Display","Syne"],
 "matiere": ["aplats","verre","grain papier","ombres nettes","contours"],
 "mouvement": ["carrousel 3D","parallaxe légère","cascade","presque aucun"],
}
TEINTES = {"mode":(0,360),"beaute":(300,400),"alimentaire":(10,130),"tech":(190,280),"maison":(20,170),"bijoux":(250,420)}

def hexa(h,l,s): return "#%02x%02x%02x" % tuple(round(v*255) for v in colorsys.hls_to_rgb((h%360)/360,l,s))
def lum(c):
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)]
    v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v]
    return .2126*v[0]+.7152*v[1]+.0722*v[2]
def contraste(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True); return (x+.05)/(y+.05)
def ecart(a,b):
    d=abs(a-b)%360; return min(d,360-d)

def proposer(secteur, rng):
    h=rng.uniform(*TEINTES[secteur])%360
    sombre=rng.random()<.3
    fond=hexa(h+rng.choice([0,30,180]),.08 if sombre else .96,.2)
    texte=hexa(h,.95 if sombre else .09,.15)
    l=.68 if sombre else .42
    accent=hexa(h,l,.62)
    sur=max(("#ffffff","#111111"),key=lambda c:contraste(c,accent))
    return {"teinte":round(h),"couleurs":{"fond":fond,"texte":texte,"accent":accent,"sur_accent":sur},
            **{k:rng.choice(v) for k,v in AXES.items()}}

def assez_different(t, anciens, seul):
    if contraste(t["couleurs"]["texte"],t["couleurs"]["fond"])<7 or contraste(t["couleurs"]["sur_accent"],t["couleurs"]["accent"])<4.5: return False
    for i,a in enumerate(reversed(anciens)):  # du plus récent au plus ancien
        if sum(t[k]!=a[k] for k in AXES)<(5 if i<4 else 3): return False
        if i<4 and t["accueil"]==a["accueil"]: return False
        if i<8 and ecart(t["teinte"],a["teinte"])<seul: return False
    return True

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--nom",required=True); p.add_argument("--secteur",default="mode",choices=TEINTES)
    p.add_argument("--registre",default="themes.json"); p.add_argument("--graine",type=int)
    a=p.parse_args()
    f=pathlib.Path(a.registre)
    reg=json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    anciens=[t for t in reg if t["nom"]!=a.nom]
    rng=random.Random(a.graine)
    # Comparaison à tout le registre ; l'écart de teinte se relâche si besoin.
    for seuil in (50,35,25,10):
        for _ in range(4000):
            t=proposer(a.secteur,rng)
            if assez_different(t,anciens,seuil):
                t={"nom":a.nom,"secteur":a.secteur,**t}
                f.write_text(json.dumps(anciens+[t],ensure_ascii=False,indent=2),encoding="utf-8")
                print(json.dumps(t,ensure_ascii=False,indent=2)); return
    sys.exit("Aucun thème assez différent : composer à la main avec references/identite.md.")

if __name__=="__main__": main()
