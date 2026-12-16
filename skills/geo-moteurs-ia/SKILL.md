---
name: geo-moteurs-ia
description: Rend un site lisible et citable par les moteurs de réponse IA (ChatGPT Search, Claude, Perplexity, Gemini, AI Overviews) : robots.txt par robot IA, rendu HTML, structure des contenus, données structurées, llms.txt, mesure. À utiliser pour le GEO / AEO, pour décider quels robots IA autoriser ou bloquer, ou pour auditer la visibilité d'un site dans les réponses générées.
---

# GEO : visibilité dans les moteurs de réponse IA

GEO (*generative engine optimization*) et AEO (*answer engine optimization*) désignent le travail qui rend un contenu **trouvable, lisible et citable** par les assistants qui répondent avec des sources. La base reste le SEO technique (`seo-frontend`) : un moteur IA qui cite le web s'appuie sur un index de recherche et sur des pages qu'un robot sait lire.

Règles de conduite :
- **Ne rien promettre** sur les citations : aucune méthode ne garantit d'être cité. Parler de pratiques qui rendent la citation possible.
- **Aucun effet prouvé n'est à inventer.** Les données publiques sur les fichiers `llms.txt` et les balises « pour l'IA » ne montrent pas d'effet mesurable (voir plus bas).
- Les noms de robots et leurs règles changent : les **vérifier dans la documentation de l'éditeur** (liens dans `references/robots-ia.md`) avant de modifier un `robots.txt`.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Procédure

1. **Décider d'une politique** par type de robot (voir ci-dessous) : tout autoriser, interdire l'entraînement mais autoriser la recherche, ou tout bloquer. C'est une décision du propriétaire du site, pas du développeur : la proposer, ne pas l'imposer.
2. **Vérifier l'accès réel** : `robots.txt`, mais aussi le CDN, le pare-feu applicatif et les extensions CMS, qui peuvent bloquer des robots avant que `robots.txt` soit lu.
3. **Vérifier la lisibilité** : le contenu est dans le HTML initial (`curl -s URL`), sans dépendre de JavaScript.
4. **Structurer** les pages pour être citées (réponse directe, titres, faits vérifiables).
5. **Mesurer** (journaux serveur, référents, requêtes de test).
6. Rapporter ce qui est vérifié et ce qui ne l'est pas.

## Trois familles de robots : ne pas les confondre

| Famille | Rôle | Exemples |
|---|---|---|
| **Entraînement** | Collecte pour entraîner des modèles | `GPTBot`, `ClaudeBot`, `CCBot`, `Meta-ExternalAgent` |
| **Recherche / index** | Construit l'index des réponses avec sources | `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot` |
| **Déclenché par l'utilisateur** | Charge une page quand quelqu'un le demande | `ChatGPT-User`, `Claude-User`, `Perplexity-User` |
| **Jetons de contrôle** (pas des robots) | Réglage d'usage dans `robots.txt` | `Google-Extended`, `Applebot-Extended` |

Points établis par les éditeurs :
- Chaque robot se règle **séparément** : bloquer `GPTBot` ne bloque pas `OAI-SearchBot`, et inversement. Même séparation chez Anthropic (`ClaudeBot`, `Claude-User`, `Claude-SearchBot`).
- Bloquer un robot de **recherche** peut réduire la visibilité du site dans les réponses de l'assistant concerné.
- OpenAI indique que, pour `ChatGPT-User`, les actions étant lancées par un utilisateur, les règles `robots.txt` **peuvent ne pas s'appliquer**. Ne pas compter sur `robots.txt` pour cette famille ; un blocage fiable passe par le pare-feu.
- `Google-Extended` est un jeton de contrôle sans robot propre : il règle l'usage pour Gemini et n'affecte **pas** l'indexation Google Search. Pour les fonctions IA de la recherche Google (AI Overviews, AI Mode), la règle est celle de `Googlebot` ; pour limiter l'affichage, utiliser `nosnippet`, `data-nosnippet`, `max-snippet` ou `noindex`.

## Exemples de `robots.txt`

Tout autoriser (par défaut sans fichier, mais l'écrire rend l'intention explicite) :

```txt
User-agent: *
Allow: /

Sitemap: https://exemple.fr/sitemap.xml
```

Autoriser la recherche et les réponses, refuser l'entraînement :

```txt
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /

Sitemap: https://exemple.fr/sitemap.xml
```

Pièges :
- Un `User-agent: *` suivi de `Disallow: /` bloque **tout**, robots IA compris.
- Un groupe `User-agent` spécifique **remplace** le groupe `*` pour ce robot : répéter les règles utiles dans chaque groupe.
- Le CDN peut injecter son propre `robots.txt` géré (par exemple la gestion des robots IA de Cloudflare) : si le fichier contient un bloc « managed », il écrase le vôtre. Vérifier le fichier **servi en production**, pas celui du dépôt.
- Des extensions WordPress (SEO, sécurité) écrivent des règles dans `robots.txt` : lire le résultat de `https://site/robots.txt`.
- Préproduction : bloquer par mot de passe, pas par `robots.txt` seul.

