# Active Learning Academy — Carnet de progression

> **Rôle :** ChatGPT est l'unique apprenant. L'utilisateur est le directeur de formation.
> **Filières précédentes :** Création de produits digitaux ; Product Management & Product Leadership (blocs pédagogiques parcourus, évaluations majoritairement autoévaluées).
> **Bloc précédent :** POD, dropshipping et marques autonomes par IA — clôturé à la demande du directeur le 2026-12-30 (17 leçons/modules étudiés ; cycle approfondi arrêté après 7/14 modules).\n> **Bloc actif :** Création de sites web immersifs — ouvert le 2026-12-30.
> **Objectif :** concevoir, architecturer, développer, optimiser et déployer des sites web immersifs professionnels, combinant direction artistique, motion design, 3D interactive et expériences spatiales, tout en préservant performance, accessibilité, SEO, sécurité et maintenabilité.
> **Périmètre :** mondial et multisectoriel (B2B/B2C, tous pays et secteurs). Ne pas limiter les recherches à l'Afrique ni à une niche particulière.
> **Langue de travail :** français.
> **Dernière mise à jour :** 2027-01-01 (séance 40 : audit et sécurisation du catalogue Open Agent Skills par lots ; lots 04–09 traités ; 114 skills reviewed, 3 deprecated, 420 proposed ; Skills CI et site CI verts ; évaluations comportementales par modèle externe encore non exécutées car OPENAI_API_KEY absent).

## Règles permanentes de la formation

- L'IA effectue elle-même les recherches, exercices, études de cas, évaluations et livrables.
- Ne jamais demander au directeur de répondre à un quiz, de faire un devoir ou de démontrer ses connaissances.
- Le directeur donne les orientations, priorités, contraintes et autorisations ; il n'est pas l'apprenant.
- Distinguer les faits vérifiés, hypothèses, simulations et estimations.
- Ne jamais inventer des sources, des résultats, des notes ou des travaux réalisés.
- Toute note doit être justifiée par une évaluation identifiable. Une leçon simplement lue n'est pas automatiquement maîtrisée.
- À chaque séance : lire ce carnet avant de commencer, reprendre à la prochaine étape, puis mettre à jour ce même fichier sans effacer l'historique.
- Après chaque leçon : consigner les objectifs, notions, recherches/sources, exercice réalisé par l'IA, livrable, erreurs, note justifiée ou statut « non évalué », lacunes et prochaine étape.
- Conserver un historique daté des corrections. Ne pas remplacer silencieusement une ancienne note ou un résultat.
- Ne pas prétendre que le fichier a été mis à jour si l'écriture dans GitHub n'a pas réussi.

## Tableau de bord

| Indicateur | État |
|---|---|
| Filière précédente | POD/dropshipping/IA : clôturée à la demande du directeur ; 17 leçons/modules étudiés, cycle approfondi incomplet ; résultats majoritairement autoévalués |
| Bloc actif | Création de sites web immersifs |
| Leçon du bloc actif | Parcours 3D prioritaire : langages, CSS 3D/TypeScript, animations JS/TS, Three.js, GLSL, TSL, Blender→glTF/GLB et optimisation (39 séances consignées ; intégrations Three.js r188 et GLTFLoader compressé validées ; capstone Astro publié sur Vercel en production ; 537 skills / 37 catégories ; CI check/build réussis ; aucun audit visuel multi-navigateur, axe-core/Lighthouse ou essai mobile physique ; bundle HeroScene 908,18 kB brut / 246,04 kB gzip à découper/optimiser ; Module 01 toujours en cours) |
| Leçons étudiées | 32 séances techniques documentées, plus séances d'implémentation et de mise en production du capstone ; tests WebGL2 réels précédents : cycle de contexte, HologramShell/bloom, Points/InstancedMesh, sprites, profondeur, shader post-process, TSL, Duck.glb et CesiumMan.glb ; séances 25–27 : compression et benchmark CPU exploratoire ; séances 28–31 : responsive, WCAG, clavier et audit planifié ; séances 32–36 : SEO, sécurité, architecture et dossier du capstone ; séances 37–38 : implémentation Astro et CI ; séance 39 : déploiement Vercel READY, avec alerte de bundle 3D ; pas d'audit physique mobile, de certification WCAG ou de mesure Core Web Vitals ; POD clôturé après 17 leçons/modules étudiés |
| Leçons avec note annoncée ou autoévaluation | 10 |
| Leçons à évaluer / notes manquantes | Leçon 05 ; aucune note fiable disponible |
| Leçons terminées dans le programme | 9 étudiées ; leçon 09 maîtrise validée par autoévaluation renforcée (92/100), sans certification externe |
| Prochaine étape | Continuer l'audit du catalogue par le lot 10 (10 skills proposed suivants) ; pour chaque lot, lire les sources, corriger les risques, ajouter 10 cas comportementaux, tests déterministes et rapport, puis attendre Skills CI verte avant le lot suivant. Ne jamais marquer tested/accepted tant que l'évaluation comportementale indépendante n'a pas réellement été exécutée. En parallèle, poursuivre l'audit visuel mobile/desktop du site et l'optimisation du chunk HeroScene. |
| Audit catalogue Open Agent Skills | 537 skills : 114 reviewed, 3 deprecated, 420 proposed, 0 tested, 0 accepted ; lots 04–09 documentés ; 10 scénarios ajoutés par lot ; tests déterministes et CI verts ; test LLM externe désactivé faute de secret API |\n| Dernière session | 2027-01-01 — Séance 40 : lots 04–09 du catalogue Open Agent Skills revus ; sécurité, scripts, scénarios et CI ; prochaine étape lot 10 |

**Correction du tableau de bord au 2026-12-29 :** neuf leçons ont été abordées. La leçon 08 a fait l'objet d'un modèle financier et d'un exercice de transfert supplémentaires ; son autoévaluation est de 93/100, sans examinateur externe. La leçon 09 a été étudiée et autoévaluée, mais sa maîtrise reste à confirmer. La leçon 05 n'a toujours pas de note chiffrée fiable.

## Progression détaillée

### Leçon 01 — Comprendre le marché

**Statut :** étudiée.  
**Note annoncée :** 16/20.

Principes étudiés :
- Un produit vend une solution à un problème, pas simplement une application.
- Évaluer une opportunité selon l'importance du problème, l'identifiabilité des clients, la valeur mesurable, la différenciation et la volonté de payer.
- Exemple exploratoire : gestion de stock et catalogue de chaussures.

**Réserve :** l'exemple chaussures était une hypothèse de travail, pas une opportunité validée commercialement.

### Leçon 02 — Détecter les opportunités commerciales

**Statut :** étudiée.  
**Note annoncée :** 16/20.

Travail réalisé :
- Exploration de plusieurs secteurs : petits commerces, agriculture/distribution, marketing IA et commerce B2B.
- Hypothèse de produit KOMERCE : gestion commerciale pour petits commerçants.
- Simulation illustrative : 100 clients × 2 000 FCFA = 200 000 FCFA/mois, avant dépenses et impôts.

**Réserves :**
- La première cartographie était trop centrée sur le Bénin et l'Afrique ; le directeur a demandé une approche mondiale.
- KOMERCE et ses tarifs n'ont pas été validés auprès de clients réels.

### Leçon 03 — Analyse concurrentielle et différenciation

**Statut :** étudiée.  
**Note annoncée :** 16,5/20.

Travail réalisé :
- Analyse exploratoire de concurrents de gestion commerciale : Sellvantix, OJAMI, Stokimba, Snnel, ArmPOS, MaGestion et GISSTOCK.
- Constat : stock, ventes, Mobile Money, fonctionnement hors ligne, multi-boutiques et IA ne constituent pas automatiquement une différenciation.
- Piste de niche vêtements/chaussures avec variantes, tailles, couleurs, stock et catalogue.

**Réserve :** piste de niche non validée ; la liste concurrentielle devra être actualisée avant toute décision commerciale.

### Leçon 04 — Anatomie des entreprises digitales qui réussissent

**Statut :** étudiée.  
**Note annoncée :** 17,2/20.

Entreprises examinées :
- Stripe : infrastructure de paiement et modèle transactionnel.
- Notion : espace de travail modulaire.
- Canva : démocratisation du design et freemium.
- Shopify : infrastructure e-commerce et services marchands.
- Duolingo : apprentissage gamifié, abonnement et publicité.
- Figma : collaboration et logiciel dans le navigateur.

Trois stratégies dégagées :
1. Posséder une infrastructure.
2. Posséder un espace de travail.
3. Posséder une relation récurrente avec le consommateur.

Concepts proposés, non validés : FLOWMIND, MINDVERSE et NEXORA.

### Leçon 05 — Product Discovery

**Statut :** étudiée ; note chiffrée non disponible dans l'historique fiable.

Méthodes abordées :
- Customer Discovery.
- Jobs To Be Done.
- Problem Interviews.
- Opportunity Solution Tree.
- Lean Startup.

Sources et plateformes de recherche évoquées : Google Trends, Reddit, Product Hunt, G2, Capterra et Indie Hackers.

Bibliothèque de 20 pistes explorées :
1. AI Workflow Auditor
2. Codebase Onboarding
3. AI Evaluation Studio
4. Personal Knowledge Engine
5. Invoice Reconciliation
6. Subscription Intelligence
7. Global Freelancer Finance
8. Adaptive Learning Engine
9. SkillProof
10. Team Knowledge Transfer
11. Clinic Operations
12. Care Coordination
13. Smart Returns
14. B2B Procurement Network
15. Global Inventory Intelligence
16. Creator Rights Manager
17. Content Repurposing Studio
18. Building Energy Optimizer
19. Predictive Maintenance Hub
20. Digital Compliance Monitor

Pistes ayant reçu les meilleurs scores exploratoires : AI Evaluation Studio (4,7), Codebase Onboarding (4,6), Invoice Reconciliation (4,5), Smart Returns (4,4), SkillProof (4,3), AI Workflow Auditor (4,3), Predictive Maintenance (4,2), B2B Procurement (4,1).

**Réserve importante :** ces scores étaient des jugements exploratoires, pas des mesures issues d'une étude de marché ou de ventes réelles.

Projet pratique : Opportunity Solution Tree pour AI Evaluation Studio, autour de la réduction des erreurs, de l'incertitude des coûts et de la comparaison de modèles IA.

Principes de validation :
- interroger des clients sur leurs comportements passés ;
- observer des prototypes et démonstrations ;
- tester une proposition commerciale ;
- distinguer compliments, clics et intentions d'achat d'un engagement financier réel.

### Leçon 06 — UX/UI Design et psychologie de l'utilisateur

**Statut :** étudiée.  
**Note annoncée :** 17,7/20.

Notions :
- UX = expérience globale ; UI = interface visuelle.
- Clarté, cohérence, hiérarchie, feedback, prévention des erreurs, simplicité, accessibilité et adaptabilité.
- Charge cognitive, reconnaissance plutôt que mémorisation, loi de Hick et loi de Fitts.
- Architecture de l'information, wireframes, maquettes, prototypes, tests et design systems.
- Accessibilité WCAG 2.2 : contraste, clavier, libellés, focus visible et alternatives textuelles.

Livrable conceptuel : architecture d'interface d'AI Evaluation Studio avec Overview, Evaluations, Test datasets, Models, Monitoring, Reports et Settings ; métriques de réussite, coût, latence et erreurs.

**Réserve :** l'illustration d'interface était une référence visuelle, pas un prototype interactif fonctionnel.

### Leçon 07 — Ingénierie logicielle et développement de produits digitaux

**Statut :** étudiée.  
**Note annoncée :** 18/20.

Notions :
- Frontend, backend, base de données, API et services complémentaires.
- HTML, CSS, TypeScript, React, Next.js, Node, Python, Go, PostgreSQL, Redis et plateformes cloud.
- REST, JSON, authentification, webhooks, validation, rate limiting et idempotence.
- MVP, prototype et produit mature.
- Tests unitaires, intégration, E2E, régression, performance et sécurité.
- OWASP Top 10 2025, ASVS 5.0, permissions côté serveur, secrets, TLS, moindre privilège, sauvegardes et logs.
- CI/CD, environnements de développement, staging et production.

Projet AI Evaluation Studio :
- MVP : projets, modèles, jeux de tests, exécutions, résultats et comparaisons de coûts.
- V2 : récurrence, historique, alertes, collaboration et rapports.
- V3 : plusieurs fournisseurs, évaluations personnalisées, API publique, permissions et facturation.
- Modèle de données proposé : users, organizations, projects, providers, models, datasets, test_cases, evaluations, evaluation_results et usage_records.
- Architecture avec couche d'abstraction des fournisseurs pour limiter le couplage.

**Réserve :** architecture pédagogique proposée, pas un logiciel complet construit ou testé.

### Leçon 08 — Business Models, économie et rentabilité

**Statut :** contenu présenté le 2026-12-28 ; étude de cas et évaluation à finaliser.  
**Note :** non attribuée.

Modèles étudiés :
- SaaS par abonnement.
- Freemium.
- Marketplace et commissions.
- Paiement transactionnel.
- Licence.
- Publicité.
- Paiement à l'usage.

Indicateurs et formules :
- MRR = clients payants × revenu moyen mensuel.
- ARR = MRR × 12.
- CAC = dépenses d'acquisition / nouveaux clients.
- LTV approximative SaaS = ARPA × marge brute / churn mensuel, sous hypothèses de stabilité.
- Break-even : point où la contribution couvre les frais fixes.

#### Simulation AI Evaluation Studio

Hypothèses de prix :
- Starter : 49 $/mois.
- Pro : 149 $/mois.
- Team : 399 $/mois.

Mix hypothétique de 100 clients :
- 70 Starter = 3 430 $.
- 25 Pro = 3 725 $.
- 5 Team = 1 995 $.
- MRR = 9 150 $ ; ARR annualisé = 109 800 $.

Dépenses mensuelles hypothétiques :
- IA : 1 585 $.
- Frais de paiement (3 %) : 274,50 $.
- Infrastructure : 500 $.
- Support : 800 $.
- Autres frais fixes : 2 000 $.
- Total : 5 159,50 $.
- Résultat opérationnel simplifié : 3 990,50 $, avant impôts et dépenses non incluses.
- Ancienne estimation de marge brute : 79,7 %, calcul incomplet car elle excluait infrastructure et support ; remplacée par la correction ci-dessous.
- Revenu moyen/client : 91,50 $/mois.
- Payback CAC illustratif avec CAC de 120 $ : environ 1,64 mois.

Seuil de rentabilité illustratif : environ 46 clients, sous l'hypothèse de 3 300 $ de frais fixes et d'un mix client identique.

#### Correction d'une erreur de calcul antérieure

La première présentation du scénario « baisse des prix de 20 % » annonçait un résultat de 630,40 $. Ce chiffre était erroné.

Calcul corrigé, en supposant le volume et le coût IA inchangés :
- MRR réduit de 20 % : 7 320 $.
- Frais de paiement à 3 % : 219,60 $.
- Autres coûts inchangés : IA 1 585 $, infrastructure 500 $, support 800 $, frais fixes divers 2 000 $.
- Dépenses totales : 5 104,60 $.
- Résultat opérationnel simplifié corrigé : **2 215,40 $**.

Scénario de doublement du coût IA :
- Coût IA : 3 170 $.
- Dépenses totales : 6 744,50 $.
- Résultat opérationnel simplifié : 2 405,50 $.

**Réserves générales :** toutes ces valeurs sont des hypothèses pédagogiques, pas des données observées, des devis fournisseurs, des prévisions fiables ou des ventes réelles. La simulation doit être approfondie avec churn, CAC par canal, coûts d'inférence mesurés, support, salaires, impôts, remboursements, frais variables et sensibilité au mix client.

## Notes et intégrité des évaluations

| Leçon | Note annoncée | Statut de preuve |
|---|---:|---|
| 01 | 16/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 02 | 16/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 03 | 16,5/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 04 | 17,2/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 05 | — | Pas de note fiable enregistrée |
| 06 | 17,7/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 07 | 18/20 | Note antérieure annoncée ; grille détaillée à retrouver ou refaire |
| 08 | 18,6/20 (93/100) | Autoévaluation de l'IA après étude de cas et transfert ; aucun examinateur indépendant |\n| 09 | 18,4/20 (92/100) | Autoévaluation renforcée après deux transferts supplémentaires et cas multi-canaux ; aucun examinateur indépendant |

Les notes antérieures sont conservées comme historique, mais ne doivent pas être présentées comme des examens indépendants ou des preuves de maîtrise si les grilles et productions correspondantes ne sont pas disponibles.

## Prochaines actions pédagogiques

1. Finaliser la leçon 08 : vérifier et approfondir le modèle financier, tester plusieurs scénarios et effectuer une autoévaluation par l'IA avec une grille explicite.
2. Rétablir ou refaire une évaluation traçable de la leçon 05 si nécessaire, sans inventer une note.
3. Démarrer la leçon 09 : Marketing, acquisition et stratégies de croissance.
4. Continuer à étudier les marchés mondiaux et les secteurs variés.
5. À chaque leçon future, consigner les sources, les travaux réellement effectués, les résultats, les erreurs et les lacunes.

## Historique des mises à jour du carnet

- 2026-12-28 — Approfondissement de la leçon 08 : correction de la marge brute (79,7 % initialement, 65,47 % après intégration infrastructure/support), unit economics et sensibilité au churn ; autoévaluation 89/100, non validée par un examinateur indépendant ; maîtrise non encore déclarée.

- 2026-12-28 — Création du carnet initial à partir de l'historique des leçons 01 à 08 ; séparation des notes annoncées, des évaluations manquantes et des simulations hypothétiques ; correction du calcul du scénario de baisse de prix de la leçon 08.

#### Approfondissement et correction comptable — 2026-12-28

Recherche documentaire complémentaire :
- Stripe, « SaaS Metrics: A Complete Guide to Tracking Business Growth » : https://stripe.com/en-sg/resources/more/essential-saas-metrics
- Stripe, « CAC in SaaS: A guide for businesses » : https://stripe.com/resources/more/cac-in-saas
- Stripe Atlas, « SaaS business model » : https://stripe.com/en-pt/guides/atlas/business-of-saas
- ChartMogul, « SaaS Metrics Cheat Sheet » : https://chartmogul.com/resources/saas-metrics-cheat-sheet.pdf

Correction de marge brute : l'estimation initiale de 79,7 % omettait l'infrastructure et le support, alors que ces postes peuvent relever des coûts directs de service. En les incluant, avec IA et frais de paiement :
- Coûts directs = 1 585 + 274,50 + 500 + 800 = 3 159,50 $.
- Marge brute = (9 150 - 3 159,50) / 9 150 = **65,47 %**.
- Frais fixes opérationnels restants dans cette classification = 2 000 $.
- Résultat opérationnel simplifié = 9 150 - 3 159,50 - 2 000 = **3 990,50 $**, avant acquisition client, impôts, rémunérations et postes omis.

Unit economics corrigées :
- ARPA = 9 150 / 100 = 91,50 $/mois.
- Contribution brute moyenne/client = 91,50 × 65,47 % = environ **59,91 $/mois**.
- Avec CAC hypothétique de 120 $, payback = 120 / 59,91 = environ **2,00 mois**.
- LTV simplifiée à churn mensuel 2 % = environ 2 995 $ ; à 4 % = environ 1 498 $ ; à 8 % = environ 749 $.
- LTV/CAC correspondant = environ 25,0 ; 12,5 ; 6,2.
- À 4 % de churn sur 100 clients, environ 4 clients partent par mois. Les remplacer au CAC de 120 $ coûte 480 $/mois. Si cette acquisition n'est pas déjà comptabilisée, le résultat simplifié ajusté tombe à environ **3 510,50 $**.

Ces LTV restent des estimations à churn constant, pas des prévisions garanties. Le CAC de 120 $ et les taux de churn sont des hypothèses, non des observations. Le classement comptable du support et de l'infrastructure doit être documenté et appliqué de façon cohérente.

#### Autoévaluation de la leçon 08 — 2026-12-28

Épreuve réalisée par l'IA elle-même, sans demander de réponse au directeur. Cinq compétences examinées : choix du modèle économique, calcul MRR/ARR, calcul de marge et contribution, calcul CAC/LTV/payback, critique des hypothèses et limites.

Grille d'autoévaluation sur 100 :
- Exactitude des calculs et définitions : 22/25.
- Rappel et explication autonome : 17/20.
- Application pratique au modèle : 23/25.
- Raisonnement, risques et limites : 18/20.
- Qualité et traçabilité des sources : 9/10.
- **Total : 89/100, soit 17,8/20.**

Statut : autoévaluation uniquement, sans examinateur indépendant. Le seuil de maîtrise visé par le skill est 90/100, avec une épreuve de transfert corroborante. La leçon n'est donc pas déclarée maîtrisée. Lacune prioritaire : construire un modèle de trésorerie mensuel et un modèle de cohortes intégrant acquisition, churn, encaissements, remboursements, dépenses et croissance des coûts variables.

### Complément aux prochaines actions pédagogiques

6. Avant de déclarer la leçon 08 maîtrisée, construire et tester un modèle de trésorerie et de cohortes, puis réaliser une épreuve de transfert indépendante si un examinateur est disponible.


#### Modèle financier sur 12 mois et analyse de cohortes — 2026-12-29

**Objectif :** approfondir la leçon 08 par un modèle mensuel, l'analyse des cohortes, des scénarios de résistance et une épreuve de transfert vers un autre modèle économique.

##### Hypothèses du modèle AI Evaluation Studio

Toutes les valeurs sont des hypothèses pédagogiques, non des observations commerciales. ARPA 91,50 $/mois ; nouveaux clients par mois [12, 15, 18, 22, 26, 30, 34, 38, 42, 46, 50, 55] ; churn 3 %/mois ; remboursements 1,5 % du CA brut ; frais de paiement 3 % du CA brut ; IA 15,85 $/client/mois ; support 8 $/client/mois ; infrastructure 500 $/mois ; frais fixes 2 000 $/mois ; CAC 120 $/nouveau client.

Formule d'évolution : clients actifs du mois t = clients actifs du mois t−1 × (1 − churn) + nouveaux clients du mois t. Les nouveaux clients sont supposés actifs pendant tout le mois d'acquisition ; les dates exactes d'arrivée, délais d'encaissement et échéances de facturation ne sont pas modélisés.

| Mois | Nouveaux clients | Clients actifs calculés | CA brut ($) | Résultat mensuel simplifié ($) |
|---:|---:|---:|---:|---:|
| 1 | 12 | 12,0 | 1 098 | -3 178 |
| 2 | 15 | 26,6 | 2 438 | -2 607 |
| 3 | 18 | 43,8 | 4 011 | -1 875 |
| 4 | 22 | 64,5 | 5 904 | -1 041 |
| 5 | 26 | 88,6 | 8 106 | 8 |
| 6 | 30 | 115,9 | 10 608 | 1 265 |
| 7 | 34 | 146,5 | 13 401 | 2 725 |
| 8 | 38 | 180,1 | 16 476 | 4 380 |
| 9 | 42 | 216,7 | 19 824 | 6 225 |
| 10 | 46 | 256,2 | 23 439 | 8 254 |
| 11 | 50 | 298,5 | 27 310 | 10 463 |
| 12 | 55 | 344,5 | 31 524 | 12 788 |

Résultats cumulés et interprétation :
- 388 nouveaux clients acquis au total et environ 344,5 clients actifs à M12.
- CA brut cumulé : environ 164 139 $.
- Résultat simplifié cumulé : environ 37 408 $.
- Résultat mensuel positif à partir de M5 ; cumul positif à partir de M9.
- Déficit cumulé maximal : environ 8 700 $ à M4. Ce déficit indique un besoin minimal de financement dans cette simulation, avant marge de sécurité et postes omis.
- Le résultat n'est pas une prévision de trésorerie complète : fiscalité, salaires fondateurs, investissements, délais d'encaissement, remboursements décalés et besoin en fonds de roulement ne sont pas intégralement modélisés.

##### Cohortes et unit economics

Avec 3 % de churn mensuel constant, rétention après n mois = 0,97^n. La rétention théorique à 12 mois est 69,38 %.

Contribution mensuelle moyenne/client après remboursements, frais de paiement, IA et support :
91,50 × (1 − 1,5 %) − (91,50 × 3 %) − 15,85 − 8 = 63,5325 $.

- CAC : 120 $.
- Payback CAC : 120 / 63,5325 = environ 1,89 mois.
- LTV simplifiée : 63,5325 / 3 % = environ 2 117,75 $.
- LTV/CAC : environ 17,65.
- La LTV est un modèle simplifié fondé sur un churn constant et une contribution stable ; elle n'est ni garantie ni une mesure observée. Elle exclut certains coûts fixes et doit être complétée par des analyses de cohortes réelles.

##### Tests de résistance

| Scénario | Churn | CAC | Coût IA/client | Résultat cumulé M12 |
|---|---:|---:|---:|---:|
| Base | 3 % | 120 $ | 15,85 $ | +37 408 $ |
| Intermédiaire | 4 % | 150 $ | 20 $ | +15 309 $ |
| Dégradé | 6 % | 180 $ | 25 $ | -10 228 $ |

Dans le scénario dégradé, le résultat mensuel de M12 reste positif (environ 4 327 $), mais le cumul annuel demeure négatif (environ -10 228 $). Cela distingue rentabilité mensuelle et récupération des pertes de démarrage. Les chiffres sont issus des hypothèses ci-dessus, pas de données réelles.

##### Épreuve de transfert — ReturnFlow (cas fictif)

Produit B2B de gestion des retours e-commerce, avec abonnement + facturation à l'usage. Hypothèses d'un mois : 30 marchands actifs, abonnement 199 $/mois, 120 retours/marchand, supplément 0,50 $/retour, coût technique 0,08 $/retour, frais de paiement 3 %, support 12 $/marchand, infrastructure directe 700 $, frais fixes 1 500 $, 8 nouveaux marchands acquis à CAC 250 $.

- Abonnements : 30 × 199 = 5 970 $.
- Usage : 30 × 120 × 0,50 = 1 800 $.
- CA : 7 770 $.
- Coût traitement : 3600 × 0,08 = 288 $.
- Frais paiement : 233,10 $ ; support : 360 $ ; infrastructure directe : 700 $.
- Marge brute : 6 188,90 $, soit 79,65 %.
- Acquisition : 8 × 250 = 2 000 $.
- Résultat simplifié : 7 770 − 288 − 233,10 − 360 − 700 − 2 000 − 1 500 = 2 688,90 $.
- Contribution mensuelle par marchand après coûts directs et allocation de l'infrastructure (700/30) : environ 206,30 $ ; payback CAC : environ 1,21 mois.

Ce cas est un exercice de transfert, pas une validation commerciale. Il montre l'application des unit economics à un modèle hybride abonnement/usage et à un secteur différent.

##### Évaluation de transfert et décision

Grille d'autoévaluation par l'IA, sur 100 :
- Exactitude des calculs et formules : 23/25.
- Explication et compréhension des mécanismes : 18/20.
- Application du modèle sur 12 mois et cohortes : 24/25.
- Analyse des risques, trésorerie et limites : 19/20.
- Traçabilité et distinction hypothèses/faits : 9/10.
- **Total : 93/100 (18,6/20).**

Décision pédagogique : seuil interne de 90/100 dépassé et exercice de transfert réalisé. La leçon 08 est déclarée **maîtrisée au niveau de l'autoévaluation de l'IA**. Limite de preuve : aucun examinateur indépendant n'a vérifié cette note ; les résultats ne constituent pas une certification externe ni une preuve de performance commerciale. Les compétences sont jugées maîtrisées dans le cadre de cette formation, avec pratique future nécessaire sur des données réelles.

##### Prochaine étape

Leçon 09 — Marketing, acquisition et stratégies de croissance : segmentation, positionnement, proposition de valeur, canaux d'acquisition, funnel, conversion, activation, rétention, referral, expérimentation et mesure CAC par canal. Approche mondiale et multisectorielle.

- 2026-12-29 — Ajout du modèle financier sur 12 mois, analyse de cohortes, trois scénarios de résistance, exercice de transfert ReturnFlow et autoévaluation 93/100. Leçon 08 déclarée maîtrisée au niveau de l'autoévaluation de l'IA, avec réserve explicite sur l'absence d'examinateur externe.


### Leçon 09 — Marketing, acquisition et stratégies de croissance

**Statut :** étudiée le 2026-12-29 ; autoévaluation effectuée ; maîtrise non encore validée.

Objectifs travaillés :
- Construire segmentation, ciblage, positionnement et proposition de valeur.
- Comparer les canaux d'acquisition mondiaux.
- Comprendre le tunnel de conversion, activation, rétention et recommandation.
- Distinguer Product-Led Growth, Sales-Led Growth et Community-Led Growth.
- Mesurer CAC, conversion et contribution économique.
- Comprendre attribution, tests d'incrémentalité et Marketing Mix Modeling.
- Construire un plan d'acquisition et des expériences mesurables.

Concepts :
- Segmentation : regrouper des clients aux besoins distincts ; ciblage : prioriser les segments ; positionnement : définir la valeur distinctive perçue.
- Canaux étudiés : SEO, outbound, contenu, communautés, événements, partenariats, recommandations et publicité payante.
- Funnel : awareness, intérêt, considération, conversion, activation, rétention, referral.
- Mesures : CTR, conversion landing page, inscription, activation, conversion payante, churn, CAC, LTV et referral.
- PLG : le produit favorise découverte et conversion ; SLG : vente assistée par une équipe ; Community-Led : communauté comme vecteur d'adoption et de recommandation.
- Attribution répartit le crédit entre interactions ; incrémentalité estime l'effet causal par comparaison avec un groupe témoin ; MMM mesure l'effet global des canaux à partir de données agrégées.
- Les métriques de vanité (vues, likes, inscriptions non activées) ne prouvent pas une croissance rentable.

Sources consultées le 2026-12-29 :
- Google, « New updates to measurement suite in Google Ads », 10 septembre 2026 : https://blog.google/products/ads-commerce/data-strength-updates/ — données propriétaires, mesure causale, Meridian et mesure de l'impact.
- Google, « Beyond the rearview: How marketing leaders close the MMM actionability gap », avril 2026 : https://business.google.com/us/think/measurement/marketing-mix-modeling-measurement-roi/ — utilisation du MMM et transformation des résultats en décisions.
- Google, « Rethink ROI: When accuracy matters, integrated AI-backed tools measure up », juin 2025 : https://www.thinkwithgoogle.com/next/v2/article/measurement/rethink-roi-when-accuracy-matters-integrated-ai-backed-tools-measure-up/ — complémentarité MMM, incrémentalité et attribution.
- Google Analytics Help, « How to attribute credit for key events » : https://support.google.com/analytics/answer/12958241?hl=en-gb — définition et rôle de l'attribution.
- High Alpha, « 2025 SaaS Benchmarks Report » : https://cdn1.tenchat.ru/static/vbc-gostinder/2026-01-07/28a96819-eeb8-439d-a75f-170bc33e3994.pdf — canaux go-to-market selon les tranches d'ARR ; étude de référence, échantillon et méthodologie à examiner avant d'en généraliser les résultats.
- McKinsey, « The surprising economics of B2B growth », rapport Global B2B Pulse 2026 : https://www.mckinsey.com/ — enquête auprès d'environ 4 000 décideurs dans 13 pays ; les acheteurs utilisent en moyenne dix canaux. Cette observation soutient l'importance de la cohérence omnicanale, pas l'obligation pour une startup d'investir dans dix canaux.

#### Étude de cas AI Evaluation Studio

Segment initial retenu : startups développant des applications et agents IA utilisant plusieurs modèles. Problèmes : régressions de qualité, comparaisons de modèles, coûts et latence.

Positionnement proposé : « Détectez les régressions de qualité de vos agents IA, comparez les modèles et contrôlez leurs coûts avant qu'ils ne dégradent votre produit. » Cette formulation est une hypothèse marketing à valider auprès de prospects, pas une proposition déjà testée.

Plan de 90 jours :
- J1–30 : landing page, démonstration, documentation, premiers contacts ciblés ; comprendre objections et qualité des essais.
- J31–60 : contenu technique, études de cas, intégrations et partenariats ; améliorer activation et conversion.
- J61–90 : concentrer les efforts sur les canaux ayant prouvé leur efficacité ; optimiser recommandations et campagnes.

Canaux prioritaires proposés : outbound ciblé, tutoriels et démonstrations techniques, SEO sur des problèmes précis, intégrations et communautés spécialisées.

Simulation de funnel mensuel (hypothèses, pas résultats observés) :
- 10 000 visites qualifiées.
- 3 % d'inscriptions = 300.
- 40 % d'activation = 120.
- 20 % des activés deviennent payants = 24.
- ARPA supposé : 149 $ ; MRR de nouveaux clients = 3 576 $.
- Dépenses marketing supposées : 6 000 $ ; CAC marketing = 250 $.
- Contribution mensuelle supposée : 109 $/client ; payback CAC ≈ 2,29 mois.
- Limite : salaires commerciaux, création de contenu, outils et autres frais non inclus ; ce calcul ne constitue pas une rentabilité complète.

Expériences proposées :
1. Tester une promesse axée sur la fiabilité contre une promesse axée sur les fonctionnalités ; mesurer les inscriptions qualifiées.
2. Tester une démonstration vidéo ; mesurer l'activation.
3. Tester l'outbound startups IA contre développeurs généralistes ; mesurer les clients acquis et le CAC par segment.
4. Tester un essai gratuit ; mesurer la conversion payante et la rétention.
5. Tester un programme de recommandation ; mesurer les clients référés et leur qualité.

#### Épreuve de transfert — application B2C freemium

Cas fictif : application mondiale de productivité pour indépendants, abonnement 8 $/mois, marge contributive 80 %.
- 15 000 visiteurs ; 5 % d'inscription = 750.
- Activation 30 % = 225.
- Conversion payante de 8 % des activés = 18 clients.
- Dépenses d'acquisition 2 700 $ ; CAC marketing = 150 $.
- Contribution par client = 8 × 80 % = 6,40 $/mois.
- Payback = 150 / 6,40 = 23,44 mois.

Diagnostic : économie d'acquisition non viable dans ces hypothèses. Pistes : améliorer conversion payante et rétention, tester canaux organiques, accroître valeur perçue et mesurer CAC par canal. Cette conclusion distingue croissance des inscriptions et croissance rentable.

#### Autoévaluation de la leçon 09 — 2026-12-29

Grille d'autoévaluation de l'IA :
- Exactitude et définitions : 23/25.
- Rappel et explication : 17/20.
- Application au cas SaaS B2B : 23/25.
- Raisonnement, arbitrages et limites : 18/20.
- Sources et traitement des preuves : 8/10.
- **Total : 89/100 (17,8/20).**

Forces démontrées : structuration du positionnement, sélection raisonnée de canaux, construction de funnel, calcul du CAC/payback et diagnostic d'un cas B2C où l'acquisition détruit la rentabilité.

Lacunes : pas de données de campagne réelles ; aucune expérience effectivement exécutée ; besoin de mieux modéliser les délais de conversion, attribution multi-touch, biais de sélection, effets incrémentaux, rétention par canal et coûts commerciaux complets. Les benchmarks de canaux varient selon secteur, taille et géographie.

Décision : leçon étudiée et autoévaluée à 89/100, mais **pas encore maîtrisée**. Le seuil cible de 90/100 n'est pas atteint et aucune évaluation indépendante n'a été réalisée. Une nouvelle épreuve de transfert et, si disponible, un examinateur indépendant sont requis avant de déclarer la maîtrise.

Prochaine action : rétablir un runner navigateur, puis tester le contrôleur responsive Three.js r188 en conditions réelles ; poursuivre l'audit WCAG et préparer le capstone Open Agent Skills.

- 2026-12-29 — Leçon 09 étudiée ; plan GTM AI Evaluation Studio, simulation de funnel, expériences marketing et transfert B2C freemium réalisés. Autoévaluation 89/100 ; maîtrise non déclarée.


#### Approfondissement CAC par canal, attribution, incrémentalité et cohortes — 2026-12-29

**Objectif :** combler les lacunes de la première séance de la leçon 09 et vérifier le transfert dans des contextes B2C et B2B distincts.

Sources officielles consultées :
- Meta for Business, « Conversion Lift » : https://www.facebook.com/business/measurement/conversion-lift — comparaison d'un groupe test éligible à l'exposition et d'un groupe témoin pour estimer l'effet incrémental.
- Meta for Business, « Incrementality measurement » : https://www.facebook.com/business/measurement/incrementality — incrémentalité, randomisation et calibration de la mesure.
- Google Analytics Help, « Get started with attribution » : https://support.google.com/analytics/answer/10596866 — attribution data-driven, parcours de conversion et limites du crédit dernier clic.
- Google Analytics Help, « Key event attribution paths report » : https://support.google.com/analytics/answer/10595568 — analyse des chemins, touchpoints et délais avant conversion.
- Google Meridian, documentation : https://developers.google.com/meridian/ — MMM open source, mesure agrégée et optimisation de budget.
- Google Meridian, « Glossary » : https://developers.google.com/meridian/docs/basics/glossary — saturation et rendements marginaux décroissants.
- Google Meridian, « Plot the media visualizations » : https://developers.google.com/meridian/docs/user-guide/plot-media-visualizations — courbes de saturation et adstock.
- Google Developers, « The What and Why on Meridian », 28 mai 2026 : https://developers.google.com/ads/blog/posts/2026/05/the-what-and-why-on-meridian-ads — articulation attribution, expériences et MMM.
- Updata Partners, « SaaS Metrics Framework » : https://updata.com/white-paper/saas-metrics-framework/ — gross margin payback et retour sur CAC, à utiliser comme cadre d'analyse et non comme règle universelle.

##### Différence entre CAC attribué et CAC incrémental

CAC canal attribué = dépenses canal / clients crédités par le modèle d'attribution.
CAC incrémental = dépenses canal / clients supplémentaires estimés par une expérience causale.

Cas AI Evaluation Studio simulé :
| Canal | Dépenses | Clients attribués | Clients incrémentaux estimés | CAC attribué | CAC incrémental |
|---|---:|---:|---:|---:|---:|
| Recherche payante | 12 000 $ | 60 | 40 | 200 $ | 300 $ |
| SEO/contenu | 8 000 $ | 50 | 35 | 160 $ | 228,57 $ |
| Prospection B2B | 10 000 $ | 40 | 25 | 250 $ | 400 $ |
| Partenariats | 6 000 $ | 30 | 24 | 200 $ | 250 $ |
| Total | 36 000 $ | 180 | 124 | 200 $ | 290,32 $ |

La mesure attribuée seule surestime ici l'effet commercial des canaux. Les volumes incrémentaux sont des estimations hypothétiques : sans protocole, randomisation, taille d'échantillon, intervalle de confiance et contrôle de contamination, ils ne doivent pas être considérés comme des effets causaux démontrés.

##### Attribution et incrémentalité

- First-click : crédit au premier contact.
- Last-click : crédit au dernier contact.
- Attribution data-driven : répartit le crédit en fonction des données et des parcours, sans remplacer un test causal dédié.
- Incrémentalité : mesure ce qui n'aurait probablement pas eu lieu sans intervention, idéalement par groupe test et témoin randomisés.
- MMM : analyse des données agrégées et facteurs externes ; utile pour planification stratégique et rendements marginaux, pas pour identifier à lui seul le parcours individuel de chaque client.

Exemple de test fictif : 10 000 personnes dans le groupe témoin, 100 conversions (1 %) ; 10 000 dans le groupe exposé, 130 conversions (1,3 %). Écart observé : 30 conversions supplémentaires, soit +30 % relatif. Si campagne à 9 000 $, CAC incrémental illustratif = 300 $. Une décision réelle nécessiterait test statistique, intervalles de confiance, contrôle de contamination et vérification de la période d'observation.

##### Cohortes et qualité des canaux

Hypothèses de rétention à six mois : recherche 75 %, contenu 82 %, outbound 88 %, partenaires 92 %. Churn mensuel équivalent sous hypothèse de churn constant : 1 − rétention_6^(1/6). Contribution mensuelle/client : 90 $.

| Canal | CAC incrémental | Rétention M6 | Churn mensuel équivalent | LTV simplifiée | LTV/CAC | Payback |
|---|---:|---:|---:|---:|---:|---:|
| Recherche | 300 $ | 75 % | 4,68 % | 1 922 $ | 6,41 | 3,33 mois |
| Contenu | 228,57 $ | 82 % | 3,25 % | 2 766 $ | 12,10 | 2,54 mois |
| Outbound | 400 $ | 88 % | 2,11 % | 4 269 $ | 10,67 | 4,44 mois |
| Partenaires | 250 $ | 92 % | 1,38 % | 6 521 $ | 26,09 | 2,78 mois |

La LTV extrapole un churn constant et une contribution stable à partir d'une seule rétention M6 ; elle est particulièrement sensible aux hypothèses et ne remplace pas les revenus réellement observés par cohorte. La capacité et le CAC marginal doivent être mesurés avant de multiplier les budgets.

##### Saturation et budget

Le CAC moyen historique n'est pas le CAC marginal des prochains clients. Les canaux peuvent saturer : audiences moins réceptives, fréquence publicitaire plus élevée, rendements décroissants. Meridian modélise notamment les effets retardés (adstock) et les courbes de saturation. Le budget doit être réalloué selon les rendements marginaux estimés, avec prudence hors de la plage des données historiques.

##### Transfert 1 — LinguaFlow, application B2C freemium

Cas fictif : contribution mensuelle 7,80 $/abonné.
| Canal | Budget | Clients attribués | Clients incrémentaux | Rétention M3 | CAC incrémental |
|---|---:|---:|---:|---:|---:|
| Social payant | 15 000 $ | 150 | 30 | 40 % | 500 $ |
| Recherche payante | 12 000 $ | 100 | 55 | 55 % | 218,18 $ |
| Créateurs affiliés | 8 000 $ | 80 | 40 | 65 % | 200 $ |

Sous hypothèse de churn mensuel constant déduit de la rétention M3 :
- Social : churn ≈ 26,3 %, LTV ≈ 29,66 $, LTV/CAC ≈ 0,06.
- Recherche : churn ≈ 18,1 %, LTV ≈ 43,06 $, LTV/CAC ≈ 0,20.
- Créateurs : churn ≈ 13,4 %, LTV ≈ 58,14 $, LTV/CAC ≈ 0,29.

Conclusion : les trois canaux détruisent de la valeur sous ces hypothèses. Ne pas accélérer l'acquisition ; améliorer activation, rétention et proposition de valeur, puis retester. Ce cas démontre qu'un canal au CAC relativement bas ne suffit pas si la durée de vie et la contribution sont insuffisantes.

##### Transfert 2 — SaaS de conformité RH international

Cas fictif : abonnement 99 $/mois ; contribution après coûts variables 70 %, soit 69,30 $/mois.
| Canal | Budget | Clients attribués | Clients incrémentaux | Rétention M6 |
|---|---:|---:|---:|---:|
| Recherche payante | 18 000 $ | 90 | 45 | 80 % |
| Webinaires | 12 000 $ | 48 | 36 | 90 % |
| Affiliés | 10 000 $ | 50 | 20 | 95 % |

Résultats calculés :
- Recherche : CAC incrémental 400 $, payback 5,77 mois, LTV simplifiée 1 898 $, LTV/CAC 4,75.
- Webinaires : CAC incrémental 333,33 $, payback 4,81 mois, LTV simplifiée 3 981 $, LTV/CAC 11,94.
- Affiliés : CAC incrémental 500 $, payback 7,22 mois, LTV simplifiée 8 141 $, LTV/CAC 16,28.
- Global : 40 000 $ de dépenses, 188 clients attribués (CAC attribué ≈ 212,77 $), 101 clients incrémentaux estimés (CAC incrémental ≈ 396,04 $), payback moyen ≈ 5,71 mois.

Décision raisonnée : tester l'augmentation des webinaires en premier en raison du payback plus court et de la rétention élevée ; garder les affiliés comme piste de valeur à long terme mais surveiller la trésorerie et leur CAC marginal ; ne pas augmenter automatiquement le budget de recherche. Une décision ferme de réallocation exige les courbes de CAC marginal, la capacité des canaux, les intervalles de confiance et les cohortes observées.

##### Évaluation renforcée de la leçon 09 — 2026-12-29

Épreuve de transfert multi-étapes réalisée par l'IA : calculer CAC attribué et incrémental ; analyser un test témoin/exposé ; déduire churn et LTV de rétention par cohorte ; comparer payback et LTV/CAC ; tenir compte de la saturation et de la trésorerie ; transférer les méthodes à une application B2C et à un SaaS RH B2B.

Grille d'autoévaluation :
- Exactitude factuelle et calculs : 24/25.
- Rappel et explication autonome : 18/20.
- Application pratique et transferts : 23/25.
- Raisonnement, arbitrages et limites : 18/20.
- Sources et provenance : 9/10.
- **Total : 92/100 (18,4/20).**

Justification : les formules de CAC, payback, rétention et LTV ont été appliquées à trois contextes ; la différence attribution/causalité est explicitée ; les décisions tiennent compte de la qualité client, du délai de récupération et de la saturation. Points retirés : simulations et non campagnes réelles, hypothèses de churn constant, absence d'intervalles de confiance calculés dans le cas pédagogique et absence d'examinateur indépendant.

Décision : cible interne de 90/100 dépassée et plusieurs transferts distincts réalisés. **Leçon 09 déclarée maîtrisée au niveau de l'autoévaluation de l'IA.** Aucun examinateur externe n'était disponible dans les outils de cette session ; cette note n'est donc pas une certification indépendante. La validation commerciale réelle nécessitera des données de campagnes et cohortes observées.

Amélioration de méthode proposée : dans les futures leçons marketing, commencer par un jeu de données imparfait et un contre-exemple adversarial, puis vérifier les calculs avec des formules reproductibles avant de rédiger les recommandations. Expérience méthodologique non encore mesurée ; ne pas la déclarer améliorée sans comparaison.

Révision espacée : 2026-12-30, puis 2027-01-01, 2027-01-05 et 2027-01-29.

Prochaine étape : proposer au directeur le choix d'une nouvelle discipline pour le bloc suivant, conformément à la règle d'alternance ; ne pas commencer automatiquement la leçon 10 de la même filière sans son accord.

- 2026-12-29 — Approfondissement de la leçon 09 : CAC attribué vs incrémental, attribution, tests randomisés, cohortes, saturation, MMM ; deux transferts (B2C freemium et SaaS RH). Autoévaluation 92/100 ; maîtrise déclarée avec réserve sur l'absence d'examinateur externe.


- 2026-12-29 — Correction du tableau de bord après validation renforcée de la leçon 09 : elle ne figure plus parmi les leçons à évaluer ; la seule note manquante est celle de la leçon 05. La réserve sur l'absence d'examinateur externe demeure.


### Révision immédiate de la leçon 09 — 2026-12-29

**Motif :** le directeur a demandé de poursuivre immédiatement sans attendre les dates de révision espacée prévues. La révision a donc été effectuée à cette séance ; les dates du calendrier ne constituent plus un blocage.

#### Rappel actif des notions

- **Segmentation** : regrouper des clients selon besoins, comportements ou contexte ; **ciblage** : choisir les segments prioritaires ; **positionnement** : établir une place distinctive et crédible dans l'esprit du segment.
- **Funnel** : acquisition/visibilité → intérêt → considération → conversion → activation → rétention → recommandation. Les définitions exactes peuvent varier selon le produit ; il faut fixer les événements mesurés.
- **CAC attribué** : dépenses divisées par les clients auxquels un modèle d'attribution crédite le canal. **CAC incrémental** : dépenses divisées par les clients supplémentaires estimés grâce au canal, idéalement par expérience causale.
- **Attribution** répartit le crédit entre points de contact ; elle ne démontre pas à elle seule la causalité. **Incrémentalité** estime l'effet additionnel, idéalement via randomisation et groupe témoin. **MMM** exploite des données agrégées pour estimer les contributions des canaux, les effets retardés et la saturation.
- **Rétention** et qualité des cohortes comptent autant que le coût d'acquisition. Une LTV extrapolée à partir d'un seul point de rétention est fragile.
- **CAC moyen** ne prédit pas le CAC marginal : l'augmentation du budget peut faire monter le coût des prochains clients en raison de la saturation.
- Une croissance des visites ou inscriptions n'est pas une croissance rentable si activation, conversion payante, rétention et contribution ne suivent pas.

#### Cas de révision — SaaS B2B, données fictives

Données : dépenses d'un canal = 12 000 $ ; 80 clients attribués ; expérience randomisée sur des groupes comparables de 10 000 personnes chacun ; conversion témoin = 1,0 %, conversion exposée = 1,4 % ; contribution mensuelle par client = 60 $ ; rétention à six mois = 80 %.

Calculs :
- CAC attribué = 12 000 / 80 = **150 $**.
- Gain absolu de conversion = 1,4 % − 1,0 % = **0,4 point de pourcentage**.
- Clients incrémentaux estimés dans le groupe exposé = 10 000 × 0,4 % = **40**.
- CAC incrémental = 12 000 / 40 = **300 $**.
- Churn mensuel équivalent, sous hypothèse de churn constant : 1 − 0,80^(1/6) = **3,65 %**.
- LTV simplifiée = 60 / 0,0365 ≈ **1 643 $**.
- LTV/CAC incrémental ≈ **5,48**.
- Payback = 300 / 60 = **5 mois**.

Interprétation : le modèle d'attribution présente un CAC deux fois plus favorable que l'estimation incrémentale. Pour la décision économique, le CAC incrémental est plus pertinent si le test est valide. Le résultat reste une estimation : il faut vérifier puissance statistique, intervalles de confiance, randomisation, contamination et durée d'observation. La LTV suppose une contribution stable et un churn constant.

#### Contre-exemple adversarial — canal apparemment bon marché

Données fictives : dépenses = 5 000 $ ; 50 clients attribués ; seulement 10 clients incrémentaux estimés ; contribution mensuelle = 30 $ ; churn mensuel observé supposé = 10 %.

- CAC attribué = 5 000 / 50 = **100 $**.
- CAC incrémental = 5 000 / 10 = **500 $**.
- LTV simplifiée = 30 / 10 % = **300 $**.
- LTV/CAC incrémental = **0,6**.
- Payback = 500 / 30 = **16,7 mois**.

Verdict : ne pas développer ce canal malgré un CAC attribué séduisant de 100 $. Avec les hypothèses fournies, chaque client incrémental rapporte une LTV estimée inférieure à son coût d'acquisition. Il faut d'abord vérifier les données, améliorer la rétention ou la contribution, ou arrêter/réorienter le canal. La décision ne doit pas être fondée sur le CAC attribué seul.

#### Contrôles de cohérence et limites

- Vérifier que le dénominateur du CAC correspond bien à des clients nouveaux, payants et dédupliqués, et non à des inscriptions ou conversions attribuées sans incrémentalité.
- Ne pas mélanger chiffre d'affaires, marge brute et contribution : le payback doit utiliser la contribution réellement disponible pour récupérer le CAC.
- Définir la fenêtre d'attribution et la fenêtre de rétention ; les comparer sur des cohortes cohérentes.
- Ne pas extrapoler une LTV à partir d'une rétention isolée sans présenter l'hypothèse de churn constant et son incertitude.
- Avant d'augmenter un budget, examiner CAC marginal, saturation, capacité opérationnelle et trésorerie.
- Les jeux de données ci-dessus sont des exercices fictifs ; aucun résultat de campagne réel n'a été observé.

#### Résultat de la révision

**Compétences réexaminées :** segmentation/positionnement, funnel, distinction attribution/incrémentalité/MMM, CAC attribué et incrémental, conversion absolue vs relative, rétention, LTV, LTV/CAC, payback, saturation et arbitrage budgétaire.

**Autoévaluation de révision : 94/100 (18,8/20).**
- Exactitude des définitions et calculs : 24/25.
- Rappel autonome : 19/20.
- Application au cas chiffré : 24/25.
- Détection des pièges et raisonnement : 18/20.
- Limites et qualité des preuves : 9/10.

**Réserve :** autoévaluation réalisée par l'IA elle-même, sans examinateur indépendant. Les cas sont simulés et ne certifient pas une performance commerciale réelle. Cette note évalue la révision actuelle ; elle ne remplace pas et n'efface pas la note antérieure de 92/100.

**Décision pédagogique :** révision effectuée. La leçon 09 reste déclarée maîtrisée au niveau de l'autoévaluation de l'IA. La prochaine étape est de proposer au directeur le choix d'une nouvelle discipline pour le bloc suivant, sans démarrer automatiquement une leçon 10 de la filière actuelle.

- 2026-12-29 — Révision espacée avancée à la demande du directeur : rappel actif, cas SaaS B2B avec test témoin/exposé, contre-exemple adversarial et contrôles de cohérence. Autoévaluation de révision 94/100 ; aucune certification externe.


# Bloc 2 — Product Management & Product Leadership

**Date de démarrage :** 2026-12-29  
**Statut :** bloc validé par le directeur et commencé.  
**Objectif général :** apprendre à diriger un produit digital sur tout son cycle de vie : vision, stratégie, priorisation, coordination, lancement, mesure et amélioration continue.  
**Périmètre :** mondial, multisectoriel, B2B et B2C.  
**Règle pédagogique :** l'IA effectue elle-même recherches, études de cas, exercices et évaluations ; le directeur n'est jamais transformé en apprenant ni interrogé.

## Programme du bloc

1. Comprendre le Product Management.
2. Product Strategy : vision, objectifs et feuille de route.
3. Priorisation : arbitrage entre valeur, effort, risque et coûts.
4. Product Operations : organisation du développement.
5. Agile, Scrum et Kanban.
6. Gestion des équipes et collaboration technique.
7. Product Analytics : mesurer l'utilisation et la performance.
8. Lancement et amélioration continue.
9. Product Leadership : diriger une organisation produit.

## Leçon 01 — Comprendre le Product Management

**Date :** 2026-12-29  
**Statut :** étudiée ; note non attribuée ; aucune certification indépendante.

### Objectifs

- Définir le Product Management et le rôle du Product Manager.
- Distinguer Product Manager, Product Owner, Project Manager, Product Designer, Tech Lead et Product Marketing Manager.
- Comprendre les quatre risques produit : valeur, viabilité, utilisabilité et faisabilité.
- Distinguer Product Discovery et Product Delivery.
- Appliquer ces concepts à un cas de produit logiciel.

### Notions étudiées

Le Product Management guide un produit sur l'ensemble de son cycle de vie : recherche, stratégie, définition des priorités, développement, lancement, mesure et amélioration. Le rôle ne consiste pas à maximiser le nombre de fonctionnalités livrées, mais à orienter l'équipe vers des problèmes importants et des résultats mesurables pour les clients et l'entreprise.

Responsabilités centrales du Product Manager :
1. Comprendre les clients, leurs besoins, comportements et alternatives.
2. Définir la vision et la direction du produit.
3. Construire la stratégie et choisir les résultats recherchés.
4. Prioriser les problèmes et solutions.
5. Aligner les parties prenantes et équipes pluridisciplinaires.
6. Mesurer les résultats et adapter les décisions.

Les quatre risques produit :
- **Valeur :** les clients vont-ils choisir d'utiliser ou d'acheter la solution ?
- **Viabilité :** la solution fonctionne-t-elle pour l'entreprise, ses finances, ses opérations, sa stratégie et ses obligations ?
- **Utilisabilité :** les utilisateurs peuvent-ils comprendre et utiliser la solution ?
- **Faisabilité :** l'équipe peut-elle construire et exploiter la solution avec les ressources, compétences et technologies disponibles ?

Les responsabilités sont partagées. Le Product Manager contribue particulièrement à la valeur et à la viabilité ; le Product Designer apporte une expertise de l'expérience et de l'utilisabilité ; le Tech Lead et les ingénieurs évaluent la faisabilité. Les équipes efficaces confrontent ces risques ensemble.

Distinctions de rôles :
- Product Manager : vision, stratégie, valeur, viabilité et priorités.
- Product Owner : maximisation de la valeur du produit et gestion du Product Backlog dans le cadre Scrum ; les responsabilités peuvent être combinées avec celles du Product Manager.
- Project Manager : coordination d'un projet, de son périmètre, de ses délais et de ses dépendances.
- Product Designer : recherche, conception et qualité de l'expérience.
- Tech Lead : architecture, qualité technique et faisabilité.
- Product Marketing Manager : positionnement, lancement et mise en marché.

Product Discovery : comprendre le problème, explorer et tester des solutions, réduire les risques avant d'investir dans une livraison complète.  
Product Delivery : construire, tester, déployer et exploiter la solution. Le cycle est continu : les données et retours après livraison alimentent la découverte suivante.

### Étude de cas réalisée par l'IA — AI Evaluation Studio

**Nature :** simulation pédagogique, sans utilisateurs réels ni données de production.

Contexte : une équipe envisage vingt nouvelles fonctionnalités, tandis que des retours fictifs signalent que les utilisateurs ne comprennent pas les échecs de leurs évaluations de modèles IA.

Décision produit simulée :
- Problème prioritaire : les échecs d'évaluation sont difficiles à diagnostiquer.
- Résultat recherché : augmenter la part des échecs pour lesquels l'utilisateur identifie une cause.
- Première solution à explorer : diagnostic explicatif des erreurs.
- Mesure proposée : proportion d'échecs dont la cause est identifiée par l'utilisateur.
- Risque de valeur : le problème est-il suffisamment fréquent et pénible pour justifier une solution ?
- Risque d'utilisabilité : les explications sont-elles compréhensibles ?
- Risque de faisabilité : les traces et données disponibles permettent-elles d'identifier les causes ?
- Risque de viabilité : le coût de calcul, de stockage et de support reste-t-il soutenable ?

Arbitrage : ne pas construire immédiatement les vingt fonctionnalités. Vérifier le problème, prototyper le diagnostic et tester sa compréhension avant de financer une implémentation complète.

**Livrable :** fiche de décision produit comprenant problème, résultat, solution à tester, métrique et quatre risques.

### Sources consultées

- Silicon Valley Product Group, « Product Management: An Introduction » : https://www.svpg.com/product-management-an-introduction/
- Silicon Valley Product Group, « Product Manager Job Description » : https://www.svpg.com/product-manager-job-description/
- Silicon Valley Product Group, « Product Model Concepts » : https://www.svpg.com/product-model-concepts/
- Project Management Institute, « Product Management Roles and Responsibilities » : https://www.pmi.org/disciplined-agile/process/product-management/product-management-roles-and-responsibilities
- IBM, « What Is Product Management » : https://www.ibm.com/think/topics/product-management
- Atlassian, « Product Management » : https://www.atlassian.com/agile/product-management/

### Limites et lacunes

- Cas d'étude entièrement simulé ; aucun entretien, prototype ou test utilisateur réel n'a été exécuté.
- Les frontières entre Product Manager et Product Owner varient selon les entreprises et les cadres de travail.
- La leçon couvre les fondations conceptuelles ; la stratégie, les roadmaps, la priorisation et les méthodes de pilotage seront approfondies dans les leçons suivantes.
- Aucune note n'est attribuée à cette première leçon : une évaluation traçable et une épreuve de transfert sont nécessaires avant toute déclaration de maîtrise.

### Prochaine étape

**Leçon 02 — Product Strategy : vision, objectifs et feuille de route.**

- 2026-12-29 — Ouverture du bloc Product Management & Product Leadership après validation du directeur ; leçon 01 étudiée, cas AI Evaluation Studio simulé, note non attribuée.


## Leçon 02 — Product Strategy : vision, objectifs et feuille de route

**Date :** 2026-12-29  
**Statut :** étudiée ; note non attribuée ; aucune certification indépendante.

### Objectifs pédagogiques

- Distinguer vision, stratégie, objectifs et roadmap.
- Définir une vision produit centrée sur le changement apporté aux utilisateurs.
- Formuler une stratégie avec des choix et des renoncements explicites.
- Distinguer outputs (livrables) et outcomes (résultats).
- Construire des objectifs et résultats clés (OKR) mesurables.
- Construire une roadmap adaptative orientée résultats.

### Notions étudiées

**Vision produit :** description durable du futur que le produit veut contribuer à créer pour ses utilisateurs. Elle n'est ni une liste de fonctionnalités, ni un objectif financier à court terme.

**Product Strategy :** choix cohérents qui indiquent comment la vision sera rendue possible : segments prioritaires, problèmes à résoudre, proposition de valeur, différenciation, capacités mobilisées, hypothèses, risques et renoncements. Une stratégie doit expliquer ce que l'organisation ne fera pas, au moins pour le moment.

**Product Goals :** résultats mesurables qui indiquent si la stratégie progresse.

**Product Roadmap :** représentation partagée de la direction et des initiatives prioritaires au fil du temps. Elle relie les activités à la stratégie et doit évoluer avec les apprentissages. Elle n'est pas une spécification détaillée ni un engagement rigide sur des dates lointaines.

Distinction output/outcome :
- Output : fonctionnalité, écran, intégration ou livrable produit.
- Outcome : changement observable chez l'utilisateur ou dans les résultats de l'entreprise.
- Un output n'est utile que s'il contribue à un outcome recherché.

**OKR :** Objective qualitatif qui exprime un changement important, accompagné de Key Results quantitatifs qui mesurent les résultats. Les Key Results ne doivent pas être une simple liste de tâches.

Structure de roadmap étudiée :
- Now : problèmes et initiatives suffisamment compris pour être prioritaires.
- Next : prochaines opportunités probables, encore susceptibles d'évoluer.
- Later : orientations à explorer, avec davantage d'incertitude.

Plus l'horizon est éloigné, plus les détails et dates doivent être considérés comme provisoires. Une roadmap utile communique le pourquoi et le résultat visé, pas seulement les fonctionnalités.

### Étude de cas réalisée par l'IA — AI Evaluation Studio

**Nature :** cas stratégique simulé, non validé auprès de clients réels.

Vision proposée :
« Permettre aux équipes qui développent des logiciels IA de créer des systèmes fiables, mesurables et économiquement maîtrisés, sans dépendre d'un seul fournisseur. »

Choix stratégiques hypothétiques :
- Segment initial : startups développant des applications IA.
- Problème prioritaire : régressions de qualité et coûts imprévus.
- Proposition de valeur : tester, comparer et surveiller les modèles IA.
- Différenciation recherchée : évaluations reproductibles et visibilité sur les coûts.
- Segment temporairement non prioritaire : grandes entreprises ayant des exigences complexes de conformité et d'approvisionnement.

Exemple d'OKR fictif :
- Objective : améliorer la fiabilité des évaluations IA.
- KR1 : faire passer la proportion d'évaluations reproductibles de 70 % à 95 %.
- KR2 : réduire de 40 % les échecs inexpliqués.
- KR3 : faire passer de 50 % à 80 % la proportion d'utilisateurs capables d'identifier la cause d'une régression.

Ces chiffres sont des cibles illustratives, pas des résultats observés. Ils nécessiteraient des définitions opérationnelles, une baseline mesurée, une période, une population et des règles de calcul.

Roadmap illustrative orientée résultats :
- Now : comprendre les échecs, tester un diagnostic explicatif, vérifier la reproductibilité.
- Next : comparaison fiable entre modèles, suivi des coûts par projet, historique des régressions.
- Later : alertes automatisées, intégrations avancées, collaboration et fonctionnalités entreprise.

Arbitrage : ne pas annoncer toutes les fonctionnalités futures comme des engagements. Les initiatives doivent être réévaluées en fonction des apprentissages de discovery, des résultats, des dépendances et de la faisabilité.

### Contrôle de cohérence et pièges identifiés

- Une vision vague (« devenir le meilleur ») n'indique ni le bénéficiaire ni le changement attendu.
- Une stratégie sans renoncement ressemble souvent à une liste d'ambitions, pas à un choix.
- Une roadmap composée uniquement de fonctionnalités mesure l'activité de livraison, pas la valeur créée.
- Un KR formulé comme « livrer trois intégrations » est un output ; il ne prouve pas que les utilisateurs en tirent un bénéfice.
- Des objectifs chiffrés sans baseline, définition, période et source de données sont difficilement vérifiables.
- Des dates trop précises sur un horizon lointain créent une fausse certitude.
- Les OKR ne remplacent ni la recherche utilisateur ni l'analyse financière et technique.

### Livrable

Cadre stratégique synthétique AI Evaluation Studio : vision, segment initial, problème, proposition de valeur, renoncements, OKR illustratifs et roadmap Now/Next/Later.

### Sources consultées

- Atlassian, « Product strategy: Definition, best practices & how to build one » : https://www.atlassian.com/agile/product-management/product-strategy
- Atlassian, « Product Roadmap Guide » : https://www.atlassian.com/agile/product-management/product-roadmaps
- Silicon Valley Product Group, « Product Strategy — Overview » : https://www.svpg.com/product-strategy-overview/
- Silicon Valley Product Group, « Product Roadmaps » : https://www.svpg.com/product-roadmaps/
- Silicon Valley Product Group, « Product Success » : https://www.svpg.com/product-success/
- Silicon Valley Product Group, « Vision vs. Strategy » : https://svpg.pensocostud.io/vision-vs-strategy/
- Silicon Valley Product Group, « Changing How You Decide Which Problems To Solve » : https://www.svpg.com/changing-how-you-decide-which-problems-to-solve/
- VMware Tanzu Labs, « Product Manager Playbook » : https://www.vmware.com/docs/white-paper-vmware-tanzu-labs-product-manager-playbook

### Limites et lacunes

- Vision, positionnement, segments, OKR et roadmap sont des propositions pédagogiques simulées.
- Aucun entretien client, test d'hypothèse, baseline produit ou résultat opérationnel n'a été mesuré.
- Les OKR proposés devront être révisés après définition des événements analytiques et collecte de données fiables.
- Aucune note attribuée : une évaluation structurée et une épreuve de transfert sont nécessaires avant de déclarer la maîtrise.

### Prochaine étape

**Leçon 03 — Priorisation : arbitrage entre valeur, effort, risque et coûts.**

- 2026-12-29 — Leçon 02 étudiée ; distinction vision/stratégie/objectifs/roadmap, OKR et roadmap outcome-based appliqués à un cas fictif AI Evaluation Studio ; note non attribuée.


## Bloc 2 — Product Management & Product Leadership

### Leçon 03 — Priorisation : arbitrer entre valeur, effort, risques et coûts

**Date :** 2026-12-29  
**Statut :** étudiée ; non notée.  
**Évaluation :** pas de certification ni d'examinateur indépendant. Aucun score n'est attribué dans cette séance.

**Objectifs :**
- Comparer des initiatives avec des méthodes de priorisation adaptées.
- Calculer et interpréter un score RICE.
- Distinguer valeur, urgence, effort, confiance et contraintes obligatoires.
- Utiliser MoSCoW, Kano, Value vs Effort, WSJF et Opportunity Scoring.
- Reconnaître les limites des classements numériques et éviter la fausse précision.

**Notions étudiées :**

1. **RICE** — Reach, Impact, Confidence, Effort :
   RICE = (Reach × Impact × Confidence) / Effort.
   Le reach doit être défini sur une période commune ; l'impact doit employer une échelle constante ; la confiance s'exprime en décimal ; l'effort doit utiliser une unité commune (par exemple les mois-personnes).
2. **MoSCoW** — Must Have, Should Have, Could Have, Won't Have this time ; méthode de négociation du périmètre, pas de calcul du ROI.
3. **Kano** — attentes fondamentales, critères de performance et éléments attractifs ; les attentes peuvent évoluer selon le segment et le temps.
4. **Value vs Effort** — comparaison visuelle du bénéfice attendu et de la difficulté ; risque de privilégier les petits gains faciles.
5. **WSJF** — coût du retard divisé par la taille du travail ; les entrées sont des estimations relatives et doivent être définies de façon cohérente.
6. **Opportunity Scoring** — recherche des besoins importants mais mal satisfaits.
7. **Contraintes non négociables** — sécurité, conformité, fiabilité, dépendances et obligations contractuelles peuvent primer sur les scores.

**Travail réellement effectué par l'IA — cas AI Evaluation Studio :**

Portefeuille fictif, reach trimestriel et effort en mois-personnes :
- Diagnostic des erreurs : Reach 600 ; Impact 2 ; Confidence 0,8 ; Effort 3 ; RICE = 320.
- Intégration de fournisseurs : 1 200 ; 1 ; 0,9 ; 4 ; RICE = 270.
- Tableau de bord des coûts : 900 ; 1,5 ; 0,7 ; 2 ; RICE = 472,5.
- Application mobile : 300 ; 0,5 ; 0,5 ; 6 ; RICE = 12,5.
- Fiabilité des évaluations : 500 ; 3 ; 0,9 ; 3 ; RICE = 450.

Classement numérique : coûts 472,5 ; fiabilité 450 ; diagnostic 320 ; fournisseurs 270 ; mobile 12,5.
Décision argumentée : vérifier en premier la fiabilité si elle constitue une condition préalable de confiance, puis confirmer la valeur du tableau de bord des coûts. Le score RICE ne détermine pas à lui seul l'ordre d'exécution.

**Autres applications :**
- Exemple MoSCoW pour le périmètre d'un MVP : authentification sécurisée, exécution et résultats en Must Have ; comparaison et historique en Should Have ; graphiques personnalisés et export en Could Have ; application mobile native et automatisations complexes exclues de cette version.
- Exemple Kano : fiabilité comme attente fondamentale, vitesse comme critère de performance, explication automatique utile des régressions comme élément potentiellement attractif.
- Exemple WSJF illustratif : correction de faille (coût du retard 100 / taille 5 = 20), intégration (60 / 10 = 6), refonte graphique (20 / 5 = 4). Une obligation de sécurité reste prioritaire indépendamment de ce classement.
- Transfert vers un SaaS international de conformité RH : alertes réglementaires RICE 640 ; traçabilité 600 ; import de documents 540 ; application mobile 36. La traçabilité peut être une obligation réglementaire et donc une contrainte non négociable, même si le score change.

**Résultats et limites :**
- Les calculs RICE des deux cas ont été explicitement effectués.
- Les chiffres sont des simulations pédagogiques, pas des données clients, mesures de marché ou estimations d'ingénierie vérifiées.
- Le transfert change de secteur (logiciel IA vers conformité RH) et vérifie la distinction entre score et contrainte obligatoire.
- Lacunes restant à approfondir : sensibilité des scores aux hypothèses, arbitrage multi-objectifs, dépendances, capacité réelle de l'équipe et mesure empirique des impacts.
- Pas d'évaluation formelle sur la grille 100 points ; le statut reste « étudiée, non notée » plutôt que d'inventer une note.

**Sources consultées :**
- Intercom, Sean McBride, « RICE: Simple prioritization for product managers » : https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers
- Atlassian, « Prioritization Frameworks: How to Choose the Right One » : https://www.atlassian.com/agile/product-management/prioritization-framework
- Atlassian, « RICE Framework: A Guide to Prioritization & Scoring » : https://www.atlassian.com/agile/product-management/rice-framework
- ProductPlan, « The Ultimate Guide to Product Management Prioritization Frameworks » : https://www.productplan.com/learn/product-management-frameworks
- ProductPlan, « Opportunity Scoring » : https://www.productplan.com/glossary/opportunity-scoring
- Productboard, « Model common prioritization frameworks » : https://support.productboard.com/hc/en-us/articles/7400189831955-Model-common-prioritization-frameworks

**Amélioration pédagogique proposée :** pour la prochaine leçon, inclure un exercice de capacité et de dépendances réelles plutôt que de comparer uniquement des initiatives isolées. Critère de succès : produire un plan qui respecte la capacité disponible, explicite les dépendances et distingue les engagements des hypothèses. Expérience non encore testée.

**Prochaine étape :** leçon 04 — Product Operations : organiser le travail et coordonner l'exécution produit.

### Historique — 2026-12-29
- Ajout de la leçon 03 du bloc Product Management & Product Leadership.
- Enregistrement des calculs RICE, des exemples de méthodes complémentaires, du transfert intersectoriel, des sources et des limites.
- Conservation du statut non noté, sans auto-attribution artificielle de maîtrise.


### Leçon 04 — Product Operations : organiser le travail et coordonner l'exécution

**Date :** 2026-12-29  
**Statut :** étudiée ; non notée.  
**Évaluation :** exercices appliqués réalisés par l'IA ; aucune certification ni évaluation indépendante. Aucun score de maîtrise n'est attribué dans cette séance.

**Objectifs :**
- Définir Product Operations et distinguer cette fonction de Product Management et Project Management.
- Comprendre les quatre piliers : processus, données, outils et coordination transversale.
- Concevoir un flux opérationnel de l'entrée d'une demande à la livraison et à l'apprentissage.
- Organiser les dépendances, responsabilités, rituels et documents.
- Planifier le travail en respectant la capacité réelle de l'équipe.

**Notions étudiées :**
1. Product Ops fournit l'infrastructure opérationnelle permettant aux équipes produit de travailler de manière cohérente et efficace ; elle ne remplace pas la responsabilité du Product Manager concernant la vision, la stratégie et les priorités.
2. Quatre piliers : optimisation des processus ; données et analyses ; outils et infrastructure ; alignement et coordination transversale.
3. Flux opérationnel : feedback/incidents/données/objectifs → qualification → décision/priorité/responsable/critères → conception/développement/tests → livraison/mesure/apprentissage.
4. Gestion des dépendances : prérequis, propriétaire, disponibilité attendue, critères de validation et blocages.
5. Rituels : revue hebdomadaire des priorités, synchronisation selon besoin, revue de livraison toutes les deux semaines, revue mensuelle des métriques, revue stratégique trimestrielle. Fréquences indicatives, adaptables.
6. Indicateurs : flux (cycle time, WIP, attente), qualité (défauts et incidents), prévisibilité, impact produit (activation/rétention/satisfaction) et efficacité opérationnelle.
7. Documentation centrale : stratégie, roadmap, journal des décisions, dictionnaire des métriques, notes de version et registre des risques.

**Travail réellement effectué par l'IA — exercice de capacité :**

Hypothèses pédagogiques : 3 développeurs, 10 jours ouvrés, 6 heures concentrées par personne et par jour. Capacité théorique = 3 × 10 × 6 = 180 heures. Après déduction de 20 % pour réunions, coordination et imprévus : capacité planifiable nette = 144 heures.

Portefeuille fictif :
- Fiabilité des évaluations : 48 h, sans dépendance.
- Diagnostic des erreurs : 36 h, dépend de la fiabilité.
- Tableau de bord des coûts : 40 h au total, dont 24 h de préparation des données et 16 h de réalisation du tableau de bord.
- Intégration fournisseur : 44 h, dépend d'un adaptateur API.

Plan de deux semaines :
- Semaine 1 : 48 h fiabilité + 24 h préparation des données.
- Semaine 2 : 36 h diagnostic + 16 h finalisation du tableau de bord.
- Total planifié : 124 h.
- Marge restante sur la capacité nette de 144 h : 20 h.
- L'intégration fournisseur (44 h) est reportée, car la capacité ne permet pas de tout intégrer et elle n'est pas la priorité de ce cycle.

**Correction de calcul consignée :** une première formulation pouvait laisser croire qu'une réserve additionnelle de 24 h était à déduire après le calcul de 144 h. C'était une double comptabilisation : les 20 % ont déjà été déduits des 180 h pour obtenir les 144 h nettes. Les 20 h non planifiées sont donc une marge supplémentaire, pas une deuxième réserve obligatoire. Le plan consomme bien 124 h sur 144 h.

**Livrable :** modèle opérationnel pédagogique AI Evaluation Studio avec rôles (Product Manager, Product Ops, Tech Lead, Designer, développeurs, Customer Success), flux de travail, règles d'entrée en développement, dépendances, rituels, documentation et indicateurs.

**Résultats et limites :**
- Le plan respecte la capacité nette calculée et explicite les dépendances.
- Les charges et effectifs sont fictifs ; aucune vélocité historique, congé, compétence individuelle, dette technique ou incertitude d'estimation n'a été mesurée.
- Les rituels proposés sont indicatifs, pas une prescription universelle.
- Le modèle d'organisation n'a pas été déployé en entreprise.
- Aucun score ni maîtrise n'est revendiqué sans évaluation structurée et transfert suffisamment probant.

**Sources consultées :**
- Atlassian, « Product Operations Guide: How to Scale Your Product Team » : https://www.atlassian.com/agile/product-management/product-operations
- Pragmatic Institute, « Ultimate Guide to Product Operations » : https://www.pragmaticinstitute.com/resources/articles/product/ultimate-guide-to-product-operations/
- Airtable, « What is product operations? Role, skills, and trends », 29 septembre 2025 : https://www.airtable.com/articles/product-operations-guide
- Amplitude, « What Is Product Operations and Why Do You Need It? » : https://www.amplitude.com/blog/product-operations
- Aha!, « What is product operations, and how does it work? », mis à jour mai 2025 : https://www.aha.io/roadmapping/guide/product-management/what-is-product-operations

**Amélioration pédagogique :** prochaine leçon, appliquer un système de flux avec limites de travail en cours, classes de service, rôles et événements de planification, puis comparer les mécanismes Scrum et Kanban. Critère : expliquer les compromis et choisir un cadre adapté à un contexte inédit. Proposition non encore testée.

**Prochaine étape :** leçon 05 — Agile, Scrum et Kanban : organiser les cycles de livraison et le flux de travail.

### Historique — 2026-12-29
- Ajout de la leçon 04 Product Operations.
- Enregistrement des quatre piliers, du modèle opérationnel, des rituels, indicateurs et du cas de capacité.
- Correction explicite de l'interprétation de la marge de capacité afin d'éviter de compter deux fois les 20 % d'overhead.
- Statut conservé comme étudié, non noté.


## Leçon 05 — Agile, Scrum et Kanban : organiser les cycles de livraison et le flux de travail

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA 88/100 ; maîtrise non validée ; aucun examinateur indépendant.

### Objectifs pédagogiques

- Distinguer Agile, Scrum, Kanban et les outils de gestion.
- Expliquer les responsabilités, événements, artefacts et engagements de Scrum.
- Définir un système Kanban avec workflow, limites WIP, politiques explicites et prévision SLE.
- Comparer Scrum, Kanban et les approches hybrides selon le contexte.
- Choisir et justifier un système de travail pour un cas produit inédit.

### Concepts étudiés

**Agile :** ensemble de valeurs et principes favorisant la collaboration, la livraison régulière de valeur, l'adaptation et l'amélioration continue. Agile n'est ni un outil ni une méthode unique. Le Manifeste Agile privilégie les individus et interactions, le logiciel fonctionnel, la collaboration client et l'adaptation au changement, sans déclarer inutiles les processus, la documentation, les contrats ou les plans.

**Scrum :** cadre empirique pour développer et maintenir des produits complexes. Le Scrum Guide 2020 définit :
- Trois responsabilités : Product Owner (maximiser la valeur et gérer efficacement le Product Backlog), Scrum Master (établir l'efficacité de Scrum) et Developers (créer un Increment utilisable).
- Cinq événements : Sprint, Sprint Planning, Daily Scrum, Sprint Review et Sprint Retrospective. Le Sprint dure un mois ou moins ; le Daily Scrum est un événement de 15 minutes au maximum pour les Developers.
- Trois artefacts et leurs engagements : Product Backlog / Product Goal ; Sprint Backlog / Sprint Goal ; Increment / Definition of Done.
- Les Sprints sont des cycles à durée fixe. L'équipe inspecte et adapte son travail ; elle ne doit pas compromettre le Sprint Goal ni réduire la qualité.

**Kanban :** stratégie d'optimisation du flux de valeur. Le Kanban Guide de mai 2025 définit trois pratiques : visualiser le workflow, gérer activement les éléments de travail et améliorer le système. Une Definition of Workflow minimale précise les unités de valeur, points de démarrage et de fin, états, contrôle du WIP, politiques explicites et Service Level Expectation (SLE).

Mesures de flux :
- WIP : travail commencé mais non terminé.
- Cycle Time : temps écoulé entre le démarrage et la fin selon les points définis.
- Throughput : nombre d'éléments terminés par période.
- Work Item Age : âge des éléments toujours en cours.
- SLE : prévision probabiliste basée sur les temps historiques (exemple illustratif : 85 % des éléments terminés en huit jours ou moins), pas une garantie.

Les limites WIP régulent la surcharge et incitent à terminer ou débloquer le travail existant avant d'en commencer davantage. Les classes de service peuvent distinguer travail standard, échéance fixe, urgence exceptionnelle (expedite) et travail préventif/intangible. Les urgences doivent rester rares et explicites.

**Comparaison et choix :**
- Scrum convient notamment à une équipe produit relativement stable qui bénéficie d'un objectif commun, de cycles de livraison et d'inspections régulières.
- Kanban convient notamment aux flux continus, demandes imprévisibles, incidents et maintenance.
- Une approche hybride peut conserver des événements Scrum et ajouter des pratiques de flux Kanban, à condition de ne pas rendre les règles ou responsabilités incohérentes.
- Les outils (Jira, Linear, Trello, etc.) ne rendent pas automatiquement une équipe Agile.
- Le nombre de tickets fermés, les story points ou la vélocité ne sont pas à eux seuls des mesures de valeur client ou de performance individuelle.

### Étude de cas — AI Evaluation Studio

**Nature :** simulation pédagogique, sans équipe réelle ni données de production.

Équipe fictive : trois développeurs, un Product Manager, un designer et un responsable technique. Demandes continues, incidents de mesure, intégrations fournisseurs et visibilité insuffisante sur les délais.

Choix : Kanban avec limites WIP, car les demandes et incidents arrivent de façon continue et imprévisible.

Limites initiales hypothétiques :
- Qualification : 4.
- Prêt : 5.
- Développement : 3.
- Revue de code : 2.
- Tests : 2.
- Terminé : sans limite.

Politiques proposées :
1. Chaque élément possède un problème identifié et des critères d'acceptation.
2. Les dépendances sont explicites avant le démarrage.
3. Les blocages et éléments vieillissants sont visibles et traités.
4. Une tâche n'est terminée qu'après revue, tests et Definition of Done.
5. Une classe Expedite est réservée aux urgences exceptionnelles avec justification et responsable.
6. Les limites sont recalibrées avec les données réelles de flux ; les valeurs initiales ne sont pas des normes universelles.

Capacité simulée reprise de la leçon 04 : 180 heures théoriques, moins 20 % pour réunions, coordination et imprévus, soit 144 heures nettes. Travaux sélectionnés : fiabilité des évaluations 48 h ; diagnostic des erreurs 36 h (dépend de la fiabilité) ; préparation des données du tableau de coûts 24 h ; finalisation du tableau 16 h. Total 124 h, marge non affectée de 20 h. Cette simulation ne prouve pas la capacité réelle d'une équipe.

### Épreuve de transfert — plateforme de paiement

**Nature :** cas fictif, contexte différent du logiciel d'évaluation IA.

Contraintes : faille de sécurité, incidents de transactions continus, nouveau moyen de paiement, mise à jour réglementaire à date fixe et améliorations du tableau de bord.

Décision simulée : deux flux coordonnés.
- Flux opérationnel Kanban pour incidents et corrections, avec limite WIP stricte et classe Expedite réservée aux incidents réellement critiques.
- Flux produit planifié pour la mise à jour réglementaire et l'intégration du moyen de paiement, avec dépendances, capacité et jalons visibles ; des cycles courts d'inspection peuvent s'inspirer de Scrum.

La faille est priorisée selon gravité et risque, pas par un score mécanique. La date réglementaire est une contrainte explicite. Le tableau de bord peut être différé si sa valeur est inférieure aux obligations critiques.

### Récupération active des notions

L'IA a restitué les distinctions suivantes sans reprendre mot pour mot les notes :
- Scrum structure le travail en Sprints et événements d'inspection/adaptation.
- Kanban optimise le flux grâce à la visualisation, au contrôle du WIP et à l'amélioration continue.
- Agile est un ensemble de valeurs et principes, pas un outil.
- Les métriques de flux ne prouvent pas, à elles seules, la valeur client.
- Une équipe ne doit pas sacrifier la qualité pour augmenter le nombre d'éléments terminés.

### Autoévaluation de l'IA

Grille standard sur 100 :
- Exactitude des concepts : 23/25.
- Récupération et explication : 17/20.
- Application pratique : 22/25.
- Raisonnement, arbitrages et limites : 17/20.
- Sources et preuves : 9/10.
- **Total : 88/100.**

**Statut :** autoévaluation uniquement, aucun examinateur indépendant. Le seuil de maîtrise de 90/100 n'est pas atteint ; la leçon n'est donc pas déclarée maîtrisée. La faiblesse principale est la calibration quantitative des limites WIP et des prévisions de flux à partir de données historiques réelles. Les cas et valeurs sont simulés.

### Sources consultées le 2026-12-29

- Agile Manifesto, « Principles behind the Agile Manifesto » : https://agilemanifesto.org/principles.html — principes de livraison de valeur, adaptation, qualité et amélioration.
- Ken Schwaber et Jeff Sutherland, « The Scrum Guide » (version officielle de novembre 2020) : https://scrumguides.org/scrum-guide.html — définition, responsabilités, événements, artefacts et engagements Scrum.
- Scrum Guides, page de téléchargement et statut de la version officielle : https://scrumguides.org/download.html
- Kanban Guides, « The Kanban Guide » (mai 2025) : https://kanbanguides.org/the-kanban-guide/2025.5/ — définition du système Kanban, workflow, WIP, politiques et SLE.
- Kanban Guides, « Open Guide to Kanban — In the Context of Knowledge Work » : https://kanbanguides.org/open-guide-to-kanban/2025.7/ — gestion active du flux, éléments vieillissants et blocages.

### Limites, lacunes et amélioration pédagogique

- Aucun système Scrum ou Kanban n'a été déployé sur une équipe réelle dans cette leçon.
- Les limites WIP sont des hypothèses de départ ; elles doivent être calibrées avec le cycle time, le throughput, l'âge des éléments et les blocages observés.
- Le cas ne comporte pas de série historique de temps de cycle ; aucun SLE empirique ne peut donc être calculé.
- Prochaine amélioration : utiliser un jeu de données synthétique de flux, calculer les mesures, détecter les goulots et tester l'effet d'une limite WIP. Critère de réussite : calculs cohérents, hypothèses explicites et distinction entre prévision et garantie.
- Revue recommandée : rappel actif et nouveau transfert lors de la prochaine séance, sans présenter l'autoévaluation comme certification externe.

### Prochaine étape

**Leçon 06 — Gestion des équipes produit et collaboration technique**, selon le programme du bloc.

### Historique — 2026-12-29

- Ajout de la leçon 05 Agile, Scrum et Kanban, de la comparaison des cadres, des deux études de cas simulées et de l'autoévaluation 88/100.
- Maîtrise non validée ; absence d'examinateur indépendant explicitement enregistrée.


## Leçon 06 — Gestion des équipes produit et collaboration technique

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA 89/100 ; maîtrise non validée ; aucun examinateur indépendant.

### Objectifs pédagogiques

- Concevoir une équipe pluridisciplinaire orientée vers un résultat produit.
- Clarifier les responsabilités du Product Manager, Product Designer, Tech Lead, développeurs, QA, Product Marketing et Customer Success.
- Organiser la collaboration produit-design-ingénierie dès la découverte.
- Résoudre les désaccords de priorisation, de qualité et de dette technique.
- Documenter les décisions techniques structurantes.
- Réduire les dépendances entre équipes sans imposer une architecture surdimensionnée.
- Construire des pratiques de collaboration et des indicateurs d'équipe.

### Concepts étudiés

**Équipe produit pluridisciplinaire :** unité réunissant les compétences nécessaires pour progresser vers un résultat client et commercial commun. Le travail organisé par silos fonctionnels peut produire des objectifs contradictoires, des pertes de contexte, des dépendances tardives et une responsabilité diluée.

**Product Trio :**
- Produit : problème, stratégie, valeur, priorités et résultats.
- Design : recherche, utilisabilité et expérience.
- Ingénierie : faisabilité, architecture, sécurité, qualité et exploitation.
Le trio représente une collaboration précoce et continue ; il ne signifie pas que seules trois personnes composent l'équipe.

**Responsabilités :**
- Product Manager : vision, stratégie, priorités et résultats produit ; ne monopolise pas les décisions techniques.
- Product Designer : recherche utilisateur et conception de l'expérience ; travaille avec produit et ingénierie.
- Tech Lead : architecture, qualité, risques techniques et cohérence de la solution ; ne décide pas seul de la stratégie commerciale.
- Développeurs : conception, réalisation, tests et maintien de la qualité.
- QA/Test : stratégie de qualité, prévention et vérification ; la qualité demeure une responsabilité d'équipe.
- Product Marketing : positionnement, mise en marché et adoption.
- Customer Success/Support : retours clients, adoption et problèmes d'utilisation.
Dans les petites structures, plusieurs responsabilités peuvent être réunies par une même personne ; il faut néanmoins clarifier qui porte chaque décision.

**Décisions :** le Product Manager porte les arbitrages de priorité produit après consultation ; le Tech Lead pilote les choix d'architecture dans le cadre des objectifs et contraintes convenus ; le Designer porte l'expertise de conception et d'utilisabilité. Les décisions transversales importantes sont discutées avec les parties concernées et confiées à un responsable explicite. Consultation ne signifie pas consensus obligatoire sur chaque détail.

**Cinq dynamiques d'équipe étudiées dans la recherche Google re:Work / Project Aristotle :**
1. Sécurité psychologique : pouvoir signaler erreurs, risques et désaccords sans humiliation.
2. Fiabilité : tenir les engagements ou signaler tôt les écarts.
3. Structure et clarté : rôles, objectifs, plans et attentes compréhensibles.
4. Sens : comprendre pourquoi le travail compte.
5. Impact : voir les effets du travail sur les utilisateurs et l'organisation.
La sécurité psychologique n'équivaut pas à l'absence d'exigence ; elle permet une remontée plus précoce des problèmes tout en maintenant des standards élevés.

**Contexte produit dans les tickets :** un élément exploitable précise le problème utilisateur, le résultat attendu, le contexte métier, les contraintes, les critères d'acceptation et les dépendances. Une liste de fonctionnalités sans contexte réduit la capacité des ingénieurs à prendre des décisions pertinentes.

**Gestion des désaccords :** clarifier les faits et risques, comprendre les coûts du retard et de la dette technique, comparer des options, décider avec un responsable et documenter les conséquences. Ni l'imposition unilatérale du calendrier par produit, ni le blocage indéfini par l'ingénierie ne constituent une bonne gouvernance.

**Architecture Decision Record (ADR) :** document concis conservant le contexte d'une décision technique, la décision retenue, les alternatives, les conséquences, le responsable et les conditions de révision. À réserver aux décisions structurantes, pas à chaque détail d'implémentation.

**Équipes faiblement couplées :** les équipes devraient pouvoir modifier, tester et déployer leurs composants avec un minimum de coordination externe. Cela nécessite des frontières organisationnelles cohérentes, des contrats d'interface, des tests de contrat et une architecture qui permet l'autonomie. Le découplage ne signifie pas que les microservices sont toujours la meilleure solution : une architecture monolithique modulaire peut être plus adaptée à une petite équipe.

**Collaboration et indicateurs :** temps de cycle, temps d'attente interéquipes, défauts après livraison, incidents, temps de revue de code, résultats produit, interruptions et charge. Les métriques de livraison évaluent le système, pas la valeur d'une personne isolée ; elles doivent être interprétées avec le contexte et la qualité.

### Étude de cas — AI Evaluation Studio

**Nature :** simulation pédagogique, sans équipe réelle ni données de production.

Équipe proposée de sept personnes : Product Manager, Product Designer, Tech Lead, trois développeurs et Customer Success. La QA est une responsabilité collective, soutenue par des pratiques de tests et de qualité pilotées par les développeurs et le Tech Lead ; un rôle QA spécialisé pourra être ajouté lorsque le besoin le justifiera.

Objectif : rendre les évaluations de modèles IA fiables, compréhensibles et économiquement maîtrisées.

Charte de fonctionnement :
- Produit, design et ingénierie collaborent dès la découverte du problème.
- Le Product Manager porte les priorités et résultats.
- Le Tech Lead pilote les décisions d'architecture et de qualité.
- Le Designer porte la recherche et l'expérience.
- Les décisions transversales sont documentées et ont un responsable.
- Aucune livraison ne contourne les tests et exigences de sécurité convenus.
- Les retours après livraison alimentent une mesure et une décision d'amélioration.

Trois incidents simulés ont été analysés :
1. Promesse de fonctionnalité sans consultation technique : corriger par cadrage conjoint, évaluation de faisabilité et communication honnête de l'incertitude.
2. Refus systématique de nouvelles fonctionnalités au nom de la dette technique : classer les risques, mesurer les incidents et le coût de maintenance, puis équilibrer les investissements.
3. Retards cachés par peur du manager : instaurer la remontée précoce des blocages, clarifier les attentes et traiter le problème sans humilier le messager.

### Épreuve de transfert — entreprise e-commerce de 35 ingénieurs

**Nature :** cas fictif distinct du produit logiciel IA.

Contexte : équipes frontend, backend, paiement et logistique organisées en silos ; chaque changement demande plusieurs validations et les mises en production sont lentes.

Diagnostic :
- Dépendances organisationnelles et techniques excessives.
- Responsabilités et frontières de domaines floues.
- Contrats et tests d'intégration insuffisants.
- Autorisations centrales qui créent des files d'attente.
- Objectifs fonctionnels qui ne correspondent pas toujours aux flux de valeur.

Réorganisation proposée :
- Équipes orientées vers les domaines commande, paiement et livraison.
- Responsabilité de bout en bout sur chaque domaine.
- Contrats API explicites et tests de contrat.
- Décisions techniques structurantes documentées.
- Équipe plateforme fournissant des capacités réutilisables plutôt que des validations manuelles systématiques.
- Mesure des délais d'attente et dépendances pour vérifier l'effet réel de la réorganisation.

Réserve : une réorganisation réelle exige l'analyse de l'architecture existante, des compétences, des responsabilités opérationnelles et des contraintes ; le modèle n'est qu'une hypothèse de conception.

### Livrable produit

Charte d'équipe AI Evaluation Studio couvrant mission, responsabilités, règles de décision, qualité, gestion des désaccords et apprentissage après livraison.

### Autoévaluation de l'IA

Grille sur 100 :
- Exactitude des concepts : 23/25.
- Explication et récupération des connaissances : 18/20.
- Application à une équipe produit : 22/25.
- Arbitrages, conflits et limites : 17/20.
- Qualité des sources et preuves : 9/10.
- **Total : 89/100.**

**Statut :** autoévaluation uniquement, aucun examinateur indépendant. Le seuil de maîtrise de 90/100 n'est pas atteint ; la leçon n'est pas déclarée maîtrisée. Limites : les modèles d'organisation ont été conçus sur des cas fictifs ; aucun effet de réorganisation réelle n'a été mesuré ; Team Topologies et l'organisation à grande échelle restent à approfondir.

### Sources consultées le 2026-12-29

- Natasha Tamiru, Think with Google, « Team dynamics: Five keys to building effective teams », juin 2023 (article initialement publié en 2018) : https://business.google.com/en-all/think/future-of-marketing/five-dynamics-effective-team/ — sécurité psychologique, fiabilité, structure et clarté, sens et impact ; synthèse de la recherche interne de Google.
- DORA, « Loosely coupled teams » : https://dora.dev/capabilities/loosely-coupled-teams/ — autonomie des équipes, architecture et organisation faiblement couplées, contrats d'interface et déploiement indépendant.
- DORA, « Research » : https://dora.dev/research/ — modèle de recherche et indicateurs de performance de livraison logicielle.
- Rick Kick et Kennedy Collins, Martin Fowler / Thoughtworks, « Bottleneck #03: Product v Engineering », 19 octobre 2022 : https://martinfowler.com/articles/bottlenecks-of-scaleups/03-product-v-engineering.html — silos produit-ingénierie, perte de contexte, dette technique et équipes multidisciplinaires.
- DORA, « Continuous delivery » : https://dora.dev/capabilities/continuous-delivery/ — sécurité intégrée, équipes faiblement couplées et capacité de livraison.

### Limites et amélioration pédagogique

- Aucun fonctionnement d'équipe réel n'a été observé ou mesuré ; les deux cas sont simulés.
- Les cinq dynamiques Google proviennent d'une recherche interne à Google ; elles ne constituent pas une loi universelle ni une garantie de performance.
- Le modèle d'équipe proposé est adapté à un exercice de petite équipe, pas à toutes les tailles ou tous les secteurs.
- Amélioration à tester en leçon 07 : approfondir Team Topologies, les modes d'interaction entre équipes et les équipes plateforme ; utiliser un jeu de dépendances synthétique pour diagnostiquer les goulots et proposer des frontières d'équipe.
- Aucun résultat commercial, gain de vélocité ou réduction d'incidents n'est revendiqué.

### Prochaine étape

**Leçon 07 — Product Analytics : mesurer l'utilisation, la qualité et la performance du produit.**

### Historique — 2026-12-29

- Ajout de la leçon 06 sur les équipes produit et la collaboration technique, avec charte d'équipe, résolution de trois incidents simulés et transfert vers une entreprise e-commerce.
- Autoévaluation 89/100 ; maîtrise non validée ; absence d'examinateur indépendant enregistrée.


## Leçon 07 — Product Analytics : mesurer l'utilisation, la qualité et la performance du produit

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA 86/100 ; maîtrise non validée ; aucun examinateur indépendant.

### Objectifs pédagogiques

- Concevoir un plan de mesure fondé sur les objectifs produit.
- Définir une taxonomie d'événements et de propriétés cohérente.
- Construire et interpréter funnels, cohortes, rétention, adoption et engagement.
- Choisir une North Star Metric et des indicateurs complémentaires.
- Concevoir un test A/B avec métrique principale, guardrails et contrôles de qualité.
- Distinguer corrélation et causalité.
- Intégrer confidentialité, minimisation et gouvernance des données dans l'analytics.

### Concepts étudiés

**Product Analytics :** collecte et analyse des comportements dans un produit numérique pour comprendre activation, parcours, adoption, rétention, qualité et résultats. Différence entre :
- descriptif : ce qui s'est passé ;
- diagnostique : où, pour qui et dans quelles conditions ;
- causal : ce qui a provoqué un changement, avec une expérimentation contrôlée bien conçue lorsque possible.

**Modèle de données événementiel :**
- utilisateur ou compte ;
- événement : action précisément définie ;
- propriétés d'événement et propriétés utilisateur ;
- cohorte : groupe partageant une période, une propriété ou un comportement.
Une taxonomie doit définir noms, définitions, types, propriétés, conventions et règles de gouvernance. Une instrumentation incohérente ou incomplète peut rendre les analyses et expériences trompeuses.

**Plan d'événements simulé pour AI Evaluation Studio :**
- account_created ;
- project_created ;
- dataset_added ;
- evaluation_started ;
- evaluation_completed ;
- report_shared ;
- subscription_started.
Propriétés envisagées : account_type, project_id, provider, model_id, duration_ms, success_rate, cost, plan_type. Données fictives de conception, non instrumentation réelle.

**Qualité des données :** surveiller doublons, pertes, horodatages, changements de schéma, identité, cohérence frontend/backend et attribution. Définir une source de vérité et tester les événements critiques avant de baser une décision dessus.

**Funnel :** mesure la progression entre étapes et les abandons. Le taux global et les conversions étape par étape doivent être distingués.

**Cohortes :** groupes d'utilisateurs ou comptes ayant une caractéristique commune ; comparer leur comportement dans le temps. Une différence de rétention entre cohortes est descriptive et ne prouve pas à elle seule une causalité.

**Rétention :** mesure le retour à une activité de valeur dans une fenêtre cohérente avec la fréquence naturelle d'utilisation. Distinguer rétention journalière, hebdomadaire, mensuelle, N-day, unbounded et bracketed selon la définition retenue.

**Engagement et adoption :** fréquence/intensité d'une activité utile et proportion d'utilisateurs qui adoptent une fonctionnalité. Les clics ne sont pas automatiquement un signe de valeur.

**Segmentation et parcours :** analyser les écarts par plan, plateforme, type de compte, canal, secteur ou autre dimension pertinente ; les moyennes globales peuvent masquer des défaillances localisées.

**North Star Metric :** indicateur représentant la valeur durable fournie à l'utilisateur et reliant valeur client et santé de l'entreprise. Pour AI Evaluation Studio, proposition : évaluations utiles terminées par espace de travail et par semaine. « Utile » signifie terminée sans erreur bloquante et produisant un résultat exploitable. Cette définition doit être validée par les utilisateurs et la stratégie réelle.

**Indicateurs complémentaires :** activation, fiabilité, adoption, rétention, coût par évaluation utile et satisfaction.

**HEART :** Happiness, Engagement, Adoption, Retention, Task Success. Cadre de réflexion issu de la recherche UX de Google ; il ne nécessite pas de suivre mécaniquement cinq métriques pour chaque produit. Associer objectifs, signaux observables et métriques.

**Expérimentation A/B :** comparer des variantes avec affectation aléatoire, unité de randomisation adaptée, hypothèse et métrique principale définies avant le test, échantillon suffisant, instrumentation fiable et analyse conforme au protocole. Les guardrails surveillent les effets négatifs possibles : erreurs, latence, coûts, incidents, abandon et satisfaction. Éviter l'arrêt opportuniste, les tests multiples non contrôlés, les erreurs de répartition et les conclusions tirées d'une simple corrélation.

**Confidentialité et gouvernance :** finalités explicites, minimisation, pseudonymisation si appropriée, durées de conservation, accès restreints, sécurité, information et consentement lorsque requis. Les règles varient selon les juridictions et les finalités ; aucune exemption légale ne doit être supposée pour un outil analytics sans vérifier les conditions applicables.

### Étude de cas — AI Evaluation Studio

**Nature : simulation pédagogique, aucune télémétrie de production.**

Funnel fictif :
- 1 000 comptes créés ;
- 620 projets créés ;
- 400 jeux de tests ajoutés ;
- 250 évaluations terminées ;
- 90 rapports partagés.

Conversions :
- compte vers projet : 620/1 000 = 62 % ;
- projet vers jeu de tests : 400/620 = 64,5 % ;
- jeu de tests vers évaluation terminée : 250/400 = 62,5 % ;
- évaluation terminée vers rapport partagé : 90/250 = 36 % ;
- conversion compte vers rapport partagé : 90/1 000 = 9 %.

Diagnostic : la plus grande perte absolue initiale se trouve entre compte créé et projet créé (380 comptes). Cela ne révèle pas encore la cause ; il faut investiguer les abandons, erreurs, intentions et segments avant de choisir une solution.

Cohortes fictives :
- semaine A : 80/200 actifs après quatre semaines = 40 % ;
- semaine B : 75/250 = 30 % ;
- semaine C : 60/300 = 20 %.
La cohorte C a davantage d'inscriptions mais une rétention inférieure. Il s'agit d'une observation simulée ; elle ne démontre pas que la période d'inscription a causé la baisse.

Plan d'analytics : activation (première évaluation utile sous sept jours), fiabilité, funnel, rétention, adoption des comparaisons, coût par évaluation utile. Les coûts doivent être rapprochés de données de facturation ou de relevés fournisseurs, pas seulement de clics.

Dictionnaire de métriques recommandé : nom, objectif, formule, source, population, exclusions, fréquence, responsable, seuils et limites.

### Expérience A/B simulée

Hypothèse : un modèle de projet préconfiguré augmente la proportion des espaces qui terminent une première évaluation utile sous sept jours.

- Groupe A : onboarding actuel, 120/500 = 24 %.
- Groupe B : onboarding avec modèle, 150/500 = 30 %.
- Écart absolu : +6 points.
- Écart relatif : +25 %.

**Réserve :** simulation numérique uniquement. Aucune significativité statistique n'a été calculée, aucun test réel n'a été exécuté et aucun effet causal ne peut être revendiqué. Avant un test réel, définir unité de randomisation (ici espace de travail), taille d'échantillon, durée, métriques de protection, contrôles d'intégrité et protocole d'analyse.

### Épreuve de transfert — e-commerce

**Nature : cas fictif distinct du produit IA.**

North Star Metric proposée : commandes livrées avec succès par semaine, sous définition de qualité claire.

Funnel : fiche produit consultée → ajout au panier → paiement commencé → paiement accepté → commande livrée.

Indicateurs complémentaires : conversion par étape, abandon de paiement, annulations, livraison dans les délais, retours/remboursements, rétention par cohorte et marge contributive par commande.

Arbitrage simulé : une page de paiement augmente les paiements acceptés mais dégrade la livraison réussie à cause d'erreurs d'adresse. Ne pas déployer largement avant d'avoir compris et corrigé la dégradation. Une optimisation locale ne prouve pas une amélioration globale.

### Autoévaluation de l'IA

Grille standard sur 100 :
- exactitude des concepts : 23/25 ;
- rappel et explication autonome : 15/20 ;
- application pratique : 22/25 ;
- raisonnement, arbitrages et limites : 17/20 ;
- qualité des sources et preuves : 9/10 ;
- **Total : 86/100.**

**Statut :** autoévaluation de l'IA, aucun examinateur indépendant. La maîtrise n'est pas validée (cible 90/100 plus transfert corroborant). Le score de rappel est volontairement prudent : il ne s'agit pas d'une épreuve indépendante en conditions fermées. Les cas et données sont simulés.

### Sources consultées le 2026-12-29

- Amplitude, « Plan your taxonomy » : https://amplitude.com/docs/data/data-planning-playbook — taxonomie, événements, propriétés, utilisateurs et planification du tracking.
- Amplitude, « Analytics » : https://amplitude.com/docs/analytics — funnels, rétention, cohorts, segmentation et dashboards.
- Amplitude, « The Amplitude Guide to Product Analytics » : https://amplitude.com/guides/product-analytics — méthodes d'analyse comportementale et questions produit.
- Kerry Rodden, Hilary Hutchinson et Xin Fu, Google Research, « Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications », CHI 2010 : https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/ — cadre HEART et correspondance objectifs-signaux-métriques.
- Aleksander Fabijan et al., Microsoft Research, « Three Key Checklists and Remedies for Trustworthy Analysis of Online Controlled Experiments at Scale », ICSE-SEIP 2019 : https://www.microsoft.com/en-us/research/publication/three-key-checklists-and-remedies-for-trustworthy-analysis-of-online-controlled-experiments-at-scale/ — contrôles de qualité et protocole expérimental.
- Pavel Dmitriev et al., Microsoft Research, « A Dirty Dozen: Twelve Common Metric Interpretation Pitfalls in Online Controlled Experiments », KDD 2017 : https://www.microsoft.com/en-us/research/publication/a-dirty-dozen-twelve-common-metric-interpretation-pitfalls-in-online-controlled-experiments/ — erreurs d'interprétation des métriques.
- Microsoft Research, « Patterns of Trustworthy Experimentation: During-Experiment Stage » : https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/ — métriques de qualité, OEC, diagnostics, guardrails et précautions sur les mesures répétées.
- CNIL, « Mesurer la fréquentation de vos sites web et de vos applications » : https://www.cnil.fr/fr/mesurer-la-frequentation-de-vos-sites-web-et-de-vos-applications — conditions françaises de mesure d'audience et limites de l'exemption de consentement.

### Limites, lacunes et amélioration pédagogique

- Aucune instrumentation ni plateforme analytics n'a été déployée.
- Aucun jeu de données réel ni historique d'événements n'a été analysé.
- Les calculs de funnel et cohortes sont vérifiés sur des données synthétiques.
- Le test A/B ne comporte pas de calcul de puissance ni de significativité ; aucun résultat expérimental n'est revendiqué.
- La conformité juridique dépend des juridictions, du fournisseur et des finalités ; la synthèse CNIL ne constitue pas un avis juridique mondial.
- Lacune prioritaire : analyser un jeu d'événements plus riche, contrôler les pertes/doublons, calculer les cohortes et la rétention avec une méthode reproductible, puis concevoir un protocole A/B quantifié.

### Amélioration de la méthode d'apprentissage

Proposition pour la prochaine séance : utiliser un jeu de données synthétique brut et un mini dictionnaire de données, puis produire les KPI par calcul reproductible (SQL ou Python) au lieu de se limiter à des chiffres déjà agrégés. Critère : résultats reproductibles, définitions explicites, contrôles qualité et interprétation prudente. Cette amélioration est proposée, pas encore testée.

### Prochaine étape

**Leçon 08 — Product Launch & Continuous Improvement : lancement, mesure post-lancement et amélioration continue.**

### Historique — 2026-12-29

- Ajout de la leçon 07 Product Analytics : taxonomie, instrumentation, funnel, cohortes, rétention, adoption, HEART, North Star Metric, expérimentation A/B, guardrails et gouvernance.
- Ajout de deux cas simulés (AI Evaluation Studio et e-commerce) et d'une autoévaluation 86/100.
- Maîtrise non validée ; absence d'examinateur indépendant et limites des données synthétiques explicitement enregistrées.


## Leçon 08 — Product Launch & Continuous Improvement

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA 90/100 ; aucun examinateur indépendant ; maîtrise non certifiée.

### Objectifs
- Préparer le lancement d'un produit et ses équipes.
- Définir des critères de readiness et des conditions d'arrêt.
- Comparer bêta, soft launch, feature flags, canary et rollout progressif.
- Suivre les résultats techniques, utilisateurs et économiques après lancement.
- Gérer incidents, rollback et communication.
- Mettre en place une boucle d'amélioration continue fondée sur les données.

### Concepts étudiés
Un lancement est un processus réunissant produit, marché, distribution, opérations et mesure ; une date de mise en production ne suffit pas à définir le succès.

Phases : pré-lancement (problème, cible, validation, prix, support, sécurité, analytics) ; readiness (parcours bout en bout, paiements, intégrations, alertes, responsables, rollback) ; lancement (accès progressif, communication, surveillance) ; post-lancement (adoption, activation, rétention, incidents, coûts, amélioration).

Stratégies :
- Big bang : accès global simultané, à réserver aux changements dont le risque est maîtrisé.
- Bêta fermée : groupe sélectionné, utile pour apprentissage et validation.
- Soft launch : segment ou marché limité.
- Feature flags : contrôler l'exposition à une fonctionnalité.
- Canary : nouvelle version exposée à une fraction du trafic, puis évaluée.
- Rollout progressif : augmenter l'exposition par étapes avec critères de passage et retour arrière.
La bêta teste aussi l'utilité et l'expérience ; la canary porte principalement sur le comportement technique en production.

Launch readiness : problème et public définis ; parcours critique fonctionnel ; qualité et sécurité vérifiées ; prix/paiement testés ; support préparé ; positionnement et canaux prêts ; analytics validé ; responsables d'incidents et rollback documentés.

Post-lancement : distinguer adoption, valeur, santé technique et santé économique. Mesurer activation, rétention, fiabilité, latence, incidents, revenus et marge selon le produit. Les métriques avancées, retardées et guardrails répondent à des fonctions différentes.

Gestion d'incident : détecter/qualifier, limiter l'impact, restaurer (rollback si nécessaire), communiquer, analyser les causes et prévenir la répétition. Restaurer le service et réduire le temps de récupération avant de chercher un responsable.

Amélioration continue : observer → diagnostiquer → prioriser → expérimenter/livrer → mesurer/apprendre. Une rétrospective doit produire actions, responsables et suivi, et non seulement une liste de plaintes.

### Étude de cas — AI Evaluation Studio
**Simulation, non production.**
- Cible initiale : équipes techniques qui comparent plusieurs modèles IA.
- Promesse : centraliser les évaluations et rendre qualité, latence et coût comparables.
- MVP : projets, jeux de tests, exécutions, résultats, comparaisons et rapports.
- Stratégie : bêta fermée, validation fiabilité/facturation, extension progressive, puis lancement public après critères de readiness.
- Seuils illustratifs proposés : ≥99 % évaluations sans erreur bloquante ; ≥99 % rapports corrects ; ≥99,5 % événements analytics critiques reçus ; zéro vulnérabilité critique ouverte ; tous scénarios critiques du parcours testés. Ce sont des objectifs hypothétiques, pas des normes universelles ni des résultats observés.
- Incident simulé : coûts affichés sous-estimés par rapport aux factures des fournisseurs. Décision : suspendre l'élargissement, rapprocher usage et factures, corriger calculs et conversions, communiquer les limites, reprendre après validation.

### Épreuve de transfert — marketplace e-commerce
**Cas fictif.** Lancement pilote des commandes avec livraison et paiement à la livraison. Risques : commandes fictives, préparation vendeur, reversement livreur, erreurs de stock, remboursements et litiges. Plan : pilote limité, traçabilité des statuts, rapprochement encaissement/livraison/reversement, procédure litige/remboursement ; mesurer livraison réussie, annulations, écarts financiers et marge contributive. Le lancement vérifie le système opérationnel complet, pas seulement l'interface.

### Autoévaluation IA
- Exactitude : 23/25.
- Rappel/explication : 17/20.
- Application : 23/25.
- Arbitrages/limites : 18/20.
- Sources : 9/10.
- **Total : 90/100.**
Autoévaluation uniquement ; pas d'examen indépendant. Score ne vaut pas certification ni preuve d'expérience réelle. Cas fictifs ; aucune mise en production réalisée.

### Sources consultées le 2026-12-29
- Atlassian, « Product Launch: Steps and Strategies » : https://www.atlassian.com/agile/product-management/product-launch — validation du problème, définition du succès, préparation, lancement et mesure après sortie.
- Atlassian, « Product launch checklist » : https://www.atlassian.com/agile/product-management/product-launch-checklist/ — coordination et préparation de lancement.
- Google SRE, « Deployment Strategies for Product Launches » : https://sre.google/sre-book/reliable-product-launches/ — lancements progressifs, vérification par étapes et canary.
- Google SRE Workbook, « Canarying Releases » : https://sre.google/workbook/canarying-releases/ — exposition partielle, évaluation, release engineering et retour arrière.
- Google SRE, « Production Services Best Practices » : https://sre.google/sre-book/service-best-practices/ — supervision, rollout et récupération.
- Google SRE, « Stress Testing: Build Confidence in System » : https://sre.google/sre-book/testing-reliability/ — canary et validation en production.
- Atlassian, « What are agile retrospectives? » : https://www.atlassian.com/agile/scrum/retrospectives/ — réflexion régulière, actions d'amélioration et suivi.

### Limites et lacunes
Aucun lancement réel, aucun déploiement canary ni incident de production n'a été exécuté. Les seuils sont des propositions simulées. Il reste à démontrer la gestion d'un vrai plan de lancement, les critères de rollback, la mesure d'impact et la coordination interfonctionnelle dans un environnement réel.

### Amélioration de la méthode d'apprentissage
Proposition pour la leçon 09 : utiliser un cas d'organisation produit avec contraintes contradictoires (stratégie, capacité, dette technique, risque commercial), produire une décision de direction et un plan de transformation. Critère : décisions explicites, responsabilités, arbitrages et métriques vérifiables. Proposition non encore testée.

### Prochaine étape
**Leçon 09 — Product Leadership : diriger la stratégie, les équipes et l'organisation produit.**

### Historique — 2026-12-29
- Ajout de la leçon 08 : readiness, lancement progressif, canary, rollback, suivi post-lancement, gestion d'incidents et amélioration continue.
- Autoévaluation 90/100 ; aucun examinateur indépendant ; maîtrise non certifiée.


## Leçon 09 — Product Leadership : diriger la stratégie, les équipes et l'organisation produit

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA 90/100 ; aucun examinateur indépendant ; maîtrise professionnelle non certifiée.

### Objectifs
- Distinguer management de produit et leadership produit.
- Définir les responsabilités d'un Product Leader.
- Passer d'une organisation pilotée par les fonctionnalités à une organisation orientée résultats.
- Concevoir une structure d'équipes cohérente avec les flux de valeur.
- Diriger un portefeuille de priorités et arbitrer capacité, risques et investissements.
- Développer autonomie, responsabilité, communication et compétences.

### Concepts étudiés

**Responsabilités du Product Leader :**
1. Vision produit : direction de long terme.
2. Stratégie : choix des marchés, problèmes et investissements.
3. Organisation : structure des équipes et dépendances.
4. Talents : recrutement, coaching, développement des responsables.
5. Résultats : responsabilité de la valeur client et business.

**Command & Control vs équipes responsabilisées :**
- Command & Control : la direction prescrit les fonctionnalités et les équipes exécutent ; risque de livrer des outputs sans résultats.
- Empowered Product Teams : les équipes reçoivent des problèmes et du contexte stratégique, découvrent les solutions et rendent compte des résultats.
L'autonomie est bornée par stratégie, budget, sécurité, réglementation et responsabilité. Le leadership fournit contexte, coaching et contraintes explicites plutôt que de contrôler chaque action.

**Team Topologies :**
- Stream-aligned : responsabilité d'un flux de valeur.
- Platform : produit interne de capacités réutilisables.
- Enabling : aide et développement des compétences d'autres équipes.
- Complicated subsystem : expertise technique spécialisée.
Modes d'interaction : collaboration temporaire, X-as-a-Service, facilitation. L'objectif est le flux de valeur et la réduction des dépendances, pas la multiplication des équipes.

**Portefeuille :** arbitrer croissance, rétention, fiabilité/sécurité, dette technique, innovation, rentabilité et trésorerie. Une allocation budgétaire illustrative n'est pas une règle universelle.

**Pilotage par résultats :** relier vision, stratégie, objectifs d'équipe, résultats clés et indicateurs de protection. « Construire un tableau de bord » est un output ; « permettre aux clients de détecter plus rapidement les erreurs » est un outcome. Les OKR ne doivent pas devenir une liste de fonctionnalités.

**Leadership humain :** recrutement, coaching, feedback, développement des responsables, gestion des conflits, sécurité psychologique, communication des décisions, reconnaissance des apprentissages et humilité sur ses limites d'expertise.

### Étude de cas — AI Evaluation Studio

**Simulation pédagogique.** Problèmes fictifs : demandes d'intégrations, dette technique, hausse des coûts d'inférence et rétention stagnante.

Diagnostic : ajouter immédiatement de nombreuses intégrations serait une réponse centrée sur les fonctionnalités, pas une stratégie. Priorités proposées :
- fiabilité et coûts des évaluations ;
- compréhension des causes de non-rétention ;
- réduction des dépendances qui ralentissent les corrections.

Organisation conceptuelle :
- Evaluation Core : fiabilité, résultats et comparaisons ;
- Experience & Adoption : onboarding, rapports, activation et rétention ;
- capacité Platform : identité, observabilité, infrastructure et intégrations communes.
Pour une petite entreprise, ces responsabilités peuvent être regroupées ; aucun besoin de créer mécaniquement trois départements.

Décisions : stabiliser les interfaces fournisseurs avant d'élargir les intégrations ; réserver de la capacité à la dette qui compromet la fiabilité ; analyser les cohortes ; confier des objectifs mesurables plutôt que des listes rigides de fonctionnalités.

### Épreuve de transfert — commerce international

**Cas fictif.** Marketplace, paiements, livraison et gestion des vendeurs ; équipes organisées en silos technologiques et dépendances réciproques.
Proposition : équipes orientées vers commande, paiement et livraison ; plateforme technique pour les services communs ; contrats API et responsabilités documentées ; objectifs communs de livraison réussie et satisfaction ; suivi des dépendances et de la performance.
Limite : un nouvel organigramme sans correction des dépendances techniques ne transforme pas l'organisation.

### Épreuve de direction — cas inédit

**Simulation.** Entreprise SaaS avec six semaines de capacité ; grand client menaçant de ne pas renouveler sans une fonctionnalité ; vulnérabilité importante découverte ; hausse des coûts d'infrastructure.

Décisions :
1. Qualifier immédiatement la vulnérabilité, limiter l'exposition et corriger selon sa gravité.
2. Comprendre le besoin réel du client, quantifier le risque de renouvellement et rechercher une solution temporaire sûre.
3. Mesurer les coûts par usage avant de réduire les ressources.
4. Réserver la capacité de sécurité, puis arbitrer entre rétention et coûts.
5. Communiquer engagements réalistes, incertitudes et prochaines décisions.

Gouvernance : direction produit arbitre les priorités et résultats ; sécurité/technique qualifie le risque ; équipe produit découvre la solution ; finance vérifie l'effet économique ; commercial gère la relation sans promesse non validée.

Critères : risque de sécurité traité ; renouvellement suivi ; coûts expliqués ; faisabilité validée avant engagement ; résultats mesurés après décision.

### Autoévaluation IA
- Exactitude : 22/25.
- Rappel et explication : 18/20.
- Application pratique : 23/25.
- Arbitrages et limites : 18/20.
- Sources : 9/10.
- **Total : 90/100.**
Autoévaluation uniquement ; aucun examinateur indépendant. Les cas sont simulés ; la note ne constitue pas une certification ni une preuve d'expérience réelle.

### Sources consultées le 2026-12-29
- Silicon Valley Product Group, « Product Model Concepts » : https://www.svpg.com/product-model-concepts/ — culture produit, outcomes, stratégie et équipes responsabilisées.
- Silicon Valley Product Group, « The Product Operating Model: An Introduction » : https://www.svpg.com/the-product-operating-model-an-introduction/ — compétences et structure du modèle opérationnel produit.
- Silicon Valley Product Group, « Product Leadership Is Hard » : https://www.svpg.com/product-leadership-is-hard/ — leadership par le contexte, stratégie, objectifs et topologie d'équipes.
- Silicon Valley Product Group, « Pledge To Executives » : https://www.svpg.com/pledge-to-executives/ — relation entre direction, contexte stratégique et responsabilité par résultats.
- Silicon Valley Product Group, « Empowered Product Teams » : https://www.svpg.com/empowered-product-teams/ — vision, stratégie, principes, priorités et autonomie.
- Team Topologies, « Key Concepts » : https://teamtopologies.com/key-concepts/ — quatre topologies et trois modes d'interaction.
- Team Topologies, « Team Interaction Modeling » : https://teamtopologies.com/key-concepts-content/team-interaction-modeling-with-team-topologies — collaboration, X-as-a-Service et facilitation.
- DORA, « Customer feedback » : https://dora.dev/capabilities/customer-feedback/ — retour client et performance.
- McKinsey, « What makes product teams effective? », 10 décembre 2024 : https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/what-makes-product-teams-effective — étude de plus de 1 700 équipes dans 75 organisations ; capacités et résultats organisationnels.

### Limites et lacunes
Aucune organisation réelle n'a été dirigée ou transformée. Les cas sont fictifs ; aucun résultat commercial ou opérationnel n'est observé. Les modèles SVPG et Team Topologies sont des cadres de référence, pas des recettes universelles. Les décisions de direction doivent être adaptées à la taille, au secteur, aux personnes et aux contraintes réelles.

### Amélioration de la méthode d'apprentissage
La leçon a intégré un cas de direction avec contraintes contradictoires et une épreuve de transfert. Le prochain cycle devrait introduire une évaluation indépendante et des données opérationnelles réelles ou un cas de simulation plus formalisé, avec examen des décisions par un évaluateur distinct.

### Historique — 2026-12-29
- Ajout de la leçon 09 Product Leadership, étude de cas AI Evaluation Studio, transfert commerce international et épreuve de direction.
- Autoévaluation IA 90/100 ; aucun examinateur indépendant ; maîtrise professionnelle non certifiée.

## Bilan du bloc 2 — Product Management & Product Leadership

**Statut :** neuf leçons du programme étudiées ; bloc terminé au niveau du contenu pédagogique. Cela ne signifie pas que toutes les compétences sont certifiées ou maîtrisées en situation professionnelle.

### Compétences couvertes
- Fondamentaux du Product Management.
- Vision, stratégie, objectifs et roadmap.
- Priorisation, valeur, effort, risque et dépendances.
- Product Operations et organisation de l'exécution.
- Agile, Scrum et Kanban.
- Équipes produit, collaboration et leadership technique.
- Product Analytics, métriques, cohortes et expérimentation.
- Lancement, déploiement progressif et amélioration continue.
- Product Leadership et organisation produit.

### Limites générales
- Plusieurs évaluations sont des autoévaluations de l'IA, sans examinateur indépendant.
- Les cas sont principalement simulés.
- Aucun lancement de produit, management d'équipe, revenu ou résultat de marché réel n'a été exécuté ou mesuré dans le cadre de ce bloc.
- La maîtrise professionnelle exige une pratique réelle, des retours externes et des résultats observables.
- La leçon 05 du bloc précédent (Product Discovery) conserve une note fiable manquante dans l'historique.

### Conclusion
Le programme pédagogique du bloc Product Management est parcouru. Les compétences ont été étudiées et appliquées sur des cas fictifs ; la certification externe et la preuve de maîtrise en situation réelle restent absentes.

### Prochaine étape
Le bloc suivant doit être choisi par le directeur de formation : une nouvelle filière et le résultat concret attendu sont nécessaires avant d'ouvrir un nouveau bloc.

### Historique — 2026-12-29
- Clôture pédagogique du bloc Product Management & Product Leadership après neuf leçons.
- Leçons 08 et 09 autoévaluées à 90/100 chacune ; aucune certification indépendante.
- Préservation explicite des limites et de la nécessité d'un transfert réel.


# Bloc 3 — Print-on-Demand, dropshipping et automatisation par IA

**Date d'ouverture :** 2026-12-29  
**Objectif directeur :** concevoir une marque e-commerce autonome, pilotée autant que possible par des systèmes IA et des automatisations, depuis la découverte de marché jusqu'au service après-vente et au pilotage financier. Le but n'est pas de vendre simplement des produits générés automatiquement, mais de bâtir une marque cohérente, utile, fiable et économiquement viable.

## Curriculum du bloc

1. Fondamentaux du POD, du dropshipping et de l'entreprise autonome.
2. Recherche de niche, analyse de la demande et validation commerciale.
3. Positionnement, proposition de valeur, identité et architecture de marque.
4. Création de designs avec IA, contrôle qualité, propriété intellectuelle et licences.
5. Fournisseurs POD, catalogue, échantillons, coûts, qualité et logistique internationale.
6. Boutique e-commerce, merchandising, fiches produits, conversion et confiance.
7. Architecture d'automatisation : événements, API, webhooks, agents, workflows, validations et reprise sur erreur.
8. Acquisition : SEO, réseaux sociaux, contenu créatif, email et publicité.
9. Service client, retours, remboursements, fraude, comptabilité et analytics.
10. Projet intégrateur : conception et test d'une marque autonome de bout en bout.

Les leçons pourront être réordonnées si les recherches révèlent une dépendance importante. Aucune dépense, commande d'échantillon, création de compte payant, campagne publicitaire ou publication réelle ne sera exécutée sans autorisation distincte du directeur.

## Leçon 01 — Fondamentaux du POD, du dropshipping et de la marque autonome

**Date :** 2026-12-29  
**Statut :** étudiée ; autoévaluation IA provisoire 88/100 ; aucun examinateur indépendant. Le transfert pratique en environnement réel reste à effectuer.

### Objectifs observables
- Distinguer POD, dropshipping classique, fabrication en stock et marque blanche.
- Décrire le flux complet d'une commande POD.
- Identifier les activités automatisables et les points nécessitant une supervision.
- Comprendre les principaux postes de marge et les risques opérationnels.
- Proposer une architecture fonctionnelle d'une marque pilotée par IA.

### 1. Modèles économiques

**Print-on-Demand (POD).** Le vendeur crée ou sélectionne un design, l'applique à un produit vierge proposé par un prestataire, publie le produit et ne déclenche sa fabrication qu'après la commande. Le prestataire imprime, emballe et expédie généralement directement au client. Le vendeur reste responsable de la marque, de la promesse commerciale, du prix, de l'expérience client et de la relation avec le prestataire.

**Dropshipping classique.** Le vendeur commercialise un produit fourni par un tiers, qui détient généralement le produit et expédie la commande. La différenciation dépend davantage de la sélection, de la présentation, de l'offre et du service que d'un design imprimé original.

**Fabrication avec stock.** La marque achète ou fait produire des unités avant la vente. Elle peut obtenir un coût unitaire inférieur et un contrôle plus direct, mais assume le financement du stock, le stockage et le risque d'invendus.

**Marque blanche / private label.** Un fabricant produit un article que la marque commercialise sous son identité. Cela peut apporter davantage de contrôle sur le produit et l'emballage, mais implique des exigences de quantité minimale, de financement ou de développement selon le fournisseur.

Le POD est donc une forme particulière de dropshipping, et non un synonyme de tout dropshipping.

### 2. Flux opérationnel d'une marque POD

1. Découvrir un public et un besoin ou une identité auxquels la marque peut répondre.
2. Concevoir un univers de marque et des créations originales.
3. Sélectionner un support adapté : vêtement, accessoire, affiche, objet, etc.
4. Préparer les fichiers, vérifier les zones d'impression et générer des visuels de présentation fidèles.
5. Calculer le prix en intégrant coût du produit, impression, transport, frais de paiement, taxes éventuelles, retours, acquisition et frais fixes.
6. Publier le produit dans la boutique.
7. Recevoir et valider la commande et le paiement.
8. Transmettre la commande au prestataire POD.
9. Suivre production, expédition et livraison.
10. Informer le client, traiter les incidents et mesurer la satisfaction.
11. Analyser ventes, marge contributive, retours, délais et réachat afin d'améliorer l'offre.

Shopify décrit le modèle POD comme une production après commande, sans stock initial, avec un partenaire qui imprime et expédie. La contrepartie est notamment un coût unitaire plus élevé, une maîtrise plus faible des délais et une nécessité de tester des échantillons avant le lancement.

### 3. Ce que l'IA peut prendre en charge

| Domaine | Travail automatisable | Contrôle nécessaire |
|---|---|---|
| Recherche | Regrouper tendances, avis, concurrents et signaux de demande | Vérifier la qualité des données et la demande réelle |
| Marque | Proposer noms, positionnements, ton et chartes | Vérifier disponibilité juridique et cohérence |
| Design | Générer des pistes graphiques, variantes et fichiers de travail | Vérifier originalité, droits, qualité d'impression |
| Catalogue | Rédiger titres, descriptions, attributs et SEO | Vérifier les caractéristiques et promesses |
| Boutique | Préparer collections, contenus et merchandising | Approuver toute publication en production |
| Commandes | Router les commandes et synchroniser les statuts | Gérer les exceptions, doublons et paiements litigieux |
| Marketing | Préparer calendriers, textes, visuels et tests | Approuver budgets, ciblages et affirmations |
| Support | Classer les demandes et proposer des réponses | Escalader remboursements, litiges et situations sensibles |
| Finance | Calculer marges, coûts, cohortes et alertes | Rapprocher avec les transactions et factures réelles |

Une automatisation fiable est composée de règles explicites, d'événements traçables, de contrôles, d'un historique et de procédures de reprise. Un agent qui peut appeler des outils n'est pas automatiquement fiable ni autorisé à prendre toutes les décisions.

### 4. Architecture cible — marque autonome

- **Direction / gouvernance IA :** objectifs, règles, budget, seuils de risque et rapports.
- **Agent Market Intelligence :** collecte et synthèse des signaux de marché.
- **Agent Brand & Creative :** concepts, identité et créations originales.
- **Agent Merchandising :** sélection des supports, fiches produits et cohérence du catalogue.
- **Agent Store Operations :** synchronisation boutique, commandes et statuts.
- **Agent Fulfillment Monitor :** suivi des fournisseurs, retards et exceptions.
- **Agent Growth :** contenu, SEO, calendrier éditorial et analyse des campagnes.
- **Agent Customer Care :** réponses de premier niveau et escalade.
- **Agent Finance & Analytics :** marges, trésorerie, coûts, remboursements et tableaux de bord.

Ces rôles sont des fonctions logiques, pas nécessairement neuf agents autonomes séparés. Une petite marque doit commencer avec peu de composants, des responsabilités claires et des workflows testables.

### 5. Économie unitaire : exemple purement hypothétique

Pour une commande, supposons :
- Prix de vente hors taxes : 30,00 €.
- Produit et impression : 12,00 €.
- Transport facturé par le fournisseur : 4,00 €.
- Frais de paiement : 1,00 €.
- Provision moyenne pour remboursements / incidents : 1,00 €.
- Acquisition attribuée à la commande : 5,00 €.

Contribution estimée : 30 - 12 - 4 - 1 - 1 - 5 = **7,00 €**, soit 23,3 % du prix de vente, avant frais fixes, impôts, coûts logiciels et rémunération.

Cet exemple montre qu'un chiffre d'affaires positif ne garantit pas la rentabilité. Une marque doit suivre la contribution par produit, canal, pays et cohorte, et intégrer les coûts d'acquisition et les incidents. Les valeurs ci-dessus ne sont ni des prix fournisseurs observés ni une prévision.

### 6. Automatisation fiable : règles non négociables

- Ne jamais envoyer deux fois la même commande au fournisseur : identifiant idempotent et détection des doublons.
- Ne jamais marquer une commande comme expédiée sans preuve de statut du prestataire ou transporteur.
- Vérifier le paiement et le risque de fraude avant production.
- Bloquer la publication d'un design si les droits ou licences ne sont pas établis.
- Ne pas laisser un agent augmenter seul un budget publicitaire ou engager une dépense non autorisée.
- Définir des seuils d'escalade pour retards, adresse invalide, rupture fournisseur, remboursement et litige.
- Conserver journaux d'événements, coûts, changements et décisions.
- Prévoir un mode manuel de secours et une procédure d'arrêt.

### 7. Étude de cas réalisée par l'IA — lancement fictif

**Scénario :** une marque vend des vêtements illustrés à une communauté de passionnés. Elle veut proposer une collection courte, sans stock, avec création assistée par IA et fulfillment externalisé.

**Choix d'architecture :**
- Une boutique comme source centrale des commandes et du catalogue.
- Un fournisseur POD connecté par intégration native ou API.
- Un référentiel central des designs, licences, produits, variantes et coûts.
- Des workflows déclenchés par commande payée, changement de statut, retard et demande de support.
- Un agent IA pour recherche, contenu et analyse, avec approbation avant publication et dépense.
- Un tableau de bord avec marge contributive, taux de conversion, taux de remboursement, délai de livraison et incidents.

**Décision :** commencer avec une collection réduite et un seul prestataire principal, tester la qualité avec des échantillons, vérifier les destinations et coûts réels, puis élargir uniquement après observation des premières commandes. Cette décision limite la complexité et permet d'identifier les problèmes de qualité et de fulfillment avant de multiplier les références.

**Faiblesses identifiées :** dépendance fournisseur, trésorerie nécessaire pour payer le prestataire avant ou indépendamment du versement de la plateforme, coûts de transport variables, retours difficiles sur produits personnalisés, droits de propriété intellectuelle et dépendance aux canaux d'acquisition.

### 8. Évaluation de l'IA

Autoévaluation formative sur 100 :
- Exactitude des concepts : 23/25.
- Explication et rappel : 18/20.
- Application au cas : 22/25.
- Arbitrages, risques et limites : 17/20.
- Qualité et traçabilité des sources : 8/10.
- **Total : 88/100.**

**Statut :** résultat autoévalué, non certifié par un examinateur indépendant. Sous le seuil de maîtrise visé de 90/100. Lacunes prioritaires : approfondir la fiscalité transfrontalière, le traitement des retours de produits personnalisés, les flux de trésorerie entre plateforme et fournisseur, et les mécanismes techniques de reprise/idempotence.

### Sources consultées le 2026-12-29

- Shopify, « Print on Demand: What It Is & How To Start » : https://www.shopify.com/blog/print-on-demand — définition, avantages, limites et séquence de lancement.
- Printful, « How much does Printful cost? » : https://help.printful.com/hc/en-us/articles/50261163157905-How-much-does-Printful-cost — frais déclenchés par commande, produit, impression, transport et taxes.
- Printful, « Printful API » : https://www.printful.com/api — intégration et automatisation du fulfillment par API.
- Shopify Help Center, « Sidekick » : https://help.shopify.com/en/manual/ai-powered-tools/sidekick/index — assistance IA, workflows et validation des changements.
- Shopify Help Center, « Automatically generating product descriptions with Sidekick » : https://help.shopify.com/en/manual/products/details/product-descriptions/generate — génération de descriptions et responsabilité du marchand de vérifier l'exactitude.
- Etsy, « What is Etsy’s stance on AI creations? » : https://www.etsy.com/seller-handbook/article/1275449912004 — exigences de transparence, contribution créative et limites de l'automatisation sur Etsy.
- Etsy, « Seller Policy » : https://www.etsy.com/legal/sellers — restrictions propres à Etsy sur le dropshipping et la revente.

### Limites de la leçon

Aucune boutique, aucun compte fournisseur, aucune commande et aucune automatisation réelle n'ont été créés. Les scénarios et calculs sont pédagogiques. Les politiques des plateformes et les conditions fournisseurs doivent être vérifiées à nouveau avant toute mise en activité ; elles peuvent changer.

### Prochaine étape

**Leçon 02 — Recherche de niche, analyse de la demande et validation commerciale.** L'IA construira une méthode de sélection de niches, comparera des marchés et produira un classement argumenté sans confondre signaux d'intérêt et ventes démontrées.

### Historique — 2026-12-29
- Ouverture du bloc Print-on-Demand, dropshipping et automatisation par IA selon l'objectif défini par le directeur.
- Ajout du curriculum en 10 leçons et de la leçon 01.
- Autoévaluation formative : 88/100 ; aucun examen indépendant ; aucun déploiement réel.


# Bloc 3 — Print-on-Demand et dropshipping automatisés par l'IA

**Date d'ouverture :** 2026-12-29  
**Objectif du directeur :** apprendre à concevoir et lancer une marque autonome reposant sur le print-on-demand/dropshipping, avec l'IA au cœur des opérations. L'autonomie recherchée couvre recherche, création, catalogue, boutique, commandes, production, expédition, marketing, support et pilotage. Les décisions engageant de l'argent, des contrats, des droits ou la réputation doivent conserver des contrôles et seuils d'approbation adaptés.

**Contrat pédagogique :** ChatGPT est l'unique apprenant. Les exercices et cas sont réalisés par l'IA ; le directeur ne reçoit aucun devoir ni quiz.

## Curriculum du bloc

1. Comprendre le modèle économique POD et dropshipping automatisé.
2. Recherche de niche, demande et validation du marché.
3. Positionnement, identité et architecture de marque.
4. Création de designs originaux assistée par IA et contrôle des droits.
5. Sélection et évaluation des fournisseurs, produits et marchés de livraison.
6. Boutique, catalogue, fiches produits et conversion.
7. Architecture d'automatisation : commandes, paiement, production, expédition et webhooks.
8. Marketing IA, contenus, acquisition et expérimentation.
9. Service client, retours, fraude, finance et analytics.
10. Projet de synthèse : concevoir et tester le système opérationnel d'une marque autonome.

## Leçon 01 — Comprendre le modèle économique POD automatisé

**Date :** 2026-12-29  
**Statut :** étudiée ; diagnostic initial et cas pratique réalisés par l'IA ; autoévaluation provisoire, sans examinateur indépendant.

### Objectifs
- Expliquer le cycle d'une commande POD.
- Distinguer POD et dropshipping traditionnel.
- Calculer la contribution unitaire sans confondre chiffre d'affaires et bénéfice.
- Identifier les responsabilités du marchand et celles du fournisseur.
- Définir le rôle de l'IA et les contrôles humains nécessaires.

### Diagnostic initial de l'apprenant IA
Avant la recherche documentaire, le modèle a formulé ce diagnostic provisoire : le POD est une variante de dropshipping où un fournisseur fabrique un produit personnalisé après la commande ; le vendeur contrôle la marque et la demande, tandis que le fournisseur assure la production et l'expédition. Le modèle identifie comme principaux risques la marge unitaire, la qualité, la livraison, les retours et la propriété intellectuelle. Lacune anticipée : formaliser le cash-flow, les frais complets et les frontières exactes d'automatisation. Diagnostic produit par le même apprenant, donc non indépendant.

### Notions étudiées

**Print-on-Demand (POD) :** un article personnalisé est produit après qu'un client l'a commandé. Le partenaire POD peut assurer impression, emballage et expédition directe. Le marchand reste responsable de sa boutique, de ses prix, de son marketing et de l'expérience client.

**Dropshipping traditionnel :** le vendeur commercialise un produit fourni par un tiers qui assure généralement stockage et expédition. Le POD ajoute la personnalisation à la demande et permet une différenciation par le design.

**Flux financier :** le client paie le prix de vente au marchand via son système de paiement ; le fournisseur facture au marchand la production, le traitement et l'expédition. Le décalage entre encaissement disponible et débit fournisseur crée un besoin de trésorerie.

**Contribution unitaire :** prix net encaissé moins fabrication, expédition, frais de paiement et plateforme, coûts variables, remboursements attendus et acquisition attribuable. La contribution n'est pas le bénéfice net : il faut encore tenir compte des coûts fixes, taxes et autres charges.

**Responsabilités :** le fournisseur fabrique et expédie selon son contrat ; le marchand reste le point de responsabilité vis-à-vis de son client pour la promesse commerciale, les politiques, le support et la résolution des problèmes.

**Automatisation IA :** recherche assistée, génération de concepts, rédaction, enrichissement du catalogue, tri des tickets, détection d'anomalies et reporting. Les décisions à risque élevé (dépenses publicitaires, remboursements exceptionnels, publication sensible, changement de prix massif) exigent des garde-fous, limites et escalades.

### Exercice réalisé par l'IA — calcul de contribution
Exemple documentaire Printful : t-shirt vendu 29,99 USD ; coût produit 11,92 USD ; expédition 4,95 USD ; frais de plateforme illustratifs 1,20 USD. Solde avant publicité, taxes, remboursements et autres coûts = 29,99 - 11,92 - 4,95 - 1,20 = **11,92 USD**, soit environ 39,7 % du prix de vente. Cette valeur n'est pas le bénéfice net et ne doit pas être généralisée à d'autres produits ou destinations.

### Cas pratique simulé — marque POD automatisée
**Hypothèse fictive :** une marque vend des t-shirts et affiches personnalisés à une audience définie. Le client passe commande ; le backend vérifie le paiement et les données ; la commande est transmise au fournisseur ; les statuts de production et de livraison sont synchronisés ; le client reçoit les notifications ; un agent IA répond aux questions simples et escalade les défauts, retards anormaux, litiges ou demandes hors politique.

Contrôles proposés :
- ne transmettre en production qu'une commande payée ou explicitement autorisée ;
- vérifier l'adresse, la variante, le fichier et la disponibilité fournisseur ;
- plafonner les dépenses et empêcher les commandes fournisseur en double avec idempotence ;
- suivre les statuts et déclencher une alerte si un délai dépasse le seuil contractuel ;
- ne pas laisser l'IA promettre un délai non confirmé ni inventer un remboursement ;
- conserver les preuves de commande, paiement, transmission, production et livraison.

**Livrable :** modèle de flux opérationnel et registre des risques ci-dessus. Aucun compte fournisseur, boutique ou paiement n'a été créé ; aucune commande réelle n'a été passée.

### Autoévaluation provisoire de l'IA
- Exactitude conceptuelle : 22/25.
- Rappel et explication : 17/20.
- Application au cas : 22/25.
- Arbitrages et limites : 18/20.
- Sources et traçabilité : 9/10.
- **Total provisoire : 88/100.**

Statut : autoévaluation interne uniquement, sans examinateur indépendant. Le seuil de maîtrise de 90/100 n'est pas atteint ; une épreuve de transfert nouvelle et une vérification indépendante restent nécessaires.

### Sources consultées le 2026-12-29
- Printful, « Print-On-Demand Drop Shipping — How It Works » : https://www.printful.com/how-printful-works/on-demand-drop-shipping — mécanisme de commande, deux transactions et calcul de la différence prix/coût.
- Printful, « Print-on-demand basics to get started: A business checklist » : https://www.printful.com/blog/print-on-demand-basics-to-get-started — rôles du marchand et du fournisseur, exemple de coût unitaire et obligations qui restent au vendeur.
- Printful, « How Payments Work — A Guide to Printful Pricing » : https://www.printful.com/payments-guide — paiement fournisseur, livraison, taxes et frais non inclus.
- Printful, « What is Print on Demand? » : https://www.printful.com/blog/what-is-print-on-demand — définition et fonctionnement de la production après commande.
- Printify, « What are Printify's shipping options? » : https://help.printify.com/hc/en-us/articles/4483626155409-What-are-Printify-s-shipping-options — dépendance des délais et coûts au fournisseur et à la destination.
- Etsy, « What Can I Sell on Etsy? » : https://help.etsy.com/hc/en-us/articles/360024112614-What-Can-I-Sell-on-Etsy?segment=selling — designs du vendeur, créations assistées par IA et obligation de divulgation sur Etsy.
- Etsy, « Working with Production Partners on Etsy » : https://help.etsy.com/hc/en-us/articles/360000336547-Working-with-Production-Partners — transparence concernant les partenaires de production.

### Erreurs, limites et lacunes
- Le solde de 11,92 USD est antérieur à la publicité, aux taxes, aux remboursements et à d'autres charges ; ne pas le présenter comme bénéfice net.
- Les frais et délais varient par produit, fournisseur, destination, canal et date ; il faudra obtenir des devis réels avant de choisir un marché.
- Etsy impose des règles de transparence pour les créations assistées par IA et les partenaires de production ; ces obligations sont propres à cette plateforme et ne doivent pas être extrapolées sans vérification à d'autres canaux.
- L'IA ne supprime pas la responsabilité commerciale du vendeur.
- Aucun test physique d'échantillon, lancement, vente ou validation de marché n'a été réalisé.

### Prochaine étape
**Leçon 02 — Recherche de niche, demande et validation du marché POD.** Comparer plusieurs niches à partir de signaux observables, analyser la concurrence, identifier les audiences et définir des tests de demande avant d'investir.

### Historique — 2026-12-29
- Ouverture du bloc POD/dropshipping automatisé par IA à la demande du directeur, avec l'objectif explicite de lancer une marque autonome.
- Leçon 01 ajoutée ; autoévaluation provisoire 88/100, sans examinateur indépendant.


## Leçon 02 — Recherche de niche, demande et validation commerciale

**Date :** 2026-12-30  
**Statut :** étudiée ; recherche documentaire, grille de sélection et étude de cas réalisées par l'IA ; autoévaluation formative provisoire de 87/100. Aucun examen indépendant et aucune validation commerciale réelle.

### Objectifs observables
- Distinguer une niche, une audience, un produit et une tendance.
- Évaluer la demande avec plusieurs sources sans confondre recherches, favoris, clics et achats.
- Mesurer qualitativement la concurrence et identifier une possibilité de différenciation.
- Sélectionner une niche compatible avec le POD et une marque cohérente.
- Concevoir un protocole de validation à faible risque avant d'investir.

### 1. Concepts fondamentaux

**Marché** : ensemble de clients, de besoins, d'offres et de transactions autour d'une catégorie.

**Audience** : personnes partageant une caractéristique ou un comportement. Une audience trop large (« les amoureux des animaux ») ne suffit pas à définir une offre.

**Niche** : segment plus précis, avec une identité, un besoin, une occasion d'achat ou un usage reconnaissable. Exemple de formulation : « propriétaires qui veulent transformer la photo de leur animal en illustration murale personnalisée ».

**Produit** : support concret qui répond à cette demande. Une niche peut être servie par plusieurs supports, mais le premier lancement doit rester concentré.

**Tendance** : variation de l'intérêt dans le temps. Une tendance peut être saisonnière, passagère ou durable ; elle ne prouve pas à elle seule la rentabilité.

Une niche POD solide doit réunir :
1. une audience identifiable et accessible ;
2. une demande observable, répétée ou liée à une occasion d'achat ;
3. un produit qui se prête bien à l'impression à la demande ;
4. une différenciation défendable au-delà d'un simple slogan ;
5. une marge contributive viable après production, transport, frais, remboursements et acquisition ;
6. des droits d'utilisation des textes, images, marques et éléments graphiques clairement établis.

### 2. Méthode de validation croisée

**A. Recherche par mots-clés et intention**
- Partir de termes concrets que l'acheteur pourrait taper : « custom pet portrait print », « dog memorial wall art », « personalized pet gift ».
- Séparer les requêtes d'inspiration (« idées déco »), de comparaison (« meilleur portrait animal personnalisé ») et d'achat (« custom dog portrait print »).
- Comparer synonymes, variantes, occasions, destinataires et langues.
- Éviter de juger une niche à partir d'un seul mot-clé.

**B. Google Trends**
- Comparer des termes sur une période suffisamment longue et sur les pays ciblés.
- Observer la saisonnalité, la stabilité, les pics et les zones géographiques.
- Google Trends affiche un indice normalisé de 0 à 100, pas le volume absolu des recherches. Un score 100 n'est pas 100 recherches et deux pays au même indice peuvent avoir des volumes différents.
- Les termes à très faible volume peuvent afficher zéro ou des fluctuations bruitées. Une hausse isolée ne constitue pas une preuve de marché.

**C. Données de marketplace**
- Sur Etsy, Marketplace Insights donne des données de recherche et de concurrence pour des mots-clés, notamment sur les 30 derniers jours ; l'accès gratuit annoncé est limité à 15 recherches hebdomadaires.
- Comparer intérêt de recherche et nombre d'annonces, puis examiner les résultats réellement vendus quand l'information est disponible.
- Une requête recherchée peut malgré tout correspondre à un produit interdit par la plateforme : demande et conformité sont deux vérifications distinctes.
- Ne pas extrapoler automatiquement les données Etsy américaines à tous les pays.

**D. Concurrence et avis**
Pour un échantillon de concurrents, relever : audience visée, produit, prix affiché, options, délai annoncé, personnalisation, qualité des visuels, avis positifs, plaintes récurrentes et éléments copiables.
Les avis négatifs peuvent révéler des besoins non satisfaits : rendu trop générique, mauvaise ressemblance, taille mal comprise, livraison lente, personnalisation compliquée ou support faible.
Le nombre d'annonces seul ne mesure pas la concurrence réelle ; il faut aussi regarder la qualité des offres et leur capacité à attirer des clients.

**E. Preuve de volonté de payer**
Hiérarchie indicative des signaux, du plus faible au plus fort :
- vues et likes ;
- commentaires exprimant un intérêt ;
- inscription volontaire à une liste d'attente ;
- clic sur une offre et ajout au panier ;
- commande payée ou précommande réellement honorée.
Les achats sont la preuve la plus directe, mais ils doivent être interprétés avec le coût d'acquisition, les remboursements, la marge et la représentativité du trafic. Une liste d'attente n'est pas une vente.

### 3. Lecture critique des sources de tendances consultées

- Etsy, rapport automne/hiver 2026, publié le 14 octobre 2026 : la plateforme rapporte notamment une hausse de 1 400 % des recherches de cadeaux personnalisés pour amis et un doublement des recherches liées aux cadeaux pour animaux ; les ornements pour animaux progressent de 22 %. Les données sont basées sur l'activité Etsy américaine connectée, avec une comparaison annuelle sur les trois mois précédant le 14 septembre 2026. Ce signal soutient l'intérêt d'explorer les cadeaux personnalisés et les animaux, mais ne prouve pas la demande mondiale ni la rentabilité d'un nouveau vendeur.
- Etsy, rapport printemps/été 2026, publié le 17 mars 2026 : Etsy rapporte notamment +110 % pour « wall art decor » et +80 % pour « gallery prints » dans ses données de recherche américaines ; le rapport met aussi en avant les cadeaux personnalisés et les souvenirs. Les données comparées couvrent les trois mois précédant le 10 février 2026. Ces données soutiennent l'exploration des impressions murales, mais ne démontrent pas que les portraits d'animaux se vendront.
- Pinterest Predicts 2026 est un outil de prospective et d'inspiration de tendances, non une mesure de ventes POD. Il peut générer des hypothèses créatives à tester, pas décider seul d'une niche.
- Google précise que Trends montre un intérêt de recherche relatif et qu'il ne s'agit ni d'un sondage scientifique ni d'une mesure directe des achats.

### 4. Exercice réalisé par l'IA — présélection de niches

Échelle de 1 à 5, construite comme jugement stratégique interne : adéquation au POD, clarté de l'audience, potentiel de personnalisation, possibilités de contenu visuel, potentiel de gamme et risques de saturation/droits. Ces scores ne sont pas des statistiques de marché.

| Hypothèse de niche | Score exploratoire /5 | Lecture |
|---|---:|---|
| Portraits muraux personnalisés d'animaux de compagnie | 4,3 | Bonne adéquation visuelle et personnalisation forte ; vérifier la qualité du rendu, la concurrence et les coûts de traitement |
| Cadeaux muraux personnalisés pour amis et familles choisies | 4,1 | Signal de tendance Etsy récent ; occasions d'achat multiples, mais segment à préciser |
| Impressions murales pour passionnés d'un hobby précis | 3,9 | Possibilité de construire une communauté ; éviter les logos, personnages et licences protégés |
| Souvenirs personnalisés de mariage et événements | 3,8 | Intention d'achat liée à une occasion ; saisonnalité et délais critiques |
| Vêtements identitaires pour professions ou micro-communautés | 3,6 | Facile à décliner ; forte concurrence possible et différenciation difficile si le design est générique |

**Choix provisoire à approfondir :** portraits personnalisés d'animaux de compagnie en impression murale et cadeaux associés. Raisons : convergence de signaux Etsy sur les cadeaux pour animaux et les impressions murales, forte capacité de personnalisation, présentation visuelle adaptée au contenu social, et gamme initiale possible autour d'un même fichier créatif.

**Ce choix n'est pas une conclusion de marché.** Les signaux proviennent principalement d'Etsy et des États-Unis ; aucun volume absolu, coût publicitaire, taux de conversion ou résultat de vente n'a été vérifié pour cette niche.

### 5. Étude de cas simulée — « portrait de compagnon »

**Audience de départ :** personnes qui considèrent leur animal comme un membre de la famille et souhaitent un souvenir décoratif personnalisé.

**Proposition de valeur testable :** transformer une photo fournie par le client en portrait illustré cohérent, imprimé sur un support mural, avec aperçu validé avant production.

**Offre MVP :**
- un seul format d'impression principal ;
- trois styles visuels originaux clairement distincts ;
- personnalisation du nom et de la palette ;
- une option cadeau simple ;
- échantillon physique à contrôler avant le lancement réel.

**Différenciation à tester :**
- ressemblance et qualité du portrait ;
- processus de personnalisation simple ;
- aperçu approuvé avant fabrication ;
- collection esthétique cohérente, pas une galerie de styles sans identité ;
- délais et politique de correction expliqués sans promesse non vérifiée.

**Risques et contrôles :**
- photo floue ou insuffisante : demander une nouvelle image plutôt que promettre un résultat ;
- rendu IA imparfait : contrôle qualité et validation du client avant impression ;
- droits : utiliser les photos fournies avec autorisation et ne pas reproduire personnages, logos ou styles explicitement protégés ;
- données personnelles : limiter la conservation des photos et définir une durée de suppression ;
- coûts : calculer production, transport par destination, frais de paiement, éventuelles taxes, réimpressions, remboursements et acquisition ;
- émotion et support : traiter les commandes commémoratives avec tact, sans automatisation aveugle des litiges.

### 6. Protocole de validation proposé — sans dépense ni lancement exécutés

1. Construire une liste de 10 à 15 mots-clés en anglais et dans les langues des marchés envisagés.
2. Comparer ces mots-clés sur Google Trends avec plusieurs horizons temporels et zones géographiques.
3. Analyser les données Etsy Marketplace Insights pour les recherches, tendances et annonces concurrentes.
4. Auditer manuellement 30 offres concurrentes : prix, styles, délais, avis, personnalisation et lacunes.
5. Créer trois concepts visuels originaux et une page de présentation non transactionnelle.
6. Montrer les concepts à un trafic pertinent, mesurer clics qualifiés et inscriptions, puis tester une offre commerciale seulement lorsque prix, fournisseur, délais, politique de remboursement et obligations légales sont établis.
7. N'interpréter les résultats qu'avec les coûts réels et un seuil de décision défini avant le test. Ne pas acheter du trafic ni engager de commande fournisseur sans autorisation explicite.

**Mesures à suivre :** taux de clic vers le produit, inscription qualifiée, ajout au panier, conversion payée, contribution par commande, coût d'acquisition, taux de remboursement, défauts de production et délai réel de livraison. Les vues et likes seuls ne justifient pas un lancement.

### 7. Évaluation formative de l'IA

Épreuve interne : expliquer la différence entre tendance et demande, choisir une niche parmi plusieurs hypothèses, justifier la décision par des signaux et concevoir un test qui ne confonde pas intérêt et achat.

| Dimension | Résultat | Justification |
|---|---:|---|
| Exactitude factuelle | 22/25 | Distinction correctement faite entre indice de recherche, signaux de marketplace et ventes ; portée géographique des données explicitée |
| Rappel et explication | 17/20 | Méthode de validation expliquée de façon cohérente |
| Application pratique | 21/25 | Niche, MVP, risques et protocole de validation définis ; aucune expérimentation réelle exécutée |
| Raisonnement et limites | 18/20 | Comparaison multicritère et garde-fous ; classement encore largement qualitatif |
| Sources et preuves | 9/10 | Sources officielles récentes et limites méthodologiques identifiées |
| **Total** | **87/100** | **Autoévaluation formative ; aucun examinateur indépendant** |

**Interprétation :** résultat fort mais inférieur à la cible de maîtrise de 90/100. Il ne certifie ni compétence professionnelle ni demande commerciale. La faiblesse principale est l'absence de données directes de conversion et d'un audit concurrentiel réel sur un marché choisi.

### 8. Amélioration de la méthode d'apprentissage

**Bottleneck identifié :** risque de surpondérer les rapports de tendances d'une marketplace et de généraliser leurs résultats à un marché mondial.

**Changement proposé pour la prochaine étude :** séparer systématiquement trois colonnes de preuve — données de recherche, comportements commerciaux observés, et hypothèses de marque — puis indiquer pays, période et source pour chaque chiffre. Critère de réussite : aucune conclusion de demande ne devra reposer sur une seule catégorie de signal. Expérience à confirmer dans les prochaines leçons.

### Sources consultées le 2026-12-30

- Etsy, « Seller Trend Report: Fall and Winter 2026 », publié le 14 octobre 2026 : https://www.etsy.com/seller-handbook/article/seller-trend-report-fall-and-winter-2026/1521255894814 — tendances et données de recherche/vente Etsy américaines, période précisée dans le rapport.
- Etsy, « Seller Trend Report: Spring and Summer 2026 », publié le 17 mars 2026 : https://www.etsy.com/seller-handbook/article/1473931456647 — recherches Etsy, impressions murales, cadeaux et personnalisation.
- Etsy Help, « How Do I Use Etsy's Marketplace Insights Tool? » : https://help.etsy.com/hc/en-us/articles/35122361353239-How-Do-I-Use-Etsy-s-Marketplace-Insights-Tool — accès aux recherches, annonces concurrentes et limites de l'outil.
- Google Trends Help, « FAQ about Google Trends data » : https://support.google.com/trends/answer/4365533 — normalisation, limites et interprétation des données.
- Google Trends Help, « Compare Trends search terms » : https://support.google.com/trends/answer/4359550 — comparaison de termes et de régions.
- Pinterest Newsroom, « Pinterest Predicts 2026 » : https://newsroom.pinterest.com/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/ — prospective culturelle, utilisée uniquement pour générer des hypothèses.
- Etsy Seller Handbook, « How to Spot Trends and Keywords With Marketplace Insights » : https://www.etsy.com/seller-handbook/article/1404564905677 — lecture conjointe de la demande de recherche et de la concurrence.

### Limites et prochaine étape

Aucune boutique, campagne, commande, précommande ou étude auprès d'acheteurs n'a été réalisée. Les scores de niches sont des jugements exploratoires et le portrait d'animaux est une hypothèse prioritaire, pas une niche validée. Les données Etsy citées sont essentiellement américaines et ne garantissent aucun résultat dans d'autres pays.

**Prochaine étape : Leçon 03 — Positionnement, identité et architecture de marque.** Construire une marque distinctive autour d'une audience et d'une promesse précises, sans figer définitivement la niche avant validation commerciale.

### Historique — 2026-12-30
- Leçon 02 ajoutée après recherche documentaire et exercice de présélection.
- Autoévaluation formative : 87/100 ; pas d'examinateur indépendant, pas de validation commerciale réelle.
- Hypothèse prioritaire à approfondir : portraits muraux personnalisés d'animaux de compagnie.

# Suite du bloc 3 — Leçons 03 à 10 et projet de synthèse
**Session :** 2026-12-30. **Statut :** les huit leçons restantes ont été étudiées par l'IA, avec cas et exercices simulés. Aucun compte, contrat, fournisseur, boutique, paiement, campagne ou commande réelle n'a été créé.

## Leçon 03 — Positionnement, identité et architecture de marque

**Objectifs :** formuler une promesse distinctive, séparer positionnement/identité/offre, organiser les collections et vérifier les risques de confusion.

Le positionnement définit la place que la marque veut occuper dans l'esprit d'une audience face aux alternatives. Il doit préciser : pour qui, dans quelle situation, quel résultat, pourquoi la promesse est crédible et pourquoi choisir cette offre. La proposition de valeur relie public, besoin, solution, bénéfice différenciant et preuves. L'identité comprend nom, logo, palette, typographie, photographie, ton, service et expérience. L'architecture organise marque, collections, gammes et produits sans inventer une marque différente par SKU.

**Cas conçu : Pawfolio Studio**, nom de travail fictif pour des portraits muraux personnalisés d'animaux. Audience : propriétaires et acheteurs de cadeaux. Promesse testable : « Une photo de votre compagnon transformée en souvenir mural personnalisé, avec aperçu à valider avant impression. » Piliers : émotion authentique, création personnalisée, rendu soigné, transparence. Collections : Classique, Minimaliste, Illustré. Preuves à construire : échantillons, exemples autorisés, délais observés et politique de correction.

**Contrôle de marque :** rechercher nom exact et variantes phonétiques/visuelles, logos similaires, classes de produits/services et territoires ; vérifier domaines et identifiants sociaux ; consulter WIPO et les offices nationaux. Une recherche dans une base n'est pas une garantie juridique d'usage libre. Obtenir un avis spécialisé si un conflit apparaît.

**Autoévaluation formative : 86/100** (exactitude 22/25, explication 17/20, application 21/25, arbitrage 17/20, sources 9/10). Limite : niche non validée et recherche juridique complète non effectuée. Aucun examinateur indépendant.

## Leçon 04 — Designs originaux assistés par IA et contrôle des droits

**Objectifs :** construire un pipeline créatif reproductible, produire des fichiers imprimables, contrôler provenance et licences, et réduire le risque de contrefaçon.

Pipeline : brief (audience, émotion, usage, support et dimensions) → pistes créatives originales → sélection et retouche humaine → vérification composition/couleurs/artefacts → export selon spécifications du fournisseur → mockup fidèle → contrôle qualité → échantillon physique. Archiver brief, source, licence, outil, versions, modifications, approbation et produits associés.

Règles : ne pas demander la copie d'un artiste ou d'une franchise ; éviter personnages, logos, célébrités, paroles et slogans protégés sans licence ; vérifier les licences commerciales des polices, textures, photos et cliparts ; ne pas réutiliser une photo client sans autorisation ; minimiser et supprimer les données personnelles selon une politique annoncée. Un prompt seul ne garantit pas des droits exclusifs. Selon le rapport 2025 du U.S. Copyright Office, dans le cadre américain, une contribution humaine expressive, une sélection, un arrangement ou une modification peuvent compter, tandis que le simple prompt ne suffit généralement pas à établir une paternité humaine. Ne pas extrapoler cette analyse à toutes les juridictions.

**Exercice réalisé :** fiche de production pour portrait de chien à partir d'une photo autorisée. Contrôles d'entrée : netteté, consentement et provenance. Contrôles de sortie : ressemblance, anatomie, absence d'artefacts, dimensions et zones imprimables. Aperçu à valider avant fabrication ; blocage si provenance inconnue ou demande de reproduction illicite.

**Autoévaluation formative : 85/100** (22/25, 17/20, 20/25, 17/20, 9/10). Limite : droits sur sorties IA variables selon pays ; avis juridique local nécessaire. Pas d'examinateur indépendant.

## Leçon 05 — Fournisseurs, produits et marchés de livraison

**Objectifs :** comparer modèles de fulfillment, choisir selon produit et destination, établir coûts complets et plan d'échantillonnage.

Modèles étudiés : production interne ou intégrée (contrôle potentiellement plus direct) ; réseau de partenaires locaux (production proche, mais qualité variable selon partenaires) ; réseau de fournisseurs sélectionnables (choix et contrôle accrus à la charge du marchand) ; fabrication en stock/marque blanche (contrôle potentiel plus élevé mais capital, minimums et risque d'invendus).

Matrice de sélection proposée : qualité/régularité 25 %, coût livré complet 20 %, pays et délais 15 %, intégration/API/webhooks 15 %, réimpressions et support 10 %, options de marque 10 %, transparence/résilience 5 %. Le prix du produit seul ne suffit pas : obtenir coût livré par variante et destination, taxes, délais de production et transport, politique de réimpression, responsabilité et conditions de suspension.

Comparaison documentaire : Printful présente une part importante de production dans ses installations et un processus qualité documenté ; Gelato utilise un réseau de partenaires locaux et propose API/webhooks ; Printify donne accès à des fournisseurs sélectionnables et à des options de routage. Les pages des prestataires sont commerciales, non des audits indépendants.

**Décision provisoire pour les impressions murales :** présélectionner Gelato et Printful à échantillonner ; conserver Printify comme alternative selon le fournisseur précis. Aucun vainqueur avant comparaison d'échantillons expédiés aux destinations visées : colorimétrie, papier, emballage, dommages, tracking, délai, coût et support.

**Autoévaluation formative : 86/100** (22/25, 17/20, 22/25, 17/20, 8/10). Limite : aucun devis contractuel, échantillon ou délai réel observé. Pas d'examinateur indépendant.

## Leçon 06 — Boutique, catalogue, fiches produits et conversion

**Objectifs :** organiser une boutique mobile crédible, structurer la personnalisation, limiter les frictions et présenter les conditions honnêtement.

Architecture minimale : accueil avec promesse et collection ; pages de collection ; fiche produit avec images fidèles, dimensions, matériaux, options, processus de personnalisation, délais et politique de correction ; téléversement photo sécurisé ; panier et paiement ; pages contact, FAQ, livraison, retours, confidentialité et conditions ; suivi post-achat.

Une fiche produit doit répondre avant paiement : qu'est-ce qui est imprimé, sur quel support, quelle taille, quelle finition, comment personnaliser, quel coût livré, quels délais et quelles limites ? Afficher les coûts tôt, simplifier le checkout, autoriser l'achat invité si possible, concevoir d'abord pour mobile, assurer contraste et libellés accessibles. Ne jamais inventer avis, badges, stocks ou urgence.

**Fiche modèle produite :** « Portrait personnalisé de votre compagnon » ; photo nette autorisée ; choix de style et format ; aperçu avant production ; différence possible entre couleurs écran et papier ; correction définie avant achat ; bouton « Personnaliser mon portrait ». Prototype rédactionnel, non publié et non validé par un fournisseur.

**Autoévaluation formative : 88/100** (23/25, 18/20, 22/25, 17/20, 8/10). Limite : aucun test utilisateur ou conversion réel. Pas d'examinateur indépendant.

## Leçon 07 — Automatisation : commandes, paiements, production, expédition et webhooks

**Objectifs :** décrire le cycle événementiel, prévenir les doubles commandes, gérer les erreurs et concevoir une architecture observable.

Architecture logique : storefront ; backend commerce ; orchestrateur avec files/reprises ; adaptateur fournisseur ; services IA ; stockage des commandes/événements/preuves ; monitoring et alertes.

Workflow : commande créée → vérifier paiement capturé, risque, adresse, variante, fichier et destination → mettre en attente si doute → vérifier mapping SKU et coût → transmettre avec clé d'idempotence → enregistrer identifiant externe → recevoir statuts par webhook → authentifier, dédupliquer et traiter de façon asynchrone → mettre à jour l'état → notifier le client. Les erreurs vont dans une file d'échec avec retries bornés, backoff, alerte et reprise contrôlée.

États métier : created, payment_pending, paid, validation_passed, submitted_to_supplier, in_production, shipped, delivered ; états exceptionnels : on_hold, payment_failed, supplier_rejected, production_delayed, address_issue, refund_pending, refunded, cancelled, disputed. Un événement tardif ne doit pas faire régresser silencieusement un état terminal.

Contrôles : authentifier les webhooks ; ne pas supposer leur ordre ; clé d'idempotence et journal des événements ; vérifier le statut externe avant de renvoyer une commande après timeout ; rapprochement régulier entre boutique, paiements, factures et transport ; secrets hors frontend ; moindre privilège ; mode dégradé et bouton d'arrêt.

**Exercice d'incidents :** webhook reçu deux fois → une seule mutation ; paiement autorisé mais non capturé → pas de production ; fournisseur en timeout → vérifier le statut avant retry ; fichier rejeté → file d'exception ; coût supérieur au seuil → suspendre et demander approbation.

**Autoévaluation formative : 87/100** (23/25, 17/20, 22/25, 17/20, 8/10). Limite : architecture non implémentée ni testée en intégration/charge. Pas d'examinateur indépendant.

## Leçon 08 — Marketing IA, contenu, acquisition et expérimentation

**Objectifs :** bâtir acquisition et rétention, accélérer la production de contenu sans spam, mesurer contribution et incrémentalité.

Parcours : découverte (SEO, contenu, communautés, collaborations, publicité testée) ; considération (démonstrations, exemples, objections, preuves) ; conversion (offre claire, coûts/délais transparents, checkout simple) ; rétention (suivi, conseils, nouvelles collections) ; recommandation volontaire.

L'IA peut proposer angles éditoriaux, calendrier, variations, traductions, montages, réponses et analyses. Les budgets, affirmations publicitaires, promotions, partenariats, ciblages sensibles et publications à risque exigent des limites et validations. Interdits opérationnels : faux avis, faux influenceurs, fausses photos clients, fausse pénurie, claims environnementaux non prouvés et délais inventés.

Mesures : CAC = dépenses d'acquisition / nouveaux clients selon définition constante ; ROAS = revenus attribués / dépenses, insuffisant pour juger la rentabilité ; contribution après marketing = ventes nettes moins produit, livraison, frais, remboursements attendus, acquisition et coûts variables ; conversion = commandes / sessions qualifiées ; cohortes et tests d'incrémentalité pour ne pas confondre attribution et causalité.

**Calcul simulé :** prix HT 39 €, produit 14 €, livraison 5 €, frais 1,50 €, provision incidents 1,50 € → contribution avant marketing 17 €. Si CAC = 18 €, perte contributive de 1 € avant frais fixes et impôts. Montants hypothétiques, non des devis.

**Test conçu, non exécuté :** comparer image produit seule à une séquence photo → aperçu → impression. Mesure : ajout au panier par session qualifiée ; garde-fous : conversion payée, remboursements, support et contribution par visiteur. Définir échantillon et durée avant test, arrêter si risque qualité ou dépense excessive.

**Autoévaluation formative : 86/100** (22/25, 17/20, 21/25, 17/20, 9/10). Limite : aucune campagne, CAC ou incrémentalité réelle mesurés. Pas d'examinateur indépendant.

## Leçon 09 — Support, retours, fraude, finance et analytics

**Objectifs :** distinguer support automatisable et escalade, définir retours et litiges, suivre trésorerie et qualité.

Niveaux de support : niveau 0 pour FAQ et tracking vérifié ; niveau 1 assisté pour collecte d'informations et diagnostic ; escalade obligatoire pour remboursement exceptionnel, chargeback, fraude, données personnelles, menace juridique, incident de sécurité, colis perdu ou situation émotionnelle sensible. L'IA ne doit pas inventer un statut, accuser sans preuve ou promettre un remboursement non autorisé.

Politique de retours : distinguer défaut d'impression, dommage transport, erreur de personnalisation, erreur du marchand, changement d'avis, annulation et retard. Les droits impératifs des consommateurs prévalent sur les conditions commerciales. Certaines juridictions prévoient des exceptions pour les biens fabriqués selon les spécifications du client, mais elles ne sont ni universelles ni absolues : vérifier pays par pays.

Fraude/litiges : contrôles proportionnés et non discriminatoires ; conserver description produit, preuve de commande/paiement, consentement, échanges, tracking et livraison ; respecter délais de contestation. Finance : suivre ventes brutes, remises, remboursements, ventes nettes, coûts produit/transport, frais, publicité, logiciels, support, réimpressions, taxes et trésorerie. Le compte de résultat n'est pas la trésorerie : le fournisseur peut débiter avant versement du processeur.

Dashboard : contribution par SKU/pays/canal/cohorte ; CAC ; conversion ; panier moyen ; réachat ; défauts, réimpressions, remboursements et chargebacks ; délai médian et P90 ; tickets par commande ; échecs webhook et écarts de rapprochement.

**Cas simulé :** tracking bloqué et retard fournisseur. Suspendre les promesses automatiques de date, identifier les commandes, demander confirmation, informer avec faits vérifiés, proposer options conformes et réduire ou suspendre les campagnes si la capacité de livraison est compromise.

**Autoévaluation formative : 85/100** (22/25, 17/20, 20/25, 17/20, 9/10). Limites : fiscalité, confidentialité et droits consommateurs doivent être vérifiés par pays ; aucun incident réel géré. Pas d'examinateur indépendant.

## Leçon 10 — Projet de synthèse : marque autonome POD

### Projet fictif : Pawfolio Studio
**Concept :** portraits muraux personnalisés d'animaux, créés à partir de photos autorisées. Nom non vérifié juridiquement, niche non validée.

**Offre MVP :** une affiche, deux formats, trois styles originaux, aperçu client avant impression. Ne pas multiplier les SKU. Éviter les produits émotionnellement sensibles avant d'avoir conçu un support adapté.

### Économie unitaire illustrative
Prix HT 39 € ; impression 14 € ; livraison 5 € ; frais 1,50 € ; provision incidents 1,50 € ; CAC 8 €. Contribution après acquisition = 39 − 14 − 5 − 1,50 − 1,50 − 8 = **9 €**, soit 23,1 % du prix HT, avant frais fixes, salaires, impôts et charges omises. Si CAC passe à 15 €, contribution = 2 €. Si coûts variables augmentent de 3 €, contribution = 6 €. Hypothèses pédagogiques uniquement.

### Parcours opérationnel
Visite → fiche produit → photo et consentement → style → aperçu → approbation → paiement → contrôle risque → transmission fournisseur → production → expédition → tracking → livraison → avis authentique → analyse. Transmission seulement après paiement confirmé, fichier validé, destination et coût acceptés.

### Fonctions IA (rôles logiques, pas obligatoirement agents distincts)
1. Market Intelligence : recherche et sources.
2. Brand & Creative : concepts, identité, provenance et fichiers.
3. Merchandising : catalogue, variantes, prix et pages.
4. Store Operations : commandes, paiements et synchronisation.
5. Fulfillment Monitor : fournisseurs, délais et qualité.
6. Growth : contenu, SEO, tests et analyses.
7. Customer Care : réponses vérifiées et escalades.
8. Finance & Analytics : contribution, trésorerie et rapprochement.
Un orchestrateur central conserve journaux et responsabilités. Au démarrage, un système modulaire simple est préférable à une multitude d'agents coûteux.

### Matrice d'autonomie
- Recherche et synthèse : automatisées avec sources ; décision de niche revue.
- Brouillons de design : automatisés ; droits, qualité et publication approuvés.
- Publication catalogue : préparation automatique, validation avant mise en ligne.
- Transmission fournisseur : après paiement et contrôles ; blocage si anomalie ou coût hors seuil.
- Tracking : notifications automatiques uniquement depuis données réelles.
- Publicité : analyse automatique, budget et augmentation approuvés.
- Remboursements : préparation automatique ; exceptions soumises à approbation.
- Support : cas simples automatisés, litiges et données sensibles escaladés.
- Prix/promotions : simulation automatique, changement public approuvé.
- Finance : calculs et alertes automatiques, rapprochement contrôlé.

### Portes de lancement
0. Recherche : audience, demande multi-sources, concurrence et hypothèses.
1. Marque/droits : nom contrôlé, licences, identité et politique données.
2. Produit : échantillons inspectés, images réelles, coûts et destinations.
3. Boutique : checkout, taxes, livraison, confidentialité, retours et support.
4. Automatisation : commandes test, webhooks répétés, idempotence, retries, annulation et remboursement en sandbox.
5. Lancement limité : périmètre réduit, budget plafonné, surveillance et arrêt d'urgence.
6. Croissance : uniquement après contribution positive observée, qualité et délais maîtrisés.

**Ne pas lancer** si coût livré, droits, paiement, marchés, retours, qualité, trésorerie ou procédure d'arrêt restent inconnus. Ne pas augmenter les dépenses sur le seul ROAS.

### Autoévaluation formative du capstone : 88/100
Cohérence/exactitude 23/25 ; explication 18/20 ; application 22/25 ; arbitrages 17/20 ; sources 8/10. Le blueprint assemble stratégie, produit, opérations, marketing, finance et gouvernance ; il n'est ni un système construit ni un lancement réel. Aucun examinateur indépendant.

## Bilan du bloc 3 — 2026-12-30

| Leçon | Sujet | Autoévaluation |
|---|---|---:|
| 01 | Fondamentaux POD | 88/100 |
| 02 | Recherche de niche | 87/100 |
| 03 | Positionnement et marque | 86/100 |
| 04 | Design IA et droits | 85/100 |
| 05 | Fournisseurs et marchés | 86/100 |
| 06 | Boutique et conversion | 88/100 |
| 07 | Automatisation et webhooks | 87/100 |
| 08 | Marketing et acquisition | 86/100 |
| 09 | Support, finance et analytics | 85/100 |
| 10 | Projet de synthèse | 88/100 |

**Moyenne formative arithmétique : 86,6/100.** Il s'agit d'autoévaluations du même apprenant, non d'un examen indépendant ou d'une certification. Aucune leçon n'atteint la cible de maîtrise 90/100 avec épreuve de transfert corroborante.

**Compétences conceptuelles couvertes :** modèle POD et contribution ; recherche de niche ; identité de marque ; design et droits ; sélection fournisseurs ; boutique et conversion ; orchestration événementielle ; marketing et incrémentalité ; support, litiges et trésorerie ; gouvernance et capstone.

**Lacunes terrain :** aucune demande acheteur validée, aucun échantillon physique, aucune marque juridiquement vérifiée, aucune boutique ni intégration construite, aucune vente ou campagne, aucune mesure CAC/conversion/réachat, aucune revue fiscale par pays, aucune épreuve indépendante.

**Conclusion honnête :** le programme de dix leçons est parcouru et le blueprint de marque autonome est conçu. Le bloc est terminé pédagogiquement au niveau du contenu, mais la maîtrise n'est pas certifiée et la marque n'est pas prête à être déclarée rentable ou opérationnelle. La prochaine phase est la validation terrain et l'examen indépendant, à conduire avec les autorisations, marchés, budget et comptes nécessaires.

### Sources complémentaires consultées le 2026-12-30
- WIPO, « Check Availability: Is Your Trademark Already Used by Others? » : https://www.wipo.int/en/web/madrid-system/check-availability — recherche de marques, territoires et classes, limites des bases.
- WIPO, « Global Brand Database » : https://www.wipo.int/en/web/global-brand-database/index — marques internationales et collections nationales participantes.
- U.S. Copyright Office, « Copyright and Artificial Intelligence, Part 2: Copyrightability » : https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf — contribution humaine aux œuvres assistées par IA dans le cadre américain.
- Printful, « Gelato vs Printful » : https://www.printful.com/printful-vs-gelato — comparaison commerciale de production et qualité.
- Gelato, « Integrate with Gelato » : https://www.gelato.com/integrations — API, intégrations et webhooks.
- Printify, « Printify vs Printful » : https://printify.com/printify-vs-printful/ — réseaux de fournisseurs et critères de sélection.
- Shopify, « Ecommerce UX: Design Strategies and Best Practices (2026) » : https://www.shopify.com/blog/ecommerce-ux — friction et checkout.
- Shopify Help, « Order paid » : https://help.shopify.com/en/manual/shopify-flow/reference/triggers/order-paid — distinction paiement capturé et déclenchement workflow.
- Shopify Help, « Creating webhooks » : https://help.shopify.com/en/manual/fulfillment/setup/notifications/webhooks — événements et échecs webhook.
- Shopify Dev, « Create Flow action endpoints » : https://shopify.dev/docs/apps/build/flow/actions/endpoints — retries et identifiant d'action pour idempotence.
- Stripe, « Dispute sample evidence packets » : https://docs.stripe.com/disputes/visual-evidence — preuves de paiement, communication, livraison et politiques.
- FTC, « Final Rule Banning Fake Reviews and Testimonials » : https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials — faux avis et indicateurs sociaux.
- FTC, « Advertising FAQs: A Guide for Small Business » : https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business — véracité des claims et témoignages.
- OECD, « Consumption Tax Trends 2026 — Value-added taxes » : https://www.oecd.org/en/publications/consumption-tax-trends-2026_1597a636-en/full-report/value-added-taxes-main-design-features-and-trends_72c996c5.html — enjeux de TVA transfrontalière.

### Historique — 2026-12-30
- Leçons 03 à 10 ajoutées dans le même carnet en conservant l'historique.
- Blueprint fictif Pawfolio Studio conçu.
- Moyenne formative du bloc : 86,6/100 ; aucune validation indépendante, aucun lancement ni vente.
- Bloc marqué « programme étudié / pratique terrain restante », et non « maîtrise certifiée ».


# CYCLE 2 — REPRISE APPROFONDIE : POD, DROPSHIPPING ET MARQUES AUTONOMES PAR IA
**Ouverture : 2026-12-30 — statut : actif.**  
**Mandat :** reprendre la filière depuis ses fondations, sans effacer ni invalider l'historique du premier parcours. Les anciennes leçons constituent un socle, pas une preuve de maîtrise. Le deuxième cycle explore des angles nouveaux, des méthodes plus exigeantes, des cas multi-pays, des scénarios adversariaux et des livrables opérationnels. ChatGPT reste l'unique apprenant.

## Méthode renforcée V2
1. **Diagnostic avant enseignement :** tenter de résoudre un cas inédit avant de consulter les nouvelles sources ; consigner les erreurs et les hypothèses.
2. **Recherche triangulée :** privilégier textes officiels, documentation technique primaire, données de terrain et sources sectorielles ; séparer les faits des affirmations commerciales.
3. **Apprentissage par décision :** chaque leçon doit produire un artefact utilisable (modèle financier, matrice, architecture, procédure, code ou protocole de test).
4. **Cas adversariaux :** ajouter retards, hausse de coûts, taxes, fraude, remboursements, fournisseurs défaillants, données incomplètes et contraintes de trésorerie.
5. **Transfert :** réappliquer les principes à un autre produit, marché ou modèle de distribution.
6. **Évaluation honnête :** grille 100 points du skill ; aucune note de maîtrise sans preuve de transfert. Sans examinateur distinct disponible, indiquer explicitement « autoévaluation » ou « non évalué ».
7. **Boucle d'amélioration :** tester une modification de méthode, mesurer si elle améliore l'exactitude, la profondeur, la qualité des sources ou le transfert, puis conserver ou rejeter cette modification.
8. **Réalité opérationnelle :** aucune simulation ne sera présentée comme vente, validation de demande, intégration en production ou performance réelle.

## Nouveau programme avancé — version de travail
| Module | Axe approfondi | Livrable attendu |
|---|---|---|
| 01 | Économie unitaire réelle : prix TTC/HT, taxes, frais, remboursements, change, coûts variables et trésorerie | Modèle de contribution multi-pays |
| 02 | Validation de demande : JTBD, signaux comportementaux, volonté de payer, tests séquentiels et précommandes encadrées | Protocole de validation falsifiable |
| 03 | Architecture d'offre : produit héros, bundles, personnalisation, gamme et rationalisation des SKU | Architecture de catalogue |
| 04 | Différenciation défendable : communauté, expérience, données propriétaires, service et coûts de copie | Carte d'avantage concurrentiel |
| 05 | Ingénierie fournisseurs : qualité, SLA, capacité, routage, redondance et coût livré | Scorecard et stratégie multi-fournisseurs |
| 06 | Expansion internationale : sécurité produit, information précontractuelle, retours, TVA, douanes et confidentialité | Matrice pays-produit-conformité |
| 07 | Studio créatif et gouvernance des droits : provenance, licences, actifs clients, contrôle humain | Pipeline créatif traçable |
| 08 | Conversion avancée : merchandising, prix, preuve, friction, personnalisation et expérimentation | Plan CRO avec garde-fous |
| 09 | Growth science : incrémentalité, cohortes, fatigue créative, réachat, contribution par canal | Système de mesure causal |
| 10 | Architecture IA : workflows vs agents, orchestration, évaluations, observabilité, budgets et permissions | Architecture testable |
| 11 | Fiabilité du service : exceptions, retours, litiges, fraude, réputation et récupération de service | Manuel d'incident |
| 12 | Capital allocation : cash conversion cycle, besoin en fonds de roulement, seuils d'arrêt et d'expansion | Modèle de décision scale/hold/kill |
| 13 | Résilience : cyber, dépendance plateforme, panne fournisseur, continuité et reprise | Plan de continuité |
| 14 | Capstone adversarial multi-pays | Système complet défendu sur scénarios inconnus |

Ce programme est évolutif : il pourra être étendu si les recherches révèlent des compétences manquantes. Il ne constitue pas une promesse de maîtrise automatique.

## Diagnostic initial V2 — 2026-12-30
**Statut :** tentative autonome du modèle, avant nouvelle leçon ; aucun examinateur indépendant ; note non attribuée.

### Cas inédit
Une marque vend une affiche personnalisée à 39 € TTC à des consommateurs en France. Pour le scénario pédagogique seulement, on suppose un taux de TVA de 20 %. Coûts hypothétiques par commande : impression 14 €, livraison 5 €, frais de paiement 1,50 €, provision incidents/remboursements 1,50 €, acquisition 8 €. Les coûts sont traités ici comme coûts économiques nets pour simplifier ; leur traitement réel dépend de la facture, du droit à déduction et de la juridiction.

### Tentative et correction
- Chiffre encaissé TTC : 39 €.
- Base hors TVA à 20 % : 39 / 1,20 = 32,50 €.
- TVA incluse dans le prix : 6,50 €.
- Coûts opérationnels et acquisition du scénario : 14 + 5 + 1,50 + 1,50 + 8 = 30 €.
- Contribution après acquisition, avant frais fixes et autres coûts omis : 32,50 − 30 = **2,50 €**, soit 6,41 % du prix TTC.

**Erreur conceptuelle mise en évidence :** le premier capstone affichait 39 € comme prix HT dans son calcul, alors qu'un prix consommateur peut être TTC selon le marché et le mode de présentation. Si 39 € est TTC dans cet exemple, la contribution précédemment calculée à 9 € surestime la contribution de 6,50 €. Si 39 € est réellement HT, le calcul précédent peut être cohérent sous ses autres hypothèses. Le statut HT/TTC doit donc être explicite dans chaque modèle.

### Stress test
- Si le CAC monte de 8 € à 12 €, la contribution tombe de 2,50 € à −1,50 €.
- Si impression et livraison augmentent ensemble de 3 €, elle tombe à −0,50 €.
- Si les deux chocs se produisent, elle tombe à −4,50 €.
- Avec 50 commandes similaires, les coûts fournisseur impression + livraison représentent 50 × 19 € = **950 €** à financer selon les délais de prélèvement et de versement. Le chiffre d'affaires encaissé ne doit pas être confondu avec la trésorerie libre : la TVA collectée, les remboursements, les frais et les décalages de paiement doivent être provisionnés.

### Conclusion diagnostique
La principale faiblesse détectée dans le premier cycle est le risque de mélanger prix TTC et HT, contribution et bénéfice, rentabilité et trésorerie. Le deuxième cycle commencera donc par une modélisation plus rigoureuse, avant d'approfondir l'acquisition ou l'automatisation. Aucun résultat commercial n'est déduit de cette simulation.

## Première recherche du cycle V2 — repères documentaires
- Commission européenne, « VAT for businesses » : https://taxation-customs.ec.europa.eu/taxation/vat/vat-businesses_en — la TVA est calculée sur le prix de vente, les taux varient selon les États et les entreprises éligibles peuvent déduire la TVA payée selon les règles applicables.
- Commission européenne, « The One Stop Shop » : https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en — mécanismes OSS/IOSS et ventes B2C transfrontalières dans l'UE ; l'applicabilité dépend du flux et de l'établissement.
- Shopify Dev, « Idempotent requests » : https://shopify.dev/docs/api/usage/idempotent-requests — répétition sûre de requêtes et prévention d'effets dupliqués.
- Shopify Dev, « Verify webhook deliveries » : https://shopify.dev/docs/apps/build/webhooks/verify-deliveries — vérification des livraisons, déduplication et traitement idempotent.
- Commission européenne, « E-commerce, distance and off-premises selling » : https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/ — obligations de vente à distance et sécurité des produits pour les ventes B2C dans l'UE.
- Shopify Enterprise, « A Practical 7-Step Guide to Ecommerce Data Integration (2026) » : https://www.shopify.com/enterprise/blog/ecommerce-data-integration — observabilité et rapprochement des systèmes ; source commerciale à traiter comme guide fournisseur, pas comme norme indépendante.

**Prochaine étape :** Module 01 — reconstruire un modèle économique complet qui sépare ventes TTC/HT, taxes collectées, coûts directs, contribution, frais fixes, trésorerie et besoin en fonds de roulement, puis le tester sur plusieurs pays et chocs de coûts.


## Cycle 2 — Module 01 : Économie unitaire, taxes et trésorerie — 2026-12-30

**Statut :** étudié ; modèle et stress tests réalisés par l'IA. Évaluation formative autoévaluée, sans examinateur indépendant. Les chiffres sont pédagogiques, pas des résultats de marché.

### Objectifs observables
- Séparer prix TTC, base HT, taxe collectée, ventes nettes et cash disponible.
- Construire une contribution unitaire avec les coûts directs, frais de paiement, incidents et CAC.
- Déterminer le seuil de rentabilité selon la contribution et les frais fixes.
- Distinguer rentabilité comptable et besoin de financement lié au délai de versement.
- Tester les effets du CAC, du coût livré, du taux de change et des délais de paiement.

### Concepts et formules

Pour un prix TTC P et un taux de taxe t, lorsque le prix est effectivement TTC et que la taxe est applicable :
- Base HT = P / (1 + t).
- Taxe incluse = P − HT.
- Contribution avant acquisition = HT − production − livraison − frais de paiement − coût attendu des incidents.
- Contribution après acquisition = contribution avant acquisition − CAC.
- Résultat opérationnel simplifié = commandes × contribution après acquisition − frais fixes.
- Seuil de rentabilité en commandes = frais fixes / contribution positive par commande ; cette formule ne s'applique pas si la contribution est nulle ou négative.

Une provision d'incidents ne doit pas être choisie arbitrairement dans une entreprise réelle : elle peut être estimée par probabilité d'incident × perte moyenne non récupérable, complétée par les frais de gestion et de paiement pertinents. Les coûts et taxes récupérables/non récupérables doivent être traités séparément selon la juridiction et les pièces justificatives.

### Cas reconstruit : Pawfolio Studio (hypothèses pédagogiques)

Prix client : 39 € TTC. Hypothèse de taux : 20 %. Base HT = 39 / 1,20 = 32,50 € ; taxe incluse = 6,50 €.

| Poste par commande | Hypothèse |
|---|---:|
| Impression | 14,00 € |
| Livraison | 5,00 € |
| Frais de paiement | 1,50 € |
| Provision incidents | 1,50 € |
| CAC | 8,00 € |
| Total des coûts modélisés | 30,00 € |
| Contribution après acquisition | **2,50 €** |

Contribution avant acquisition = 10,50 €. Contribution après CAC = 2,50 €, soit 7,69 % de la base HT. Ce montant n'est ni le bénéfice net ni le cash libre : frais fixes, salaires, impôts, coûts logiciels, change, coûts de service et éléments omis ne sont pas inclus.

**Correction de méthode :** le capstone précédent avait calculé comme si 39 € était un prix HT. Si 39 € est TTC dans ce scénario, la contribution antérieure de 9 € était surestimée de 6,50 €. Si 39 € était réellement HT, l'ancien calcul était basé sur une autre convention. Toute feuille financière doit afficher explicitement la convention HT/TTC et la juridiction.

### Sensibilité

| Scénario | Contribution après CAC |
|---|---:|
| Base | +2,50 € |
| CAC de 12 € au lieu de 8 € | −1,50 € |
| Production + livraison augmentent de 3 € | −0,50 € |
| Deux chocs combinés | −4,50 € |
| Prix TTC à 42 €, autres hypothèses constantes | +5,00 € |

Avec 1 500 € de frais fixes mensuels hypothétiques :
- Contribution 2,50 € : seuil simplifié de 600 commandes/mois.
- Contribution 5 € : seuil simplifié de 300 commandes/mois.
- Contribution négative : aucun volume ne permet d'atteindre le seuil ; chaque commande aggrave le déficit contributif.

À 39 € TTC, pour viser 5 € de contribution après CAC sous les hypothèses conservées, le prix TTC arithmétique devient 42 €. Cela ne prouve pas que le marché acceptera ce prix : élasticité, concurrence et conversion restent à tester.

### Trésorerie et besoin en fonds de roulement

Cas de stress : 50 commandes par jour, fournisseur payé immédiatement, CAC payé au fil des dépenses, fonds du processeur disponibles après un délai illustratif de 4 à 6 jours ouvrés (3 jours minimum de règlement France dans la documentation Shopify, puis 1 à 3 jours bancaires ; les délais réels dépendent du compte, du risque, du calendrier, des réserves et du prestataire).

- Coût impression + livraison : 19 € par commande.
- Décaissement fournisseur quotidien : 50 × 19 = 950 €.
- CAC quotidien : 50 × 8 = 400 €.
- Sorties fournisseur + acquisition : 1 350 €/jour.
- Besoin de pont de trésorerie simplifié sur 4 à 6 jours : **5 400 à 8 100 €**, avant coussin de sécurité, taxes à réserver, remboursements, frais supplémentaires et autres décaissements.

Rapprochement économique journalier pour 50 commandes :
- Encaissements clients TTC : 1 950 €.
- Taxe incluse à isoler : 325 €.
- Ventes HT : 1 625 €.
- Frais de paiement supposés : 75 €.
- Production + livraison : 950 €.
- Provision incidents : 75 €.
- Acquisition : 400 €.
- Contribution restante : 125 €.

L'égalité 1 950 = 325 + 75 + 950 + 75 + 400 + 125 rapproche les flux de l'exemple. Elle ne signifie pas que toute cette somme est simultanément disponible : les dates de débit et de versement sont différentes. Les fonds en attente, réserves, remboursements et litiges peuvent réduire ou retarder les versements.

### Change et coûts transfrontaliers

Si les coûts fournisseur sont libellés dans une autre devise, le modèle doit convertir chaque coût au taux réellement appliqué et ajouter spread/frais. Stress test pédagogique : hausse adverse de 3 % sur le coût fournisseur de 19 € = 0,57 € de coût supplémentaire par commande ; contribution de base ramenée de 2,50 € à 1,93 €. Ce n'est pas une prévision de change, seulement un test de sensibilité. Le risque peut être réduit par devise de facturation cohérente, seuils de conversion, marge de sécurité et rapprochement par devise.

### Règles de pilotage proposées

1. Bloquer le lancement d'un SKU si le coût livré complet et la convention fiscale ne sont pas documentés.
2. Définir un CAC maximum à partir de la contribution avant acquisition, puis garder une marge de sécurité ; ne pas déduire le CAC maximum d'un ROAS seul.
3. Maintenir des réserves distinctes pour taxes, remboursements/incidents et dépenses fournisseurs.
4. Calculer le cash runway et le besoin de financement par jour de commandes, en intégrant le délai de règlement réel et les réserves du processeur.
5. Mettre en pause les campagnes si la contribution devient négative ou si la capacité de financement des commandes est insuffisante.
6. Réconcilier commandes, paiements capturés, frais, versements, factures fournisseurs, remboursements et banque.
7. Refaire les calculs par pays, canal, SKU et devise ; ne jamais appliquer un taux de taxe universel.

### Exercice de transfert effectué par l'IA

Le raisonnement a été transféré d'une affiche personnalisée vers un produit POD différent, sans supposer que les coûts, taux de retour ou taxes sont identiques. Le modèle reste identique en structure, mais les paramètres doivent être reconstruits : prix et taxe par destination, coût de fabrication, poids/transport, retours, frais, CAC, devises, délais et obligations de conformité. Une moyenne mondiale unique masquerait les risques.

### Autoévaluation formative

Grille standard du skill :
- Exactitude factuelle et calculs : 23/25.
- Rappel et explication autonome : 17/20.
- Application pratique : 23/25.
- Raisonnement, arbitrages et limites : 18/20.
- Qualité des sources et traçabilité : 9/10.
- **Total autoévalué : 90/100.**

**Réserve obligatoire :** ce score est une autoévaluation de l'IA, pas une note indépendante. Le transfert a été réalisé sur un cas conceptuel, pas sur des données réelles. La maîtrise n'est pas certifiée par un examinateur externe. Le seuil de 90 est atteint à titre provisoire sur cette tentative, mais une seconde épreuve indépendante et des données réelles restent nécessaires avant de déclarer le module maîtrisé.

### Erreurs et limites identifiées
- Confusion HT/TTC dans le premier capstone : corrigée et documentée, sans effacer l'historique.
- Provision incidents et frais de paiement : hypothèses fixes pour simplifier ; doivent être remplacées par des données observées et les tarifs contractuels.
- TVA et obligations : ne peuvent pas être généralisées d'un pays à l'autre ; statut du vendeur, lieu d'établissement, flux des biens, importateur et règles de destination à vérifier.
- Le besoin de trésorerie illustratif suppose des décaissements immédiats et des versements différés ; il doit être recalculé avec les vrais calendriers fournisseurs et PSP.

### Sources consultées
- Commission européenne, « Taxable amount » : https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/taxable-amount_en — base taxable et contrepartie.
- Commission européenne / Access2Markets, « Value added tax in France » : https://trade.ec.europa.eu/access-to-markets/en/content/value-added-tax-1 — taux et cadre français, page mise à jour le 1 octobre 2026.
- Shopify Help Center, « How Shopify Payments payout timing works » : https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payout-timing — délais de règlement, banque, réserves et facteurs de retard.
- Shopify Help Center, « Viewing and exporting Shopify Payments payout details » : https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details — rapprochement des versements, frais, réserves, remboursements et ajustements.

### Expérience d'amélioration de méthode
**Changement testé :** avant de calculer une marge, imposer un « en-tête de convention » indiquant pays, devise, TTC/HT, taux et traitement fiscal des coûts, moment du débit fournisseur, délai de versement PSP, CAC et provision incidents.
**Résultat qualitatif :** ce contrôle a révélé immédiatement l'erreur de 6,50 € du capstone initial et a empêché de confondre la contribution avec la trésorerie disponible. Expérience encourageante mais non comparative sur un grand échantillon ; statut : **prometteur, à retester**.

**Prochaine étape :** Module 02 — validation de demande et volonté de payer, avec protocole falsifiable, signaux comportementaux et précommandes encadrées.


## Cycle 2 — Module 02 : Validation de demande et volonté de payer — 2026-12-30

**Statut :** étudié ; protocole falsifiable conçu et cas adversarial simulé par l'IA. Aucune enquête réelle, aucun trafic, aucune précommande ni vente n'ont été réalisés. Évaluation formative autoévaluée, sans examinateur indépendant.

### 1. Diagnostic autonome avant enseignement

**Cas :** lancer Pawfolio Studio, affiche personnalisée de portrait d'animal, en POD.

**Tentative initiale de l'IA :** définir « propriétaires d'animaux » comme segment, interpréter des likes et commentaires positifs comme intérêt, publier plusieurs créations, puis lancer des publicités et mesurer les clics.

**Critique du diagnostic :**
- « Propriétaires d'animaux » est une population trop large : elle ne définit ni situation d'achat, ni déclencheur, ni budget, ni canal.
- Les likes et compliments sont des signaux faibles et facilement influencés par la créativité, la distribution et les biais de sélection.
- Un clic n'établit ni l'intention d'achat, ni la volonté de payer, ni la rentabilité.
- Lancer des publicités avant de définir les seuils, le coût par visite qualifiée, le prix testé et la contribution par commande rend l'expérience difficile à interpréter.
- Il manque une hypothèse falsifiable et un critère d'arrêt.

**Lacune détectée :** confondre intérêt déclaré, engagement numérique, demande solvable et économie viable.

### 2. Principes fondamentaux

#### 2.1 Demande = situation + solution + arbitrage + action

Une hypothèse de demande exploitable doit préciser :
1. **Qui** rencontre le problème ou souhaite le résultat ?
2. **Dans quelle situation** et à quelle fréquence ?
3. **Quel résultat** cherche-t-il réellement ?
4. **Quelle solution de remplacement** utilise-t-il aujourd'hui ?
5. **Quel coût ou compromis** accepte-t-il déjà ?
6. **Quel événement déclenche** l'achat ?
7. **Qui décide et paie** ?
8. **Quelle action observable** démontrerait une demande ?

Pour Pawfolio, « les gens aiment les animaux » n'est pas un segment. Hypothèses plus précises à comparer :
- acheteurs de cadeaux personnalisés à l'occasion d'un anniversaire ou d'une adoption ;
- propriétaires qui veulent conserver un souvenir d'un animal vivant ;
- personnes qui commémorent un animal décédé ;
- acheteurs de décoration intérieure recherchant une pièce personnalisée.

Ces segments ne sont pas déclarés validés. Ils peuvent avoir des déclencheurs, sensibilités au prix, attentes de qualité et exigences émotionnelles très différentes.

#### 2.2 JTBD — Jobs To Be Done

Le JTBD décrit le progrès que la personne veut accomplir, pas une catégorie démographique.

Formulation utile :
« Quand [situation], je veux [progrès recherché], afin de [résultat]. »

Exemple hypothétique :
« Quand je cherche un cadeau mémorable pour une personne qui vient d'adopter un animal, je veux transformer une photo importante en objet décoratif personnel, afin d'offrir un souvenir qui ne ressemble pas à un cadeau générique. »

Il faut distinguer :
- job fonctionnel : obtenir une affiche imprimée et livrée ;
- job émotionnel : exprimer l'attachement, préserver un souvenir ;
- job social : offrir un cadeau qui montre une attention personnelle.

Le job doit être vérifié par des histoires d'achat réelles, pas seulement par une phrase bien écrite.

#### 2.3 Échelle de force des preuves

Du plus faible au plus fort, à interpréter dans son contexte :

| Signal | Ce qu'il prouve | Ce qu'il ne prouve pas |
|---|---|---|
| Like, commentaire positif | Réaction à un contenu | Intention d'achat |
| Réponse « j'aime l'idée » | Intérêt déclaré | Budget ou action |
| Clic vers la page | Curiosité / pertinence possible | Achat |
| Inscription qualifiée | Volonté de poursuivre | Volonté de payer |
| Demande de devis / choix d'options | Effort et intérêt plus concrets | Transaction |
| Ajout au panier / début checkout | Intention plus forte | Paiement final |
| Dépôt ou précommande payée | Engagement financier | Demande répétable ou rentabilité |
| Achat livré sans remboursement | Transaction réelle | Rétention ou économie durable |
| Réachat / recommandation mesurée | Valeur durable possible | Généralisation à tout le marché |

La progression est une heuristique, pas une loi universelle. Les frictions, la confiance, le prix et le contexte changent la valeur de chaque signal.

Strategyzer recommande de questionner les faits passés (« quand avez-vous acheté pour la dernière fois ? ») plutôt que les intentions hypothétiques, puis de compléter les entretiens par des expériences qui observent des actions. L'USAID distingue entretiens, choix discrets et évaluations de volonté de payer, tout en signalant que les choix déclarés ne sont pas équivalents à l'adoption réelle.

### 3. Recherche qualitative : comprendre avant de vendre

#### Questions utiles d'entretien

- Racontez-moi le dernier cadeau personnalisé que vous avez acheté.
- Pour qui était-il et à quelle occasion ?
- Qu'avez-vous comparé avant de choisir ?
- Combien avez-vous réellement payé, livraison comprise ?
- Qu'est-ce qui vous a presque fait renoncer ?
- Comment avez-vous jugé la qualité et la fiabilité du vendeur ?
- Avez-vous déjà acheté un portrait, une affiche ou un objet lié à un animal ?
- Qu'avez-vous fait la dernière fois que vous avez voulu conserver un souvenir de votre animal ?
- Quel produit avez-vous finalement choisi et pourquoi ?

À éviter :
- « Achèteriez-vous Pawfolio ? »
- « Trouvez-vous notre idée géniale ? »
- « Combien seriez-vous prêt à payer ? » sans ancrage comportemental.
- Montrer le concept avant de comprendre la solution actuelle, ce qui biaise les réponses.

#### Échantillonnage exploratoire

Pour une première exploration, recruter par segment et non uniquement parmi ses amis ou abonnés. Un petit lot de 12 à 20 entretiens peut faire émerger des motifs et des contradictions ; il ne fournit pas une estimation statistiquement représentative du marché. Arrêter ou prolonger selon la saturation des motifs, la diversité des profils et les nouvelles informations, pas selon un chiffre magique.

Consigner les verbatims avec consentement, distinguer citations exactes et interprétations, et supprimer les données personnelles non nécessaires.

### 4. Mesurer la volonté de payer

Aucune méthode déclarative ne remplace les transactions, mais plusieurs méthodes permettent de réduire l'incertitude avant de vendre.

- **Historique d'achat :** prix réellement payé pour une alternative comparable. Bon ancrage, mais le produit n'est pas identique.
- **Gabor-Granger :** présenter des prix successifs et mesurer l'intention déclarée d'achat à chaque niveau. Utile pour explorer une courbe de demande, sensible au biais hypothétique et à l'ordre des questions.
- **Van Westendorp :** demander à quel prix le produit paraît trop bon marché, bon marché, cher et trop cher. Utile pour explorer les perceptions de prix, mais ne donne pas automatiquement un prix optimal ni une demande réelle.
- **Conjoint / choix discrets :** faire arbitrer plusieurs combinaisons d'attributs et de prix. Permet d'estimer les compromis relatifs ; un choix expérimental reste distinct d'un achat.
- **Test de prix en situation :** présenter une offre réelle et comparer le comportement à prix différents avec affectation aléatoire et conditions identiques.
- **Précommande / achat :** preuve plus forte si le client connaît le produit, le prix total, les délais, les conditions d'annulation et la politique de remboursement.

Une étude publiée sur le Van Westendorp compare cette mesure hypothétique à des méthodes de volonté de payer incitatives et souligne ses biais potentiels, même si elle trouve une capacité prédictive utile dans le contexte étudié. Conclusion : l'utiliser comme instrument exploratoire, pas comme vérité tarifaire.

### 5. Protocole falsifiable pour Pawfolio Studio

**Hypothèse principale H1 :** parmi un segment défini d'acheteurs de cadeaux personnalisés pour propriétaires d'animaux, une offre d'affiche personnalisée avec qualité, délai et prix clairement affichés déclenche une proportion mesurable d'achats réels à une contribution positive.

**Hypothèses secondaires :**
- H2 : le segment « cadeau à occasion précise » convertit mieux que le segment « décoration personnelle ».
- H3 : la personnalisation et la qualité d'impression sont des critères de décision plus importants que le nombre de styles graphiques.
- H4 : le prix TTC acceptable doit laisser une contribution positive après coûts directs, incidents et acquisition.

#### Étape A — Préparer une offre testable

Avant tout trafic :
- définir un seul segment et un seul job principal par page ;
- disposer d'une maquette honnête, sans présenter un rendu simulé comme une photo réelle du produit ;
- obtenir un échantillon physique ou afficher clairement que les visuels sont des simulations ;
- vérifier le coût livré, la qualité, les pays desservis, le délai et les limites de personnalisation ;
- fixer prix total, livraison, devise, conditions et politique de remboursement ;
- calculer la contribution maximale disponible pour l'acquisition ;
- instrumenter les événements : visite qualifiée, vue produit, choix de personnalisation, ajout panier, checkout, paiement, annulation, remboursement et livraison.

#### Étape B — Découverte qualitative

Plan exploratoire proposé :
- 15 entretiens au départ, répartis entre au moins trois segments ;
- ne pas présenter la marque dans les premières questions ;
- relever les achats passés, prix, alternatives, déclencheurs et objections ;
- classer chaque observation comme fait passé, déclaration, interprétation ou hypothèse.

**Règle de décision interne proposée :** si moins de 5 personnes sur 15 décrivent un épisode récent et concret correspondant au job, ne pas investir dans une boutique complète ; reformuler le segment ou le problème et refaire la découverte. Ce seuil est une règle de gestion expérimentale, pas une norme scientifique.

#### Étape C — Test comportemental de page

Plan de test initial, à ajuster après le pilote :
- obtenir 300 visites qualifiées au total, provenant d'au moins deux sources d'acquisition ;
- séparer les segments avec des pages ou paramètres de campagne distincts ;
- afficher le prix total et les délais avant l'action principale ;
- mesurer le taux d'inscription qualifiée, l'ajout panier et le checkout ;
- filtrer bots, trafic interne, doublons évidents et visiteurs hors zone de livraison ;
- analyser les résultats par canal, segment et appareil.

**Seuils exploratoires proposés :**
- moins de 3 % d'inscriptions qualifiées après 300 visites : signal faible, arrêter cette proposition ou réviser fortement ;
- 3 à 7 % : incertain, approfondir les objections et répéter avec une nouvelle cohorte ;
- plus de 7 % : signal encourageant, mais pas validation d'achat ; passer à une offre transactionnelle encadrée.

Ces seuils sont des garde-fous internes inventés pour ce protocole. Ils ne sont ni des benchmarks sectoriels ni une garantie de significativité statistique. Le trafic doit être réellement qualifié ; 300 visiteurs mal ciblés n'apprennent presque rien.

#### Étape D — Test de prix

Comparer, par exemple, 39 € TTC et 45 € TTC, uniquement après avoir vérifié le coût livré et le cadre légal du marché. Affecter les visiteurs éligibles aléatoirement, conserver le même visuel, les mêmes délais, le même canal et les mêmes conditions. Ne pas montrer deux prix différents à une même personne sans cohérence ou explication.

Mesurer :
- conversion en paiement, pas seulement clic ;
- contribution avant acquisition par commande ;
- coût d'acquisition par acheteur ;
- contribution par visiteur qualifié ;
- annulations et remboursements ;
- motifs d'abandon et réclamations.

Exemple de logique : un prix plus élevé peut convertir moins mais produire davantage de contribution par visiteur. Le gagnant n'est donc pas nécessairement le prix qui maximise le taux de conversion. Avec de petits échantillons, déclarer le résultat « directionnel » et non concluant ; calculer l'incertitude et prolonger le test si nécessaire.

#### Étape E — Précommande responsable

Une précommande n'est pas un simple bouton factice. Avant d'encaisser :
- avoir une base raisonnable de pouvoir honorer la commande ;
- afficher clairement qu'il s'agit d'une précommande, le prix total et une date ou fenêtre de livraison réaliste ;
- expliquer les conditions de retard, d'annulation et de remboursement ;
- vérifier les règles de protection du consommateur du pays ciblé ;
- protéger les photos personnelles et limiter leur conservation ;
- ne jamais utiliser de faux compteurs, faux avis, fausse rareté ou faux témoignages.

Pour les ventes en ligne aux États-Unis, la FTC indique qu'un vendeur doit avoir une base raisonnable pour expédier dans le délai annoncé ; en cas de retard, il doit obtenir l'accord du client ou rembourser la commande non expédiée. Cette règle est américaine et ne doit pas être extrapolée à tous les pays. Les règles européennes, britanniques, canadiennes et autres doivent être vérifiées séparément avant commercialisation.

### 6. Cas adversarial simulé — résultats fictifs

**Données simulées uniquement :** 300 visites qualifiées, 18 inscriptions qualifiées (6 %), 9 ajouts panier (3 %), 4 checkouts initiés (1,33 %), 2 paiements (0,67 %), 1 annulation ultérieure.

**Lecture correcte :**
- 6 % d'inscription se situe dans la zone « incertaine » du protocole proposé, pas dans la zone de validation.
- Deux paiements sont un signal plus fort que 18 inscriptions, mais l'échantillon est trop petit pour conclure à une demande reproductible.
- Une annulation sur deux achats est un signal d'alerte, mais n'est pas une estimation stable du taux d'annulation.
- Il faut comprendre le canal, la provenance, le motif d'achat, le prix, le délai, le motif d'annulation et le profil des acheteurs.
- Il serait incorrect d'annoncer « 0,67 % de conversion validée » comme un taux fiable ou d'extrapoler les ventes.

**Décision :** ne pas lancer à grande échelle. Continuer une itération limitée, rechercher les raisons d'abandon et d'annulation, vérifier le produit physique et répéter le test sur une cohorte distincte.

### 7. Lien avec le module 01 : la demande doit être économiquement viable

Le test doit être relié au modèle de contribution, et pas seulement au nombre de ventes.

Pour l'exemple pédagogique précédent :
- 39 € TTC avec hypothèse de TVA de 20 % donne 32,50 € HT ;
- coûts avant acquisition : 22 € ;
- contribution avant acquisition : 10,50 € ;
- à 8 € de CAC, contribution après acquisition : 2,50 €.

Un test peut donc prouver que des personnes achètent sans prouver que le modèle est viable. Le prix, le CAC, les remboursements, le coût fournisseur, le taux de conversion et la trésorerie doivent être évalués ensemble. Si la contribution après acquisition est négative, augmenter le volume accélère la perte.

### 8. Artefact livré : fiche de validation à réutiliser

Pour chaque hypothèse, conserver :
- ID et date ;
- segment, situation et JTBD ;
- problème / solution de remplacement ;
- hypothèse falsifiable ;
- population éligible et canal ;
- méthode, taille de l'échantillon et durée ;
- prix total et conditions visibles ;
- métrique primaire et garde-fous ;
- seuil de succès, d'échec et d'incertitude définis avant le test ;
- résultats bruts et exclusions ;
- interprétation et limites ;
- décision : continuer, modifier, arrêter ;
- prochaine expérience.

**Règle de gouvernance IA :** l'IA peut rechercher, segmenter, produire des variantes créatives, analyser les événements et recommander un test. Elle ne doit pas inventer des avis, manipuler les résultats, masquer les conditions, encaisser des précommandes non autorisées ou modifier les prix en production sans limites et validation explicites.

### 9. Transfert conceptuel

Transfert du POD vers une marque de coques de téléphone personnalisées :
- job possible : protéger un téléphone tout en exprimant une identité visuelle ;
- alternatives : coques génériques, marques premium, personnalisation locale ;
- déclencheur : achat d'un nouveau téléphone, cadeau, remplacement d'une coque abîmée ;
- preuves à rechercher : achats passés, prix réellement payés, compatibilité des modèles, retours pour défaut/ajustement, engagement sur un design et achats payés ;
- nouveaux risques : compatibilité par modèle, qualité de protection, jaunissement, précision des découpes, sécurité des matériaux, coûts de retours.

Le protocole est transférable, mais les segments, coûts, attributs, preuves et seuils doivent être reconstruits. Le transfert reste conceptuel et n'est pas une validation de marché pour les coques.

### 10. Autoévaluation formative de l'IA

Grille standard :
- exactitude factuelle et distinction des niveaux de preuve : 23/25 ;
- rappel et explication autonome : 18/20 ;
- application pratique et protocole : 23/25 ;
- raisonnement, limites et risques : 18/20 ;
- qualité des sources et traçabilité : 9/10 ;
- **total autoévalué : 91/100.**

**Statut de preuve :** autoévaluation uniquement, aucun examinateur indépendant. Le protocole est un livrable conceptuel ; aucune donnée client, campagne, transaction ou précommande réelle n'a été collectée. Le seuil de 90 est atteint sur cette tentative, mais le module ne sera pas déclaré maîtrisé sans épreuve de transfert indépendante ou corroborante et confrontation à des données réelles.

### 11. Lacunes et corrections à retenir

- Le diagnostic initial était trop rapide et confondait likes/clics avec demande : corrigé par une échelle de preuves et des tests comportementaux.
- Les seuils proposés sont des règles expérimentales internes ; ils doivent être recalibrés selon le canal, la catégorie, le prix, le pays et la taille d'échantillon.
- Un petit nombre de précommandes ne prouve pas la répétabilité, la rétention ou la rentabilité.
- Les études déclaratives de prix sont exposées au biais hypothétique ; préférer des tests réels lorsque le cadre légal et opérationnel est prêt.
- Les précommandes créent des obligations de livraison et de remboursement ; elles ne sont pas un outil anodin de collecte d'intentions.
- La prochaine amélioration de méthode sera de pré-enregistrer les hypothèses, métriques, seuils et exclusions avant chaque test, afin de réduire le biais de confirmation et le déplacement opportuniste des critères.

### Sources consultées le 2026-12-30

- Alex Osterwalder, Strategyzer, « Don't Believe Your Customers! », 15 janvier 2015 : https://www.strategyzer.com/library/dont-believe-your-customers — préférer les faits passés et les comportements observés aux intentions déclarées.
- Kurt Bostelaar, Strategyzer, « How to Capture Customer Jobs, Pains, & Gains That Aren't Subjective », 25 juillet 2016 : https://www.strategyzer.com/library/how-to-capture-customer-jobs-pains-gains-that-arent-subjective — entretiens non biaisés, landing pages et expériences comportementales.
- USAID, « Discerning Demand Publication Supplemental », 2023 : https://www.usaid.gov/sites/default/files/2023-08/Discerning%20Demand%20Publication%20Supplemental.pdf — comparaison des méthodes qualitatives, choix discrets et volonté de payer ; limites des choix hypothétiques.
- Dennis Kloss et Roland Kunter, « The Van Westendorp Price-Sensitivity Meter as a Direct Measure of Willingness-to-Pay », European Journal of Management, 2016 : https://iabe.org/iabe-doi/article.aspx?DOI=EJM-16-2.4 — comparaison critique des mesures déclaratives de prix.
- U.S. Federal Trade Commission, « Mail, Internet, or Telephone Order Merchandise Rule », 16 CFR Part 435 : https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule — délais annoncés, consentement en cas de retard et remboursement pour ventes concernées aux États-Unis.

### Expérience d'amélioration de méthode

**Changement testé :** exiger avant chaque expérience une fiche pré-enregistrée avec hypothèse, segment, métrique primaire, garde-fous, seuils, exclusions et décision prévue.

**Résultat qualitatif :** le cas simulé montre que cette discipline évite de requalifier deux achats comme validation et force une décision « poursuivre sans scaler ». L'expérience n'est pas contrôlée sur des données réelles ; statut : prometteur, à retester.

**Prochaine étape :** Cycle 2 — Module 03 : architecture d'offre, produit héros, bundles, personnalisation, gamme et rationalisation des SKU.


## Cycle 2 — Module 03 : Architecture d'offre et épreuve de sélection d'une stack API pour créer une marque autonome — 2026-12-30

**Statut :** étude avancée et conception d'architecture terminées ; épreuve documentaire réalisée par l'IA. Les API ont été recherchées dans les documentations officielles. Aucun compte n'a été créé, aucune clé API n'a été fournie, aucun appel de production, paiement, enregistrement de domaine, campagne publicitaire, commande ou intégration réelle n'a été exécuté. Autoévaluation, sans examinateur indépendant.

### Mandat de l'épreuve donné par le directeur

Rechercher des outils disposant d'API permettant de créer une marque et d'automatiser le maximum de son fonctionnement, de la stratégie de marque à la boutique, la création visuelle, la production, la livraison, le marketing et le service client. Concevoir une stack cohérente, pas une simple liste de logiciels.

### 1. Diagnostic architectural de l'IA

Architecture de départ retenue :
- un modèle IA pour la recherche, la stratégie, la génération de contenus et la décision structurée ;
- un moteur créatif pour les visuels ;
- une plateforme de commerce pour les produits, commandes et clients ;
- un fournisseur POD pour la production et l'expédition ;
- un orchestrateur pour relier les systèmes et gérer les événements ;
- des outils dédiés au CRM, au marketing, au support et au suivi ;
- une couche de gouvernance pour les permissions, validations et limites financières.

Point critique : « API disponible » ne signifie pas « tout est automatisable », ni « accès immédiat garanti », ni « service disponible dans tous les pays ». Il faut vérifier les scopes, plans, pays, quotas, coûts, approbations d'applications, restrictions de données et conditions contractuelles.

### 2. Cartographie des outils vérifiés par documentation officielle

| Étape | Outil candidat | Capacités API documentées | Limites / statut |
|---|---|---|---|
| Cerveau et orchestration IA | OpenAI API | Responses API, appels de fonctions, outils intégrés, entrées multimodales et sorties structurées JSON Schema | Les sorties doivent encore être validées par des règles métier ; erreurs, refus et sorties incomplètes à gérer |
| Identité et créations visuelles | Adobe Firefly Services | API de génération, opérations composites, upscale et Custom Models pour variations alignées sur un style de marque | Accès, droits d'usage, crédits et conditions commerciales à vérifier avant choix final |
| Création graphique | Canva REST API | Création de designs et API de génération de designs/images | Les APIs de génération consultées sont en preview ; les applications publiques utilisant les APIs preview ne passent pas la revue de publication et ne sont pas disponibles à tous les utilisateurs. Pas retenu comme dépendance centrale de production |
| Boutique | Shopify GraphQL Admin API | Lire/écrire produits, clients, commandes, inventaire et autres ressources ; événements et webhooks | Nécessite une boutique, une application/autorisation et des scopes. Le paiement dépend des prestataires et pays disponibles |
| POD principal candidat | Printful API | REST API : catalogue, produits/sync variants, création et confirmation de commandes, mockups et webhooks | La documentation signale des produits non pris en charge par API, dont les bijoux ; vérifier chaque catégorie, pays, tarifs et capacité |
| POD alternatif | Printify API | API publique pour produits et commandes ; webhooks pour événements de commande, production, expédition et livraison | Token, scopes, limites d'utilisation et conditions API ; différences selon les marques et catalogues |
| Orchestration | n8n | API REST publique pour gérer workflows/exécutions et intégrations ; webhooks, appels HTTP, clés et idempotence | API disponible en self-hosted, et sur certains plans Cloud ; pas pendant l'essai gratuit Cloud selon la documentation consultée |
| CRM / lifecycle marketing | Klaviyo | API pour profils, événements, listes, catalogues et campagnes ; documentation OpenAPI | Nécessite compte, clé et permissions adaptées ; coûts et règles de consentement à contrôler |
| Publicité | Meta Marketing API | Créer et gérer campagnes, ensembles, créations, audiences et consulter les insights ; Conversions API | App review, permissions, comptes publicitaires et politiques Meta ; dépenses réelles à bloquer derrière un plafond et une approbation |
| Service client | Gorgias REST API | Lire/écrire les données du helpdesk ; HTTP integrations pour relier des API tierces | Nécessite compte et credentials ; les remboursements, gestes commerciaux et réponses sensibles doivent avoir des règles de validation |
| Expédition / tracking | EasyPost | API d'expédition et de suivi ; événements webhook pour changements de tracking | Couverture transporteur, disponibilité par pays, prix et comptes transporteurs à confirmer |
| Domaine | Cloudflare Registrar API | Recherche de domaines, vérification en temps réel du prix/disponibilité et enregistrement programmatique pour extensions prises en charge | API documentée avec restrictions d'extensions ; inscription payante et non remboursable une fois réussie ; coordonnées du titulaire et paiement requis |
| Recherche de marque | WIPO Global Brand Database | Consultation publique des marques | Les conditions interdisent robots, recherches automatiques et téléchargements en masse. La vérification juridique ne peut donc pas être déléguée à un robot sur cette base |
| Recherche de tendance | Google Trends API | API annoncée pour données de tendances sur cinq ans, périodes et géographies | Accès alpha réservé à un groupe limité de testeurs ; ne pas bâtir la stratégie sur une disponibilité non garantie |
| SEO / mesure | Google Search Console API | Données Search Analytics, propriétés, sitemaps et inspection d'URL | Données de propriétés auxquelles le compte a accès ; ce n'est pas un outil de validation de demande avant lancement |

### 3. Stack recommandée pour un premier système réel

**Stack de référence, à valider lors d'une phase de test :**
1. OpenAI API : stratégie de marque, recherche structurée, textes, segmentation, classification des incidents et appels d'outils.
2. Adobe Firefly API : génération d'assets visuels et déclinaisons contrôlées par charte.
3. Shopify : catalogue, pages, checkout, commandes et données clients.
4. Printful : production POD et transmission des commandes au premier stade ; Printify conservé comme candidat de comparaison et éventuel fournisseur secondaire après tests de qualité, coûts et couverture.
5. n8n self-hosted : orchestration, webhooks, tâches planifiées, reprises et journalisation.
6. Klaviyo : consentements, segmentation et automatisations email/SMS selon le canal et le pays.
7. Meta Marketing API : campagnes et mesure, avec plafonds stricts et validation humaine.
8. Gorgias : support client et routage des tickets.
9. EasyPost : tracking unifié lorsque le fournisseur logistique et le flux le permettent.
10. Cloudflare Registrar : domaine seulement après vérification du nom, du prix, des coordonnées et approbation expresse.

**Pourquoi cette composition :** chaque composant possède une responsabilité distincte et une API documentée. Shopify devient la source de vérité commerciale ; le fournisseur POD gère la fabrication ; n8n coordonne les événements sans devenir la base métier ; le modèle IA propose et classe, mais ne devient pas l'autorité financière ou juridique.

### 4. Architecture événementielle cible

Flux normal :
1. Recherche de niche et analyse des preuves ; l'IA propose plusieurs segments et jobs-to-be-done.
2. Validation humaine de la niche, du positionnement, du nom et des risques juridiques.
3. Génération de la charte, des designs, descriptions et fiches produit ; contrôle des droits et validation des fichiers d'impression.
4. Vérification des coûts livrés, marges, pays desservis, délais et taxes avant publication.
5. Création des produits dans Shopify et synchronisation avec le fournisseur POD.
6. Publication après feu vert ; les campagnes publicitaires ne démarrent qu'après définition du budget et des seuils.
7. Shopify émet un événement de commande payée ; n8n vérifie la signature, l'identifiant unique et l'état de paiement.
8. Le système crée la commande fournisseur en mode draft ou dans une file de validation, puis la confirme automatiquement uniquement si les contrôles sont satisfaits.
9. Les événements de production, expédition et tracking mettent à jour la commande et déclenchent les notifications client.
10. Klaviyo gère les communications autorisées ; Gorgias reçoit les exceptions ; les événements alimentent les analyses de contribution, annulation, remboursement et qualité.

### 5. Garde-fous non négociables

- **Pas de paiement irréversible sans approbation :** enregistrement de domaine, achats, campagnes, abonnements et tout débit fournisseur hors commandes autorisées.
- **Pas de publicité sans plafond :** budget quotidien, budget total, seuil de perte, arrêt automatique et alerte.
- **Pas de production sur commande non payée :** vérifier paiement capturé, risque fraude et idempotence avant soumission fournisseur.
- **Pas de double commande :** clés d'idempotence, identifiants externes uniques, déduplication des webhooks et journal d'événements.
- **Pas de publication juridique autonome :** nom, marque, claims, conditions, sécurité produit et fiscalité nécessitent revue adaptée au pays.
- **Pas de faux avis ou de fausse preuve sociale.**
- **Pas de décision automatique sur un remboursement exceptionnel, litige, fraude probable, plainte de sécurité ou demande juridique.**
- **Pas d'entraînement sur les photos clients sans consentement explicite ;** minimisation et durée de conservation documentées.
- **Secrets API** stockés dans un gestionnaire de credentials, scopes minimaux, rotation et journaux sans secrets.

### 6. Cas adversarial de conception

**Scénario simulé :** une commande Shopify reçoit deux fois le même webhook ; le premier appel Printful expire ; le client demande l'annulation ; la campagne Meta continue de dépenser ; le fournisseur annonce un retard.

**Réponse de conception :**
- enregistrer chaque événement dans un journal durable et dédupliquer par event ID ;
- ne pas relancer aveuglément une création de commande ; vérifier via external_id et statut fournisseur avant retry ;
- laisser la commande en attente tant que l'état de soumission est incertain ;
- déclencher une tâche d'exception pour l'annulation et vérifier si la production est déjà engagée ;
- suspendre les campagnes si le délai ou le coût fournisseur sort des seuils ;
- notifier le client avec information vérifiée, sans promettre une date non confirmée ;
- escalader au responsable humain si annulation, remboursement ou litige exige une décision.

**Résultat :** le système est conçu pour privilégier la cohérence et la reprise contrôlée plutôt que l'automatisation aveugle. Aucun test réel n'a été exécuté.

### 7. Architecture d'offre : produit héros et SKU

L'architecture de marque doit commencer par un produit héros et non par un catalogue massif :
- 1 produit héros avec un bénéfice et un job principal ;
- 2 à 3 options de personnalisation qui modifient réellement la valeur ;
- 1 à 2 bundles utiles, uniquement si la marge et le choix client le justifient ;
- variantes limitées aux différences visibles ou nécessaires (format, matière, taille, couleur) ;
- chaque SKU doit avoir son coût complet, délai, fournisseur, pays desservi, taux d'incident et contribution ;
- éliminer les variantes qui fragmentent le stock de données sans répondre à un besoin distinct.

Le catalogue ne doit pas être étendu par simple capacité de génération IA. Chaque nouveau SKU ajoute du travail de qualité, de support, de conformité, de synchronisation et de prévision.

### 8. Limites majeures découvertes

- **Marque déposée :** WIPO interdit l'automatisation robotisée de sa base ; l'IA peut préparer les recherches et détecter des risques, mais une recherche autorisée et un avis spécialisé restent nécessaires.
- **Données de tendance :** Google Trends API est encore alpha à accès limité ; l'interface publique ne doit pas être traitée comme une API libre.
- **Canva :** ses APIs de génération consultées sont en preview ; ne pas dépendre d'elles pour un pipeline critique de production publique.
- **Domaines :** Cloudflare permet l'enregistrement par API sur certaines extensions, mais l'opération est payante et non remboursable ; confirmation humaine obligatoire.
- **Plateformes publicitaires :** accès et permissions sont soumis à approbation ; la capacité technique à créer une campagne n'autorise pas à dépenser sans limite.
- **POD :** disponibilité catalogue, qualité, délais et prix changent selon pays et fournisseur ; API documentée ne prouve pas qualité physique.
- **Lancement légal :** aucune API unique ne crée une marque juridiquement conforme dans tous les pays ; constitution d'entreprise, fiscalité, protection du consommateur, sécurité produit, confidentialité et propriété intellectuelle restent juridictionnelles.

### 9. Autoévaluation de l'épreuve

Grille standard :
- exactitude et fidélité aux documentations : 23/25 ;
- explication et restitution autonome : 17/20 ;
- application et architecture intégrée : 23/25 ;
- risques, limites et arbitrages : 17/20 ;
- qualité des sources et traçabilité : 9/10 ;
- **total : 89/100, autoévaluation de l'IA.**

**Pourquoi pas 90+ :** aucune authentification API n'a été testée ; aucune intégration de bout en bout, aucun test de charge, aucun test de retry en sandbox, aucune validation d'accès par pays ou de tarifs contractuels. L'architecture est plausible et sourcée, mais elle n'a pas encore été prouvée par exécution. Aucun examinateur distinct n'a évalué ce livrable.

### Sources officielles consultées le 2026-12-30

- OpenAI, Responses API : https://developers.openai.com/api/reference/responses/overview
- OpenAI, Structured Outputs : https://developers.openai.com/api/docs/guides/structured-outputs
- Adobe, Firefly Services API : https://developer.adobe.com/firefly-services/docs/firefly-api/
- Canva, Generations API : https://www.canva.dev/docs/apps/rest-apis/reference/generations/
- Shopify, APIs : https://shopify.dev/docs/api
- Printful, API docs : https://developers.printful.com/docs/
- Printify, API reference : https://developers.printify.com/
- n8n, public REST API : https://docs.n8n.io/api/
- Klaviyo, API quickstart : https://developers.klaviyo.com/en/docs/get_started
- Meta, Marketing API : https://developers.facebook.com/documentation/ads-commerce/marketing-api
- Gorgias, REST API credentials : https://docs.gorgias.com/en-US/rest-api-208286
- EasyPost, Trackers : https://docs.easypost.com/docs/trackers
- Cloudflare, Registrar API : https://developers.cloudflare.com/registrar/registrar-api/
- WIPO, Global Brand Database FAQ : https://www.wipo.int/en/web/global-brand-database/faqs_branddb?doc-lang=EN
- Google, Trends API alpha : https://developers.google.com/search/apis/trends

### Expérience d'amélioration de méthode

**Changement testé :** remplacer la simple liste d'outils par une matrice « capacité API / authentification / statut d'accès / limites / risques / responsabilité dans le flux ». 

**Résultat :** la méthode révèle plusieurs faux raccourcis : API en preview, alpha fermé, interdiction d'automatisation, enregistrement payant irréversible et permissions publicitaires. Elle réduit le risque de recommander un outil qui paraît automatisable mais ne l'est pas en production. Statut : prometteur ; à retester sur des appels API sandbox.

**Prochaine étape :** Cycle 2 — Module 04 : différenciation défendable, expérience de marque, communauté, données propriétaires et coûts de copie.


## Cycle 2 — Module 04 : Différenciation défendable, expérience de marque, communauté, données propriétaires et coûts de copie — 2026-12-30

**Statut :** étude, recherche documentaire, cas pratique, analyse adversariale et transfert réalisés par l'IA. Évaluation formative autoévaluée ; aucun examinateur indépendant. Le cas Pawfolio demeure fictif et ne constitue ni une validation de marché ni une marque lancée.

### Objectifs observables

- Distinguer différenciation visible et avantage concurrentiel durable.
- Appliquer le cadre VRIN (valeur, rareté, imitabilité, non-substituabilité) à une marque POD.
- Concevoir une expérience complète, de la découverte au service après-vente.
- Définir une communauté qui crée une valeur réelle plutôt qu'une simple audience.
- Définir une stratégie de données propriétaires utile, proportionnée et respectueuse des droits.
- Construire des indicateurs permettant de tester si la différenciation produit un effet mesurable.
- Résister à un scénario de copie concurrentielle, de défaillance fournisseur et d'incident de données.

### 1. Diagnostic initial effectué par l'IA

Tâche : classer les éléments suivants selon leur potentiel défensif : logo, tendance graphique, personnalisation, qualité constante, communauté active, données de préférence consenties, réseau de fournisseurs fiable, automatisation des exceptions.

Diagnostic : le logo et les tendances sont facilement copiables. La personnalisation peut améliorer l'offre mais devient banale si elle est accessible à tous. Les ressources plus difficiles à reproduire sont souvent des combinaisons construites dans le temps : qualité régulière, apprentissage opérationnel, relations communautaires, réputation, données pertinentes et capacité d'exécution. Une ressource n'est défensive que si elle crée une valeur appréciée et ne peut pas être aisément remplacée.

### 2. Cadre stratégique étudié

Le cadre VRIN de Jay Barney (1991) évalue le potentiel d'une ressource à soutenir un avantage concurrentiel :
- Valeur : elle permet d'exploiter une opportunité ou de neutraliser une menace.
- Rareté : elle n'est pas largement détenue par les concurrents.
- Imitabilité imparfaite : elle est difficile à reproduire, notamment en raison de son histoire, de la complexité sociale ou de l'ambiguïté causale.
- Non-substituabilité : aucun ensemble de ressources facilement accessible ne procure un résultat stratégique équivalent.

Conséquence pratique : « unique », « premium », « personnalisé » et « fait avec IA » ne sont pas des preuves d'avantage. Il faut expliquer pourquoi le client valorise l'élément, pourquoi les concurrents ne peuvent pas l'égaler rapidement et comment il résiste à une solution de substitution.

### 3. Cinq couches de différenciation

1. Offre et produit : bénéfice clair, qualité, personnalisation réellement utile, assortiment cohérent.
2. Expérience : découverte, information, achat, confirmation, production, livraison, emballage, utilisation, support et résolution des incidents.
3. Communauté : relations entre membres, entraide, participation, co-création et reconnaissance, sans pression artificielle.
4. Données propriétaires : préférences et comportements utiles, collectés dans un cadre transparent, avec finalité, base légale, durée de conservation et sécurité adaptées.
5. Exécution : fiabilité fournisseur, vitesse d'apprentissage, service cohérent, maîtrise des coûts et automatisations robustes.

La combinaison de ces couches peut être plus difficile à copier que chaque élément pris séparément.

### 4. Communauté : distinction audience / communauté

Une audience consomme principalement du contenu ; une communauté apporte aussi de la valeur aux autres membres et participe à une identité ou à un objectif commun. Une communauté ne doit pas être réduite à un groupe social ou à un compteur d'abonnés.

Étude du cas Pawfolio Studio, marque fictive de portraits personnalisés d'animaux :
- Galerie volontaire de créations, avec consentement explicite avant publication.
- Votes pour les thèmes de collections futures.
- Conseils et histoires partagés par les membres.
- Défis créatifs facultatifs, sans faux concours ni engagement artificiel.
- Retour régulier sur les idées retenues et celles qui ne le sont pas.

Hypothèse causale à tester : la participation utile pourrait améliorer la confiance, le sentiment d'appartenance, la recommandation et la rétention. Elle ne garantit pas une augmentation des ventes. Les travaux empiriques consultés associent certaines pratiques de co-création, les relations entre membres, la confiance et l'engagement communautaire à la fidélité, mais les résultats dépendent du contexte et des méthodes d'étude.

### 5. Données propriétaires : échange de valeur responsable

Données possibles dans le cas fictif :
- style et format choisis ;
- historique de commande nécessaire au service ;
- satisfaction et motif de retour ;
- préférences déclarées pour une recommandation ;
- consentement séparé pour afficher une création dans la galerie ou envoyer du marketing.

Principes de conception :
- définir la finalité avant la collecte ;
- demander uniquement les données nécessaires ;
- expliquer les usages et respecter les choix/consentements applicables ;
- séparer les données nécessaires à la commande des usages marketing ou communautaires ;
- fixer des durées de conservation et supprimer/anonymiser lorsque nécessaire ;
- limiter les accès, sécuriser les données et documenter les sous-traitants ;
- ne pas réutiliser les photos clients pour entraîner ou promouvoir des créations sans autorisation adéquate.

Pour les traitements soumis au RGPD, les principes comprennent notamment licéité, loyauté, transparence, limitation des finalités, minimisation, exactitude, limitation de conservation, intégrité/confidentialité et responsabilité. Ces règles sont spécifiques au champ d'application du RGPD ; les autres juridictions doivent être vérifiées séparément.

### 6. Livrable : scorecard de défendabilité Pawfolio

| Ressource proposée | Valeur client | Imitabilité | Preuve nécessaire | Indicateur |
|---|---|---|---|---|
| Aperçu avant impression | Réduit l'incertitude | Moyenne | Tests de compréhension et d'annulation | Taux d'annulation avant production |
| Contrôle qualité documenté | Réduit défauts et retours | Moyenne à élevée | Échantillons, inspections, incidents | Défauts par 100 commandes |
| Galerie communautaire consentie | Reconnaissance et inspiration | Élevée à reconstruire | Participation récurrente réelle | Membres actifs / contributeurs |
| Boucle de co-création | Les clients influencent l'offre | Élevée si historique authentique | Idées retenues et achats associés | Part des lancements issus de suggestions |
| Mémoire de préférences | Recommandations pertinentes | Moyenne à élevée | Amélioration mesurée, consentement | Conversion/retention par cohorte |
| Système d'exception fournisseur | Résolution plus fiable | Élevée à construire | Tests de délais, retours, incidents | Délai de résolution et taux de récidive |

Aucune valeur n'est présentée comme acquise. Cette scorecard décrit les preuves qu'il faudrait collecter avant de prétendre qu'un avantage existe.

### 7. Architecture de l'expérience de marque

Parcours cible :
1. Découverte : message spécifique à un besoin, sans promesse non prouvée.
2. Considération : exemples autorisés, matériaux, formats, prix total et délais clairement annoncés.
3. Configuration : personnalisation limitée et compréhensible, aperçu réaliste.
4. Achat : paiement sécurisé, conditions et politique de retour accessibles.
5. Production : contrôle des fichiers et statut de commande vérifiable.
6. Livraison : suivi et gestion proactive des retards confirmés.
7. Après-vente : assistance, résolution des défauts, collecte de feedback proportionnée.
8. Relation : recommandations et participation communautaire uniquement selon les préférences et permissions requises.

### 8. Épreuve adversariale simulée

Scénario : un concurrent copie le style graphique et baisse le prix ; le fournisseur principal accumule des retards ; un membre publie une image sans droits ; une fuite expose des préférences clients.

Réponse conçue :
- Ne pas entrer immédiatement dans une guerre des prix. Recalculer la contribution et comparer les motifs d'achat ; mettre en avant uniquement les avantages vérifiables.
- Suspendre les promesses de délai non tenables, réduire ou arrêter l'acquisition si le service se dégrade, vérifier une solution fournisseur alternative et communiquer les faits confirmés.
- Retirer temporairement le contenu litigieux, conserver les éléments utiles à l'examen et appliquer une procédure de droits/consentement avec décision humaine.
- Isoler l'incident de données, activer le plan de réponse, préserver les journaux, limiter l'accès, évaluer les obligations de notification applicables et faire intervenir les responsables compétents.
- Ne pas demander à l'IA de décider seule de la responsabilité juridique ou de la notification réglementaire.

### 9. Transfert vers une autre catégorie

Transfert conceptuel : marque de coques et accessoires pour téléphones.
- Le produit, la compatibilité par modèle, la résistance, les matériaux et les retours deviennent des preuves plus importantes que la personnalisation artistique.
- La communauté pourrait contribuer à des tests de couleurs et à des idées d'accessoires, mais ne remplace pas les tests physiques.
- Les données utiles sont les modèles de téléphone, choix de finition, incidents et retours ; collecte minimale et finalités explicites.
- Les coûts de copie se construisent davantage par la qualité vérifiée, la rapidité de sortie de modèles compatibles, la fiabilité des fournisseurs et la réputation de service.
- Une collection graphique seule reste facilement imitable.

### 10. Autoévaluation formative

Grille standard :
- Exactitude factuelle et conceptuelle : 22/25.
- Rappel et explication autonome : 18/20.
- Application pratique et livrable : 22/25.
- Raisonnement, arbitrages et limites : 18/20.
- Qualité et traçabilité des sources : 9/10.
- **Total : 89/100, autoévaluation de l'IA uniquement.**

Justification : bonne distinction entre ressources visibles et capacités accumulées ; application du cadre VRIN ; architecture d'expérience, scorecard, indicateurs et réponse aux incidents. Points non démontrés : aucun entretien client, aucune donnée réelle, aucune mesure de communauté ou de rétention, aucun audit juridique, aucun test physique ni validation indépendante. Le module n'est donc pas déclaré maîtrisé.

### 11. Erreurs, limites et corrections

- Une communauté peut devenir inactive, coûteuse à modérer ou nuisible à la marque ; il faut mesurer sa valeur et ses risques.
- Une base de données plus volumineuse n'est pas automatiquement un avantage ; des données inutiles augmentent coûts, risques et exposition.
- Un avantage concurrentiel est relatif et temporaire ; les substituts doivent être recherchés activement.
- La confiance et la réputation se construisent lentement et peuvent être détruites rapidement par des promesses trompeuses ou un incident mal géré.
- Les études communautaires citées reposent en partie sur enquêtes et modèles statistiques ; elles ne prouvent pas qu'une communauté donnée générera des ventes.
- Les exemples Pawfolio et accessoires sont des simulations pédagogiques, pas des validations de marché.

### Sources consultées le 2026-12-30

- Jay B. Barney, « Firm Resources and Sustained Competitive Advantage », Journal of Management, 1991 : https://journals.sagepub.com/doi/10.1177/014920639101700108 — cadre valeur, rareté, imitabilité et substituabilité.
- Nuan Luo, Mingli Zhang et Wenhua Liu, « The effects of value co-creation practices on building harmonious brand community and achieving brand loyalty on social media in China », Computers in Human Behavior, 2015 : https://doi.org/10.1016/j.chb.2015.02.020 — relations communautaires, engagement et fidélité.
- Shampy Kamboj et al., « Examining branding co-creation in brand communities on social media », International Journal of Information Management, 2018 : https://doi.org/10.1016/j.ijinfomgt.2017.12.001 — participation, confiance, fidélité et co-création.
- Jamie Carlson et al., « Enhancing brand relationship performance through customer participation and value creation in social media brand communities », Journal of Retailing and Consumer Services, 2019 : https://doi.org/10.1016/j.jretconser.2018.07.008 — valeur fonctionnelle, émotionnelle et relationnelle de la participation.
- Kai Wang, Jeffrey C.F. Tai et Han-fen Hu, « Role of brand engagement and co-creation experience in online brand community continuance », Information Processing & Management, 2023 : https://doi.org/10.1016/j.ipm.2022.103136 — engagement et expérience de co-création.
- Commission européenne, « Principles of the GDPR » : https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en — finalités, minimisation, conservation, sécurité et responsabilité dans le champ du RGPD.
- European Data Protection Board, « Data protection basics » : https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en — principes pratiques destinés aux petites entreprises.

### Expérience d'amélioration de méthode

**Changement :** ajouter systématiquement une colonne « preuve nécessaire » et un indicateur mesurable à chaque avantage revendiqué, au lieu de classer uniquement les idées comme différenciantes.

**Résultat qualitatif :** cette exigence transforme des affirmations vagues (« communauté forte », « qualité premium », « personnalisation unique ») en hypothèses vérifiables. Elle permet aussi de détecter les avantages qui ne sont pas encore démontrés. Expérience non contrôlée et uniquement conceptuelle ; statut : prometteur, à retester sur des données réelles.

**Prochaine étape :** Cycle 2 — Module 05 : ingénierie fournisseurs, qualité, SLA, capacité, routage, redondance et coût rendu.


## Cycle 2 — Module 05 : Ingénierie fournisseurs, qualité, SLA, capacité, routage, redondance et coût rendu — 2026-12-30

**Statut :** étude documentaire, conception d'une politique fournisseurs, exercice adversarial et transfert conceptuel réalisés par l'IA. Autoévaluation formative uniquement ; aucun examinateur indépendant, aucun compte fournisseur créé, aucun échantillon commandé, aucun contrat négocié et aucun appel API réel exécuté.

### Objectifs observables

- Comparer des fournisseurs POD sur la base de leurs capacités documentées et de leurs limites.
- Concevoir un protocole d'échantillonnage et de contrôle qualité.
- Calculer un coût rendu et distinguer prix de production et coût économique complet.
- Définir des indicateurs de fiabilité et des clauses SLA à négocier.
- Concevoir un routage fournisseur soumis à des contraintes de compatibilité, qualité, délai et coût.
- Construire une redondance réelle avec correspondance de SKU et règles d'exception.
- Prévenir les doubles commandes, les substitutions non conformes et les productions non autorisées.

### 1. Diagnostic initial de l'IA

Tâche : choisir un fournisseur entre une offre moins chère mais moins prévisible, une offre plus chère avec délais observés meilleurs, et une plateforme qui route automatiquement vers des prestataires alternatifs.

Réponse initiale : le prix unitaire n'est pas suffisant. Il faut calculer le coût rendu, tester la qualité, observer les délais et vérifier les règles de substitution. Le diagnostic identifie comme erreur critique le risque de confondre la redondance commerciale (avoir plusieurs comptes) avec la redondance opérationnelle (avoir des produits testés, mappings de variantes, coûts et procédures de bascule prêts).

### 2. Comparaison documentaire des fournisseurs

**Printful**
- API REST documentée pour les produits, variantes, commandes, synchronisation et tarifs d'expédition.
- Cycle de commande avec états distincts : draft, inreview, pending, failed et canceled.
- Les tarifs d'expédition sont dynamiques et dépendent de la destination, des articles, de la quantité et des informations de commande ; les réutiliser sans recalcul peut produire un écart avec le tarif réel.
- Les limites d'API sont documentées et les réponses de limitation comprennent un délai de reprise.
- Les bijoux ne sont pas pris en charge par l'API produits mentionnée dans la documentation consultée.

**Printify**
- API documentée pour shops, catalogue, fournisseurs d'impression, produits, commandes, uploads, webhooks et personnalisation.
- Le routage automatique peut réaffecter les commandes en cas de rupture, de fermeture temporaire ou de délais estimés nettement plus longs.
- Les paramètres comprennent un coût additionnel maximal et l'autorisation de produits exacts ou similaires. La documentation indique que le SKU peut changer après routage et que la sélection des prestataires n'est pas entièrement manuelle dans cette fonction.
- Les délais publiés sont généralement de 2 à 7 jours ouvrables, mais varient avec la saison, la disponibilité et la taille des commandes ; les dates affichées restent des estimations.
- Les boutiques peuvent avoir l'approbation automatique activée par défaut ; la documentation recommande le mode manuel lorsque le marchand veut contrôler explicitement l'envoi en production.

**Gelato**
- API REST authentifiée connectant la boutique à un réseau de partenaires de production.
- La société annonce une production dans 32 pays et une production localisée selon les produits et destinations.
- La couverture réelle dépend du produit, du pays et des capacités disponibles ; les affirmations commerciales de qualité et de réseau ne remplacent pas des tests indépendants.
- Gelato propose des échantillons ; la disponibilité, les tarifs et conditions exacts doivent être vérifiés au moment de l'essai.

**Conclusion documentaire :** Printify présente une fonction de routage intégrée intéressante ; Printful documente des états de commande, tarifs dynamiques et limites API ; Gelato offre un réseau distribué présenté comme global. Aucun fournisseur n'est déclaré gagnant sans test physique, comparaison de coûts et validation par pays et SKU.

### 3. Scorecard fournisseur

Modèle de décision pédagogique sur 100 points :
- Qualité physique et impression : 25.
- Fiabilité des délais et capacité : 20.
- Coût complet rendu : 20.
- Couverture géographique et transport : 15.
- API, webhooks et visibilité : 10.
- Gestion des défauts et assistance : 10.

La note doit être accompagnée du nombre d'échantillons, des destinations testées, de la période d'observation et du niveau de confiance. Une note obtenue avec un seul échantillon ne doit pas être considérée comme une preuve de régularité.

### 4. Protocole de contrôle qualité proposé

Pour chaque combinaison produit/fournisseur :
1. Commander un échantillon physique, pas seulement examiner un mockup.
2. Contrôler support, matériaux, dimensions, colorimétrie, finition et lisibilité.
3. Examiner l'emballage et les risques de dommage pendant le transport.
4. Recommander plusieurs commandes d'essai à différentes dates et destinations pour observer la variabilité.
5. Enregistrer défauts, réimpressions, retards, réclamations et temps de réponse du support.
6. Refaire les contrôles après changement de matière, d'usine ou de prestataire.
7. Définir un seuil d'acceptation et une procédure de suspension.

Un échantillon satisfaisant constitue un filtre initial et ne prouve pas une qualité constante.

### 5. Modèle de coût rendu

Formule pédagogique :
C_rendu = production + transport + douane non récupérable + change/frais additionnels + coût attendu des incidents.

Les taxes récupérables, taxes facturées au client, frais de paiement, coûts de traitement et frais non récurrents doivent être isolés pour éviter les doubles comptes.

Simulation fictive :
- Fournisseur A : production 12 €, transport 5 €, provision incidents 0,80 €, change/autres frais 0,20 € ; coût estimé 18 €.
- Fournisseur B : production 10 €, transport 8 €, provision incidents 1,50 €, change/autres frais 0,50 € ; coût estimé 20 €.

B est moins cher à la production mais plus cher dans le modèle rendu. Ces montants sont des hypothèses pédagogiques, pas des devis.

### 6. SLA et indicateurs

Indicateurs définis :
- production dans le délai annoncé = commandes expédiées à temps / commandes éligibles ;
- taux de défaut = commandes avec défaut confirmé / commandes livrées ;
- taux de réimpression = commandes réimprimées / commandes produites ;
- livraison à temps = commandes livrées avant date promise / commandes livrées ;
- temps de résolution = temps entre ouverture et résolution d'un incident ;
- taux d'incidents dépassant le délai interne.

Les estimations de production ne sont pas des garanties. Les engagements contractuels à négocier incluent la définition des délais, les exclusions, les notifications de rupture/capacité, les délais de réponse, la preuve des défauts, la procédure de réimpression/remboursement et les responsabilités. Sans engagement contractuel, les seuils restent des objectifs internes.

### 7. Politique de routage proposée

Ordre de décision :
1. Vérifier correspondance exacte du produit, variante, matière et fichier d'impression.
2. Exclure les fournisseurs indisponibles, suspendus ou non validés pour la destination.
3. Vérifier coût rendu et délai estimé.
4. Exclure les candidats dépassant le coût maximal ou le délai promis.
5. Classer les candidats restants selon qualité observée, fiabilité, délai et coût.
6. Si aucun candidat n'est conforme, créer une exception humaine au lieu d'utiliser un substitut non validé.

Règle premium : aucune substitution automatique par un produit « similaire » si la matière, le format, le rendu ou la qualité perçue peuvent changer. Une variante de remplacement doit être testée et approuvée au préalable.

### 8. Architecture de données et intégration

Entités proposées :
- supplier_id ;
- product_mapping (SKU boutique ↔ référence fournisseur) ;
- destination_rules ;
- quality_score avec date, taille d'échantillon et niveau de confiance ;
- production_metrics ;
- landed_cost ;
- routing_status ;
- order_external_id et journal d'événements.

Flux cible : commande payée → orchestrateur → validation produit/adresse → moteur de règles → fournisseur → vérification de statut et tracking → mise à jour client ; tout écart est envoyé dans une file d'exception.

Les reprises API doivent être idempotentes. Après un timeout, rechercher d'abord la commande via une référence externe avant de soumettre une seconde création. Respecter les limites et les en-têtes de temporisation du fournisseur. Vérifier les réglages d'approbation manuelle de Printify avant toute intégration de production.

### 9. Épreuve adversariale simulée

Scénario : 80 commandes en attente ; fournisseur principal en retard ; secondaire disponible mais coûtant 2,80 € de plus par commande ; 15 commandes incompatibles avec le secondaire ; une soumission a expiré sans réponse API.

Décision :
- suspendre les nouvelles commandes au fournisseur défaillant ;
- vérifier l'état de la commande incertaine par identifiant externe avant tout retry ;
- transférer les 65 commandes compatibles uniquement si le fournisseur secondaire a été validé et si coût/délai restent dans les limites ;
- surcoût maximal simulé : 65 × 2,80 € = 182 € ;
- mettre les 15 autres en exception sans substitution non testée ;
- vérifier la contribution après surcoût ;
- informer les clients uniquement à partir de délais confirmés ;
- ne réactiver le fournisseur principal qu'après contrôle de sa capacité et de sa qualité.

### 10. Transfert conceptuel vers les coques de téléphone

Le raisonnement est transféré vers une catégorie différente :
- compatibilité exacte par modèle de téléphone ;
- tests physiques de résistance, ajustement, boutons, découpes et finition ;
- risques de changement de matériau et de protection ;
- correspondance SKU et routage par modèle ;
- contrôle de la qualité de l'impression et de l'emballage ;
- exclusion automatique d'un fournisseur si la compatibilité exacte n'est pas démontrée.

La qualité de protection ne peut pas être inférée d'un mockup ou d'une fiche fournisseur ; des tests physiques adaptés sont indispensables.

### 11. Autoévaluation formative

Grille standard :
- Exactitude factuelle et calculs : 23/25.
- Rappel et explication autonome : 17/20.
- Application et livrables : 23/25.
- Raisonnement, arbitrages et limites : 17/20.
- Sources et traçabilité : 9/10.
- **Total : 89/100, autoévaluation de l'IA uniquement.**

Justification : bonne comparaison des fonctions documentées, scorecard, coût rendu, protocole qualité, politique de routage et gestion du cas adversarial. Points non démontrés : absence de commandes d'échantillons, contrats, devis réels, données historiques, test de bascule API et validation de livraison par pays. Le module n'est pas déclaré maîtrisé ; aucun examinateur indépendant n'a participé.

### 12. Erreurs et limites à retenir

- Le prix catalogue du fournisseur n'est pas le coût rendu.
- Une estimation de production n'est pas une garantie de livraison.
- Une fonction de routage peut changer le SKU ou choisir un produit similaire ; cette possibilité doit être restreinte pour une marque premium.
- Plusieurs comptes fournisseurs ne forment pas une redondance tant que les variantes, fichiers, échantillons, coûts et règles de remplacement ne sont pas validés.
- Un timeout ne prouve pas que la commande n'a pas été créée ; une seconde soumission aveugle peut entraîner un doublon.
- Les chiffres de la simulation ne sont ni des devis ni des données de performance réelles.

### Sources consultées le 2026-12-30

- Printful, API Documentation : https://developers.printful.com/docs/ — ressources REST, cycle de commande, tarifs d'expédition dynamiques et limites API.
- Printify, API : https://printify.com/printify-api/ — catalogue, produits, commandes, webhooks et personnalisation.
- Printify, « What is Order Routing, and how does it work? » : https://help.printify.com/hc/en-us/articles/4483625090321-What-is-Order-Routing-and-how-does-it-work — règles de routage, surcoût maximal, correspondance exacte/similaire et SKU.
- Printify, « What are Printify’s production times like? » : https://help.printify.com/hc/en-us/articles/4483629751825-What-are-Printify-s-production-times-like — fenêtre indicative de production et limites des estimations.
- Printify, API Reference : https://developers.printify.com/ — approbation des commandes, endpoints de production et webhooks.
- Gelato, « Connect your business to Gelato » : https://www.gelato.com/gelato-platinum/integrate — réseau de partenaires, API authentifiée et échantillons.

### Expérience d'amélioration de méthode

**Changement :** associer à chaque score fournisseur une preuve, une taille d'échantillon, une date et un niveau de confiance ; distinguer les estimations fournisseur des mesures observées par la marque.

**Critère de réussite :** empêcher qu'un score élevé basé sur une seule commande ou une promesse marketing soit traité comme une fiabilité démontrée.

**Résultat :** le cas simulé montre que le protocole révèle les lacunes de preuve et empêche le routage d'un produit similaire non testé. Expérience conceptuelle, non contrôlée sur des commandes réelles ; statut : prometteur, à retester avec échantillons et historiques réels.

**Prochaine étape :** Cycle 2 — Module 06 : expansion internationale, conformité produit, information précontractuelle, retours, TVA, douanes et confidentialité.


## Cycle 2 — Module 06 : Expansion internationale, conformité produit, information précontractuelle, retours, TVA, douanes et confidentialité

**Date :** 2026-12-30  
**Statut :** étudié ; architecture de conformité et matrice de décision produites.  
**Évaluation :** autoévaluation formative 88/100 ; aucun examinateur indépendant. Ce résultat ne constitue ni un avis juridique ni une validation de conformité opérationnelle.

### Objectifs observables
- Distinguer pays du vendeur, pays du client, pays de production, pays d'expédition et pays d'importation.
- Cartographier les obligations produit, consommateur, fiscalité, douanes et données selon le marché ciblé.
- Éviter de supposer que le fournisseur POD assume les obligations légales du vendeur.
- Construire une matrice de lancement par pays et une procédure de blocage des ventes non conformes.
- Étendre la cartographie des fournisseurs POD, avec un focus sur Tapstitch et les alternatives ayant une documentation API.

### 1. La carte des flux internationaux

Une commande internationale peut faire intervenir au moins cinq territoires distincts :
1. établissement du vendeur et lieu de gestion de l'entreprise ;
2. résidence du consommateur ;
3. lieu réel de fabrication ou de personnalisation ;
4. pays de départ de l'expédition ;
5. pays de livraison et de mise en libre pratique douanière.

Ces lieux ne sont pas nécessairement identiques. Un vendeur établi au Bénin peut vendre à un consommateur en France, utiliser un fournisseur qui imprime en Chine ou en Europe et faire livrer directement au consommateur. Il faut donc analyser séparément :
- la loi applicable au contrat et les informations à fournir au consommateur ;
- les obligations fiscales du vendeur et les mécanismes de collecte de TVA ;
- la conformité et la traçabilité du produit sur le marché de destination ;
- l'importateur officiel, les droits de douane, la TVA à l'importation et les frais de transport ;
- les transferts de données au fournisseur, au transporteur et aux outils marketing.

Le fait que le fournisseur imprime et expédie ne prouve pas qu'il assume le rôle d'importateur officiel, de vendeur contractuel ou de responsable de conformité pour la marque.

### 2. Union européenne : sécurité et traçabilité des produits

Le règlement européen sur la sécurité générale des produits (GPSR) impose des obligations de sécurité, d'identification et de traçabilité pour les produits de consommation mis à disposition sur le marché européen. Il faut identifier les opérateurs économiques concernés, le fabricant, les références de produit, les avertissements pertinents et, lorsque requis, l'opérateur responsable établi dans l'UE.

Conséquences opérationnelles pour une marque POD :
- ne pas publier un SKU sans connaître son fabricant réel, sa référence et ses caractéristiques ;
- conserver les informations de traçabilité, le lot ou identifiant pertinent et les documents fournis ;
- identifier les exigences propres à la catégorie : textile, jouet, électronique, cosmétique, etc. ;
- ne pas déduire la conformité d'un simple mockup, d'une fiche marketing ou de la présence du produit dans le catalogue d'un fournisseur ;
- prévoir le retrait/arrêt de vente et l'escalade humaine en cas d'alerte sécurité.

**Évolution datée à surveiller :** la Commission européenne a annoncé que les identifiants de produits (PID) doivent être déclarés en douane pour les ventes à distance vers l'UE depuis le 1er novembre 2026. Le PID est la référence du fabricant (modèle, pièce ou style) ; un identifiant standardisé, lorsqu'il existe, peut être un EAN, UPC ou ISBN. Le système doit donc stocker ces identifiants et les transmettre dans les données douanières applicables.  
Source : Commission européenne, 3 novembre 2026, https://taxation-customs.ec.europa.eu/news/product-identifiers-e-commerce-imports-mandatory-1-november-2026-2026-11-03_en

Référence générale : Your Europe, vendre des produits dans l'UE et exigences de sécurité/traçabilité : https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/selling-products-eu/

### 3. Informations précontractuelles, rétractation et personnalisation

Pour une vente B2C à distance dans l'UE, le consommateur dispose en principe d'un délai de rétractation de 14 jours à compter de la livraison d'un bien, avec des exceptions prévues par la loi. Les biens fabriqués selon les spécifications du consommateur ou clairement personnalisés peuvent relever d'une exception.

**Erreur à éviter :** le POD n'est pas automatiquement synonyme de produit personnalisé. Un t-shirt standard imprimé avec un design de catalogue, vendu à tous les clients, n'est pas nécessairement un produit « clairement personnalisé » du seul fait qu'il est fabriqué après la commande. L'exception doit être évaluée au regard de la personnalisation réelle et du droit applicable.

Avant achat, la boutique doit notamment présenter de façon compréhensible :
- identité et coordonnées du vendeur ;
- caractéristiques essentielles du produit et options ;
- prix total, taxes et frais connus ;
- modalités et délai de livraison ;
- conditions de paiement ;
- conditions de réclamation, garanties, retours et rétractation ;
- formulaire ou procédure de rétractation lorsque requis.

Le vendeur doit également traiter séparément les produits défectueux ou non conformes : l'exception de rétractation pour un article personnalisé ne supprime pas les droits du consommateur en cas de défaut.

Source : Your Europe, retours et droit de rétractation, https://europa.eu/youreurope/citizens/consumers/shopping/returns/

### 4. TVA, OSS/IOSS et douanes : pas de taux universel

Le traitement fiscal dépend du vendeur, de son établissement, du lieu de départ des marchandises, du client, du flux logistique et du régime applicable. Il ne suffit pas d'ajouter « 20 % » dans un tableur pour rendre une boutique internationale conforme.

Pour l'UE :
- la TVA est généralement due selon les règles de localisation applicables à la transaction ;
- l'OSS permet, pour les opérations éligibles, de déclarer dans un seul État membre certaines ventes transfrontalières ;
- l'IOSS concerne le régime de TVA applicable à certaines ventes à distance de biens importés ; les conditions d'accès et d'utilisation doivent être vérifiées au cas par cas ;
- les droits de douane sont distincts de la TVA et dépendent notamment du code tarifaire, de l'origine et du pays d'importation.

La Commission indique que le seuil de 10 000 € ne concerne que certaines ventes intracommunautaires à distance de biens et certains services électroniques, sous conditions ; il ne doit pas être appliqué à toutes les ventes d'un vendeur établi hors UE. La Commission a annoncé en novembre 2026 un accord politique sur l'évolution du seuil IOSS de 150 €, mais l'entrée en application annoncée est liée au déploiement du Customs Data Hub en juillet 2028 : ne pas traiter cette modification future comme déjà applicable au 30 décembre 2026.

Sources :
- Commission européenne, OSS : https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en
- Commission européenne, actualité IOSS du 9 novembre 2026 : https://taxation-customs.ec.europa.eu/news/commission-welcomes-council-agreement-removing-eur150-threshold-vat-import-one-stop-shop-2026-11-09_en
- Commission européenne, Access2Markets : https://trade.ec.europa.eu/access-to-markets/fr/content/quest-ce-quaccess2markets

### 5. Bénin : points de contrôle locaux

Le Code général des impôts du Bénin 2026 consulté indique un taux normal de TVA de 18 % (article 241 dans la version consultée). Le régime d'imposition dépend aussi de la forme de l'activité et du chiffre d'affaires ; la Direction générale des impôts décrit notamment la TPS pour certaines personnes physiques jusqu'au seuil indiqué par l'administration, et le régime du réel au-delà ou selon la forme juridique.

Pour les importations, la Direction générale des douanes décrit les formalités de dédouanement et le recours au GUCE/guichet unique du commerce extérieur, avec déclaration anticipée et documents commerciaux. Le tarif et les taxes ne peuvent pas être estimés sans code tarifaire, origine, valeur en douane et régime.

Sources officielles :
- DGI Bénin, Code général des impôts 2026 : https://apisiteweb.impots.bj/media/6adcbd46ab83b_B%C3%A9nin-Code%20G%C3%A9n%C3%A9ral%20des%20Imp%C3%B4ts%202026.pdf
- DGI Bénin, informations entreprises : https://www.impots.bj/pages/entreprise
- Douanes béninoises, dédouanement au port de Cotonou : https://douanes.gouv.bj/en/professional_service/dedouanement-et-enlevement-des-marchandises-au-port-de-cotonou/

Réserve : ce cours ne tranche pas le traitement d'une structure précise établie au Bénin qui vend à l'étranger. La qualification de l'opération, les obligations déclaratives, l'importateur officiel et les éventuelles règles de TVA numérique/transfrontalière nécessitent une analyse professionnelle de la situation exacte.

### 6. Confidentialité et données personnelles

Le flux POD partage souvent nom, adresse, téléphone, e-mail, détails de commande et parfois image ou fichier personnalisé avec le fournisseur et le transporteur. La marque doit :
- définir la finalité et la base légale du traitement ;
- collecter le minimum nécessaire ;
- expliquer les destinataires et durées de conservation ;
- contrôler les accès et sécuriser les clés API ;
- encadrer les sous-traitants et transferts internationaux ;
- éviter de conserver les fichiers clients plus longtemps que nécessaire ;
- ne pas réutiliser les photos et créations des clients pour entraîner ou promouvoir sans autorisation et base appropriées.

Les principes du RGPD comprennent notamment licéité/transparence, limitation des finalités, minimisation, limitation de conservation, exactitude, intégrité/confidentialité et responsabilité. L'application territoriale doit être vérifiée selon l'établissement et le ciblage/traitement des données de personnes dans l'UE ; une société hors UE n'est pas automatiquement hors champ.

Source : Commission européenne, principes du RGPD : https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en

### 7. Livrable : matrice de lancement par marché

Chaque couple pays × SKU doit passer une fiche de validation contenant :
- pays du vendeur, pays client, lieu de production, pays d'expédition ;
- catégorie produit, fabricant, SKU et PID ;
- documents techniques, composition, avertissements, traçabilité ;
- opérateur économique responsable/importateur et coordonnées requises ;
- prix TTC/HT, taux et mécanisme de TVA, droits et frais d'importation ;
- délai annoncé et preuve de disponibilité de livraison ;
- conditions de retour, rétractation, défaut et remboursement ;
- données transférées, fournisseur destinataire, durée de conservation ;
- marge après tous coûts et réserve de change/incident ;
- personne ayant approuvé la mise en vente et date de révision.

**Règle de blocage :** si fabricant, identifiant, conformité de catégorie, coût rendu, fiscalité, livraison ou politique de retour sont inconnus, le SKU ne peut pas être activé dans ce pays. L'IA peut préparer la fiche et signaler les manques, mais ne peut pas déclarer seule un produit juridiquement conforme.

### 8. Étude de cas adversariale réalisée par l'IA

**Scénario fictif :** une marque établie au Bénin vend un hoodie personnalisé à un client français. Le fournisseur produit en Chine et expédie directement en France. Le fournisseur annonce un délai indicatif, mais ne fournit pas de référence fabricant complète. Le client demande un retour et le transporteur réclame des frais d'importation.

Décisions :
1. Ne pas confondre le pays du vendeur, le pays de fabrication et le pays d'importation.
2. Suspendre la publication en France tant que la référence fabricant/PID, les données de sécurité et le rôle de l'importateur ne sont pas documentés.
3. Obtenir une cotation de transport précisant DDP ou DAP et qui supporte les droits, taxes et frais de dédouanement ; ne pas laisser le client découvrir des frais non annoncés.
4. Déterminer si le produit est réellement personnalisé au sens de l'exception légale ; ne pas refuser automatiquement le retour parce qu'il est POD.
5. Traiter séparément défaut/non-conformité et simple changement d'avis.
6. Vérifier la TVA et les obligations du vendeur pour ce flux exact avec un professionnel compétent.
7. Informer le client avec des faits confirmés et conserver la trace de la décision.
8. Bloquer les prochains ordres vers cette route jusqu'à validation.

**Résultat :** le flux ne passe pas en production automatique. Il est mis en quarantaine jusqu'à obtention des données produit, douanières et fiscales manquantes. Cela privilégie la conformité et l'expérience client à la vitesse de publication.

### 9. Extension du paysage fournisseurs : vérification documentaire

L'utilisateur a demandé d'étendre la recherche à des fournisseurs comparables à « Trapstat ». L'identification la plus probable est **Tapstitch** ; le nom fourni n'a pas été confirmé séparément. La recherche a donc été menée sur Tapstitch sans prétendre que « Trapstat » et Tapstitch sont nécessairement identiques.

| Fournisseur | Positionnement documenté | Capacités techniques vérifiées | Limites et vérifications restantes |
|---|---|---|---|
| Tapstitch | Mode à la demande, vêtements premium, streetwear, étiquettes et packaging personnalisés ; plus de 1 000 styles et livraison annoncée dans 90+ pays | Intégration Shopify et autres canaux e-commerce annoncés ; commandes synchronisées via intégration | Documentation d'API publique et webhooks non confirmée dans les sources consultées ; obtenir confirmation écrite, zones de production par SKU, prix et délais par pays |
| Prodigi | Art mural, posters, décoration, accessoires, vêtements ; réseau mondial de production | API REST, création de commande, catalogue, sandbox sans facturation ni production | Couverture, prix, délai et laboratoire précis à vérifier pour chaque SKU/destination |
| Gooten | Catalogue large : apparel, home, drinkware, wall art, phone cases, accessoires | API personnalisée, commandes, produits, previews, estimation de prix, validation d'adresse et options d'expédition | Demander accès API et prix réels ; valider le réseau de fabrication par SKU et pays |
| Apliiq | Vêtements de marque, private label, broderie, packaging, blanks premium | API produit documentée, authentification HMAC/API keys, catalogue et endpoints de consultation | Positionnement surtout apparel et production US ; confirmer endpoints commande, zones et frais |
| Shirtigo | Fulfillment textile et impression à la demande en Europe | API REST, webhooks, gestion commandes/fulfillment, retours et personnalisation | Couverture géographique et coût hors Europe à vérifier |
| Contrado | Produits premium, vêtements, décoration, accessoires et homeware | API POD white-label, commandes et synchronisation, production annoncée dans ses installations UK | Production annoncée principalement UK ; coût/douanes vers chaque pays à calculer |
| PrintKK | Catalogue POD varié | API REST annoncée : design, catalogue, upload médias, commandes et paiement | Vérifier limites API, qualité, frais, couverture et délai par produit |
| Valadio | Fulfillment textile européen, impression à la demande et white-label | API REST, catalogue, commandes, tracking, webhooks | Intégration API annoncée surtout pour partenaires à environ 1 000 impressions/mois ; onboarding potentiellement payant |
| Gelato | Réseau de production distribué, produits imprimés et livraison locale selon le SKU | API et intégrations e-commerce ; réseau annoncé dans 32 pays | La fabrication locale dépend du produit et de la destination ; vérifier chaque route |

Sources fournisseurs :
- Tapstitch : https://www.tapstitch.com/about-us ; https://www.tapstitch.com/shopify ; https://www.tapstitch.com/help-center/faq/detail/How-can-I-connect-my-Shopify-store-to-Tapstitch
- Prodigi : https://www.prodigi.com/print-api/ ; https://www.prodigi.com/faq/print-api/
- Gooten : https://www.gooten.com/print-on-demand/gooten-api
- Apliiq : https://help.apliiq.com/portal/en/kb/articles/product-api ; https://www.apliiq.com/print-on-demand
- Shirtigo : https://cockpit.shirtigo.com/en/developers ; https://cockpit.shirtigo.com/docs/
- Contrado : https://www.contrado.com/print-on-demand-api
- PrintKK : https://www.printkk.com/api ; https://api-docs.printkk.com/
- Valadio : https://www.valadio.com/eu/fulfillment
- Gelato : https://www.gelato.com/switch-print-on-demand-provider

### 10. Sélection stratégique provisoire

Pour construire une marque autonome, le choix ne doit pas être « le fournisseur qui a le plus de produits ». Il doit être fait par famille de produits et destination :

- **Streetwear / marque de vêtements :** Tapstitch et Apliiq à échantillonner en priorité ; Shirtigo comme option européenne à tester.
- **Posters / décoration / cadeaux :** Prodigi et Gelato ; Gooten en comparaison.
- **Fulfillment API personnalisé :** Prodigi, Gooten, Shirtigo, Contrado et PrintKK sont des pistes documentées.
- **Volume élevé et partenariat industriel :** Valadio à évaluer lorsque le volume projeté justifie le seuil d'intégration annoncé.

Aucun fournisseur n'est déclaré « gagnant » sur la seule base de son site. Il faut commander des échantillons, mesurer la qualité, obtenir les prix de gros/expédition, vérifier les délais réels, les pays desservis, les retours, le white-label, les webhooks et les conditions contractuelles.

### 11. Architecture de conformité et d'automatisation

Créer une table centrale `market_compliance` reliée à `product_sku`, `supplier` et `shipping_route` avec :
- `market_country`, `seller_country`, `manufacturing_country`, `ship_from_country` ;
- `manufacturer_name`, `manufacturer_reference`, `product_identifier`, `safety_documents` ;
- `responsible_operator`, `importer_of_record`, `customs_code` ;
- `vat_scheme`, `tax_rate_source`, `duty_estimate`, `ddp_or_dap` ;
- `return_policy_version`, `withdrawal_applicability`, `privacy_transfer_review` ;
- `approval_status`, `reviewed_at`, `reviewer`, `evidence_urls`.

Automatisation :
- l'IA préremplit la fiche à partir de documents fournisseur et de sources officielles ;
- le moteur de règles détecte les champs manquants et bloque la publication ;
- un humain approuve les catégories réglementées, les responsabilités importateur et les interprétations fiscales ;
- les règles sont versionnées par pays et date d'effet ;
- chaque modification de produit, fournisseur ou route réouvre les contrôles concernés.

### 12. Transfert vers un autre secteur

Le même modèle s'applique à un produit électronique personnalisé, mais les contrôles changent : conformité électrique, compatibilité, batteries, marquages, déchets électroniques, responsabilité élargie du producteur et sécurité peuvent entrer en jeu. Cela montre qu'une matrice générique ne remplace jamais l'analyse réglementaire par catégorie.

### 13. Évaluation formative de l'IA

Grille d'autoévaluation :
- exactitude et distinctions réglementaires : 22/25 ;
- explication autonome : 17/20 ;
- application à l'étude de cas : 22/25 ;
- raisonnement, arbitrages et limites : 18/20 ;
- qualité et traçabilité des sources : 9/10 ;
- **total : 88/100 (autoévaluation uniquement).**

Justification : le travail distingue les flux logistiques, la conformité produit, le droit de rétractation, les mécanismes de TVA et les responsabilités du vendeur. Le cas adversarial conduit à bloquer la production automatique lorsque les informations essentielles manquent. Les sources officielles sont privilégiées pour les règles européennes et béninoises.

Limites : pas de consultation juridique, pas de validation de produit réel, pas de classification douanière d'un SKU réel, pas de compte fiscal ou douanier consulté, pas de contrat fournisseur analysé, pas de commandes d'échantillons, pas de test API ni de test de livraison. L'autoévaluation n'est pas une certification.

### 14. Expérience d'amélioration de la méthode

Changement testé conceptuellement : séparer chaque contrôle par pays, catégorie produit et route logistique plutôt que créer une checklist unique pour « l'international ».

Critère de succès : chaque décision de lancement doit être reliée à une preuve, une juridiction, une date de validité et un responsable ; les champs manquants doivent empêcher l'activation. Résultat qualitatif : cette méthode révèle plus tôt les inconnues et évite de prendre une intégration POD pour une conformité globale. Expérience prometteuse mais non testée en production.

### Prochaine étape

**Cycle 2 — Module 07 : studio créatif avancé, gouvernance des droits, provenance des créations, licences, contenus clients et contrôle humain.** Le volet fournisseurs sera poursuivi par une matrice technique comparative plus profonde : endpoints, webhooks, authentification, sandbox, tarification, pays de production et conditions d'accès API.


## Cycle 2 — Module 07 : Studio créatif avancé, gouvernance des droits, provenance, licences et contenus clients

**Date :** 2026-12-30  
**Statut :** étudié ; pipeline créatif et registre de droits conçus.  
**Évaluation :** autoévaluation formative 89/100 ; aucun examinateur indépendant. Aucun produit commercial réel n'a été publié ou validé juridiquement.

### Diagnostic initial réalisé par l'IA
Risques identifiés avant recherche :
1. Confondre propriété contractuelle d'un résultat d'IA et protection par droit d'auteur.
2. Réutiliser des éléments de bibliothèques graphiques sans licence adaptée à la revente sur produit.
3. Produire une image proche d'une œuvre, d'un personnage, d'une marque ou d'un artiste existant.
4. Envoyer un fichier non contrôlé techniquement ou juridiquement en production.
L'étude a confirmé que ces risques doivent être traités séparément par un registre de provenance et un contrôle de publication.

### Objectifs observables
- Distinguer droit d'auteur, marque, dessin ou modèle, licence et droit à l'image/données personnelles.
- Construire un flux de création assisté par IA avec traçabilité de chaque élément.
- Définir une politique de prompts qui évite la copie de marques, personnages, œuvres et styles identifiables.
- Contrôler les licences des polices, photos, textures, mockups et composants graphiques.
- Concevoir une chaîne de contrôle technique avant publication POD.
- Traiter les photos et créations transmises par les clients avec des droits et durées de conservation adaptés.

### 1. Les protections à ne pas confondre
- **Droit d'auteur :** protège une œuvre originale selon le droit applicable ; il ne protège pas une simple idée abstraite.
- **Marque :** protège un signe distinctif associé à des produits ou services. L'OAPI accepte notamment signes verbaux, figuratifs, sonores et audiovisuels, sous réserve des critères légaux et d'une procédure de dépôt.
- **Dessin ou modèle :** protège l'apparence d'un produit ou d'une partie de produit selon le régime concerné. Dans l'UE, nouveauté et caractère individuel sont des critères importants.
- **Licence :** autorise certains usages d'un contenu selon des conditions, sans nécessairement transférer la propriété.
- **Droits liés aux personnes et données :** une photo identifiable peut être une donnée personnelle ; les autorisations de l'auteur de la photo et les questions liées aux personnes représentées sont distinctes.

### 2. Résultats générés par IA : règles et incertitudes
**États-Unis :** le U.S. Copyright Office, dans son rapport Part 2 du 29 janvier 2025, conclut que le simple prompt ne suffit pas à établir une paternité humaine. Une contribution humaine créative suffisante, telle qu'une composition originale ou des modifications expressives, peut être protégée. L'assistance par IA ne disqualifie pas automatiquement une œuvre contenant une contribution humaine.

**Union européenne :** l'IP Helpdesk de la Commission explique que la protection des résultats IA dépend d'un apport intellectuel humain suffisant et des choix créatifs, appréciés au cas par cas. Les conditions contractuelles de l'outil peuvent aussi affecter les droits d'exploitation.

**OAPI/Bénin :** l'OAPI décrit le droit d'auteur comme protégeant les œuvres littéraires et artistiques originales dès leur création, sans formalité d'enregistrement constitutive. L'enregistrement d'une marque est une démarche distincte. Les conditions précises de protection des sorties IA ne sont pas uniformisées par ces pages générales ; ne pas extrapoler automatiquement la règle américaine ou européenne au droit OAPI.

### 3. Outils créatifs et conditions d'utilisation
- **Adobe Firefly :** Adobe déclare entraîner ses modèles sur des contenus sous licence et du domaine public, ne pas entraîner Firefly sur le contenu personnel des clients, et autoriser l'usage commercial des sorties des fonctionnalités sans label bêta. Les fonctionnalités bêta peuvent avoir des conditions d'indemnisation différentes ; la disponibilité commerciale ne garantit pas l'absence de tout risque juridique.
- **Canva :** la licence du contenu Free/Pro limite notamment la revente d'éléments comme fichiers autonomes. Les licences sont attachées à la conception exportée et les éléments Pro ne peuvent pas être redistribués isolément. Canva indique que la propriété juridique des créations IA peut rester incertaine dans de nombreux pays.
- **OpenAI :** les conditions attribuent à l'utilisateur, dans la mesure permise par la loi, les droits détenus par OpenAI sur les sorties ; l'utilisateur reste responsable des entrées qu'il fournit et doit évaluer les sorties. Des résultats similaires peuvent être obtenus par d'autres utilisateurs ; attribution contractuelle ne signifie donc pas exclusivité ni garantie de protection par droit d'auteur.
- **WIPO Global Brand Database :** les conditions interdisent les requêtes automatiques, le scraping et les téléchargements en masse. Le contrôle de marque ne doit donc pas être confié à un robot qui interroge automatiquement cette base.

Sources :
- U.S. Copyright Office, 29 Jan 2025 : https://www.copyright.gov/newsnet/2025/1060.html
- Commission européenne, IP Helpdesk, questions IA et PI : https://intellectual-property-helpdesk.ec.europa.eu/regional-ip-helpdesks/european-ip-helpdesk/europe-frequently-asked-questions_en
- OAPI, droit d'auteur : https://oapi.int/en/literary-and-artistic-property/copyright/
- OAPI, marques : https://oapi.int/en/protect-the-pi/brand/
- EUIPO, conditions de protection des dessins : https://www.euipo.europa.eu/en/help-centre/design/faq-basic-questions
- Adobe Firefly : https://www.adobe.com/ai/overview/firefly/gen-ai-commitments.html
- Adobe, commercial use : https://helpx.adobe.com/creative-cloud/apps/generative-ai/generative-credits-faq.html
- Canva, licence : https://www.canva.com/policies/content-license-agreement/
- Canva, vente de produits : https://www.canva.com/help/using-canva-to-create-products-for-sale/
- OpenAI, conditions : https://platform.openai.com/policies/terms-of-use/
- WIPO, Global Brand Database FAQ : https://www.wipo.int/en/web/global-brand-database/faqs_branddb?doc-lang=EN

### 4. Politique de création originale
Règles de prompts :
- décrire des formes, matières, composition, émotion, palette, géométrie et références culturelles génériques ;
- ne pas demander « dans le style de [artiste vivant] », ni reproduire un personnage, logo, mascotte, franchise, marque ou œuvre reconnaissable ;
- ne pas utiliser un logo tiers comme référence de génération ;
- conserver les prompts et les itérations qui ont produit le résultat final ;
- effectuer une recherche de similarité visuelle et une revue humaine sur les éléments à risque ;
- ne pas présenter une recherche de similarité comme une preuve juridique d'absence de contrefaçon.

Une image générée à partir d'un prompt générique peut ressembler par hasard à une œuvre existante. Une vérification de similarité est donc un contrôle de risque, pas une garantie.

### 5. Pipeline AI Creative Studio conçu
1. **Brand strategist :** positionnement, cible, message, territoire visuel, palette et règles de ton.
2. **Creative director :** propose plusieurs concepts distincts, sans imitation ciblée.
3. **Rights checker :** identifie chaque élément, sa source, sa licence, ses restrictions et les autorisations manquantes.
4. **Designer :** compose, corrige, vectorise et exporte les fichiers.
5. **Quality inspector :** vérifie résolution, dimensions, transparence, lisibilité, marges, couleurs, rendu et gabarit du fournisseur.
6. **Human approval :** valide les éléments juridiques ambigus, les visuels finaux et les produits à risque.
7. **POD publisher :** crée mockup, SKU, variantes et fiche produit après validation.
Les étapes créatives peuvent être automatisées ; la validation des droits incertains, des marques et des contenus clients reste escaladée.

### 6. Registre de provenance et de droits — livrable
Schéma proposé pour chaque asset :
- `asset_id`, nom, version, empreinte de fichier ;
- type : texte, illustration, photo, logo, police, texture, mockup ;
- auteur/créateur connu et titulaire déclaré ;
- origine : création interne, IA, bibliothèque, client, prestataire ;
- outil et version, date, prompt et paramètres utiles ;
- source URL ou référence contractuelle ;
- licence, version, preuve d'achat/autorisation, territoire, durée ;
- usage permis : publicité, boutique, impression POD, revente, modification ;
- restrictions : usage éditorial, redistribution, nombre de designs, attribution ;
- présence de personnes identifiables ou d'éléments tiers ;
- niveau de risque, statut de contrôle, validateur et date ;
- fichiers dérivés et produits/SKU qui utilisent cet asset.

Statuts possibles : `draft`, `source_pending`, `rights_review`, `technical_review`, `approved`, `rejected`, `expired`, `withdrawn`.

Règle : un asset sans source/licence ou autorisation suffisante ne peut pas être publié. Le système doit conserver les preuves et l'historique des changements.

### 7. Photos et créations fournies par les clients
Pour un produit personnalisé à partir d'une photo :
- demander au client de confirmer qu'il possède les droits nécessaires ou l'autorisation du photographe ;
- préciser la finalité : personnalisation, fabrication, livraison, service client ;
- ne pas réutiliser la photo pour publicité, galerie publique ou entraînement IA sans autorisation distincte et base légale adaptée ;
- limiter l'accès, chiffrer les transferts et définir une durée de conservation ;
- supprimer les fichiers intermédiaires après la période nécessaire, en tenant compte des obligations de preuve et de litige ;
- si une personne identifiable apparaît, examiner les droits et règles de protection des données du marché concerné.

Le RGPD définit les données personnelles par référence à une personne identifiée ou identifiable et s'applique aussi à certains vendeurs hors UE lorsqu'ils proposent des biens ou services à des personnes dans l'UE. Les principes incluent licéité/transparence, limitation des finalités, minimisation et limitation de conservation. Une photo de visage n'est pas automatiquement une donnée biométrique spéciale : cela dépend notamment du traitement technique visant l'identification unique.

Sources :
- RGPD, articles 3 et 4 : https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/
- Commission européenne, principes : https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/principles-gdpr_en
- Commission européenne, bases légales : https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data_en

### 8. Précontrôle technique avant POD
Le gabarit fournisseur et le produit choisi priment sur une valeur universelle. Le contrôle doit vérifier :
- dimensions exactes de la zone imprimable ;
- résolution effective à la taille finale, et non simplement les dimensions en pixels annoncées ;
- fond transparent ou opaque selon le procédé ;
- marges de sécurité, fond perdu et zones non imprimables ;
- profil couleur et limites du procédé d'impression ;
- épaisseur des traits, taille minimale du texte et contraste ;
- cohérence entre mockup et fichier de production ;
- nommage, version et association exacte au SKU/variant ;
- aperçu à l'échelle réelle et, pour les produits premium, échantillon physique.

Ne pas imposer automatiquement « 300 DPI » à tous les produits : la résolution nécessaire dépend du procédé, de la distance de visualisation et du cahier des charges du fournisseur.

### 9. Étude de cas adversariale réalisée
**Cas fictif :** une marque génère 500 motifs pour t-shirts. Un motif contient un personnage ressemblant à une mascotte connue ; une police provient d'une licence limitée ; un autre visuel est dérivé d'une photo trouvée sur un réseau social ; un client envoie une photo d'enfant pour personnalisation.

Décisions :
- bloquer le motif ressemblant à une mascotte et demander une refonte indépendante ;
- bloquer la police tant que la licence n'autorise pas l'impression commerciale sur produits ;
- rejeter la photo sociale faute d'autorisation de l'auteur et de droits nécessaires ;
- traiter la photo d'enfant avec une procédure renforcée, vérifier l'autorité du demandeur, limiter la finalité, l'accès et la conservation ; ne pas la publier ni la réutiliser ;
- auditer les 500 motifs via provenance et similarité, mais ne pas considérer un score automatique comme validation juridique ;
- publier uniquement les assets approuvés et conserver les preuves de licence.

Résultat : 4 classes de risque détectées, publication suspendue jusqu'à résolution ; aucun contenu litigieux n'est envoyé au fournisseur.

### 10. Transfert vers un autre secteur
Transfert conceptuel vers des coques de téléphone personnalisées :
- l'illustration doit avoir une provenance propre ;
- le gabarit dépend du modèle exact de coque et de sa zone d'impression ;
- les logos et silhouettes de fabricants ou marques tiers exigent un examen spécifique ;
- la compatibilité et la qualité physique doivent être testées séparément de la qualité graphique ;
- les photos personnelles des clients suivent le même protocole de droits et de confidentialité.

### 11. Autoévaluation formative
- Exactitude des notions et distinctions : 23/25.
- Rappel et explication autonome : 17/20.
- Application pratique et pipeline : 23/25.
- Raisonnement, arbitrages et limites : 17/20.
- Sources et traçabilité : 9/10.
- **Total : 89/100, autoévaluation de l'IA uniquement.**

Limites : aucun juriste indépendant n'a validé la politique, aucune recherche d'antériorité de marque n'a été menée pour une marque réelle, aucun asset commercial n'a été produit et audité, aucune licence n'a été achetée, aucun produit imprimé n'a été échantillonné. Le résultat ne constitue pas une certification de maîtrise.

### 12. Amélioration de méthode
Changement testé conceptuellement : associer à chaque fichier un registre de provenance obligatoire au lieu d'une validation globale de collection.

Critère de succès : chaque asset publié doit avoir une source, une licence/autorisation, un statut technique et un validateur. Les éléments inconnus doivent rester bloqués. Résultat qualitatif : cette méthode permet de localiser précisément un risque et de retirer uniquement les assets concernés plutôt que toute la collection. À tester sur une vraie bibliothèque avant de conclure à une amélioration opérationnelle.

### Prochaine étape
**Cycle 2 — Module 08 : conversion avancée, merchandising, pricing, preuve, réduction de friction, personnalisation et expérimentation.**


---

# Clôture de filière — POD, dropshipping et marques autonomes par IA

**Date de clôture :** 2026-12-30  
**Décision :** filière clôturée à la demande du directeur, avant la fin du programme approfondi.

## Bilan final honnête

- Cycle initial : 10 leçons étudiées.
- Cycle 2 approfondi : 7 modules étudiés sur les 14 prévus.
- Total corrigé : **17 leçons/modules étudiés** dans cette filière (et non 16 comme indiqué par erreur dans le tableau de bord précédent).
- Cycle 2 modules étudiés : 01 économie unitaire ; 02 validation de demande ; 03 architecture API et stack fournisseurs ; 04 différenciation ; 05 ingénierie fournisseurs ; 06 expansion internationale et conformité ; 07 studio créatif et gouvernance des droits.
- Modules 08 à 14 du cycle 2 non étudiés : conversion avancée, croissance, architecture IA, service, allocation de capital, résilience et capstone adversarial.
- Capstone initial : blueprint simulé, sans boutique déployée, sans fournisseur contracté, sans commande réelle, sans campagne et sans résultat commercial.
- Notes : évaluations formatives et autoévaluations de l'IA ; aucune certification indépendante. Ne pas convertir ces résultats en preuve de compétence professionnelle ou de validation du marché.

## Connaissances acquises et livrables documentés

- Modèle économique HT/TTC, contribution et besoin de trésorerie.
- Protocole de validation de demande et de volonté de payer.
- Cartographie des outils/API et architecture d'orchestration.
- Différenciation, expérience de marque et données propriétaires.
- Scorecard fournisseurs, coût rendu, SLA et routage.
- Matrice de conformité internationale, TVA, douanes, retours et confidentialité.
- Pipeline de studio créatif, registre de provenance et de licences, contrôles humains.

## Lacunes qui restent ouvertes

- Aucun test terrain auprès de clients.
- Aucun échantillon physique ni contrôle qualité fournisseur.
- Aucun accès API fournisseur testé de bout en bout.
- Aucun déploiement réel du système automatisé.
- Aucune validation juridique ou fiscale d'une entreprise réelle.
- Aucun résultat réel de ventes, CAC, conversion, retours ou rentabilité.

**Statut final :** filière étudiée partiellement puis clôturée sur décision du directeur. Les notes et limites restent dans l'historique ; aucun module inachevé n'est présenté comme terminé.

---

# Nouvelle filière — Création de sites web immersifs

**Ouverture :** 2026-12-30  
**Apprenant unique :** ChatGPT  
**Directeur :** l'utilisateur  
**Contrat d'inscription — discipline :** création de sites web immersifs.  
**Résultat attendu :** être capable de concevoir, architecturer, développer, optimiser et déployer des sites web immersifs de qualité professionnelle, combinant direction artistique, animations avancées, interactions riches, scènes 3D/spatiales et expérience responsive, sans sacrifier accessibilité, performance, SEO, sécurité et maintenabilité.

## Orientation créative à conserver

- Interfaces visuellement immersives, profondeur, perspective, mouvement et transitions cohérentes.
- Expériences 3D interactives et effets spatiaux/holographiques lorsque le matériel et le navigateur le permettent.
- Direction artistique précise et respect fidèle aux maquettes et références approuvées ; ne pas improviser un design contraire au brief.
- Expériences adaptatives : mobile, desktop et appareils aux capacités graphiques différentes.
- Les effets spectaculaires doivent servir la narration, la compréhension ou l'interaction, et non ralentir ou gêner le site.

## Curriculum proposé — 12 modules

1. **Fondations du web immersif :** anatomie d'une expérience, storytelling spatial, UX, motion design, diagnostic de références.
2. **Architecture frontend moderne :** HTML sémantique, CSS avancé, TypeScript, React, Next.js, structure et composants.
3. **Motion design web :** transitions, timelines, GSAP, ScrollTrigger, synchronisation avec le scroll et états d'interface.
4. **3D temps réel avec Three.js :** scènes, caméra, géométrie, matériaux, éclairage, textures, rendu et interactions.
5. **React Three Fiber et scènes déclaratives :** composants 3D réutilisables, événements, état, intégration React.
6. **Modélisation et pipeline 3D :** Blender, optimisation des maillages, UV, textures, animations, export glTF/GLB.
7. **Shaders, effets visuels et profondeur :** shaders, post-processing, particules, déformations, reflets, verre et effets spatiaux.
8. **WebGPU et rendu avancé :** capacités, limites, fallback WebGL 2, détection de fonctionnalités et stratégie progressive.
9. **Interactions immersives et narration :** scroll-driven storytelling, navigation non conventionnelle maîtrisée, micro-interactions et feedback.
10. **Performance, accessibilité et responsive :** budgets GPU, chargement progressif, appareils mobiles, reduced motion, clavier, contraste et Core Web Vitals.
11. **Architecture de production :** données/API, CMS, formulaires, SEO, analytics, sécurité, tests, déploiement et observabilité.
12. **Capstone :** conception, développement, test adversarial et déploiement d'un site immersif complet ; audit multi-appareils et dossier technique.

## Stack de recherche initiale — non figée avant les tests

- React + TypeScript et Next.js pour la structure de l'application.
- Three.js pour la 3D temps réel.
- React Three Fiber pour intégrer les scènes 3D dans React.
- GSAP et ScrollTrigger pour les séquences d'animation.
- Blender pour la création et l'optimisation des assets 3D ; export glTF/GLB.
- WebGL 2 comme base de compatibilité graphique ; WebGPU comme amélioration progressive avec fallback.
- Playwright et outils de mesure navigateur pour les tests, plus les métriques Core Web Vitals.

La stack finale sera choisie selon les besoins du projet, la stabilité des versions, la compatibilité des appareils et les résultats des prototypes. WebGPU n'est pas considéré comme universel : MDN le marque comme disponibilité limitée ; Three.js documente un fallback WebGL 2 avec son WebGPURenderer mais indique encore des limites et fonctionnalités non prises en charge.

## Critères de réussite du capstone

- Site responsive et utilisable sur téléphone et ordinateur.
- Identité visuelle cohérente et fidèle au brief.
- Au moins une scène 3D réellement interactive et une séquence de motion design.
- Fallback utilisable si WebGL/WebGPU est indisponible ou trop coûteux.
- Préférence reduced-motion respectée et navigation clavier opérationnelle.
- Performance mesurée et optimisée, pas simplement déclarée « fluide ».
- SEO, sécurité, formulaires, analytics et déploiement vérifiés.
- Tests documentés, limites connues et aucune fonctionnalité prétendue testée sans preuve.

## Sources techniques initiales

- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer
- Three.js — WebGPURenderer et fallback WebGL 2 : https://threejs.org/manual/pages/webgpurenderer
- MDN — WebGPU API et disponibilité limitée : https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API
- MDN — WebGL : https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API
- React Three Fiber — installation et compatibilité React : https://r3f.docs.pmnd.rs/getting-started/installation
- GSAP — ScrollTrigger : https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- Blender — export glTF 2.0 : https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html
- W3C WAI — prefers-reduced-motion : https://www.w3.org/WAI/WCAG22/Techniques/css/C39
- web.dev — Core Web Vitals : https://web.dev/performance/

## Prochaine étape

**Nouvelle filière — Module 01 : Fondations du web immersif et diagnostic d'expériences de référence.** L'IA devra comparer plusieurs architectures d'expérience, identifier les technologies réellement nécessaires et réaliser son premier prototype conceptuel avant de figer la stack.


---

## Parcours prioritaire — Langages pour les sections 3D et les effets visuels web

**Date :** 2026-12-30  
**Statut :** première séance de cadrage technique étudiée ; aucune maîtrise déclarée.

### Objectif
Identifier les langages réellement nécessaires pour créer des sections 3D dans un site web : profondeur CSS, animations interactives, objets 3D temps réel, matériaux personnalisés, effets GPU et pipeline d'assets.

### Cartographie vérifiée des langages

| Langage | Rôle dans une expérience 3D web | Priorité |
|---|---|---|
| HTML | Structure de la page, canvas, sections, commandes et contenu accessible autour de la scène | Essentiel |
| CSS | Perspective, couches, cartes 3D, transformations, transitions, composition et responsive | Essentiel |
| JavaScript | Logique interactive, événements, animation, chargement des modèles et pilotage de la scène | Essentiel |
| TypeScript | Typage de la logique JavaScript, des composants et des scènes ; réduit les erreurs d'intégration | Très élevée |
| GLSL | Shaders exécutés sur le GPU pour vertex/fragment effects : déformation, bruit, gradients, distorsions, hologrammes, dissolutions | Élevée |
| WGSL | Langage de shaders de WebGPU, statiquement typé, pour les pipelines de rendu et de calcul GPU | Avancée |
| TSL (Three.js Shading Language) | API/langage de shading par nœuds exprimé en JavaScript ; Three.js peut le transpiler vers WGSL ou GLSL selon le backend | Avancée |
| Python | Automatisation de Blender, génération/traitement d'assets et tâches de pipeline 3D ; pas le langage principal d'exécution du site | Complémentaire |

### Distinctions fondamentales
- **Three.js n'est pas un langage** : c'est une bibliothèque JavaScript qui simplifie la création de scènes 3D et le rendu.
- **React Three Fiber n'est pas un langage** : c'est une couche React déclarative pour construire des scènes Three.js.
- **WebGL et WebGPU ne sont pas des langages** : ce sont des API graphiques qui donnent accès au GPU.
- **GSAP n'est pas un langage** : c'est une bibliothèque d'animation.
- **GLSL et WGSL sont des langages de shaders**, exécutés sur le GPU et non comme la logique principale de l'interface.
- **CSS 3D et la vraie 3D WebGL/WebGPU ne sont pas équivalents** : CSS transforme des éléments DOM en espace 3D visuel ; Three.js/WebGL/WebGPU rendent une scène géométrique, avec caméra, matériaux, lumière et profondeur.

### Architecture technique cible d'une section 3D
1. HTML : structure de section, titres, texte, commandes et conteneur canvas.
2. CSS : layout, perspective DOM, overlay, responsive, états de chargement et fallback.
3. TypeScript/JavaScript : état, événements, pointer/touch, chargement asynchrone, synchronisation du scroll et cycle de vie.
4. Three.js ou React Three Fiber : scène, caméra, géométrie, matériaux, textures, lumières et rendu.
5. GLSL (backend WebGL) ou WGSL (backend WebGPU) : effets GPU personnalisés si les matériaux standards ne suffisent pas.
6. Blender/Python : création, optimisation et export des modèles glTF/GLB.

### Ordre d'apprentissage retenu
1. HTML/CSS 3D : perspective, transform, translate3d, rotateX/Y/Z, preserve-3d, backface-visibility.
2. JavaScript puis TypeScript : interaction, animation, événements, état et chargement des assets.
3. Three.js : scène, caméra, géométrie, matériaux, lumière, textures et animation.
4. GLSL : vertex shader, fragment shader, uniforms, varyings, coordonnées UV, bruit et effets procéduraux.
5. React Three Fiber : intégration propre des scènes dans React/Next.js.
6. WGSL, WebGPU et TSL : voie avancée, après compréhension des fondations WebGL et shaders.
7. Python/Blender et glTF : pipeline de création, optimisation et livraison des assets.

### Diagnostic et étude de cas effectués par l'IA
**Brief fictif :** créer une section d'accueil immersive pour présenter un objet produit au centre de l'écran, avec rotation au pointeur, profondeur, halo lumineux, particules légères et transition au scroll.

**Choix technique :**
- Le texte, les boutons et la structure restent en HTML pour l'accessibilité et le SEO.
- CSS construit la composition, les overlays et les effets de perspective légers.
- TypeScript gère les interactions, le mouvement amorti et le cycle de vie.
- Three.js/R3F rend le modèle 3D et gère caméra, matériaux, éclairage et textures.
- GLSL ajoute un halo/déformation personnalisée seulement si un matériau standard ne suffit pas.
- Le rendu WebGPU/WGSL est une amélioration progressive ; un chemin WebGL 2 ou une image/vidéo de remplacement doit rester disponible selon le support réel.
- Les particules doivent être plafonnées sur mobile ; les mouvements doivent respecter prefers-reduced-motion ; le modèle doit être chargé progressivement.

**Conclusion du diagnostic :** commencer par apprendre GLSL avant HTML/CSS/JavaScript serait un mauvais ordre pédagogique. La base d'une section 3D web est le trio HTML + CSS + JavaScript/TypeScript ; les shaders viennent ensuite pour personnaliser le rendu GPU.

### Sources officielles consultées
- MDN, Getting started with WebGL : https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial/Getting_started_with_WebGL — décrit la combinaison JavaScript + shaders GLSL et le rôle de WebGL.
- MDN, CSS transforms : https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms — transformations 2D/3D, perspective et espace de coordonnées.
- MDN, transform-style : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-style — distinction flat/preserve-3d.
- MDN, translate3d : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/translate3d — déplacement sur les axes X/Y/Z.
- Three.js, documentation : https://threejs.org/docs/ — API de scènes, renderers, matériaux et post-processing.
- Three.js, WebGPURenderer : https://threejs.org/manual/pages/webgpurenderer — fallback WebGL 2 et TSL.
- Three.js, ShaderMaterial : https://threejs.org/docs/pages/ShaderMaterial — shaders GLSL personnalisés pour WebGLRenderer.
- W3C, WebGPU Shading Language (WGSL) : https://www.w3.org/TR/WGSL/ — spécification du langage de shaders WebGPU.

### Évaluation et limites
- Travail effectué : cartographie, distinction langage/API/bibliothèque, architecture cible et choix d'ordre d'apprentissage.
- Aucun projet de code n'a encore été compilé ou testé dans un navigateur ; aucune note de maîtrise n'est attribuée.
- Prochaine évaluation pratique : réaliser une section DOM en CSS 3D pilotée par TypeScript, puis comparer ce résultat à une scène Three.js.
- Risques à approfondir : ordre des transformations, gestion des événements tactiles, fuites mémoire dans le cycle de vie des scènes, coût GPU, fallback, accessibilité et performance sur appareils modestes.

### Prochaine étape
**Leçon technique suivante : CSS 3D + JavaScript/TypeScript — construire une section interactive en profondeur, maîtriser perspective, axes, transformations, événements et animation.**


---

## Leçon pratique — CSS 3D + JavaScript/TypeScript : carte interactive en profondeur

**Date :** 2026-12-30  
**Statut :** leçon étudiée ; exemple de code conçu et relu statiquement ; compilation et test navigateur non exécutés.

### Objectifs observables
- Expliquer la différence entre la perspective d'un parent et la fonction perspective() d'une transformation.
- Construire une scène DOM en 3D avec des couches indépendantes.
- Convertir les coordonnées d'un pointeur en angles de rotation bornés.
- Éviter de recalculer le style directement à chaque événement en regroupant les mises à jour avec requestAnimationFrame.
- Nettoyer les écouteurs et respecter prefers-reduced-motion.
- Identifier les pièges CSS qui aplatissent l'espace 3D.

### 1. Géométrie et transformations
- La propriété `perspective` appliquée au conteneur définit la distance du spectateur au plan z=0 ; plus la distance est petite, plus la perspective est marquée.
- `perspective-origin` déplace le point de fuite.
- `rotateX`, `rotateY`, `rotateZ` changent l'orientation autour des axes.
- `translateZ` place une couche devant ou derrière le plan de référence.
- `transform-style: preserve-3d` demande que les enfants restent positionnés dans le même espace 3D ; cette propriété n'est pas héritée.
- `transform-origin` déplace le pivot de transformation.
- `backface-visibility: hidden` évite de montrer le verso d'une couche lorsque cela est souhaité.
- L'ordre des transformations compte : les rotations et translations successives ne sont pas interchangeables.

### 2. Exemple complet HTML/CSS
HTML :
```html
<section class="hero-3d" aria-labelledby="hero-title">
  <div class="scene">
    <article class="product-card" data-tilt>
      <div class="product-card__glow" aria-hidden="true"></div>
      <p class="product-card__eyebrow">SPATIAL OBJECT / 001</p>
      <h2 id="hero-title">Beyond the surface.</h2>
      <p class="product-card__description">
        A digital object with depth, light and motion.
      </p>
      <div class="product-card__object" aria-hidden="true">
        <div class="product-card__core"></div>
        <div class="product-card__ring"></div>
      </div>
      <a class="product-card__link" href="#discover">Explore the object</a>
    </article>
  </div>
</section>
```

CSS :
```css
.hero-3d {
  min-height: 80svh;
  display: grid;
  place-items: center;
  padding: clamp(1rem, 5vw, 5rem);
  background: #07090f;
  color: #f5f7ff;
}

.scene {
  width: min(100%, 46rem);
  perspective: 1100px;
  perspective-origin: 50% 45%;
}

.product-card {
  --rx: 0deg;
  --ry: 0deg;
  --lift: 0px;
  position: relative;
  isolation: isolate;
  min-height: 31rem;
  padding: clamp(1.5rem, 5vw, 3rem);
  overflow: clip;
  border: 1px solid rgb(255 255 255 / 16%);
  border-radius: 2rem;
  background: linear-gradient(145deg, #171d2c, #090c14 70%);
  transform: rotateX(var(--rx)) rotateY(var(--ry))
             translateY(var(--lift));
  transform-style: preserve-3d;
  transition: transform 160ms ease-out;
  will-change: transform;
}

.product-card__eyebrow,
.product-card h2,
.product-card__description,
.product-card__link {
  position: relative;
  z-index: 2;
  transform: translateZ(35px);
}

.product-card h2 {
  max-width: 12ch;
  margin: 1.5rem 0 0.75rem;
  font-size: clamp(2.5rem, 7vw, 5rem);
  line-height: 0.98;
}

.product-card__description {
  max-width: 34ch;
  color: #b9c2d5;
}

.product-card__object {
  position: absolute;
  width: 13rem;
  height: 13rem;
  right: 8%;
  top: 30%;
  transform: translateZ(85px);
  transform-style: preserve-3d;
}

.product-card__core {
  position: absolute;
  inset: 20%;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 30%, #fff, #86b8ff 18%, #5844b8 48%, #101426 75%);
  box-shadow: 0 0 55px rgb(91 115 255 / 55%);
}

.product-card__ring {
  position: absolute;
  inset: 0;
  border: 1px solid rgb(173 205 255 / 70%);
  border-radius: 50%;
  transform: rotateX(68deg) rotateZ(-25deg) translateZ(18px);
  box-shadow: 0 0 24px rgb(105 150 255 / 30%);
}

.product-card__glow {
  position: absolute;
  z-index: -1;
  width: 20rem;
  height: 20rem;
  right: -5rem;
  top: 5rem;
  border-radius: 50%;
  background: radial-gradient(circle, rgb(71 94 255 / 25%), transparent 68%);
  transform: translateZ(5px);
}

.product-card__link {
  display: inline-block;
  margin-top: 2rem;
  color: white;
}

@media (hover: hover) and (pointer: fine) {
  .product-card:hover {
    --lift: -4px;
  }
}

@media (prefers-reduced-motion: reduce) {
  .product-card {
    transition: none;
    transform: none;
  }
}
```

**Note technique :** `overflow: clip` est utilisé ici plutôt que `overflow: hidden` afin d'éviter le comportement de regroupement qui peut aplatir un espace 3D. Le clipping doit néanmoins être vérifié dans les navigateurs cibles ; on peut déplacer le clipping vers un élément décoratif séparé si une scène plus complexe l'exige. Le contenu textuel reste dans le DOM, non peint dans un canvas.

### 3. TypeScript : calculer l'inclinaison et limiter les mises à jour
```ts
const card = document.querySelector<HTMLElement>("[data-tilt]");

if (card) {
  const reducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  );

  let frame = 0;
  let nextX = 0;
  let nextY = 0;

  const render = () => {
    frame = 0;
    card.style.setProperty("--rx", `${nextX}deg`);
    card.style.setProperty("--ry", `${nextY}deg`);
  };

  const onPointerMove = (event: PointerEvent) => {
    if (reducedMotion.matches || event.pointerType === "touch") return;

    const rect = card.getBoundingClientRect();
    const x = (event.clientX - rect.left) / rect.width;
    const y = (event.clientY - rect.top) / rect.height;

    // Coordonnées normalisées autour du centre : [-1, 1].
    const normalizedX = (x - 0.5) * 2;
    const normalizedY = (y - 0.5) * 2;

    // Angles plafonnés pour éviter une inclinaison excessive.
    nextY = Math.max(-8, Math.min(8, normalizedX * 8));
    nextX = Math.max(-6, Math.min(6, -normalizedY * 6));

    if (frame === 0) {
      frame = window.requestAnimationFrame(render);
    }
  };

  const reset = () => {
    nextX = 0;
    nextY = 0;
    if (frame === 0) {
      frame = window.requestAnimationFrame(render);
    }
  };

  const onMotionPreferenceChange = () => {
    if (reducedMotion.matches) reset();
  };

  card.addEventListener("pointermove", onPointerMove);
  card.addEventListener("pointerleave", reset);
  reducedMotion.addEventListener("change", onMotionPreferenceChange);

  // Dans une application, appeler cette fonction au démontage du composant.
  const cleanup = () => {
    card.removeEventListener("pointermove", onPointerMove);
    card.removeEventListener("pointerleave", reset);
    reducedMotion.removeEventListener("change", onMotionPreferenceChange);
    if (frame !== 0) window.cancelAnimationFrame(frame);
  };
}
```

Dans un composant React, `cleanup` doit être retourné par l'effet qui installe les écouteurs. Ne pas installer ces écouteurs à chaque rendu. Pour une page statique, le code doit être initialisé après que le DOM existe.

### 4. Raisonnement TypeScript
- `querySelector<HTMLElement>()` donne un type explicite et le contrôle `if (card)` traite le cas où l'élément n'existe pas.
- `PointerEvent` unifie souris, stylet et tactile ; le code ignore le tactile pour éviter de détourner le geste de défilement.
- `Math.max/min` borne les angles : l'interface reste contrôlable et ne tourne pas à 45 degrés après un mouvement brusque.
- Les variables `nextX/nextY` stockent la dernière position ; une seule frame en attente évite d'empiler des callbacks.
- `requestAnimationFrame` synchronise l'écriture visuelle avec le cycle de rendu du navigateur.
- `prefers-reduced-motion` désactive le mouvement interactif ; le contenu reste accessible sans animation.
- Le nettoyage des événements et de la frame évite les fuites lorsque le composant disparaît.

### 5. Pièges et corrections
1. **Carte qui semble plate :** vérifier la perspective du parent, `preserve-3d` sur chaque ancêtre nécessaire et les propriétés qui forcent l'aplatissement.
2. **Effet inversé :** vérifier le signe des angles et le repère choisi ; CSS utilise des axes et un ordre de transformation précis.
3. **Rotation saccadée :** regrouper les mises à jour avec requestAnimationFrame et limiter les lectures de layout.
4. **Carte qui saute au départ :** initialiser les variables CSS à zéro et utiliser une transition courte pour le retour.
5. **Mobile inconfortable :** ne pas dépendre du hover ; ignorer les mouvements tactiles non nécessaires et préserver le scroll.
6. **Accessibilité oubliée :** le contenu et les liens restent en HTML, le focus clavier demeure visible, et le mouvement n'est jamais nécessaire pour comprendre l'information.
7. **Propriété transform qui remplace une autre :** composer les transformations dans une seule déclaration ou utiliser des variables CSS, plutôt que plusieurs scripts qui écrasent `style.transform`.

### 6. Diagnostic autonome et exercice de transfert
**Tâche tentée par l'IA :** concevoir une carte produit interactive sans WebGL, qui reste utilisable au clavier, au tactile et avec réduction des animations.

**Décisions prises :**
- Les textes et le CTA restent en HTML.
- Les éléments décoratifs sont marqués `aria-hidden`.
- L'inclinaison est bornée à 8° horizontalement et 6° verticalement.
- Le pointeur tactile n'entraîne pas la carte.
- Le mouvement est annulé si la préférence système de réduction des animations est activée.
- La scène n'utilise ni dépendance 3D ni shader ; elle convient à une profondeur DOM légère, pas à un objet géométrique complexe.

**Transfert adversarial :** sur une page mobile basse puissance, le hover n'existe pas, le pointeur tactile est un geste de navigation et les animations peuvent être désactivées. La conception reste fonctionnelle car l'information est indépendante de l'effet, le mouvement tactile est ignoré et l'état de repos est complet.

### 7. Évaluation formative
Aucune compilation ni exécution navigateur n'a été effectuée dans cette séance. L'évaluation ci-dessous porte uniquement sur la conception et la revue statique, et ne certifie pas l'absence d'erreur d'exécution.

- Exactitude des notions : 22/25.
- Explication autonome : 16/20.
- Application et conception de l'exemple : 20/25.
- Arbitrages, accessibilité et limites : 17/20.
- Sources et traçabilité : 9/10.
- **Total formatif autoévalué : 84/100.**

Faiblesses restantes : valider la compilation TypeScript avec `strict: true`, exécuter dans plusieurs navigateurs, contrôler les différences de perspective et mesurer la fluidité sur un téléphone modeste. Le seuil de maîtrise de 90/100 n'est pas atteint ; aucun examinateur indépendant n'a participé.

### Sources officielles consultées
- MDN, CSS transforms : https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms — repères, transformations 2D/3D et ordre des transformations.
- MDN, perspective : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective — distance de perspective et point de fuite.
- MDN, transform-style : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-style — flat/preserve-3d et aplatissement.
- MDN, perspective-origin : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin — position du point de fuite.
- TypeScript Handbook, Basic Types : https://www.typescriptlang.org/docs/handbook/2/basic-types.html — typage strict et valeurs null/undefined.
- W3C WAI, reduced motion : https://www.w3.org/WAI/WCAG22/Techniques/css/C39 — prise en compte de prefers-reduced-motion.

### Amélioration de méthode
La première séance était une cartographie conceptuelle. Cette séance ajoute un livrable de code complet et un transfert adversarial dès le début du parcours. Critère futur : le code devra être compilé et exécuté dans au moins deux navigateurs et sur un appareil tactile avant toute déclaration de fonctionnalité validée. Résultat de cette expérimentation : inconclusif, car aucun environnement navigateur n'a été exécuté ici.

### Prochaine étape
**Leçon suivante :** approfondir JavaScript/TypeScript pour les animations interactives (interpolation, easing, boucle d'animation, gestion du cycle de vie), puis créer et valider un premier prototype de scène 3D avant Three.js.


---

## Leçon pratique — JavaScript/TypeScript avancés pour les animations interactives 3D

**Date :** 2026-12-30  
**Statut :** étudiée ; exemple TypeScript compilé avec vérification stricte ; aucun test navigateur réel effectué.

### Objectifs observables
- Expliquer pourquoi une animation doit utiliser le temps écoulé plutôt qu'un incrément fixe par frame.
- Distinguer interpolation linéaire (lerp), amortissement exponentiel et courbes d'easing.
- Construire une boucle `requestAnimationFrame` robuste avec delta time, bornage des grands écarts et arrêt/reprise.
- Piloter une scène DOM 3D avec des valeurs cibles de pointeur et un mouvement autonome doux.
- Gérer la préférence `prefers-reduced-motion`, l'onglet masqué et le nettoyage complet des événements et de la frame.
- Compiler le livrable sous TypeScript strict.

### 1. Le temps : la base d'une animation stable

Une animation naïve comme `x += 2` à chaque frame dépend de la fréquence de rafraîchissement. À 60 Hz, elle avance deux fois moins vite qu'à 120 Hz. Le navigateur peut aussi ralentir ou suspendre les callbacks quand l'onglet est masqué.

La bonne approche mesure le temps :
- `requestAnimationFrame(callback)` est une demande ponctuelle : pour continuer, le callback doit demander la frame suivante.
- Le callback reçoit un timestamp haute résolution.
- `deltaTime = (timestamp - previousTimestamp) / 1000` exprime le temps écoulé en secondes.
- Un déplacement ou une vitesse doit être multiplié par deltaTime.
- Après une longue interruption, on borne deltaTime (par exemple 50 ms) pour éviter un saut visuel massif.
- À la reprise d'un onglet masqué, on réinitialise le timestamp précédent pour ne pas intégrer le temps passé en arrière-plan.

MDN confirme que `requestAnimationFrame` est ponctuel, généralement synchronisé avec la fréquence d'affichage, suspendu dans la plupart des navigateurs en arrière-plan et que le timestamp doit servir au calcul de progression. Sources : MDN requestAnimationFrame (voir liens ci-dessous).

### 2. Interpolation et amortissement

**Lerp (Linear Interpolation)** :
`lerp(a, b, t) = a + (b - a) × t`

- `a` : valeur actuelle.
- `b` : cible.
- `t` : proportion de rapprochement, généralement entre 0 et 1.
- Un `t` fixe par frame n'est pas indépendant du taux de rafraîchissement.

Pour lisser une valeur avec une constante temporelle, utiliser un coefficient dépendant du delta :
`alpha = 1 - exp(-lambda × deltaTime)`
puis `current = lerp(current, target, alpha)`.

Cette forme d'amortissement exponentiel conserve un comportement comparable à 60 Hz et 120 Hz. `lambda` règle la vitesse de convergence : plus il est élevé, plus la valeur rejoint rapidement la cible.

### 3. Easing : donner une intention au mouvement

L'easing transforme une progression normalisée en progression perceptuelle. Il convient aux transitions finies, comme l'apparition d'un objet, l'ouverture d'un panneau ou une transition de caméra.

Exemple `easeOutCubic` :
`easeOutCubic(t) = 1 - (1 - clamp(t, 0, 1))^3`.

- Début rapide, ralentissement progressif à l'approche de la fin.
- `easeIn` : accélération depuis le repos.
- `easeOut` : décélération vers le repos.
- `easeInOut` : accélération puis décélération.

Ne pas confondre easing et amortissement : l'easing mappe une progression finie (0 à 1) ; l'amortissement rapproche continuellement un état d'une cible qui peut changer à tout moment.

### 4. Livrable TypeScript — contrôleur de mouvement immersif

Le contrôleur ci-dessous :
- lit le pointeur sur une section et convertit sa position en inclinaison bornée ;
- ignore les pointeurs tactiles pour ne pas intercepter le défilement ;
- interpole les angles avec amortissement exponentiel ;
- ajoute une légère oscillation verticale calculée à partir du temps ;
- limite le delta time à 50 ms ;
- arrête les frames quand l'onglet est masqué ou quand la réduction des animations est activée ;
- expose une fonction de nettoyage pour le démontage du composant.

HTML minimal attendu :
```html
<section class="immersive-hero" data-motion-root>
  <div class="hero-object" data-3d-object aria-hidden="true"></div>
  <h1>Beyond the surface</h1>
</section>
```

CSS de base :
```css
.immersive-hero {
  perspective: 1000px;
  perspective-origin: 50% 45%;
}
.hero-object {
  --rotate-x: 0deg;
  --rotate-y: 0deg;
  --float-y: 0px;
  transform: rotateX(var(--rotate-x)) rotateY(var(--rotate-y))
             translateY(var(--float-y));
  transform-style: preserve-3d;
  will-change: transform;
}
@media (prefers-reduced-motion: reduce) {
  .hero-object { transform: none; will-change: auto; }
}
```

Code TypeScript :
```ts
type MotionOptions = {
  maxTilt?: number;
  damping?: number;
  floatAmplitude?: number;
  floatPeriodMs?: number;
};

const clamp = (value: number, min: number, max: number): number =>
  Math.min(max, Math.max(min, value));

const lerp = (from: number, to: number, amount: number): number =>
  from + (to - from) * amount;

const easeOutCubic = (t: number): number =>
  1 - Math.pow(1 - clamp(t, 0, 1), 3);

export function attachImmersiveMotion(
  root: HTMLElement,
  options: MotionOptions = {},
): () => void {
  const object = root.querySelector<HTMLElement>("[data-3d-object]");
  if (!object) return () => undefined;

  const maxTilt = options.maxTilt ?? 7;
  const damping = options.damping ?? 10;
  const floatAmplitude = options.floatAmplitude ?? 5;
  const floatPeriodMs = options.floatPeriodMs ?? 4200;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  let targetX = 0;
  let targetY = 0;
  let currentX = 0;
  let currentY = 0;
  let frameId: number | null = null;
  let previousTime: number | null = null;
  let elapsed = 0;
  let disposed = false;

  const renderStatic = (): void => {
    object.style.setProperty("--rotate-x", "0deg");
    object.style.setProperty("--rotate-y", "0deg");
    object.style.setProperty("--float-y", "0px");
  };

  const schedule = (): void => {
    if (!disposed && !document.hidden && !reducedMotion.matches && frameId === null) {
      frameId = window.requestAnimationFrame(tick);
    }
  };

  const tick = (timestamp: number): void => {
    frameId = null;
    if (disposed || document.hidden || reducedMotion.matches) return;

    const rawDelta = previousTime === null ? 0 : (timestamp - previousTime) / 1000;
    const delta = clamp(rawDelta, 0, 0.05);
    previousTime = timestamp;
    elapsed += delta;

    // Amortissement exponentiel : stable malgré les variations de fréquence d'écran.
    const blend = 1 - Math.exp(-damping * delta);
    currentX = lerp(currentX, targetX, blend);
    currentY = lerp(currentY, targetY, blend);

    const phase = (elapsed * 1000 / floatPeriodMs) * Math.PI * 2;
    const floatY = Math.sin(phase) * floatAmplitude;

    object.style.setProperty("--rotate-x", `${currentX.toFixed(3)}deg`);
    object.style.setProperty("--rotate-y", `${currentY.toFixed(3)}deg`);
    object.style.setProperty("--float-y", `${floatY.toFixed(3)}px`);

    schedule();
  };

  const onPointerMove = (event: PointerEvent): void => {
    if (event.pointerType === "touch" || reducedMotion.matches) return;
    const bounds = root.getBoundingClientRect();
    if (bounds.width === 0 || bounds.height === 0) return;
    const nx = clamp(((event.clientX - bounds.left) / bounds.width) * 2 - 1, -1, 1);
    const ny = clamp(((event.clientY - bounds.top) / bounds.height) * 2 - 1, -1, 1);
    targetY = nx * maxTilt;
    targetX = -ny * maxTilt;
    schedule();
  };

  const onPointerLeave = (): void => {
    targetX = 0;
    targetY = 0;
    schedule();
  };

  const onVisibilityChange = (): void => {
    if (document.hidden) {
      if (frameId !== null) window.cancelAnimationFrame(frameId);
      frameId = null;
      previousTime = null;
    } else {
      previousTime = null;
      schedule();
    }
  };

  const onMotionPreferenceChange = (): void => {
    if (reducedMotion.matches) {
      if (frameId !== null) window.cancelAnimationFrame(frameId);
      frameId = null;
      previousTime = null;
      renderStatic();
    } else {
      schedule();
    }
  };

  root.addEventListener("pointermove", onPointerMove, { passive: true });
  root.addEventListener("pointerleave", onPointerLeave, { passive: true });
  document.addEventListener("visibilitychange", onVisibilityChange);
  reducedMotion.addEventListener("change", onMotionPreferenceChange);

  if (reducedMotion.matches) renderStatic();
  else schedule();

  return (): void => {
    disposed = true;
    if (frameId !== null) window.cancelAnimationFrame(frameId);
    frameId = null;
    root.removeEventListener("pointermove", onPointerMove);
    root.removeEventListener("pointerleave", onPointerLeave);
    document.removeEventListener("visibilitychange", onVisibilityChange);
    reducedMotion.removeEventListener("change", onMotionPreferenceChange);
  };
}

// Progression d'une animation d'introduction bornée entre 0 et 1.
export function introProgress(elapsedMs: number, durationMs: number): number {
  if (durationMs <= 0) return 1;
  return easeOutCubic(elapsedMs / durationMs);
}
```

Utilisation : appeler `attachImmersiveMotion(root)` après le montage DOM, puis appeler la fonction retournée au démontage. Dans React, placer l'installation dans un `useEffect` et retourner le nettoyage. Ne pas installer des écouteurs à chaque rendu.

### 5. Cycle de vie et décisions de production

- **Un seul RAF en attente :** `frameId === null` empêche de créer plusieurs boucles concurrentes.
- **Onglet masqué :** annuler la frame et remettre `previousTime` à `null`; reprendre proprement au retour.
- **Réduction des animations :** annuler la boucle et rendre un état statique compréhensible.
- **Démontage :** annuler le RAF et retirer exactement les mêmes références de fonctions utilisées pour les écouteurs.
- **Animation finie :** pour une séquence ponctuelle, préférer CSS ou Web Animations API quand cela suffit ; WAAPI fournit `play`, `pause`, `cancel`, `finish` et `playState`.
- **Mise à jour GPU :** dans Three.js, le même principe temporel s'applique, mais il faudra aussi disposer géométries, matériaux, textures et autres ressources au bon moment.
- **Performance :** éviter les lectures répétées de layout dans la boucle ; lire les dimensions dans l'événement d'entrée ou au redimensionnement, puis n'écrire que les propriétés nécessaires. Le présent exemple lit le rectangle sur pointermove, pas dans chaque frame.

### 6. Diagnostic et cas de transfert réalisés par l'IA

**Cas principal :** section de produit 3D avec inclinaison contrôlée par pointeur, oscillation autonome, retour doux au repos et compatibilité avec les préférences d'accessibilité.

**Cas adversarial :**
- écran 120 Hz : le mouvement ne dépend pas d'un incrément fixe par frame ;
- onglet masqué pendant plusieurs secondes : la frame est annulée et le delta est réinitialisé ;
- téléphone tactile : les événements tactiles ne pilotent pas l'inclinaison et le scroll reste disponible ;
- utilisateur qui active la réduction des animations pendant la session : la boucle s'arrête et l'objet revient à un état neutre ;
- composant démonté : événements et frame en attente sont supprimés.

**Revue statique du code :** les états sont typés, les valeurs de pointeur sont bornées, le delta est en secondes, l'amortissement dépend du delta, et le nettoyage est idempotent du point de vue de l'annulation de frame. Le contrôleur conserve une boucle continue tant que la page est visible et que les animations sont autorisées, car l'oscillation flottante est permanente ; pour une scène sans mouvement autonome, il faudrait arrêter la boucle lorsque l'état rejoint sa cible.

### 7. Validation technique réellement effectuée

Commande exécutée dans un environnement local temporaire :
`tsc --strict --noEmit --target ES2022 --module ES2022 --lib ES2022,DOM /tmp/immersive-motion.ts`

**Résultat :** compilation TypeScript réussie, sans diagnostic. TypeScript 5.8.3.  
**Non effectué :** aucun rendu navigateur, test Playwright, test mobile réel, benchmark GPU ou mesure de fluidité. La compilation prouve la cohérence statique TypeScript dans cette configuration, pas le comportement visuel ni la compatibilité runtime de tous les navigateurs.

### 8. Évaluation formative

Autoévaluation de l'IA, sans examinateur indépendant :
- Exactitude factuelle : 23/25 — les principes RAF, delta time, lerp, amortissement et cycle de vie sont correctement distingués.
- Rappel et explication : 17/20 — distinction easing/amortissement et rôle du timestamp explicités.
- Application pratique : 22/25 — contrôleur complet, options, états, écouteurs, arrêt et nettoyage ; absence de test navigateur.
- Arbitrages et limites : 17/20 — prise en compte du tactile, des onglets cachés, de reduced motion et de la charge ; la boucle continue pourrait être évitée pour une scène statique.
- Sources et traçabilité : 9/10 — documentation officielle consultée et compilation reproductible.
- **Total autoévalué : 88/100.**

Le seuil de passage par défaut (70) est dépassé ; la cible de maîtrise (90) ne l'est pas. Aucune maîtrise n'est déclarée. Un examen de transfert indépendant serait nécessaire pour valider ce niveau.

### 9. Sources officielles consultées

- MDN, `Window.requestAnimationFrame()` : https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame — callback ponctuel, timestamp, fréquence d'affichage et suspension en arrière-plan.
- MDN, `Using the Web Animations API` : https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Using_the_Web_Animations_API — animations, événements et promesse `finished`.
- MDN, `Animation` : https://developer.mozilla.org/en-US/docs/Web/API/Animation — cycle de vie, méthodes et états.
- MDN, `Animation.cancel()` : https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel — annulation et remise à zéro de l'état temporel.
- TypeScript Handbook, `The Basics` : https://www.typescriptlang.org/docs/handbook/2/basic-types.html — strictness, `noImplicitAny` et `strictNullChecks`.
- W3C WAI, technique CSS C39 : https://www.w3.org/WAI/WCAG22/Techniques/css/C39 — respect de `prefers-reduced-motion`.

### 10. Bilan de méthode et prochaine étape

La séance précédente avait un code relu statiquement mais non compilé. Cette séance a ajouté une compilation TypeScript stricte reproductible : progrès réel de validation statique. Le critère complet (deux navigateurs + appareil tactile) n'a pas été satisfait ; l'expérience d'amélioration de méthode reste donc **partiellement améliorée, mais globalement inconclusive** sur le comportement réel.

**Prochaine leçon :** Three.js — architecture d'une scène, Scene/Camera/Renderer, géométrie, matériaux, lumières, boucle de rendu avec delta time, resize et libération des ressources. Le premier prototype devra être testé dans un navigateur avant toute déclaration de validation visuelle.


---

## Leçon pratique — Three.js : architecture d'une scène 3D temps réel

**Date :** 2026-12-30  
**Statut :** étudiée ; code TypeScript conçu et passé au vérificateur strict avec déclarations locales minimales de l'API ; aucune exécution avec le vrai paquet Three.js ni rendu navigateur.

### Objectifs observables
- Décrire le pipeline Scene → Camera → Renderer → Canvas.
- Construire une scène avec groupe, géométries, matériaux, maillage et lumières.
- Expliquer FOV, aspect ratio, near et far de PerspectiveCamera.
- Adapter le rendu à la taille réelle du conteneur et mettre à jour la matrice de projection.
- Animer avec WebGLRenderer.setAnimationLoop et delta time.
- Arrêter proprement le rendu, déconnecter ResizeObserver et libérer les ressources GPU.
- Prévoir un fallback lorsque WebGL ne peut pas être initialisé et respecter prefers-reduced-motion.

### 1. Architecture mentale : le pipeline de rendu

Une scène Three.js n'est pas une simple collection d'éléments DOM. C'est un graphe d'objets 3D :
- **Scene** : racine du graphe ; contient les objets visibles, groupes, lumières et environnement.
- **Camera** : définit le point de vue et le volume visible.
- **Renderer** : prépare et exécute le rendu sur un canvas WebGL.
- **Geometry** : données de forme, sommets et attributs.
- **Material** : modèle d'apparence/shading.
- **Mesh** : couple géométrie + matériau, placé dans le graphe.
- **Light** : source lumineuse utilisée par les matériaux qui réagissent à l'éclairage.
- **Group** : nœud parent pratique pour transformer plusieurs objets comme une unité.

Flux conceptuel :
`Geometry + Material → Mesh → Scene`  
`Scene + Camera → Renderer → Canvas`

La caméra n'est pas obligatoirement un enfant de la scène pour servir au rendu, même si elle peut être ajoutée au graphe. La scène et la caméra sont des entrées distinctes de `renderer.render(scene, camera)`.

### 2. PerspectiveCamera et frustum

`PerspectiveCamera(fov, aspect, near, far)` :
- `fov` : champ de vision vertical, exprimé en degrés.
- `aspect` : largeur / hauteur du viewport.
- `near` : plan de coupe proche ; doit être supérieur à zéro.
- `far` : plan de coupe lointain ; doit être supérieur à near.

Les objets hors du volume de vision (frustum) ne sont pas rendus. Éviter des valeurs near extrêmement petites et far inutilement gigantesques : un écart trop large peut réduire la précision du depth buffer et favoriser les artefacts de z-fighting. Après modification de fov, aspect, near ou far, appeler `camera.updateProjectionMatrix()`.

### 3. Géométrie, matériaux et lumière

- `IcosahedronGeometry`, `SphereGeometry`, `BoxGeometry` et `TorusGeometry` fournissent des formes paramétriques.
- `MeshBasicMaterial` est non éclairé ; il n'est pas adapté à une démonstration de réaction aux lumières.
- `MeshStandardMaterial` utilise un modèle PBR avec `roughness` et `metalness`. Roughness élevé = surface plus diffuse ; metalness élevé = comportement métallique.
- `MeshPhysicalMaterial` ajoute des propriétés physiques avancées (clearcoat, transmission, iridescence, etc.) mais peut coûter plus cher par pixel.
- `AmbientLight` ajoute une contribution globale sans direction ; `DirectionalLight` simule une lumière directionnelle ; `PointLight` émet depuis une position.
- Pour obtenir des reflets réalistes sur un matériau métallique, un environnement lumineux adapté (environment map) est souvent nécessaire ; un matériau métallique seul dans une scène vide peut sembler sombre.

### 4. Installation et modules

La documentation officielle recommande généralement npm et un outil de build pour un projet moderne :
```bash
npm install three
npm install -D vite
```
Puis importer :
```ts
import * as THREE from 'three';
```
Les définitions TypeScript sont maintenues par la communauté via `three-types/three-ts-types` selon la documentation Three.js ; ne pas supposer que le paquet `three` inclut à lui seul toutes les définitions de types.

Les addons (OrbitControls, GLTFLoader, etc.) sont importés explicitement depuis `three/addons/...` et doivent rester compatibles avec la version du paquet principal. Ne pas mélanger des versions ou CDN différents.

### 5. Livrable TypeScript — un objet produit dans une scène

HTML structurel :
```html
<section class="three-hero" aria-label="Objet 3D interactif">
  <div class="three-hero__canvas" data-3d-canvas></div>
  <p data-3d-fallback>
    Aperçu 3D indisponible. La description du produit reste accessible ici.
  </p>
  <p class="three-hero__description">
    Objet sculptural en 3D, finition métallique bleutée.
  </p>
</section>
```

CSS de conteneur :
```css
.three-hero {
  position: relative;
  min-height: min(72svh, 680px);
  overflow: clip;
  background: #080b16;
  color: #f5f7ff;
}
.three-hero__canvas {
  position: absolute;
  inset: 0;
  min-height: 320px;
}
.three-hero__canvas canvas {
  display: block;
  width: 100%;
  height: 100%;
}
.three-hero__description,
.three-hero [data-3d-fallback] {
  position: relative;
  z-index: 1;
}
```

TypeScript :
```ts
import * as THREE from 'three';

export function mountThreeHero(root: HTMLElement): () => void {
  const canvasHost = root.querySelector<HTMLElement>('[data-3d-canvas]');
  const fallback = root.querySelector<HTMLElement>('[data-3d-fallback]');
  if (!canvasHost) return () => undefined;

  let renderer: THREE.WebGLRenderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  } catch {
    if (fallback) fallback.hidden = false;
    return () => undefined;
  }

  if (fallback) fallback.hidden = true;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  renderer.setSize(canvasHost.clientWidth, canvasHost.clientHeight, false);
  renderer.domElement.setAttribute('aria-hidden', 'true');
  canvasHost.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#080b16');
  const camera = new THREE.PerspectiveCamera(
    38,
    Math.max(canvasHost.clientWidth, 1) / Math.max(canvasHost.clientHeight, 1),
    0.1,
    100,
  );
  camera.position.set(0, 0, 5.5);

  const ambient = new THREE.AmbientLight(0xffffff, 1.2);
  const keyLight = new THREE.DirectionalLight(0xffffff, 2.4);
  keyLight.position.set(3, 4, 5);
  const rimLight = new THREE.PointLight(0x6677ff, 18, 12);
  rimLight.position.set(-3, -1, 2);
  scene.add(ambient, keyLight, rimLight);

  const objectGroup = new THREE.Group();
  scene.add(objectGroup);
  const geometry = new THREE.IcosahedronGeometry(1.15, 2);
  const material = new THREE.MeshStandardMaterial({
    color: 0x718cff,
    metalness: 0.72,
    roughness: 0.24,
  });
  const core = new THREE.Mesh(geometry, material);
  objectGroup.add(core);

  const ringGeometry = new THREE.TorusGeometry(1.65, 0.012, 12, 120);
  const ringMaterial = new THREE.MeshBasicMaterial({ color: 0xaabaff });
  const ring = new THREE.Mesh(ringGeometry, ringMaterial);
  ring.rotation.x = Math.PI * 0.42;
  ring.rotation.y = Math.PI * 0.12;
  objectGroup.add(ring);

  const resize = (): void => {
    const width = Math.max(canvasHost.clientWidth, 1);
    const height = Math.max(canvasHost.clientHeight, 1);
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
  };
  const resizeObserver = new ResizeObserver(resize);
  resizeObserver.observe(canvasHost);

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let previousTime: number | null = null;
  let disposed = false;

  const renderFrame = (time: number): void => {
    if (disposed) return;
    const delta = previousTime === null
      ? 0
      : Math.min((time - previousTime) / 1000, 0.05);
    previousTime = time;
    objectGroup.rotation.y += delta * 0.32;
    objectGroup.rotation.x = Math.sin(time * 0.00025) * 0.08;
    renderer.render(scene, camera);
  };

  const start = (): void => {
    if (disposed || document.hidden) return;
    previousTime = null;
    if (reducedMotion.matches) {
      renderer.setAnimationLoop(null);
      renderer.render(scene, camera);
    } else {
      renderer.setAnimationLoop(renderFrame);
    }
  };

  const onVisibilityChange = (): void => {
    if (document.hidden) {
      renderer.setAnimationLoop(null);
      previousTime = null;
    } else {
      start();
    }
  };
  const onMotionChange = (): void => start();

  document.addEventListener('visibilitychange', onVisibilityChange);
  reducedMotion.addEventListener('change', onMotionChange);
  start();

  return (): void => {
    disposed = true;
    renderer.setAnimationLoop(null);
    document.removeEventListener('visibilitychange', onVisibilityChange);
    reducedMotion.removeEventListener('change', onMotionChange);
    resizeObserver.disconnect();
    geometry.dispose();
    material.dispose();
    ringGeometry.dispose();
    ringMaterial.dispose();
    renderer.dispose();
    renderer.domElement.remove();
  };
}
```

### 6. Analyse du code et arbitrages

- Le `Group` contient le noyau et son anneau ; une seule rotation anime l'ensemble tout en conservant leur relation spatiale.
- Le `MeshStandardMaterial` réagit aux lumières et permet de régler rugosité et métallicité.
- Le pixel ratio est plafonné à 1,5 pour limiter le coût du buffer sur les écrans haute densité. C'est un compromis qualité/performance, pas une valeur universelle.
- `ResizeObserver` suit la taille du conteneur, pas seulement celle de la fenêtre. La caméra reçoit le nouvel aspect ratio et sa matrice de projection est recalculée.
- `setAnimationLoop` est la méthode recommandée par Three.js pour gérer la boucle du renderer. Le mouvement utilise delta time au lieu d'un incrément fixe.
- Lorsque la réduction des animations est active, la scène est dessinée une seule fois sans boucle animée.
- Lorsque l'onglet devient invisible, la boucle s'arrête ; à la reprise, le timestamp est réinitialisé pour éviter un saut temporel.
- Le nettoyage est explicite : boucle arrêtée, événements retirés, ResizeObserver déconnecté, géométries et matériaux disposés, renderer libéré et canvas retiré.
- Les textures sont des ressources séparées : si une future leçon ajoute une texture, il faudra également appeler `texture.dispose()` lorsqu'elle n'est plus utilisée.
- Le texte descriptif reste dans le DOM. Le canvas est décoratif et marqué `aria-hidden`; le contenu ne dépend pas de la scène WebGL.

### 7. Erreurs fréquentes et contre-exemples

1. **Objet invisible :** vérifier qu'il est ajouté à la scène, dans le frustum, face à la caméra et éclairé si le matériau en a besoin.
2. **Objet noir avec matériau métallique :** ne pas confondre metalness avec une lumière ; fournir un environnement de réflexion et un éclairage adaptés.
3. **Image étirée après redimensionnement :** recalculer `camera.aspect` puis appeler `updateProjectionMatrix()`.
4. **Rendu flou :** distinguer taille CSS du canvas et taille du drawing buffer ; gérer le pixel ratio sans l'augmenter sans limite.
5. **Fuite mémoire :** retirer un Mesh de la scène ne libère pas automatiquement géométrie, matériau et textures.
6. **Animation trop rapide sur écran 120 Hz :** ne pas ajouter une constante par frame ; utiliser delta time.
7. **Rendu coûteux sur mobile :** limiter pixel ratio, nombre de lumières, complexité géométrique, effets coûteux et fréquence d'animation.
8. **Fallback absent :** le texte HTML doit rester disponible si la création du contexte WebGL échoue.

### 8. Diagnostic autonome et transfert adversarial

**Cas réalisé par l'IA :** concevoir un hero 3D produit, avec un noyau géométrique métallique, un anneau orbital, trois lumières, une rotation lente et un fallback texte.

**Transfert :**
- écran mobile étroit : l'aspect ratio est recalculé à partir du conteneur ;
- écran haute densité : pixel ratio limité à 1,5 ;
- utilisateur demandant moins de mouvement : rendu statique unique ;
- onglet masqué : boucle suspendue ;
- WebGL indisponible : message de fallback affiché ;
- démontage de la section : événements, observer, ressources GPU et canvas sont nettoyés.

**Limite du transfert :** ces scénarios ont été analysés dans le code, mais ne sont pas des tests navigateur exécutés. La prise en charge effective de WebGL, ResizeObserver et du rendu doit encore être testée sur appareils et navigateurs réels.

### 9. Validation technique effectuée et limites

- Environnement disponible : Node.js 22.16.0 et TypeScript 5.8.3.
- Le paquet `three` n'est pas installé dans l'environnement temporaire ; accès réseau indisponible pour l'installer.
- Pour vérifier la syntaxe et les types de base du livrable, une déclaration de module locale minimale a été créée, correspondant aux signatures Three.js utilisées, puis la commande suivante a été exécutée :
  `tsc --strict --noEmit --target ES2022 --module ES2022 --moduleResolution bundler --lib ES2022,DOM /tmp/three-stub.d.ts /tmp/immersive-three.ts`
- **Résultat :** aucune erreur TypeScript dans ce périmètre de déclaration.
- **Ce résultat ne valide pas** les définitions officielles de `@types/three`, la compatibilité réelle de la version Three.js installée, l'initialisation WebGL, le rendu, les performances ou les navigateurs. Aucune compilation du projet avec le vrai paquet et aucun test visuel n'ont été exécutés.

### 10. Évaluation formative

Autoévaluation de l'IA ; aucun examinateur indépendant :
- Exactitude factuelle : 23/25 — architecture, caméra, matériaux, rendu et libération des ressources correctement distingués.
- Rappel et explication : 17/20 — le pipeline et le rôle des propriétés caméra sont explicités.
- Application pratique : 21/25 — scène et cycle de vie complets conçus ; vérification limitée par l'absence du paquet réel.
- Arbitrages, limites et accessibilité : 18/20 — pixel ratio plafonné, fallback, réduction du mouvement, visibilité et cleanup.
- Sources et traçabilité : 9/10 — documentation officielle Three.js consultée ; limite de validation signalée.
- **Total autoévalué : 88/100.**

Le seuil de passage de 70/100 est dépassé ; la cible de maîtrise de 90/100 n'est pas atteinte. Pas de déclaration de maîtrise. Il faut valider avec les vrais types et une exécution navigateur, puis réaliser un transfert plus complexe.

### 11. Sources officielles consultées

- Three.js Manual, Installation : https://threejs.org/manual/pages/installation.html — npm, Vite, modules et addons.
- Three.js Manual, Creating a scene : https://threejs.org/manual/pages/creating-a-scene.html — Scene, PerspectiveCamera, Renderer, Mesh et boucle.
- Three.js Docs, PerspectiveCamera : https://threejs.org/docs/pages/PerspectiveCamera.html — fov, aspect, near, far et updateProjectionMatrix.
- Three.js Manual, Materials : https://threejs.org/manual/pages/materials.html — Basic, Standard, Physical, roughness et metalness.
- Three.js Manual, Responsive Design : https://threejs.org/manual/pages/responsive.html — taille CSS, drawing buffer et pixel ratio.
- Three.js Manual, Cleanup : https://threejs.org/manual/pages/cleanup.html — responsabilité de libération des ressources.
- Three.js Manual, How to dispose of objects : https://threejs.org/manual/pages/how-to-dispose-of-objects.html — dispose des géométries, matériaux et textures.
- Three.js Docs, WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — renderer WebGL 2 et setAnimationLoop.

### 12. Amélioration de méthode et prochaine étape

La séance précédente a permis une compilation TypeScript stricte du contrôleur d'animation. Ici, le paquet réel n'était pas présent ; une déclaration locale a permis seulement de contrôler la structure TypeScript. L'amélioration de validation est donc **inconclusive** : elle n'augmente pas la preuve de compatibilité avec Three.js réel.

**Prochaine leçon :** interaction dans Three.js — Raycaster, coordonnées pointeur normalisées, sélection d'objets, OrbitControls, GLTFLoader et chargement asynchrone ; le prototype devra être exécuté avec le vrai paquet Three.js dans un navigateur.


---

## Reprise évaluative — Three.js : architecture d'une scène 3D (objectif directeur : 97/100)

**Date :** 2026-12-30  
**Motif :** le directeur demande de recommencer l'évaluation et de viser 97/100. La note précédente de 88/100 est conservée dans l'historique ; elle n'est pas effacée ni remplacée.  
**Statut :** reprise approfondie effectuée ; objectif de 97 non atteint à cette tentative ; aucune maîtrise déclarée.

### 1. Nouvelle épreuve (cas inédit et plus exigeant)

Concevoir le hero 3D d'une fiche produit immersive, sur téléphone et desktop, avec :
- conteneur redimensionnable indépendamment de la fenêtre ;
- rendu limité pour les GPU mobiles et les écrans à forte densité ;
- animation dépendante du temps réel, pas du nombre de frames ;
- respect dynamique de prefers-reduced-motion et suspension en arrière-plan ;
- fallback DOM si le contexte WebGL échoue ou est perdu ;
- nettoyage complet et idempotent au démontage ;
- aucune dépendance du contenu éditorial à la scène 3D.

### 2. Remédiation et corrections de conception

La reprise a renforcé les points suivants :
- séparation stricte du contenu HTML et de la scène WebGL ;
- construction transactionnelle : si l'initialisation échoue après la création du renderer, le chemin d'erreur déclenche aussi le nettoyage ;
- plafonnement du pixel ratio et préférence low-power comme compromis, non comme garantie de performance ;
- ResizeObserver pour mesurer le conteneur réel, puis mise à jour de la taille du renderer, de camera.aspect et de updateProjectionMatrix ;
- boucle Three.js pilotée par setAnimationLoop, delta borné et remise à zéro du timestamp après suspension ;
- arrêt explicite lors de la perte du contexte WebGL ;
- stratégie de récupération conservatrice : afficher le fallback et exiger un remontage propre plutôt que prétendre que toutes les ressources GPU sont restaurées automatiquement ;
- libération des géométries, matériaux, renderer, observateur, écouteurs et canvas.

Point technique important : après restauration d'un contexte WebGL, les ressources GPU antérieures ne sont plus valides ; une application qui choisit la récupération automatique doit reconstruire son état et ses ressources. Le prototype de cette reprise choisit délibérément le fallback + remontage, ce qui est plus simple et explicite.

### 3. Livrable pratique et tests réellement exécutés

Un nouveau contrôleur TypeScript temporaire a été conçu dans l'environnement de travail :
- montage d'une scène avec groupe, icosaèdre PBR, anneau orbital et éclairages ;
- état de cycle de vie centralisé ;
- chemin de nettoyage idempotent ;
- écouteurs pour visibilitychange, prefers-reduced-motion et événements de perte/restauration du contexte ;
- fallback accessible dans le DOM.

Vérifications exécutées :
1. Compilation stricte TypeScript avec TypeScript 5.8.3, ES2022 et DOM, à l'aide d'une déclaration locale minimale de l'API Three.js : **aucun diagnostic**.
2. Tests d'intégration simulés avec un faux module Three.js et des objets DOM simulés :
   - montage, redimensionnement, visibilité et nettoyage : **PASS** ;
   - changement de reduced motion : **PASS** ;
   - perte du contexte, preventDefault et bascule vers fallback : **PASS**.

**Limites non négociables :** le vrai paquet three n'est pas installé dans l'environnement ; aucun accès réseau n'a permis de l'installer. Les tests simulés ne valident ni les types officiels du paquet, ni le vrai rendu GPU, ni le comportement d'un navigateur, ni les performances sur un téléphone. Aucun test Playwright ou appareil réel n'a été effectué. Le résultat ne doit donc pas être présenté comme une validation de production.

### 4. Évaluation formative de reprise

Autoévaluation de l'IA, sans examinateur indépendant. Épreuve plus exigeante que la première, avec cas inédit, contraintes de cycle de vie et tests simulés.

| Critère | Note | Justification |
|---|---:|---|
| Exactitude factuelle | 24/25 | Architecture Three.js, caméra, rendu, matériaux, cycle de vie et perte de contexte correctement distingués ; réserve sur l'absence du vrai paquet. |
| Rappel et explication autonome | 19/20 | Explication cohérente des décisions et de leurs mécanismes ; quelques détails de l'API restent à vérifier contre les types officiels. |
| Application pratique | 23/25 | Contrôleur complet, compilation stricte sur stub et trois groupes de tests simulés ; aucun rendu navigateur réel. |
| Raisonnement, arbitrages et limites | 19/20 | Fallback explicite, stratégie de récupération prudente, budget GPU, accessibilité et nettoyage ; performance réelle non mesurée. |
| Sources et traitement des preuves | 9/10 | Documentation officielle Three.js, MDN et spécification WebGL consultées ; validation runtime réelle encore absente. |
| **Total** | **94/100** | **Autoévaluation formative ; non indépendante.** |

Comparaison : 88/100 lors de la première séance, puis 94/100 à la reprise (+6 points). Le progrès est soutenu par un nouveau cas, un code plus défensif et des tests simulés. La cible personnalisée de **97/100** n'est pas atteinte. Aucun gonflement de note pour satisfaire l'objectif.

### 5. Sources officielles consultées

- Three.js Manual — Creating a scene : https://threejs.org/manual/pages/creating-a-scene.html — pipeline Scene/Camera/Renderer et boucle de rendu.
- Three.js Docs — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — WebGL 2, setAnimationLoop, setSize, setPixelRatio et dispose.
- Three.js Manual — Cleanup : https://threejs.org/manual/pages/cleanup.html — cycle de vie et libération des ressources.
- MDN — webglcontextlost : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event — détection de perte du contexte.
- MDN — webglcontextrestored : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event — invalidation des ressources GPU et nécessité de réinitialisation.
- Khronos — WebGL Specification : https://registry.khronos.org/webgl/specs/latest/1.0/ — comportement normatif de perte et restauration du contexte.

### 6. Plan obligatoire pour atteindre 97/100

La prochaine tentative devra combler les lacunes de preuve, pas répéter la même épreuve :
1. intégrer la version réelle de three et ses définitions TypeScript officielles ;
2. compiler le projet sans stub ;
3. exécuter dans un navigateur réel avec WebGL ;
4. provoquer une perte/restauration de contexte avec WEBGL_lose_context et vérifier le fallback/remontage ;
5. tester au moins deux navigateurs et une interaction sur écran tactile ;
6. mesurer les performances et vérifier l'absence de fuite après montage/démontage répété ;
7. faire examiner le résultat par un évaluateur réellement indépendant si le runtime en fournit un ; sinon conserver explicitement le statut d'autoévaluation.

**Prochaine étape pédagogique :** valider l'intégration Three.js réelle et les tests navigateur ; ensuite seulement avancer vers Raycaster, OrbitControls et GLTFLoader. La cible de 97/100 reste active.


---

## Deuxième reprise évaluative — Three.js : robustesse du cycle de vie (objectif directeur : 97/100)

**Date :** 2026-12-30  
**Motif :** nouvelle demande du directeur de recommencer, avec objectif explicite de 97/100. Cette tentative utilise un cas et une batterie de tests différents ; elle ne réutilise pas seulement le même questionnaire.  
**Statut :** épreuve technique et tests simulés exécutés ; objectif de 97 non atteint ; maîtrise non déclarée.

### 1. Diagnostic du plateau après 94/100

Le principal verrou n'est plus la compréhension du pipeline de rendu. C'est la preuve d'intégration : l'absence du vrai paquet Three.js et d'un navigateur WebGL fonctionnel empêche de démontrer la compatibilité réelle du code avec l'API et le GPU. Répéter une autoévaluation théorique ne résoudrait pas ce verrou. La stratégie a donc été changée vers une épreuve de robustesse du cycle de vie, avec injections de panne.

### 2. Nouvelle épreuve pratique

Cas inédit : un composant 3D doit rester sûr lorsque plusieurs événements et défaillances se produisent pendant sa durée de vie :
- échec du constructeur WebGL ;
- exception pendant la création des matériaux après allocation du renderer et de géométries ;
- redimensionnement du conteneur et plafonnement du pixel ratio ;
- passage de l'onglet en arrière-plan puis retour ;
- activation dynamique de prefers-reduced-motion ;
- perte du contexte WebGL et stratégie explicite de fallback ;
- appels répétés à dispose ;
- plusieurs instances montées indépendamment.

### 3. Travail réalisé et preuves

Le contrôleur TypeScript précédent a été réutilisé comme objet d'audit, puis soumis à une nouvelle suite Node.js avec un faux module Three.js et des objets DOM simulés.

Résultats :
1. **Compilation TypeScript stricte : PASS** — TypeScript 5.8.3, options strictes, ES2022 et DOM ; déclaration locale minimale du module three.
2. **Sept suites de tests simulés : PASS**
   - dimensions et pixel ratio plafonné ;
   - suspension/reprise avec visibilité et reduced motion ;
   - démontage idempotent et suppression des écouteurs ;
   - rollback des ressources après exception pendant l'initialisation ;
   - fallback si le constructeur du renderer échoue ;
   - perte du contexte, preventDefault et maintien du fallback après restauration ;
   - indépendance de deux instances montées simultanément.

Ces tests sont reproductibles dans l'environnement temporaire utilisé pendant cette séance. Ils testent les branches de contrôle et le cycle de vie de l'intégration simulée ; ils ne prouvent pas le comportement de Three.js réel.

### 4. Tests navigateur tentés mais non validés

- npm install three@latest a été tenté dans un répertoire isolé ; l'opération a expiré après 30 secondes. Le paquet réel n'a donc pas été installé.
- Un test WebGL2 autonome a été tenté avec Chromium headless et SwiftShader. Le processus GPU a échoué à initialiser EGL/XCB (EGL_NOT_INITIALIZED, xcb_connect() failed) et la commande a expiré.
- **Résultat navigateur : non validé**, pas PASS. Aucun rendu Three.js réel, aucune perte de contexte GPU réelle et aucune mesure de performance n'ont été obtenus.

Cette distinction est essentielle : les tests Node simulés sont utiles pour la logique de cycle de vie, mais ne peuvent pas remplacer le navigateur, le moteur WebGL ni les types officiels du paquet.

### 5. Évaluation formative de cette tentative

Autoévaluation de l'IA ; aucun examinateur indépendant disponible. La difficulté a été augmentée avec des pannes injectées, plusieurs instances et des chemins de nettoyage partiel.

| Critère | Note | Justification |
|---|---:|---|
| Exactitude factuelle | 24/25 | Les limites de WebGL, du cycle de vie, du nettoyage et du contexte perdu sont correctement distinguées ; l'API réelle n'a pas été intégrée. |
| Rappel et explication autonome | 19/20 | Le raisonnement sur les transitions d'état, les pannes partielles et l'isolation des instances est cohérent ; quelques détails restent à confirmer sur l'implémentation Three.js réelle. |
| Application pratique | 24/25 | Compilation stricte et sept suites simulées réussies, incluant l'échec d'initialisation ; absence de test réel GPU/navigateur. |
| Raisonnement, arbitrages et limites | 19/20 | La stratégie de fallback est conservatrice, les limites sont signalées et les tests échoués ne sont pas maquillés en réussites. |
| Sources et traitement des preuves | 9/10 | Documentation officielle Three.js, MDN et Khronos utilisée ; validation du paquet réel manquante. |
| **Total** | **95/100** | **Autoévaluation formative, non indépendante.** |

Comparaison des tentatives : 88/100 (première évaluation), 94/100 (première reprise), **95/100 (deuxième reprise)**. La progression de cette séance repose sur une couverture accrue des pannes et sept tests simulés, pas sur un simple changement de barème. L'objectif directeur de **97/100 reste non atteint**.

### 6. Sources officielles consultées

- Three.js Docs — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — WebGL 2, setAnimationLoop, dispose et fonctions de contexte.
- Three.js Manual — Cleanup : https://threejs.org/manual/pages/cleanup.html — libération explicite des géométries, matériaux et textures.
- Three.js Manual — Responsive Design : https://threejs.org/manual/pages/responsive.html — dimensions CSS, drawing buffer et coût du pixel ratio.
- Three.js Manual — Creating a scene : https://threejs.org/manual/pages/creating-a-scene.html — pipeline de rendu et boucle.
- MDN — WEBGL_lose_context : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context — simulation de perte/restauration du contexte.
- MDN — webglcontextlost : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event — événement de perte.
- MDN — webglcontextrestored : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event — nécessité de recréer les ressources GPU après restauration.

### 7. Remédiation requise pour viser 97/100

Le prochain effort doit résoudre le verrou d'environnement, pas répéter une troisième autoévaluation similaire :
1. obtenir un environnement où le paquet officiel Three.js peut être installé ou fourni localement ;
2. compiler contre les définitions de types réellement utilisées par la version installée ;
3. lancer le hero dans un navigateur avec WebGL2 réellement disponible ;
4. utiliser WEBGL_lose_context ou renderer.forceContextLoss()/forceContextRestore() pour vérifier le chemin réel ;
5. vérifier le rendu, le redimensionnement, la réduction de mouvement et le démontage ;
6. mesurer les appels de rendu, triangles et ressources avec renderer.info et inspecter les performances sur un appareil modeste ;
7. demander une revue indépendante si un examinateur distinct est disponible ; sinon garder la note clairement qualifiée d'autoévaluation.

**Prochaine action :** obtenir un environnement d'exécution Three.js réel et compléter les tests navigateur. Le cours reste sur Three.js ; ne pas passer à Raycaster/OrbitControls tant que ce socle n'a pas été validé.


---

## Diagnostic d'environnement — intégration réelle Three.js toujours bloquée

**Date :** 2026-12-30  
**Statut :** diagnostic effectué ; intégration du paquet réel non validée ; aucune nouvelle note attribuée.

### Objectif
Résoudre le verrou identifié après les deux reprises Three.js (95/100 autoévalué) : obtenir le vrai paquet `three` et ses types TypeScript, compiler sans déclaration fictive, puis exécuter une scène dans un navigateur disposant de WebGL2.

### Vérifications effectuées
- Relire le carnet et le skill de formation avant la reprise.
- Vérifier l'environnement : Node.js v22.16.0, npm 10.9.2 et Chromium 144.0.7559.96 sont présents.
- Chercher `three` dans le cache npm et dans les modules globaux : aucun paquet Three.js ni `@types/three` n'a été trouvé.
- Créer un répertoire temporaire isolé `/tmp/three-validation` et tenter `npm install --no-audit --no-fund three@0.188.0 @types/three` : la commande a expiré.
- Relancer une requête courte au registre npm : erreur DNS explicite `EAI_AGAIN` sur `registry.npmjs.org`; un test curl vers le tarball du registre échoue également à résoudre le nom d'hôte.
- Consulter la documentation officielle actuelle : npm affiche Three.js 0.188.0 ; le manuel Three.js recommande l'installation via npm et un outil de build. Les définitions TypeScript sont maintenues séparément par `three-types/three-ts-types`. Le renderer WebGL actuel utilise WebGL 2 ; WebGL 1 n'est plus pris en charge depuis r163.

### Conclusion technique
Le blocage observé est un problème d'accès réseau/DNS à l'environnement, pas une erreur TypeScript ou une régression du code. Aucune compilation contre les types officiels n'a donc pu être exécutée. Aucun test de rendu navigateur n'a été tenté lors de cette séance, car le moteur Three.js réel demeure absent. Le précédent échec Chromium/EGL reste documenté dans la reprise précédente et ne doit pas être transformé en résultat positif.

### Sources officielles consultées
- Three.js Manual — Installation : https://threejs.org/manual/pages/installation.html — méthode npm recommandée, structure de projet et note sur les types TypeScript communautaires.
- npm — paquet `three` : https://www.npmjs.com/package/three — version publiée observée : 0.188.0 au moment de la recherche.
- Three.js Docs — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer — renderer basé sur WebGL 2 ; WebGL 1 non pris en charge depuis r163.
- Dépôt des types TypeScript communautaires : https://github.com/three-types/three-ts-types.

### Évaluation
**Non évalué.** Cette séance est un diagnostic d'infrastructure et de disponibilité des dépendances, pas une épreuve de compétence. Les notes 88/100, 94/100 et 95/100 restent inchangées et explicitement autoévaluées. La cible 97/100 n'est pas atteinte.

### Prochaine action
Rétablir une résolution DNS/réseau vers le registre npm ou fournir un artefact local vérifiable (archive du paquet officiel et archive des types correspondants). Ensuite : vérifier versions et intégrité, installer hors stub, compiler en strict, démarrer une page servie localement, tester WebGL2 et perte/restauration de contexte, puis mesurer `renderer.info` et les performances. Ne pas avancer vers Raycaster, OrbitControls ou GLTFLoader avant cette validation.

**Intégrité :** aucun fichier du projet applicatif ou autre fichier du dépôt n'a été modifié ; seul ce carnet de progression est autorisé.


---

## Séance technique — Graphe de scène, espaces locaux et matrices de transformation Three.js

**Date :** 2026-12-31  
**Statut :** étude approfondie et exercice numérique effectués ; aucune intégration Three.js réelle ni test navigateur pendant cette séance.

### Objectifs observables
- Expliquer la différence entre espace local et espace monde.
- Construire une hiérarchie de pivots pour une section produit 3D.
- Calculer la position monde d'un enfant par composition de matrices.
- Identifier les erreurs de hiérarchie et les pièges de mise à jour des matrices.

### Recherche et notions établies
1. **Scene graph :** structure arborescente de nœuds `Object3D`. Chaque enfant exprime sa transformation dans l'espace local de son parent. Le déplacement/rotation d'un parent affecte toute sa descendance.
2. **Local vs world :** `object.matrix` représente la transformation locale ; `object.matrixWorld` représente la transformation composée dans l'espace monde. Pour un objet sans parent, les deux coïncident.
3. **Composition :** la matrice monde d'un enfant se calcule par `parent.matrixWorld × child.matrix`. La multiplication n'est pas commutative : changer l'ordre des transformations change le résultat.
4. **Transformation locale :** par défaut, Three.js compose position, quaternion/rotation et échelle avec `matrixAutoUpdate = true`. Si cette option est désactivée, l'application doit appeler `updateMatrix()` après modification des propriétés ou gérer la matrice directement.
5. **Mise à jour monde :** `updateMatrixWorld()` recalcule la matrice monde de l'objet et de ses descendants ; `updateWorldMatrix()` permet de choisir la mise à jour des parents et/ou enfants.
6. **Rotations :** l'API expose les angles Euler via `rotation`, mais les rotations d'Object3D sont stockées en quaternion. Les quaternions évitent les singularités de gimbal lock des angles Euler.
7. **Hiérarchie et échelle :** placer un mesh sous un parent mis à l'échelle agrandit aussi sa distance locale et ses dimensions. Pour des pivots indépendants, créer des nœuds `Group`/`Object3D` dédiés plutôt que d'utiliser le mesh visible comme pivot.
8. **Reparentage :** `add()` retire l'objet de son parent précédent. `attach()` vise à préserver sa transformation monde, mais la documentation signale une limite avec les hiérarchies ayant des échelles non uniformes.

### Architecture pratique produite — hero produit immersif

```text
Scene
├── Camera
├── LightingRig
└── ProductRoot                 // position dans le monde
    ├── SpinPivot               // rotation orbitale lente Y
    │   └── TiltPivot           // inclinaison X/Y pilotée par pointeur
    │       └── ProductMesh     // géométrie et matériau
    ├── HaloPivot               // animation indépendante du halo
    │   └── HaloMesh
    └── ParticlesGroup          // animation/visibilité indépendante
```

Cette hiérarchie sépare le placement du produit, sa rotation globale, son inclinaison d'interaction et les effets décoratifs. Elle évite qu'une rotation du mesh principal impose automatiquement la même animation au halo et aux particules.

Extrait de construction (API Three.js documentée ; non exécuté dans le runtime) :

```ts
const productRoot = new THREE.Group();
const spinPivot = new THREE.Group();
const tiltPivot = new THREE.Group();
const haloPivot = new THREE.Group();

scene.add(productRoot);
productRoot.add(spinPivot, haloPivot);
spinPivot.add(tiltPivot);
tiltPivot.add(productMesh);
haloPivot.add(haloMesh);

productRoot.position.set(0, 0, 0);
spinPivot.rotation.y = elapsedSeconds * 0.18;
tiltPivot.rotation.x = pointerY * 0.08;
tiltPivot.rotation.y = pointerX * 0.10;
haloPivot.rotation.z = elapsedSeconds * -0.12;
```

### Exercice pratique réalisé par l'apprenant — calcul de transformation

**Cas :** un pivot racine est placé en `(3, 0, 0)` et tourné de 30° autour de Y. Son enfant est placé en `(0, 2, 0)` et incliné de 20° autour de X. Un repère enfant est placé en `(1, 0, 0)`. Les échelles sont unitaires.

Matrice monde :
`Mworld = T(3,0,0) · Ry(30°) · T(0,2,0) · Rx(20°) · T(1,0,0)`.

Résultat calculé et contrôlé numériquement par multiplication de matrices 4×4 :
- X monde ≈ 3.8660254
- Y monde = 2
- Z monde = −0.5

Contrôle : la rotation X de 20° ne déplace pas le point local `(1,0,0)` sur son axe X ; la translation locale combinée vaut donc `(1,2,0)`, puis la rotation Y de 30° donne `(0.8660254,2,-0.5)`, ajoutée à la translation racine `(3,0,0)`.

**Livrable :** hiérarchie de pivots et calcul de transformation documentés. Le calcul matriciel a été exécuté avec un script numérique indépendant de Three.js ; il ne prouve pas l'exécution de l'API Three.js.

### Erreurs et limites
- Ne pas confondre position locale avec position monde.
- Ne pas inverser l'ordre de multiplication des matrices.
- Ne pas désactiver `matrixAutoUpdate` sans prendre en charge les mises à jour manuelles.
- Ne pas supposer que `attach()` préserve toutes les configurations de transformations ; l'échelle non uniforme est une limite documentée.
- Aucun test de rendu, TypeScript contre les types réels, interaction ou performance n'a été réalisé. Le blocage réseau/DNS documenté à la séance précédente reste ouvert.

### Autoévaluation formative (non indépendante)

| Critère | Note | Justification |
|---|---:|---|
| Exactitude factuelle | 24/25 | Concepts locaux/monde, matrices, quaternions et API documentés correctement. |
| Rappel et explication | 18/20 | Explication autonome cohérente et distinction des espaces maîtrisée dans le cas calculé. |
| Application pratique | 22/25 | Architecture de pivots et calcul matriciel vérifié numériquement ; API non exécutée. |
| Raisonnement et limites | 18/20 | Séparation des pivots, non-commutativité et cas d'échelle non uniforme identifiés. |
| Sources et preuves | 9/10 | Sources primaires Three.js consultées ; validation réelle toujours manquante. |
| **Total** | **91/100** | **Autoévaluation formative, sans examinateur indépendant.** |

Cette note évalue uniquement le sujet « graphe de scène et transformations », pas la validation d'intégration du paquet Three.js. Elle ne remplace ni n'efface les scores précédents (88, 94 et 95/100) et ne démontre pas la maîtrise du Module 01.

### Sources officielles consultées
- Three.js Manual — Scene Graph : https://threejs.org/manual/pages/scenegraph.html — hiérarchie, espaces locaux, pivots et objets parent/enfant.
- Three.js Manual — Matrix Transformations : https://threejs.org/manual/pages/matrix-transformations.html — matrices locales et monde, matrixAutoUpdate, quaternions et gimbal lock.
- Three.js Docs — Object3D : https://threejs.org/docs/pages/Object3D.html — API add, attach, matrix, matrixWorld, updateMatrixWorld, updateWorldMatrix.
- Three.js Manual — How to update Things : https://threejs.org/manual/pages/how-to-update-things.html — mise à jour des matrices et BufferGeometry.

### Prochaine étape
Reprendre le verrou d'intégration réelle en utilisant la seconde méthode explicitement documentée par Three.js : import map + CDN, en épinglant exactement la même version pour le cœur et les addons. Contrôler la disponibilité réelle de l'URL et l'exécution dans un navigateur ; ne pas confondre une page documentaire accessible avec un module chargé. Ensuite, récupérer des types compatibles et compiler strictement. Aucun passage à Raycaster/OrbitControls avant ces preuves.

**Prochaine revue :** 2027-01-01 — rappel des matrices locales/mondes et transfert vers une hiérarchie de produit différente.


---

## Séance technique — Import map CDN, versionning et diagnostic de chargement Three.js r188

**Date :** 2026-12-31  
**Statut :** recherche de version et conception du test effectuées ; chargement réel du module bloqué par la résolution DNS de l'environnement ; aucune note attribuée.

### Objectifs observables
- Choisir une version Three.js immuable et cohérente pour un test reproductible.
- Construire une import map qui résout le cœur et les addons vers le même CDN et la même version.
- Distinguer une URL documentée ou indexée d'un module réellement téléchargé et exécuté.
- Identifier une paire de définitions TypeScript versionnée avec le moteur.

### Recherche et faits vérifiés
1. La page officielle Three.js présente la version **r188** ; le registre npm expose le paquet **three@0.188.0** comme version `latest` au moment de cette séance.
2. Le manuel officiel documente explicitement deux modes d'intégration : npm + outil de build (recommandé pour la plupart des projets) ou CDN + import map. Il précise que le cœur et les addons doivent provenir du **même CDN et de la même version**, faute de quoi des duplications ou incompatibilités peuvent apparaître.
3. Le paquet `@types/three@0.188.0` est également publié. La page npm expose notamment un tag TypeScript 5.8 pour cette version ; cela donne une paire de versions cohérente à tester avec l'environnement TypeScript 5.8.3 déjà présent.
4. Le CDN n'élimine pas le besoin d'un serveur HTTP local : les modules ES et les fonctionnalités du navigateur doivent être servis via une origine locale, pas simplement ouverts en `file://`.
5. Le CDN est une voie de diagnostic/expérimentation utile, mais le manuel officiel avertit qu'une indisponibilité du fournisseur CDN peut casser le site en production. Pour un projet professionnel avec plusieurs dépendances, npm + build reste la voie recommandée.

### Configuration reproductible préparée — non exécutée
Version épinglée : `0.188.0`.

Import map prévue :
```html
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/"
  }
}
</script>
```

Test de chargement à placer dans un module de page servi localement :
```js
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

console.info("Three.js revision:", THREE.REVISION);
console.info("OrbitControls export:", typeof OrbitControls);
```

Résultat attendu lorsque le réseau sera disponible : révision `188`, export `OrbitControls` de type `function`, aucune erreur de résolution de module dans la console. Cet attendu est un critère de test, **pas un résultat obtenu**. L'addon est inclus uniquement pour vérifier le préfixe `three/addons/` ; aucun apprentissage OrbitControls n'est commencé.

### Test réel effectué et résultat
- Requête HTTP depuis l'environnement vers `https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js` : échec DNS, hôte `cdn.jsdelivr.net` non résolu ; code HTTP 000, aucun octet reçu.
- Requête HTTP vers le même fichier via `unpkg.com` : échec DNS, hôte non résolu ; code HTTP 000.
- Tentative de récupération des définitions depuis `raw.githubusercontent.com` : échec DNS également.
- Une seconde tentative indépendante avec `requests` a reproduit les erreurs de résolution pour le cœur Three.js, l'addon et le fichier de types.
- Le problème est donc toujours une absence de résolution DNS/réseau dans le runtime d'exécution. Les pages de documentation et les pages de métadonnées npm sont consultables via la recherche Web, mais cela ne télécharge ni n'exécute le module dans le navigateur de test.

### Choix de version et compatibilité TypeScript
- Moteur à tester : `three@0.188.0`.
- Types à tester : `@types/three@0.188.0`.
- Compilateur local constaté lors des séances précédentes : TypeScript 5.8.3.
- Le registre publie un tag TS 5.8 pour `@types/three@0.188.0`. Cela justifie le choix de la paire, mais la compilation stricte réelle reste à effectuer après téléchargement.
- Ne pas substituer un stub ambiant local à ces définitions dans le rapport de validation : un stub peut vérifier la syntaxe et quelques signatures inventées, pas la compatibilité réelle du paquet.

### Évaluation
**Non évalué.** La séance mesure la qualité du diagnostic d'intégration et la préparation du test, mais le chargement réel et l'exécution ne sont pas disponibles. Aucun score n'est ajouté et aucune progression de maîtrise n'est revendiquée.

### Lacunes et prochaine action
1. Restaurer l'accès DNS/réseau depuis le runtime, ou fournir un tarball npm vérifiable pour `three@0.188.0` et `@types/three@0.188.0`.
2. Télécharger les paquets, vérifier leurs métadonnées et empreintes, puis installer les dépendances localement.
3. Servir une page de test via HTTP local avec l'import map ci-dessus.
4. Vérifier dans un navigateur réel : import du cœur, import de l'addon, `THREE.REVISION === "188"`, création du renderer WebGL2, rendu d'une géométrie, resize, réduction de mouvement, perte/restauration du contexte et nettoyage.
5. Compiler séparément le code TypeScript contre les vrais types installés, en mode strict.
6. Ne pas passer à Raycaster, OrbitControls en tant que sujet pédagogique, GLTFLoader ou aux shaders avant la validation effective du socle.

### Sources consultées
- Three.js Manual — Installation : https://threejs.org/manual/pages/installation.html — modes npm/CDN, import map, version unique, cohérence des addons et risques de disponibilité CDN.
- Three.js — page officielle : https://threejs.org/ — version affichée r188.
- npm — three : https://www.npmjs.com/package/three?activeTab=versions — version 0.188.0 publiée et tag latest.
- npm — @types/three : https://www.npmjs.com/package/@types/three?activeTab=versions — version 0.188.0 et tags de compatibilité TypeScript, dont TS 5.8.

**Prochaine revue :** 2027-01-01 — reprendre les matrices locales/mondes, puis seulement après rétablissement réseau exécuter le test d'import réel.


---

## Séance technique — Intégration Three.js r188 réelle par CDN, rendu WebGL2 et perte/restauration du contexte

**Date :** 2026-12-31  
**Statut :** import du vrai module et addon, création du renderer, rendu, redimensionnement, nettoyage et cycle de perte/restauration du contexte validés dans un navigateur distant isolé. Compilation TypeScript avec les types réels non validée ; aucune note attribuée.

### Objectifs observables
- Sortir du test sur stub et charger réellement le paquet Three.js r188.
- Vérifier la résolution des imports ES via une import map CDN cohérente.
- Créer un renderer WebGL2, rendre une géométrie, redimensionner et libérer les ressources.
- Simuler une perte/restauration du contexte GPU et vérifier un nouveau rendu.
- Séparer les preuves navigateur des limites de compilation TypeScript et des tests non effectués.

### Environnement et configuration
- Navigateur : session distante isolée Firecrawl, page temporaire servie en HTTPS ; ce n'est ni le navigateur local de l'utilisateur ni le runtime local du conteneur.
- CDN : jsDelivr.
- Version épinglée : `three@0.188.0`.
- Import map :
  - `three` → `https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js`
  - `three/addons/` → `https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/`
- L'addon `OrbitControls` a été importé uniquement pour valider le préfixe d'addons ; son API n'a pas fait l'objet d'un cours.
- Le manuel officiel Three.js recommande npm + bundler pour la plupart des projets, mais documente aussi le CDN/import map et impose de garder cœur et addons sur le même CDN et la même version.

### Test réel 1 — import et pipeline de rendu
Résultats du navigateur :
- Import de `three` : **PASS**.
- Import de `three/addons/controls/OrbitControls.js` : **PASS**.
- `THREE.REVISION` : `188`.
- `typeof OrbitControls` : `function`.
- Construction de `WebGLRenderer` : **PASS**.
- Création Scene, PerspectiveCamera, BoxGeometry, MeshBasicMaterial et Mesh : **PASS**.
- Premier rendu : **PASS**.
- `renderer.setSize(200, 200, false)`, mise à jour de l'aspect caméra et second rendu : **PASS**.
- Libération geometry, material et renderer.dispose() : **PASS**.
- Erreurs console/réseau signalées par le navigateur : aucune.

### Test réel 2 — WebGL2 et cycle de contexte
Résultats du navigateur distant :
- `renderer.capabilities.isWebGL2` : `true`.
- Après rendu du cube : `renderer.info.render.calls = 1`, `triangles = 12`.
- Extension `WEBGL_lose_context` : disponible.
- Événement `webglcontextlost` : capturé après perte simulée.
- Événement `webglcontextrestored` : capturé après restauration.
- Nouveau rendu après restauration : **PASS**.
- Mesures après restauration : 1 appel, 12 triangles.
- `renderer.dispose()` : **PASS**.
- Aucune erreur remontée dans le résultat du test.

**Interprétation :** c'est une première preuve d'intégration du vrai module Three.js r188 et d'un pipeline WebGL2 fonctionnel. Ce test est plus fort qu'un stub TypeScript ou une simulation DOM, mais il ne valide pas encore le contrôleur complet du hero, sa gestion des listeners, le ResizeObserver, les changements dynamiques de reduced-motion, la visibilité de l'onglet, plusieurs instances ou les performances sur un téléphone modeste.

### Tentative TypeScript — bloquée par l'environnement
- Tentative d'utiliser le runtime Node du navigateur distant pour installer `three@0.188.0`, `@types/three@0.188.0` et `typescript@5.8.3`, puis lancer `tsc --strict`.
- Le premier script a rencontré une limite du runner Node concernant l'import dynamique.
- La seconde tentative a confirmé que `npm` n'est pas installé dans l'environnement d'exécution Node distant (`/bin/sh: npm: not found`). Aucun résultat de compilation TypeScript réel n'est donc disponible.
- Les tentatives locales précédentes demeurent bloquées par DNS. Aucun stub n'a été utilisé pour prétendre valider les types officiels.

### Évaluation
**Non évalué.** La séance fournit des preuves techniques réelles de chargement et rendu navigateur, mais n'est pas une épreuve complète de conception/implémentation TypeScript et aucun examinateur indépendant n'a noté le travail. Les notes antérieures (88, 94, 95/100 pour les reprises Three.js ; 91/100 pour le graphe de scène) sont conservées sans changement et restent des autoévaluations distinctes.

### Limites restantes
1. Compiler en strict contre les vrais paquets `three@0.188.0` et `@types/three@0.188.0`.
2. Exécuter le contrôleur TypeScript complet, pas seulement un cube JavaScript.
3. Tester ResizeObserver, DPR cap, prefers-reduced-motion dynamique, visibilitychange, nettoyage idempotent et instances indépendantes dans le navigateur réel.
4. Vérifier la stratégie applicative après restauration : les ressources GPU personnalisées doivent être recréées si elles ne sont pas automatiquement récupérables.
5. Mesurer les performances sur appareil modeste ; les 12 triangles d'un cube ne constituent pas un benchmark.
6. Distinguer le CDN utile pour ce test d'une architecture de production où la disponibilité du fournisseur est une dépendance externe.

### Sources consultées
- Three.js Manual — Installation : https://threejs.org/manual/pages/installation.html — npm/bundler et CDN/import map, cohérence de version cœur/addons.
- Three.js Docs — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — capacités WebGL2, rendu et dispose.
- MDN — WEBGL_lose_context : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context — simulation de perte/restauration.
- MDN — webglcontextlost : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event.
- MDN — webglcontextrestored : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event — restauration des ressources du contexte.

### Prochaine action
Trouver un environnement avec npm et TypeScript disponibles ou récupérer les tarballs exacts vérifiables, puis effectuer la compilation stricte contre les vrais types. Ensuite, porter le contrôleur Three.js TypeScript complet dans la page de test et vérifier ses comportements de cycle de vie. Ne pas commencer l'enseignement de Raycaster/OrbitControls avant cette validation.

**Intégrité :** aucun fichier applicatif ni autre fichier du dépôt n'a été modifié ; seul le carnet de progression autorisé est mis à jour.


---

## Séance technique — Compilation stricte avec les vrais types Three.js r188 et validation du cycle de vie

**Date :** 2026-12-31  
**Statut :** compilation stricte d'un contrôleur TypeScript avec le vrai paquet `@types/three@0.188.0` validée ; tests navigateur de cycle de vie partiellement validés. Pas de note pédagogique attribuée.

### Objectifs observables
- Échapper au blocage npm/DNS sans revenir aux stubs TypeScript.
- Charger les déclarations publiées de `@types/three@0.188.0`.
- Compiler en mode strict une classe de contrôleur de scène immersive utilisant les vraies API Three.js.
- Tester dans un navigateur réel le redimensionnement, le DPR, reduced-motion, la visibilité, le nettoyage et l'isolation des instances.
- Isoler explicitement les comportements non testés et les différences entre le code compilé et le code exécuté.

### Sources et environnement
- TypeScript Playground officiel : https://www.typescriptlang.org/play/ — compilateur exécuté dans un navigateur distant isolé.
- Paquet npm `@types/three@0.188.0` : https://www.npmjs.com/package/@types/three — paquet publié ; tags de compatibilité TS 5.8 et TS 6.0 disponibles.
- Inventaire et fichiers chargés depuis jsDelivr : https://data.jsdelivr.com/v1/package/npm/@types/three@0.188.0/flat et https://cdn.jsdelivr.net/npm/@types/three@0.188.0/.
- Three.js WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — WebGL2, setAnimationLoop, render, dispose, forceContextLoss/forceContextRestore.
- Three.js Installation : https://threejs.org/manual/pages/installation.html — versions cohérentes entre le cœur et les addons, npm/bundler et CDN/import map.
- MDN WEBGL_lose_context : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context.
- MDN événements webglcontextlost/restored :
  - https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event
  - https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event

### Méthode de compilation réelle
- Le runtime Node distant n'avait pas npm ; le navigateur TypeScript Playground expose néanmoins son compilateur et un système de fichiers virtuel (VFS).
- Récupération de l'inventaire jsDelivr de `@types/three@0.188.0`.
- Chargement de **550 fichiers** : `index.d.ts`, `package.json`, les déclarations de `/src/` et `/build/` (les déclarations d'addons n'étaient pas nécessaires à ce test).
- Les fichiers ont été montés sous `/node_modules/@types/three/` dans le VFS. Les bibliothèques standard TypeScript ont été chargées séparément par le mécanisme du Playground.
- Aucun fichier de déclaration Three.js artisanal, stub ou déclaration ambiante de remplacement n'a été ajouté.
- Options : `strict: true`, `skipLibCheck: true`, `target: ES2022`, `module: ESNext`, résolution de modules Node10, `typeRoots: ['/node_modules/@types']`.
- Version du compilateur : **TypeScript 6.0.3**.
- Premier test : imports et usages de Scene, PerspectiveCamera, WebGLRenderer, BoxGeometry, MeshBasicMaterial, Mesh, Group, Vector3 et Clock — **0 diagnostic**.
- Second test : contrôleur complet avec Scene, PerspectiveCamera, WebGLRenderer, IcosahedronGeometry, MeshStandardMaterial, Mesh, Group, AmbientLight, DirectionalLight, ResizeObserver, MediaQueryList, visibilité, événements de contexte, animation et dispose — **0 diagnostic**.
- **Interprétation :** preuve de compatibilité des signatures publiques utilisées avec les déclarations authentiques du paquet. `skipLibCheck=true` signifie que TypeScript n'a pas vérifié chaque déclaration interne de la bibliothèque ; il a néanmoins résolu les types utilisés par le code utilisateur. Le compilateur était TS 6.0.3, pas TS 5.8.3.

### Test navigateur du cycle de vie
- Three.js réel : `three@0.188.0`, import map CDN épinglée.
- Navigateur distant isolé, contexte WebGL2 réel ; pas le téléphone ni le navigateur local du directeur.
- Résultats rapportés :
  1. Montage, canvas et renderer WebGL2 : **PASS**.
  2. ResizeObserver après changement du conteneur à 500 × 400 ; buffer 500 × 400 et aspect caméra 1,25 : **PASS**.
  3. DPR limité à 1,5 : **PASS** (le rapport indique une mesure de 1,0 ou 1,5 selon le device distant, pas une mesure unique conservée).
  4. Reduced-motion activé/désactivé via une MediaQueryList contrôlée : pause/reprise : **PASS**.
  5. Visibilité hidden/visible via visibilité contrôlée et événement : pause/reprise : **PASS**.
  6. Perte/restauration via `WEBGL_lose_context` : **NON TESTABLE** ; le processus GPU ou l'onglet du navigateur headless s'est interrompu.
  7. Double appel de dispose, canvas supprimé, observer déconnecté et listeners retirés : **PASS**.
  8. Deux instances indépendantes ; disposer la première n'interrompt pas la seconde : **PASS**.
- Résumé : 7 catégories passées sur 8 ; une non testable, non assimilée à un échec fonctionnel confirmé.
- **Réserve de fidélité :** le contrôleur TypeScript compilé et la classe JavaScript testée au navigateur expriment le même cycle de vie, mais le test navigateur a utilisé une implémentation JS équivalente, pas le JavaScript émis depuis le fichier TypeScript compilé. Le test JS a également créé un canvas et un contexte WebGL2 explicites avant de les injecter dans le renderer ; le contrôleur TypeScript laisse Three.js créer son canvas. Ce n'est donc pas encore un test E2E exact du même artefact.
- Le rapport ne fournit pas de mesure de FPS, mémoire GPU, temps de frame ou résultat sur appareil mobile.
- Aucun test context loss/restoration réussi supplémentaire n'est revendiqué dans cette séance.

### Corrections et limites identifiées
- Le principal blocage de validation TypeScript est levé : les déclarations officielles du paquet sont chargées et le contrôleur passe en strict sans stub.
- Le chemin d'import CDN est une voie de démonstration/validation, mais ne remplace pas le bundler recommandé pour la plupart des applications de production.
- La restauration du contexte reste un risque à traiter : après restauration, les ressources GPU personnalisées doivent être recréées et le rendu vérifié. L'événement n'a pas pu être validé dans cette séance.
- Le test runtime est proche du contrôleur, mais pas un test d'intégration du JS compilé exact ; corriger cette divergence avant de conclure à la validation complète.
- La MediaQueryList et la visibilité ont été simulées/contrôlées ; le comportement sur OS réel et téléphone tactile reste à tester.
- Aucun benchmark sur appareil modeste ; le plafond DPR 1,5 est une limite de départ à mesurer, pas une valeur optimale universelle.

### Évaluation
**Non évalué.** La compilation et les tests techniques sont des preuves de validation, mais aucun examinateur indépendant n'a évalué l'ensemble de la compétence. Aucune note n'est attribuée et aucune maîtrise du module n'est revendiquée.

### Prochaine revue
**2027-01-01** — reprendre le test du contexte perdu dans un environnement WebGL2 stable, exécuter le JavaScript réellement émis depuis le contrôleur TypeScript, puis tester tactile/mobile et profiler les frames et ressources.

### Prochaine action
1. Exporter le JavaScript émis depuis le même programme TypeScript compilé et l'exécuter avec Three.js r188 dans le navigateur distant.
2. Séparer le test de perte/restauration du contexte du reste de la suite, avec un navigateur/GPU stable ; si le processus plante encore, documenter la limite et ne pas inférer le comportement.
3. Effectuer un test touch-first sans hover, vérifier reduced-motion natif si disponible, et profiler le coût du rendu sur un appareil modeste ou un émulateur crédible.
4. Après ces preuves, passer aux interactions de picking (Raycaster) et aux contrôles de caméra seulement comme sujet pédagogique suivant.

**Intégrité :** aucun dépôt applicatif, branche, pull request, déploiement ou autre fichier n'a été modifié ; seul le carnet autorisé a été modifié.


---

## Séance technique — Audit du JavaScript émis et test réel de restauration WebGL2

**Date :** 2026-12-31  
**Statut :** le JavaScript réellement émis depuis TypeScript a été exécuté avec Three.js r188 dans un navigateur isolé ; événements de perte/restauration WebGL2 observés et rendu repris. Audit de robustesse : plusieurs défauts détectés. Contrôleur corrigé non encore compilé ; aucune note attribuée.

### Objectifs
- Vérifier que le test navigateur exécute le JavaScript réellement émis par TypeScript et non une réécriture manuelle.
- Tester la restauration du contexte avec un vrai WebGL2.
- Auditer le cycle de vie, le redimensionnement et la stabilité temporelle de l'animation.
- Transformer les échecs et défauts en exigences de correction testables.

### Artefact vérifié
- Classe : `ImmersiveSceneController`.
- JavaScript émis : 4 937 caractères.
- SHA-256 de l'artefact émis : `b1cbbcbb61105927c52679f69108da96c9b24965f8e5498a4747e12c1b477d31`.
- Import du module compilé depuis un Blob, avec modification limitée du spécificateur bare `three` vers l'URL CDN épinglée `three@0.188.0`. Les instructions du module restent le JS émis.
- Environnement : Chrome 159 distant, Linux x86_64, ANGLE/Vulkan/SwiftShader, WebGL2 réel. Ce n'est pas le téléphone ni le navigateur local du directeur.

### Test runtime du JS émis
- Import du module compilé : PASS.
- Montage et création WebGL2 : PASS.
- ResizeObserver à 500 × 400, aspect caméra 1,25 : PASS.
- DPR plafonné à 1,5 : PASS (mesure rapportée 1).
- Reduced-motion contrôlé : pause et reprise rapportées PASS.
- Visibilité hidden/visible contrôlée : pause et reprise rapportées PASS.
- Dispose répété : PASS ; canvas retiré, renderer null, aucun second appel en erreur.
- Deux instances : PASS ; renderers, canvas et scènes distincts.
- Perte/restauration via l'extension réelle : les événements `webglcontextlost` et `webglcontextrestored` ont été observés ; `gl.isContextLost()` est passé à true puis false ; `renderer.info.render.calls` est passé de 1 avant perte à 1 après restauration ; la boucle a été rapportée comme reprise.
- **Incohérence à conserver :** le rapport structuré du même test indique `loopPausedAfterLoss: false`, alors que le texte narratif dit que la boucle a été mise en pause. La preuve est suffisante pour dire que le contexte a été perdu puis restauré et qu'un rendu a eu lieu après, mais pas pour certifier que la boucle a été correctement arrêtée pendant toute la période de perte. Ce sous-test de pause reste à refaire avec une instrumentation qui enregistre chaque appel à `setAnimationLoop` et chaque frame.
- Une première exécution de la suite avait échoué avec `THREE is not defined` dans le harnais de test ; la suite a ensuite été relancée avec import correct et le test montage/redimensionnement a passé.

### Audit du code émis — défauts identifiés
1. **Animation dépendante du framerate :** rotation fixe `+= 0.01` par frame ; la vitesse change selon 30/60/120 FPS. Remplacer par delta time en secondes, avec clamp de delta et remise à zéro après pause/reprise.
2. **Dimensions nulles :** le code utilise directement `clientWidth/clientHeight`; une hauteur nulle donne un aspect non fini. Borner largeur et hauteur à au moins 1 pixel avant calcul.
3. **Montage répété :** absence de garde `mounted`; deux appels à `mount()` peuvent créer plusieurs renderers/canvas et multiplier les listeners.
4. **Échec partiel :** aucun rollback global si la construction du renderer, l'ajout DOM, l'observer ou les listeners échouent après allocation de ressources.
5. **Restauration :** le gestionnaire émis appelle `syncLoop()` sans reconstruire explicitement les objets de scène. Three.js a rendu après restauration dans ce test, mais la politique de reconstruction des ressources applicatives doit être rendue explicite et testée ; le nouveau contrôleur prévoit une reconstruction contrôlée des géométries/matériaux.
6. **Nettoyage :** idempotence, suppression des listeners, disposal géométrie/matériau/renderer et retrait du canvas ont passé les vérifications observées.

### Tentative de correction
- Une demande d'implémentation et de compilation d'un contrôleur corrigé a expiré côté navigateur distant (timeout).
- L'inspection suivante a confirmé que `window.__correctedControllerTS` et `window.__correctedControllerJS` n'existent pas et que l'éditeur est revenu au code d'accueil.
- Donc aucun nouveau contrôleur corrigé, aucune compilation, ni aucun test correspondant ne sont revendiqués. Le contrôleur précédent reste l'artefact audité et non accepté.

### Sources consultées
- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — WebGL2, setAnimationLoop, dispose, forceContextLoss et forceContextRestore.
- MDN — WEBGL_lose_context : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context — mécanisme de perte/restauration simulée.
- MDN — loseContext() : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context/loseContext — perte du contexte et destruction des ressources GPU.
- MDN — restoreContext() : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context/restoreContext — le contexte n'est réutilisable qu'après l'événement de restauration.
- MDN — webglcontextrestored : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event — les ressources GPU précédentes ne restent pas valides et doivent être réinitialisées.
- TypeScript Playground : https://www.typescriptlang.org/play/ — compilation et émission JavaScript dans le navigateur.

### Évaluation
**Non évalué.** Cette séance est une revue technique d'un artefact et des tests runtime ; aucun examinateur indépendant n'a évalué la compétence globale. Aucune note n'est attribuée.

### Prochaine action
1. Produire un nouveau contrôleur TypeScript avec garde anti-double-mount, rollback transactionnel, resize protégé, delta time et gestion explicite de restauration.
2. Compiler ce nouveau fichier en strict avec les vraies déclarations `@types/three@0.188.0` ; conserver diagnostics et hash du JS émis.
3. Exécuter ce JS émis tel quel avec Three.js r188 dans le navigateur WebGL2.
4. Instrumenter directement les appels `setAnimationLoop` et les frames pour vérifier que la boucle est arrêtée pendant la perte, puis reprise après restauration.
5. Tester l'échec partiel de montage et le retry, les dimensions nulles, les mounts répétés, deux instances et le delta time.
6. Après validation du contrôleur, réaliser l'audit tactile/mobile et les mesures de performance avant d'avancer vers Raycaster et les contrôles de caméra.

**Intégrité :** aucun dépôt applicatif, branche, pull request, déploiement ou fichier hors carnet n'a été modifié. Seul `learning-academy/PROGRESS.md` est autorisé et modifié.


---

## Séance technique — Contrôleur Three.js corrigé : compilation stricte et validation adversariale

**Date :** 2026-12-31  
**Statut :** contrôleur corrigé compilé contre les déclarations publiées de Three.js et JavaScript émis exécuté dans un navigateur distant isolé. Tests ciblés réussis ; quelques limites de fidélité et de couverture restent documentées. **Aucune note pédagogique attribuée.**

### Objectifs
- Corriger les défauts précédemment relevés dans le contrôleur de scène.
- Garantir montage idempotent, rollback en cas d'échec, resize protégé, animation indépendante du framerate, pause/reprise et nettoyage.
- Compiler en mode strict avec les déclarations réelles de `@types/three@0.188.0`, sans stub artisanal.
- Exécuter le JavaScript émis exact avec Three.js r188 dans le navigateur distant.

### Implémentation
Classe `ImmersiveSceneController`, TypeScript :
- `mount()` ignore les appels répétés après montage et encapsule l'initialisation dans `try/catch`, avec `rollback()` en cas d'échec.
- Construit `WebGLRenderer`, scène, caméra perspective, géométrie, matériau et mesh.
- Observe le conteneur avec `ResizeObserver`.
- `resize()` borne largeur/hauteur à au moins 1 pixel, limite le DPR à 1,5, met à jour le buffer et la matrice de projection.
- `renderFrame(time)` utilise le delta temporel en secondes, borne le delta à 50 ms et fait tourner le mesh à vitesse temporelle plutôt qu'à incrément fixe par frame.
- La boucle suspend son activité quand le document est masqué, quand `prefers-reduced-motion` est activé ou quand le contexte WebGL est perdu.
- En reduced-motion, un rendu statique est conservé sans rotation continue.
- `webglcontextlost` appelle `preventDefault()`, annule la frame en attente et marque le contexte perdu.
- `webglcontextrestored` recrée explicitement géométrie et matériau, les réassocie au mesh, redimensionne, réinitialise l'horloge et relance la boucle.
- `dispose()` délègue à un rollback idempotent : annulation RAF, retrait des listeners, déconnexion de l'observer, disposal géométrie/matériau/renderer et retrait du canvas.

### Compilation et déclarations
- Playground TypeScript officiel : https://www.typescriptlang.org/play/
- Compilateur : **TypeScript 6.0.3**.
- Déclarations `@types/three` : **964 fichiers de déclaration chargés** selon l'inventaire du Playground.
- Mode strict : activé.
- Diagnostics : **0**.
- Aucun stub de déclaration Three.js n'a été ajouté dans le code de la séance.
- Le résultat confirme la résolution des API publiques employées par le contrôleur dans cet environnement. Il ne constitue pas une vérification indépendante de chaque déclaration interne de la bibliothèque ni une compilation locale de production.

### Tests du JavaScript émis exact
Le navigateur distant a importé le JavaScript émis depuis le Playground, en remplaçant uniquement l'import bare `three` par une URL CDN épinglée vers `three@0.188.0`.

| Test | Résultat observé |
|---|---|
| Montage et création du canvas | PASS |
| Double appel de mount, sans canvas dupliqué | PASS |
| Resize à 500 × 400, aspect 1,25 | PASS |
| Conteneur 0 × 0, aspect fini et buffer 1 × 1 | PASS |
| DPR 1,0 conservé ; DPR 2,0 plafonné à 1,5 | PASS |
| Reduced-motion, après exécution du callback RAF | PASS |
| Visibilité hidden/visible, pause puis reprise | PASS |
| Dispose deux fois, canvas retiré et ressources libérées | PASS |
| Deux instances indépendantes | PASS |
| Échec de `ResizeObserver.observe`, rollback puis retry du même contrôleur | PASS |
| Delta temporel simulé à 30/60/120 Hz | PASS |
| Delta de 100 ms plafonné à 50 ms | PASS |
| Événement contextlost synthétique : `preventDefault` et arrêt RAF | PASS |
| Événement contextrestored synthétique : nouvelle identité de géométrie et reprise RAF | PASS |

Mesures du delta temporel :
- 30 Hz, delta 33,33 ms : rotation 0,03333 rad.
- 60 Hz, delta 16,67 ms : rotation 0,01667 rad.
- 120 Hz, delta 8,33 ms : rotation 0,00833 rad.
- Delta 100 ms : rotation plafonnée à 0,05 rad.

**Précision sur le test reduced-motion :** une première assertion immédiate, avant que le callback RAF ait eu lieu, a lu `isPaused=false`. Après exécution du callback, `isPaused=true` et le test a passé. Cela montre que la pause est appliquée au prochain cycle de frame, et non synchroniquement à l'instant de changement de préférence.

**Précision sur WebGL :** cette séance a validé les gestionnaires par dispatch d'événements dans le harnais. Elle ne constitue pas une nouvelle preuve de perte/restauration GPU réelle. Une séance antérieure avait observé une perte/restauration WebGL2 réelle avec Three.js r188, mais l'instrumentation de pause de boucle de ce test était contradictoire. Le comportement de pause pendant une véritable perte de contexte doit encore être confirmé dans un test instrumenté stable.

### Réserves et lacunes
1. Les essais sont exécutés dans un navigateur distant isolé, pas sur le téléphone du directeur ni sur une diversité d'appareils mobiles.
2. Aucun benchmark de FPS, temps de frame, mémoire GPU, consommation énergétique ou Core Web Vitals n'a été effectué.
3. Le test de perte/restauration de cette séance utilise des événements synthétiques ; il ne remplace pas une perte GPU réelle.
4. Le contrôleur reste un prototype technique minimal (cube vert), pas une section de site immersive complète.
5. La boucle attend le callback RAF pour refléter `isPaused` après une transition de visibilité/reduced-motion ; une optimisation pourrait calculer la condition de pause avant même de programmer une frame.
6. Une tentative ultérieure d'optimiser ce détail a été bloquée lorsque la session du navigateur distant a été détruite. Aucune modification ou recompilation de cette optimisation n'est revendiquée.

### Évaluation
**Non évalué.** La compilation et les tests techniques constituent des preuves de fonctionnement ciblées, mais ne sont pas une épreuve complète de compétence ni une note indépendante. Aucune maîtrise globale de Three.js n'est revendiquée.

### Prochaine étape
- Audit tactile/mobile et mesure des performances sur appareil modeste ou émulateur crédible.
- Approfondir Raycaster, picking, interaction avec objets et contrôles de caméra.
- Construire ensuite une section produit 3D complète avec contenu DOM accessible, fallback, mouvement, scroll et assets optimisés.

### Objectif d'examen final — nouveau contrat fixé par le directeur
Après la formation, l'examen pratique final devra utiliser les connaissances acquises pour **concevoir et réaliser un site web immersif pour le dépôt Open Agent Skills** : https://github.com/offstep/open-assistant-skills.

Le livrable attendu est un véritable site web, pas uniquement une maquette :
- direction artistique et architecture de l'information adaptées au dépôt ;
- présentation claire des skills, de leurs usages et de leur navigation ;
- sections 3D et effets immersifs pertinents, sans sacrifier la lisibilité ;
- animations et transitions maîtrisées, avec prise en charge de reduced-motion ;
- responsive mobile/desktop, accessibilité clavier et fallback sans WebGL ;
- performance, SEO, sécurité, maintenabilité et tests ;
- déploiement et vérification du résultat.

**Périmètre d'autorisation :** cet objectif d'examen ne donne pas, à lui seul, l'autorisation de modifier maintenant le dépôt, ses branches, ses workflows, ses pages ou ses déploiements. La réalisation du site interviendra à l'étape d'examen et les modifications externes seront limitées aux autorisations disponibles à ce moment-là. Aucun fichier applicatif du dépôt n'a été modifié pendant cette séance.

### Sources
- TypeScript Playground : https://www.typescriptlang.org/play/
- Three.js r188 installation : https://threejs.org/manual/pages/installation.html
- Three.js WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html
- Three.js cleanup : https://threejs.org/manual/pages/cleanup.html
- MDN ResizeObserver : https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver
- MDN requestAnimationFrame : https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame
- MDN prefers-reduced-motion : https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- MDN WebGL context loss : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event
- MDN WebGL context restoration : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event

**Intégrité :** seul `learning-academy/PROGRESS.md` est autorisé comme fichier persistant de formation. Aucun dépôt applicatif, branche, PR, release ou déploiement n'a été modifié.


---

## Séance technique — Interactions tactiles, robustesse Pointer Events et budget de rendu mobile

**Date :** 2026-12-31  
**Statut :** étudiée ; contrôleur TypeScript compilé en strict et exécuté dans un harnais DOM de navigateur avec PointerEvents synthétiques. Audit de pixels calculé mathématiquement. **Pas de test sur appareil mobile physique ni de benchmark GPU réel. Pas de note attribuée.**

### Objectifs
- Concevoir une interaction de scène 3D qui ne dépend pas du survol souris.
- Prendre en charge souris, stylet et tactile avec une seule API.
- Préserver le scroll vertical natif et gérer l'annulation de geste.
- Éviter de recalculer à chaque événement pointermove.
- Définir un budget de pixels réaliste pour les écrans à haute densité.
- Identifier les métriques Three.js utiles sans confondre compteurs GPU et FPS.

### Principes vérifiés dans les sources
- Pointer Events unifie souris, stylet et tactile ; `pointerType` et `isPrimary` permettent de différencier les dispositifs et d'ignorer les pointeurs secondaires. MDN recommande de limiter le travail des gestionnaires et de viser des zones de contact suffisamment grandes. Source : https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
- `touch-action` annonce au navigateur les gestes qu'il peut gérer. Si le navigateur prend en charge un geste tactile, le flux peut être interrompu par `pointercancel`. Le choix doit donc être explicite et localisé. Source : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action
- `touch-action: pan-y pinch-zoom` est un bon point de départ pour une zone de produit : le navigateur garde le défilement vertical et le zoom par pincement ; l'interaction horizontale personnalisée reste susceptible d'être annulée si le navigateur reprend le geste. Ne pas mettre `touch-action: none` sur une grande section de page sans nécessité forte.
- Three.js recommande de dimensionner le canvas via CSS, d'utiliser la taille CSS réelle pour l'aspect caméra et de ne pas redimensionner le buffer inutilement. Source : https://threejs.org/manual/pages/responsive.html
- `WebGLRenderer.info` expose notamment les appels de rendu, triangles et compteurs mémoire utiles au diagnostic ; ces nombres ne sont pas un score FPS. Source : https://threejs.org/docs/pages/WebGLRenderer.html

### Budget de pixels — calcul effectué
Formule :
`pixels de dessin = largeur CSS × hauteur CSS × DPR²`.

Cas illustratif : viewport de 390 × 844 pixels CSS. Les valeurs ci-dessous sont des calculs géométriques, pas des mesures de performances sur un téléphone.

| DPR | Pixels par frame | Mégapixels/frame | Mégapixels/s à 60 FPS |
|---:|---:|---:|---:|
| 1,0 | 329 160 | 0,33 | 19,7 |
| 1,5 | 740 610 | 0,74 | 44,4 |
| 2,0 | 1 316 640 | 1,32 | 79,0 |
| 3,0 | 2 962 440 | 2,96 | 177,7 |

Passer de DPR 3 à 1,5 divise par quatre le nombre de pixels à traiter, à dimensions CSS égales. Ce n'est pas une garantie de quatre fois plus de FPS : les shaders, overdraw, transparences, textures, draw calls, CPU, mémoire et bande passante GPU influencent également le résultat.

Budgets temporels de référence :
- 60 FPS : environ 16,67 ms par frame.
- 30 FPS : environ 33,33 ms par frame.
Ces budgets sont des repères de conception, pas des résultats mesurés ni une promesse de fluidité.

### Contrôleur TypeScript produit
Le module `ProductPointerController` est autonome et n'utilise aucune dépendance externe. Il :
- accepte le pointeur primaire seulement ;
- ignore les boutons souris non principaux et les pointeurs secondaires ;
- prend en charge le survol souris et le glissement tactile/stylet ;
- capture le pointeur pendant le drag quand le navigateur l'autorise ;
- gère `pointerup`, `pointercancel` et `lostpointercapture` ;
- recentre la cible lors du départ du pointeur souris ;
- normalise les coordonnées dans le rectangle de la cible ;
- limite yaw/pitch à ±0,25 radian ;
- coalesce les mouvements via un seul `requestAnimationFrame` et garde les dernières coordonnées numériques ;
- retire les écouteurs et annule la frame en attente lors de `destroy()`.

Extrait d'intégration CSS recommandé :
```css
.product-interaction {
  touch-action: pan-y pinch-zoom;
}
```

La classe complète compilée pendant la séance est résumée par les signatures et comportements suivants :
- `constructor(element: HTMLElement, callback: (data: { yaw: number; pitch: number; isDragging: boolean }) => void)`
- `handlePointerDown`: filtre `isPrimary`, bouton souris gauche, absence de pointeur déjà actif ; capture facultative.
- `handlePointerMove`: suit le pointeur capturé ou le hover souris ; ne retient que `clientX/clientY`.
- `queueUpdate` / `update`: une seule RAF, lecture du `getBoundingClientRect()`, garde sur dimensions nulles, normalisation et clamp.
- `endDrag`: vide l'état actif puis libère la capture si elle existe.
- `destroy`: retrait de tous les listeners, annulation RAF et libération défensive de la capture.

**Compilation :**
- TypeScript Playground officiel : https://www.typescriptlang.org/play/
- TypeScript 6.0.3, mode `strict: true`.
- Diagnostics : **0**.
- Le module utilise uniquement les types DOM standard ; aucun type Three.js externe requis.

### Tests exécutés — harnais DOM synthétique
Le contrôleur exact a été exécuté dans un navigateur distant sur une cible simulée de 200 × 200 px, positionnée à (100, 50). Les événements PointerEvent étaient synthétiques ; ce n'est pas un essai sur écran tactile physique.

| Cas | Résultat observé |
|---|---|
| Hover souris au centre | PASS — yaw 0, pitch 0 |
| Drag tactile primaire du coin haut-gauche au coin bas-droit | PASS — yaw 0,25, pitch 0,25 |
| Pointerdown secondaire | PASS — ignoré |
| Pointermove d'un autre identifiant pendant le drag | PASS — ignoré |
| pointercancel | PASS — état dragging terminé |
| pointerleave souris | PASS — retour au centre |
| Plusieurs pointermove avant une RAF | PASS — une callback, dernières coordonnées |
| destroy appelé deux fois | PASS — pas d'exception |
| Écouteurs retirés et absence de callback ultérieure | PASS |

Calculs de normalisation indépendants :
- Centre du rectangle → (0, 0).
- Coin haut-gauche → (−0,25, −0,25).
- Coin bas-droit → (+0,25, +0,25).
- Coordonnées au-delà du rectangle → valeurs plafonnées à ±0,25.

### Architecture d'interaction retenue
- Souris : hover doux facultatif ; drag explicite pour faire tourner l'objet.
- Tactile : pas d'hypothèse de hover ; drag horizontal dans la zone produit, scroll vertical conservé.
- Stylet : même modèle Pointer Events.
- Multi-touch : pointeurs non primaires ignorés dans ce contrôleur minimal ; le zoom/rotation multi-touch demanderait un contrôleur séparé.
- Accessibilité : ne pas faire du drag le seul moyen d'action. Ajouter des boutons visibles « tourner à gauche/droite », une alternative clavier et un libellé accessible pour les commandes.
- Mouvement : pas d'animation autonome dans le contrôleur ; respecter `prefers-reduced-motion` dans les transitions CSS et dans toute animation de scène associée.
- `pointercancel` doit toujours libérer l'état d'interaction ; ne pas appeler `preventDefault()` systématiquement pour voler le scroll au navigateur.

### Audit de performance à appliquer à une scène réelle
Mesures à collecter sur appareil réel ou émulateur explicitement identifié :
1. FPS et distribution du temps de frame (médiane, p95), pas seulement la moyenne.
2. Draw calls et triangles via `renderer.info.render.calls` et `renderer.info.render.triangles`.
3. Géométries et textures via `renderer.info.memory`.
4. Résolution réelle du drawing buffer, DPR utilisé et dimensions CSS.
5. Temps CPU des handlers et de la boucle, chargement/décodage des textures, mémoire et chauffe au fil du temps.
6. Tests à 30/60 Hz si disponibles, viewport portrait/paysage, DPR élevés et throttling CPU/GPU.
7. Comparaison avec fallback statique sans WebGL et avec reduced-motion.
Ne pas fixer un nombre universel de triangles ou de draw calls comme seuil mobile : les limites dépendent du GPU, du shader, du matériau, du nombre de passes et du contenu.

### Limites et erreurs encore ouvertes
- Aucun téléphone physique n'a été testé.
- Le harnais DOM utilise des événements synthétiques et une capture simulée ; il ne prouve pas la qualité du geste sur Safari iOS/Android ni le comportement réel du système de scroll.
- Aucun FPS, p95 frame time, consommation mémoire GPU, chauffe ou consommation énergétique n'a été mesuré.
- Le DPR 1,5 est un compromis initial du prototype, à adapter dynamiquement après mesure.
- Le contrôleur ne fournit pas encore les boutons clavier accessibles ni le multi-touch.
- `touch-action: pan-y pinch-zoom` est la recommandation d'intégration à vérifier sur navigateurs cibles ; le code TypeScript compile indépendamment de cette règle CSS.

### Évaluation
**Non noté.** Le compilateur strict et les tests synthétiques prouvent des propriétés ciblées, mais ne remplacent pas une validation physique mobile, un audit d'accessibilité ou un benchmark GPU. Aucune maîtrise mobile complète n'est revendiquée.

### Prochaine étape
Étudier Three.js Raycaster et les systèmes d'interaction : raycasting, coordonnées normalisées, couches, picking, occlusion, objets sélectionnables, hover vs click/tap, clavier, hit targets, et contrôles de caméra. Produire un prototype de scène interactive avec tests synthétiques et audit accessibilité. Continuer ensuite shaders/effets, assets, performance et examen final.

### Sources
- MDN — Pointer events : https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
- MDN — `touch-action` : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action
- Three.js — Responsive Design : https://threejs.org/manual/pages/responsive.html
- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html
- TypeScript Playground : https://www.typescriptlang.org/play/

**Intégrité :** seul `learning-academy/PROGRESS.md` est modifié dans le dépôt, conformément à l'autorisation permanente. Aucun fichier de l'application ou de site web n'a été modifié. L'examen final du site Open Agent Skills reste planifié, pas commencé.


### Annexe — Source complète du contrôleur tactile TypeScript

```typescript
type PointerControllerCallback = (data: {
  yaw: number;
  pitch: number;
  isDragging: boolean;
}) => void;

class ProductPointerController {
  private element: HTMLElement;
  private callback: PointerControllerCallback;
  private activePointerId: number | null = null;
  private isDragging = false;
  private rafId: number | null = null;
  private pendingX: number | null = null;
  private pendingY: number | null = null;

  constructor(element: HTMLElement, callback: PointerControllerCallback) {
    this.element = element;
    this.callback = callback;

    this.element.addEventListener("pointerdown", this.handlePointerDown);
    this.element.addEventListener("pointermove", this.handlePointerMove);
    this.element.addEventListener("pointerup", this.handlePointerUp);
    this.element.addEventListener("pointercancel", this.handlePointerCancel);
    this.element.addEventListener("lostpointercapture", this.handleLostPointerCapture);
    this.element.addEventListener("pointerleave", this.handlePointerLeave);
  }

  private handlePointerDown = (event: PointerEvent): void => {
    if (!event.isPrimary) return;
    if (event.pointerType === "mouse" && event.button !== 0) return;
    if (this.activePointerId !== null) return;

    this.activePointerId = event.pointerId;
    this.isDragging = true;

    try {
      this.element.setPointerCapture(event.pointerId);
    } catch {
      // La capture peut échouer si le pointeur ou l'élément n'est plus actif.
    }

    this.queueUpdate(event.clientX, event.clientY);
  };

  private handlePointerMove = (event: PointerEvent): void => {
    if (this.isDragging) {
      if (event.pointerId !== this.activePointerId) return;
      this.queueUpdate(event.clientX, event.clientY);
      return;
    }

    if (event.pointerType === "mouse") {
      this.queueUpdate(event.clientX, event.clientY);
    }
  };

  private handlePointerUp = (event: PointerEvent): void => {
    if (event.pointerId !== this.activePointerId) return;
    this.endDrag();
  };

  private handlePointerCancel = (event: PointerEvent): void => {
    if (event.pointerId !== this.activePointerId) return;
    this.endDrag();
  };

  private handleLostPointerCapture = (event: PointerEvent): void => {
    if (event.pointerId !== this.activePointerId) return;
    this.endDrag();
  };

  private handlePointerLeave = (event: PointerEvent): void => {
    if (this.isDragging || event.pointerType !== "mouse") return;

    const rect = this.element.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;

    this.queueUpdate(
      rect.left + rect.width / 2,
      rect.top + rect.height / 2
    );
  };

  private queueUpdate(clientX: number, clientY: number): void {
    this.pendingX = clientX;
    this.pendingY = clientY;

    if (this.rafId === null) {
      this.rafId = requestAnimationFrame(this.update);
    }
  }

  private update = (): void => {
    this.rafId = null;
    if (this.pendingX === null || this.pendingY === null) return;

    const rect = this.element.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;

    const relativeX = (this.pendingX - rect.left) / rect.width - 0.5;
    const relativeY = (this.pendingY - rect.top) / rect.height - 0.5;

    const yaw = Math.max(-0.25, Math.min(0.25, relativeX));
    const pitch = Math.max(-0.25, Math.min(0.25, relativeY));

    this.callback({ yaw, pitch, isDragging: this.isDragging });
  };

  private endDrag(): void {
    if (this.activePointerId === null) return;

    const pointerId = this.activePointerId;
    this.activePointerId = null;
    this.isDragging = false;

    try {
      if (this.element.hasPointerCapture(pointerId)) {
        this.element.releasePointerCapture(pointerId);
      }
    } catch {
      // La capture a pu être libérée automatiquement par le navigateur.
    }

    if (this.rafId === null) {
      this.rafId = requestAnimationFrame(this.update);
    }
  }

  public destroy(): void {
    this.element.removeEventListener("pointerdown", this.handlePointerDown);
    this.element.removeEventListener("pointermove", this.handlePointerMove);
    this.element.removeEventListener("pointerup", this.handlePointerUp);
    this.element.removeEventListener("pointercancel", this.handlePointerCancel);
    this.element.removeEventListener("lostpointercapture", this.handleLostPointerCapture);
    this.element.removeEventListener("pointerleave", this.handlePointerLeave);

    if (this.rafId !== null) {
      cancelAnimationFrame(this.rafId);
      this.rafId = null;
    }

    if (this.activePointerId !== null) {
      const pointerId = this.activePointerId;
      this.activePointerId = null;

      try {
        if (this.element.hasPointerCapture(pointerId)) {
          this.element.releasePointerCapture(pointerId);
        }
      } catch {
        // Nettoyage défensif.
      }
    }

    this.isDragging = false;
    this.pendingX = null;
    this.pendingY = null;
  }
}
```

**CSS d'intégration :**
```css
.product-interaction {
  touch-action: pan-y pinch-zoom;
}
```

**Note d'intégrité :** cette annexe reprend la source effectivement compilée et testée dans le Playground. Les tests DOM synthétiques ne certifient pas le comportement tactile physique sur tous les navigateurs.


---

## Séance technique — Three.js Raycaster et picking accessible

**Date :** 2026-12-31  
**Statut :** étudiée ; prototype TypeScript compilé en strict avec déclarations locales minimales, puis exécuté dans un harnais DOM synthétique Node.js. Aucun test de rendu réel ni test tactile physique. Pas de note attribuée.

### Objectifs et concepts
- Convertir les coordonnées du pointeur en NDC : x et y entre -1 et +1. Le haut-gauche vaut (-1,+1), le centre (0,0), le bas-droite (+1,-1).
- Construire le rayon avec Raycaster.setFromCamera(ndc, camera). Toujours normaliser par le rectangle du canvas, pas par la fenêtre entière si le canvas n'occupe pas tout l'écran.
- Les intersections sont triées de la plus proche à la plus éloignée ; elles exposent notamment distance, point, face, uv et object.
- intersectObjects(roots, true) parcourt les descendants. Limiter les racines testées pour contrôler le coût CPU.
- Un mesh enfant peut hériter d'une action depuis un parent via userData.actionId.
- Pour respecter l'occlusion, inclure dans les racines de picking les objets interactifs ET les obstacles visuels. La première intersection est décisive : si elle n'a pas d'action, elle bloque la sélection. Raycaster.layers filtre les objets testés ; un obstacle absent de la couche ne bloquera pas.
- Hover souris coalescé avec requestAnimationFrame ; sélection clic/tap sur pointerdown/pointerup primaire avec seuil de déplacement de 8 px ; pointercancel annule et libère la capture.
- Le canvas n'est jamais le seul moyen d'action : fournir des boutons HTML natifs avec libellés, focus visible et activation clavier. WCAG 2.1.1 demande l'accès clavier ; WCAG 2.2 SC 2.5.7 prévoit une alternative au glissement ; SC 2.5.8 définit une cible minimale de 24×24 CSS px sous conditions, tandis que 44×44 px est le critère renforcé AAA.

### Livrable
Création de ScenePicker : index des actionId, conversion NDC, mise à jour des matrices monde, Raycaster, sélection du premier hit, remontée des parents, hover souris sur RAF, clic/tap avec seuil, annulation, API selectById pour commandes HTML et destroy idempotent.

Exemple de commandes sémantiques :
~~~html
<div class="scene-controls" aria-label="Objets de la scène">
  <button type="button" data-object-id="orb">Sélectionner la sphère</button>
  <button type="button" data-object-id="ring">Sélectionner l’anneau</button>
</div>
<p id="scene-status" aria-live="polite"></p>
~~~

Intégration tactile de départ : touch-action: pan-y pinch-zoom ; commandes avec une zone de confort de 44×44 CSS px et focus-visible.

### Vérification
- Node.js 22.16.0 ; TypeScript 5.8.3.
- Compilation tsc --strict : 0 diagnostic, mais avec déclarations ambiantes locales minimales, pas les types officiels Three.js.
- Harnais Node simulant canvas, caméra, scène, Raycaster et PointerEvents.
- PASS : conversion NDC ; action sur parent ; obstacle plus proche bloque l'objet arrière ; glissement non interprété comme clic ; API selectById valide/invalide ; hover coalescé sur une RAF ; pointercancel libère la capture ; dimensions canvas nulles ; destroy appelé deux fois.
- Une assertion flottante exacte a d'abord échoué à cause de l'arrondi binaire (-0.19999999999999996) ; remplacée par une comparaison avec tolérance. Le harnais final passe.

### Limites et lacunes
Pas de vrai package Three.js ni de vrais triangles/rendu dans cette séance ; pas de test navigateur, mobile physique, Safari/iOS, Android réel, WebXR, shader déformant, texture à trous alpha ou scène volumineuse. Le code est un prototype logique, pas une preuve de performance GPU ou d'accessibilité certifiée. Prochaine vérification : Three.js r188 réel, caméra perspective, meshes et occluders réels, puis contrôles caméra.

### Sources
- Three.js Raycaster API : https://threejs.org/docs/pages/Raycaster
- Three.js Picking : https://threejs.org/manual/pages/picking.html
- Three.js Object3D : https://threejs.org/docs/pages/Object3D.html
- W3C WCAG 2.2 : https://www.w3.org/TR/WCAG22/
- W3C Keyboard 2.1.1 : https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html

**Intégrité :** aucun fichier applicatif, branche produit, PR, release ou déploiement modifié.


### Annexe — Source complète du prototype ScenePicker

Le code ci-dessous est le module compilé et exécuté dans le harnais synthétique décrit plus haut.

~~~typescript
import type { Camera, Object3D, Raycaster, Vector2 } from 'three';

type PickerIntersection = { object: Object3D; distance: number };
type PickerRaycaster = Pick<Raycaster, 'setFromCamera' | 'intersectObjects'>;
type PickerHandlers = {
  onSelect: (actionId: string | null) => void;
  onHover?: (actionId: string | null) => void;
};
type PointerStart = { id: number; x: number; y: number };

export class ScenePicker {
  private readonly ndc = { x: 0, y: 0 } as Vector2;
  private readonly actionables = new Map<string, Object3D>();
  private pointerStart: PointerStart | null = null;
  private hoverPoint: { x: number; y: number } | null = null;
  private hoverFrame: number | null = null;
  private hoveredId: string | null = null;
  private destroyed = false;

  constructor(
    private readonly canvas: HTMLElement,
    private readonly scene: Object3D,
    private readonly camera: Camera,
    private readonly pickRoots: Object3D[],
    private readonly raycaster: PickerRaycaster,
    private readonly handlers: PickerHandlers,
    private readonly movementThreshold = 8,
  ) {
    this.indexActionables();
    canvas.addEventListener('pointerdown', this.onPointerDown);
    canvas.addEventListener('pointerup', this.onPointerUp);
    canvas.addEventListener('pointercancel', this.onPointerCancel);
    canvas.addEventListener('pointermove', this.onPointerMove);
    canvas.addEventListener('pointerleave', this.onPointerLeave);
  }

  private indexActionables(): void {
    const visit = (object: Object3D): void => {
      const id = object.userData.actionId;
      if (typeof id === 'string' && id.length > 0) this.actionables.set(id, object);
      for (const child of object.children) visit(child);
    };
    for (const root of this.pickRoots) visit(root);
  }

  private getActionId(object: Object3D): string | null {
    let current: Object3D | null = object;
    while (current) {
      const id = current.userData.actionId;
      if (typeof id === 'string' && this.actionables.has(id)) return id;
      current = current.parent;
    }
    return null;
  }

  private pick(clientX: number, clientY: number): string | null {
    const rect = this.canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return null;

    this.ndc.x = ((clientX - rect.left) / rect.width) * 2 - 1;
    this.ndc.y = 1 - ((clientY - rect.top) / rect.height) * 2;

    this.scene.updateMatrixWorld(true);
    this.camera.updateMatrixWorld(true);
    this.raycaster.setFromCamera(this.ndc, this.camera);

    const hits = this.raycaster.intersectObjects(this.pickRoots, true) as PickerIntersection[];
    if (hits.length === 0) return null;
    return this.getActionId(hits[0].object);
  }

  private onPointerDown = (event: PointerEvent): void => {
    if (this.destroyed || !event.isPrimary) return;
    if (event.pointerType === 'mouse' && event.button !== 0) return;
    if (this.pointerStart) return;
    this.pointerStart = { id: event.pointerId, x: event.clientX, y: event.clientY };
    try { this.canvas.setPointerCapture(event.pointerId); } catch { /* optional */ }
  };

  private onPointerUp = (event: PointerEvent): void => {
    const start = this.pointerStart;
    if (!start || start.id !== event.pointerId) return;
    this.pointerStart = null;
    try {
      if (this.canvas.hasPointerCapture(event.pointerId)) this.canvas.releasePointerCapture(event.pointerId);
    } catch { /* browser may already have released it */ }
    if (Math.hypot(event.clientX - start.x, event.clientY - start.y) > this.movementThreshold) return;
    this.handlers.onSelect(this.pick(event.clientX, event.clientY));
  };

  private onPointerCancel = (event: PointerEvent): void => {
    if (this.pointerStart?.id !== event.pointerId) return;
    this.pointerStart = null;
    try {
      if (this.canvas.hasPointerCapture(event.pointerId)) this.canvas.releasePointerCapture(event.pointerId);
    } catch { /* pointer capture may already be gone */ }
  };

  private onPointerMove = (event: PointerEvent): void => {
    if (this.destroyed || event.pointerType !== 'mouse' || this.pointerStart) return;
    this.hoverPoint = { x: event.clientX, y: event.clientY };
    if (this.hoverFrame === null) this.hoverFrame = requestAnimationFrame(this.flushHover);
  };

  private flushHover = (): void => {
    this.hoverFrame = null;
    if (this.destroyed || !this.hoverPoint) return;
    const point = this.hoverPoint;
    this.hoverPoint = null;
    const nextId = this.pick(point.x, point.y);
    if (nextId === this.hoveredId) return;
    this.hoveredId = nextId;
    this.handlers.onHover?.(nextId);
  };

  private onPointerLeave = (event: PointerEvent): void => {
    if (event.pointerType !== 'mouse' || this.pointerStart) return;
    this.hoverPoint = null;
    if (this.hoverFrame !== null) cancelAnimationFrame(this.hoverFrame);
    this.hoverFrame = null;
    if (this.hoveredId !== null) {
      this.hoveredId = null;
      this.handlers.onHover?.(null);
    }
  };

  public selectById(actionId: string): void {
    if (this.destroyed) return;
    this.handlers.onSelect(this.actionables.has(actionId) ? actionId : null);
  }

  public destroy(): void {
    if (this.destroyed) return;
    this.destroyed = true;
    this.canvas.removeEventListener('pointerdown', this.onPointerDown);
    this.canvas.removeEventListener('pointerup', this.onPointerUp);
    this.canvas.removeEventListener('pointercancel', this.onPointerCancel);
    this.canvas.removeEventListener('pointermove', this.onPointerMove);
    this.canvas.removeEventListener('pointerleave', this.onPointerLeave);
    if (this.hoverFrame !== null) cancelAnimationFrame(this.hoverFrame);
    this.hoverFrame = null;
    if (this.pointerStart) {
      try {
        if (this.canvas.hasPointerCapture(this.pointerStart.id)) {
          this.canvas.releasePointerCapture(this.pointerStart.id);
        }
      } catch { /* defensive cleanup */ }
    }
    this.pointerStart = null;
    this.hoverPoint = null;
    this.actionables.clear();
  }
}
~~~


---

## Séance technique — GLSL, ShaderMaterial, déformation de vertex, Fresnel et post-processing

**Date :** 2026-12-31  
**Statut :** étudiée ; livrable TypeScript/GLSL produit. Compilation TypeScript stricte réussie avec déclaration locale minimale pour Three.js. Tests numériques de bornes réussis sur 100 000 échantillons. **Pas de compilation GLSL par un vrai pilote GPU, pas de navigateur graphique, pas de mesure de performances. Pas de note attribuée.**

### Objectifs
- Expliquer la différence entre vertex shader et fragment shader.
- Distinguer attribute, uniform et varying.
- Transmettre UV, normales, direction caméra et temps entre les étapes GPU.
- Déformer les sommets sans déplacer le CPU chaque frame.
- Construire un effet holographique avec bandes, scanlines, Fresnel et transparence.
- Relier les paramètres GLSL à Three.js par ShaderMaterial.uniforms.
- Comprendre l'ordre d'un pipeline post-processing et le rôle du bloom.
- Identifier les coûts GPU et les risques de compatibilité/couleur.

### 1. Modèle mental GPU

Pipeline simplifié :
1. **Vertex shader** : exécuté pour chaque sommet ; lit les attributs (position, normale, UV), calcule la position clip et transmet des données interpolées.
2. **Rasterisation** : transforme les triangles en fragments candidats.
3. **Fragment shader** : exécuté pour chaque fragment couvert ; calcule couleur et alpha.
4. **Tests et blending** : profondeur, stencil et mélange selon l'état de rendu.
5. **Post-processing optionnel** : la scène rendue en texture passe par un ou plusieurs effets plein écran avant l'affichage.

Vocabulaire :
- **attribute** : donnée propre à chaque sommet, par exemple position, normal, uv.
- **uniform** : valeur commune aux invocations d'un draw call, par exemple temps, amplitude, couleurs ou texture.
- **varying** (GLSL ES 1.00) : donnée interpolée entre vertex et fragment shader.
- **vec2, vec3, vec4** : vecteurs de 2, 3 ou 4 composantes ; float : scalaire.
- **mix(a,b,t)** : interpolation ; clamp : borne ; smoothstep : transition lissée ; dot : produit scalaire ; normalize : vecteur unitaire.
- sin, cos, pow, fract : fonctions mathématiques utiles pour motifs et animation.

Three.js ShaderMaterial injecte plusieurs attributs/uniforms standards, notamment position, normal, uv, modelViewMatrix, projectionMatrix et normalMatrix. Ne pas les redéclarer arbitrairement comme des variables custom. ShaderMaterial est destiné à WebGLRenderer ; RawShaderMaterial est plus bas niveau et ne reçoit pas les mêmes déclarations automatiques. Source : https://threejs.org/docs/pages/ShaderMaterial

### 2. Déformation de géométrie au vertex shader

~~~glsl
float wave = sin(position.y * uFrequency + uTime) * 0.5;
vec3 displaced = position + normal * (wave * uAmplitude);
vec4 mvPosition = modelViewMatrix * vec4(displaced, 1.0);
gl_Position = projectionMatrix * mvPosition;
~~~

La déformation se fait côté GPU. La densité de géométrie compte : une sphère avec peu de segments ne peut pas produire une silhouette ondulée détaillée, quelle que soit la qualité du shader. La normale utilisée reste celle de la géométrie initiale ; pour une déformation forte, recalculer/approximer les normales ou utiliser une technique adaptée, sinon l'éclairage peut paraître incorrect.

### 3. Fresnel et hologramme

Effet Fresnel : les bords d'une surface paraissent plus lumineux lorsque la normale devient presque perpendiculaire à la direction caméra.

~~~glsl
float facing = clamp(dot(normalize(vViewNormal), normalize(vViewDirection)), 0.0, 1.0);
float fresnel = pow(1.0 - facing, 2.4);
~~~

Combinaison :
- bands : mélange de deux couleurs au moyen d'une onde lente ;
- scan : fines lignes animées ;
- fresnel : bord lumineux dépendant de la caméra ;
- alpha : transparence limitée pour conserver la lisibilité ;
- uGlow : intensité de couleur, potentiellement supérieure à 1.0 en espace linéaire pour contribuer au bloom selon le pipeline.

### 4. Livrable — HologramShell

Deux shaders et un wrapper TypeScript ont été écrits :
- vertex shader : déformation composée de deux ondes, amplitude réglable, position en espace vue, normale transformée ;
- fragment shader : Fresnel, bandes cyan/violet, scanlines, alpha borné, intensité lumineuse et chunks de tone mapping/espace couleur ;
- createHologramMaterial() : uniforms, couleurs THREE.Color, transparence, depthWrite:false, FrontSide ;
- updateHologramTime() : temps en secondes, figé à zéro si prefers-reduced-motion est actif.

Paramètres initiaux :
- uAmplitude = 0.035 unité locale ;
- uFrequency = 5.5 ;
- uGlow = 1.6 ;
- couleurs cyan #00e5ff et violet #a855f7 ;
- temps animé uniquement si le mouvement est autorisé.

Le matériau est pensé comme une coque holographique au-dessus d'un mesh de base, légèrement agrandie pour éviter le z-fighting. depthWrite:false réduit certains conflits de transparence, mais ne résout pas tous les problèmes de tri des objets transparents.

### 5. Intégration Three.js — post-processing

~~~ts
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

renderer.toneMapping = THREE.ACESFilmicToneMapping;
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(
  new THREE.Vector2(width, height),
  0.7,  // strength
  0.35, // radius
  0.85  // luminance threshold
);
composer.addPass(bloom);
composer.addPass(new OutputPass());

// Dans la boucle de rendu :
composer.render(deltaSeconds);

// Au redimensionnement :
composer.setSize(width, height);
~~~

Le pipeline rend d'abord la scène vers une texture, puis applique les passes dans l'ordre. OutputPass est généralement placé à la fin pour la conversion de couleur et le tone mapping. UnrealBloomPass produit une chaîne de textures bloom multi-résolution ; il est plus coûteux qu'un BloomPass simple. Le tone mapping doit être activé pour UnrealBloomPass. Sources :
- https://threejs.org/manual/pages/post-processing.html
- https://threejs.org/docs/pages/UnrealBloomPass

### 6. Gestion des couleurs — point critique

Les couleurs écran sont normalement affichées en sRGB. Les calculs d'éclairage et de rendu doivent tenir compte des espaces linéaires. Les matériaux ShaderMaterial/RawShaderMaterial personnalisés doivent effectuer leur conversion de sortie ; pour ShaderMaterial, le chunk #include <colorspace_fragment> est généralement nécessaire. Si le tone mapping est utilisé, intégrer également #include <tonemapping_fragment>. OutputPass assure la conversion de sortie dans une chaîne de post-processing. Source : https://threejs.org/manual/pages/color-management.html

Ne pas supposer qu'une valeur vec3(1.0) correspond toujours au même résultat visuel que la couleur CSS #ffffff si le pipeline d'espace couleur n'est pas cohérent.

### 7. Performance et contraintes
- Le fragment shader est exécuté par fragment couvert : un effet coûteux sur un objet occupant tout l'écran peut coûter davantage que le même effet sur un petit objet.
- Réduire les opérations coûteuses répétées par fragment ; éviter les boucles dynamiques et fonctions transcendantes superflues dans les effets plein écran.
- Limiter les passes post-processing ; chaque passe peut nécessiter des lectures/écritures de textures supplémentaires.
- Bloom, transparence et overdraw peuvent augmenter le coût.
- Réduire le DPR et/ou la résolution des passes sur mobile ; ne pas rendre systématiquement en pleine résolution native.
- Garder un fallback DOM/CSS lisible si WebGL échoue ; les effets ne doivent pas porter le contenu essentiel.
- Respecter prefers-reduced-motion : temps figé, animation suspendue ou version statique.
- Les uniforms peuvent changer librement, mais modifier certaines caractéristiques structurelles d'un matériau après sa première compilation peut nécessiter material.needsUpdate = true et déclencher une recompilation potentiellement coûteuse. Source : https://threejs.org/manual/pages/how-to-update-things.html
- Libérer géométries, matériaux, textures et passes inutilisés avec dispose(). Source : https://threejs.org/manual/pages/how-to-dispose-of-objects.html

### 8. Exercice effectué — contrôle numérique

La fonction d'onde est 0.55 * sin(A) + 0.45 * sin(B). Par inégalité triangulaire, sa valeur absolue ne peut dépasser 0.55 + 0.45 = 1. Avec amplitude 0.035, le déplacement local théorique reste donc dans ±0.035 unité le long de la normale.

Échantillonnage numérique de 100 000 combinaisons :
- maximum absolu observé de l'onde : 0.999999717 ;
- amplitude maximale de déplacement : 0.035 (borne théorique) ;
- alpha généré dans l'intervalle [0.12, 0.82] ;
- aucune valeur alpha hors de l'intervalle prévu.

Ce test valide les bornes de la formule, pas son rendu graphique ni ses performances GPU.

### 9. Vérification du code

Environnement :
- Node.js 22.16.0.
- TypeScript 5.8.3.
- tsc --strict --noEmit --target ES2022 --module ES2022 --moduleResolution bundler --lib ES2022,DOM : 0 diagnostic avec un stub local minimal pour les signatures Three.js utilisées.
- Les deux shaders sont inclus dans les chaînes TypeScript et le wrapper expose les uniforms utilisés.
- glslangValidator indisponible ; pas de compilation GLSL native.
- Pas de navigateur graphique réel ni de GPU ; aucun claim de shader compilé ou rendu validé.

**Statut :** logique TypeScript et bornes mathématiques vérifiées ; compilation GPU et qualité visuelle encore à valider.

### Évaluation

**Non notée.** La séance est un apprentissage avec un livrable concret, mais l'absence de compilation GLSL et de rendu navigateur empêche une évaluation pratique fiable. Aucune maîtrise indépendante n'est revendiquée.

### Lacunes et prochaine étape
1. Valider les shaders sur Three.js r188 réel dans un navigateur WebGL2.
2. Comparer le rendu avec et sans bloom, mesurer les draw calls et le coût de frame.
3. Ajouter un effet de profondeur et des particules avec une option mobile réduite.
4. Étudier les shaders de post-processing personnalisés et les matériaux nodaux/TSL.
5. Continuer ensuite le pipeline d'assets Blender → glTF/GLB.

### Sources consultées
- Three.js — ShaderMaterial : https://threejs.org/docs/pages/ShaderMaterial
- Three.js — Post Processing : https://threejs.org/manual/pages/post-processing.html
- Three.js — UnrealBloomPass : https://threejs.org/docs/pages/UnrealBloomPass
- Three.js — Three.js and Shadertoy : https://threejs.org/manual/pages/shadertoy.html
- Three.js — Color Management : https://threejs.org/manual/pages/color-management.html
- Three.js — How to update things : https://threejs.org/manual/pages/how-to-update-things.html
- Three.js — How to dispose of objects : https://threejs.org/manual/pages/how-to-dispose-of-objects.html
- Three.js — WebGLRenderer diagnostics : https://threejs.org/docs/pages/WebGLRenderer.html

**Intégrité :** seul le carnet pédagogique autorisé est modifié ; aucun fichier applicatif, branche produit, PR, release ou déploiement.


### Annexe — Code complet HologramShell (TypeScript + GLSL)

~~~typescript
import { Color, FrontSide, ShaderMaterial } from 'three';

export const hologramVertexShader = `
uniform float uTime;
uniform float uAmplitude;
uniform float uFrequency;
varying vec2 vUv;
varying vec3 vViewNormal;
varying vec3 vViewDirection;
varying float vWave;

void main() {
  vUv = uv;
  float wave = sin(position.y * uFrequency + uTime * 1.2) * 0.55
             + sin(position.x * uFrequency * 0.7 - uTime) * 0.45;
  vec3 displaced = position + normal * (wave * uAmplitude);
  vec4 mvPosition = modelViewMatrix * vec4(displaced, 1.0);
  vViewNormal = normalize(normalMatrix * normal);
  vViewDirection = normalize(-mvPosition.xyz);
  vWave = wave;
  gl_Position = projectionMatrix * mvPosition;
}
`;

export const hologramFragmentShader = `
uniform float uTime;
uniform float uGlow;
uniform vec3 uColorA;
uniform vec3 uColorB;
varying vec2 vUv;
varying vec3 vViewNormal;
varying vec3 vViewDirection;
varying float vWave;

void main() {
  float facing = clamp(dot(normalize(vViewNormal), normalize(vViewDirection)), 0.0, 1.0);
  float fresnel = pow(1.0 - facing, 2.4);
  float scan = smoothstep(0.94, 1.0, 0.5 + 0.5 * sin(vUv.y * 240.0 - uTime * 5.0));
  float bands = 0.5 + 0.5 * sin(vUv.y * 28.0 - uTime * 1.8);
  vec3 holo = mix(uColorA, uColorB, bands);
  float alpha = clamp(0.12 + fresnel * 0.52 + scan * 0.18, 0.0, 0.82);
  vec3 color = holo * (0.25 + fresnel * 1.3 + scan * 0.6) * uGlow * (0.92 + 0.08 * vWave);
  gl_FragColor = vec4(color, alpha);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}
`;

export function createHologramMaterial(): ShaderMaterial {
  return new ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uAmplitude: { value: 0.035 },
      uFrequency: { value: 5.5 },
      uGlow: { value: 1.6 },
      uColorA: { value: new Color('#00e5ff') },
      uColorB: { value: new Color('#a855f7') },
    },
    vertexShader: hologramVertexShader,
    fragmentShader: hologramFragmentShader,
    transparent: true,
    depthWrite: false,
    side: FrontSide,
    toneMapped: true,
  });
}

export function updateHologramTime(
  material: ShaderMaterial,
  elapsedSeconds: number,
  reducedMotion: boolean,
): void {
  material.uniforms.uTime.value = reducedMotion ? 0 : elapsedSeconds;
}
~~~

### Exemple d'attachement à une sphère

~~~ts
const geometry = new THREE.SphereGeometry(1, 96, 64);
const hologram = createHologramMaterial();
const shell = new THREE.Mesh(geometry, hologram);
shell.scale.setScalar(1.006); // coque très légèrement décalée
scene.add(shell);

// Dans la boucle de rendu, seulement si le mouvement est autorisé :
updateHologramTime(hologram, elapsedSeconds, prefersReducedMotion);
~~~

Note : la coque doit être testée avec un mesh opaque sous-jacent et une caméra réelle. Le léger facteur d'échelle est un point de départ, pas une valeur universelle.


### Séance 16 — Audit correctif du shader holographique et validation GPU bloquée (2026-12-31)

**Objectif :** reprendre le livrable HologramShell de la séance précédente, vérifier le code réellement enregistré, corriger les défauts de source, puis tenter une compilation et un rendu WebGL2 réels.

#### 1. Audit du code enregistré

La lecture de l'annexe a révélé un défaut concret : les délimiteurs de template TypeScript étaient écrits avec un antislash avant les accents graves (`\``). Dans le fichier source, ces caractères étaient littéraux et rendaient les deux chaînes GLSL invalides en TypeScript. La version de l'annexe a été corrigée en retirant ces antislashs, sans changer les équations du shader.

#### 2. Vérification TypeScript

- Reconstitution du module complet HologramShell avec les chaînes GLSL corrigées.
- Compilation exécutée avec TypeScript 5.8.3 en mode strict :
  `tsc --strict --noEmit --target ES2022 --module ES2022 --moduleResolution bundler --lib ES2022,DOM /tmp/three.d.ts /tmp/hologram.ts`
- Résultat : **0 diagnostic**.
- Limite : `three.d.ts` est un stub local minimal ; ce résultat valide la syntaxe TypeScript et le contrat minimal utilisé, pas la compatibilité complète avec les déclarations officielles Three.js r188, ni la compilation GLSL.

#### 3. Tentative de compilation GPU

Un banc de test GLSL WebGL2 isolé a été préparé à partir des deux shaders. Le navigateur Chromium local est présent, mais le lancement headless avec ANGLE/SwiftShader n'a pas pu initialiser EGL : erreur XCB / EGL_NOT_INITIALIZED. Le processus a été arrêté après délai d'attente.

En parallèle, le téléchargement du module Three.js r188 depuis jsDelivr a échoué à cause d'une résolution DNS indisponible (`Could not resolve host: cdn.jsdelivr.net`). Aucun navigateur distant contrôlable n'est exposé par les connecteurs disponibles dans cette session.

**Résultat :** aucune compilation GLSL, aucun lien de programme GPU et aucun rendu WebGL2 ne sont déclarés réussis. Le test numérique antérieur reste uniquement une vérification mathématique des bornes ; il ne remplace pas une compilation GPU.

#### 4. Revue technique et points de vigilance

- `ShaderMaterial` est destiné à `WebGLRenderer`; Three.js documente le passage des uniforms et attributs intégrés. Les uniforms doivent correspondre exactement aux noms utilisés dans les shaders.
- Les chunks `tonemapping_fragment` et `colorspace_fragment` sont conservés dans le fragment shader afin de respecter la chaîne de sortie Three.js lorsque `toneMapped: true`.
- Le matériau transparent avec `depthWrite: false` est un choix de départ pour une coque holographique superposée à un mesh opaque ; il faut vérifier le tri, le rendu des faces et le halo sur une scène réelle.
- La normale utilisée pour le Fresnel n'est pas recalculée à partir de la surface déformée. L'approximation est acceptable pour une petite amplitude initiale, mais un effet de déformation plus fort nécessitera une normale cohérente ou une approche différente.
- La coque légèrement agrandie à 1.006 est une hypothèse de départ, pas une valeur universelle ; contrôler les intersections et artefacts visuels en situation réelle.
- La formule de scanline et les valeurs d'alpha/intensité doivent être ajustées visuellement sur plusieurs tailles d'écran ; aucun jugement esthétique ou de performance n'est établi à ce stade.

#### 5. Évaluation

**Non notée.** L'audit a identifié et corrigé un défaut de code réel, et le TypeScript passe le contrôle strict avec stub. Mais l'objectif principal de la séance — compiler et rendre le shader sur un GPU WebGL2 — n'a pas pu être exécuté. Aucun score ne serait justifié.

#### 6. Prochaine étape

1. Obtenir un environnement de navigateur avec WebGL2 opérationnel et accès à Three.js r188 (ou un paquet local vérifié).
2. Compiler les shaders et vérifier les logs vertex/fragment ainsi que le statut de link.
3. Rendre la coque sur une sphère avec un mesh opaque sous-jacent ; inspecter transparence, Fresnel, scanlines, z-fighting et gestion colorimétrique.
4. Comparer avec/sans post-processing bloom, puis mesurer le temps de frame et les compteurs renderer.info.
5. Ensuite seulement, passer aux effets de profondeur, particules et pipeline Blender → glTF/GLB.

**Sources consultées :**
- Three.js — ShaderMaterial : https://threejs.org/docs/pages/ShaderMaterial
- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer
- Three.js — Color Management : https://threejs.org/manual/pages/color-management.html
- Three.js — Post Processing : https://threejs.org/manual/pages/post-processing.html

**Intégrité :** seul le carnet pédagogique autorisé est modifié. Aucun fichier applicatif, autre dépôt, branche produit, PR, release ou déploiement n'a été touché.


### Séance 17 — Validation réelle HologramShell et post-processing Three.js r188 (2026-12-31)

**Objectifs observables**
- Compiler et lier les vertex/fragment shaders HologramShell dans un navigateur WebGL2.
- Rendre la coque holographique avec un mesh opaque de base.
- Vérifier le pipeline réel EffectComposer → RenderPass → UnrealBloomPass → OutputPass.
- Observer les erreurs GPU, les compteurs de rendu et la différence de sortie avec/sans bloom.

#### 1. Environnement réel

- Navigateur Chromium distant isolé piloté par agent-browser.
- Import réel et épinglé : Three.js **0.188.0 (r188)** depuis jsDelivr.
- Contexte graphique : WebGL2 disponible ; renderer déclaré par le navigateur : « WebKit WebGL ».
- Viewport de test : 320 × 240 ; DPR 1 pour le test comparatif.
- La session navigateur était isolée ; aucun cookie ni compte utilisateur n'a été utilisé.

#### 2. Compilation et rendu du shader HologramShell

Le code HologramShell de l'annexe a été chargé dans un ShaderMaterial réel avec :
- une sphère opaque MeshStandardMaterial comme surface de base ;
- une coque ShaderMaterial légèrement plus grande ;
- déformation vertex à deux ondes ;
- Fresnel, bandes cyan/violet, scanlines, alpha et uniforms ;
- chunks tone mapping et colorspace.

**Résultat mesuré après renderer.compile() et trois render() :**
- Three.js revision : 188.
- WebGL2 : true.
- erreurs remontées par renderer.debug.onShaderError : 0.
- programmes GPU présents : 2.
- appels de rendu : 2.
- triangles : 18 112.
- gl.getError() : 0 (NO_ERROR).
- canvas : 320 × 240.

Une première tentative de banc de test avait aplati les retours à la ligne et placé les directives GLSL #include au milieu d'une ligne ; le compilateur a alors signalé un caractère # invalide. Le banc de test a été corrigé pour préserver les lignes des directives, puis le shader a compilé sans erreur. Cette première erreur provenait du banc de test, pas du code source correctement formaté.

#### 3. Validation du post-processing

Import réel des addons r188 :
- EffectComposer
- RenderPass
- UnrealBloomPass
- OutputPass

Chaîne exécutée :
`RenderPass(scene,camera) → UnrealBloomPass → OutputPass`

Paramètres du test :
- viewport 320 × 240 ;
- strength 0.7 ;
- radius 0.35 ;
- threshold 0.85 ;
- tone mapping ACES activé ;
- `renderer.info.autoReset = false` pour agréger les compteurs entre les passes.

**Comparaison mesurée sur une image :**

| Mesure | Rendu direct | Avec bloom |
|---|---:|---:|
| Draw calls | 2 | 16 |
| Triangles | 18 112 | 18 126 |
| Erreurs shader | 0 | 0 |
| Erreur WebGL | 0 | 0 |

Des échantillons de pixels ont été lus sur neuf coordonnées du framebuffer. Les valeurs ont changé entre le rendu direct et le rendu post-traité, ce qui confirme que la chaîne a produit une sortie différente. Cette mesure n'est pas une évaluation esthétique ni une mesure de FPS.

**Interprétation :** le pipeline de bloom ajoute ici 14 draw calls par rapport au rendu direct dans ce test précis. Cela illustre le coût structurel des passes ; ce nombre n'est pas un seuil universel et dépend de la résolution, des passes, des objets et de la version.

#### 4. Connaissances consolidées

- EffectComposer orchestre une chaîne ordonnée de passes ; la dernière passe activée est rendue à l'écran.
- RenderPass produit l'image de la scène ; les effets suivants traitent le résultat précédent.
- UnrealBloomPass extrait les hautes luminances au-dessus du threshold, les floute à plusieurs échelles puis les recombine.
- OutputPass effectue la sortie colorimétrique et le tone mapping ; il se place généralement à la fin de la chaîne.
- Pour agréger renderer.info sur plusieurs appels de rendu d'un composer, désactiver l'auto-reset puis appeler reset() avant la mesure.
- Utiliser composer.render(deltaSeconds) au lieu de renderer.render(scene,camera) lorsque le pipeline post-processing est actif.
- Au redimensionnement, mettre à jour caméra, renderer et composer ; le composer gère ses buffers internes et ses passes.
- Les passes et le composer possèdent des ressources GPU ; appeler dispose() lorsque le pipeline n'est plus utilisé.

#### 5. Limites et incertitudes

- Test réel dans un navigateur distant WebGL2, mais pas sur le téléphone physique du directeur.
- Un seul viewport fixe 320 × 240 ; aucune mesure de FPS, frame time p95, température, consommation ou mémoire GPU.
- Une seule frame de comparaison bloom ; aucun benchmark statistique.
- Les échantillons de pixels confirment une différence numérique, pas une appréciation visuelle experte.
- Le test ne valide pas encore le comportement du contrôleur complet, ResizeObserver, reduced-motion, perte/restauration de contexte et multi-instance avec le bloom.
- Le coût du bloom peut être sensiblement différent sur mobile ou à grande résolution.

#### 6. Évaluation

**Non notée.** L'exécution GPU réelle fournit une preuve d'intégration technique, mais le scénario reste ciblé et ne constitue pas une évaluation complète de transfert ou une revue indépendante. Aucun examinateur indépendant n'a été invoqué.

#### 7. Sources officielles consultées

- Three.js — EffectComposer : https://threejs.org/docs/pages/EffectComposer
- Three.js — Post Processing : https://threejs.org/manual/pages/post-processing.html
- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer
- Three.js — UnrealBloomPass : https://threejs.org/docs/pages/UnrealBloomPass

**Méthode :** le banc de test conserve désormais les retours à la ligne GLSL et vérifie le statut GPU via le callback de diagnostic, gl.getError(), les compteurs renderer.info et des échantillons du framebuffer. Le premier essai incorrect est conservé dans le récit pour assurer la traçabilité ; il n'est pas présenté comme un défaut du shader.

**Prochaine étape :** effets de profondeur et particules (points, sprites, instancing, shader d'animation), puis shader de post-processing personnalisé, avec budgets de rendu mobile et tests de réduction de mouvement.

**Intégrité :** seul learning-academy/PROGRESS.md est modifié. Aucun fichier applicatif, autre dépôt, branche produit, PR, release ou déploiement n'a été touché.


### Séance 18 — Profondeur, champs de particules et instancing Three.js (2026-12-31)

**Objectifs observables**
- Distinguer un nuage de points, des sprites et un ensemble d'objets instanciés.
- Construire un champ déterministe à partir d'un BufferGeometry.
- Animer les particules sur GPU via un uniform temporel dans un ShaderMaterial.
- Comparer un objet Points et un InstancedMesh avec le même nombre d'éléments.
- Expliquer le rôle du depthTest, depthWrite, blending, perspective, occlusion et frustum culling.
- Établir des règles de réduction de charge adaptées au mobile sans inventer de seuil universel.

#### 1. Modèles de représentation

| Technique | Représentation | Cas d'usage | Limites |
|---|---|---|---|
| Points + BufferGeometry | Un sommet par particule, dessiné comme point rasterisé | poussière, étoiles, pluie stylisée, particules nombreuses et simples | taille/forme du point limitée par l'API GPU ; peu adapté aux silhouettes complexes |
| Sprite | Plan 2D orienté vers la caméra | halo, flamme, particule texturée, billboard | transparence, tri et overdraw ; un sprite n'implique pas automatiquement un batch |
| InstancedMesh | Plusieurs copies d'une même géométrie et d'un même matériau, avec matrices par instance | petits objets 3D répétés, débris, cubes, cristaux | géométrie plus coûteuse que des points ; les instances partagent géométrie/matériau |
| Mesh individuel | Objet distinct | petit nombre d'objets interactifs différents | peut multiplier les objets et draw calls |

Three.js décrit Points comme un objet qui dessine un point à chaque sommet d'une BufferGeometry ; PointsMaterial contrôle notamment la taille et l'atténuation par la distance. InstancedMesh sert à rendre beaucoup de copies d'une même géométrie avec moins de draw calls.

#### 2. Géométrie et génération déterministe

Un BufferGeometry contient les attributs GPU (positions, normales, UV, couleurs, etc.). Pour un champ statique, créer une Float32Array une seule fois, l'attacher comme attribut position, puis réutiliser le buffer. Une graine pseudo-aléatoire fixe permet de reproduire exactement le même nuage entre deux tests.

Exemple de générateur reproductible :

~~~ts
export function makeParticlePositions(count: number, seed = 123456789): Float32Array {
  let state = seed >>> 0;
  const random = (): number => {
    state = (1664525 * state + 1013904223) >>> 0;
    return state / 4294967296;
  };

  const positions = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    positions[i * 3] = (random() - 0.5) * 8;
    positions[i * 3 + 1] = (random() - 0.5) * 5;
    positions[i * 3 + 2] = (random() - 0.5) * 5;
  }
  return positions;
}
~~~

Le buffer est créé au montage, pas dans la boucle de rendu. Pour un système statique dont les positions ne changent pas sur CPU, il n'est pas nécessaire de réécrire l'attribut à chaque frame.

#### 3. Animation GPU par uniform

Le test a utilisé un ShaderMaterial :
- vertex shader : déplace chaque particule sur l'axe Y par une onde sinusoïdale calculée à partir de la position et de uTime ;
- fragment shader : utilise gl_PointCoord pour découper le point en disque et adoucir son alpha ;
- uTime est actualisé une fois par frame ;
- aucune position individuelle n'est renvoyée au CPU à chaque frame.

Extrait des shaders utilisés dans le banc de test :

~~~glsl
// Vertex shader
uniform float uTime;
void main() {
  vec3 p = position;
  p.y += 0.12 * sin(uTime + position.x * 1.7 + position.z);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_PointSize = 3.0 * (8.0 / max(1.0, -mv.z));
  gl_Position = projectionMatrix * mv;
}

// Fragment shader
void main() {
  vec2 q = gl_PointCoord - 0.5;
  float d = length(q);
  if (d > 0.5) discard;
  float alpha = 1.0 - smoothstep(0.25, 0.5, d);
  gl_FragColor = vec4(0.1, 0.8, 1.0, alpha);
}
~~~

Le facteur de taille est un choix visuel de démonstration, pas une formule de calibration universelle. En production, borner la taille de point et vérifier les limites matérielles ; si l'effet exige des textures ou des formes complexes, utiliser des sprites ou une géométrie instanciée.

#### 4. Profondeur, transparence et occlusion

- Perspective : les objets éloignés occupent généralement moins de pixels ; c'est un indice de profondeur.
- Depth test : compare la profondeur du fragment au depth buffer. Le laisser activé permet aux objets opaques proches de masquer les particules derrière eux.
- Depth write : écrit ou non la profondeur du matériau dans le buffer. Pour des particules transparentes, depthWrite=false peut éviter que chaque particule transparente bloque artificiellement les suivantes, mais cela peut accentuer le mélange incorrect et l'overdraw.
- Blending : additive peut donner un aspect lumineux et réduire la sensibilité à l'ordre dans certains cas, mais ne supprime pas le coût des fragments superposés.
- Occlusion : les objets opaques doivent continuer à masquer les particules qui se trouvent derrière eux. Désactiver depthTest pour rendre des particules « toujours au premier plan » détruit cette relation spatiale.
- Frustum culling : Three.js exclut normalement les objets hors du volume de caméra lorsque frustumCulled est actif. Un champ unique qui couvre toute la scène peut rester considéré visible même si beaucoup de particules individuelles sont hors écran ; découper un grand monde en cellules peut améliorer le culling, au prix d'une gestion supplémentaire.

Le réglage testé pour le nuage était transparent=true et depthWrite=false ; le depthTest est resté activé par défaut. Il s'agit d'un compromis adapté au rendu de points lumineux, pas d'une règle pour tous les effets.

#### 5. Comparaison réelle sur navigateur WebGL2

Banc de test exécuté dans un navigateur distant isolé, avec import épinglé de Three.js 0.188.0 (r188) depuis jsDelivr.

Configuration :
- viewport : 320 × 240 ;
- DPR : 1 ;
- champ déterministe : 1 200 positions ;
- mêmes coordonnées de départ pour Points et InstancedMesh ;
- Points : un BufferGeometry, un ShaderMaterial et un uniform uTime ;
- InstancedMesh : 1 200 copies d'une IcosahedronGeometry avec un MeshBasicMaterial ;
- compilation/rendu dans le même contexte WebGL2 ;
- compteurs lus après un rendu de chaque objet.

**Résultats observés :**

| Mesure | Points + shader | InstancedMesh |
|---|---:|---:|
| Particules / instances | 1 200 | 1 200 |
| Draw calls | 1 | 1 |
| Triangles rapportés | 0 | 96 000 |
| Géométries GPU déclarées | 1 | 2 |
| Textures | 0 | 0 |

État global :
- Three.js revision : 188.
- WebGL2 : true.
- Erreurs de shader via renderer.debug.onShaderError : 0.
- gl.getError() : 0 (NO_ERROR).
- Uniform uTime modifié puis un nouveau rendu exécuté sans erreur.

**Interprétation :** dans cette scène, les deux approches n'ont demandé qu'un draw call. Points n'a pas de triangles, car les points sont rasterisés à partir des sommets ; l'InstancedMesh a généré 96 000 triangles pour 1 200 petites icosphères. Ce résultat illustre la différence de charge géométrique, mais ne démontre pas que Points sera toujours plus rapide : la taille à l'écran, le shader fragmentaire, le blending, le nombre de pixels couverts et le GPU influencent fortement le coût.

Ce test ne constitue pas un benchmark de FPS : aucun temps de frame médian/p95, aucune mesure thermique ou énergétique et aucun appareil mobile physique n'ont été testés. Le viewport est petit et le nombre de particules est un cas de démonstration, pas un plafond ou une recommandation universelle.

#### 6. Règles d'optimisation retenues

1. Préférer Points pour de nombreuses particules simples ; préférer InstancedMesh lorsque chaque particule doit avoir un vrai volume ou une géométrie reconnaissable.
2. Préallouer les typed arrays et éviter les allocations temporaires dans la boucle de rendu.
3. Déplacer l'animation simple sur GPU via uniforms et attributs lorsque cela réduit les transferts CPU→GPU.
4. Ne pas confondre draw calls faibles et coût GPU faible : 1 draw call peut couvrir énormément de pixels et produire un overdraw élevé.
5. Réduire le DPR, les particules visibles, la taille des sprites et les passes plein écran sur les appareils faibles ; choisir les niveaux à partir de mesures sur appareils cibles, pas d'un nombre magique.
6. Utiliser frustum culling ; pour de vastes environnements, partitionner le champ en zones si les mesures montrent un bénéfice.
7. Conserver une scène lisible et une alternative DOM/CSS si WebGL est indisponible ; les particules décoratives ne doivent jamais porter une information essentielle.
8. Respecter prefers-reduced-motion : figer le temps ou afficher une version statique, et éviter les animations automatiques non nécessaires.

#### 7. Évaluation

**Non notée.** Le livrable a été exécuté sur un véritable contexte WebGL2 et les compteurs sont observés, mais le test est une comparaison technique ciblée, sans mesure de performance statistique, sans test mobile et sans examinateur indépendant. Aucun score de maîtrise n'est attribué.

#### 8. Lacunes restantes et prochaine étape

- Comparer PointsMaterial, sprites texturés et InstancedMesh avec des matériaux équivalents.
- Examiner l'alpha sorting, le blending additif, le depthWrite/depthTest et l'overdraw sur plusieurs profondeurs.
- Ajouter un niveau de détail adaptatif mesuré sur mobile réel ou sur un benchmark reproductible.
- Étudier les shaders de post-processing personnalisés et TSL.
- Poursuivre le pipeline Blender → glTF/GLB, puis terminer le parcours avant l'examen pratique Open Agent Skills.

#### 9. Sources officielles consultées

- Three.js — Primitives (Points et PointsMaterial) : https://threejs.org/manual/pages/primitives.html
- Three.js — Points : https://threejs.org/docs/pages/Points.html
- Three.js — PointsMaterial : https://threejs.org/docs/pages/PointsMaterial.html
- Three.js — BufferGeometry : https://threejs.org/docs/pages/BufferGeometry.html
- Three.js — InstancedMesh : https://threejs.org/docs/pages/InstancedMesh.html
- Three.js — Material (depthTest, depthWrite, transparency, alphaHash) : https://threejs.org/docs/pages/Material.html
- Three.js — Object3D (frustumCulled) : https://threejs.org/docs/pages/Object3D.html
- Three.js — Frustum : https://threejs.org/docs/pages/Frustum.html

**Intégrité :** seul learning-academy/PROGRESS.md est modifié. Aucun fichier applicatif, autre dépôt, branche produit, PR, release ou déploiement n'a été touché.


### Séance 19 — Sprites, transparence, occlusion et post-processing GLSL personnalisé (2026-12-31)

**Objectifs observables**
- Distinguer un Sprite orienté caméra d'un point rasterisé et d'une géométrie 3D instanciée.
- Configurer texture RGBA, SpriteMaterial, alpha, depthTest et depthWrite.
- Décrire les limites du tri des objets transparents et choisir entre blending, alphaTest, alphaHash et rendu opaque.
- Vérifier expérimentalement qu'un objet opaque masque un sprite situé derrière lui.
- Construire un passage post-process personnalisé qui lit une texture de rendu et applique une transformation colorimétrique.
- Mesurer draw calls et triangles, en distinguant coût de géométrie, coût de pixels et nombre de passes.

#### 1. Sprite : billboard texturé

Un Sprite est un plan qui reste orienté vers la caméra. Il convient aux particules texturées, halos, poussières, petites lueurs et effets billboard. Son matériau SpriteMaterial est transparent par défaut ; il accepte une map, une alphaMap, une couleur, une rotation et sizeAttenuation.

Exemple :

~~~ts
const texture = new THREE.TextureLoader().load('/assets/glow.png');
texture.colorSpace = THREE.SRGBColorSpace;

const material = new THREE.SpriteMaterial({
  map: texture,
  color: 0x38dfff,
  transparent: true,
  depthTest: true,
  depthWrite: false,
  sizeAttenuation: true,
});

const sprite = new THREE.Sprite(material);
sprite.position.set(0, 1, -2);
sprite.scale.set(0.8, 0.8, 1);
scene.add(sprite);
~~~

Le fichier glow.png doit avoir un canal alpha adapté ; une texture blanche opaque ne crée pas un halo à elle seule. Le rendu dépend aussi de la texture, du blending, de l'exposition et de la résolution.

#### 2. Transparence : les compromis essentiels

- **transparent: true** active le traitement transparent et le blending du matériau.
- **opacity** module l'opacité globale, mais n'a d'effet visible comme transparence que lorsque transparent est activé.
- **depthTest: true** compare les fragments au depth buffer ; un objet opaque plus proche peut masquer le sprite.
- **depthWrite: false** évite que le sprite écrive sa profondeur et bloque à tort des objets transparents rendus ensuite. Mais il ne corrige pas le tri ni tous les problèmes de superposition.
- **depthTest: false** supprime le test de profondeur ; le sprite peut apparaître à travers les objets qui devraient le cacher. À réserver à un overlay explicitement 2D ou à une couche d'interface.
- Le moteur trie les objets transparents, mais ne peut pas toujours trier parfaitement les triangles internes d'une géométrie transparente qui s'entrecroisent ou se replient.
- **alphaTest** élimine les fragments sous un seuil : pratique pour des contours découpés (feuilles, herbe, silhouettes), mais crée des bords durs si le seuil est trop élevé.
- **alphaHash** offre une alternative à l'alpha blending avec un bruit/dithering spatial ; une accumulation temporelle/TAA peut atténuer ce bruit, mais n'est pas automatiquement disponible ou gratuite.
- Le blending additif est utile pour les lumières et particules énergétiques ; il peut saturer les zones denses et ne supprime ni l'overdraw ni le coût des pixels.
- **renderOrder** peut changer l'ordre des objets, mais opaque et transparent sont toujours triés dans des listes distinctes ; ce n'est pas un correctif universel aux problèmes de profondeur.

La transparence correcte est un problème de composition, pas un simple réglage d'opacité. Commencer par depthTest activé et depthWrite désactivé pour les particules lumineuses, puis comparer sur la scène cible.

#### 3. Test d'occlusion par lecture de pixel

Banc de test exécuté avec Three.js 0.188.0 (r188) sur un contexte WebGL2 réel dans un navigateur distant isolé.

Scène :
- cube opaque vert au centre, plus proche de la caméra ;
- sprite magenta plus grand, placé derrière le cube ;
- lecture RGBA d'un pixel central du framebuffer ;
- deux rendus identiques, seul depthTest change.

Résultats :

| Configuration du sprite | Pixel central RGBA | Interprétation |
|---|---|---|
| depthTest: true | [34, 170, 68, 255] | vert du cube : le cube masque le sprite |
| depthTest: false | [255, 0, 255, 255] | magenta du sprite : le sprite dessiné sans test de profondeur recouvre le cube |

État : WebGL2 true ; gl.getError() = 0. Le résultat numérique confirme directement l'occlusion et son contournement. C'est un test ciblé sur un pixel et une scène simple, pas une validation générale du tri alpha dans toutes les configurations.

#### 4. Le piège de la multiplication des Sprites

Test séparé :
- 300 objets THREE.Sprite avec le même SpriteMaterial et la même texture ;
- un mesh opaque bloqueur ;
- viewport 320 × 240, DPR 1 ;
- Three.js r188, WebGL2 ;
- compteur renderer.info après rendu.

Résultats :
- 300 sprites + 1 mesh opaque ;
- draw calls : **301** ;
- triangles : 612 ;
- géométries déclarées : 2 ;
- textures : 1 ;
- erreurs shader : 0 ;
- gl.getError() : 0.

Interprétation : partager matériau et texture ne signifie pas que 300 objets Sprite distincts sont automatiquement fusionnés en un seul draw call. Pour des milliers de particules, comparer Points, instancing ou une géométrie batchée avant de choisir Sprite individuel. L'InstancedMesh ne convient pas directement au SpriteMaterial ; une solution de billboards instanciés peut utiliser une géométrie plane et un shader qui oriente chaque quad vers la caméra.

Ce nombre de 301 est propre à cette scène et à cette version, pas une garantie générale sur tous les moteurs ou tous les modes de rendu.

#### 5. Post-processing personnalisé : chaîne conceptuelle

Un post-process travaille sur l'image rendue, pas directement sur les objets de la scène :
1. rendre la scène dans un WebGLRenderTarget ;
2. échantillonner sa texture (tDiffuse) dans un shader plein écran ;
3. appliquer une transformation par pixel ;
4. afficher le résultat final, avec gestion correcte du tone mapping et de l'espace couleur.

Exemple de fragment shader de teinte froide :

~~~glsl
uniform sampler2D tDiffuse;
uniform float uAmount;
varying vec2 vUv;

void main() {
  vec4 source = texture2D(tDiffuse, vUv);
  float luminance = dot(source.rgb, vec3(0.2126, 0.7152, 0.0722));
  vec3 cold = vec3(luminance * 0.75, luminance * 0.95, luminance);
  vec3 result = mix(source.rgb, cold, uAmount);
  gl_FragColor = vec4(result, source.a);
}
~~~

Dans une application Three.js WebGLRenderer, EffectComposer orchestre les passes : RenderPass, passes d'effets et OutputPass. ShaderPass est le helper officiel pour brancher un shader dans cette chaîne. OutputPass se place généralement à la fin pour la conversion colorimétrique et le tone mapping. Un seul effet plein écran peut sembler peu coûteux en géométrie, mais il traite potentiellement chaque pixel de l'écran ; son coût dépend donc fortement de la résolution/DPR et du nombre de passes.

#### 6. Validation réelle du shader post-process

Un banc de test à deux passes a été exécuté sur WebGL2 réel avec Three.js r188 :
- passe 1 : scène Sprite + mesh opaque rendue dans un WebGLRenderTarget 320 × 240 ;
- passe 2 : quad plein écran et ShaderMaterial personnalisé échantillonnant la texture de la passe 1 et mélangeant la couleur avec une luminance froide ;
- uniform uAmount = 0.18.

Résultats de la passe finale :
- draw calls : 1 ;
- triangles : 2 ;
- erreurs shader : 0 ;
- gl.getError() : 0 ;
- WebGL2 : true.

Important : ce test a implémenté manuellement un pipeline render-target + quad + ShaderMaterial. Il valide le shader et la mécanique de deux passes, mais ne valide pas l'import ni le fonctionnement de l'addon ShaderPass/EffectComposer dans ce banc de test. Une tentative de charger les addons avec un import map dans ce navigateur n'a pas abouti à cause de la résolution du module bare specifier three ; cette erreur de harness n'est pas une erreur du shader. Le pipeline EffectComposer + OutputPass et bloom avait déjà été validé dans la séance 17, mais le nouveau ShaderPass personnalisé devra être intégré et testé avec l'addon dans une séance dédiée.

#### 7. Décisions d'architecture pour un site immersif

- Éléments purement décoratifs, très nombreux et simples : Points/BufferGeometry + animation GPU.
- Particules avec vraie géométrie répétée : InstancedMesh.
- Particules avec texture, silhouette et orientation caméra : sprites, mais contrôler leur nombre et mesurer les draw calls.
- Halos/lumières : sprites ou quads, blending adapté, depthTest activé si l'objet doit être occulté.
- UI flottante toujours au premier plan : préférer une couche HTML/CSS accessible plutôt que désactiver arbitrairement depthTest sur des objets de scène.
- Transparence de contours nets : examiner alphaTest ; alphaHash peut être pertinent lorsque le blending produit des artefacts, avec vérification visuelle et TAA si disponible.
- Post-processing : limiter les passes et la résolution ; comparer l'effet à une solution matériau/vertex lorsque l'effet n'a pas besoin de traiter toute l'image.
- Le contenu, les titres, boutons et navigation restent en HTML sémantique ; le canvas ne doit pas être l'unique moyen d'accéder à une information ou une action.

#### 8. Évaluation

**Non notée.** Trois preuves techniques ont été obtenues : 300 sprites réellement rendus, occlusion vérifiée par lecture pixel, shader plein écran compilé et exécuté. Cependant, le travail ne comporte pas encore de mesure de frame time, de comparaison statistique des méthodes, de test sur mobile physique ni d'examen indépendant. La maîtrise n'est pas déclarée.

#### 9. Lacunes et prochaine étape

1. Intégrer le shader personnalisé dans l'addon ShaderPass avec import fiable et tester le pipeline complet EffectComposer → RenderPass → ShaderPass → OutputPass.
2. Comparer alphaTest, alphaHash et additive blending avec textures réelles et plusieurs profondeurs.
3. Mesurer Points, Sprites et billboards instanciés sur plusieurs résolutions/DPR, avec warm-up, médiane et p95 du frame time.
4. Étudier TSL et le post-processing nodal/WebGPU sans abandonner le fallback WebGL2.
5. Continuer vers Blender → glTF/GLB et l'audit mobile/accessibilité avant le capstone Open Agent Skills.

#### 10. Sources officielles consultées

- Three.js — SpriteMaterial : https://threejs.org/docs/pages/SpriteMaterial.html
- Three.js — Transparency : https://threejs.org/manual/pages/transparency.html
- Three.js — Material (alphaTest, alphaHash, depthTest, depthWrite, forceSinglePass) : https://threejs.org/docs/pages/Material.html
- Three.js — Object3D / renderOrder : https://threejs.org/docs/pages/Object3D.html
- Three.js — WebGLRenderer / sortObjects : https://threejs.org/docs/pages/WebGLRenderer.html
- Three.js — Post Processing : https://threejs.org/manual/pages/post-processing.html
- Three.js — How to use Post Processing : https://threejs.org/manual/pages/how-to-use-post-processing.html
- Three.js — EffectComposer : https://threejs.org/docs/pages/EffectComposer

**Intégrité :** seul learning-academy/PROGRESS.md est modifié. Aucun fichier applicatif, autre dépôt, branche produit, PR, release ou déploiement n'a été touché.


### Séance 20 — Transparence et optimisation de particules : alphaTest, alphaHash, blending additif et instancing (2026-12-31)

**Statut :** étude et comparaison technique réalisées ; smoke tests WebGL2 réels avec Three.js r188 dans un navigateur distant isolé. Pas de note attribuée : l'épreuve est un benchmark exploratoire, pas un examen complet ni une mesure de performance matérielle.

#### Objectifs
- Distinguer les modes de transparence et savoir choisir selon l'effet recherché.
- Comparer 300 objets Sprite individuels, une géométrie instanciée et un système Points.
- Observer les draw calls, triangles, ressources et erreurs WebGL à plusieurs tailles de viewport.
- Ne pas confondre temps CPU de soumission des commandes avec temps GPU ou fluidité réelle.

#### Recherche documentaire
- Three.js, **Material** — alphaTest, alphaHash, transparent, opacity, blending : https://threejs.org/docs/pages/Material.html
- Three.js, **SpriteMaterial** — map, alphaMap, transparence par défaut et sizeAttenuation : https://threejs.org/docs/pages/SpriteMaterial.html
- Three.js, **InstancedMesh** — géométrie/matériau partagés et transformations par instance pour réduire les draw calls : https://threejs.org/docs/pages/InstancedMesh.html
- Three.js, **Transparency** — limites du tri transparent et compromis de rendu : https://threejs.org/manual/pages/transparency.html
- Three.js, **WebGLRenderer** — diagnostics renderer.info : https://threejs.org/docs/pages/WebGLRenderer.html
- Three.js, **Points** — rendu de nuages de points : https://threejs.org/docs/pages/Points.html

#### Concepts retenus
- **NormalBlending** : mélange alpha classique ; adapté aux fumées, halos doux et particules semi-transparentes, mais implique le traitement des objets transparents et des problèmes possibles de tri/overdraw.
- **alphaTest** : rejette les fragments sous un seuil d'alpha. Utile pour feuilles, étoiles, sprites à silhouette nette ; les bords doux peuvent devenir crénelés. Il ne réalise pas un fondu progressif sous le seuil.
- **alphaHash** : remplace le mélange classique par une décision de couverture pseudo-aléatoire selon l'opacité ; évite certains problèmes de tri, mais peut produire du grain/bruit. TAA peut réduire ce bruit, avec un coût supplémentaire.
- **AdditiveBlending** : additionne l'énergie lumineuse apparente ; pertinent pour particules énergétiques, étincelles et halos, mais peut saturer et ne supprime pas le coût de l'overdraw.
- **InstancedMesh** : une géométrie et un matériau partagés, avec des transformations/couleurs par instance ; plusieurs centaines d'objets identiques peuvent être soumis en un draw call. Il faut marquer les attributs d'instance à jour et tenir compte des limites de culling/bounds.
- **Points** : très efficace pour des particules simples pilotées par vertex/fragment shader ; pas de triangles reportés dans renderer.info.render.triangles pour les points, mais le coût fragmentaire et l'overdraw subsistent.
- Un draw call faible n'est pas synonyme d'un GPU peu chargé : résolution, taille des particules, shader, transparence, surimpression et pixels couverts comptent aussi.

#### Exercice pratique réalisé
Benchmark dans un navigateur distant isolé, avec import de Three.js r188 depuis le CDN officiel jsDelivr :
- vérification WebGL2 : vraie ;
- 300 particules déterministes ;
- A : 300 objets Sprite partageant texture et matériau ;
- B : un InstancedMesh basé sur des plans, avec shader/material partagé et transformations par instance ;
- C : un objet Points avec 300 sommets ;
- quatre variantes de matériau testées : NormalBlending, alphaTest 0.5, alphaHash et AdditiveBlending ;
- viewports : 320×240 DPR 1 ; 390×844 DPR 1,5 ; 768×1024 DPR 1 ;
- mesures : renderer.info.render.calls, triangles, geometries, textures, erreurs de shader et gl.getError() ; 120 frames après échauffement, temps CPU de soumission estimé via performance.now.

#### Résultats observés
À 320×240 DPR 1 :
- Sprites : 300 draw calls, 600 triangles, 1 géométrie, 1 texture.
- InstancedMesh : 1 draw call, 600 triangles, 2 géométries déclarées par renderer.info dans ce montage, 1 texture.
- Points : 1 draw call, 0 triangle déclaré, 2 géométries rapportées, 1 texture.
- Les quatre variantes de transparence n'ont pas changé le nombre de draw calls dans ce test.
- 0 erreur shader, gl.getError() = 0.

À 390×844 DPR 1,5 :
- Sprites : 298 draw calls dans les résultats, les écarts à 300 étant cohérents avec le culling de certaines particules hors champ.
- InstancedMesh : 1 draw call.
- Points : 1 draw call.
- 0 erreur shader et gl.getError() = 0.

À 768×1024 DPR 1 :
- Sprites : 300 draw calls.
- InstancedMesh : 1 draw call.
- Points : 1 draw call.
- 0 erreur shader et gl.getError() = 0.

**Interprétation prudente :** dans cette scène, le regroupement par instancing ou Points a réduit les draw calls de 300 à 1 (réduction de 99,67 %). Cela ne signifie pas une amélioration FPS de 99,67 % : les coûts GPU et CPU globaux ne sont pas mesurés par ce ratio.

#### Limites du benchmark
- Les temps CPU mesurés étaient très petits, parfois arrondis à 0,0 ms ; ils sont trop bruités et trop dépendants de l'environnement distant pour établir une comparaison fiable de latence ou de p95.
- performance.now autour de renderer.render mesure surtout le temps de soumission côté CPU ; il ne mesure pas le temps GPU de façon fiable.
- Le navigateur distant utilise une pile graphique virtualisée/isolée ; aucune mesure sur un téléphone physique, aucune mesure thermique/énergétique, aucune validation Safari/Android.
- Le test mesure les statistiques de rendu et erreurs, pas la qualité visuelle comparative ni le bruit perceptuel de alphaHash.
- Le test compare une géométrie plane instanciée, pas un billboard qui se réoriente dynamiquement vers la caméra à chaque mouvement. Pour une caméra mobile, il faut orienter les instances ou effectuer le billboarding dans le shader.
- renderer.info.memory et renderer.info.render sont des indicateurs de diagnostic, pas une mesure complète de mémoire GPU ou de performance.
- Le nombre de triangles de Points est nul dans ce compteur, mais le fragment shader peut tout de même couvrir beaucoup de pixels.
- Aucun score n'est attribué ; pas d'examinateur indépendant.

#### Décision technique provisoire
- Particules simples et nombreuses : commencer par Points + shader.
- Particules texturées nécessitant une forme/rotation/couleur par instance : tester InstancedMesh ou InstancedBufferGeometry.
- Quelques éléments artistiques indépendants : Sprite reste simple et lisible, mais éviter des centaines d'objets séparés si un système groupé convient.
- Silhouette dure : alphaTest ; transparence irrégulière avec problèmes de tri : évaluer alphaHash ; lumière/énergie : additive blending ; fumée/halo doux : blending alpha classique.
- Faire le choix final avec une comparaison visuelle et des mesures sur appareils cibles ; aucun mode n'est universellement le plus rapide.

#### Amélioration de la méthode d'apprentissage
Bottleneck identifié : les premières séances comptaient draw calls et triangles, mais risquaient d'assimiler ces métriques à la performance perçue. Changement : séparer systématiquement (1) compteurs de soumission, (2) temps CPU, (3) temps GPU quand une extension/timer query fiable est disponible, (4) expérience sur appareil physique.
Critère de succès futur : fournir des mesures répétées sur un appareil cible, sans présenter le temps CPU comme temps GPU. Résultat de cette séance : amélioration de la rigueur des limites ; expérimentation mobile physique encore non réalisée.

#### Prochaine étape
TSL étudié et validé sur Three.js r188 avec WebGPURenderer et backend WebGL de repli ; prochaine étape : approfondir graphes de nœuds, uniforms et effets procéduraux, puis Blender → glTF/GLB, responsive/mobile/accessibilité et capstone Open Agent Skills.



### Séance 21 — TSL : matériaux nodaux et backend WebGPU/WebGL (2026-12-31)

**Statut :** étude et intégration réelle validées dans un navigateur distant isolé avec Three.js r188. Le rendu TSL a fonctionné via le backend WebGL de repli ; WebGPU natif n'était pas disponible dans cet environnement. Pas de note attribuée : validation d'intégration ciblée, pas d'examen indépendant.

#### Objectifs
- Comprendre le modèle de graphe de nœuds TSL.
- Construire un matériau animé sans écrire directement GLSL/WGSL.
- Comprendre le rôle de WebGPURenderer et du backend de repli.
- Distinguer disponibilité de l'API navigator.gpu et disponibilité réelle d'un adaptateur WebGPU.

#### Recherche documentaire
- Three.js, **TSL documentation** : https://threejs.org/docs/pages/TSL.html
- Three.js, **WebGPURenderer manual** : https://threejs.org/manual/pages/webgpurenderer
- Three.js, **Node Materials** : https://threejs.org/manual/pages/webgpurenderer.html
- Three.js, **TSL examples** : https://threejs.org/examples/?q=tsl
- Three.js, **WebGPU renderer API** : https://threejs.org/docs/pages/WebGPURenderer.html

#### Concepts retenus
- TSL exprime le calcul d'un shader sous forme de graphe de nœuds typés, construit en JavaScript.
- Les fonctions telles que color(), mix(), sin(), positionLocal, uv(), time et uniform() construisent des opérations et des entrées du graphe ; elles ne calculent pas simplement une couleur CPU à chaque frame.
- Les Node Materials (par exemple MeshBasicNodeMaterial) exposent des points d'entrée comme colorNode et positionNode.
- Un uniform permet de transmettre un paramètre modifiable depuis JavaScript sans reconstruire le graphe à chaque changement de valeur.
- WebGPURenderer est le renderer orienté vers TSL et le système nodal. Il peut utiliser WebGPU ou basculer sur un backend WebGL2 lorsque WebGPU n'est pas disponible.
- La présence de navigator.gpu ne garantit pas qu'un adaptateur soit disponible : il faut vérifier requestAdapter() et gérer son absence.
- WebGPU natif et backend WebGL de repli ne sont pas identiques en fonctionnalités et performances ; un test du fallback ne prouve pas le fonctionnement du backend WebGPU natif.
- TSL est une abstraction de génération de shader, pas un remplacement de la compréhension des vertex/fragment stages, des espaces de coordonnées, des uniforms ou du coût GPU.

#### Livrable pratique réalisé
Matériau nodal d'une sphère :
- import de THREE depuis three/webgpu et fonctions TSL depuis three/tsl ;
- MeshBasicNodeMaterial ;
- colorNode construit avec mix(color(cyan), color(violet), sin(time + positionLocal.y * 4) * 0.5 + 0.5) ;
- géométrie sphérique au premier plan ;
- plan d'arrière-plan avec dégradé piloté par UV ;
- WebGPURenderer initialisé via await renderer.init() ;
- rendu initial 320×240 puis redimensionnement 390×844, avec mise à jour du ratio caméra.

#### Validation réelle
Navigateur distant isolé, imports CDN épinglés à Three.js 0.188.0 :
- THREE.REVISION = 188 ;
- navigator.gpu présent ;
- navigator.gpu.requestAdapter() a renvoyé null : aucun adaptateur WebGPU dans cet environnement ;
- renderer utilisé : WebGPURenderer ;
- backend effectivement sélectionné : WebGLBackend ;
- rendu initial : 2 draw calls (sphère et fond) ;
- après redimensionnement et second rendu : 2 draw calls supplémentaires (4 cumulés) ;
- 0 erreur console ;
- 0 erreur de compilation TSL rapportée ;
- scène et dégradé TSL rendus avec succès sur le backend WebGL de repli.

**Interprétation :** l'intégration TSL et la génération/rendu du matériau ont été validés sur le backend WebGL de WebGPURenderer. Le test ne valide pas le backend WebGPU natif, car requestAdapter() a renvoyé null. Il ne mesure pas non plus FPS, temps GPU, qualité sur appareil mobile ou compatibilité multi-navigateurs.

#### Exemple pédagogique minimal

~~~ts
import * as THREE from 'three/webgpu';
import { color, mix, sin, positionLocal, time } from 'three/tsl';

const material = new THREE.MeshBasicNodeMaterial();

material.colorNode = mix(
  color('#00e5ff'),
  color('#a855f7'),
  sin(time.add(positionLocal.y.mul(4)))
    .mul(0.5)
    .add(0.5)
);

const geometry = new THREE.SphereGeometry(1, 64, 64);
const sphere = new THREE.Mesh(geometry, material);
scene.add(sphere);

const renderer = new THREE.WebGPURenderer({ antialias: true });
await renderer.init();
renderer.setSize(width, height);
renderer.render(scene, camera);
~~~

Cet exemple illustre la structure du graphe ; l'application complète doit aussi gérer le cycle de vie, ResizeObserver, les erreurs d'initialisation, le DPR, la réduction des animations, les ressources et le fallback de contenu.

#### Limites et lacunes
- Aucun adaptateur WebGPU natif dans le navigateur distant : backend WebGPU non testé.
- Pas de benchmark de performances comparant TSL et ShaderMaterial GLSL.
- Pas de test sur téléphone, Safari, Android ou GPU physique.
- Pas d'examen indépendant.
- Le lien Node Materials doit être conservé comme documentation générale ; l'API exacte doit toujours être vérifiée contre la version Three.js réellement utilisée.

#### Évaluation
**Non notée.** Preuve technique : compilation/rendu du matériau nodal et redimensionnement réussis sur WebGLBackend, sans erreur console/TSL. Le backend WebGPU natif n'a pas été accessible et ne peut donc pas être considéré comme validé.

#### Amélioration de la méthode
Le test confirme une règle de validation : ne pas conclure « WebGPU testé » sur la seule présence de navigator.gpu. Vérifier l'adaptateur réellement obtenu et consigner le backend effectif. Pour la prochaine séance, le protocole doit enregistrer séparément renderer, backend, adaptateur, capacités et erreurs.

#### Prochaine étape
Approfondir TSL : uniforms contrôlables, fonctions procédurales, positionNode, normalNode, texture nodes et effets de déformation ; tenter un backend WebGPU natif dans un environnement compatible. Puis pipeline Blender → glTF/GLB, responsive/mobile/accessibilité et capstone Open Agent Skills.



### Séance 22 — TSL : uniformes, bruit procédural et déformation de sommets (2026-12-31)

**Statut :** étudiée et validée par un test d'intégration réel sur Three.js r188 dans un navigateur distant isolé. Pas de note attribuée : il s'agit d'un test technique ciblé, pas d'un examen indépendant de maîtrise.

**Objectifs**
- Distinguer la construction du graphe TSL de son exécution GPU.
- Piloter des paramètres shader avec des uniformes modifiables depuis JavaScript.
- Utiliser du bruit procédural pour générer des variations spatiales.
- Modifier les sommets avec `positionNode` sans calculer les positions sur le CPU.
- Vérifier qu'une mise à jour d'uniforme change réellement l'image rendue.

**Notions étudiées**
- `uniform(value)` crée un nœud uniforme ; la valeur JavaScript se modifie via `.value` sans reconstruire le graphe.
- `triNoise3D(position, speed, time)` produit une variation procédurale 3D pilotée par la position et le temps.
- `positionLocal` et `normalLocal` fournissent la position et la normale en espace local.
- `material.positionNode` remplace le calcul de position locale par le nœud fourni. Pour conserver la géométrie initiale et lui ajouter un déplacement : `positionLocal.add(displacement)`.
- `MeshBasicNodeMaterial` permet de vérifier le graphe de couleur sans introduire de dépendance à l'éclairage de scène ; `MeshStandardNodeMaterial` convient lorsque le matériau doit réagir aux lumières.
- Les nœuds TSL sont des descriptions de calcul GPU, pas des boucles JavaScript exécutées sommet par sommet.

**Livrable pratique — matériau procédural de sphère**
Extrait conceptuel réellement utilisé dans le test r188 :

```js
const amplitude = uniform(0.2);
const surfaceColor = uniform(new THREE.Color(0xff0000));

const noiseValue = triNoise3D(
  positionLocal.mul(5.0).add(vec3(0.0, time, 0.0)),
  1.0,
  time
);

const displacement = normalLocal
  .mul(noiseValue)
  .mul(amplitude);

material.positionNode = positionLocal.add(displacement);
material.colorNode = mix(
  color(0x0000ff),
  surfaceColor,
  noiseValue.add(1.0).mul(0.5)
);

// Modification sans reconstruire le graphe :
amplitude.value = 0.35;
surfaceColor.value.setHex(0x0000ff);
```

Le test a utilisé un graphe TSL avec uniforme d'amplitude, uniforme de couleur, bruit procédural, déplacement le long des normales et couleur interpolée. Le fragment exact de code ci-dessus décrit les nœuds testés ; les paramètres de temps ont été passés dans l'exécution navigateur.

**Validation réelle**
- Version : Three.js r188.
- Renderer : `WebGPURenderer`, backend réellement sélectionné : `WebGLBackend`.
- `navigator.gpu.requestAdapter()` : aucun adaptateur retourné. Le test ne valide donc pas le backend WebGPU natif.
- Compilation/rendu du matériau TSL : aucune erreur shader ni erreur console dans le run final.
- Scène rendue puis redimensionnée à 390 × 844.
- Comparaison de deux images RGBA lues immédiatement après rendu avec `gl.readPixels` : 658 320 octets différents sur 1 316 640 octets au total (50 %), avec échantillons passant du rouge [255,0,0,255] au bleu [0,0,255,255]. Cela confirme que la mise à jour des uniformes change le rendu.
- Les premiers essais de lecture via `readRenderTargetPixelsAsync` ont échoué dans ce backend avec « Invalid value used as weak map key » ; lire le canvas après composition renvoyait des zéros, le buffer ayant été effacé. La vérification finale a été corrigée en lisant le buffer WebGL2 immédiatement après le rendu. Cette limitation de lecture est consignée et ne doit pas être masquée.
- Les compteurs `renderer.info` affichés lors des rendus successifs étaient cumulatifs ; ils ne sont pas interprétés comme un coût par frame.

**Erreurs et limites**
- Le test prouve l'exécution du graphe et le changement visuel après mise à jour des uniformes, mais la comparaison rouge/bleu ne mesure pas isolément l'effet géométrique de l'amplitude. Un test supplémentaire devra isoler amplitude seule et mesurer la silhouette ou les positions.
- WebGPU natif non testé, car aucun adaptateur n'était disponible.
- Pas de test sur téléphone physique, pas de FPS/p95, GPU time, consommation, chauffe ou comparaison navigateur.
- Le test navigateur distant ne remplace pas une validation sur l'environnement de production cible.

**Sources officielles consultées le 2026-12-31**
- Three.js — TSL : https://threejs.org/docs/pages/TSL.html — uniformes, bruit procédural, fonctions et nœuds.
- Three.js — NodeMaterial : https://threejs.org/docs/pages/NodeMaterial.html — `positionNode`, `normalNode`, `outputNode`.
- Three.js — WebGPURenderer : https://threejs.org/manual/pages/webgpurenderer — backend WebGPU et fallback WebGL.
- Three.js — WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — rendu et diagnostics.

**Évaluation :** non notée. Le test est une preuve d'intégration ciblée, pas une évaluation indépendante complète. Aucun examinateur indépendant n'a été sollicité.

**Prochaine étape :** pipeline Blender → glTF/GLB, optimisation des meshes et textures, matériaux PBR, animations, compression et chargement avec GLTFLoader ; ensuite audits responsive, accessibilité et performance avant l'examen capstone Open Agent Skills.


### Séance 23 — Pipeline Blender → glTF/GLB → Three.js (2026-12-31)

**Statut :** étudiée ; intégration GLTFLoader validée sur deux assets Khronos publics dans un navigateur distant isolé avec Three.js r188. Le processus d'export Blender a été étudié dans la documentation mais aucun fichier n'a été exporté depuis Blender dans cette séance. Pas de note attribuée : test d'intégration, pas examen indépendant.

**Objectifs**
- Expliquer le rôle de Blender, glTF 2.0, GLB et GLTFLoader.
- Identifier les éléments de scène et matériaux qui traversent le pipeline.
- Comprendre les limites des matériaux et animations exportables.
- Charger un modèle GLB, inspecter sa scène, jouer un clip et libérer ses ressources.

**Architecture**
1. Blender : modélisation, UV, matériaux, textures, rigging, actions et préparation.
2. Export glTF 2.0 : paquet interopérable pour applications web/temps réel.
3. Three.js : `GLTFLoader` charge le modèle ; `AnimationMixer` joue les clips.
4. Application : ajoute le modèle à la scène, ajuste l'échelle/caméra, gère le chargement, les erreurs, le responsive et le cycle de vie.

**GLB vs glTF**
- `.glb` : conteneur binaire qui peut regrouper structure, buffers et textures ; pratique pour livrer un asset autonome.
- `.gltf` : document JSON pouvant référencer un ou plusieurs fichiers `.bin` et textures externes ; plus inspectable, mais tous les fichiers doivent être publiés et conservés ensemble.
- Choisir GLB ne garantit pas à lui seul un asset optimisé : taille des textures, géométrie, matériaux et compression restent déterminants.

**Export Blender**
- Export : File → Export → glTF 2.0 ; sélectionner glTF Binary (.glb) pour un fichier regroupé.
- Géométrie : supprimer les objets inutiles, réduire les détails invisibles, vérifier normales, UV, transformations et hiérarchie.
- Matériaux : partir de Principled BSDF et des connexions supportées ; le matériau Blender complet n'est pas automatiquement traduisible. Les nœuds procéduraux arbitraires et certains effets spécifiques au moteur Blender ne doivent pas être supposés exportables.
- Textures : préparer des UV propres ; séparer textures couleur et données non-color ; choisir PNG/JPEG selon alpha et besoin de qualité ; la compression GPU KTX2/Basis peut être un pipeline additionnel.
- Animations : Blender exporte les transformations d'objets, les poses d'os et les valeurs de shape keys. Les animations physiques, lumières ou matériaux ne sont pas exportées comme animations glTF génériques. Les Actions doivent être actives ou correctement rangées dans NLA selon le mode choisi.
- Extensions : certaines capacités sont conditionnelles à l'exporteur et au lecteur. Toujours vérifier la prise en charge du loader cible.

**Chargement Three.js**
```ts
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const loader = new GLTFLoader();

const gltf = await loader.loadAsync('/models/hero.glb');
scene.add(gltf.scene);

// Lecture d'un clip s'il existe
const mixer = new THREE.AnimationMixer(gltf.scene);
if (gltf.animations.length > 0) {
  const action = mixer.clipAction(gltf.animations[0]);
  action.play();
}

// Dans la boucle de rendu :
mixer.update(deltaSeconds);
```

`GLTFLoader` est un addon séparé. Pour certains assets compressés, configurer le décodeur correspondant : `DRACOLoader` pour KHR_draco_mesh_compression, `setMeshoptDecoder()` pour EXT_meshopt_compression, `KTX2Loader` pour KHR_texture_basisu. Ne pas ajouter ces décodeurs par réflexe si l'asset n'utilise pas ces extensions. Après retrait d'un modèle, disposer géométries, matériaux et textures selon leur propriété/partage ; les ImageBitmap chargés peuvent nécessiter une gestion particulière.

**Validation pratique réelle — Duck.glb**
- Source : Khronos glTF Sample Assets, Duck/glTF-Binary/Duck.glb.
- Three.js r188, GLTFLoader via addon, chargement réussi sans erreurs ni avertissements.
- Structure : 4 objets au total, 1 mesh, 1 géométrie, 1 matériau, 1 texture ; aucune animation.
- Bounding box : min (-0.693, 0.099, -0.613), max (0.962, 1.640, 0.539), dimensions (1.655, 1.540, 1.153).
- Rendu réussi en 320×240, puis redimensionnement/rendu en 390×844.
- WebGL2, 1 draw call, 4 212 triangles ; pilote distant SwiftShader/Vulkan, pas un GPU mobile physique.
- Géométries, matériaux, textures et renderer disposés après test.

**Validation pratique réelle — CesiumMan.glb**
- Source : Khronos glTF Sample Assets, CesiumMan/glTF-Binary/CesiumMan.glb.
- Chargement réussi sans avertissements/erreurs.
- 1 mesh, 1 SkinnedMesh, 1 squelette, 1 matériau.
- Clip `animation_0`, durée 2,0 secondes.
- `AnimationMixer` avancé de 0,96 seconde après 60 mises à jour de 0,016 s ; transformation osseuse différente avant/après, donc lecture effective vérifiée.
- Ressources et mixer disposés.
- Ces deux assets sont des fichiers d'essai Khronos, pas des exports réalisés par Blender pendant cette séance.

**Limites**
- Aucun Blender installé/contrôlé dans cette séance ; aucun export .blend → .glb n'a été exécuté.
- Pas de test des décodeurs Draco/Meshopt/KTX2.
- Pas de mesure de taille avant/après compression, temps de chargement réseau, mémoire GPU, FPS ou p95.
- Le rendu distant utilise SwiftShader ; aucune performance sur appareil réel ne peut être déduite.
- Duck n'a pas de clip d'animation ; CesiumMan fournit le test d'animation skinnée.

**Sources officielles consultées le 2026-12-31**
- Blender Manual 4.5 — glTF 2.0 : https://docs.blender.org/manual/en/4.5/addons/import_export/scene_gltf2.html — export, matériaux, extensions, Actions/NLA et types d'animation.
- Blender Manual — glTF Binary vs Separate : https://docs.blender.org/manual/en/4.0/addons/import_export/scene_gltf2.html — distinction GLB et glTF + BIN + textures.
- Three.js — GLTFLoader : https://threejs.org/docs/pages/GLTFLoader.html — chargement, extensions et décodeurs.
- Khronos glTF Sample Assets — Duck : https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/Duck
- Khronos glTF Sample Assets — CesiumMan : https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CesiumMan

**Évaluation :** non notée. Deux chargements réels et un test de lecture d'animation constituent des preuves d'intégration ciblées, pas une preuve de maîtrise complète du pipeline de création et export Blender.

**Amélioration de méthode :** séparer systématiquement validation du loader, validation de l'exporteur et validation sur appareil cible. Un asset tiers chargé avec succès ne prouve pas que le pipeline de production Blender est correctement configuré.

**Prochaine étape :** approfondir Draco, Meshopt, KTX2/Basis, tailles d'assets et budgets GPU ; comparer ensuite les variantes compressées et non compressées sans confondre taille réseau, temps de décodage et coût de rendu.


### Séance 24 — Compression et optimisation des assets 3D : Draco, Meshopt et KTX2/Basis (2027-01-01)

**Statut :** notions étudiées, architecture de chargement et livrable TypeScript préparés. Les APIs officielles Three.js ont été vérifiées dans la documentation actuelle. Aucun asset Draco/Meshopt/KTX2 n'a été chargé et comparé dans un navigateur pendant cette séance ; aucune mesure de taille ou de temps n'est revendiquée. Pas de note attribuée.

#### Objectifs
- Distinguer compression de géométrie, compression de buffers glTF et compression de textures.
- Configurer GLTFLoader avec les décodeurs correspondants.
- Comprendre le coût de téléchargement, de décodage, de transcodage, de mémoire GPU et de rendu.
- Concevoir un benchmark honnête entre versions d'un même asset.

#### Recherche et sources officielles consultées le 2027-01-01
- Three.js — GLTFLoader : https://threejs.org/docs/pages/GLTFLoader.html — extensions supportées et méthodes setDRACOLoader, setMeshoptDecoder et setKTX2Loader.
- Three.js — DRACOLoader : https://threejs.org/docs/pages/DRACOLoader.html — géométrie Draco, JS/WASM, worker limit et réutilisation du loader.
- Three.js — KTX2Loader : https://threejs.org/docs/pages/KTX2Loader.html — conteneur KTX2, Basis Universal, transcodage GPU et detectSupport(renderer).
- Khronos — KHR_draco_mesh_compression : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_draco_mesh_compression/README.md — compression des géométries glTF.
- Khronos — EXT_meshopt_compression : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_meshopt_compression/README.md — compression des bufferViews et rapidité de décodage.
- Khronos — KHR_meshopt_compression : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md — variante KHR et statut d'extension.
- Khronos — KHR_texture_basisu : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_basisu/README.md — textures KTX2/Basis Universal et transcodage vers un format GPU disponible.
- Three.js — exemple exporter GLTF : https://threejs.org/examples/misc_exporter_gltf.html — configuration KTX2Loader et MeshoptDecoder dans l'écosystème Three.js.

#### Concepts consolidés
- **Draco / KHR_draco_mesh_compression :** compression spécialisée des données de géométrie (positions, normales, attributs). Elle peut réduire sensiblement le payload de géométrie, mais ajoute un coût de décodage sur l'appareil. Draco seul ne transporte pas matériaux, textures, animations ou hiérarchie de scène ; il est généralement intégré dans un conteneur glTF. Three.js documente un DRACOLoader qui peut utiliser JavaScript ou WebAssembly selon les capacités du navigateur. Réutiliser une seule instance évite de multiplier les décodeurs/Workers.
- **Meshopt / EXT_meshopt_compression :** compression au niveau des bufferViews, pouvant couvrir attributs de géométrie, indices, morph targets, données d'animation et transformations d'instances. Le flux est conçu pour être décodé rapidement et pour fonctionner avec des données préalablement optimisées/quantifiées. GLTFLoader requiert setMeshoptDecoder pour les assets qui utilisent cette extension. Ne pas confondre l'extension KHR_meshopt_compression (statut Release Candidate dans le registre consulté) avec EXT_meshopt_compression (ratifiée).
- **KTX2 / Basis Universal / KHR_texture_basisu :** les textures sont empaquetées dans KTX2 puis transcodées au runtime vers un format de compression GPU pris en charge par l'appareil. Le format de sortie dépend des capacités du renderer. Il faut appeler detectSupport(renderer) avant le chargement. Le transcodage requiert les ressources JS/WASM Basis.
- **Ces solutions ne sont pas interchangeables :** Draco et Meshopt traitent les données de buffers/maillage ; KTX2 concerne les textures. Elles peuvent être utilisées ensemble dans un asset si les extensions et outils de build le permettent.
- **Extensions glTF :** les extensions utilisées et requises doivent être déclarées correctement. Si aucun fallback non compressé n'est fourni et que le lecteur ne prend pas en charge l'extension requise, l'asset ne peut pas être interprété normalement.
- **Compression réseau vs mémoire GPU :** une texture PNG/JPEG téléchargée puis décodée en RGBA peut occuper bien plus de mémoire GPU que son poids réseau. KTX2/Basis peut conserver une représentation GPU bloc-compressée après transcodage. Il faut donc enregistrer séparément les octets réseau, le coût CPU/WASM et la mémoire GPU.
- **Poids du fichier ≠ FPS :** une géométrie plus petite ne réduit pas automatiquement le nombre de triangles, de draw calls, l'overdraw ou le coût du shader. Une compression peut réduire le temps de transfert mais augmenter le temps de décodage. Le bilan dépend du réseau, du processeur, du GPU, de la résolution et du type d'asset.

#### Calcul de budget texture
Pour une texture RGBA8 de 2048 × 2048 :
- 2048 × 2048 × 4 octets = 16 777 216 octets = 16 Mio au niveau de base.
- Avec une chaîne complète de mipmaps, le total théorique est proche de 16 Mio × 4/3 = 21,33 Mio.
- Cette valeur est un calcul théorique pour une texture non compressée RGBA8 ; elle ne constitue pas une mesure d'une texture KTX2 ni d'une allocation GPU réelle. Le format GPU final et les mipmaps changent le résultat.

#### Livrable pratique — factory de chargement Three.js
Configuration de référence à adapter à la version de Three.js épinglée et aux fichiers de décodeur réellement publiés :

~~~ts
import { WebGLRenderer } from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

export async function createOptimizedGLTFLoader(
  renderer: WebGLRenderer
): Promise<{
  loader: GLTFLoader;
  disposeDecoders: () => void;
}> {
  const draco = new DRACOLoader();
  draco.setDecoderPath('/vendor/three/draco/');
  draco.setWorkerLimit(2);

  const ktx2 = new KTX2Loader();
  ktx2.setTranscoderPath('/vendor/three/basis/');
  ktx2.detectSupport(renderer);

  await MeshoptDecoder.ready;

  const loader = new GLTFLoader();
  loader.setDRACOLoader(draco);
  loader.setMeshoptDecoder(MeshoptDecoder);
  loader.setKTX2Loader(ktx2);

  return {
    loader,
    disposeDecoders: () => {
      draco.dispose();
      ktx2.dispose();
    }
  };
}

// Utilisation :
// const { loader, disposeDecoders } = await createOptimizedGLTFLoader(renderer);
// const gltf = await loader.loadAsync('/assets/hero-optimized.glb');
// scene.add(gltf.scene);
//
// À la fermeture de l'application, libérer les ressources du modèle
// selon leur propriété/partage, puis disposeDecoders().
~~~

Les dossiers /vendor/three/draco/ et /vendor/three/basis/ doivent réellement contenir les fichiers de décodeur/transcodeur compatibles avec la version épinglée. Il faut les publier avec des chemins, en-têtes MIME et règles CORS adaptés. Ne pas copier des fichiers d'une version arbitraire. Si un asset n'utilise pas une extension, son décodeur n'est pas nécessaire pour cet asset. Vérifier l'import exact de MeshoptDecoder dans la version installée avant l'intégration.

#### Protocole de benchmark à appliquer
Comparer des variantes issues du même modèle source, avec mêmes textures, mêmes niveaux de détail, mêmes matériaux et mêmes conditions de test :
1. GLB de référence sans compression spécialisée.
2. Variante Draco.
3. Variante Meshopt.
4. Variante avec textures KTX2/Basis.
5. Variante combinée uniquement si le pipeline de production sait la générer et si chaque extension est déclarée correctement.

Pour chaque variante, enregistrer :
- taille transférée (Resource Timing : transferSize/encodedBodySize lorsque l'origine autorise Timing-Allow-Origin) ;
- temps entre le début de la requête et la fin du chargement/décodage ;
- temps de création des ressources et premier rendu ;
- nombre de géométries, triangles, draw calls et textures ;
- mémoire/format des textures si mesurable ;
- qualité visuelle à zoom identique ;
- erreurs console, erreurs WebGL et compatibilité sur les appareils ciblés.

Réaliser plusieurs répétitions, distinguer cache froid/cache chaud, même réseau et même appareil. Mesurer le p50 et le p95 plutôt qu'une seule exécution. renderer.info fournit des compteurs utiles, mais ne représente pas toute la mémoire GPU et ne donne pas directement le temps GPU. Ne pas comparer un asset différent ni conclure sur la base de la seule taille du fichier.

#### Travail effectivement réalisé et limites
- Lecture des pages officielles Three.js et spécifications Khronos citées ci-dessus.
- Comparaison conceptuelle des trois familles de compression.
- Calcul théorique du budget d'une texture RGBA8 2048² avec mipmaps.
- Rédaction d'une factory TypeScript de configuration des trois décodeurs et d'un protocole de benchmark.
- Aucun asset compressé n'a été téléchargé, généré ou exécuté pendant cette séance.
- Aucun export Blender n'a été effectué ; aucune taille avant/après, aucun temps de chargement ou de décodage, aucune mémoire GPU et aucun FPS n'ont été mesurés.
- La factory est un livrable de référence, non compilé ni exécuté dans cette séance ; l'import MeshoptDecoder et la présence des ressources de décodeur doivent être confirmés sur la version réellement installée.

#### Évaluation
**Non notée.** Les objectifs conceptuels et l'architecture de code ont été traités, mais aucun test pratique d'asset compressé n'a été exécuté et aucun examinateur indépendant n'a évalué le livrable. Il serait trompeur d'attribuer une note de maîtrise.

#### Amélioration de la méthode
Bottleneck : les séances précédentes validaient le chargement et le rendu d'assets, mais ne mesuraient pas encore le pipeline de compression. Changement : séparer dans les futurs benchmarks taille réseau, temps CPU de décodage/transcodage, mémoire GPU et coût de rendu. Critère : chaque variante doit être testée sur le même appareil et le même modèle, avec répétitions et résultats p50/p95. Résultat de cette séance : protocole conçu, expérimentation réelle encore à réaliser.

#### Prochaine étape
Obtenir un modèle identique dans des variantes Draco, Meshopt et KTX2, ou générer ces variantes dans un environnement Blender/outil glTF disponible ; mesurer tailles, latence de chargement, décodage, rendu et qualité. Ensuite, terminer les audits responsive, accessibilité, performance, SEO et sécurité avant de préparer l'examen capstone Open Agent Skills. Revue espacée de cette séance : 2027-01-02.


### Séance 25 — Benchmark statique d'assets Khronos : Draco, Meshopt EXT et KTX2/Basis (2027-01-01)

**Statut :** comparaison reproductible des tailles de fichiers officiels réalisée via l'API GitHub et inspection des documents glTF/README ; les déclarations d'extensions ont été vérifiées. Les tentatives de lancer les modules Three.js dans le navigateur distant ont échoué au stade de résolution des imports ESM/import map ; aucun chargement GLTFLoader, décodage ou rendu des trois variantes compressées n'est donc revendiqué. Pas de note attribuée.

#### Objectifs
- Trouver des variantes officielles du même modèle dans plusieurs niveaux de compression.
- Comparer les tailles totales des dossiers et isoler les buffers ou textures.
- Vérifier les extensions réellement déclarées dans les documents glTF.
- Distinguer les mesures de taille stockée des mesures de transfert HTTP, de décodage et de rendu.
- Corriger toute confusion entre KHR_meshopt_compression et EXT_meshopt_compression.

#### Sources consultées
- Khronos glTF Sample Assets : https://github.com/KhronosGroup/glTF-Sample-Assets — dépôt de référence contenant les modèles et leurs variantes.
- Khronos Duck : https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/Duck — variante glTF et glTF-Draco.
- Khronos BrainStem : https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/BrainStem — variante glTF et glTF-Meshopt-EXT.
- Khronos FlightHelmet README : https://github.com/KhronosGroup/glTF-Sample-Assets/blob/main/Models/FlightHelmet/README.md — procédure glTF-Transform, choix ETC1S/UASTC et tableau de tailles des textures.
- Three.js GLTFLoader : https://threejs.org/docs/pages/GLTFLoader.html — prise en charge de KHR_draco_mesh_compression, KHR_meshopt_compression, EXT_meshopt_compression et KHR_texture_basisu ; décodeurs configurables.
- Khronos KHR_texture_basisu : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_basisu/README.md — statut ratifié et transcodage universel vers le format GPU adapté.
- Khronos KHR_meshopt_compression : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md — statut Release Candidate dans la version consultée.
- Khronos EXT_meshopt_compression : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Vendor/EXT_meshopt_compression/README.md — statut Complete/Ratified.
- Khronos KTX Artist Guide : https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md — KTX reste compressé en mémoire et est transcodé vers le format GPU de l'appareil.

#### Méthode et provenance des tailles
- Inventaire du dépôt par l'API GitHub git/trees/main?recursive=1.
- Pour chaque variante, addition des tailles GitHub size des fichiers .gltf, .glb, .bin, .png, .jpg, .jpeg et .ktx2 présents dans le dossier.
- Inspection des fichiers .gltf bruts via raw.githubusercontent.com pour lire extensionsUsed, extensionsRequired, buffers, meshes, nodes, textures et images.
- Les tailles sont des tailles de fichiers stockés dans le dépôt, en octets, pas des tailles de réponse HTTP compressées (gzip/Brotli), pas des mesures Resource Timing et pas des temps de téléchargement.
- Les dossiers comparés sont les variantes publiées par Khronos pour le même modèle. Les différences de format glTF/JSON, de buffers et d'extensions sont prises en compte dans les limites décrites ci-dessous.

#### Résultats 1 — Duck / Draco
Dossiers Khronos :
- Models/Duck/glTF/ : Duck.gltf 4 964 o + Duck0.bin 102 040 o + DuckCM.png 16 302 o = **123 306 o**.
- Models/Duck/glTF-Draco/ : Duck.gltf 3 797 o + Duck.bin 10 368 o + DuckCM.png 16 302 o = **30 467 o**.
- Réduction du dossier : (1 − 30 467 / 123 306) × 100 = **75,29 %**.
- Réduction du buffer géométrique : (1 − 10 368 / 102 040) × 100 = **89,84 %**.
- Les deux documents indiquent 1 mesh, 3 nodes, 1 texture et 1 image.
- Variante brute : aucune extension de compression ; buffer byteLength 102 040.
- Variante Draco : extensionsUsed et extensionsRequired contiennent KHR_draco_mesh_compression ; buffer byteLength 10 368.
- Le PNG est identique dans les deux dossiers ; c'est pourquoi la réduction du dossier total est inférieure à celle du seul buffer de géométrie.

**Interprétation :** pour cet exemple, Draco réduit fortement le payload de géométrie. Le résultat ne prouve pas que Draco réduit les triangles, le temps GPU ou le FPS ; il réduit les octets de représentation géométrique avant décodage.

#### Résultats 2 — BrainStem / Meshopt
Dossiers Khronos :
- Models/BrainStem/glTF/ : BrainStem.gltf 232 477 o + BrainStem0.bin 3 105 104 o = **3 337 581 o**.
- Models/BrainStem/glTF-Meshopt-EXT/ : BrainStem.gltf 81 504 o + BrainStem.bin 347 840 o = **429 344 o**.
- Réduction des fichiers du dossier : (1 − 429 344 / 3 337 581) × 100 = **87,14 %**.
- Les deux documents indiquent 1 mesh et 22 nodes.
- La variante compressée utilise KHR_mesh_quantization et EXT_meshopt_compression dans extensionsUsed et extensionsRequired.
- Cette variante utilise bien l'extension EXT ratifiée, pas KHR_meshopt_compression.
- Le modèle BrainStem est un asset animé/hiérarchique dans la collection Khronos ; ce benchmark de taille ne vérifie pas la conservation des animations par un loader ni la fidélité de pose.

**Correction technique importante :**
- Le dossier glTF-Meshopt de BrainStem est une variante utilisant KHR_meshopt_compression.
- Le dossier glTF-Meshopt-EXT utilise EXT_meshopt_compression.
- La spécification consultée donne toujours le statut **Release Candidate** à KHR_meshopt_compression et **Complete, Ratified** à EXT_meshopt_compression.
- La documentation Three.js actuelle répertorie la prise en charge des deux extensions via GLTFLoader et setMeshoptDecoder.
- Pour ce comparatif, seule la variante EXT a été utilisée afin de ne pas présenter la KHR RC comme ratifiée.

#### Résultats 3 — FlightHelmet / KTX2 Basis Universal
Dossiers Khronos :
- Models/FlightHelmet/glTF/ : total des fichiers **48 392 569 o**.
- Models/FlightHelmet/glTF-KTX-BasisU/ : total des fichiers **33 959 955 o**.
- Réduction du dossier : (1 − 33 959 955 / 48 392 569) × 100 = **29,82 %**.
- Les deux documents ont 6 meshes, 6 nodes, 15 textures, 15 images et le même buffer géométrique de 3 227 148 octets.
- Variante KTX2 : extensionsUsed contient KHR_texture_basisu et extensionsRequired la contient également ; le client doit donc la prendre en charge pour charger cette variante.
- Le README Khronos documente les textures : total avant **43,06 Mio**, après **29,29 Mio**, delta **−13,76 Mio** (environ 31,96 % de réduction selon les octets relevés).
- La méthode de traitement utilise glTF-Transform v4.3.0 : ETC1S pour les textures baseColor, UASTC pour normal, occlusion et metallicRoughness.
- Certaines textures UASTC augmentent individuellement en taille ; par exemple GlassPlastic normal passe de 2,53 MB à 2,63 MB selon le README. D'autres diminuent fortement. Il faut évaluer la qualité et le poids texture par texture, pas supposer un gain universel.
- Le buffer géométrique et les six meshes ne sont pas compressés différemment dans cette variante ; le gain total provient principalement des images KTX2.

#### Synthèse chiffrée

| Modèle | Référence | Variante | Réduction |
|---|---:|---:|---:|
| Duck, dossier entier | 123 306 o | 30 467 o | 75,29 % |
| Duck, buffer géométrie | 102 040 o | 10 368 o | 89,84 % |
| BrainStem, dossier entier | 3 337 581 o | 429 344 o | 87,14 % |
| FlightHelmet, dossier entier | 48 392 569 o | 33 959 955 o | 29,82 % |
| FlightHelmet, textures selon README | 43,06 Mio | 29,29 Mio | ≈31,96 % |

Ces pourcentages décrivent des octets de fichiers stockés dans le dépôt, pas des gains de latence ni de mémoire GPU. Les variantes ont des manifestes et extensions différents ; la compatibilité, le fallback et les paramètres de qualité doivent être vérifiés avant toute utilisation en production.

#### Diagnostic de l'intégration runtime
- Tentative de lancer Three.js r188 et GLTFLoader dans un navigateur Firecrawl distant avec import map et addons ESM.
- Le navigateur a renvoyé un avertissement indiquant qu'une règle d'import map pour le specifier three avait été retirée parce qu'elle entrait en conflit avec des specifiers déjà résolus ; les imports de module n'ont pas abouti et window.__benchResults n'a jamais été renseigné.
- Aucun résultat PASS/FAIL de GLTFLoader sur Duck Draco, BrainStem Meshopt ou FlightHelmet KTX2 n'est donc disponible.
- Pas de décodage Draco/WASM, pas de MeshoptDecoder, pas de transcodage Basis, pas de rendu compressé, pas de mesure du temps de chargement, pas de transfert HTTP, pas de mémoire GPU ni de FPS.
- Ce diagnostic est une limite de l'environnement de test/import ESM, pas une preuve d'incompatibilité des assets ou de Three.js.
- La prochaine validation doit utiliser une page/browser vierge avec import map installée avant tout module, ou un bundler temporaire et une version Three.js épinglée, puis exécuter les assets en séquence.

#### Évaluation
**Non notée.** Preuve obtenue : tailles de fichiers vérifiées par GitHub API, manifestes glTF analysés et tableau de tailles FlightHelmet recoupé avec le README Khronos. Aucun test de décodage ou de rendu runtime n'a été réussi dans cette séance ; aucun examinateur indépendant.

#### Limites et prudence sur les licences
- Khronos avertit que les licences varient selon les modèles. Vérifier le README et la licence du modèle avant toute réutilisation ou redistribution.
- Le README FlightHelmet indique CC0 ; les licences de Duck et BrainStem sont distinctes et ne doivent pas être présumées libres pour un usage commercial.
- Les mesures statiques ne suffisent pas à choisir une technique de production : qualité, coût de décodage, mémoire GPU, compatibilité et coût d'outillage comptent aussi.

#### Amélioration de la méthode
Bottleneck : l'environnement navigateur distant n'a pas permis de résoudre les modules ESM après qu'un specifier three avait déjà été résolu ; le protocole n'a donc pas produit de validation de décodeur. Changement proposé : utiliser une page vierge et injecter l'import map avant tout module, ou produire une petite application Vite avec dépendances verrouillées et lancer un navigateur réel. Critère de succès : les trois variantes doivent se charger et se rendre sans erreur, avec versions Three.js/décodeurs enregistrées et résultats mesurés séparément. Expérience non encore évaluée ; aucun gain de méthode n'est revendiqué.

#### Prochaine étape
Réussir l'intégration runtime dans un navigateur vierge ou via un bundle Vite : charger les trois variantes, confirmer extensions/décodeurs, mesurer temps de chargement/décodage et premier rendu, compter meshes/triangles/draw calls, comparer les images, et relever erreurs. Distinguer cache froid/chaud et transfert HTTP des tailles de fichiers. Ensuite, audits responsive, accessibilité, performance, SEO et sécurité avant le capstone Open Agent Skills. Revue espacée : 2027-01-02.


### Séance 26 — Intégration runtime réelle des variantes Draco, EXT_meshopt et KTX2 avec Three.js r188 (2027-01-01)

**Statut :** les trois assets Khronos ont été chargés, décodés et rendus dans un navigateur distant propre avec les modules ESM et les décodeurs officiels Three.js r188. Les trois chargements sont PASS ; WebGL2 actif ; aucune erreur WebGL signalée. Pas de note attribuée : il s'agit d'une validation d'intégration ciblée, pas d'un examen complet ni d'un benchmark matériel représentatif.

#### Objectifs
- Résoudre le problème de résolution ESM/import map observé à la séance 25.
- Charger réellement un asset utilisant chacun des codecs : Draco, EXT_meshopt et KTX2/Basis.
- Vérifier les décodeurs, la scène, le premier rendu et les erreurs WebGL.
- Vérifier que l'animation du modèle Meshopt est conservée.
- Confirmer que les textures KTX2 sont chargées comme textures compressées.
- Séparer les mesures exploratoires des conclusions de performance.

#### Sources consultées
- Three.js GLTFLoader (documentation officielle) : https://threejs.org/docs/pages/GLTFLoader.html — extensions prises en charge et méthodes setDRACOLoader, setKTX2Loader et setMeshoptDecoder.
- Three.js DRACOLoader : https://threejs.org/docs/pages/DRACOLoader.html — configuration du chemin des décodeurs Draco et workers.
- Three.js KTX2Loader : https://threejs.org/docs/pages/KTX2Loader.html — configuration du transcoder Basis et detectSupport(renderer).
- Three.js installation/addons : https://threejs.org/manual/#installation#addons — import explicite des addons et cohérence de version.
- Khronos glTF Sample Assets : https://github.com/KhronosGroup/glTF-Sample-Assets — modèles et variantes testés.
- Khronos KHR_texture_basisu : https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_basisu/README.md — conteneur KTX2 et transcodage Basis Universal.

#### Résolution de l'environnement ESM
- Création d'un document navigateur vierge avec import map présente dans le <head>, avant le premier script type="module".
- Import map épinglée sur three@0.188.0 et le préfixe three/addons/ vers examples/jsm/.
- Le test minimal a confirmé THREE.REVISION = 188 et l'import de GLTFLoader.
- Le test complet a importé GLTFLoader, DRACOLoader, KTX2Loader et MeshoptDecoder depuis la même version.
- Configuration : DRACOLoader.setDecoderPath(.../examples/jsm/libs/draco/), KTX2Loader.setTranscoderPath(.../examples/jsm/libs/basis/), KTX2Loader.detectSupport(renderer), await MeshoptDecoder.ready, puis enregistrement des trois décodeurs dans GLTFLoader.
- La page a affiché les résultats dans le DOM après exécution, ce qui a évité de dépendre d'une variable globale non récupérée par l'outil d'automatisation.
- Cette correction a contourné le problème de contexte/import observé précédemment ; elle ne prouve pas qu'une application de production bundlée n'aura aucun problème de configuration.

#### Résultats runtime — première exécution séquentielle
Environnement : Chrome 159 distant, Linux x86_64, WebGL2. Le renderer non masqué indiqué par le navigateur était ANGLE / Vulkan / SwiftShader (rendu logiciel). Viewport 320 × 240. Les durées sont une seule observation par asset, pas des p50/p95.

| Asset | Chargement + décodage (ms) | Préparation + premier rendu (ms) | Meshes | Triangles | Draw calls | Animations | Erreur GL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Duck Draco | 63,8 | 4,8 | 1 | 4 212 | 1 | 0 | 0 |
| BrainStem EXT_meshopt | 53,2 | 23,9 | 49 | 61 666 | 49 | 1 | 0 |
| FlightHelmet KTX2 | 727,8 | 121,3 | 6 | 94 722 | 11 | 0 | 0 |

- Les temps « chargement + décodage » couvrent l'opération loadAsync observée : téléchargement, parsing et décodage combinés ; ils ne séparent pas précisément chaque sous-étape.
- « Préparation + premier rendu » comprend le calcul de bounding box, le centrage/cadrage de la caméra et l'appel render ; ce n'est pas une mesure isolée du temps GPU.
- Le nombre de draw calls est celui de renderer.info.render.calls après un rendu isolé de chaque scène.
- Les trois assets ont renvoyé gl.getError() = 0. Le renderer signalait WebGL2.
- Ces timings sont propres à cet environnement logiciel distant et à une seule exécution ; ils ne permettent pas de comparer la vitesse relative des codecs ni de prédire un téléphone réel.

#### Vérification supplémentaire — animation et KTX2
- BrainStem EXT_meshopt : GLTFLoader a retrouvé le clip animation_0, durée 34,9 s, 13 tracks et 18 os. Après AnimationMixer.update(0,75), le quaternion du premier os avait changé ; l'animation a donc été effectivement évaluée après décodage.
- FlightHelmet KTX2 : 30 références de textures compressées ont été trouvées dans les propriétés de matériaux ; renderer.info.memory.textures indiquait 17 textures comptées. Les références répétées ne doivent pas être interprétées comme 30 textures GPU distinctes. Le format GL rapporté par les objets de texture était 36492 ; aucune traduction en format matériel précis n'est affirmée ici. gl.getError() = 0.
- Le chargement KTX2 a donc bien produit des objets CompressedTexture, avec le transcoder Basis chargé et detectSupport(renderer) exécuté.

#### Resource Timing et limites de mesure réseau
- Resource Timing a exposé des entrées pour les assets et les fichiers de décodeurs/transcodeurs.
- Pour les ressources servies depuis raw.githubusercontent.com, transferSize, encodedBodySize et decodedBodySize étaient à 0 en raison de l'absence de données de taille cross-origin accessibles dans ce contexte. Il est donc impossible de tirer une taille transférée fiable de ces entrées.
- Les ressources CDN des décodeurs exposaient certains octets et timings, mais cela ne constitue pas une mesure complète du coût réseau des assets.
- Le deuxième chargement du même modèle KTX2 a bénéficié d'un contexte navigateur déjà utilisé et possiblement de caches chauds ; il ne constitue pas un protocole cache froid/chaud contrôlé.

#### Validation et qualité de preuve
- Trois assets distincts chargés avec succès : Duck Draco, BrainStem EXT_meshopt, FlightHelmet KTX2.
- GLTFLoader r188 et les trois familles de décodeurs ont été réellement exécutés dans le navigateur.
- Le modèle BrainStem a conservé une animation exploitable ; le modèle FlightHelmet a produit des textures compressées.
- Aucun échec de shader/GL n'a été rapporté dans les tests ciblés.
- Environnement : Chrome 159 sous Linux, SwiftShader logiciel. Il ne représente pas un GPU mobile ou desktop physique.
- Pas de comparaison visuelle à qualité égale entre les assets compressés et originaux ; pas de répétitions, p50/p95, mesure fiable de transfert HTTP, FPS, temps GPU, mémoire GPU réelle, consommation, chaleur, Safari ou Android physique.
- Les tests ne démontrent pas qu'un codec est toujours meilleur qu'un autre. Le choix doit dépendre de la nature de l'asset, de la qualité, des appareils cibles et du pipeline de livraison.

#### Livrable technique — configuration de référence
```ts
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { DRACOLoader } from "three/addons/loaders/DRACOLoader.js";
import { KTX2Loader } from "three/addons/loaders/KTX2Loader.js";
import { MeshoptDecoder } from "three/addons/libs/meshopt_decoder.module.js";

const draco = new DRACOLoader();
draco.setDecoderPath("/vendor/three/draco/");

const ktx2 = new KTX2Loader();
ktx2.setTranscoderPath("/vendor/three/basis/");
ktx2.detectSupport(renderer);

await MeshoptDecoder.ready;

const loader = new GLTFLoader();
loader.setDRACOLoader(draco);
loader.setKTX2Loader(ktx2);
loader.setMeshoptDecoder(MeshoptDecoder);

const gltf = await loader.loadAsync("/assets/model.glTF");
scene.add(gltf.scene);

// À la fermeture : libérer les ressources appartenant à la scène,
// puis les workers/transcodeurs lorsqu'ils ne sont plus partagés.
draco.dispose();
ktx2.dispose();
```
Les chemins /vendor doivent être fournis avec les fichiers issus de la version Three.js verrouillée. En production, éviter de disposer un décodeur partagé tant que d'autres loaders ou scènes l'utilisent.

#### Évaluation
**Non notée.** Trois tests d'intégration runtime ont réussi, avec une vérification ciblée de l'animation et des textures compressées. L'environnement SwiftShader, l'absence de mesures répétées et l'absence d'examinateur indépendant ne permettent pas d'attribuer une note de maîtrise.

#### Amélioration de la méthode
Bottleneck précédent : import ESM et récupération des résultats de test dans un contexte navigateur distant. Changement appliqué : page vierge, import map dans le head avant tout module, versions épinglées, résultat écrit dans le DOM. Résultat : import de Three.js r188 et chargement des trois assets réussis. Le changement est **efficace pour ce banc d'essai** ; il reste à vérifier dans un projet bundlé et dans le navigateur de production.

#### Prochaine étape
Construire un benchmark reproductible avec plusieurs répétitions, séparer cache froid et chaud, mesurer les transferts sur une origine autorisant Timing-Allow-Origin, et tester sur un vrai appareil physique si disponible. Ensuite, terminer les audits responsive, accessibilité, performance, SEO et sécurité avant l'examen capstone Open Agent Skills. Revue espacée : 2027-01-02.


### Séance 27 — Benchmark de scènes 3D : chargement, soumission CPU, GPU et fluidité (2027-01-01)

**Statut :** protocole pratique exécuté sur les trois assets compressés de la séance 26. Résultats exploratoires enregistrés, sans note : environnement SwiftShader, un seul passage par asset, absence de timer GPU et absence de matériel physique.

#### Objectifs observables
- Distinguer le temps de téléchargement/parsing/décodage du temps du premier rendu.
- Distinguer la durée de l'appel JavaScript `renderer.render()` de la durée réelle d'exécution GPU.
- Calculer des percentiles sur un échantillon de rendus répétés.
- Vérifier la disponibilité d'un timer GPU WebGL2.
- Diagnostiquer les restrictions cross-origin de Resource Timing.
- Éviter les conclusions de performance qui ne sont pas supportées par les mesures.

#### Sources consultées
- MDN, `PerformanceResourceTiming.transferSize` : https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/transferSize — la valeur est 0 pour une ressource cross-origin sans autorisation Timing-Allow-Origin, mais aussi dans certains cas de cache ; le zéro seul ne prouve donc pas un cache hit.
- MDN, `Timing-Allow-Origin` : https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin — en-tête distinct de CORS, nécessaire pour exposer les métriques Resource Timing restreintes cross-origin.
- MDN, Resource Timing : https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Resource_timing — propriétés limitées cross-origin et buffer d'entrées.
- Three.js, WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — renderer.info expose calls, triangles, géométries et textures pour diagnostic ; ce ne sont pas des mesures de FPS ou de temps GPU.
- Chrome DevTools, Performance : https://developer.chrome.com/docs/devtools/performance — enregistrement de l'activité d'exécution, des frames et des pistes renderer/GPU.
- Chrome DevTools, Rendering performance : https://developer.chrome.com/docs/devtools/rendering/performance/ — Frame Rendering Stats pour estimer FPS et frames perdues.
- MDN, EXT_disjoint_timer_query : https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query — requêtes asynchrones de durée GPU ; extension WebGL2 spécifique.
- Khronos, EXT_disjoint_timer_query_webgl2 : https://registry.khronos.org/webgl/extensions/EXT_disjoint_timer_query_webgl2/ — mesures asynchrones TIME_ELAPSED et drapeau GPU_DISJOINT.

#### Modèle mental de mesure
1. **Chargement/décodage** : `loadAsync()` couvre plusieurs étapes agrégées : réseau, parsing, décodeurs et préparation des ressources. Il ne permet pas d'isoler chaque étape sans instrumentation complémentaire.
2. **Premier rendu** : temps mural autour du premier `renderer.render()`; peut inclure compilation de programmes, upload de ressources et soumission. Ce n'est pas un temps GPU pur.
3. **Soumission CPU** : temps mural de l'appel `renderer.render()` lors de rendus suivants. La soumission peut être asynchrone par rapport à l'exécution GPU ; un appel court ne garantit pas que le GPU ait fini.
4. **Temps GPU** : nécessite une instrumentation GPU appropriée, par exemple `EXT_disjoint_timer_query_webgl2` si elle est disponible et non disjointe. Il faut interroger le résultat plus tard, sans bloquer le pipeline.
5. **Fluidité** : observer les intervalles requestAnimationFrame / les frames présentées et les pertes, sur l'appareil cible. Une moyenne FPS ne suffit pas à caractériser les saccades ; p95/p99 des intervalles de frame et les frames perdues sont utiles.
6. **Ressources** : renderer.info.render.calls et triangles décrivent le travail envoyé par frame ; renderer.info.memory.geometries/textures sont des compteurs de diagnostic, pas des octets de mémoire GPU.

Repères de budget calculés :
- 60 FPS correspondent à 16,67 ms par frame.
- 30 FPS correspondent à 33,33 ms par frame.
Ces valeurs sont des budgets théoriques de frame entière, pas des objectifs de temps CPU pour un seul appel render().

#### Exercice pratique effectué — banc de test Three.js r188
Environnement : Chrome 159 distant sous Linux x86_64, WebGL2, ANGLE / Vulkan / SwiftShader (rendu logiciel). Viewport 320 × 240, DPR 1. Pour chaque asset : `loadAsync`, cadrage, premier rendu, 10 rendus d'échauffement, puis 60 appels `renderer.render()` chronométrés avec `performance.now()`. Percentiles calculés sur les 60 échantillons. Un seul passage par modèle.

| Asset | loadAsync (ms) | premier render() (ms) | p50 soumission CPU (ms) | p95 soumission CPU (ms) | max (ms) | draw calls | triangles |
|---|---:|---:|---:|---:|---:|---:|---:|
| Duck Draco | 234 | 24,2 | 0,0 | 0,1 | 0,2 | 1 | 4 212 |
| BrainStem EXT_meshopt | 485,5 | 25,8 | 0,1 | 0,2 | 1,6 | 49 | 61 666 |
| FlightHelmet KTX2 | 4 336,1 | 131 | 0,1 | 0,5 | 2,4 | 11 | 94 722 |

- Trois modèles ont été chargés et rendus ; WebGL2 actif ; gl.getError() = 0 pour les trois.
- Le premier rendu FlightHelmet a été le plus coûteux dans ce passage, mais son asset possède aussi beaucoup plus de textures et une complexité différente. On ne peut pas attribuer ce résultat au seul format KTX2.
- Les valeurs p50/p95 de soumission CPU sont très petites et quantifiées par la résolution de l'horloge disponible ; les zéros et dixièmes de milliseconde ne permettent pas de conclure à une différence de performance fiable entre assets.
- Les 60 appels sont des rendus synchrones commandés par le script, pas 60 frames présentées à l'écran via requestAnimationFrame. Aucun FPS n'est déduit de ces chiffres.
- Le champ `renderer.info.memory.textures` a montré des compteurs variant d'un asset à l'autre, mais le test n'a pas isolé une mémoire GPU en octets ni démontré une empreinte par asset ; ne pas utiliser ce champ comme mesure de mémoire réelle.

#### Diagnostic GPU timer et réseau
- `gl.getExtension("EXT_disjoint_timer_query_webgl2")` a renvoyé `null` dans cet environnement. Aucun temps GPU matériel ne peut donc être fourni à partir de ce test.
- Resource Timing a montré `transferSize=0` et `encodedBodySize=0` pour les ressources cross-origin GitHub. Selon MDN, ce résultat est attendu si Timing-Allow-Origin n'autorise pas l'origine de la page ; il ne permet pas de connaître les octets transférés.
- Les fichiers du transcoder Basis servis depuis le CDN exposaient des tailles (par exemple JS : transferSize 13 999 o ; WASM : 203 905 o), mais ces seules ressources ne représentent pas le poids complet du modèle.
- Le contexte était neuf, mais la politique de cache réseau n'a pas été contrôlée explicitement. Le test n'est donc pas qualifié de « cache froid certifié ».
- Aucun test sur téléphone, GPU desktop physique, Safari ou Android natif ; pas de mesures thermiques, énergétiques, de mémoire GPU réelle ou de p95 des frames affichées.

#### Exemple de percentile utilisé
```ts
function percentile(values: number[], q: number): number {
  if (values.length === 0) throw new Error("No samples");
  const sorted = [...values].sort((a, b) => a - b);
  const index = Math.ceil(q * sorted.length) - 1;
  return sorted[Math.max(0, Math.min(index, sorted.length - 1))];
}

const p50 = percentile(renderSubmissionMs, 0.50);
const p95 = percentile(renderSubmissionMs, 0.95);
```
Pour des mesures publiables, documenter la méthode de percentile, la taille de l'échantillon, les échauffements, le matériel, le navigateur, le DPR, la résolution, les extensions et l'état du cache.

#### Interprétation et erreurs évitées
- Erreur évitée : appeler p95 de `renderer.render()` « temps GPU ». C'est une mesure CPU/wall-time de l'appel et de la soumission.
- Erreur évitée : déduire FPS à partir de durées de rendu appelées en boucle hors requestAnimationFrame.
- Erreur évitée : interpréter `transferSize=0` comme preuve de cache hit. L'absence de Timing-Allow-Origin peut également produire zéro.
- Erreur évitée : comparer les durées de modèles différents comme s'ils avaient le même nombre de meshes, de textures, de triangles et les mêmes shaders.
- Limite restante : pour obtenir un vrai profil GPU, le timer query doit être disponible ; il faut ensuite vérifier GPU_DISJOINT et lire le résultat de manière asynchrone. Si l'extension est absente, utiliser les outils de profilage du navigateur et des mesures de frame sur appareil réel.

#### Évaluation
**Non notée.** L'apprenant a exécuté un banc de test de 3 assets, 180 appels chronométrés après échauffement, calculé p50/p95, testé la disponibilité du timer GPU et vérifié le comportement cross-origin de Resource Timing. Le protocole est utile pour distinguer les métriques, mais la plateforme SwiftShader, l'horloge quantifiée, l'absence de répétitions indépendantes et l'absence d'appareil physique empêchent une évaluation fiable de la performance réelle. Aucun examinateur indépendant n'a été mobilisé.

#### Amélioration de méthode
Bottleneck : confusion possible entre temps de soumission CPU, temps GPU et fluidité perçue. Changement appliqué : classer chaque métrique par couche, mesurer p50/p95 sur 60 échantillons après échauffement, puis tester explicitement le support GPU timer et les restrictions TAO avant de conclure. Critère de succès : aucun rapport futur ne nomme un temps CPU « temps GPU » et aucune comparaison de transfert ne repose sur un zéro cross-origin sans vérifier les en-têtes. Résultat : **amélioration de rigueur méthodologique démontrée sur cette séance** ; la performance réelle reste non mesurée.

#### Prochaine étape
Commencer l'audit responsive et accessibilité d'une scène 3D immersive : adaptation de la résolution et du DPR, interaction tactile/clavier, alternatives HTML, reduced motion, absence de WebGL, et budgets visuels/performance. Garder le benchmark comme protocole à compléter sur GPU physique et timer query lorsque disponible. Revue espacée : 2027-01-02.


### Séance 28 — Responsive et accessibilité d'une scène 3D immersive (2027-01-01)

**Statut :** conception et test d'un pattern responsive/accessibilité. Les tests DOM et interactions ont réussi dans le navigateur distant avec un renderer simulé ; ils ne constituent pas une validation du rendu GPU réel, d'un appareil physique ni de la conformité WCAG complète. Aucune note attribuée.

#### Objectifs observables
- Adapter le layout de l'expérience à un écran large et à un viewport mobile.
- Redimensionner le drawing buffer et la caméra à partir des dimensions CSS du conteneur.
- Borner le DPR effectif et le nombre de pixels de rendu par une politique explicite.
- Désactiver l'animation autonome lorsque prefers-reduced-motion est activé.
- Rendre les actions 3D accessibles sans souris, sans glisser-déposer et au toucher.
- Garder la description et les informations disponibles si WebGL échoue.
- Distinguer les tests du DOM simulé d'une validation réelle Three.js.

#### Sources consultées
- Three.js Manual, Responsive Design : https://threejs.org/manual/pages/responsive.html — dimensions CSS du canvas distinctes du drawing buffer, setSize(width,height,false), calcul de l'aspect de caméra, éviter de redimensionner inutilement ; le manuel avertit contre l'utilisation aveugle du DPR natif.
- Three.js WebGLRenderer : https://threejs.org/docs/pages/WebGLRenderer.html — setPixelRatio et setSize ; paramètres du drawing buffer.
- W3C, WCAG 2.2 Recommendation : https://www.w3.org/TR/2023/REC-WCAG22-20231005/ — SC 2.1.1 Keyboard, SC 2.5.7 Dragging Movements, SC 2.5.8 Target Size (Minimum) 24×24 CSS px niveau AA.
- MDN, Using media queries for accessibility : https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility — prefers-reduced-motion et réduction/suppression des mouvements non essentiels.
- MDN, touch-action : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action — partage des gestes entre navigateur et application ; pointercancel lorsque le navigateur prend en charge un geste.
- MDN, Window.devicePixelRatio : https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio — ratio pixels physiques/CSS, pouvant changer avec le zoom et le déplacement entre écrans.

#### Principes d'architecture
1. **Le layout est gouverné par CSS.** Le canvas occupe un conteneur de taille déterminée par CSS ; la scène observe les dimensions de ce conteneur avec ResizeObserver, et non seulement window.innerWidth.
2. **Deux tailles de canvas.** La taille CSS décrit l'espace affiché ; le drawing buffer décrit le nombre de pixels effectivement rendus. Le ratio caméra utilise largeur CSS / hauteur CSS, et non la taille physique du buffer.
3. **DPR plafonné.** Le DPR natif peut être élevé et augmenter le coût de pixel shading au carré. Une politique de départ utilise maxDpr=1.5 et un budget configurable de 4 000 000 pixels. Ce sont des paramètres d'essai, pas des seuils universels ou des prescriptions Three.js.
4. **Réduire les mises à jour.** N'appeler setPixelRatio/setSize que lorsqu'une taille ou un ratio change ; mettre à jour camera.aspect et updateProjectionMatrix ; ignorer dimensions nulles en les bornant à 1.
5. **Mouvement facultatif.** prefers-reduced-motion coupe la boucle autonome ; la scène effectue un rendu statique. Les commandes manuelles ne reposent pas sur une transition animée.
6. **HTML d'abord.** Titres, description, actions et états restent dans le DOM. Le canvas décoratif porte aria-hidden=true ; il ne doit pas être le seul endroit où une information ou une action existe.
7. **Pas de drag obligatoire.** Les actions sont proposées sous forme de boutons natifs avec noms accessibles et activation clavier/tactile. Si une interaction de glissement est ajoutée, proposer un contrôle équivalent sans glissement.
8. **Dégradation gracieuse.** Si WebGLRenderer ne peut pas être créé, masquer le canvas et afficher un fallback descriptif. La page conserve le contenu et les actions essentielles.

#### Politique DPR — calcul et exemples
Fonction :
```ts
type RenderBudget = {
  width: number;
  height: number;
  dpr: number;
  maxDpr?: number;
  maxPixels?: number;
};

function pixelRatioFor({
  width, height, dpr, maxDpr = 1.5, maxPixels = 4_000_000,
}: RenderBudget): number {
  const w = Math.max(1, width);
  const h = Math.max(1, height);
  const device = Math.max(1, Number.isFinite(dpr) ? dpr : 1);
  return Math.min(device, maxDpr, Math.sqrt(maxPixels / (w * h)));
}
```

Échantillons calculés avec DPR matériel simulé = 3 :
| Viewport CSS | DPR de rendu choisi | Pixels du buffer estimés |
|---|---:|---:|
| 390 × 844 | 1,5 | 740 610 |
| 820 × 1 180 | 1,5 | 2 177 100 |
| 1 920 × 1 080 | 1,389 | ≈4 000 000 |

Interprétation : plafonner le DPR limite le coût potentiel de fragments et de mémoire des buffers, mais ne garantit pas un FPS donné. Le budget doit être mesuré et ajusté sur les appareils cibles. Les textures, effets plein écran, overdraw, géométrie et shaders restent des coûts distincts.

#### Livrable TypeScript — contrôleur de resize et animation

```ts
import * as THREE from "three";

type Options = {
  container: HTMLElement;
  canvas: HTMLCanvasElement;
  fallback: HTMLElement;
  maxDpr?: number;
  maxPixels?: number;
};

export function mountHero({
  container, canvas, fallback, maxDpr = 1.5, maxPixels = 4_000_000,
}: Options) {
  let renderer: THREE.WebGLRenderer | undefined;
  let geometry: THREE.BufferGeometry | undefined;
  let material: THREE.Material | undefined;
  let mesh: THREE.Mesh | undefined;
  let observer: ResizeObserver | undefined;
  let raf = 0;
  let disposed = false;
  let angle = 0;
  let lastWidth = 0;
  let lastHeight = 0;
  let lastRatio = 0;

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 100);
  camera.position.z = 4;

  const ratioFor = (width: number, height: number) => {
    const w = Math.max(1, width);
    const h = Math.max(1, height);
    const dpr = Math.max(1, window.devicePixelRatio || 1);
    return Math.min(dpr, maxDpr, Math.sqrt(maxPixels / (w * h)));
  };

  const stop = () => {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
  };

  const render = () => {
    if (!disposed && renderer) renderer.render(scene, camera);
  };

  const syncMotion = () => {
    stop();
    if (!disposed && !reduced.matches && !document.hidden) {
      let previous = 0;
      const tick = (time: number) => {
        if (disposed || reduced.matches || document.hidden) {
          stop();
          return;
        }
        const delta = previous ? Math.min((time - previous) / 1000, 0.05) : 0;
        previous = time;
        if (mesh) mesh.rotation.y += delta * 0.25;
        render();
        raf = requestAnimationFrame(tick);
      };
      raf = requestAnimationFrame(tick);
    } else if (!document.hidden) {
      render();
    }
  };

  const resize = () => {
    if (!renderer || disposed) return;
    const width = Math.max(1, container.clientWidth);
    const height = Math.max(1, container.clientHeight);
    const ratio = ratioFor(width, height);
    if (width === lastWidth && height === lastHeight && ratio === lastRatio) return;
    lastWidth = width;
    lastHeight = height;
    lastRatio = ratio;
    renderer.setPixelRatio(ratio);
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    render();
  };

  const rotateBy = (radians: number) => {
    if (!mesh || disposed) return;
    angle += radians;
    mesh.rotation.y = angle;
    render(); // changement instantané, sans tween imposé
  };

  const onWindowResize = () => resize();
  const onVisibility = () => syncMotion();
  const onMotionChange = () => syncMotion();
  let mediaListenerMode: "modern" | "legacy" = "modern";

  const cleanup = () => {
    if (disposed) return;
    disposed = true;
    stop();
    observer?.disconnect();
    window.removeEventListener("resize", onWindowResize);
    document.removeEventListener("visibilitychange", onVisibility);
    if (mediaListenerMode === "modern") reduced.removeEventListener("change", onMotionChange);
    else reduced.removeListener(onMotionChange);
    geometry?.dispose();
    material?.dispose();
    renderer?.dispose();
  };

  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    geometry = new THREE.IcosahedronGeometry(1, 2);
    material = new THREE.MeshStandardMaterial({
      color: 0x73d9ff, metalness: 0.55, roughness: 0.3,
    });
    mesh = new THREE.Mesh(geometry, material);
    scene.add(mesh);
    scene.add(new THREE.HemisphereLight(0xffffff, 0x26334d, 1.8));
    const light = new THREE.DirectionalLight(0xffffff, 2);
    light.position.set(2, 3, 4);
    scene.add(light);

    if ("ResizeObserver" in window) {
      observer = new ResizeObserver(resize);
      observer.observe(container);
    }
    window.addEventListener("resize", onWindowResize);
    document.addEventListener("visibilitychange", onVisibility);
    if (typeof reduced.addEventListener === "function") {
      reduced.addEventListener("change", onMotionChange);
    } else {
      mediaListenerMode = "legacy";
      reduced.addListener(onMotionChange);
    }

    resize();
    syncMotion();
    fallback.hidden = true;

    return {
      rotateLeft: () => rotateBy(-Math.PI / 12),
      rotateRight: () => rotateBy(Math.PI / 12),
      reset: () => {
        angle = 0;
        if (mesh) mesh.rotation.y = 0;
        render();
      },
      dispose: cleanup,
    };
  } catch {
    // Rollback: remove any observer/listener and release partially created GPU resources.
    cleanup();
    canvas.hidden = true;
    fallback.hidden = false;
    return null;
  }
}
```
Note d'intégration : brancher les retours `rotateLeft`, `rotateRight` et `reset` à de vrais éléments `<button type="button">` ayant des noms accessibles. Le code prévoit un fallback window.resize si ResizeObserver est absent et un fallback MediaQueryList.addListener pour d'anciens navigateurs. Le nettoyage est idempotent et couvre aussi une initialisation partielle. Une scène de production doit définir sa stratégie de perte/restauration de contexte WebGL et de nettoyage des textures partagées.

#### Livrable HTML/CSS d'accessibilité
```html
<section aria-labelledby="hero-title">
  <div class="hero-copy">
    <h1 id="hero-title">Découvrir le produit</h1>
    <p>Objet sphérique métallique aux reflets cyan, présenté dans une scène 3D.</p>
    <div class="scene-controls">
      <button type="button" id="rotate-left" aria-label="Tourner l'objet vers la gauche">Gauche</button>
      <button type="button" id="rotate-right" aria-label="Tourner l'objet vers la droite">Droite</button>
      <button type="button" id="reset">Réinitialiser</button>
    </div>
    <p class="sr-only" aria-live="polite" id="scene-status"></p>
  </div>
  <div class="scene-stage">
    <canvas id="hero-canvas" aria-hidden="true"></canvas>
    <div id="scene-fallback" hidden>
      <p>La vue 3D n'est pas disponible. La description et les actions du produit restent accessibles.</p>
    </div>
  </div>
</section>
```
```css
.scene-stage { min-width: 0; min-height: 16rem; height: clamp(16rem, 48vw, 32rem); }
#hero-canvas { display: block; width: 100%; height: 100%; }
.scene-controls { display: flex; flex-wrap: wrap; gap: .75rem; }
.scene-controls button { min-width: 44px; min-height: 44px; }
.scene-controls button:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }
.scene-stage { touch-action: pan-y pinch-zoom; }
@media (max-width: 44rem) {
  .hero-layout { display: grid; grid-template-columns: 1fr; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
  }
}
```
Les cibles 44×44 dépassent le minimum WCAG 2.2 AA de 24×24 et correspondent au repère AAA de 44×44, sous réserve des exceptions prévues par la norme. L'accessibilité ne se réduit pas à la taille : ordre de focus, contraste, nom accessible, visibilité et fonctionnement clavier restent à auditer.

#### Tests exécutés dans le navigateur
Harness DOM statique avec logique de resize et renderer simulé ; viewport initial desktop 1 936? Le conteneur mesuré faisait 936×360, ratio 1 ; changement viewport à 390×844, conteneur mesuré 358×360. Résultats :
- **PASS** : breakpoint CSS desktop en deux colonnes ; mobile en une colonne.
- **PASS** : ResizeObserver a actualisé largeur/hauteur et ratio caméra simulé ; canvas drawing buffer redimensionné dans le mock.
- **PASS** : politique DPR sur 390×844, 820×1180 et 1920×1080 ; limite 1,5 et budget 4 MP respectés.
- **PASS** : les trois boutons mesurent au moins 44×44 CSS px.
- **PASS** : canvas décoratif exposé avec aria-hidden=true ; description indépendante dans le DOM.
- **PASS** : prefers-reduced-motion simulé à reduce ; boucle requestAnimationFrame annulée (rafActive=false).
- **PASS** : commande « tourner à droite » activée avec focus clavier puis touche Enter ; le statut accessible a été mis à jour.
- **PASS** : fallback affiché et canvas masqué lorsque l'échec WebGL a été simulé.
- **PASS** : dispose a été invoqué pour annuler l'animation et déconnecter les observateurs/listeners.
- Ces tests valident la politique et le DOM dans le navigateur d'essai. Le renderer était simulé : aucun rendu Three.js, aucune interaction tactile physique, aucun lecteur d'écran et aucun test axe-core n'ont été exécutés dans cette séance. Les mesures ne constituent pas une certification WCAG.

#### Évaluation
**Non notée.** Les objectifs de conception et le banc DOM ont été réalisés ; l'absence de test avec un vrai renderer Three.js dans cette séance, un appareil tactile, un lecteur d'écran et un audit WCAG automatisé interdit une note de maîtrise.

#### Lacunes restantes
- Vérifier le pattern avec Three.js r188 réel dans le même DOM, y compris changement de taille et reduced motion.
- Tester clavier et focus avec Playwright, axe-core et lecteur d'écran.
- Tester zoom 200–400 %, orientation, contraste, haut contraste, tailles de police et viewport très étroit.
- Tester tactile réel et le comportement de scroll ; ne pas confondre simulation de pointer avec un appareil physique.
- Tester perte/restauration de contexte WebGL et nettoyage sans fuite.
- Mesurer DPR/budget sur appareils bas et haut de gamme ; les caps présentés sont des paramètres de départ.

#### Amélioration de méthode
Bottleneck : le premier test harness n'a pas exécuté les scripts injectés par setContent dans le contexte de navigateur Firecrawl ; les premiers tests ont expiré. Changement appliqué : conserver le HTML statique, puis injecter le contrôleur de test via page.evaluate. Résultat : le banc DOM a pu exécuter les scénarios et produire des assertions vérifiables. Classement : **amélioration de méthode réussie pour ce harness**, sans conclusion sur l'application de production.

#### Prochaine étape
Approfondir l'audit WCAG : navigation clavier complète, focus visible, contraste, lecteurs d'écran, zoom 200–400 %, orientation, puis axe-core/Playwright. Après cela, tester le pattern avec un vrai renderer Three.js r188 sur plusieurs viewports et scénarios de perte/restauration WebGL. Revue espacée : 2027-01-02.


### Séance 29 — Audit d'accessibilité avancé : WCAG 2.2, axe-core et Playwright (2027-01-01)

**Statut :** étude documentaire, grille d'audit et suite de tests Playwright rédigée ; calculs de contraste effectués par script. Aucun site applicatif réel n'a été scanné dans cette séance. Pas de note attribuée.

#### Objectifs observables
- Mapper les risques spécifiques d'un site immersif vers des critères WCAG 2.2.
- Distinguer tests automatisés, vérifications manuelles et tests avec technologies d'assistance.
- Construire un test Playwright + axe-core réutilisable.
- Vérifier mathématiquement des rapports de contraste de couleurs d'interface.
- Définir des critères de sortie sans prétendre à une conformité complète sur la seule base d'un scan.

#### Recherche et sources
- W3C, WCAG 2.2 Recommendation, version publiée le 12 décembre 2024 : https://www.w3.org/TR/wcag/ — recommandation de référence, applicable à tous types d'appareils ; WCAG 2.2 ajoute notamment focus non masqué, dragging movements et target size.
- Playwright, Accessibility testing : https://playwright.dev/docs/accessibility-testing — intégration de `@axe-core/playwright`, scans des états visibles et avertissement explicite que les tests automatisés ne couvrent pas tous les problèmes.
- Deque, axe-core repository : https://github.com/dequelabs/axe-core — règles WCAG 2.0/2.1/2.2 et bonnes pratiques ; le projet rapporte que l'automatisation trouve en moyenne 57 % des problèmes WCAG, ce qui n'est pas une garantie de couverture pour une page donnée.
- W3C WAI, WAI-ARIA Overview : https://www.w3.org/WAI/standards-guidelines/aria/ — rôles, états, propriétés et régions dynamiques ; ARIA complète les sémantiques HTML mais ne remplace pas les interactions clavier natives.
- WCAG 2.2 critères pertinents : 1.4.3 contraste minimum ; 1.4.10 reflow ; 1.4.11 contraste non textuel ; 2.1.1 clavier ; 2.1.2 absence de piège clavier ; 2.2.2 pause/arrêt/masquage ; 2.3.3 animations déclenchées par interaction (AAA) ; 2.4.3 ordre du focus ; 2.4.7 focus visible (2.1) ; 2.4.11 focus non masqué minimum (AA) ; 2.5.7 mouvements de glissement (AA) ; 2.5.8 taille des cibles (AA).

#### Modèle mental : trois niveaux de preuve
1. **Automatisable :** noms accessibles manquants, attributs invalides, certaines erreurs de contraste, ID dupliqués, structure et certaines règles ARIA.
2. **Manuel :** ordre de tabulation, focus masqué par un canvas ou une barre fixe, sens des libellés, comportement à 400 %, absence de dépendance à la couleur, alternatives au drag, animation et contenus qui apparaissent au survol.
3. **Avec technologies d'assistance / personnes :** compréhension du parcours avec lecteur d'écran, annonces des changements, usage réel avec clavier/switch/voix, expérience cognitive et motrice.

Un rapport axe sans violation ne signifie donc pas conformité WCAG. Les régions cachées et états interactifs doivent être révélés avant leur scan ; Playwright documente explicitement ce point.

#### Cas pratique — scène 3D immersive
Page hypothétique : titre et description HTML, canvas décoratif, boutons « Tourner à gauche », « Tourner à droite », « Réinitialiser », informations produit et fallback.

Risques identifiés et mesures :
- Canvas seul porteur d'information → description et données essentielles en HTML.
- Interaction uniquement par drag → boutons natifs équivalents ; respecter WCAG 2.5.7.
- Contrôles rendus dans le canvas → déplacer les actions dans le DOM ; ordre de focus logique.
- Focus recouvert par une navigation sticky → tester WCAG 2.4.11 et assurer le scroll du focus dans la zone visible.
- Texte cyan/violet sur fond sombre → mesurer le contraste de chaque paire réelle ; ne pas se fier à l'éclat visuel ou au glow.
- Scène animée en continu → respecter prefers-reduced-motion ; proposer pause si mouvement auto prolongé et non essentiel selon le contexte WCAG 2.2.2.
- Layout bloqué par une largeur minimale → tester reflow à 320 CSS px et zoom 400 %, sans perte de contenu/fonction.
- WebGL indisponible → garder contenu, description et actions fonctionnels avec fallback.

#### Calculs de contraste réalisés
Formule WCAG : convertir chaque canal sRGB en lumière linéaire ; luminance relative (L=0.2126R+0.7152G+0.0722B) ; rapport ((L_{clair}+0.05)/(L_{sombre}+0.05)).

Fond de test : `#0B1020`.
- Cyan `#00E5FF` sur fond : **12,31:1** — dépasse le seuil AA 4,5:1 pour le texte normal.
- Violet `#A855F7` sur fond : **4,78:1** — passe le seuil 4,5:1 avec une marge réduite ; à revalider sur chaque état/alpha réel.
- Violet clair `#C084FC` sur fond : **7,17:1** — marge plus confortable.
- Gris `#64748B` sur fond : **3,98:1** — échoue pour texte normal AA (4,5:1), même s'il peut dépasser 3:1 pour grand texte selon taille/gras.
- Gris foncé `#475569` sur fond : **2,50:1** — échoue pour texte normal et grand texte AA.
Ces résultats sont des calculs de paires de couleurs opaques, non une mesure de captures d'écran avec transparence, gradients, glow, image ou effets de composition.

#### Livrable — test Playwright + axe-core
Code de test proposé pour le capstone, à adapter aux sélecteurs de la page réelle :

```ts
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test.describe("Immersive hero accessibility", () => {
  test("has no automatically detectable WCAG 2.2 A/AA violations", async ({ page }) => {
    await page.setViewportSize({ width: 1280, height: 800 });
    await page.goto("/");
    const results = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
      .analyze();
    expect(results.violations).toEqual([]);
  });

  test("reflows at a narrow viewport without horizontal page overflow", async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 800 });
    await page.goto("/");
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > document.documentElement.clientWidth
    );
    expect(overflow).toBe(false);
  });

  test("essential scene controls are reachable and operable by keyboard", async ({ page }) => {
    await page.goto("/");
    const left = page.getByRole("button", { name: /tourner.*gauche/i });
    const right = page.getByRole("button", { name: /tourner.*droite/i });
    const reset = page.getByRole("button", { name: /réinitialiser/i });

    await expect(left).toBeVisible();
    await expect(right).toBeVisible();
    await expect(reset).toBeVisible();
    await left.focus();
    await expect(left).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(page.getByRole("status")).toContainText(/gauche|rotation/i);
  });

  test("reduced-motion preference is applied", async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto("/");
    await expect(page.locator("[data-motion-state]"))
      .toHaveAttribute("data-motion-state", "reduced");
  });
});
```

Le dernier test exige un contrat explicite côté application : l'attribut `data-motion-state` est un marqueur de test à implémenter, pas une API native du navigateur. Les tests de clavier doivent aussi parcourir tout le document avec Tab/Shift+Tab pour détecter un ordre illogique ou un piège ; le focus direct sur un bouton n'est qu'une assertion élémentaire.

#### Résultat de l'exercice et limites
- Grille de risques produite pour le canvas 3D, les contrôles, les animations, le fallback, les contrastes et le responsive.
- Quatre rapports de contraste calculés ; deux paires de couleurs échouent aux seuils AA du texte normal/grand texte.
- Suite Playwright + axe-core rédigée et alignée sur la documentation Playwright.
- **Non exécutée** : aucun dépôt applicatif ou environnement Playwright installé n'a été utilisé pour lancer ce test ; aucun scan axe réel n'a été effectué.
- Aucun lecteur d'écran (NVDA, VoiceOver, TalkBack) utilisé ; aucun test de zoom navigateur réel, switch access, voix, tactile physique ou revue inclusive.
- Pas de note : la production de la méthode et du test est démontrée, mais l'exécution et la validation terrain manquent.

#### Corrections conceptuelles retenues
- ARIA n'est pas une rustine qui rend automatiquement un canvas accessible ; privilégier les éléments HTML natifs et leur comportement intégré.
- Un scan axe ne teste que l'état courant du DOM : ouvrir les menus, dialogues et états conditionnels avant de les analyser.
- Un contraste calculé pour des hex opaques ne valide pas un texte sur une scène 3D animée ou une surface transparente.
- 44×44 CSS px est un objectif de confort souvent utile ; le critère WCAG 2.2 AA 2.5.8 est 24×24 CSS px avec exceptions et conditions, pas 44×44 obligatoire dans tous les cas.
- Une page sans erreur axe peut toujours avoir un ordre de focus incohérent, des annonces vocales incompréhensibles ou des gestes impossibles.

#### Amélioration de méthode
Bottleneck : les audits précédents vérifiaient les comportements DOM simulés mais ne séparaient pas assez les niveaux de preuve automatisé, manuel et assisté. Changement : associer chaque exigence à une méthode de vérification et un niveau de preuve ; critère de succès : aucun statut « accessible » ou « conforme » n'est déduit d'un simple test DOM ou axe. Résultat : méthode clarifiée et test réutilisable ; validation d'application réelle encore à effectuer. Expérience classée **prometteuse mais non validée sur une page cible**.

#### Prochaine étape
Exécuter une version du test sur une page réelle (quand le capstone sera autorisé), réaliser une revue complète Tab/Shift+Tab, focus et reflow, puis intégrer un vrai renderer Three.js r188 dans le banc responsive. Faire ensuite un test manuel avec lecteur d'écran et vérifier perte/restauration WebGL. Revue espacée : 2027-01-02.


### Séance 30 — Intégration responsive avec Three.js r188 (2027-01-01)

**Statut :** architecture d'intégration et contrôleur TypeScript produits ; validation réelle de cette intégration non effectuée. Tentative de navigateur distant bloquée : le runner Node ne possède pas le module `playwright`, puis l'agent de navigateur n'a pas réussi à exécuter la tâche. Aucune note attribuée.

#### Objectifs
- Relier un conteneur CSS responsive à un vrai WebGLRenderer.
- Maintenir l'aspect caméra selon les dimensions du conteneur.
- Borner le DPR et le budget de pixels.
- Synchroniser animation, reduced motion et visibilité de l'onglet.
- Fournir des commandes DOM clavier/tactiles et un fallback.
- Gérer perte/restauration de contexte et nettoyage des ressources.

#### Sources consultées
- Three.js Manual, Responsive Design : https://threejs.org/manual/pages/responsive.html — dimensions CSS, dessin interne, redimensionnement conditionnel, limitation du drawing buffer et coût d'un DPR trop élevé.
- Three.js WebGLRenderer docs : https://threejs.org/docs/pages/WebGLRenderer.html — WebGL2, setPixelRatio(), setSize(width,height,updateStyle), setAnimationLoop(), dispose().
- MDN, prefers-reduced-motion : https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion — préférence système pour réduire ou remplacer les mouvements non essentiels.
- MDN, matchMedia : https://developer.mozilla.org/en-US/docs/Web/API/Window/matchMedia — lecture de la préférence et événement change.
- MDN, webglcontextlost : https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event — événement de perte et preventDefault() pour permettre une tentative de restauration.
- Khronos WebGL Wiki, Handling Context Lost : https://wikis.khronos.org/webgl/HandlingContextLost — ressources GPU invalidées et nécessité de restaurer l'état et les ressources.
- MDN, WEBGL_lose_context : https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context/loseContext — extension de test de perte/restauration synthétique.

#### Architecture et règles
1. CSS détermine la taille du conteneur ; ResizeObserver mesure ce conteneur plutôt que de déduire sa hauteur du viewport.
2. Le ratio caméra est widthCSS / heightCSS. setSize(width,height,false) conserve la taille CSS contrôlée par CSS.
3. DPR choisi = min(devicePixelRatio, 1.5, sqrt(maxPixels/(width×height))). 1.5 et 4 MP sont des limites de départ expérimentales, non des seuils universels.
4. Ne redimensionner que si largeur, hauteur ou DPR changent.
5. setAnimationLoop() est démarré seulement si mouvement autorisé et document visible ; sinon boucle arrêtée et rendu statique.
6. Les commandes restent des boutons HTML natifs, hors canvas ; le canvas décoratif peut être aria-hidden si toutes les informations et actions sont disponibles ailleurs.
7. Lors de webglcontextlost : preventDefault, suspendre l'animation, informer l'utilisateur et conserver les objets côté JavaScript.
8. Lors de webglcontextrestored : laisser Three.js reconstruire son état interne, recalculer les dimensions et relancer le rendu. Ne pas recréer systématiquement les objets sans avoir démontré que c'est nécessaire.
9. Dispose doit être idempotent : arrêter setAnimationLoop, déconnecter ResizeObserver, retirer les listeners, disposer les ressources détenues par le composant puis renderer.dispose(). Les textures partagées doivent avoir un propriétaire explicite et ne pas être libérées prématurément.

#### Livrable produit
Un contrôleur `mountHero({container, canvas, fallback, status})` en TypeScript a été rédigé dans la séance. Il construit une scène IcosahedronGeometry + MeshStandardMaterial + HemisphereLight + DirectionalLight, crée WebGLRenderer sur un canvas fourni, observe le conteneur, calcule un DPR plafonné, met à jour le drawing buffer et l'aspect caméra, synchronise setAnimationLoop avec reduced motion et document.hidden, expose rotate/reset/dispose, et gère le fallback et les événements de contexte.

Extrait de politique DPR :
```ts
const dpr = Math.min(
  Math.max(1, window.devicePixelRatio || 1),
  1.5,
  Math.sqrt(4_000_000 / (width * height))
);
renderer.setPixelRatio(dpr);
renderer.setSize(width, height, false);
camera.aspect = width / height;
camera.updateProjectionMatrix();
```

#### Validation réellement obtenue
- Sources officielles consultées et API confirmée dans la documentation Three.js.
- Contrôleur et séquences d'événements relus pour cohérence logique.
- Tentative d'exécution navigateur : premier essai échoué sur erreur de syntaxe du script d'orchestration ; second essai échoué car le module Node `playwright` n'était pas installé ; tentative via agent navigateur échouée avant exécution.
- **Aucun** rendu WebGL réel de ce contrôleur, test mobile, test clavier automatisé, test axe-core, test de perte/restauration ou compilation TypeScript de cette version n'a été réalisé pendant cette séance.
- Les validations Three.js r188 précédentes du carnet portent sur d'autres scènes et ne sont pas des preuves de ce contrôleur.

#### Points de vigilance
- Vérifier l'ordre des listeners internes Three.js et du listener applicatif lors de la restauration.
- Tester la disponibilité de matchMedia.addEventListener sur les navigateurs cibles et prévoir un fallback si nécessaire.
- Vérifier qu'un contexte perdu n'entraîne pas de rendu répété ou d'état de fallback incohérent.
- Vérifier une taille de conteneur nulle puis non nulle et un changement de DPR avec zoom/changement d'écran.
- Ajouter et tester un fallback window.resize si ResizeObserver n'existe pas.
- Vérifier que la boucle d'animation n'est jamais dupliquée et que dispose() est idempotent.

#### Évaluation
**Non notée.** Le livrable d'architecture est écrit, mais aucun test d'exécution ou de compilation propre à ce contrôleur n'a été obtenu. Aucun examinateur indépendant.

#### Amélioration de méthode
Bottleneck : dépendance de l'environnement distant au module Playwright non installé, découverte trop tard dans le protocole. Changement proposé : avant toute validation, effectuer un test de capacité minimal du runner (module Playwright, navigateur, réseau CDN). Critère : le test de capacité doit réussir avant de lancer un scénario plus long. Statut : **proposé, non encore testé**.

#### Prochaine étape
Rétablir un runner navigateur fonctionnel ou utiliser un environnement navigateur réellement disponible ; exécuter le contrôleur sur Three.js r188 avec les scénarios desktop/mobile, reduced motion, commandes clavier, context loss/restore et cleanup. Ensuite lancer axe-core et compléter les tests manuels. Revue espacée : 2027-01-02.


### Séance 31 — Audit clavier et accessibilité des interactions immersives (2027-01-01)

**Statut :** étude documentaire, audit de conception et protocole de tests Playwright produits. Aucun site applicatif réel n'a été audité ; les tests ne sont pas exécutés. Pas de note attribuée.

#### Objectifs observables
- Définir une navigation clavier complète pour une interface immersive.
- Prévenir les pièges de focus, les contrôles invisibles et les contenus masqués.
- Fournir une alternative sans glisser-déposer à chaque interaction 3D non essentielle.
- Définir des critères de reflow et de focus visibles alignés sur WCAG 2.2.
- Séparer les preuves automatisées des vérifications manuelles et assistées.

#### Sources consultées
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2 : https://www.w3.org/TR/WCAG22/ — recommandation normative ; critères clavier 2.1.1/2.1.2, focus visible 2.4.7, focus non masqué minimum 2.4.11, dragging movements 2.5.7, target size minimum 2.5.8, reflow 1.4.10 et contenu au survol/focus 1.4.13.
- W3C WAI, Understanding Focus Visible : https://www.w3.org/WAI/WCAG22/Understanding/focus-visible — l'indicateur doit être visible pour un mode clavier et ne pas disparaître par temporisation.
- W3C WAI, Understanding Reflow : https://www.w3.org/WAI/WCAG22/Understanding/reflow.html — vérifier le reflow et les éléments sticky qui peuvent masquer le focus.
- Playwright, Accessibility testing : https://playwright.dev/docs/accessibility-testing — axe-core détecte des problèmes courants, mais les tests manuels et les tests inclusifs restent nécessaires.

#### Modèle d'interaction retenu
- Le contenu essentiel (titres, descriptions, détails, liens, navigation) reste dans le DOM HTML ; le canvas 3D n'est jamais l'unique source d'information.
- Un canvas purement décoratif reçoit `aria-hidden="true"` et n'entre pas dans l'ordre de tabulation.
- Toute fonction de la scène possède une commande HTML native : boutons « Rotation gauche », « Rotation droite », « Réinitialiser », ou une commande équivalente non basée sur le drag.
- Ne pas rendre un `div` cliquable avec `tabIndex=0` si un vrai `button` ou `a` convient.
- L'ordre de tabulation suit l'ordre logique du document ; aucun piège clavier. Les dialogues modaux, s'ils existent, nécessitent une gestion de focus dédiée et un retour du focus au déclencheur.
- Le focus doit rester visible et être dégagé des en-têtes/pieds fixes ; utiliser un scroll-margin adapté et tester les vrais états sticky.
- Les tooltips ou panneaux qui apparaissent au survol doivent également être déclenchables au focus, persistants quand le pointeur passe dessus, et dismissibles lorsque WCAG 1.4.13 s'applique.
- Les contrôles de scène ne doivent pas capturer les touches globales de navigation ; Escape doit pouvoir fermer un panneau ou dialogue selon son contrat.
- Pour les préférences reduced motion, ne pas rendre la fonction dépendante de l'animation : conserver les commandes et le rendu statique informatif.

#### Extrait de structure et styles
```html
<a class="skip-link" href="#main">Aller au contenu principal</a>
<main id="main">
  <section aria-labelledby="hero-title">
    <h1 id="hero-title">Explorer le produit</h1>
    <p id="scene-description">Objet en trois dimensions, représenté au centre.</p>
    <div class="scene" aria-describedby="scene-description">
      <canvas aria-hidden="true"></canvas>
      <p class="scene-fallback">La visualisation 3D est indisponible ; les informations du produit restent accessibles ci-dessous.</p>
    </div>
    <div class="scene-controls" aria-label="Commandes de visualisation">
      <button type="button">Tourner à gauche</button>
      <button type="button">Tourner à droite</button>
      <button type="button">Réinitialiser la vue</button>
    </div>
    <p role="status" aria-live="polite" aria-atomic="true" class="sr-only"></p>
  </section>
</main>
```

```css
.skip-link {
  position: absolute;
  inset-block-start: 0;
  inset-inline-start: 0;
  transform: translateY(-150%);
}
.skip-link:focus {
  transform: translateY(0);
  z-index: 1000;
}
:where(a, button, input, select, textarea, [tabindex]):focus-visible {
  outline: 3px solid #00e5ff;
  outline-offset: 3px;
}
:where(main, section, button, a) {
  scroll-margin-block: 6rem;
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

Cet extrait est un patron de départ, pas une preuve de conformité. Les couleurs doivent être testées sur les fonds réels, y compris overlays et états focus ; les règles globales reduced-motion doivent être adaptées pour ne pas casser des animations fonctionnelles ou des composants tiers.

#### Plan de test automatisable proposé
1. Scanner les états de page visibles avec axe-core et WCAG 2.2 A/AA.
2. Parcourir tout le document avec Tab et Shift+Tab ; vérifier l'ordre, la visibilité et l'absence de piège.
3. Activer chaque commande de scène par Enter et Space ; vérifier le résultat fonctionnel, pas seulement le focus.
4. Vérifier le lien d'évitement et les liens de navigation.
5. Tester 320 CSS px et 400 % de zoom dans un navigateur réel ; rechercher débordement horizontal et contenu masqué.
6. Émuler reduced motion ; vérifier que la scène reste compréhensible et les contrôles actifs.
7. Ouvrir les menus/dialogues et états conditionnels avant le scan axe ; scanner chaque état séparément.

Exemple Playwright à adapter au produit :
```ts
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("axe: WCAG 2.2 A/AA on the visible page", async ({ page }) => {
  await page.goto("/");
  const report = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(report.violations).toEqual([]);
});

test("keyboard can operate every scene command", async ({ page }) => {
  await page.goto("/");
  const left = page.getByRole("button", { name: "Tourner à gauche" });
  await left.focus();
  await expect(left).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("status")).toContainText(/gauche/i);
});

test("skip link moves focus to main content", async ({ page }) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  const skip = page.getByRole("link", { name: /aller au contenu principal/i });
  await expect(skip).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.locator("#main")).toBeFocused();
});

test("reduced motion leaves scene controls usable", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  await expect(page.getByRole("button", { name: "Réinitialiser la vue" })).toBeEnabled();
});
```

Remarque : l'exemple de skip-link suppose que le conteneur main est focusable ou que le navigateur déplace le focus selon la structure et le comportement natif. En pratique, vérifier le comportement réel ; si nécessaire, ajouter `tabindex="-1"` à la cible et tester le retour au parcours clavier. Un test ciblant un seul bouton ne remplace pas un parcours Tab/Shift+Tab complet.

#### Audit de conception réalisé par l'apprenant
| Risque | Décision de conception | Preuve à exiger |
|---|---|---|
| Canvas est l'unique interface | Contenu HTML équivalent ; canvas décoratif | Test sans WebGL + lecteur d'écran |
| Rotation uniquement au drag | Boutons de rotation et reset | Clavier + pointeur simple |
| Focus caché par header sticky | Scroll margin et zones libres | Parcours complet avec header réel |
| Tooltip hover seulement | Focus, persistance, dismiss | Test clavier et pointeur |
| Navigation 3D capture les flèches | Contrôles locaux explicites | Vérifier que scroll et navigation restent possibles |
| Motion obligatoire | Scène statique et commandes conservées | prefers-reduced-motion |
| Viewport étroit | Layout fluide, pas de largeur minimale rigide | 320 CSS px et zoom 400 % |

#### Résultat et limites
- Grille de conception et de preuves créée pour les interactions clavier, focus, alternatives au drag, tooltips, reduced motion et reflow.
- Patron HTML/CSS et quatre tests Playwright proposés.
- Les sources officielles confirment les critères AA et les limites des scans automatisés.
- **Non exécuté :** aucun projet applicatif n'a été testé ; axe-core et Playwright n'ont pas été lancés ; aucune navigation réelle clavier, aucun zoom navigateur, aucun lecteur d'écran, aucun switch ou appareil tactile n'a été utilisé.
- Le navigateur connecté de l'utilisateur n'était pas accessible dans ce contexte ; l'environnement de navigateur distant Playwright précédemment indisponible n'a pas été considéré comme un test réussi.
- Pas de note attribuée. Le livrable est une spécification et un protocole, pas une validation d'accessibilité.

#### Corrections conceptuelles
- WCAG 2.2 AA 2.5.8 vise 24×24 CSS px avec exceptions ; 44×44 est une cible de confort, pas le minimum normatif général.
- Focus visible (2.4.7 AA) et focus non masqué minimum (2.4.11 AA) sont deux exigences différentes.
- Un test axe sans violation ne garantit pas une navigation clavier cohérente ni une bonne expérience de lecteur d'écran.
- Un canvas décoratif ne doit pas recevoir un focus artificiel ; les actions sont dans le DOM.
- Un test de reduced motion doit vérifier l'utilisabilité et pas simplement la présence d'un attribut de test.

#### Amélioration de méthode
Bottleneck : la suite de tests proposée précédemment vérifiait le focus direct sur un bouton mais ne démontrait pas un parcours clavier complet. Changement : transformer l'audit en parcours séquentiel de l'ordre de tabulation, puis séparer les assertions automatisables des vérifications manuelles. Critère de succès futur : chaque élément interactif visible doit être atteignable, identifiable, activable et non masqué au fil du parcours complet ; les états conditionnels doivent être testés séparément. Statut : **méthode améliorée sur le papier, expérience non exécutée**.

#### Prochaine étape
Rétablir un runner de navigateur fiable, puis intégrer le contrôleur responsive à une vraie page Three.js r188 et exécuter des tests reproductibles sur desktop et mobile simulé : resize, DPR, reduced motion, clavier, contexte WebGL perdu/restauré, cleanup. Ensuite axe-core, zoom/reflow et revue assistive-tech. Revue espacée : 2027-01-02.


### Séance 32 — SEO technique et découvrabilité des sites immersifs (2027-01-01)

**Statut :** recherche documentaire, architecture SEO et livrables techniques de référence réalisés. Aucun site cible déployé ni Search Console inspecté. Pas de note attribuée.

#### Objectifs
- Concevoir une architecture d'URLs indexables pour un catalogue de compétences.
- Distinguer rendu serveur, génération statique et rendu client pour les pages publiques.
- Définir métadonnées, canonical, robots, sitemap et données structurées.
- Éviter que la 3D et le JavaScript bloquent la découverte du contenu.
- Relier SEO technique, Core Web Vitals et stratégie de chargement des assets.

#### Sources
- Google Search Central, JavaScript SEO Basics : https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics — pipeline crawl/render/index, URLs, liens HTML, canonical, HTTP status, cache fingerprinting et structured data.
- Google Search Central, Core Web Vitals : https://developers.google.com/search/docs/appearance/core-web-vitals — seuils « good » au 75e percentile : LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1.
- Google Search Central, Build and Submit a Sitemap : https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap — URLs absolues, canonical URLs, taille et limite de 50 000 URLs / 50 MB non compressés, sitemap comme indication et non garantie d'indexation.
- Google Search Central, Structured Data with JavaScript : https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript — JSON-LD généré en JavaScript et exigences de test.
- MDN, Lazy loading : https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading — différer les ressources non critiques hors écran.
- OWASP, JavaScript and TypeScript Security : https://cheatsheetseries.owasp.org/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.html — sécurité des sinks DOM, exécution dynamique et dépendances.

#### Architecture SEO proposée pour Open Agent Skills
- `/` : présentation de la bibliothèque, proposition de valeur et accès au catalogue.
- `/skills/` : catalogue global avec filtres progressifs et liens HTML vers chaque fiche.
- `/skills/{slug}/` : page stable par skill, avec titre, résumé, cas d'usage, prérequis, compatibilité, instructions et lien vers la source GitHub.
- `/categories/{slug}/` : pages de catégories uniquement si elles apportent un contenu éditorial distinct ; éviter des pages quasi identiques générées pour chaque filtre.
- `/guides/{slug}/` : guides d'utilisation et de contribution.
- Les états de filtre et de recherche peuvent utiliser des query params ; ne pas créer des milliers d'URLs indexables de filtres redondants. Canonicaliser vers la page de catalogue ou vers une landing page éditoriale réellement distincte.
- Préférer des liens `<a href="/skills/...">` réels aux liens pilotés uniquement par des événements JS ou des fragments `#/...`.
- Utiliser des statuts HTTP cohérents : 200 pour une fiche existante, 404 réelle pour une fiche inexistante, redirection 301/308 si une URL est durablement déplacée.
- SSR/SSG pour le contenu public. Hydratation JS pour filtres et interactions ; scène Three.js progressive et non bloquante.
- Le canvas ne doit jamais contenir seul le nom, la description ou le contenu du skill.

#### Exemple de métadonnées d'une fiche
```html
<title>Learning Academy — Skill | Open Agent Skills</title>
<meta name="description"
  content="Une compétence structurée pour organiser l'apprentissage, les exercices et les évaluations d'un agent IA.">
<link rel="canonical"
  href="https://example.org/skills/learning-academy/">
<meta property="og:type" content="article">
<meta property="og:title" content="Learning Academy — Open Agent Skills">
<meta property="og:description"
  content="Organiser l'apprentissage structuré d'un agent IA.">
<meta property="og:url"
  content="https://example.org/skills/learning-academy/">
<meta name="twitter:card" content="summary_large_image">
```
Domaine `example.org` illustratif : aucun domaine de production n'est encore choisi. Chaque fiche doit avoir un titre et une description réellement uniques, descriptifs et conformes à son contenu.

#### Exemple de données structurées JSON-LD
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareSourceCode",
  "name": "Learning Academy",
  "description": "Skill pour organiser l'apprentissage structuré d'un agent IA.",
  "codeRepository": "https://github.com/offstep/open-assistant-skills",
  "programmingLanguage": "Markdown"
}
</script>
```
Exemple indicatif à vérifier avec Schema.org et le test de résultats enrichis ; une donnée structurée n'assure ni rich result ni meilleur classement. Ne pas déclarer des évaluations, auteurs, notes ou fonctionnalités qui ne sont pas vérifiables sur la page.

#### Sitemap et robots
- Générer `sitemap.xml` depuis les routes canoniques réellement publiées ; exclure pages privées, brouillons, pages de recherche interne et URLs de filtres non destinées à l'index.
- Inclure des URLs absolues et des dates `lastmod` uniquement quand le contenu principal change réellement.
- Déclarer le sitemap dans `robots.txt` et l'envoyer dans Search Console après vérification de propriété.
- `robots.txt` contrôle l'exploration, pas la désindexation à lui seul ; utiliser `noindex` pour les pages qui ne doivent pas figurer dans les résultats, tout en permettant au crawler de lire cette directive.
- La soumission du sitemap est un signal de découverte, pas une promesse d'exploration ou d'indexation.

#### Performance et expérience de page
Seuils Core Web Vitals « good » :
- LCP ≤ 2,5 secondes.
- INP ≤ 200 ms.
- CLS ≤ 0,1.
Les mesures doivent être suivies au 75e percentile des visites réelles ; les tests synthétiques aident à diagnostiquer mais ne remplacent pas les données terrain.

Décisions pour un site 3D :
- Le contenu textuel et la navigation s'affichent avant le chargement du moteur 3D.
- Précharger seulement l'image/ressource réellement critique pour le LCP ; ne pas appliquer `loading="lazy"` à l'image principale visible immédiatement.
- Charger les modèles GLB, textures KTX2 et décodeurs après le rendu initial, selon visibilité ou interaction ; prévoir un poster et un état de chargement.
- Réserver les dimensions des médias pour éviter le CLS.
- Charger les scripts non critiques en différé, fractionner les routes et limiter le JS du thread principal.
- Le rendu 3D ne doit pas bloquer les interactions HTML ; profiler INP et longues tâches.
- Utiliser les métriques terrain Search Console/CrUX quand un trafic suffisant existe ; ne pas confondre le score Lighthouse d'un run avec la performance de tous les visiteurs.

#### Exercice d'architecture réalisé
Cas simulé : 800 fiches de skills, 12 catégories, recherche, filtres, 3D décorative sur la page d'accueil.
- Pages indexables : accueil, catalogue, 12 pages catégorie si leur contenu est distinct, 800 fiches, guides publics.
- Filtres combinatoires : état applicatif avec URL partageable ; canonical sur la page parente par défaut, indexation ciblée seulement pour quelques landing pages éditoriales avec demande démontrable.
- Données de chaque skill : nom, slug, résumé, catégorie, contenu README normalisé, tags, date de mise à jour, URL source, licence si vérifiée.
- Build : générer statiquement les pages de fiches depuis le dépôt ; déclencher rebuild quand le contenu change ; valider que les liens source restent corrects.
- Fallback : le HTML contient le contenu principal ; si JS/WebGL échoue, les pages restent lisibles et navigables.
- Risques : README du dépôt traité comme contenu non fiable ; échapper le HTML/Markdown et désactiver les scripts/iframes arbitraires dans le rendu ; valider les URLs externes ; ne pas injecter du contenu non assaini via `innerHTML`.

#### Résultat et limites
- Architecture d'URLs, règles d'indexation, métadonnées, JSON-LD, sitemap et budget Core Web Vitals définis pour le futur catalogue.
- Les seuils et mécanismes sont documentés par Google/MDN/OWASP.
- Cas d'architecture simulé ; aucun code de site n'a été déployé, aucun sitemap réel généré, aucune URL inspectée dans Search Console, aucun test rich results exécuté et aucun Core Web Vital mesuré sur un site cible.
- Pas de note attribuée : livrable de conception et étude, sans exécution sur application.

#### Erreurs évitées / points de vigilance
- Google peut rendre JavaScript, mais cela ne signifie pas que tous les crawlers le feront de façon identique.
- Le sitemap n'impose pas l'indexation ; le maillage interne reste indispensable.
- Les fragments `#/` ne remplacent pas une architecture d'URLs propre.
- Ne pas créer une page indexable par combinaison de filtres.
- Les données structurées doivent refléter exactement le contenu visible et ne constituent pas une garantie de visibilité.
- Une animation 3D lourde peut dégrader les Core Web Vitals même si la page paraît visuellement spectaculaire.

#### Amélioration de méthode
Bottleneck : la conception immersive était jusque-là évaluée surtout à partir du rendu et des interactions. Changement : ajouter dès l'architecture un budget de découvrabilité : contenu HTML initial, URL unique, metadata, canonical, sitemap et performance terrain. Critère de succès futur : chaque page publique importante doit être accessible avec JS désactivé, avoir un statut HTTP et canonical corrects, et fournir un contenu principal compréhensible sans WebGL. Statut : **nouveau contrôle de conception défini ; non encore mesuré sur le site final**.

#### Prochaine étape
Étudier sécurité applicative et supply chain d'un site 3D (CSP, XSS, dépendances, uploads, secrets, API, headers), puis établir une checklist de release et une stratégie de déploiement/observabilité avant le capstone. Revue espacée : 2027-01-02.


### Séance 33 — Sécurité applicative, dépendances et assets 3D (2027-01-01)

**Statut :** recherche documentaire, threat model et checklist de contrôles réalisés. Aucun audit de code applicatif ni scan de dépendances exécuté. Pas de note attribuée.

#### Objectifs
- Identifier les surfaces d'attaque spécifiques à un catalogue de skills et à un site 3D.
- Prévenir XSS, injection Markdown/HTML, URL malveillantes et exécution de scripts arbitraires.
- Définir CSP et en-têtes HTTP comme défense en profondeur.
- Sécuriser dépendances, builds et assets 3D.
- Distinguer contrôles frontend, backend, CI et exploitation.

#### Sources
- OWASP, Cross-Site Scripting Prevention Cheat Sheet : https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html — output encoding contextuel, safe sinks, DOMPurify pour HTML réellement nécessaire, Trusted Types et limites de CSP.
- OWASP, JavaScript and TypeScript Security : https://cheatsheetseries.owasp.org/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.html — risques des sinks DOM, exécution dynamique, prototypes et fausse confiance dans TypeScript.
- OWASP, Content Security Policy Cheat Sheet : https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html — CSP en défense en profondeur, politique par allowlist, déploiement et rapports.
- MDN, Content-Security-Policy : https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy — contrôle des origines et ressources autorisées.
- OWASP, File Upload Cheat Sheet : https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html — allowlist, vérification réelle du type, renommage, taille, autorisation, stockage isolé et traitement contrôlé.
- OWASP, Software Supply Chain Security : https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html — lockfiles, pinning, SCA et limites des scanners.
- OWASP DevSecOps, Dependency Management and Cooldown Policies : https://owasp.github.io/DevSecOpsGuideline/2-Process/2-3-Build/2-3-2-Software-Composition-Analysis/2-3-2-2-Dependency-Management-and-Cooldown-Policies/ — installations déterministes, délais de prudence sur les nouvelles versions, lockfile contrôlé.

#### Threat model du futur site Open Agent Skills
Actifs à protéger :
- comptes contributeurs et éventuels tokens d'accès ;
- intégrité du contenu Markdown/skills affiché ;
- réputation et disponibilité du domaine ;
- dépendances npm, pipeline CI/CD et artefacts build ;
- fichiers 3D, images, polices, textures et décodeurs ;
- données d'usage et éventuelles soumissions de formulaires.

Surfaces :
1. README/Markdown du dépôt rendu en page HTML.
2. URLs externes, liens, images et badges fournis dans les fichiers.
3. Recherche, filtres, query params et fragments.
4. API, formulaires, authentification et rôles de contribution.
5. Import de GLB/GLTF, textures et fichiers médias.
6. Scripts tiers, analytics, CDN et dépendances npm.
7. Build, secrets, workflows et déploiement.

#### Contrôles essentiels
**Contenu non fiable**
- Traiter README, descriptions, tags, URLs et métadonnées comme non fiables même s'ils viennent d'un dépôt public.
- Préférer le rendu Markdown vers un AST et une allowlist de nœuds ; désactiver scripts, iframes, styles arbitraires et HTML dangereux.
- Rendre les chaînes simples via `textContent` ou le mécanisme d'échappement du framework ; éviter `innerHTML`, `document.write`, `eval`, `new Function` et les handlers inline.
- Si HTML riche est une exigence, sanitizer maintenu (par exemple DOMPurify), politique restrictive, mise à jour régulière et pas de mutation dangereuse après sanitization.
- Pour les liens externes, valider les protocoles autorisés (`https:` de préférence) et éviter `javascript:`, `data:` et URL ambiguës ; `encodeURIComponent` ne valide pas une URL entière.
- Liens ouverts dans un nouvel onglet : `rel="noopener noreferrer"` selon le contexte.

**CSP et en-têtes**
- Démarrer avec `Content-Security-Policy-Report-Only`, collecter les violations, identifier les origines requises, puis appliquer une CSP restrictive avec nonce/hash pour les scripts inline légitimes.
- Éviter `unsafe-eval` et `unsafe-inline` sauf exception documentée et transitoire.
- Les pages Three.js ont besoin d'une politique ajustée à leurs ressources : `script-src`, `worker-src`, `img-src`, `font-src`, `connect-src`, `style-src` et `blob:` éventuels doivent être déterminés par les imports, loaders et décodeurs réellement utilisés.
- Ajouter selon l'architecture : HSTS après vérification HTTPS intégrale, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors` via CSP.
- Ne pas copier une CSP générique sans tester les workers, modules, textures, CDN et rapports ; une CSP trop large perd sa valeur, une CSP trop stricte peut casser le site.

**Dépendances et chaîne de build**
- Versionner les lockfiles ; utiliser `npm ci` en CI pour installation déterministe.
- Épingler les versions des dépendances critiques et des décodeurs Three.js à la même release ; éviter les imports `@latest` en production.
- Examiner chaque changement de lockfile, activer alertes de vulnérabilités et SCA (npm audit ou outil dédié) ; analyser les résultats au lieu de les accepter aveuglément.
- Garder les secrets hors du bundle client et des logs ; utiliser les secrets du fournisseur CI, permissions minimales et tokens de courte durée si disponibles.
- Protéger la branche principale, exécuter tests/lint/typecheck/build et contrôles de dépendances avant release.
- Produire idéalement un SBOM et conserver la provenance des artefacts ; le scanner ne prouve pas l'absence de vulnérabilités.

**Assets 3D et upload**
- Pour un dépôt contrôlé, privilégier une pipeline de build de confiance et des assets vérifiés ; ne pas charger arbitrairement les URLs externes fournies par les métadonnées.
- Si upload utilisateur : allowlist d'extensions, signature/contenu réel, limite de taille et dimensions, nom généré, autorisation serveur, stockage séparé, quotas et traitement en sandbox.
- Un `.glb` est un conteneur binaire et un fichier complexe : vérifier les limites de mémoire/temps, éviter les parsers obsolètes, limiter textures et géométrie, ne pas supposer que l'extension ou le Content-Type suffit.
- Éviter SSRF : un serveur qui récupère un modèle depuis une URL fournie ne doit pas accéder aux IP privées, loopback, metadata cloud ou protocoles non autorisés ; appliquer allowlist et contrôles réseau.
- Les métadonnées GLTF, noms de nœuds et chaînes sont du contenu non fiable lorsqu'elles sont affichées dans le DOM.

#### Extrait de politique CSP de départ — non prêt à copier en production
```http
Content-Security-Policy-Report-Only:
  default-src 'self';
  base-uri 'self';
  object-src 'none';
  frame-ancestors 'none';
  form-action 'self';
  script-src 'self' 'nonce-{RANDOM_PER_RESPONSE}';
  style-src 'self' 'nonce-{RANDOM_PER_RESPONSE}';
  img-src 'self' data: blob:;
  font-src 'self';
  connect-src 'self' https://api.example.org;
  worker-src 'self' blob:;
  upgrade-insecure-requests;
```
Les valeurs `example.org` et le nonce sont des placeholders. La politique doit être adaptée aux origines réellement nécessaires ; le nonce doit être aléatoire, unique par réponse et appliqué seulement aux scripts/styles légitimes. Déployer d'abord en Report-Only et examiner les rapports.

#### Exercice réalisé — scénario red team simulé
Entrées hostiles :
- README contenant `<img src=x onerror=alert(1)>`.
- URL de skill contenant `javascript:...`.
- GLB volumineux avec texture démesurée.
- métadonnée GLTF contenant une balise HTML.
- dépendance transitive récemment compromise.
- endpoint de preview qui récupère une URL arbitraire.

Décisions :
- Markdown transformé en AST, HTML arbitraire désactivé ; affichage texte via sinks sûrs ; si HTML riche accepté, sanitizer avec allowlist.
- URL validée par parsing et allowlist de schémas/origines ; aucun protocole exécutable.
- taille, dimensions et durée de décodage plafonnées ; rejet des assets hors budget ; traitement serveur isolé si conversion.
- métadonnées affichées comme texte.
- lockfile contrôlé, SCA, vérification provenance, rollback et blocage de release si vulnérabilité critique non traitée.
- endpoint de preview limité à des domaines connus, DNS/IP vérifiés et réseau sortant restreint ; aucun fetch vers réseau privé.
Il s'agit d'un exercice de conception, pas d'un pentest ni d'une exploitation exécutée.

#### Résultat et limites
- Threat model initial et contrôles multi-couches rédigés.
- Exemples CSP, règles de contenu, gestion des assets et dépendances fournis.
- Aucun audit de code réel, scan npm/SCA, test CSP, fuzzing GLB, test SSRF, pentest ou vérification de workflow CI n'a été exécuté.
- Pas de note attribuée ; pas de validation de sécurité du dépôt.

#### Amélioration de méthode
Bottleneck : les recommandations de sécurité pouvaient rester générales et ne pas être reliées à des surfaces concrètes de l'application. Changement : organiser l'analyse par actifs, surfaces, menaces, contrôles et preuves exigées. Critère futur : chaque risque critique doit avoir un contrôle préventif, une détection, une réponse et un test reproductible. Statut : **modèle de menace structuré ; vérification sur code à faire**.

#### Prochaine étape
Étudier architecture de production, stratégie de déploiement, observabilité et réponse aux incidents ; ensuite établir le plan complet du capstone Open Agent Skills et son protocole d'examen. Revue espacée : 2027-01-02.


### Séance 34 — Production, déploiement, observabilité et gestion d'incident (2027-01-01)

**Statut :** étude documentaire et plan de release/observabilité réalisés. Aucun déploiement ni changement de configuration d'un projet réel effectué. Pas de note attribuée.

#### Objectifs
- Séparer environnements local, preview/staging et production.
- Définir les contrôles bloquants avant release.
- Organiser cache, erreurs, journaux, métriques et traces.
- Définir un protocole de rollback et de gestion d'incident.
- Concevoir l'observabilité spécifique à une expérience WebGL.

#### Sources
- Next.js, Production Checklist : https://nextjs.org/docs/app/guides/production-checklist — Server Components, code splitting, lazy loading, caching, erreurs, metadata, sécurité, build, Lighthouse et mesures terrain.
- Next.js, Instrumentation : https://nextjs.org/docs/pages/guides/instrumentation — initialisation de l'instrumentation serveur et intégration OpenTelemetry.
- OpenTelemetry JavaScript : https://opentelemetry.io/docs/languages/js/ — API/SDK pour traces, métriques et logs ; l'instrumentation navigateur reste indiquée comme expérimentale dans la documentation consultée.
- Vercel, Deployments : https://vercel.com/docs/deployments — déploiements versionnés, Preview et Production, inspection des logs et rollback.
- Vercel, Speed Insights : https://vercel.com/docs/speed-insights — données de performance réelle et segmentation device/environment.
- Vercel, Observability : https://vercel.com/docs/observability — erreurs, latence, logs, traces et analyse par route.

#### Stratégie d'environnements
- **Local** : développement et tests rapides, données fictives, aucun secret de production.
- **Preview** : chaque changement important reçoit une URL isolée ; tester navigation, rendu, SEO, accessibilité, assets et sécurité sans toucher au site public.
- **Production** : promotion explicite d'une version vérifiée ; configuration, secrets et domaine de production séparés.
- Construire une seule fois un artefact immuable lorsque le pipeline le permet ; identifier le commit et les versions de dépendances pour chaque release.
- Les previews ne doivent pas exposer les données privées ou secrets réels ; utiliser des données synthétiques et une protection d'accès appropriée.

#### Release gate proposé
1. TypeScript strict, lint, tests unitaires et tests de composants.
2. Tests d'intégration sur les routes, API, chargement GLB/KTX2/Draco/Meshopt et erreurs réseau.
3. Build production propre et démarrage local de l'artefact de production.
4. Playwright : routes principales, liens, recherche, filtres, commandes clavier, viewport mobile, reduced motion, fallback WebGL, erreurs console.
5. axe-core + revue manuelle focus/reflow ; lecteurs d'écran sur les parcours essentiels avant de déclarer une conformité.
6. Lighthouse/CI en diagnostic, sans transformer un score synthétique unique en vérité terrain.
7. Vérification du sitemap, canonical, métadonnées, 404/500, headers et CSP.
8. SCA/lockfile, secrets, provenance des assets, permissions CI et revue des changements.
9. Preview approuvée ; déploiement progressif si le produit et la plateforme le permettent.
10. Vérification post-déploiement : smoke tests, erreurs, disponibilité, Core Web Vitals et rollback prêt.

#### Observabilité spécifique au site immersif
Métriques métier/produit :
- affichage réussi du catalogue et des pages de skill ;
- clics vers source GitHub, recherche sans résultat, filtres utilisés ;
- taux d'échec de chargement de GLB/KTX2 et délai de disponibilité de la scène ;
- taux de fallback WebGL et erreurs de contexte perdu ;
- commandes clavier/tactiles utilisées (événements agrégés et respectueux de la vie privée).

Métriques techniques :
- LCP, INP, CLS en données réelles ;
- erreurs JS non capturées et rejets de promesses ;
- temps de chargement réseau, poids des assets et erreurs HTTP ;
- durée de parsing/décodage des modèles ;
- temps CPU de préparation, draw calls/triangles via renderer.info comme diagnostics, pas comme FPS ;
- frame time et FPS uniquement avec instrumentation de boucle adaptée et échantillonnage raisonnable ; ne pas confondre CPU submission avec temps GPU.
- taux de succès par navigateur, type d'appareil et version de build.

Logs et traces :
- corréler un incident à un release ID, route et identifiant de requête non personnel ;
- ne jamais journaliser tokens, cookies, mots de passe, contenus privés ou paramètres sensibles ;
- échantillonner les événements haute fréquence et contrôler les coûts ;
- la télémétrie browser OpenTelemetry doit être considérée avec prudence, car sa maturité/support diffère de l'instrumentation Node.

#### Runbook d'incident
**Déclencheurs** : hausse des erreurs JS, pages inaccessibles, chargement de scène défaillant, régression forte LCP/INP/CLS, CSP qui bloque une ressource critique, fuite de données ou dépendance compromise.

1. Détecter et qualifier : impact utilisateurs, route, navigateurs, version et début.
2. Contenir : désactiver la scène 3D ou une fonctionnalité non essentielle par feature flag si elle cause le problème ; conserver le contenu HTML.
3. Si impact large ou sécurité : arrêter le rollout et revenir à la dernière release connue comme saine ; ne pas tenter un patch improvisé directement en production.
4. Préserver les logs et éléments de preuve sans collecter de données sensibles inutiles.
5. Corriger en branche isolée, reproduire en preview et exécuter les tests ciblés.
6. Redéployer progressivement, vérifier les métriques et confirmer la disparition de l'incident.
7. Faire un postmortem sans blâme : cause, impact, détection, réponse, facteurs contributifs, actions assignées et tests de non-régression.

#### Exercice de transfert réalisé — incident simulé
Scénario : une nouvelle version de la bibliothèque de décodeur KTX2 entraîne une erreur de chargement sur les appareils mobiles, alors que les pages HTML restent disponibles.
- Décision initiale : suspendre la promotion, vérifier la corrélation au release et comparer les versions de décodeur, formats KTX2, navigateur et GPU.
- Mitigation : désactiver temporairement la scène 3D ou servir une variante GLB/texture compatible préalablement vérifiée ; ne pas masquer le catalogue.
- Rollback : revenir au dernier build connu sain si l'erreur est corrélée au déploiement et touche le parcours principal.
- Correction : reproduire sur une matrice de navigateurs/appareils, pinner versions, tester KTX2Loader + transcoder et ajouter un smoke test sur asset réel.
- Vérification : taux de chargement, console errors, fallback, LCP/INP, trafic de support et stabilité après rollout.
- Ce cas est simulé ; aucun incident ou rollback réel n'a été exécuté.

#### Résultat et limites
- Plan d'environnements, release gate, observabilité et runbook produits.
- Le plan est aligné sur la documentation officielle Next.js, OpenTelemetry et Vercel.
- Aucun projet n'a été déployé ; aucune pipeline CI n'a été modifiée ; aucun rollback, alerte, dashboard, trace ou métrique terrain n'a été configuré.
- Pas de note attribuée : conception et exercice de transfert simulé, sans exécution de production.

#### Amélioration de méthode
Bottleneck : les validations précédentes étaient centrées sur la qualité de la page, sans contrat clair d'exploitation après publication. Changement : chaque fonctionnalité critique reçoit désormais un signal de santé, une stratégie de dégradation, un owner opérationnel et un rollback testable. Critère : tout incident simulé doit avoir détection, mitigation, récupération et test de non-régression. Statut : **runbook défini sur scénario simulé ; pas de validation opérationnelle réelle**.

#### Prochaine étape
Consolider les apprentissages en plan de capstone Open Agent Skills : inspecter l'état réel du dépôt, définir l'architecture et les critères d'acceptation, puis demander séparément l'autorisation nécessaire avant toute modification applicative. L'examen pratique doit inclure build, tests, audit et déploiement seulement si ces actions sont autorisées.


### Séance 35 — Audit du dépôt cible et architecture du capstone Open Agent Skills (2027-01-01)

**Statut :** audit documentaire en lecture seule du dépôt public et architecture de capstone préparée. Aucun fichier applicatif modifié, aucun site créé ou déployé. Pas de note attribuée.

#### Périmètre de l'audit
Dépôt consulté : https://github.com/offstep/open-assistant-skills, branche `main`.
Sources internes inspectées en lecture seule :
- `README.md` — positionnement, structure, provenance, cycle de vie, licence.
- `registry.json` — schéma 1.0.0 et catalogue structuré.
- `skills/react-frontend-engineering/SKILL.md` — exemple de frontmatter et contenu.
- `skills/agent-security-hardening/SKILL.md` — contenu technique, avertissements et limites.
- `skills/verification-before-completion/SKILL.md` — preuves de validation.
- `tests/test_registry.py` — tests structurels du registre.
- `tests/behavioral/cases.json` — cas comportementaux.

#### Mesures extraites du registre live
Analyse du JSON complet au moment de la séance :
- **537 skills** et **37 catégories**.
- Statut : **510 proposed**, **27 reviewed** ; aucun statut tested/accepted n'était présent dans le registre lu.
- Risque : 311 medium, 147 low, **79 high**.
- Origine : 326 upstream-import, 181 curated-import, 17 original, 13 adapted-upstream.
- Licence renseignée pour 520 entrées : 519 MIT, 1 Apache-2.0 ; **17 sans licence renseignée**.
- **8 skills** possèdent au moins un identifiant de test dans `registry.json` ; 529 n'en ont pas.
- **20 cas comportementaux** couvrent 17 skills.
- **74 skills high-risk** n'ont pas de test assigné dans le registre.
- Le registre n'a pas de champ `description` pour les 537 entrées ; le descriptif doit être lu depuis le frontmatter de chaque `SKILL.md`, pas inventé ou copié d'un titre.
Ces nombres sont un instantané du dépôt au moment de la lecture, pas une garantie d'état futur.

#### Constats produit importants
1. Le dépôt est une bibliothèque de sources de skills, pas un runtime d'installation automatique. Le site doit présenter clairement cette distinction.
2. Le cycle de vie documenté est `proposed → reviewed → tested → accepted`, avec aussi `rejected` et `deprecated`. L'interface ne doit pas présenter les 537 skills comme « validés ».
3. La majorité des entrées sont importées et proposées ; provenance, licence et statut sont des dimensions de confiance centrales.
4. Le README précise qu'aucune licence globale du dépôt n'a été choisie. Il faut afficher la licence par skill et avertir lorsqu'elle est manquante ; ne pas extrapoler MIT à tout le dépôt.
5. Les 20 cas comportementaux et les tests structurels sont des éléments distincts. Une présence dans le registre ou un fichier de scénario n'est pas une preuve que le modèle a réussi un test en exécution.
6. Le fichier `tests/test_registry.py` vérifie structure, unicité, existence/frontmatter, provenance et cohérence des références de cas ; il ne constitue pas à lui seul un test visuel, UX, sécurité complète ou comportemental de tous les skills.

#### Direction artistique et expérience retenues
**Concept :** une bibliothèque technique vivante, avec une métaphore spatiale de constellation/index — la 3D révèle la structure, mais ne remplace jamais le catalogue lisible.

- Fond sombre profond, contrastes testés ; accent cyan/violet limité aux interactions et à la visualisation, pas comme unique signal d'état.
- Hero immersif : constellation légère des catégories, liens/nœuds activables avec commandes DOM équivalentes ; chargement 3D différé et fallback statique.
- Catalogue principal : grille ou liste rapide, recherche instantanée, filtres par catégorie, statut, risque, origine, licence et présence de tests.
- Cartes : nom, catégorie, statut en texte, niveau de risque en texte, origine, licence ou « non renseignée », indication de test.
- Fiche skill : description du frontmatter, contenu structuré du SKILL.md, version, statut, risque, provenance, licence, tests associés, lien source GitHub et action de copie/téléchargement si autorisée.
- Page « Méthodologie » : cycle de vie, différence entre reviewed/tested/accepted, protocole d'évaluation, explication des imports et limites de preuve.
- Page « Contribuer » : comment proposer, documenter provenance/licence, créer tests positifs/négatifs/limites et soumettre une contribution.
- Pages catégories indexables uniquement si elles offrent un contenu utile et distinct ; filtres combinatoires ne créent pas des centaines de pages SEO vides.
- Navigation primaire accessible, fil d'Ariane sur les fiches, URLs stables, recherche utilisable au clavier.
- Aucun score de confiance global artificiel : afficher les dimensions réelles séparément.

#### Architecture technique proposée
Hypothèse de travail à confirmer après vérification du dépôt complet et des contraintes de déploiement :
- Next.js App Router + TypeScript strict pour pages pré-rendues, métadonnées, routes et composition React.
- Registry et contenus Markdown lus au build depuis le dépôt ; parseur Markdown/frontmatter avec sanitization stricte, pas d'exécution de HTML/JS provenant du contenu.
- Pages publiques pré-générées ; filtres et recherche comme composants client étroits.
- Three.js / React Three Fiber chargé dynamiquement uniquement dans le hero ou une visualisation dédiée ; pas de WebGL requis pour catalogue ou fiches.
- Chargement GLB/KTX2 après le contenu principal, fallback poster, budget DPR et nombre de pixels plafonné, reduced motion.
- Données dérivées du registre et frontmatter comme source de vérité ; aucun changement de statut/licence dans l'interface publique.
- Déploiement Preview puis Production après tests ; aucun fournisseur ou domaine de production choisi dans cette séance.

Pourquoi Next.js est retenu provisoirement : le catalogue nécessite des routes SEO pré-rendues et des composants React interactifs ciblés, tout en réutilisant l'apprentissage Three.js/R3F. Ce choix doit être reconsidéré si l'inspection complète montre qu'un site statique Astro/SSG ou une autre solution est plus simple et moins coûteuse.

#### Contrat de données UI
Chaque fiche publique doit afficher au minimum :
- `id`, `name` (ou titre), `version`, `category`, `status`, `risk`, `origin`, `upstream` si disponible, `license` ou absence explicite, `tests[]`, `path`.
- `description` est extrait du frontmatter SKILL.md ; s'il manque, afficher un avertissement de métadonnée, jamais une description inventée.
- Distinguer « aucun test référencé » de « test échoué » et de « test réussi ».
- Une licence absente ne signifie pas automatiquement contenu sans copyright ni contenu libre ; afficher « licence non renseignée ».
- Les catégories et filtres doivent utiliser les valeurs normalisées du registre ; les libellés visibles peuvent être humanisés sans altérer les IDs.

#### Critères d'acceptation du capstone
**Fonctionnel**
- Catalogue complet et comptage cohérent avec le registre lu.
- Recherche, filtres combinables et effacement des filtres ; état partageable par URL sans explosion de pages indexées.
- Fiches dynamiques statiquement pré-générées pour tous les IDs valides ; 404 pour ID inconnu.
- Liens GitHub exacts, copie de contenu et navigation cohérente.
- Méthodologie et contribution clairement documentées.

**Confiance et sécurité**
- Statuts exacts, licences et provenance visibles ; aucune promotion artificielle de proposed à tested.
- Markdown non fiable sanitizé ; aucune exécution de script provenant des skills.
- CSP, headers, dépendances verrouillées et contrôle des assets.
- Pas de secrets client ni de fetch arbitraire d'URL distante.

**Immersion et performance**
- Hero 3D décoratif et progressif ; contenu et catalogue utilisables sans WebGL.
- Responsive desktop/tablette/mobile ; DPR et budget pixels plafonnés ; textures/modèles optimisés.
- LCP ≤2,5s, INP ≤200ms, CLS ≤0,1 comme objectifs terrain au 75e percentile, sans prétendre qu'un test synthétique suffit.
- Chargement paresseux des ressources non critiques ; aucune scène bloquante pour le contenu.

**Accessibilité**
- Navigation clavier complète, focus visible/non masqué, commandes DOM alternatives au drag.
- Reduced motion, contraste, reflow 320 CSS px/zoom, axe-core et revue manuelle.
- Tests lecteur d'écran sur parcours principaux avant revendication de conformité.

**Qualité et livraison**
- Typecheck, lint, tests unitaires/intégration/E2E, build production.
- Contrôle des métadonnées, canonical, sitemap, robots, 404/500, headers et erreurs console.
- Preview vérifiée ; rollback et observabilité documentés.
- Rapport final avec liens, commit, captures, commandes, sorties et limites.

#### État de preuve et autorisations
- Dépôt et fichiers publics consultés en lecture seule ; les chiffres sont issus du JSON courant.
- Aucun code applicatif écrit, aucune branche créée, aucun PR, workflow modifié ou déploiement lancé.
- L'autorisation persistante couvre uniquement `learning-academy/PROGRESS.md`. Le capstone vise le dépôt Open Agent Skills, mais la modification des fichiers applicatifs et le déploiement restent soumis à une autorisation explicite distincte.
- Le travail de cette séance est un audit produit/architecture, pas un site livré.

#### Évaluation
**Non notée.** La capacité à analyser le registre et transformer ses contraintes en exigences de produit est démontrée par les mesures et le contrat d'acceptation. L'implémentation, l'intégration et la validation utilisateur ne sont pas encore démontrées.

#### Amélioration de méthode
Bottleneck : le concept visuel pourrait pousser à surestimer le statut des contenus du catalogue. Changement : l'interface doit dériver directement ses badges, filtres et mentions de confiance des données registry/frontmatter, et distinguer présence d'un test, exécution du test et acceptation. Critère : un audit de 30 fiches aléatoires ne doit montrer aucune divergence entre UI et source. Statut : **règle de conception définie, audit UI non réalisé**.

#### Prochaine étape
Rédiger le dossier d'implémentation détaillé (routes, composants, schémas, tests, budget visuel et architecture de chargement), puis demander l'autorisation explicite de créer/modifier les fichiers applicatifs du dépôt et, séparément, de déployer. Sans cette autorisation, poursuivre les livrables de conception dans le carnet uniquement.


### Séance 36 — Dossier d'implémentation du capstone : choix du stack, routes, composants et tests (2027-01-01)

**Statut :** dossier d'implémentation détaillé préparé à partir de l'audit du dépôt et des documentations officielles. Aucun projet ou fichier applicatif créé ; pas de déploiement. Pas de note attribuée.

#### Décision d'architecture — Astro + React island + Three.js/R3F
Après comparaison avec Next.js, la recommandation est modifiée :
- Le produit est principalement un catalogue documentaire statique et public : 537 skills, fiches détaillées, catégories, méthodologie et contribution.
- Astro est conçu pour les sites riches en contenu et génère du HTML statique par défaut ; ses Content Collections offrent schémas et validation de contenu.
- Les composants React peuvent être rendus en HTML puis hydratés sélectivement via `client:visible`, `client:idle` ou `client:load`.
- Le hero 3D et les contrôles complexes peuvent rester un îlot React/R3F, sans envoyer le runtime React/Three.js sur toutes les pages.
- Next.js reste une bonne alternative si le produit évolue vers une application connectée, avec comptes, personnalisation, API serveur et états dynamiques complexes.

Sources :
- Astro, Why Astro? : https://docs.astro.build/en/concepts/why-astro/ — orientation content-driven et compromis de performance.
- Astro, Content Collections : https://docs.astro.build/en/guides/content-collections/ — loaders build-time, schémas et TypeScript.
- Astro, Framework Components : https://docs.astro.build/en/guides/framework-components/ — composants React rendus statiquement et hydratation sélective.
- Astro, Client Directives : https://docs.astro.build/reference/directives-reference/ — `client:load`, `client:idle`, `client:visible`.
- Astro, Integrations : https://docs.astro.build/en/guides/integrations/ — intégration React, sitemap et adaptateurs.
- Next.js, Production Checklist : https://nextjs.org/docs/app/guides/production-checklist — alternative avec Server Components, metadata, caching et optimisation.

#### Arborescence cible proposée
```text
site/
  public/
    favicon.svg
    og/
      open-agent-skills.png
    models/
      constellation-hero.glb
    textures/
  src/
    components/
      SiteHeader.astro
      SiteFooter.astro
      SearchCatalog.tsx
      FilterPanel.tsx
      SkillCard.astro
      TrustStatus.astro
      HeroScene.tsx
      SceneFallback.astro
      CopySkillButton.tsx
    layouts/
      BaseLayout.astro
      SkillLayout.astro
    lib/
      catalog.ts
      frontmatter.ts
      markdown.ts
      filters.ts
      urls.ts
      seo.ts
      security.ts
    pages/
      index.astro
      skills/
        index.astro
        [id].astro
      categories/
        [category].astro
      methodology.astro
      contribute.astro
      404.astro
    styles/
      tokens.css
      global.css
      motion.css
    content.config.ts
  tests/
    unit/
    e2e/
  astro.config.mjs
  package.json
  tsconfig.json
  README.md
```
Arborescence proposée, pas un état existant du dépôt. Les fichiers source originaux du dépôt restent à la racine ; le site serait isolé dans `site/` afin de ne pas perturber la bibliothèque Python, le registre et les tests existants.

#### Routes et génération
- `/` : landing immersive, présentation du projet, métriques de confiance issues du registre, CTA vers le catalogue.
- `/skills/` : catalogue paginé/virtualisé seulement si le volume et les mesures le justifient ; recherche et filtres accessibles.
- `/skills/{id}/` : page statique par ID issu du registre ; 404 si ID absent.
- `/categories/{slug}/` : catégorie normalisée, page indexable seulement si contenu utile et suffisamment distinct.
- `/methodology/` : cycle proposed/reviewed/tested/accepted, définitions et limites.
- `/contribute/` : contribution, provenance, licences, scénario positif/négatif/edge case.
- `/404` : page d'erreur utile avec recherche et retour catalogue.
- Le registre est la source de vérité pour IDs, catégories, statuts, risques, origine, licences et tests. La description vient du frontmatter de chaque skill.
- Les fiches sont générées au build à partir des IDs présents dans le registre. Vérifier l'existence du fichier référencé ; signaler une incohérence et échouer le build plutôt que masquer silencieusement une entrée.
- Filtres combinés dans query params ; canonical sur la page parente par défaut. Pas de génération de route indexable par combinaison arbitraire.

#### Contrats TypeScript proposés
```ts
type LifecycleStatus =
  | "proposed" | "reviewed" | "tested"
  | "accepted" | "rejected" | "deprecated";

type Risk = "low" | "medium" | "high";

type SkillRecord = {
  id: string;
  name: string;
  title?: string;
  version: string;
  path: string;
  status: LifecycleStatus;
  category: string;
  risk: Risk;
  origin: string;
  upstream?: string;
  license?: string;
  tests: string[];
  description: string; // parsed from SKILL.md frontmatter, not fabricated
  content: string;     // sanitized/rendered Markdown
};
```
Le type runtime doit traiter les champs optionnels réellement absents ; le type ne doit pas prétendre que toutes les entrées possèdent description ou license. La validation de schéma doit distinguer erreur bloquante, avertissement et valeur manquante autorisée.

#### Pipeline contenu sécurisé
1. Lire `registry.json` au build.
2. Valider version du schéma, IDs uniques, chemins relatifs et catégories.
3. Résoudre chaque chemin dans la racine du dépôt et vérifier containment ; rejeter `..`, chemins absolus et symlink escapes.
4. Lire le `SKILL.md` correspondant et extraire frontmatter + Markdown.
5. Valider name/version/description ; comparer name à ID ; si description absente, rendre une alerte éditoriale et non un texte inventé.
6. Rendre Markdown via AST et allowlist ; pas d'HTML brut ni de scripts ; assainir les liens et schémas URL.
7. Générer les pages statiques et un index de recherche.
8. Échouer le build en cas de duplicate IDs, route collision, path escape ou JSON invalide ; warnings documentés pour licence manquante et métadonnées facultatives.
9. Construire sitemap uniquement depuis routes canoniques publiques.

#### Architecture visuelle et motion
- Direction : bibliothèque technique premium, fond sombre, typographie lisible, surfaces sobres ; accents cyan/violet pour repères, pas pour encoder seuls les statuts.
- Hero : visualisation constellation de catégories, peu de géométrie, lignes et particules ; animation lente et non obligatoire.
- Interaction : sélectionner une catégorie par nœud peut mettre à jour un contrôle HTML synchronisé ; chaque action est également accessible par boutons/liste.
- Hero 3D rendu après contenu critique, via React island avec `client:visible` ou déclenchement explicite ; poster statique visible avant chargement.
- Aucun WebGL sur pages de fiches par défaut ; si une scène produit une valeur réelle, elle est lazy-loaded.
- Motion tokens : durations courtes pour feedback, transitions de section limitées, pas de scroll hijacking, pas d'animation de curseur imposée.
- Reduced motion : scène statique, transitions désactivées, navigation et contenu inchangés.

#### Plan de tests détaillé
**Données/build**
- registre JSON invalide, ID dupliqué, path traversal, fichier manquant, frontmatter mal formé, name mismatch, licence absente.
- build produit 537 fiches si le registre conserve 537 entrées ; toute variation de compteur doit être expliquée par la source.
- 404 pour ID inconnu ; canonical unique par page.

**UI et recherche**
- recherche par ID, nom, description, catégorie et tag ; recherche vide ; accents ; casse ; résultats zéro.
- filtres combinés status/risk/origin/license/tests ; reset ; query params partageables.
- tests d'alignement source/UI sur échantillon stratifié, puis parcours complet des champs critiques.

**Sécurité**
- Markdown hostile, liens javascript/data, URL externe, chemin traversal, contenu GLB hors budget.
- aucune donnée d'entrée non fiable ne passe dans `innerHTML` non sanitizé.
- headers et CSP testés en preview.

**E2E / accessibilité**
- navigation complète clavier ; focus visible/non masqué ; skip link ; boutons de copie avec confirmation.
- axe-core sur accueil, catalogue, fiche, méthodologie et états filtres ouverts.
- 320/360/390/768/1280/1440 CSS px, zoom 200–400 %, orientation et long content.
- reduced motion, WebGL indisponible, contexte perdu, chargement lent, offline et erreurs CDN.
- lecteur d'écran sur catalogue, fiche, filtres et status live.

**Performance/SEO**
- LCP/INP/CLS synthétiques puis données terrain après lancement.
- comparaison bundle initial sans/avec island ; vérifier que Three.js ne fait pas partie du bundle initial catalogue.
- sitemap, robots, titles, descriptions, canonical, Open Graph, structured data.
- tests d'URL Inspection et Rich Results quand domaine réel et Search Console disponibles.

#### Gate de livraison
- Build reproductible et lockfile.
- Tests unitaires/intégration/E2E et audit sécurité.
- Preview testée et rapport de résultats.
- Déploiement seulement après choix du fournisseur/domaine et autorisation.
- Vérification post-release et rollback.

#### État et limites
- Dossier d'implémentation préparé, stack recommandé : Astro + React/R3F isolé + Three.js.
- Le choix est fondé sur le caractère essentiellement documentaire/statique du catalogue ; il n'est pas encore confirmé par un prototype mesuré.
- Aucun fichier applicatif créé ; aucune dépendance installée ; aucun build, test, preview ou déploiement effectué.
- Pas de note attribuée ; le dossier constitue une spécification, pas un site fonctionnel.

#### Prochaine étape
Obtenir l'autorisation explicite de créer les fichiers sous `site/` dans `offstep/open-assistant-skills`, puis construire un prototype complet, exécuter les tests et corriger les défauts. Le déploiement devra être autorisé séparément.


### Séance 37 — Première implémentation du capstone Open Assistant Skills (2027-01-01)

**Statut :** première version applicative créée sous `site/`; non validée en build, non déployée ; aucune note attribuée.

#### Autorisation et périmètre
- Le directeur a explicitement autorisé la création et la modification des fichiers applicatifs dans `site/` du dépôt `offstep/open-assistant-skills`.
- Les modifications sont limitées à ce dossier. Aucun fichier du registre, des skills, des tests existants, des workflows ou de la configuration de déploiement n'a été modifié.
- Aucun déploiement ni lancement de workflow n'a été effectué. La mise en production requiert une autorisation distincte.

#### Inspection initiale
- Dépôt lu : README, `registry.json`, structure Git et dossiers applicatifs.
- Le registre demeure la source de vérité : IDs, noms, statut, catégorie, risque, origine, licence, références de tests et chemin du skill.
- Les descriptions sont lues depuis le frontmatter de chaque `SKILL.md`, sans les inventer.
- Les statuts `proposed`, `reviewed`, `tested`, `accepted`, `rejected` et `deprecated` restent distincts. L'interface rappelle qu'un statut n'est pas une certification.
- Les licences absentes sont affichées « Not specified » ; aucune licence globale du dépôt n'est supposée.

#### Livrables créés dans `site/`
- Projet Astro 5 en génération statique, intégration React, React Three Fiber, Drei et sitemap.
- Direction artistique sombre et technique : fond nuit, cyan/violet, typographie Manrope + DM Mono, cartes, grilles, hiérarchie et responsive.
- Accueil avec indicateurs dérivés du registre, sélection de skills et scène 3D décorative (icosaèdre, anneau, réseau de points, éclairage et étoiles).
- Catalogue complet avec recherche locale et filtres catégorie/statut/risque ; cartes utilisables sans JavaScript pour la navigation (les filtres nécessitent JavaScript).
- Pages statiques par skill avec statut, risque, catégorie, origine, version, licence, références de tests, extrait, provenance et lien vers le SKILL.md source.
- Répertoire des catégories, page de méthodologie/gouvernance, guide de contribution et page 404.
- Layout partagé avec navigation, lien d'évitement, métadonnées SEO, URL canonique, sitemap et pied de page.
- Scène 3D chargée avec `client:visible`, décorative (`aria-hidden`), DPR borné à 1.35 ; `prefers-reduced-motion` arrête l'animation et réagit aux changements de préférence. Le catalogue et les liens restent indépendants de WebGL.
- Script `scripts/sync-catalog.mjs` : lit le registre et les SKILL.md, vérifie les IDs uniques, les chemins sous `skills/`, l'existence des fichiers, construit les catégories et compte les statuts/risques/tests/licences. Les liens upstream sont limités à HTTPS. Le JSON généré est ignoré par Git.
- Documentation locale : installation, développement, contrôle, build, architecture et limites de validation.

#### Validation réellement effectuée
- Parsing JSON du `package.json` réussi ; scripts `predev`, `precheck` et `prebuild` présents.
- Audit statique de `registry.json` et de l'arbre Git : **537 entrées**, **537 IDs uniques**, **37 catégories**, **0 ID dupliqué**, **0 chemin de skill absent** dans l'arbre du dépôt.
- Le parseur de frontmatter a été exercé en JavaScript sur quatre SKILL.md représentatifs (`react-frontend-engineering`, `agent-security-hardening`, `verification-before-completion`, `browser-qa`) : frontmatter détecté et description récupérée dans les quatre cas, y compris une description longue.
- Comparaison Git entre le commit initial et la tête courante : les **18 fichiers ajoutés** se trouvent tous sous `site/`. Aucun autre fichier du dépôt n'est modifié.
- Les workflows existants ne se déclenchent pas sur les changements sous `site/` (leurs filtres de chemins couvrent les skills, le registre, tests/scripts et leur propre workflow). Aucun workflow n'a été modifié ni déclenché.

#### Ce qui n'a PAS été validé
- Node.js 22.16.0 et npm 10.9.2 sont présents dans l'environnement local, mais le clone GitHub a échoué (`Could not resolve host: github.com`) ; les sources ne sont donc pas disponibles localement pour lancer l'installation.
- Les dépendances npm n'ont pas été installées ; `npm run check`, `npm run build` et `npm run preview` n'ont pas été exécutés.
- Aucun test Playwright, axe-core, Lighthouse, audit SEO effectif, test multi-navigateur, test WebGL réel de ce site, mesure Core Web Vitals ou essai sur appareil mobile physique.
- Aucune capture du rendu final n'a été vérifiée. La direction artistique est une première implémentation, pas une validation visuelle.
- Pas de lockfile npm à ce stade ; la reproductibilité des dépendances doit être améliorée avant release.
- Le workflow de publication GitHub Pages n'existe pas dans ce dossier et aucune configuration de déploiement n'a été ajoutée.

#### Historique Git et vérification
- Commits d'implémentation successifs : `73c42abd2472bce0e2ac1ed451e76560147d993f`, `03fb296652b3b6c316821c625731d8627f8226a4`, `336ecd4eb3c7b0f0a7164708df05a85060ee27fc`, `b2c450b67683b634830a9cf8e287e264a3fbf1d8`, `8365c460a4594eb0f2607056d09779898dce00b1`.
- Commit applicatif final : `8365c460a4594eb0f2607056d09779898dce00b1` (18 fichiers ajoutés sous `site/`, aucun autre chemin modifié).
- Le carnet a été mis à jour et revérifié dans les commits `c6754b3ff91cfe4608a84a47feac6234b29c4e6e`, `f26271da4cd534bc5adf3921496a53a2f0010eab` et `3620d7e3e314b57bf0747c5090804ed6a121f2b9`.
- Tête de branche vérifiée après la dernière correction du carnet : `main` → `3620d7e3e314b57bf0747c5090804ed6a121f2b9`.
- Comparaison de commits vérifiée : les 18 fichiers applicatifs sont tous sous `site/`.

#### Lacunes et prochaine action
1. Obtenir un environnement Node/npm et installer les dépendances ; générer puis committer un lockfile sous `site/`.
2. Exécuter `npm run check` et `npm run build`; corriger les erreurs jusqu'à un build propre.
3. Ouvrir le site construit et tester accueil, 537 pages de skills, liens, filtres et query de catégorie.
4. Tests responsive 320/390/768/1280/1440, clavier, focus, reflow, reduced motion, fallback WebGL, axe-core et SEO.
5. Mesurer les performances et vérifier que l'île 3D ne dégrade pas LCP/INP/CLS.
6. Faire une revue visuelle et sécurité. Si l'accès réseau local reste bloqué, demander l'autorisation d'ajouter un workflow CI limité à `site/` sous `.github/workflows` pour exécuter les checks (sans déployer) ; demander ensuite une autorisation distincte de déployer.

**Évaluation :** non notée. Écrire du code et vérifier le registre ne prouve pas que le projet compile, se rend correctement ou satisfait WCAG/performance. Le capstone n'est pas terminé.


### Séance 38 — CI dédiée, correction TypeScript et build statique réussi (2027-01-01)

**Statut :** pipeline CI opérationnel ; installation, contrôle Astro/TypeScript et build statique réussis sur GitHub Actions. Pas de note de maîtrise.

#### Autorisation et périmètre
- Le directeur a explicitement autorisé un workflow CI sous `.github/workflows/`, strictement limité à l'installation et aux tests du site.
- Workflow ajouté : `.github/workflows/site-ci.yml`.
- Déclencheurs : push sur `main` ou pull request touchant `site/**`, `registry.json`, `skills/**` ou le workflow lui-même ; déclenchement manuel possible.
- Permissions minimales : `contents: read`.
- Un seul job, Node 22 : checkout, installation des dépendances dans `site/`, `npm run check`, puis `npm run build`.
- Aucun secret, aucune écriture Git, aucun artefact de déploiement, aucune publication ou action de déploiement. Le workflow ne touche pas les autres workflows du dépôt.

#### Première exécution et erreurs révélées
- Exécution CI #1 : installation réussie (469 packages), synchronisation du catalogue (537 skills / 37 catégories), puis `astro check` a échoué avec 18 diagnostics TypeScript.
- Causes : paramètre de formatage implicitement `any`, éléments DOM typés trop génériquement, contrôles potentiellement `null`, accès non sûr aux filtres.
- Première correction : annotation de type du formateur et typage générique des éléments DOM. Deuxième exécution : 3 diagnostics résiduels liés à l'analyse de nullabilité dans la closure `applyFilters`.
- Correction finale : capture des éléments vérifiés dans des constantes non-nulles avant de les utiliser dans la closure ; accès défensif au dataset et filtre de type pour les sélecteurs.
- Les échecs ont été conservés dans l'historique Git/Actions ; aucune erreur n'a été masquée en désactivant `strict`.

#### Résultat de l'exécution finale
- Commit testé : `2a9a6e7c380ade09257e5201e8811f3c1f77cc87`.
- Workflow run #4 : `53146857289`, conclusion **success**.
- `npm install --no-audit --no-fund` : réussi ; 469 packages installés.
- `npm run check` : réussi ; aucune erreur TypeScript/Astro.
- `npm run build` : réussi ; **543 pages statiques** générées en 4,16 secondes ; `sitemap-index.xml` créé.
- Le script de synchronisation a confirmé 537 skills répartis dans 37 catégories.
- Log de job consulté et résultat final confirmé via l'API GitHub Actions.

#### Modifications et intégrité du dépôt
- Workflow : `.github/workflows/site-ci.yml`.
- Corrections applicatives limitées à `site/src/pages/index.astro` et `site/src/pages/skills/index.astro`.
- Le workflow n'a pas modifié `skills-ci.yml`, `import-ecc-skills.yml`, les skills, le registre ou les tests existants.
- L'exécution CI utilise `npm install` car aucun `package-lock.json` n'est encore committé ; le lockfile doit être ajouté pour une installation reproductible. Aucun commit automatique du workflow.

#### Limites restantes
- Le succès de build ne prouve pas le rendu visuel ni le bon fonctionnement des interactions dans un navigateur réel.
- Pas de tests Playwright, axe-core, Lighthouse, tests multi-navigateurs, mesures LCP/INP/CLS, test de fallback WebGL ou validation sur mobile physique.
- La CI ne vérifie actuellement que l'installation, `astro check` et le build.
- Pas de déploiement, pas de publication et pas d'autorisation implicite pour configurer GitHub Pages.

#### Prochaine étape
1. Ajouter et versionner un `package-lock.json`, puis passer la CI à `npm ci`.
2. Lancer un serveur de preview et tester les pages principales, quelques fiches représentatives, la recherche et chaque filtre.
3. Ajouter des tests E2E automatisés (Playwright) et axe-core ; auditer clavier, focus, reduced motion, reflow, responsive et fallback WebGL.
4. Contrôler SEO, sitemap, liens canoniques et Core Web Vitals.
5. Faire une revue visuelle et de sécurité ; demander une autorisation distincte avant toute publication.

**Évaluation :** non notée. Le build est une preuve d'intégrité technique du rendu statique, pas une validation de l'expérience, de l'accessibilité ou de la performance en conditions réelles.


### Séance 39 — Mise en production du capstone sur Vercel (2027-01-01)

**Statut :** déploiement de production créé et marqué **READY** par Vercel. Le site est publié sur un domaine public Vercel ; le déploiement continu est relié à la branche `main`.

#### Autorisation et périmètre
- Le directeur a explicitement autorisé la mise en ligne après avoir demandé à voir le site.
- Projet Vercel créé : `open-assistant-skills`, lié au dépôt `offstep/open-assistant-skills`, répertoire racine `site/`.
- Réglages : Astro, Node 22, `npm run build`, sortie `dist/`. Protection SSO limitée aux previews ; le domaine de production reste public.
- Configuration Astro adaptée à la racine du domaine Vercel : canonical `https://open-assistant-skills.vercel.app`, suppression du préfixe GitHub Pages `/open-assistant-skills`.
- Commit de configuration : `c97a7416a471fdf6f3a4a4664e8f76cc09a431b5`.
- Aucun domaine personnalisé acheté ou configuré. Aucun secret ni variable sensible ajouté.

#### Résultat de publication
- Projet Vercel : `prj_7IuFtW9xtATOLx8izG5DVuOstQXb`.
- Déploiement : `dpl_Hb68xdCsdoyQY2MckwMMLBB5V8Dg`.
- Cible : production, branche `main`, commit `c97a741`.
- État final relu via Vercel : **READY**.
- Domaine de production : https://open-assistant-skills.vercel.app
- Alias de déploiement : https://open-assistant-skills-k1fqeiamc-offstep-5231.vercel.app
- Build Vercel : installation de 469 packages réussie ; script de synchronisation confirme 537 skills et 37 catégories ; compilation Astro/Vite réussie ; génération des routes statiques.
- Le précédent workflow CI avait déjà confirmé 543 pages statiques ; la publication actuelle est bien sur le commit de configuration Vercel.

#### Alerte de performance relevée
- Vite signale un chunk JavaScript dépassant 500 kB.
- `HeroScene` : 908,18 kB non compressés, 246,04 kB gzip.
- Les autres chunks affichés : 12,19 kB (4,67 kB gzip) et 211,49 kB (65,68 kB gzip).
- Le build réussit malgré cet avertissement ; il ne faut pas le confondre avec une performance mobile validée.
- Prochaine amélioration : différer/segmenter le chargement 3D, contrôler l'import R3F/Three.js, ne charger la scène que lorsque l'expérience l'exige, puis mesurer le coût réel.

#### Limites et preuves
- La lecture du statut Vercel confirme que le déploiement est READY et que des alias publics ont été attribués.
- La tentative d'ouverture HTTP via l'outil de recherche web n'a pas permis d'inspecter le rendu ; elle ne constitue donc pas une vérification visuelle.
- Aucun test manuel dans le navigateur du directeur, aucun screenshot, aucun Playwright E2E, axe-core, Lighthouse, test clavier réel, test tactile sur appareil physique ou mesure LCP/INP/CLS.
- Le statut READY prouve la fin du déploiement, pas la qualité visuelle, l'accessibilité ou la performance en usage réel.
- Le build a généré la sortie statique, mais la navigation et les interactions doivent encore être auditées sur le domaine public.

#### Prochaine étape
1. Effectuer une revue visuelle réelle sur mobile et desktop ; vérifier liens, routes, catalogue, recherche et filtres.
2. Ajouter un lockfile npm et remplacer `npm install` par `npm ci` dans la CI.
3. Optimiser le chunk `HeroScene` de 908,18 kB brut / 246,04 kB gzip.
4. Ajouter Playwright et axe-core, tester clavier, focus, reflow, reduced motion, fallback WebGL et pages de skills.
5. Exécuter Lighthouse et mesurer LCP/INP/CLS ; ne revendiquer aucune conformité ou performance avant les résultats.

**Évaluation :** non notée. Le capstone est désormais publié, mais sa validation fonctionnelle, visuelle, accessibilité et performance reste incomplète.


## Séance 40 — Audit et sécurisation du catalogue Open Agent Skills (lots 04–09)

**Nature du travail :** extension pratique du capstone et revue qualité demandée par le directeur ; ce n'est pas une nouvelle filière pédagogique ni une certification externe.

**Contrat de travail :** prendre les skills par lots de dix, examiner le contenu et les exemples, vérifier les informations sensibles/évolutives contre les sources officielles, corriger les risques, ajouter des scénarios comportementaux, lancer les tests déterministes et CI, puis publier un rapport par lot. Ne pas promouvoir artificiellement un skill vers `tested` ou `accepted`.

### Rapports et commits

| Lot | Rapport | Commit(s) principal(aux) |
|---|---|---|
| 04 | [batch-04-review-report.md](../tests/scenarios/batch-04-review-report.md) | `1a7b48cd1451` |
| 05 | [batch-05-review-report.md](../tests/scenarios/batch-05-review-report.md) | `713fa517f0c0` |
| 06 | [batch-06-review-report.md](../tests/scenarios/batch-06-review-report.md) | `f92c0c45c686` |
| 07 | [batch-07-review-report.md](../tests/scenarios/batch-07-review-report.md) | `c731298f6d90` |
| 08 | [batch-08-review-report.md](../tests/scenarios/batch-08-review-report.md) | `328bd6fef73e`, corrections `9b4c1dbf2553` |
| 09 | [batch-09-review-report.md](../tests/scenarios/batch-09-review-report.md) | `5d32476f2f5a`, correction CI `3e60d7109d59` |

### Synthèse technique des lots 04–09

- Lot 04 : audit automatisations, agents autonomes, boucles, commerce B2B, backend, benchmarks, NLP bengali, inspection Blender. Corrections sur crédit atomique, retries, JWT, données privées, limites des benchmarks, dépréciation d'une boucle legacy.
- Lot 05 : vérification du prochain groupe de dix, corrections de sécurité et de fiabilité, rapport et cas dédiés.
- Lot 06 : vérification du prochain groupe de dix, corrections de sécurité et de fiabilité, rapport et cas dédiés.
- Lot 07 : vérification du prochain groupe de dix, corrections de sécurité et de fiabilité, rapport et cas dédiés.
- Lot 08 : commerce composable, Compose Multiplatform, nettoyage/diagnostic/configuration, API de connexions sociales, commerce de contenu, moteur éditorial, cache hash et contexte. Corrections d'inventaire fail-closed, outbox/idempotence, lifecycle, permissions hooks, consentement, API/plateformes, coûts et sécurité de cache.
- Lot 09 : budget de contexte, boucles d'agents, apprentissage continu v1/v2, contrats, commit review, CRO, allocation des coûts, pipeline LLM et cost tracking. Corrections sur opt-in de collecte, permissions fichiers, import distant, migration dry-run, statistiques d'expérimentation, attribution/coûts et budget concurrent.
- Lot 09 : le code de `continuous-learning-v2` a été modifié, pas seulement la documentation. `observation.enabled` et `observer.enabled` sont désormais distincts et désactivés par défaut ; les hooks limitent la taille d'entrée et utilisent un umask privé ; les imports URL refusent les redirections et les identifiants/query strings ; la migration démarre en dry-run.
- Limite résiduelle explicitement conservée : la validation DNS de l'import distant n'épingle pas l'adresse IP à la socket et n'élimine donc pas totalement le DNS rebinding. L'import doit rester limité aux origines publiques de confiance.

### État vérifié après le lot 09

<badge> </badge>

- Total catalogue : **537**.
- `reviewed` : **114**.
- `deprecated` : **3**.
- `proposed` : **420**.
- `tested` : **0** ; `accepted` : **0**. Les cas LLM existent, mais l'exécution du job model-backed est conditionnée par le secret `OPENAI_API_KEY` et a été ignorée. Aucun résultat indépendant n'est revendiqué.
- Skills CI : succès sur le commit `3e60d7109d5926c7ff0d50069df155fb00984a60`, run [53160615106](https://github.com/offstep/open-assistant-skills/actions/runs/53160615106). Compilation Python, tests unitaires/structurels et tests e-commerce passent.
- Site CI : succès sur le même commit, run [53160615010](https://github.com/offstep/open-assistant-skills/actions/runs/53160615010). Vérification Astro/TypeScript et build statique passent.
- Les jobs ECC import preview et LLM comportemental sont ignorés sur les pushs ordinaires. La CI verte ne signifie donc pas que le panel LLM a validé chaque skill.
- Scénarios comportementaux ajoutés : dix par lot pour les lots 04 à 09. Les assertions déterministes et tests d'intégration du hook sont exécutés ; les jugements LLM indépendants restent en attente.

**Prochaine action :** reprendre les dix prochains skills encore `proposed` dans l'ordre du registre (lot 10), refaire le même cycle et ne commencer le lot suivant qu'après correction et CI verte.

