# Méthodes de programmation

## Choix d'architecture
| Cas | Choix |
|---|---|
| Démo ou petite vitrine | HTML/CSS/JS sans étape de build |
| Backend existant | S'adapter à sa pile ; un fichier « adaptateur » convertit ses données pour la vitrine |
| Admin avec comptes | React (ou existant) + Supabase Auth + RLS |
| Hébergement GitHub Pages | chemins relatifs, routage par `#`, jamais de secret |

## Rendu simple et sûr
```js
const S = {page:"home", cart:[]};
const esc = v => String(v??"").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function draw(){ app.innerHTML = VIEWS[S.page](); }
function go(page){ S.page = page; draw(); scrollTo(0,0); }
```
Échapper tout texte venant de la base ou du client. Dans un `onclick`, passer un identifiant ou un index, jamais un objet en JSON.

## Adaptateur de données
Donner des valeurs par défaut à chaque champ utilisé à l'écran (image, couleur, options, description). La vitrine ne doit jamais planter sur un champ vide.

## Commande
Le navigateur envoie identifiants, quantités, options et zone. Le serveur relit les prix, applique les promotions, crée la commande, renvoie total et instructions de paiement.

## Images et vidéos
```css
.frame{aspect-ratio:4/5;overflow:hidden}
.frame>img,.frame>video{width:100%;height:100%;object-fit:cover}
```
Vidéo de bannière : `autoplay muted loop playsinline preload="metadata"` + image `poster`. Courte et légère.

## Carrousel 3D
Angle = 360 / n ; rayon = max(175, 85 / tan(π/n)). À partir de 3 éléments, 8 au maximum.

## Contenu pilotable
Une ligne de configuration JSON (`hero_slides`, `gallery`, `ring_products`, `home_products`), modifiée par l'admin, avec une sélection automatique si elle est vide.

## Administration
Page d'entrée distincte (`admin/index.html` ou projet séparé), écran de connexion **réellement accessible**, rôle vérifié en base, navigation mobile en bas.

## Tester sans la vraie base
Avec Playwright : intercepter l'import du client (`page.route`) et répondre par un faux client aux mêmes méthodes (`from().select().eq()`, `functions.invoke`). Pour des pages React sans dépendances installées, compiler avec esbuild en remplaçant par des bouchons (`alias`) le routeur et le client manquants.
