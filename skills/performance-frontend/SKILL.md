---
name: performance-frontend
description: Mesure et améliore la performance web d'un front-end (Core Web Vitals LCP, INP, CLS, poids JavaScript, images, polices, scripts tiers, cache) avec React et Next.js. À utiliser pour un audit de performance, un score Lighthouse ou PageSpeed bas, un site lent, l'optimisation d'images ou de bundles, ou la mise en place d'un budget de performance.
---

# Performance front-end

Règle d'or : **mesurer, changer une seule chose, remesurer.** Une optimisation non mesurée est une opinion. Annoncer un gain uniquement avec les chiffres avant et après, et le contexte de mesure (appareil, réseau, mode, nombre d'essais).

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Cibles (Core Web Vitals, au 75ᵉ percentile des visites réelles)

| Métrique | Bon | À améliorer | Mauvais | Mesure |
|---|---|---|---|---|
| **LCP** (Largest Contentful Paint) | ≤ 2,5 s | ≤ 4 s | > 4 s | Affichage du plus gros élément visible |
| **INP** (Interaction to Next Paint) | ≤ 200 ms | ≤ 500 ms | > 500 ms | Réactivité à toutes les interactions (a remplacé FID en mars 2024) |
| **CLS** (Cumulative Layout Shift) | ≤ 0,1 | ≤ 0,25 | > 0,25 | Stabilité visuelle |

Métriques d'appui : **TTFB** (≲ 800 ms), **FCP** (≲ 1,8 s), **TBT** (laboratoire, proxy de l'INP), poids total transféré, nombre de requêtes.

## Procédure

1. **Choisir les pages** : accueil, une page de contenu, une page à formulaire ou à données, la plus visitée. Mobile d'abord (réseau 4G ralenti, processeur 4× plus lent).
2. **Mesurer deux fois** :
   - **Terrain** (utilisateurs réels) : Vercel Speed Insights, CrUX (PageSpeed Insights, onglet « données d'utilisateurs réels »), bibliothèque `web-vitals`. C'est ce qui compte pour le classement et les utilisateurs.
   - **Laboratoire** : Lighthouse (mode navigation, mobile), WebPageTest, onglet Performance de Chrome. Sert à diagnostiquer, pas à conclure. Faire 3 à 5 passes et prendre la médiane.
3. **Identifier le goulot** de la métrique la plus mauvaise (tableau suivant), pas de la plus facile.
4. **Corriger** une cause à la fois, **remesurer**, noter le gain.
5. **Verrouiller** par un budget (voir plus bas) pour éviter la régression.

## Diagnostic par métrique

### LCP lent
Décomposer : TTFB → délai de découverte de la ressource → durée de téléchargement → délai de rendu.
- **L'élément LCP est une image** (cas le plus fréquent) : la servir à la bonne taille et au bon format, la rendre découvrable dès le HTML (pas en CSS `background-image`, pas chargée par JavaScript), la prioriser (`fetchpriority="high"`, ou la propriété `priority` / `preload` de `next/image` selon la version installée), ne **jamais** la mettre en `loading="lazy"`.
- **L'élément LCP est du texte** : police bloquante ou chargée tard → `font-display: swap` (ou `optional`), précharger la police critique, `next/font`.
- **TTFB élevé** : rendu dynamique inutile → préférer le statique, l'ISR ou le cache ; requêtes de données en parallèle (`Promise.all`) côté serveur ; base de données proche de la région d'exécution.
- **CSS bloquant** : réduire le CSS global, découper par route, éviter les `@import` en cascade.

### INP élevé
- Tâche JavaScript longue (> 50 ms) sur le fil principal : la découper, la différer, la déplacer (Web Worker), réduire le travail.
- **React** : éviter les rendus massifs sur chaque frappe ; `useTransition` / `useDeferredValue` pour le travail non urgent ; virtualiser les longues listes (`@tanstack/react-virtual`) ; garder l'état au plus près de son usage ; laisser le **React Compiler** (s'il est activé) gérer la mémoïsation et mesurer avant d'ajouter `memo` à la main.
- Gestionnaires d'événements lourds (`scroll`, `resize`, `input`, `mousemove`) : `passive: true`, throttling, `requestAnimationFrame`, `IntersectionObserver` plutôt qu'un calcul au scroll.
- **Scripts tiers** : première cause d'INP dégradé. Voir plus bas.
- Hydratation : moins de composants clients = moins de JavaScript à hydrater.

