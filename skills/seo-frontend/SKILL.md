---
name: seo-frontend
description: Audite et implémente le SEO technique et on-page d'un front-end (Next.js, React, WordPress/WooCommerce) : balises title et meta, canonical, Open Graph, données structurées JSON-LD, sitemap, robots, redirections, indexation, rendu, hreflang, structure sémantique. À utiliser pour une revue SEO, un site non indexé, une migration d'URL, la création de pages ou de gabarits, ou la configuration de la metadata API.
---

# SEO front-end

Le SEO technique consiste à rendre le contenu **trouvable** (exploration), **compréhensible** (rendu, structure, données structurées) et **indexable** (signaux cohérents). Il ne remplace pas un contenu utile, mais un contenu utile mal exposé reste invisible.

Ne rien promettre sur le classement : le code rend possible un bon référencement, il ne le garantit pas. Distinguer ce qui est **requis** (indexation, rendu, canonical) de ce qui est **recommandé** (données structurées, Open Graph).

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Procédure d'audit

1. **Vérifier ce que voit Google** : HTML rendu sans JavaScript (`curl -s URL`) puis avec rendu complet (outil d'inspection d'URL de Search Console). Le contenu essentiel, le titre, le canonical et les liens doivent déjà figurer dans le HTML initial.
2. **Contrôler l'exploration** : `robots.txt`, sitemap, codes HTTP, chaînes de redirections.
3. **Contrôler l'indexation** : `meta robots`, `X-Robots-Tag`, canonical, doublons, pagination, filtres.
4. **Contrôler la page** : title, description, titres, liens internes, images, données structurées.
5. **Contrôler l'expérience** : Core Web Vitals (voir `performance-frontend`), mobile, HTTPS.
6. **Prioriser** : bloquant d'indexation > doublons et canonicals > balises > améliorations. Ne pas noyer un défaut qui empêche l'indexation parmi vingt détails.

## Next.js (App Router) : la metadata API

Les conventions changent selon les versions : lire la doc **de la version installée** (`node_modules/next/dist/docs/`) avant d'écrire du code de métadonnées de mémoire.

```tsx
// app/layout.tsx — valeurs par défaut du site
export const metadata: Metadata = {
  metadataBase: new URL("https://exemple.fr"),
  title: { default: "Marque : proposition de valeur", template: "%s | Marque" },
  description: "Une phrase utile, 120 à 160 caractères, avec l'intention de recherche.",
  alternates: { canonical: "/" },
  openGraph: { type: "website", locale: "fr_FR", siteName: "Marque",
    images: [{ url: "/images/og-cover.png", width: 1200, height: 630, alt: "…" }] },
  twitter: { card: "summary_large_image" },
  robots: { index: true, follow: true },
};
```

```tsx
// app/produits/[slug]/page.tsx — métadonnées dynamiques
export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;            // params est asynchrone dans les versions récentes
  const produit = await getProduit(slug);
  if (!produit) return { robots: { index: false } };
  return {
    title: produit.nom,
    description: produit.resume,
    alternates: { canonical: `/produits/${slug}` },
    openGraph: { images: [produit.image] },
  };
}
```

À respecter :
- **Une page, un `<title>` et une `description` uniques** ; pas de titre générique répété sur tout le site.
- **`metadataBase`** défini, pour que les URL relatives (canonical, images Open Graph) deviennent absolues.
- Une page introuvable renvoie un vrai **404** (`notFound()`), jamais une page « introuvable » avec un statut 200 (*soft 404*).
- `app/sitemap.ts` et `app/robots.ts` (ou fichiers statiques) ; `lastModified` = vraie date de modification, pas la date du build à chaque déploiement.
- Site exporté en statique (`output: "export"`) : mêmes principes, mais `headers()` et redirections serveur ne s'appliquent pas ; les poser côté hébergeur (`vercel.json`, `_redirects`).

## Balises essentielles

