---
name: squelette-projet-front-end
description: Initialise le squelette d'un projet front-end sans framework applicatif : arborescence, fichiers de découverte (robots.txt, humans.txt, security.txt, llms.txt, sitemap), manifest, .editorconfig, .gitignore, README, AGENTS.md, .env.example, en-têtes et métadonnées de base. À utiliser au démarrage d'un nouveau site ou pour compléter un projet existant à qui il manque ces fichiers.
---

# Squelette de projet front-end

Ce skill fournit des **fichiers prêts à copier** dans `assets/`. Les règles de fond sont dans les skills dédiés : ici on pose la base, on ne les répète pas.

Règles impératives :
- **Aucune valeur inventée.** Nom, e-mail, adresse, URL, identité, dates : tout ce qui est personnel ou propre au projet reste en `[à compléter]` tant que la personne ne l'a pas donné. Les domaines d'exemple sont `example.com`.
- **Ne jamais écraser un fichier existant** : lire l'existant, proposer la différence, fusionner.
- Adapter au projet : retirer ce qui ne sert pas (un site sans formulaire n'a pas besoin de `.env.example`).
- Un fichier public (`robots.txt`, `humans.txt`, `security.txt`) est lisible par tout le monde : ne rien y mettre de confidentiel.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## 1. Arborescence recommandée

```
mon-projet/
├── public/                     # servi tel quel à la racine du site
│   ├── .well-known/
│   │   └── security.txt        # RFC 9116
│   ├── robots.txt
│   ├── humans.txt
│   ├── llms.txt                # facultatif
│   ├── manifest.webmanifest
│   ├── favicon.ico, icon.svg, apple-touch-icon.png
│   └── og-image.png            # 1200 × 630
├── src/
│   ├── index.html
│   ├── css/ (ou scss/)
│   ├── js/ (ou ts/)
│   └── images/
├── tests/                      # Playwright, axe
├── docker/                     # voir docker-dev-local
├── .editorconfig
├── .gitignore
├── .env.example
├── AGENTS.md
├── README.md
├── LICENSE
└── package.json
```

`sitemap.xml` est généré au build quand les URLs sont nombreuses, écrit à la main sinon ; il est servi à la racine.

## 2. Fichiers fournis dans `assets/`

| Fichier | Rôle | Skill associé |
|---|---|---|
| `robots.txt` | Politique d'exploration, dont les robots d'IA | `seo-frontend`, `geo-moteurs-ia` |
| `humans.txt` | Crédits de l'équipe et des outils | `seo-frontend` |
| `security.txt` | Contact pour signaler une faille (RFC 9116) | `securite-frontend` |
| `llms.txt` | Résumé du site pour les moteurs d'IA (facultatif, non reconnu par Google) | `geo-moteurs-ia` |
| `manifest.webmanifest` | Nom, icônes, couleurs | `seo-reseaux-sociaux` |
| `head-minimal.html` | `<head>` de base : encodage, viewport, titre, description, canonique, Open Graph, icônes | `seo-frontend`, `seo-reseaux-sociaux`, `accessibilite-wcag` |
| `.editorconfig` | Indentation et fins de ligne communes | `qualite-code-frontend` |
| `.gitignore` | Fichiers à ne pas versionner | `securite-frontend` |
| `.env.example` | Variables d'environnement factices | `docker-dev-local` |
| `README.md` | Modèle de documentation du projet | |
| `AGENTS.md` | Consignes pour les assistants de code | `ai-ignore` |

Copier le fichier utile, remplacer chaque `[à compléter]`, et supprimer les lignes d'aide.

## 3. Procédure d'initialisation

1. **Lire l'existant** : arborescence, `package.json`, fichiers déjà présents. Ne créer que ce qui manque.
2. **Demander les informations** nécessaires, en une seule fois : nom du projet, URL de production, langue, contact de sécurité, règles pour les robots d'IA (autoriser l'entraînement : oui ou non), licence. Sans réponse, laisser `[à compléter]` et le signaler dans le rapport.
3. Copier les fichiers d'`assets/` aux bons emplacements (`public/` pour les fichiers publics, racine pour le reste).
4. Compléter `head-minimal.html` et vérifier qu'il n'y a ni titre ni description en doublon.
5. Créer `package.json` seulement si le projet a des outils (Sass, TypeScript, lint) ; ne pas ajouter de dépendance sans besoin ; installer avec versions épinglées via le lockfile.
6. Ajouter les contrôles : EditorConfig, linter, formateur ; voir `qualite-code-frontend`.
7. Si le développement se fait sous Docker : voir `docker-dev-local`.
8. **Vérifier** : chaque fichier public répond en 200 avec le bon type MIME ; `robots.txt` référence le sitemap ; la page se charge sans erreur dans la console ; aucun secret versionné (`git status`).