### CLS élevé
- Toujours `width` et `height` (ou `aspect-ratio`) sur images, vidéos, iframes, publicités. Avec `next/image`, fournir les dimensions ou `fill` dans un conteneur de taille connue.
- Réserver la place des contenus tardifs (bannière de cookies, bandeau, toast, encart) : conteneur de hauteur fixe ou superposition (`position: fixed`) plutôt que d'insérer en haut du flux.
- Polices : `size-adjust` / `font-display` et police de secours aux métriques proches (`next/font` le calcule).
- Ne jamais insérer de contenu au-dessus du contenu déjà affiché sans action de l'utilisateur ; animer avec `transform` et `opacity`, pas avec `top`/`height`.
- Thème sombre appliqué après le premier rendu = clignotement : poser l'attribut de thème par un petit script synchrone dans `<head>`.

## JavaScript et bundle

- **Moins de JavaScript envoyé.** Server Components par défaut ; `"use client"` sur les feuilles interactives uniquement.
- Importer précisément : `import { x } from "lib/x"`, pas la bibliothèque entière. Remplacer les gros paquets (moment → `Intl` / `date-fns`, lodash complet → fonctions natives ou imports ciblés).
- **Découpage** : `next/dynamic` / `React.lazy` pour les composants lourds et non critiques (éditeur, carte, graphique, modale), avec `ssr: false` seulement quand c'est nécessaire.
- **Analyser le bundle** : `@next/bundle-analyzer` (ou l'analyseur intégré de la version installée). Chercher les doublons de versions, les bibliothèques entières, les polices et JSON embarqués, les polyfills inutiles (`browserslist` à jour).
- Supprimer le code mort et les dépendances inutilisées (`knip`, `depcheck`).
- Éviter de faire exécuter au client ce que le serveur peut précalculer (Markdown, coloration syntaxique, formatage de dates).
- Surveiller la taille JavaScript de la route : un objectif raisonnable pour une page de contenu est de rester en dessous d'environ 150 à 200 Ko compressés de JavaScript.

## Images

- Format : **AVIF** ou **WebP** avec repli ; SVG pour les icônes et logos (optimisé avec SVGO) ; jamais de GIF animé lourd (préférer `<video muted loop playsinline>`).
- **`next/image`** : `sizes` toujours renseigné pour les images responsives (sinon le navigateur télécharge la plus grande), `quality` raisonnable, `placeholder="blur"` optionnel, `alt` obligatoire. Hors Next : `srcset` + `sizes` + `<picture>`.
- Redimensionner à la taille d'affichage × 2 au maximum (écrans denses). Une photo de 4000 px affichée à 400 px est un gaspillage.
- `loading="lazy"` sous la ligne de flottaison, `decoding="async"`, et **pas** de lazy sur l'image LCP.
- Pour un site WordPress ou WooCommerce : convertir en WebP à l'envoi, générer les tailles intermédiaires, compresser sans perte visible, ne pas servir l'original (voir le skill `kt-image-optimizer`).
- Cible de poids : image de contenu < 100 Ko, héros < 200 Ko, quand c'est compatible avec la qualité.

## Polices

- Auto-héberger (`next/font` ou fichiers `.woff2` locaux), jamais d'`@import` vers un service tiers dans le CSS.
- **WOFF2 uniquement**, sous-ensemble de caractères (latin), 2 à 3 fichiers au plus (graisses réellement utilisées). Une police variable remplace souvent plusieurs graisses.
- `font-display: swap` (texte visible tout de suite) ; précharger seulement la police du texte au-dessus de la ligne de flottaison.
- Une pile système (`system-ui, -apple-system, "Segoe UI", sans-serif`) est la solution la plus rapide si l'identité visuelle le permet.

## Scripts tiers et mesure d'audience

- Chaque script tiers a un coût (réseau, analyse, exécution) et un coût de vie privée. Faire l'inventaire, justifier chacun, supprimer les doublons : un site qui charge **plusieurs outils de mesure** (par exemple Matomo, analytics d'hébergeur, speed insights) devrait en réduire le nombre.
- Charger en différé : `next/script` avec `strategy="lazyOnload"` pour le non critique, `"afterInteractive"` pour l'analytics. Jamais `beforeInteractive` sauf nécessité.
- `async` ou `defer` sur tout `<script>` ; `preconnect` vers les origines tierces critiques seulement.
- Pour les intégrations lourdes (vidéo YouTube, carte, chat) : charger au clic (« façade »).
- Auto-héberger quand c'est possible : un seul domaine, cache maîtrisé, pas de point de défaillance externe.