| Élément | Règle |
|---|---|
| `<title>` | Unique, ≈ 50 à 60 caractères (au-delà, tronqué), mot-clé principal près du début, marque à la fin. |
| `meta description` | Unique, ≈ 120 à 160 caractères, rédigée comme une promesse qui donne envie de cliquer. Google peut la réécrire. |
| `<h1>` | Un seul par page, cohérent avec le titre, qui décrit le contenu. |
| Titres `h2…h6` | Hiérarchie logique, sans saut. Ne pas bourrer de mots-clés. |
| `lang` | `<html lang="fr">`, et `lang` sur les passages dans une autre langue. |
| Canonical | Une URL canonique **absolue**, auto-référente sur les pages indexables ; cohérente avec le sitemap et les liens internes. |
| `viewport` | `width=device-width, initial-scale=1` (Next l'ajoute). |
| Open Graph et Twitter | `og:title`, `og:description`, `og:image` (1200×630 px, < 1 Mo), `og:url`, `og:type`, `og:locale`. Pas un facteur de classement, mais gouverne l'aperçu social. |
| Favicon | `favicon.ico` + PNG 32×32 + `apple-touch-icon` 180×180. |

## Indexation et exploration

- **`robots.txt`** contrôle l'**exploration**, pas l'**indexation** : une URL bloquée par `Disallow` peut quand même être indexée (sans contenu) si des liens y pointent. Pour **désindexer**, utiliser `noindex` (meta ou `X-Robots-Tag`) **et laisser la page explorable** pour que le robot le voie.
- `meta robots` / `X-Robots-Tag` : `noindex` pour l'administration, les pages de recherche interne, les résultats de filtre, les panier et compte, les pages de remerciement, les environnements de préproduction.
- **Préproduction** : `noindex` ET protection par mot de passe (le noindex seul ne protège rien).
- **Sitemap** : uniquement les URL **canoniques, indexables, en 200**. Une URL en redirection, en 404 ou en `noindex` n'y a pas sa place. Déclaré dans `robots.txt` et dans Search Console. Limite : 50 000 URL ou 50 Mo par fichier ; au-delà, index de sitemaps.
- **Codes HTTP** : 200 (page), 301 / 308 (déplacement **permanent**), 302 / 307 (temporaire), 404 (inconnue), 410 (supprimée définitivement), 5xx (erreur, à éviter : Google réduit l'exploration).
- **Redirections** : permanentes pour un changement d'URL durable ; **une seule étape** (ancienne URL → URL finale, pas de chaîne) ; conserver la correspondance page à page, pas tout vers l'accueil.
- **Variantes d'hôte et de chemin** : choisir une seule forme (`https`, avec ou sans `www`, avec ou sans slash final) et rediriger les autres. `trailingSlash` de Next.js doit rester cohérent avec le canonical et le sitemap.
- **Pagination** : chaque page paginée a son canonical propre (pas de canonical vers la page 1), liens `<a href>` explorables ; ne pas empiler du contenu en défilement infini sans pagination d'URLs de repli.
- **Filtres et facettes** (e-commerce) : limiter l'explosion d'URL : `noindex` ou canonical vers la page de catégorie pour les combinaisons sans valeur de recherche, paramètres de suivi exclus.
- **Paramètres de suivi** (`utm_*`, `srsltid`, `fbclid`) : canonical sans paramètre.

## Rendu et JavaScript

- Le contenu qui doit être indexé est présent dans le **HTML serveur** (SSR, SSG, ISR). Un contenu rendu uniquement côté client dépend d'un second passage de rendu : plus lent, plus fragile.
- Les liens sont de vrais `<a href="…">` (avec `next/link`) ; un `onClick` avec `router.push` n'est pas un lien pour un robot.
- Pas de contenu derrière un clic obligatoire qui n'est pas dans le DOM (onglets, « voir plus » chargés à la demande) si ce contenu compte pour le référencement.
- Images : `alt` descriptif (c'est aussi de l'accessibilité), nom de fichier lisible (`laine-merinos-bleu.webp`), dimensions fixées, `loading="lazy"` sous la ligne de flottaison, éventuellement dans le sitemap d'images.
- Ne pas bloquer en `robots.txt` les fichiers JS et CSS nécessaires au rendu.

## Données structurées (JSON-LD)

Format recommandé : un `<script type="application/ld+json">` par entité, avec un `@id` stable pour relier les objets. **Échapper `<`** dans le JSON injecté (`.replace(/</g, "\\u003c")`) et ne publier que ce qui est visible sur la page.

| Contenu | Type schema.org |
|---|---|
| Site | `WebSite` (+ `SearchAction` si recherche interne) |
| Entreprise, indépendant | `Organization` / `ProfessionalService` / `LocalBusiness` ; `Person` pour un portfolio |
| Produit | `Product` + `Offer` (prix, devise, disponibilité) + `AggregateRating` **seulement** si les avis sont réels et visibles |
| Article | `Article` / `BlogPosting` (auteur, date de publication, date de modification, image) |
| Fil d'Ariane | `BreadcrumbList` |
| Question-réponse | `FAQPage` : n'affiche plus de résultat enrichi pour la plupart des sites ; ne l'ajouter que si la FAQ est réellement lue |
| Événement, recette, offre d'emploi | `Event`, `Recipe`, `JobPosting` |

Règles :
- **Jamais de donnée inventée** (avis, notes, prix, dates). Une date inconnue s'omet, elle ne se fabrique pas.
- Les données structurées doivent refléter le contenu visible de la page.
- Valider avec le **test des résultats enrichis** de Google et le **Schema Markup Validator**, puis suivre les rapports d'amélioration de Search Console.

## International

- `<html lang>` correct ; `hreflang` réciproque pour chaque variante (`alternates.languages` dans la metadata API), avec `x-default`.
- Une URL par langue (`/fr/…`, `/en/…`) ; pas de redirection automatique selon la langue du navigateur qui empêche Google d'explorer.

## E-commerce et WordPress / WooCommerce

- Une fiche produit = une URL canonique. Variantes (couleurs, tailles) : soit canonical vers le produit parent, soit pages distinctes si elles ont une demande de recherche propre.
- Produit épuisé : conserver la page (stock « épuisé » dans `Offer.availability`), ne pas la supprimer ; produit retiré définitivement : redirection 301 vers l'équivalent le plus proche, ou 410.
- Taxonomies sans valeur (étiquettes, archives par date, pages d'auteur uniques) : `noindex`.
- Migration ou refonte : **cartographier chaque ancienne URL vers sa nouvelle** (fichier CSV `ancienne;nouvelle;code`), tester les redirections avant la bascule, soumettre le nouveau sitemap, surveiller l'indexation et les erreurs 404 pendant plusieurs semaines. Un fichier de redirections vide ou incomplet est un risque de perte de trafic.
- Rendre le contenu **sans JavaScript** quand le front est headless : le front Next.js doit exposer le même contenu que l'ancienne page WordPress.

## Fichiers de découverte

À la racine du site, servis en `text/plain` (ou le type indiqué), en 200, sans redirection :

| Fichier | Rôle | Effet SEO |
|---|---|---|
| `robots.txt` | Règles d'**exploration** par robot, et `Sitemap:` | Contrôle l'exploration, pas l'indexation. |
| `sitemap.xml` | URL canoniques, indexables, en 200, avec vraies dates `lastmod` | Aide la découverte. |
| `/.well-known/security.txt` | Contact pour signaler une faille (RFC 9116 : `Contact:`, `Expires:`) | Aucun ; utile à la sécurité (voir `securite-frontend`). |
| `humans.txt` | Crédits : auteur, outils, date de mise à jour | Aucun. Facultatif ; ne pas y mettre de données personnelles que l'on ne veut pas publier. |
| `llms.txt` | Résumé du site en Markdown pour les modèles de langage | **Aucun effet démontré** ; voir `geo-moteurs-ia`. |
| `manifest.webmanifest` | Nom, couleurs et icônes de l'application | Aucun sur le classement. |

`robots.txt` :

```txt
User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin/

Sitemap: https://exemple.fr/sitemap.xml
```

- **Robots d'IA** : chaque robot (entraînement, recherche, déclenché par l'utilisateur) se règle séparément ; le choix est une décision du propriétaire, détaillée dans `geo-moteurs-ia`. Ne pas bloquer par réflexe : bloquer un robot de recherche IA retire le site des réponses de l'assistant concerné.
- Next.js : `app/robots.ts` et `app/sitemap.ts` (ou fichiers statiques dans `public/`). `humans.txt` et `security.txt` : fichiers statiques dans `public/` ou `public/.well-known/`.
- WordPress : ces fichiers sont souvent générés à la volée par une extension ou le thème ; lire le fichier **servi** (`curl -s https://site/robots.txt`), pas seulement celui du dépôt.
- Ne jamais lister dans `robots.txt` des chemins que l'on veut cacher : le fichier est public.
- Réseaux sociaux et aperçus de lien : voir `seo-reseaux-sociaux`.

## Pièges fréquents

- Titre ou description identiques sur toutes les pages (oubli du `generateMetadata`).
- Canonical manquant, relatif, ou qui pointe vers une autre page par erreur.
- Sitemap qui contient des URL en 404, en redirection ou en `noindex`.
- `noindex` laissé après la mise en production (hérité de la préproduction).
- `Disallow: /` laissé dans `robots.txt` après la mise en production.
- Contenu chargé uniquement en JavaScript ; liens sans `href`.
- Chaînes de redirections, redirections 302 là où il fallait une permanente.
- Images en `background-image` CSS pour du contenu qui devrait être indexé.
- Données structurées sans correspondance avec le contenu visible (risque d'action manuelle de Google).
- Site multi-domaine ou multi-sous-domaine sans canonical clair.
- Mesurer le trafic avec un outil qui bloque le suivi sans le savoir : la Search Console est la source de vérité de l'exploration.

## Outils de contrôle

- **Google Search Console** : couverture de l'indexation, inspection d'URL, sitemaps, Core Web Vitals, résultats enrichis. Bing Webmaster Tools en complément.
- `curl -sI` (codes, en-têtes, redirections), `curl -s | grep -iE '<title|canonical|robots|hreflang'`.
- Lighthouse (catégorie SEO : contrôles de base uniquement), Screaming Frog ou équivalent pour explorer tout le site.
- Test des résultats enrichis, Schema Markup Validator.

## Format de rapport

```
[BLOQUANT] La page /produits/laine-merinos renvoie noindex
Preuve : <meta name="robots" content="noindex"> dans le HTML initial (héritage préproduction, app/layout.tsx:48).
Impact : la page n'est pas indexée, 0 trafic organique.
Correctif : robots: { index: true, follow: true } dans metadata, et vérifier X-Robots-Tag côté hébergeur.
Vérification : curl -sI … | grep -i x-robots ; inspection d'URL dans la Search Console.
```

Terminer par ce qui n'a pas pu être vérifié (données Search Console, rendu réel de Googlebot, comportement des redirections en production).