## 4. Points d'attention par fichier

**`robots.txt`**
- Il **demande** aux robots de ne pas explorer ; ce n'est pas un contrôle d'accès. Ne jamais y lister des chemins secrets (ils deviennent publics).
- Ne pas bloquer le CSS et le JS nécessaires au rendu.
- Ne pas confondre refuser l'entraînement d'une IA et refuser d'être cité dans ses réponses : voir `geo-moteurs-ia` (`references/robots-ia.md`). Chaque choix est une décision du propriétaire du site.
- Indiquer l'URL du sitemap (absolue).

**`security.txt`** (RFC 9116)
- Champs obligatoires : `Contact` et `Expires` (date de fin de validité, au maximum environ un an, à renouveler).
- Servir à `/.well-known/security.txt` en HTTPS. Ne mettre qu'un contact que la personne a choisi de publier.

**`humans.txt`**
- Facultatif et purement informatif. N'y mettre que ce que la personne accepte de rendre public (pas d'adresse personnelle ni de téléphone sans accord).

**`llms.txt`**
- Facultatif, format Markdown : titre, résumé, liens vers les pages importantes. Pas d'effet garanti sur les moteurs d'IA, et Google ne l'utilise pas.

**`manifest.webmanifest`**
- Icônes en 192 et 512 px au minimum, `theme_color` et `background_color` cohérentes avec la charte, `lang`, `start_url`.

**`.gitignore`**
- Toujours : `.env`, `node_modules`, `dist`, journaux, rapports de test, fichiers d'éditeur et de système. Jamais de clés, dumps, certificats privés.
- Si un secret a déjà été versionné : le retirer ne suffit pas, **le révoquer** et en créer un nouveau.

**`AGENTS.md`**
- Commandes de test et de build, conventions, zones à ne pas modifier (`@ai-ignore`), règles de sécurité. Rien de secret : le fichier est versionné.

## 5. Liste de contrôle

- [ ] Aucun `[à compléter]` restant dans un fichier publié (sinon, le dire dans le rapport).
- [ ] `robots.txt`, `sitemap.xml`, `security.txt`, `manifest.webmanifest` répondent en 200.
- [ ] `<html lang>`, `<title>`, `meta description`, canonique, Open Graph renseignés une seule fois.
- [ ] Icônes aux bonnes tailles, image de partage 1200 × 630.
- [ ] `.gitignore` couvre `.env`, dépendances et sorties de build.
- [ ] `README` explique prérequis, installation, commandes, déploiement.
- [ ] Licence choisie par la personne (ne pas en imposer une).

## Format de rapport

```
[MOYEN] security.txt sans date d'expiration
Preuve : public/.well-known/security.txt, champ Expires absent.
Impact : fichier non conforme à la RFC 9116, ignoré par certains outils.
Correctif : ajouter Expires: [date à compléter, au plus un an].
Vérification : le fichier contient Contact et Expires.
```

Terminer par la liste des `[à compléter]` laissés et par ce qui n'a pas pu être vérifié (réponse du serveur en production, rendu des aperçus de partage).
