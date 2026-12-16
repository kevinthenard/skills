---
name: qualite-code-frontend
description: Revoit, nettoie et structure du code front-end (React, Next.js, TypeScript, SCSS) selon des bonnes pratiques : lisibilité, typage strict, composants, hooks, CSS BEM, tests, lint, hygiène du dépôt et Git. À utiliser pour une revue de code, un refactoring, la création d'un composant, la mise en place d'ESLint/Prettier/tests, ou le nettoyage d'un projet.
---

# Qualité et propreté du code front-end

Principe directeur : **le code se lit plus souvent qu'il ne s'écrit**. Chaque règle ci-dessous sert la lisibilité, la sûreté du changement ou la vitesse de relecture. Quand une règle ne sert aucun de ces trois buts dans un cas donné, ne pas l'appliquer et le dire.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Comment travailler

1. **Lire avant d'écrire** : repérer les conventions déjà en place (nommage, structure, lint, tests) et les suivre. Une convention du projet bat une préférence personnelle.
2. **Faire le plus petit changement qui règle le problème**. Un refactoring ne modifie pas le comportement et ne se mélange pas avec une correction ou une fonctionnalité dans le même commit.
3. **Vérifier avant d'annoncer** : lancer les commandes du projet (`npm run typecheck`, `npm run lint`, `npm run build`, `npm test`) et rapporter exactement ce qui a tourné et ce qui n'a pas pu l'être.
4. **Expliquer le « pourquoi »**, jamais le « quoi », dans les commentaires. Une décision non évidente (contournement, limite d'un service, choix de performance) mérite une ligne.

## TypeScript

- `strict: true`. Pas de `any` : utiliser `unknown` puis restreindre (garde de type, schéma zod). `as` uniquement à une frontière maîtrisée, avec un commentaire.
- Pas de `// @ts-ignore` ; si inévitable, `// @ts-expect-error` avec la raison et le ticket.
- Typer les **frontières** : réponses d'API, `FormData`, variables d'environnement, `JSON.parse`, `localStorage`. À l'intérieur, laisser l'inférence travailler.
- Préférer les unions discriminées aux booléens multiples (`{status: "idle"} | {status: "error", message: string}`).
- `type` pour les unions et alias, `interface` pour les contrats extensibles ; rester cohérent dans le projet.
- Valeurs magiques → constantes nommées (`MAX_BODY_BYTES`, `RATE_LIMIT_WINDOW_MS`), avec l'unité dans le nom.
- Pas d'enum numérique ; préférer `as const` et une union de littéraux.
- Exports nommés plutôt que `export default`, sauf pour les fichiers que le framework impose (`page.tsx`, `layout.tsx`).

## React et Next.js

- **Server Components par défaut.** `"use client"` seulement pour l'état, les effets, les événements et les API navigateur, le plus bas possible dans l'arbre (la feuille interactive, pas la page).
- Un composant = une responsabilité. Au-delà d'environ 150 lignes ou de trois niveaux de JSX imbriqués, extraire.
- **Props** : explicites, typées, petites. Pas de propagation de `...props` inconnues vers le DOM sans contrôle. Éviter les booléens en cascade (`isPrimary isLarge isDisabled`) au profit d'une variante (`variant="primary"`).
- **État dérivé = calcul, pas effet** : ne pas copier une prop dans un `useState`, ne pas synchroniser deux états avec `useEffect`. Calculer pendant le rendu.
- **`useEffect`** est réservé à la synchronisation avec un système externe (abonnement, minuterie, API navigateur) et renvoie toujours un nettoyage. Ne pas l'utiliser pour récupérer des données quand le serveur peut le faire. Pour lire un store externe (thème, media query), préférer `useSyncExternalStore`.
- **Listes** : `key` stable et unique (identifiant métier), jamais l'index si la liste peut changer.
- **Hooks** : suivre les règles de React ; `eslint-plugin-react-hooks` en erreur, pas en avertissement. Avec le **React Compiler** activé (`babel-plugin-react-compiler`), ne pas ajouter `useMemo`, `useCallback` ni `memo` par réflexe : écrire du code pur et laisser le compilateur optimiser ; mesurer avant de mémoïser à la main.
- **Données** : une couche d'accès unique (`lib/data.ts`) ; les composants n'appellent pas directement une API tierce. Valider ce qui entre.
- **Formulaires** : champs contrôlés ou `FormData`, un seul état d'envoi (`idle | sending | success | error`), `type="button"` sur tout bouton qui ne soumet pas.
- **Erreurs** : `error.tsx` et `not-found.tsx` par segment ; `try/catch` qui n'avale pas silencieusement (un `catch` vide porte un commentaire qui explique pourquoi c'est sûr).
- **API Next.js** : les API évoluent d'une version majeure à l'autre (`params`, `searchParams`, `cookies()` et `headers()` asynchrones ; `middleware` renommé `proxy` en Next 16 ; options d'images, de cache). Lire la doc **de la version installée** (`node_modules/next/dist/docs/`) avant d'écrire du code qui s'appuie dessus de mémoire.
- Pas de `console.log` oublié ; un logger ou rien.

## CSS et SCSS

- **Nommage BEM préfixé par projet** : `.kt_card`, `.kt_card__title`, `.kt_card--featured`. Le préfixe évite les collisions avec le CSS tiers (WordPress, bibliothèques) et rend les recherches fiables.
- Une feuille de style par composant ou par bloc, nommée comme lui. Pas de sélecteurs d'éléments nus (`div`, `a`) hors reset.
- **Imbrication SCSS limitée à 3 niveaux**. Pas de `!important` sauf pour surcharger du CSS tiers, avec un commentaire.
- Design tokens en **variables CSS** (`--space-4`, `--color-text`, `--focus-ring`) ; thème clair et sombre portés par ces variables, pas par des règles dupliquées.
- Unités : `rem` pour les tailles de texte et les espacements, `%` / `fr` / `min()` / `clamp()` pour la mise en page. Pas de hauteur fixe sur du texte. Ne pas réduire la taille de base du document (`body { font-size: 10px }`) : ça casse le zoom et le respect des préférences utilisateur.
- Mise en page : `grid` et `flex`, jamais de tableaux. `gap` plutôt que des marges entre éléments.
- Préférences utilisateur : `prefers-reduced-motion`, `prefers-color-scheme`, `forced-colors`.
- Pas de style en ligne (`style={{…}}`) sauf valeur réellement dynamique ; passer alors par une variable CSS.

## Nommage et structure

- Fichiers de composants en `PascalCase.tsx` ; un seul style de casse par type de fichier dans tout le projet (ne pas mélanger `home.tsx` et `FullDossier.tsx`).
- Noms qui disent l'intention : `isRateLimited`, `sendContactMail`, `parseFrenchPeriod`. Éviter `data`, `info`, `handle`, `util`, `manager`, `temp`.
- Fonctions courtes, pures quand possible, un niveau d'abstraction par fonction. Retours anticipés (*early return*) plutôt que `if` imbriqués.
- Pas de code mort, pas de code commenté : l'historique Git s'en charge.
- Un fichier `utils` fourre-tout est le signe d'un manque de module : regrouper par domaine (`lib/mail`, `lib/rate-limit`).
- **Commentaires et textes** dans la langue du projet. Pas de blocs `TODO` sans propriétaire ni échéance : écrire `// TODO(kevin, 2027-01) : repasser reactStrictMode à true`, ou mieux, ouvrir un ticket et le référencer. Un drapeau de config désactivé « temporairement » (`reactStrictMode: false`) sans date est une dette qui s'installe.

## Outillage et vérification

| Outil | Réglage minimal |
|---|---|
| **ESLint** (flat config) | `eslint-config-next` (`core-web-vitals` et `typescript`), `jsx-a11y` actif, `react-hooks` en erreur, `no-console` en avertissement |
| **TypeScript** | `strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`, `noFallthroughCasesInSwitch` ; script `typecheck` = `tsc --noEmit` |
| **Prettier** ou formateur du projet | Un seul formateur ; il tourne en pré-commit, pas en revue |
| **Tests** | Vitest ou Jest + Testing Library (comportement, pas implémentation) ; Playwright pour les parcours critiques ; axe pour l'accessibilité |
| **CI** | `npm ci`, `lint`, `typecheck`, `test`, `build` sur chaque pull request |
| **Hooks Git** | `lint-staged` + `husky` (ou `lefthook`) : formater et linter les fichiers modifiés |

- **Tester le comportement visible** : « quand je saisis un e-mail invalide, un message d'erreur apparaît et le focus va au champ », pas « le state `error` vaut true ».
- Un bug corrigé = un test qui échouait avant le correctif.
- Seuil de couverture : l'imposer sur la logique pure (helpers, validation, calculs) plutôt que sur le JSX.
- Les tests ne touchent jamais la production ni des données réelles.

## Hygiène du dépôt

- **`.gitignore`** : `node_modules`, `.next`, `out`, `dist`, `coverage`, `*.tsbuildinfo`, `.DS_Store`, `.env*` (sauf `.env.example`), `.vercel`, `tmp/`.
- Ne pas committer : archives de livraison (`*.zip`), dumps SQL, médias lourds, fichiers `.patch` de travail, dossiers `_to_delete/`, `BAK/`. Les ranger hors dépôt ou les supprimer.
- `README` qui tient la route : à quoi sert le projet, comment l'installer, lancer, tester, déployer ; variables d'environnement requises (sans valeurs).
- `AGENTS.md` ou `CONTRIBUTING.md` : conventions, commandes de vérification, pièges connus, interdits (ne pas appeler l'API de production en boucle, etc.).
- **Dépendances** : versions exactes pour le noyau (framework, auth, base), `npm outdated` régulier, suppression de ce qui n'est plus importé (`depcheck`, `knip`).
- Un seul gestionnaire de paquets par projet (un seul fichier de verrouillage).

## Git

- Commits atomiques, au présent ou à l'impératif, au format **Conventional Commits** : `fix(contact): rejette les retours à la ligne dans le sujet`. Corps : le *pourquoi*.
- Une branche par sujet, pull requests courtes (idéalement moins de 400 lignes de diff), description qui explique le problème, la solution, comment vérifier.
- Pas de réécriture d'historique sur une branche partagée. Pas de `git add .` sans relire `git status` (risque de fichier sensible).

## Revue de code : ordre de lecture

1. **Correct ?** Cas limites, erreurs, états vides, chargement, annulation.
2. **Sûr ?** Entrées validées, secrets absents, autorisations (voir `securite-frontend`).
3. **Accessible ?** Sémantique, clavier, libellés (voir `accessibilite-rgaa`).
4. **Rapide ?** Pas de travail inutile sur le chemin critique (voir `performance-frontend`).
5. **Lisible ?** Noms, taille, duplication, commentaires.
6. **Testé ?** Le test échoue-t-il si on casse le comportement ?

Formuler chaque remarque avec sa gravité : **bloquant**, **à corriger**, **suggestion**, **question**. Proposer le correctif, pas seulement le défaut. Signaler aussi ce qui est bien fait.

## Refactoring sûr

1. S'assurer qu'un test ou un contrôle manuel reproductible protège le comportement.
2. Étapes minuscules, chacune verte (typage, lint, tests).
3. Renommer et déplacer d'abord (sans changer la logique), puis simplifier.
4. Ne pas « en profiter » pour reformater tout le fichier : un diff illisible cache les vrais changements.
5. Terminer en listant ce qui a changé, ce qui n'a pas changé, et comment l'équivalence a été vérifiée.
