#!/usr/bin/env python3
"""Sélectionne les modules d'une boutique, vérifie leur compatibilité et assemble une démo vanilla."""
import argparse, json, pathlib, shutil, sys
from bibliotheque import RACINE, charger

ORDRES = {
    "plein-ecran": ["hero", "promo-banner", "category-section", "product-grid", "editorial", "media-carousel", "testimonials", "faq"],
    "magazine": ["hero", "editorial", "product-grid", "promo-banner", "category-section", "media-carousel", "testimonials", "faq"],
    "piece-unique": ["hero", "product-grid", "media-carousel", "editorial", "category-section", "promo-banner", "testimonials", "faq"],
    "mosaique": ["category-section", "hero", "product-grid", "promo-banner", "editorial", "media-carousel", "testimonials", "faq"],
    "video": ["hero", "media-carousel", "category-section", "editorial", "product-grid", "promo-banner", "testimonials", "faq"],
}


def composer(demande, modules):
    erreurs, choix = [], {}
    stack = demande.get("stack")
    if not stack:
        erreurs.append("'stack' manquant : lire le dépôt avant de composer.")
    for item in demande.get("modules", []):
        item = {"id": item} if isinstance(item, str) else dict(item)
        if item.get("id") not in modules:
            erreurs.append(f"module inconnu : {item.get('id')}")
            continue
        choix[item["id"]] = item
    ajoutes, pile = [], list(choix)
    while pile:
        for dep in modules[pile.pop()]["requires"]:
            if dep not in modules:
                erreurs.append(f"dépendance déclarée introuvable : {dep}")
            elif dep not in choix:
                choix[dep] = {"id": dep}
                ajoutes.append(dep)
                pile.append(dep)

    # Seules les intégrations réellement codées peuvent fournir une capacité.
    capacites = set(demande.get("capabilities", []))
    for module_id in choix:
        module = modules[module_id]
        if module["layer"] == "integrations" and module["maturity"] == "implemented":
            capacites.update(module["provides"])

    theme = demande.get("theme") or {}
    par_theme = {"hero": theme.get("accueil"), "product-card": theme.get("carte"), "header-nav": theme.get("navigation")}
    a_construire = []
    for module_id, item in choix.items():
        module = modules[module_id]
        if module["maturity"] != "implemented":
            a_construire.append(module_id)
        for capability in module["requires_capabilities"]:
            if capability not in capacites:
                erreurs.append(f"{module_id} : capacité absente ou non vérifiée '{capability}'")
        for conflict in module["conflicts"]:
            if conflict in choix:
                erreurs.append(f"{module_id} est incompatible avec {conflict}")
        if stack and "any" not in module["stacks"] and stack not in module["stacks"]:
            erreurs.append(f"{module_id} : non prévu pour la pile {stack}")
        item["variant"] = item.get("variant") or (par_theme.get(module_id) if par_theme.get(module_id) in module["variants"] else module["variants"][0])
        if item["variant"] not in module["variants"]:
            erreurs.append(f"{module_id} : variante inconnue '{item['variant']}' ({', '.join(module['variants'])})")
        item["props"] = item.get("props") or {}
        unknown = set(item["props"]) - set(module["props"])
        if unknown:
            erreurs.append(f"{module_id} : propriétés inconnues {sorted(unknown)}")
        if module["layer"] == "features":
            for name, prop in module["props"].items():
                if prop["required"] and name not in item["props"] and name != "zones":
                    erreurs.append(f"{module_id} : propriété obligatoire '{name}'")
        for need, count in module.get("needs", {}).items():
            available = sum(need in modules[other]["provides"] and modules[other]["maturity"] == "implemented" for other in choix)
            if available < count:
                erreurs.append(f"{module_id} : il faut {count} module(s) implémenté(s) fournissant '{need}'")
    return {"name": demande.get("name", "Boutique"), "stack": stack, "currency": demande.get("currency", "FCFA"),
            "home": ORDRES.get(theme.get("accueil"), ORDRES["plein-ecran"]), "modules": list(choix.values()),
            "added_dependencies": ajoutes, "to_build": a_construire, "errors": erreurs}


def assembler(plan, theme, donnees, sortie, demo):
    if plan["stack"] != "vanilla":
        sys.exit("L'assemblage automatique ne couvre que la pile vanilla ; suivre le plan dans la pile existante.")
    sortie.mkdir(parents=True, exist_ok=True)
    if any(sortie.iterdir()):
        sys.exit("Le dossier de sortie doit être vide (aucun fichier existant n'est écrasé).")
    shutil.copytree(RACINE / "lib", sortie / "lib")
    c = theme.get("couleurs", {"fond": "#ffffff", "texte": "#111111", "accent": "#3344aa", "sur_accent": "#ffffff"})
    css = ":root{" + "".join(f"--{k.replace('_', '-')}: {v};" for k, v in c.items()) + f"--rayon:{theme.get('formes', '8px')};--police-titre:'{theme.get('titres', 'system-ui')}'}}"
    if theme.get("formes", "").startswith("999"):
        css += ":root{--rayon-bouton:8px}"
    (sortie / "theme.css").write_text(css, encoding="utf-8")
    config = {**plan, "demo": demo}
    (sortie / "config.js").write_text("export const config=" + json.dumps(config, ensure_ascii=False) + ";\nexport const data=" + json.dumps(donnees, ensure_ascii=False) + ";\n", encoding="utf-8")
    adapter = ('export const adapter={submitOrder:async()=>({message:"Démonstration : rien n\'a été envoyé ni payé."})};\n' if demo
               else "// À raccorder au serveur réel : vérifier le contrat avant activation.\nexport const adapter=null;\n")
    (sortie / "adapter.js").write_text(adapter, encoding="utf-8")
    (sortie / "index.html").write_text(
        '<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Boutique</title><link rel="icon" href="data:,"><link rel="stylesheet" href="theme.css"><link rel="stylesheet" href="lib/base.css"><div id="app"></div>'
        '<script type="module">import{mount}from"./lib/app.js";import{config,data}from"./config.js";import{adapter}from"./adapter.js";mount(document.getElementById("app"),config,data,adapter)</script></html>',
        encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demande", help="boutique.json")
    parser.add_argument("--sortie")
    parser.add_argument("--donnees", help="données réelles (JSON) ; sans elles, utiliser --demo")
    parser.add_argument("--demo", action="store_true", help="données fictives clairement signalées")
    args = parser.parse_args()
    modules, errors = charger()
    if errors:
        sys.exit("\n".join(errors))
    demande = json.loads(pathlib.Path(args.demande).read_text(encoding="utf-8"))
    plan = composer(demande, modules)
    print(json.dumps(plan, ensure_ascii=False, indent=2))
    if plan["errors"]:
        sys.exit(1)
    if args.sortie:
        if bool(args.donnees) == args.demo:
            sys.exit("Choisir exactement une option : --donnees FICHIER ou --demo.")
        source = pathlib.Path(args.donnees) if args.donnees else RACINE / "exemples" / "donnees-fictives.json"
        assembler(plan, demande.get("theme") or {}, json.loads(source.read_text(encoding="utf-8")), pathlib.Path(args.sortie), args.demo)


if __name__ == "__main__":
    main()
