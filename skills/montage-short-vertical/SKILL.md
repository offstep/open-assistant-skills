---
name: montage-short-vertical
version: 1.0.0
description: Monter des shorts verticaux face caméra avec coupes précises au son, sous-titres sobres, illustrations synchronisées, motion design et livraison modifiable.
---

# Montage de short vertical façon Antoine Bouganne

Workflow adapté du document fourni par l'utilisateur. Le but est une vidéo fluide, sans blanc inutile, où les éléments cités sont illustrés au bon moment et où le projet reste modifiable dans le logiciel de montage.

Réponds toujours dans la langue de la personne. Donne une estimation de temps au départ, puis travaille sans commenter chaque étape.

## 0. Éléments nécessaires

- Rush caméra ORIGINAL (jamais une version compressée pour le montage final) et, si disponible, son du micro séparé.
- Illustrations : captures d'écran, enregistrements d'écran, extraits et photos. Demander à quel moment du discours chacune correspond.
- Logiciel : Premiere Pro, Final Cut ou DaVinci Resolve. Livrer un XML importable (format Final Cut Pro 7 / xmeml) avec les médias à côté.
- Les consignes dites à voix basse dans le rush (« coupe ça », « zoome sur… ») sont des instructions à appliquer, puis à couper du montage.

## 1. Qualité et résolution

- La séquence conserve la résolution et la cadence natives de la caméra (par exemple vertical 4K : 2160×3840, 50 ou 60 i/s). Ne pas réduire à 1080×1920 si la caméra filme en 4K.
- Le XML pointe vers les fichiers originaux. Une version compressée sert uniquement à l'analyse.
- Chaque plan reste découpé depuis le fichier original complet afin que l'utilisateur puisse rallonger une coupe dans son logiciel.
- Synchroniser le micro avec la caméra par corrélation audio et le placer sur A1.

## 2. Coupes au ras du son

Un blanc désigne tout moment où aucun mot n'est prononcé : silence, respiration, souffle, « euh », bruit de bouche ou regard dans le vide.

- Analyser la forme d'onde du micro par tranches de 5 ms.
- Début de plan : première tranche dont la crête dépasse -30 dBFS, moins 30 ms.
- Fin de plan : dernière tranche au-dessus de -30 dBFS avant 40 ms de plat, plus 30 ms. Cible : environ 0,06 s de plat à chaque coupe, maximum 0,07 s.
- Ne jamais se fier uniquement aux horodatages de transcription : recaler sur la forme d'onde.
- Dans une phrase, couper les blancs de 0,15 s et plus en gardant 30 ms de chaque côté. Couper aussi les trous de 0,30 s et plus entre deux mots.
- Repérer les respirations entre -30 et -20 dBFS. Une respiration de micro peut être reconnue à son énergie sous 95 Hz ; si elle reste collée à une coupe, l'atténuer d'environ 18 dB.
- Ne jamais couper dans un mot, ni laisser entendre le fragment d'un mot retiré. Placer les coupes dans le creux d'énergie entre le mot conservé et le mot retiré.
- Ne jamais reprendre deux fois le même fragment sonore entre deux plans consécutifs.
- Reprises et bégaiements : garder uniquement la DERNIÈRE prise et supprimer les essais ratés.
- Aucun plan de moins de 0,12 s. Supprimer les bruits isolés de moins de 60 ms.
- Exception : conserver intégralement une action filmée (geste, démonstration), même sans parole.
- Variante « rythme posé », uniquement si demandée : conserver les regards caméra et les pauses voulues jusqu'à environ 1,7 s ; couper seulement reprises, consignes et gros blancs.

Vérifier avant livraison : plat de 0,07 s maximum à chaque coupe, aucun blanc de 0,15 s ou plus, aucun mot répété/mangé/à moitié coupé, aucun son repris du plan précédent.

## 3. Cadrage

- 100 % par défaut. Zoom de coupe à 115–120 % occasionnellement (environ un plan sur neuf), jamais deux plans de suite.
- Toujours 100 % lorsqu'une illustration est affichée.
- Garder le visage au même endroit d'un plan à l'autre.

## 4. Sous-titres

- Police et graisse uniques : Helvetica Neue Bold ; alternative gratuite : TeX Gyre Heros Bold. Interlettrage d'environ -1 %.
- Blanc pur, ou noir pur sur fond clair. Aucun contour, ombre ou fond/pastille.
- Pour une vidéo de 2160 px de large : petits mots de liaison 110–130 px ; mot-clé environ trois fois plus gros ; un mot géant derrière la tête une ou deux fois par vidéo.
- 1 à 3 mots par bloc, maximum 5 mots sur 2 lignes. Ne jamais couper une phrase en deux. Durée minimale : 0,4 s.
- Caler chaque bloc sur la voix à une image près : alignement forcé mot par mot, puis recalage sur la forme d'onde. Rien ne reste ni n'avance pendant un silence.
- Placement au niveau du torse, centré ; jamais sur le visage ni dans la zone des boutons TikTok/Reels (bas et droite).
- Animation minimale : apparition instantanée pour les petits mots ; fondu court de 0,15 s pour les mots-clés. Pas de rebond, zoom ou tremblement.

