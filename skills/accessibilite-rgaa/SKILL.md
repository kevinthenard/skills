---
name: accessibilite-rgaa
description: Audite, écrit ou corrige du code front-end (HTML, React, Next.js, CSS) selon le RGAA 4.1.2 (106 critères, 13 thématiques). À utiliser pour une revue d'accessibilité, un audit RGAA, une déclaration d'accessibilité, ou dès qu'un composant, formulaire, page ou gabarit doit être conforme au RGAA ou aux obligations françaises d'accessibilité numérique.
---

# Accessibilité — RGAA 4.1.2

Le RGAA (Référentiel général d'amélioration de l'accessibilité) est la méthode d'évaluation française, élaborée par la DINUM. Il comprend **106 critères**, **258 tests** et **13 thématiques**. Il s'appuie sur les WCAG 2.1 (niveaux A et AA) : la correspondance est donnée critère par critère dans `references/criteres.md`.

> Version de référence : **RGAA 4.1.2**. La version 5 (WCAG 2.2, EN 301 549) est annoncée pour fin 2026 : tant qu'elle n'est pas publiée, rester sur la 4.1.2 et signaler dans le rapport les points WCAG 2.2 qui ne sont pas couverts (voir le skill `accessibilite-wcag`).

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Fichiers de référence

| Fichier | Quand le lire |
|---|---|
| `references/criteres.md` | Toujours, pour citer l'intitulé exact et le critère WCAG associé. 106 critères. |
| `references/tests.md` | Pour trancher un cas limite : conditions exactes de chaque test (258 tests). Ne pas le charger en entier, chercher le critère concerné (`grep "^### Critère 11.1"`). |
| `references/rgaa-5-transition.md` | Dès qu'il est question du RGAA 5, des points bloquants, de WCAG 2.2 ou d'une déclaration à venir. Document provisoire, non officiel. |
| `references/grille-audit-rgaa-4.1.2.csv` | Pour démarrer un audit : grille vierge, une ligne par critère. |
| `scripts/generer_references.py` | À la publication du RGAA 5 : régénère `criteres.md`, `tests.md` et la grille depuis le JSON officiel. |

Ne jamais citer un numéro de critère de mémoire : le vérifier dans `references/criteres.md`.

## Deux modes de travail

### 1. Écrire ou corriger du code
1. Repérer les thématiques concernées par le composant (tableau ci-dessous).
2. Écrire le code conforme dès le départ, avec le HTML sémantique natif avant tout attribut ARIA.
3. Citer en une ligne les critères traités (`RGAA 11.1`, `RGAA 7.5`) dans le message de commit ou la PR, pas dans le code.

### 2. Auditer
1. Délimiter l'échantillon (pages, états, gabarits : accueil, contenu, formulaire, erreur 404, page avec composant dynamique).
2. Lancer l'automatisé (axe-core, `eslint-plugin-jsx-a11y`, Lighthouse). **L'automatisé ne couvre qu'une partie des tests** (l'Observatoire de l'accessibilité estime qu'Asqatasun couvre 117 des 257 tests du RGAA, soit 45 %). Ne jamais conclure « conforme » sur un outil seul.
3. Contrôler à la main ce que l'outil ne voit pas : clavier, lecteur d'écran, zoom 200 %, reflow à 320 px, espacement du texte, pertinence des alternatives et des titres.
4. Rendre un rapport par critère (format en bas de page).

## Les 13 thématiques : ce que le développeur doit vérifier

### 1. Images (1.1 à 1.9)
- Image porteuse d'information : `alt` pertinent (1.1, 1.3). Image décorative : `alt=""` (1.2) ; ne pas ajouter de `title`, de `aria-label` ni de `role` à une image décorative. SVG décoratif : `aria-hidden="true"` et `focusable="false"`.
- SVG porteur d'information : `role="img"` et nom accessible (`<title>` ou `aria-label`) (1.1).
- Texte dans une image : à remplacer par du texte stylé dès que possible (1.8). Vaut pour les bannières, boutons et logos de texte.
- `next/image` : toujours renseigner `alt` (chaîne vide si décoratif), jamais d'`alt` absent.
- `<figure>` et `<figcaption>` pour une légende (1.9).

