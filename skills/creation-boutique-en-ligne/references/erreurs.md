# Erreurs rencontrées et parades

| Symptôme | Cause | Parade |
|---|---|---|
| La recherche ne fait rien | fonction `list` masquée par la propriété `input.list` dans un `oninput` | noms explicites (`catalog`) |
| Boutons de taille muets | `JSON.stringify` dans un attribut entre guillemets | passer des index |
| Boutique et fiche qui plantent en réel | champ absent des vraies données (couleur de fond) | valeurs par défaut dans l'adaptateur, tester la forme réelle |
| Photos rognées, déformées, qui débordent | cadres sans ratio, styles génériques | ratio par contenant + `object-fit` |
| Erreur invisible | cachée sous la barre d'achat fixe | rouge + `scrollIntoView` |
| Succès affiché comme une erreur | classe unique pour les deux | classes `.ok` et `.err` |
| « pending_verification » à l'écran | statut brut affiché | traduire chaque statut |
| Commande refusée par le serveur | une option obligatoire non envoyée | envoyer tous les types d'options |
| Pointure demandée pour une montre | déclencheur en base qui l'ajoute à tout produit | lire le SQL, corriger par famille |
| Commandes bloquées sur un nouveau domaine | liste CORS des fonctions serveur | ajouter l'origine avant de migrer |
| Admin introuvable | bouton « Se connecter » vers une route inexistante | suivre le parcours depuis une session vide |
| Admin sans style | variables CSS jamais définies ou feuille non importée | rendre la page et la regarder |
| Le client ne voit pas l'effet voulu | démo avec images factices | utiliser ses photos |
| Secondaire « pas aimée » | couleur choisie sans avis | montrer tôt, changer partout |
| Fichiers non déployés | décompression auto qui exclut `.github` | créer les workflows à la main |

## Réflexes
- Reproduire le bug sur la version d'origine avant d'annoncer qu'il y était déjà.
- Une syntaxe valide ne prouve pas que l'écran marche : cliquer, capturer, regarder.
- Ne jamais inventer un numéro de paiement, un tarif ou une règle : les lire dans le code ou les demander.