## 5. Illustrations

- Montrer chaque élément cité au moment exact où il est dit : site, chiffre, personne ou preuve.
- Quand la personne désigne quelque chose, afficher une illustration à cet endroit et à ce moment.
- Cartes au-dessus de la tête, bas de la carte au-dessus des cheveux/casquette et sous l'interface haute. Coins arrondis, ombre douce, sans gros cadre blanc.
- Entrée « pop » : échelle 0,80 → 0,94 → 1,03 → 1,00 (2 images chacune). Sortie : 0,94 → 0,80.
- Si possible, détourer la personne image par image (ex. RobustVideoMatting) pour la placer devant les cartes. Ne jamais cacher chiffres ou informations clés derrière la tête.
- Objets et produits détourés sur fond transparent, jamais sur carré blanc.
- Captures d'écran : cacher onglets, barre d'adresse et menus ; retirer curseur ; zoomer sur l'information précise ; souligner ponctuellement d'un trait jaune pâle qui suit le défilement.
- Extraits d'autres créateurs : 7 à 15 s, recadrés sur la personne, sans logo du média, sans couper la fin de sa phrase.
- Couleurs : jaune pâle #F4DA7A pour soulignés et montants ; vert pour chiffre positif ; orange #FF9A3C pour chiffre négatif ; jamais de rouge.

## 6. Motion design

- Chaque élément animé est un calque transparent rendu séparément à la résolution de la séquence (MOV ProRes 4444 ou PNG avec transparence), sur une piste au-dessus de la caméra.
- Outils possibles : HyperFrames, Remotion ou Python (PIL/numpy + FFmpeg).
- Illustrer les métaphores du discours (jauge, compteur, solde, voile…) uniquement si l'animation sert réellement le propos.
- Préserver la possibilité de modifier les éléments.

## 7. Son

- Voix autour de -16/-17 LUFS.
- Micro-fondus de quelques millisecondes à chaque coupe.
- Gros mots : bip suffisamment long pour rendre le mot incompréhensible.
- Musique de fond, si demandée : version séparée, constante autour de -30 à -32 dB sous la voix, durée exacte avec vraie fin, source libre de droits/sous licence.

## 8. LUT fourni

Le fichier compagnon attendu est `lut/Antoine_Net_BronzeLeger_v1.cube` (LUT 3D, 33 points).

- Premiere Pro : sélectionner un plan caméra → Couleur Lumetri → Source pour l'appliquer au clip maître → Créatif → Aspect → Parcourir → sélectionner le .cube ; intensité initiale autour de 60 %, à ajuster entre 40 et 80 %. Dans les réglages de séquence, décocher « Composite en couleur linéaire ».
- DaVinci Resolve / Final Cut : charger le .cube comme LUT de sortie ou d'effet et régler l'intensité.
- LUT sur mesure pour une caméra Sony FX3, profil standard, lumière chaude de bureau. Le rendu dépend du lieu, de la lumière et du setup. Corriger exposition et balance des blancs avant de tester l'intensité. Si la peau devient orange ou trop pâle, réduire l'intensité ou corriger la température.
- Ne jamais appliquer le LUT à un calque au-dessus de toute la composition : il colorerait aussi cartes et captures d'écran.

## 9. Livraison

- XML importable (séquence verticale native), audio monté en un WAV 48 kHz, dossiers `Sous-titres/`, `Illustrations/` et `Son/` à côté, avec chemins réels des médias.
- `LISEZMOI.txt` expliquant l'import, l'emplacement des médias et les passages à vérifier. Utiliser des marqueurs « À couper ? » pour les passages douteux au lieu de trancher seul.
- Si le montage a déjà été retouché par l'utilisateur, ne jamais écraser ses coupes : modifier directement sa séquence et uniquement selon ses demandes.

## 10. Contrôle final

- Plat de 0,07 s maximum ; pas de respiration indésirable, mot mangé/répété ou reprise ratée.
- Consignes du rush appliquées puis coupées.
- Sous-titres exacts, calés à une image près, 0,4 s minimum, jamais sur le visage.
- Chaque élément cité illustré au bon moment ; aucun chiffre caché ; aucun curseur ou barre de navigateur.
- Résolution native ; médias accessibles à l'import.
- Si possible, faire vérifier le montage par un second agent indépendant.
