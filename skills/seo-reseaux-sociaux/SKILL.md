---
name: seo-reseaux-sociaux
description: Contrôle et implémente les aperçus de partage sur les réseaux sociaux et messageries (Open Graph, X / Twitter Cards, LinkedIn, Facebook, WhatsApp, Slack) : balises, dimensions et poids des images, génération d'images OG, métadonnées Next.js et WordPress, débogage du cache d'aperçu. À utiliser quand un lien partagé s'affiche sans image, avec la mauvaise image ou un mauvais titre.
---

# Référencement et aperçus sur les réseaux sociaux

Un lien partagé s'affiche grâce à des balises lues par le robot de la plateforme, **sans exécuter JavaScript** dans la plupart des cas. Open Graph n'est pas un facteur de classement ; il gouverne ce que voient les gens qui reçoivent le lien. Le SEO technique général est dans `seo-frontend`.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Balises minimales (dans le HTML initial)

```html
<meta property="og:type" content="website" />
<meta property="og:url" content="https://exemple.fr/page" />
<meta property="og:title" content="Titre de la page" />
<meta property="og:description" content="Une phrase, 100 à 160 caractères." />
<meta property="og:image" content="https://exemple.fr/images/og-cover.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Description de l'image" />
<meta property="og:locale" content="fr_FR" />
<meta property="og:site_name" content="Nom du site" />
<meta name="twitter:card" content="summary_large_image" />
```

- **URL d'image absolue** en HTTPS, publique (pas derrière une connexion, un mur anti-robot ou un `robots.txt` qui bloque le robot de la plateforme).
- `twitter:card` est nécessaire : sans `summary_large_image`, X affiche une petite carte. X retombe sur les balises Open Graph pour le titre, la description et l'image ; ne dupliquer `twitter:title` ou `twitter:image` que si l'on veut un contenu différent.
- `og:type` : `website` (accueil), `article` (avec `article:published_time`, `article:author`), `profile` (page de personne), `product` (boutique).
- Les balises sont **dans le HTML serveur** : un site rendu seulement côté client n'affiche pas d'aperçu.
- `og:url` égal à l'URL canonique.

## Images : dimensions et poids

| Plateforme | Recommandation | À retenir |
|---|---|---|
| Open Graph (base commune) | 1200 × 630 px, ratio 1,91:1 | Pratique par défaut, pas une règle du protocole. Sous 600 × 315 px, Facebook réduit à une vignette. |
| LinkedIn | 1200 × 627 px minimum, 1,91:1 | 5 Mo maximum d'après l'aide LinkedIn. |
| X (`summary_large_image`) | environ 1200 × 628 px | Ratio proche de 2:1 ; vérifier les limites actuelles de X dans sa documentation. |
| Facebook | 1200 × 630 px | |
| Slack, Discord, iMessage | 1200 × 630 px | |
| WhatsApp | 1200 × 630 px | Garder le fichier **léger** (idéalement sous 300 Ko) : un fichier trop lourd n'affiche pas d'aperçu. |

Règles de conception :
- **Zone de sécurité** : garder le texte et le visage dans le tiers central ; les plateformes recadrent différemment.
- Texte lisible en petit (aperçu de 300 px de large) : peu de mots, gros corps, fort contraste.
- Format PNG ou JPEG (WebP et AVIF ne sont pas pris en charge partout) ; sRGB ; poids raisonnable (< 300 Ko visé, < 1 Mo).
- Une image par page importante (produit, article) plutôt qu'une seule pour tout le site.
- Pas d'image qui contient seulement le logo sur fond uni : elle ne donne pas envie de cliquer.
- Texte alternatif (`og:image:alt`, `twitter:image:alt`).

## Next.js

```tsx
// app/layout.tsx
export const metadata: Metadata = {
  metadataBase: new URL("https://exemple.fr"),
  openGraph: {
    type: "website", locale: "fr_FR", siteName: "Marque",
    images: [{ url: "/images/og-cover.png", width: 1200, height: 630, alt: "…" }],
  },
  twitter: { card: "summary_large_image" },
};
```

