---
name: compatibilite-navigateurs
description: Évalue et documente la compatibilité d'applications web avec les versions de Microsoft Edge et des autres navigateurs en entreprise : canaux Stable et Extended Stable, politiques de mise à jour, Baseline, browserslist, matrice de test Playwright, rapport HTML pour les décideurs. À utiliser pour une transition de version d'Edge, un audit de compatibilité, le choix d'une cible de navigateurs ou la rédaction d'une note de compatibilité.
---

# Compatibilité navigateurs en entreprise (Edge en priorité)

En entreprise, la question n'est pas « quel navigateur utilisent les internautes » mais **« quelles versions tournent sur le parc, et que casse chaque transition »**. Le travail consiste à relier trois choses : la version d'Edge réellement déployée, les fonctionnalités web que l'application utilise, et ce qui change entre deux versions.

Règles de conduite :
- **Distinguer ce qui est documenté de ce qui est testé.** Une note de version qui annonce un changement n'est pas un test sur votre application. Dans chaque rapport, dire lequel des deux on affirme.
- **Dater chaque information de version.** Les versions et les calendriers changent ; le tableau de `references/versions-edge.md` est un instantané à rafraîchir, jamais une source de vérité.
- Ne jamais déduire de la compatibilité d'un navigateur celle d'un autre : Edge est basé sur Chromium, mais ses politiques d'entreprise, ses fonctions propres et son rythme de déploiement diffèrent.
- Ne rien promettre sur une version que l'on n'a pas pu exécuter.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## 1. Cadrer la transition

| Question | Où trouver la réponse |
|---|---|
| Quelle version est installée sur les postes ? | `edge://version` sur un poste, inventaire de l'outil de gestion (Intune, GPO), télémétrie de l'application. |
| Quel canal : Stable, Extended Stable, Beta ? | `edge://policy` (politique « Target Channel override »), console d'administration. |
| La version est-elle épinglée ? | Politique `TargetVersionPrefix` (valeur = version précise, par canal) ; `RollbackToTargetVersion`. |
| Quelles politiques d'entreprise modifient le navigateur ? | `edge://policy` : certaines politiques désactivent ou restreignent des API web (notes de version Edge). |
| L'application tourne-t-elle dans un navigateur, un WebView2 ou le mode Internet Explorer ? | Voir section 4. |
| Quelle version cible, quelle version source ? | Le tableau de calendrier de Microsoft, `references/versions-edge.md`. |

## 2. Canaux et rythme d'Edge

- **Stable** : déploiement large. Depuis la version 152 (27 août 2026), une version majeure toutes les **deux semaines** (avant : quatre).
- **Extended Stable** : option **réservée aux environnements gérés**, cycle de **huit semaines**, soit une version sur quatre (150, 152, 156, 160, 164…). Même modèle de correctifs de sécurité que Stable ; seules les fonctionnalités arrivent moins souvent.
- **Beta** (environ deux semaines), **Dev** (hebdomadaire), **Canary** (quotidien, non pris en charge). Pour une organisation : **un groupe pilote sur Beta** permet de tester avant la sortie en Stable.
- **Cycle de vie** : les correctifs de sécurité et de service ne sont publiés que pour la **dernière version Stable** et la **dernière Beta**. Rester sur une version ancienne, c'est ne plus recevoir de correctifs. Le support assisté couvre les trois dernières versions Stable et la dernière Beta.
- **Épinglage (`TargetVersionPrefix`)** : demande de l'administration active ; une version épinglée qu'on n'avance pas **reste sous les correctifs de sécurité**. À présenter comme un risque, pas comme une solution.
- Le numéro majeur d'Edge suit celui de Chromium : une fonctionnalité Chromium N arrive dans Edge N.

## 3. Méthode d'analyse d'une transition (version A → version B)

1. **Lister les fonctionnalités web que l'application utilise** : API JavaScript, propriétés CSS, éléments HTML, en-têtes, cookies, stockage, service workers, formulaires, impression, PDF, authentification (SSO, cookies tiers).
   - Outils : `eslint-plugin-compat`, `stylelint-no-unsupported-browser-features`, `doiuse`, recherche dans le code, `browserslist`.
2. **Lire ce qui change entre A et B** :
   - notes de version Edge (changements, politiques ajoutées ou dépréciées) ;
   - notes de la plateforme web d'Edge pour chaque version ;
   - statut Chrome et Baseline pour chaque fonctionnalité utilisée.
3. **Classer chaque écart** : suppression, changement de comportement, dépréciation, nouvelle restriction (par exemple une politique qui limite une API), nouvelle fonction qu'on peut adopter.
4. **Tester** ce qui est critique (section 6) sur A et sur B.
5. **Décider et dater** : « OK », « OK avec réserve », « à corriger avant B », « non testé ».

Pièges fréquents :
- Changements de **cookies et stockage** (tiers, partitionnement, SameSite) qui cassent le SSO ou les iframes.
- API **retirées ou verrouillées par une politique** : une fonction qui marche chez vous mais pas sur le poste du client.
- Gestion de la **mémoire et des onglets** (mise en veille, déchargement), événements `unload` / `beforeunload` (changements annoncés dans les notes de version).
- **Polices, impression et PDF** : rendu d'impression et visionneuse PDF propres à Edge.
- **Extensions et agents de sécurité** du parc qui injectent du script ou modifient les en-têtes.
- **User-Agent Client Hints** : ne pas détecter le navigateur par la chaîne User-Agent ; détecter la **fonctionnalité**.