### 2. Cadres (2.1, 2.2)
- Chaque `<iframe>` a un `title` pertinent (carte, vidéo, widget de paiement).

### 3. Couleurs (3.1 à 3.3)
- Ne jamais coder l'information uniquement par la couleur (champ en erreur, lien dans un paragraphe, état actif) : ajouter texte, icône ou soulignement (3.1).
- Contraste du texte : **4,5:1** (3:1 pour le texte large, ≥ 24 px, ou ≥ 18,66 px en gras) (3.2). Composants d'interface et graphiques porteurs d'information : **3:1** (3.3). Vérifier les deux thèmes (clair et sombre) et les états `:hover` et `:focus`. Un composant désactivé est exempté de contraste, pas un état actif ou sélectionné.
- Tester les variables CSS une par une (texte, fond, bordure, anneau de focus), pas seulement le rendu moyen.

### 4. Multimédia (4.1 à 4.13)
- Vidéo : sous-titres synchronisés, transcription ou audiodescription selon le cas (4.1 à 4.6).
- Pas de lecture automatique avec son ; si un son démarre seul, il doit pouvoir être coupé (4.10).
- Lecteur contrôlable au clavier (4.11, 4.12). Préférer un lecteur accessible éprouvé à un lecteur sur mesure.

### 5. Tableaux (5.1 à 5.8)
- Tableau de données : `<table>`, `<caption>`, `<th scope="col|row">` (5.4, 5.6). Tableau complexe : `<th id>` et `headers` (5.7) et résumé (5.1).
- Ne jamais utiliser `<table>` pour la mise en page (5.3, 5.8) : grille CSS à la place.

### 6. Liens (6.1, 6.2)
- Lien explicite hors contexte, ou compréhensible via son contexte immédiat (6.1). Bannir « cliquez ici » et « en savoir plus » sans complément.
- Lien-image ou lien-icône : nom accessible via `alt`, `aria-label` ou texte masqué (6.2).
- Le nom accessible doit **contenir** le texte visible (WCAG 2.5.3) : pas de `aria-label` qui contredit l'intitulé affiché.
- Lien externe qui s'ouvre dans un nouvel onglet : l'indiquer dans l'intitulé (13.2). Ajouter `rel="noopener noreferrer"`.

### 7. Scripts (7.1 à 7.5)
- Composant dynamique : rôle, nom, état et propriété exposés (7.1) : `aria-expanded`, `aria-controls`, `aria-pressed`, `aria-checked`, `aria-current`.
- Tout est utilisable au clavier et au pointeur (7.3). Un `div` cliquable est interdit : utiliser `<button>` ou `<a>`.
- Pas de changement de contexte inattendu : un `onChange` ne soumet ni ne redirige (7.4).
- **Messages de statut (7.5)** : toast, succès d'envoi, nombre de résultats, erreur de formulaire doivent être annoncés sans prendre le focus : `role="status"` (ou `aria-live="polite"`) pour l'information, `role="alert"` (ou `aria-live="assertive"`) pour l'erreur. La région live doit **exister dans le DOM avant** que le texte y soit injecté.

### 8. Éléments obligatoires (8.1 à 8.10)
- `<!DOCTYPE html>` (8.1), HTML valide (8.2), `lang` sur `<html>` avec un code correct (8.3, 8.4). Next.js : `<html lang="fr">` dans `app/layout.tsx`.
- Un `<title>` unique et pertinent par page (8.5, 8.6) : `metadata.title` avec `template`.
- Passage dans une autre langue : `lang` sur l'élément concerné (8.7, 8.8).
- Pas de balise détournée à des fins de présentation (8.9) : pas de `<h3>` pour grossir un texte, pas de `<blockquote>` pour indenter.

### 9. Structuration de l'information (9.1 à 9.4)
- Titres hiérarchisés sans saut de niveau (9.1), avec un seul `<h1>` par page (bonne pratique, le RGAA exige surtout la cohérence). Landmarks : `<header>`, `<nav>`, `<main>`, `<footer>`, `<aside>`, `<search>` ou `role="search"` (9.2).
- Listes : `<ul>`, `<ol>`, `<dl>` (9.3). Citations : `<q>`, `<blockquote>` (9.4).
- Plusieurs `<nav>` : les distinguer avec `aria-label`.

