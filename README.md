# skills

Skills d'agent (format `SKILL.md`) pour le développement front-end : accessibilité, sécurité, qualité de code, performance, SEO, GEO, RGPD, Docker et WordPress. Pensés pour Claude Code, Cursor, Codex et les autres agents compatibles avec le format ouvert Agent Skills.

Rédigés en français, par [Kevin Thenard](https://kevin.thenard.fr), à partir de projets réels (React, TypeScript, Next.js, WordPress / WooCommerce).

## Skills disponibles

| Skill | Rôle |
|---|---|
| [`accessibilite-rgaa`](skills/accessibilite-rgaa) | Audit et référence **RGAA 4.1.2** : 106 critères, 258 tests, correspondance WCAG, rapport par critère. |
| [`accessibilite-wcag`](skills/accessibilite-wcag) | **WCAG 2.2** A et AA : 86 critères, les 9 nouveautés de la 2.2, méthode de contrôle. |
| [`accessibilite-react`](skills/accessibilite-react) | Développer des composants React / TypeScript / Web Components accessibles, avec Design System, `jsx-a11y`, clavier et focus. |
| [`securite-frontend`](skills/securite-frontend) | XSS, CSP, en-têtes HTTP, secrets, routes serveur, scripts tiers, dépendances. |
| [`qualite-code-frontend`](skills/qualite-code-frontend) | TypeScript, React, SCSS BEM, tests, lint, hygiène du dépôt, Git, revue de code. |
| [`performance-frontend`](skills/performance-frontend) | Core Web Vitals, bundle, images, polices, scripts tiers, cache, budget de performance. |
| [`seo-frontend`](skills/seo-frontend) | SEO technique : metadata API, canonical, indexation, données structurées, redirections. |
| [`seo-reseaux-sociaux`](skills/seo-reseaux-sociaux) | Aperçus de partage : Open Graph, X / Twitter Cards, LinkedIn, images, cache des plateformes. |
| [`geo-moteurs-ia`](skills/geo-moteurs-ia) | Visibilité dans les moteurs de réponse IA : robots IA dans `robots.txt`, lisibilité, contenu citable, `llms.txt`, mesure. |
| [`wordpress-woocommerce`](skills/wordpress-woocommerce) | WordPress et WooCommerce : thème, plugin, sécurité, contenu Gutenberg scripté, RGPD, performance, mise en production. |
| [`compatibilite-navigateurs`](skills/compatibilite-navigateurs) | Compatibilité navigateurs en environnement d'entreprise : versions et canaux **Edge**, Baseline, browserslist, WebView2, transitions de version, rapport. |
| [`rgpd-global`](skills/rgpd-global) | RGPD pour le développement : bases légales, minimisation, durées, droits, cookies et mesure d'audience, sous-traitants, violations. Pas un avis juridique. |
| [`docker-dev-local`](skills/docker-dev-local) | Environnement de développement local sous Docker pour un front-end sans framework : Compose, nginx, outils Node, rechargement, tests. |
| [`squelette-projet-front-end`](skills/squelette-projet-front-end) | Squelette d'un nouveau projet : arborescence, `robots.txt`, `humans.txt`, `security.txt`, `llms.txt`, manifest, `.editorconfig`, `.gitignore`, `README`, `AGENTS.md`. |
| [`ai-ignore`](skills/ai-ignore) | Directives `@ai-ignore-start`, `@ai-ignore-end`, `@ai-ignore-entire-file` : zones que l'agent ne modifie pas. |

Chaque skill est autonome. Ils se renvoient les uns aux autres quand c'est utile (par exemple, `accessibilite-react` s'appuie sur `accessibilite-rgaa` pour les numéros de critères).

## Installation

Avec la CLI [skills](https://skills.sh) :

```bash
npx skills add kevinthenard/skills
```

La commande propose de choisir les skills et les agents cibles ; `npx skills add --help` liste les options (installation d'un seul skill, installation globale, etc.).

Copie manuelle dans un projet, pour Claude Code :

```bash
mkdir -p .claude/skills
cp -r skills/accessibilite-rgaa .claude/skills/
```

Installation pour tous vos projets : copier dans `~/.claude/skills/`.

## Structure

```
skills/
├── <nom-du-skill>/
│   ├── SKILL.md          # frontmatter (name, description) + instructions
│   └── references/       # fichiers chargés à la demande (facultatif)
```

Le champ `name` du frontmatter est identique au nom du dossier (minuscules, chiffres, tirets, sans accent).

## Sources et licences

- Code et textes : licence MIT, voir [`LICENSE`](LICENSE).
- `accessibilite-rgaa/references/` est généré à partir du référentiel officiel **RGAA 4.1.2** de la DINUM, publié sous [Licence ouverte Etalab 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) : <https://accessibilite.numerique.gouv.fr>.
- `accessibilite-wcag/references/` reprend la liste des critères de succès des [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (W3C), reformulée.

Ces skills guident le travail ; ils ne remplacent ni un audit réalisé par une personne qualifiée, ni un avis juridique. Un skill ne permet jamais d'affirmer qu'un site est « conforme » sans audit complet.