## 4. Autres moteurs et modes

- **WebView2** : les applications de bureau qui l'embarquent suivent le **runtime WebView2**, avec ses propres politiques de mise à jour (différentes de celles du navigateur). Vérifier la version du runtime, pas celle du navigateur.
- **Mode Internet Explorer d'Edge** : pour des sites hérités déclarés dans une liste de sites. Il suit les règles d'IE, pas celles de Chromium. Vérifier la durée de support annoncée par Microsoft avant tout engagement.
- **Navigateurs mobiles** : Edge mobile suit un calendrier distinct du bureau.
- **Firefox, Safari, Chrome** : si l'application doit les supporter, les traiter explicitement ; Baseline aide à choisir.

## 5. Choisir une cible : Baseline et browserslist

**Baseline** (web.dev) indique si une fonctionnalité est disponible dans les navigateurs de référence (Chrome, Edge, Firefox, Safari, y compris mobile) :
- *Limited availability* : pas encore partout ;
- *Newly available* : interopérable partout ;
- *Widely available* : 30 mois après la disponibilité commune, utilisable sans précaution pour la plupart des sites.

Dans `package.json` ou `.browserslistrc` :

```json
{
  "browserslist": ["baseline widely available"]
}
```

Autres cibles possibles : `baseline newly available`, `baseline 2023` (jeu de fonctionnalités d'une année), ou des versions précises (`edge >= 150`). **Dans un parc géré, la cible est le plus ancien navigateur réellement déployé**, pas la dernière version : la déduire de l'inventaire.

Contrôles utiles dans le dépôt :
- `npx browserslist` : liste les navigateurs résolus par la requête ;
- `npx update-browserslist-db@latest` : met à jour la base `caniuse-lite` ;
- `eslint-plugin-compat` et `stylelint-no-unsupported-browser-features` : signalent l'usage de ce que la cible ne supporte pas.

## 6. Tester

Matrice minimale :

| Axe | Valeurs |
|---|---|
| Navigateur et version | version actuelle du parc, version cible, éventuellement Beta |
| Système | Windows (parc), macOS si concerné |
| Politiques | profil avec les politiques d'entreprise réelles, et profil neutre |
| Parcours | connexion (SSO), saisie de formulaire, téléversement, impression ou export PDF, tableau de bord principal |

Avec Playwright : projets par navigateur, et le canal Edge installé (`channel: "msedge"`, installable par `npx playwright install msedge`) pour tester le vrai Edge et non Chromium seul. Les tests visuels et d'accessibilité (`@axe-core/playwright`) tournent dans les mêmes projets. Vérifier dans la documentation de Playwright la prise en charge du canal Edge sur votre système avant de l'inscrire dans la CI.

Si une version précise n'est pas disponible dans l'environnement de test, **le dire** dans le rapport : « non testé en Edge N ».

## 7. Rapport pour les décideurs (HTML)

Un rapport de transition lisible par un non-développeur contient :

1. **Résumé** en quelques lignes : version source, version cible, verdict global, nombre d'écarts par gravité, décision attendue et date.
2. **Périmètre** : applications concernées, environnements, ce qui n'est pas couvert.
3. **Calendrier** : dates de sortie de la version cible, date de fin de support de la version actuelle, date de bascule proposée.
4. **Tableau des écarts** : fonctionnalité, impact sur l'application, gravité (bloquant, majeur, mineur, information), correctif proposé, responsable, statut.
5. **Preuves** : ce qui a été testé (avec version et date) et ce qui est seulement documenté.
6. **Risques et plan de retour arrière** (épinglage temporaire, politique, correctif).
7. **Sources** avec date de consultation.

Le modèle `references/modele-rapport.html` est un fichier autonome (CSS intégré, sans dépendance, imprimable, contraste conforme, navigation au clavier). Le remplir avec des données réelles ; **ne jamais laisser de valeur d'exemple**.

Règles de rédaction :
- une phrase de verdict avant le détail ; couleurs **doublées** d'un texte (pas de statut transmis par la couleur seule) ;
- dates en toutes lettres (`24 septembre 2026`), versions complètes quand elles comptent (`155.0.4283.62`) ;
- chaque affirmation de version ou de calendrier porte sa source.

## 8. Format d'écart

```
[MAJEUR] Cookie de session perdu dans l'iframe du portail
Version concernée : Edge N+2 (Stable) ; non reproduit en N.
Preuve : test Playwright (channel msedge, 12 décembre 2026) : cookie absent après redirection.
Source : notes de version Edge N+2, section « Feature updates ».
Impact : déconnexion des utilisateurs du portail intégré.
Correctif : SameSite=None; Secure sur le cookie, ou passage par un domaine commun.
Décision : à corriger avant la bascule du 14 janvier 2027.
```

Terminer par ce qui n'a pas pu être vérifié (versions non disponibles pour test, politiques du parc non consultées, applications hors périmètre).
