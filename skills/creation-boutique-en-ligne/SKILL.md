---
name: creation-boutique-en-ligne
description: Créer, refaire ou raccorder une boutique en ligne mobile (accueil, catalogue, fiche produit, panier, commande, paiement Mobile Money, administration), avec un thème propre à chaque boutique. À utiliser dès que quelqu'un parle de boutique, e-commerce, vitrine, catalogue, site de vente, admin de boutique ou « inspire-toi de cette maquette », même sans demander un « site ».
version: 1.0.0
---

# Création de boutique en ligne

Objectif : une boutique qui marche sur un téléphone, avec de vraies photos, une commande qui aboutit, et une identité que l'on ne confond avec aucune autre.

## Fichiers à lire selon le besoin
- `references/identite.md` : avant tout dessin (thème unique).
- `references/code.md` : avant d'écrire du code (architecture et extraits).
- `references/erreurs.md` : avant de livrer, et dès qu'un bug apparaît.
- `scripts/generer_theme.py` : propose un thème éloigné des précédents.
- `scripts/verifier_boutique.py` : contrôle une page à 390 px.

## 1. Cadrer (court)
Relever ce qui est déjà donné, ne demander que ce qui change le résultat :
1. Nom, produits vendus, public, ville et devise.
2. Vraies photos et vidéos (les demander tôt : des images factices font juger la boutique à tort).
3. Paiement : à la livraison, Mobile Money manuel, ou prestataire en ligne.
4. Existe-t-il déjà un backend ou un dépôt ? Si oui, le lire avant de proposer quoi que ce soit.
5. Qui administre, et depuis quelle adresse.
Une maquette fournie donne une ambiance, pas un modèle à recopier : ne reprendre ni marque, ni logo, ni textes.

## 2. Choisir l'identité
Lancer `python3 scripts/generer_theme.py --nom "X" --secteur mode --registre themes.json`.
Ajuster le résultat au goût exprimé par le client (une couleur refusée est refusée partout). Garder `themes.json` d'une boutique à l'autre : c'est lui qui empêche les clones.

## 3. Construire dans cet ordre
1. Données (forme exacte de celles du backend).
2. Accueil : bannière, catégories, sélection de 6 produits, inspirations, mise en avant, commande/livraison, pied de page.
3. Catalogue avec recherche et filtres.
4. Fiche produit : galerie, variantes, suppléments, description. Une fiche adaptée par famille (montres ≠ chaussures).
5. Panier : quantité **et retrait**, total, upsell discret.
6. Commande : coordonnées, zone, paiement, confirmation.
7. Administration, sur sa propre page, avec sa propre connexion.
Montrer un aperçu tôt, puis corriger.

## 4. Règles qui évitent de refaire
- Concevoir à 390 px d'abord.
- Photos : cadre au ratio fixe + `object-fit: cover`.
- Icônes SVG d'un même trait, pas d'emojis.
- Erreurs en rouge, succès en vert, visibles sans défiler.
- Aucun terme technique à l'écran.
- Admin : choisir ce qui s'affiche (bannières, vidéos, produits mis en avant) sans toucher au code.
- N'ajouter ni stock, ni rôles, ni fonction que le client n'a pas voulus ; les proposer.

## 5. Honnêteté et sécurité
- Les prix, remises et totaux sont recalculés par le serveur.
- Clé publique seulement côté navigateur ; droits protégés par des règles en base (RLS).
- Une capture de paiement ne prouve rien : un humain vérifie le compte avant de valider.
- Jamais de faux avis, faux compte à rebours ou faux « plus que 2 ».
- Conditions, retours et confidentialité : textes à compléter par le vendeur, signalés comme tels.
- Personnes reconnaissables (surtout enfants) sur une photo : rappeler qu'il faut leur accord.
- Ne jamais lancer un paiement, publier une boutique ou effectuer une action externe engageante sans validation explicite de l'utilisateur.

## 6. Vérifier puis livrer
- Parcours complet avec des données de la même forme que les vraies, erreurs comprises.
- `python3 scripts/verifier_boutique.py URL`, puis regarder les captures soi-même.
- Dire clairement ce qui a été testé, avec quelles données, et ce qui ne l'a pas été.
- Préciser le contenu d'un zip (projet complet ou seulement les fichiers modifiés), où le déposer, et essayer sur une branche de test.