## Réseau, cache, rendu

- **Cache** : ressources fingerprintées `Cache-Control: public, max-age=31536000, immutable` ; HTML avec `s-maxage` + `stale-while-revalidate` quand le contenu le permet. Next.js applique déjà un cache long aux assets `_next/static`.
- **Compression** : Brotli (sinon gzip) pour le texte ; vérifier l'en-tête `content-encoding`.
- **HTTP/2 ou HTTP/3**, TLS 1.3, CDN devant l'origine.
- **Préchargements** : `preconnect` aux 1 à 2 origines critiques, `preload` pour la ressource LCP et la police critique uniquement. Trop de `preload` ralentit.
- **Rendu** : statique (SSG) ou ISR quand les données le permettent ; streaming + `Suspense` pour ne pas bloquer la page sur la donnée lente ; éviter les cascades de requêtes (*waterfalls*) côté serveur.
- **Redirections** : zéro chaîne ; une seule redirection au maximum entre l'URL d'entrée et la page finale.
- **CSS** : variables CSS plutôt que du JavaScript pour le thème, sélecteurs simples, pas d'animation de propriétés coûteuses (`box-shadow`, `filter`, `width`) ; `content-visibility: auto` sur les longues sections hors écran ; `will-change` avec parcimonie.
- **Animations** : `transform` et `opacity` seulement, désactivées sous `prefers-reduced-motion: reduce`.

## Budget de performance (à adapter)

| Élément | Budget indicatif (page de contenu, mobile) |
|---|---|
| LCP (terrain) | ≤ 2,5 s |
| INP (terrain) | ≤ 200 ms |
| CLS (terrain) | ≤ 0,1 |
| JavaScript (compressé) | ≤ 200 Ko |
| Images au-dessus de la ligne de flottaison | ≤ 300 Ko |
| Requêtes tierces | ≤ 3 domaines |
| Polices | ≤ 3 fichiers WOFF2 |

Automatiser avec **Lighthouse CI** (`assert` sur les budgets) dans la CI, et un suivi terrain (Speed Insights, CrUX). Un budget qui n'échoue jamais ne sert à rien : le régler pour qu'il bloque les vraies régressions.

## Pièges fréquents

- Optimiser le score Lighthouse en laboratoire sans regarder les données terrain.
- Précharger tout : si tout est prioritaire, rien ne l'est.
- Mettre `loading="lazy"` sur l'image héros.
- Ajouter une bibliothèque de 100 Ko pour une fonction de 10 lignes.
- Charger un script d'analyse dans `<head>` de façon synchrone.
- Compresser une image déjà compressée à répétition : toujours repartir de l'original.
- Mesurer en mode développement (`next dev`) : toujours mesurer le build de production (`next build && next start`).
- Conclure d'une seule mesure : le bruit est important, répéter.

## Format de rapport

```
LCP — page /produits/laine-merinos — mobile, 4G simulée, médiane de 5 passes
Avant : 4,1 s · Après : 2,3 s
Cause : image héros de 2,4 Mo en JPEG, chargée en lazy.
Correctif : conversion AVIF/WebP à 1200 px, sizes="100vw", priority sur l'image, lazy retiré.
Poids de l'image : 2,4 Mo → 140 Ko. Autres métriques : CLS inchangé (0,02), INP inchangé.
Reste à faire : réduire les scripts tiers (≈ 60 Ko), à mesurer sur le terrain après 28 jours.
```

Indiquer toujours ce qui n'a pas pu être mesuré (réseau réel, appareils bas de gamme, données terrain).