## Rendre le contenu lisible par un robot

- Le texte, les titres, les prix et les liens sont dans le **HTML serveur** (SSR, SSG). Beaucoup de robots IA n'exécutent pas JavaScript.
- Pas de contenu uniquement dans une image, une vidéo sans transcription, un PDF sans texte, une iframe ou un onglet chargé à la demande.
- Pas de mur de consentement ou de défi anti-robot qui masque le contenu à un simple `GET`.
- Pages rapides et en 200 : un robot qui reçoit des 403, 429 ou 5xx abandonne.
- URL canoniques stables, sitemap à jour avec de vraies dates `lastmod`.

## Écrire pour être cité

- **Réponse en premier** : la phrase qui répond à la question vient dans les premières lignes de la section, avant le détail.
- Un **titre par question** réelle (« Combien de temps dure la teinture d'une laine ? »), réponse courte juste en dessous.
- **Faits datés et vérifiables** : chiffres, dates, sources citées, auteur identifié, date de mise à jour visible. Un contenu qu'un lecteur peut contrôler est plus facile à citer.
- **Entités explicites** : nom de la marque, de la personne, de la ville et du métier écrits de la même façon partout (site, profils, données structurées).
- Tableaux et listes pour les comparaisons et les caractéristiques ; paragraphes courts, un sujet par paragraphe.
- Une page de profil ou « à propos » claire (qui, quoi, où, depuis quand), avec des liens vers les profils officiels (`sameAs`).
- Éviter le bourrage de mots-clés et les textes générés en masse sans valeur ajoutée.

## Données structurées

Utiles pour désambiguïser les entités, sans promesse de citation : voir `seo-frontend` (JSON-LD `Person`, `Organization`, `WebSite`, `Product`, `Article`, `BreadcrumbList`). Chaque donnée doit correspondre au contenu visible. Google indique que du balisage « spécial IA » n'est pas nécessaire à ses fonctions IA.

## `llms.txt`

Proposition de fichier Markdown à la racine qui décrit le site à un modèle.
- **Google Search ne l'utilise pas** pour ses fonctions IA, et dit que l'avoir n'aide ni ne nuit.
- Les études de grande échelle (300 000 domaines) ne montrent pas de lien mesurable avec la fréquence de citation ; très peu de requêtes de robots le sollicitent.
- Il est en revanche lu par certains **agents de code** pour de la documentation technique.

Décision : l'ajouter est **facultatif et sans risque** pour un site de documentation ou un dépôt ; ne pas le présenter comme un levier de visibilité. Contenu type :

```md
# Nom du site
> Une phrase de description.

## Pages principales
- [Services](https://exemple.fr/services): ce que je propose
- [Contact](https://exemple.fr/#contact): comment me joindre
```

## Autres fichiers d'identification

- `humans.txt` : crédits de l'équipe, **aucun effet** sur le référencement ni sur l'IA.
- `security.txt` (`/.well-known/security.txt`) : contact de sécurité, voir `securite-frontend`.
- Pas de balises `noai` ou `noimageai` comme protection : non standard, suivies de façon inégale.

## Mesurer

- **Journaux serveur** : compter les requêtes par user-agent (`GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `Claude-SearchBot`, `PerplexityBot`…) et leurs codes de réponse. Confirmer l'identité d'un robot par les plages IP que l'éditeur publie : un user-agent seul s'usurpe.
- **Référents** : visites venant de `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com` dans l'outil de mesure.
- **Requêtes de test** manuelles : poser dans chaque assistant 5 à 10 questions que poserait un client, noter si le site est cité, avec la date. Les réponses varient d'une exécution à l'autre : répéter, ne pas conclure sur un essai.
- **Search Console** et Bing Webmaster Tools restent la source de vérité de l'indexation.

## Format de rapport

```
[ÉLEVÉ] Les robots de recherche IA reçoivent un 403
Preuve : curl -sA "OAI-SearchBot/1.3" -I https://exemple.fr → 403 ; robots.txt n'interdit rien (règle pare-feu côté CDN).
Impact : le site ne peut pas être indexé pour les réponses de ChatGPT.
Correctif : autoriser OAI-SearchBot, Claude-SearchBot et PerplexityBot dans le pare-feu, selon la politique choisie.
Vérification : relancer la commande, puis suivre les requêtes dans les journaux.
```

Terminer par ce qui n'a pas pu être vérifié (comportement réel des robots, citations dans les assistants, règles du CDN).