### 10. Présentation de l'information (10.1 à 10.14)
- Mise en forme par CSS (10.1). Le contenu reste lisible CSS désactivées (10.2, 10.3).
- Zoom texte à **200 %** sans perte (10.4) : unités relatives (`rem`, `em`, `%`), jamais de hauteur fixe sur un conteneur de texte. **Reflow** sans défilement horizontal à **320 px** de large (10.11).
- Focus **visible** (10.7) : ne jamais mettre `outline: none` sans remplacement. Utiliser `:focus-visible` avec un contour de 2 px minimum et un contraste suffisant.
- Contenu masqué : `display:none` ou `hidden` pour tout masquer, classe `visually-hidden` pour ne masquer qu'à l'écran, `aria-hidden="true"` pour ne masquer qu'aux technologies d'assistance. Ne jamais mettre `aria-hidden` sur un élément focusable (10.8).
- Espacement du texte surchargeable (interlignage 1,5, paragraphes 2×, lettres 0,12×, mots 0,16×) sans perte (10.12). Pas de hauteur fixe sur du texte.
- Contenu au survol ou au focus (infobulle, menu) : fermable (`Échap`), survolable et persistant (10.13). Contenu révélé en CSS seul : aussi visible au clavier (10.14).
- Lien dans un bloc de texte : distinguable autrement que par la couleur seule (10.6).

### 11. Formulaires (11.1 à 11.13)
- Chaque champ a une `<label for>` ou un nom accessible (11.1). Un `placeholder` **n'est pas** une étiquette. Les étiquettes flottantes sont acceptées si le `<label>` reste dans le DOM et visible une fois le champ rempli.
- Étiquette pertinente, cohérente entre formulaires, proche du champ (11.2 à 11.4).
- Regrouper les champs de même nature : `<fieldset>` et `<legend>` (boutons radio, cases, adresse) (11.5 à 11.7). `<optgroup>` pour une liste de choix (11.8).
- Bouton d'envoi explicite : « Envoyer ma demande », pas « OK » (11.9).
- Champ obligatoire : `required` ou `aria-required`, et l'indiquer dans l'étiquette (texte, pas seulement un astérisque rouge) (11.10).
- **Erreur** : message textuel qui identifie le champ, dit quoi corriger et donne un exemple de format (11.10, 11.11). Relier au champ avec `aria-describedby`, poser `aria-invalid="true"`, annoncer via `role="alert"`, ne pas se reposer sur la couleur.
- Formulaire à conséquence (paiement, suppression) : annulation, vérification ou confirmation (11.12).
- `autocomplete` correct sur les champs de données personnelles : `name`, `email`, `tel`, `given-name`, `family-name`, `postal-code`, `current-password`, `new-password`… (11.13).
- Contrôle de saisie : éviter `pattern` seul. Désactiver la validation native avec `noValidate` uniquement si la validation JS affiche des erreurs accessibles.

### 12. Navigation (12.1 à 12.11)
- Au moins **deux systèmes de navigation** parmi : menu, plan du site, moteur de recherche (12.1). Menu au même endroit sur toutes les pages (12.2).
- Plan du site accessible depuis une fonctionnalité identique (12.3, 12.4). Moteur de recherche atteignable de manière identique (12.5).
- Zones de regroupement atteignables ou évitables : landmarks (12.6).
- **Lien d'évitement** vers `<main>` ou `#contenu`, premier élément focusable, visible au focus (12.7). Vérifier que la cible existe et reçoit bien le focus (`tabindex="-1"` si besoin).
- Ordre de tabulation cohérent avec l'ordre visuel (12.8). Interdit : `tabindex` positif. Pas de piège clavier (12.9) : modale avec piège de focus, fermeture à `Échap`, retour du focus à l'élément déclencheur.
- Raccourcis clavier à une touche : désactivables ou remappables (12.10). Le code Konami, un raccourci `/` ou `j/k` entrent dans cette catégorie.
- Contenu additionnel au survol ou focus : atteignable au clavier (12.11).