- **Attention à l'héritage** : définir `openGraph` dans une page **remplace** l'objet entier du layout (fusion superficielle). Répéter `images`, `siteName`, `locale` dans la page, ou construire les objets à partir d'une constante partagée.
- Image générée par page : fichier `opengraph-image.tsx` (route) avec `ImageResponse`, taille `1200 × 630`, polices embarquées explicitement ; vérifier le rendu, les polices système n'y sont pas disponibles.
- `metadataBase` défini, sinon les URL d'image relatives échouent.

## WordPress

- Une seule extension écrit les balises (Yoast, Rank Math…) ; le thème ne doit pas dupliquer.
- Définir l'**image par défaut** du site et une image mise en avant par article ou produit de dimensions suffisantes (≥ 1200 px de large).
- Miniatures recadrées par WordPress : prévoir une taille d'image dédiée (`add_image_size( 'og', 1200, 630, true )`) pour que le recadrage soit prévisible.

## Mettre un lien sous test

1. **Voir ce que lit le robot** : `curl -s URL | grep -iE 'og:|twitter:'` (sans JavaScript).
2. **Tester l'image** : `curl -sI URL_IMAGE` → 200, `content-type: image/…`, poids, pas de redirection vers une page de connexion.
3. **Outils des plateformes** : débogueur de partage de Facebook, Post Inspector de LinkedIn. X n'a plus d'outil de validation public fiable : tester en publiant un brouillon ou via une publication de test.
4. **Cache** : les plateformes mettent l'aperçu en cache (de quelques heures à plusieurs jours). Après une correction, **forcer le rafraîchissement** avec l'outil de la plateforme, ou changer l'URL de l'image (`og-cover.png?v=2`, ou un nom de fichier versionné).
5. Messageries : le lien doit être **en clair** dans le message et le site répondre vite (< 3 s) ; un robot qui reçoit une redirection lente ou un 403 n'affiche rien.

## Autres signaux sociaux et d'identité

- **Profils** : mêmes nom, photo et description partout ; liens réciproques entre le site et les profils (`sameAs` en JSON-LD `Person` / `Organization`).
- **`rel="me"`** sur les liens vers les profils qui l'acceptent, pour la vérification (Mastodon notamment).
- **Boutons de partage** : liens simples (`<a href>` vers l'URL de partage), pas de widgets tiers qui chargent des traceurs sans consentement ; voir `securite-frontend` et `performance-frontend`.
- **Liens suivis** : paramètres `utm_*` hors du canonical ; ne pas les mettre dans `og:url`.
- **Icônes d'application** : `apple-touch-icon` 180 × 180, `favicon`, `manifest.webmanifest` (nom, couleurs, icônes 192 et 512 px).

## Pièges fréquents

- Image en `localhost`, en HTTP, ou en URL relative sans `metadataBase`.
- `og:image` qui pointe vers un fichier supprimé ou renommé.
- Image trop petite : carte réduite ou absente.
- Image trop lourde : aperçu absent sur WhatsApp.
- Titre et description identiques sur toutes les pages.
- Aperçu jamais mis à jour car le cache de la plateforme n'a pas été vidé.
- Robot de la plateforme bloqué par un pare-feu, une page de défi ou un mot de passe de préproduction.
- Texte important dans l'image uniquement, sans équivalent dans `og:description`.

## Format de rapport

```
[MOYEN] Aperçu LinkedIn sans image sur /boutique
Preuve : og:image → /images/boutique.webp (URL relative, format WebP), aucune metadataBase.
Impact : le lien partagé s'affiche sans visuel.
Correctif : metadataBase + image PNG 1200×630, absolue, sous 300 Ko.
Vérification : curl -s … | grep og:image ; Post Inspector de LinkedIn après nettoyage du cache.
```

Terminer par ce qui n'a pas pu être vérifié (rendu réel sur chaque plateforme, cache des aperçus).
