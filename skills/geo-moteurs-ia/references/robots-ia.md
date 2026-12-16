# Robots et jetons IA : référence

**À vérifier avant usage** : cette liste date de décembre 2026. Les éditeurs ajoutent et renomment des robots. Contrôler la documentation officielle de chaque éditeur avant de modifier un `robots.txt`.

| Éditeur | Jeton `robots.txt` | Famille | Remarque |
|---|---|---|---|
| OpenAI | `GPTBot` | Entraînement | Réglé séparément de la recherche. |
| OpenAI | `OAI-SearchBot` | Recherche | Résultats de recherche de ChatGPT. Le bloquer retire le site des réponses de la recherche ChatGPT. Délai d'environ 24 h après une modification de `robots.txt`. |
| OpenAI | `ChatGPT-User` | Déclenché par l'utilisateur | OpenAI indique que `robots.txt` peut ne pas s'appliquer. |
| OpenAI | `OAI-AdsBot` | Publicité | Ne visite que les pages soumises comme annonces. |
| Anthropic | `ClaudeBot` | Entraînement | Bloquer exclut le contenu futur des jeux d'entraînement. |
| Anthropic | `Claude-SearchBot` | Recherche | Le bloquer peut réduire la visibilité dans les résultats de recherche de Claude. |
| Anthropic | `Claude-User` | Déclenché par l'utilisateur | Le bloquer empêche la récupération de pages sur demande. |
| Perplexity | `PerplexityBot` | Recherche / index | |
| Perplexity | `Perplexity-User` | Déclenché par l'utilisateur | Peut ignorer `robots.txt`. |
| Google | `Googlebot` | Recherche | Contrôle aussi AI Overviews et AI Mode (pas de réglage séparé dans `robots.txt`). |
| Google | `Google-Extended` | Jeton de contrôle | Pas un robot : règle l'usage pour Gemini, sans effet sur Google Search. |
| Apple | `Applebot-Extended` | Jeton de contrôle | Règle l'usage du contenu exploré par Applebot pour l'IA d'Apple. |
| Meta | `Meta-ExternalAgent` | Entraînement | |
| Common Crawl | `CCBot` | Collecte pour jeux de données publics | Source de données d'entraînement de nombreux modèles. |

## Documentation officielle

- OpenAI : https://developers.openai.com/api/docs/bots (plages IP publiées pour `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`).
- Anthropic : https://support.claude.com/en/articles/8896518 (prise en charge de `Crawl-delay`).
- Perplexity : https://docs.perplexity.ai/guides/bots
- Google : documentation des « crawlers et récupérateurs » de Google Search Central.
- Apple : https://support.apple.com/en-us/119829

## Tester

```bash
# robots.txt réellement servi (CDN compris)
curl -s https://exemple.fr/robots.txt

# réponse du site à un user-agent de robot (ne prouve pas que le vrai robot passe : il vient d'autres IP)
curl -sI -A "Mozilla/5.0 (compatible; OAI-SearchBot/1.3; +https://openai.com/searchbot)" https://exemple.fr/
curl -sI -A "ClaudeBot" https://exemple.fr/
```

Un pare-feu qui filtre par IP ou par signature de robot peut répondre autrement au vrai robot qu'à `curl` : confirmer dans les journaux.