### 13. Consultation (13.1 à 13.12)
- Limite de temps (session, carrousel, déconnexion) : contrôlable, prolongeable (13.1).
- Pas d'ouverture de fenêtre ou d'onglet sans action de l'utilisateur (13.2).
- Document bureautique à télécharger : version accessible, ou format ouvert (13.3, 13.4). Indiquer format, poids et langue dans le lien.
- Contenu cryptique (art ASCII, émoticônes, `¯\_(ツ)_/¯`) : alternative (13.5, 13.6).
- Pas d'effet de flash (plus de 3 par seconde) (13.7).
- **Contenu en mouvement ou clignotant** (carrousel, animation > 5 s, marquee) : bouton pause, arrêt ou masquage (13.8). Respecter `prefers-reduced-motion: reduce`.
- Orientation portrait et paysage non verrouillée (13.9).
- Geste complexe (pincer, glisser, balayer) : alternative au geste simple (13.10). Action au pointeur annulable : déclencher sur `pointerup` / `click`, pas sur `pointerdown` (13.11). Mouvement d'appareil : alternative (13.12).

## Pièges fréquents sur React et Next.js

- **`div` ou `span` avec `onClick`** : remplacer par `<button type="button">`.
- **`autoFocus`** et `.focus()` programmatiques : le focus déplacé sans raison désoriente. Après navigation côté client (App Router), déplacer le focus ou annoncer le titre de la nouvelle page.
- **Composants de bibliothèque** : vérifier leurs rôles et leur gestion du focus, ne pas leur faire confiance par défaut.
- **`dangerouslySetInnerHTML`** : le contenu injecté (CMS, WooCommerce) doit être audité (titres, `alt`, liens).
- **`<Image priority>` et `alt`** : toujours un `alt`.
- **Portail et modale** : `role="dialog"`, `aria-modal="true"`, `aria-labelledby`, piège de focus, `Échap`, restitution du focus.
- **Hydratation et ids** : utiliser `useId()` pour relier `label`, `aria-describedby` et `aria-controls` ; pas d'id aléatoire ni de compteur global (désaccord serveur/client).
- **Thème sombre** : contrôler les contrastes dans les deux thèmes. Un bouton bascule est un `role="switch"` avec `aria-checked`, ou un `<button aria-pressed>`, et non les deux.

## Format du rapport d'audit

Pour chaque critère concerné :

```
Critère 11.1 — NC (non conforme)
Page : /contact
Constat : le champ « Sujet » n'a ni <label> ni nom accessible (placeholder seul).
Impact : un lecteur d'écran annonce « champ de saisie » sans nom.
Correction : <label htmlFor="contact-subject">Sujet</label> relié par id ; id généré avec useId().
Référence : RGAA 4.1.2, tests 11.1.1 à 11.1.3 ; WCAG 1.3.1, 3.3.2, 4.1.2.
```

Statuts : **C** conforme, **NC** non conforme, **NA** non applicable (aucun contenu concerné). Terminer par le taux de conformité : critères conformes ÷ (critères conformes + non conformes), sans compter les NA.

## Déclaration d'accessibilité

La déclaration est obligatoire pour les services publics et les organisations visées par la loi. Elle comporte l'état de conformité (« totalement », « partiellement » ou « non conforme »), la liste des contenus non accessibles avec dérogations éventuelles, la date de l'audit, la méthode et l'échantillon, un moyen de contact et les voies de recours. Elle est accessible depuis un lien en pied de page. Le modèle officiel est publié par la DINUM.

## Règles de conduite

- Ne jamais inventer un critère ni un test : toujours les relire dans les références.
- Ne jamais ajouter d'ARIA quand un élément HTML natif fait le travail (« pas d'ARIA vaut mieux qu'un mauvais ARIA »).
- Annoncer clairement ce qui n'a pas pu être vérifié (lecteur d'écran, zoom, 320 px).
- Les cas particuliers cités par « hors cas particuliers » sont détaillés dans `references/tests.md` : les relire avant de déclarer un critère non applicable.
