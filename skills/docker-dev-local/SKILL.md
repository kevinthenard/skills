---
name: docker-dev-local
description: Met en place et dépanne un environnement de développement local sous Docker pour un projet front-end sans framework (HTML, CSS, JavaScript ou TypeScript, Sass, bundler léger) : Compose, serveur statique nginx, outils Node en conteneur, rechargement à chaud, tests Playwright, Makefile, sécurité et performances. À utiliser pour créer un compose.yaml, dockeriser un site statique, corriger un problème de volumes ou de rechargement, ou aligner l'environnement local sur la production.
---

# Environnement de développement local sous Docker (front-end sans framework)

Objectif : **cloner, lancer une commande, ouvrir le site**, avec les mêmes versions d'outils pour tout le monde et sans rien installer d'autre que Docker. Ce skill couvre un front-end sans framework applicatif (HTML, CSS, JS ou TS, Sass, éventuellement un bundler léger comme esbuild ou Vite). Pour WordPress, voir `wordpress-woocommerce`.

Règles de conduite :
- **Lire l'existant d'abord** : `compose.yaml`, `Dockerfile`, `Makefile`, `.dockerignore`, `README`. Étendre plutôt que remplacer.
- **Ne jamais supprimer de volumes, d'images ni de conteneurs sans l'accord de la personne** : `docker compose down -v`, `docker system prune`, `docker volume rm` sont destructeurs. Utiliser `docker compose down` (sans `-v`) par défaut.
- **Ne jamais mettre de secret dans une image ou un dépôt** (`.env` ignoré, `.env.example` factice).
- Vérifier ce qui tourne réellement (`docker compose ps`, `docker compose logs`) avant de conclure qu'une configuration marche.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## 1. Choisir l'architecture

| Besoin | Solution | Services |
|---|---|---|
| Site statique sans outil de build | **nginx** qui sert le dossier du projet | `web` |
| Sass, TypeScript, bundle, minification | Conteneur **Node** qui lance l'outil en mode veille, plus nginx ou le serveur de l'outil | `tools` (+ `web`) |
| Rechargement du navigateur à chaque changement | Serveur de développement de l'outil (Vite ou esbuild `serve`), ou `browser-sync` | `dev` |
| Tests de bout en bout et accessibilité | Image **Playwright** officielle, en profil à part | `e2e` (profil `test`) |
| Contrôles qualité (lint, format) | Conteneur Node éphémère (`docker compose run --rm`) | `tools` |

Commencer par le plus simple. Un site de quelques pages n'a besoin que de nginx.

## 2. Structure type du dépôt

```
mon-projet/
├── compose.yaml
├── Dockerfile              # étapes : dev, build, prod (nginx)
├── .dockerignore
├── .env.example            # valeurs factices ; .env est ignoré par Git
├── Makefile                # make up, down, logs, lint, test, build
├── docker/
│   └── nginx.conf          # en-têtes et cache proches de la production
├── src/                    # sources
├── public/                 # fichiers servis tels quels
└── dist/                   # sortie de build (ignorée par Git)
```

Les modèles complets sont dans `references/modeles.md`.

## 3. `compose.yaml` : principes

- Pas de clé `version:` (obsolète dans la spécification Compose actuelle).
- **Lier les ports à `127.0.0.1`** : `"127.0.0.1:8080:80"`, pas `"8080:80"` (qui expose le service à tout le réseau local).
- **Versions d'images épinglées** (`node:22-alpine`, `nginx:1.27-alpine`, au minimum la version majeure) ; ne pas utiliser `latest`. Consulter la version LTS en cours avant de choisir.
- `healthcheck` sur les services dont d'autres dépendent, et `depends_on` avec `condition: service_healthy`.
- **Profils** (`profiles: ["test"]`) pour ne pas lancer les tests ou les outils lourds à chaque `up`.
- Utilisateur non root dans les conteneurs Node (`user: node` ou `USER node`) ; `read_only: true` et `tmpfs` quand c'est possible pour nginx.
- Jamais `privileged: true`, jamais de montage de `/var/run/docker.sock`.
- Variables dans `.env` (non versionné) et lues par `${VAR:-valeur_par_défaut}`.
- Un `name:` de projet explicite évite des collisions de réseaux et de volumes entre projets.

## 4. Fichiers locaux dans le conteneur : bind mount ou `watch`

Deux méthodes pour que les modifications du disque arrivent dans le conteneur :

| | Bind mount (`volumes: ./src:/app/src`) | Compose Watch (`develop.watch`) |
|---|---|---|
| Principe | Le dossier de l'hôte est monté tel quel | Compose copie les fichiers modifiés dans le conteneur |
| Atouts | Simple, instantané sous Linux | Règles fines (`ignore`, `sync`, `rebuild`), évite les lenteurs du partage de fichiers sur Mac et Windows |
| Limites | Lent sur Docker Desktop (Mac, Windows) pour beaucoup de fichiers ; droits de fichiers (UID) | Fonctionne pour les services construits avec `build`, pas pour une image seule (`image:`) ; nécessite Compose 2.22 ou plus |

À savoir :
- Un chemin à la fois dans `watch` **et** dans un bind mount n'est pas surveillé : choisir l'un ou l'autre par chemin.
- Pour `node_modules` : **ne jamais le monter depuis l'hôte** (binaires natifs d'un autre système). Le garder dans l'image ou dans un volume nommé, et l'exclure du `watch` (`ignore: [node_modules/]`).
- `watch` : action `sync` pour les sources, `rebuild` pour `package.json` et le lockfile.
- Lancer avec `docker compose up --watch` ou `docker compose watch`.

## 5. Rechargement à chaud dans Docker

Un serveur de développement dans un conteneur doit **écouter sur toutes les interfaces** du conteneur et le port doit être publié :
- Vite : `server: { host: true, port: 5173, watch: { usePolling: true } }` (le *polling* est nécessaire quand les événements de fichiers ne traversent pas le partage, typiquement sur Mac et Windows) ;
- esbuild : `--serve=0.0.0.0:8000`, `--watch` ;
- Sass : `sass --watch --poll src:public/css` si les événements ne remontent pas.

Le `polling` consomme du processeur : ne l'activer que si le rechargement ne marche pas sans.

## 6. Parité avec la production

- nginx de développement avec **les mêmes en-têtes** que la production : `Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` (voir `securite-frontend`). Une CSP absente en local cache des erreurs qui n'apparaîtront qu'en production.
- Types MIME, compression (gzip ou Brotli), cache (`Cache-Control` long pour les fichiers au nom haché, court pour le HTML) : voir `performance-frontend`.
- Page 404 personnalisée, redirections et `try_files` identiques.
- HTTPS local : facultatif pour un site statique ; nécessaire pour tester certaines API (service workers sur un autre hôte que `localhost`, cookies `Secure`). Utiliser un certificat local de développement et ne jamais le versionner.

## 7. Tests

- **Playwright** : utiliser l'image officielle de Microsoft dont la version correspond **exactement** à celle du paquet `@playwright/test` du projet ; sinon les navigateurs ne se trouvent pas. Mettre le service dans un profil `test`.
- Les tests ciblent le service `web` par son nom de service (`http://web`), pas `localhost`, dans le réseau Compose.
- Rapports et traces dans un dossier ignoré par Git (`playwright-report/`, `test-results/`) ; les récupérer par volume ou par `docker compose cp`.
- Accessibilité automatisée avec `@axe-core/playwright` : voir `accessibilite-react` et `accessibilite-rgaa` (la vérification automatique ne remplace pas l'audit).
- Compatibilité avec Edge : voir `compatibilite-navigateurs`.

## 8. Performances de build et d'image

- **`.dockerignore`** : `node_modules`, `dist`, `.git`, `.env`, rapports de test, caches. Un contexte de build lourd ralentit tout.
- Ordre des couches : copier `package.json` et le lockfile, **installer**, puis copier les sources. L'installation reste en cache tant que les dépendances ne changent pas.
- Installer avec `npm ci` (reproductible, utilise le lockfile).
- Cache de build : `RUN --mount=type=cache,target=/root/.npm npm ci`.
- Build en plusieurs étapes : `dev` (outils), `build` (compilation), `prod` (nginx qui ne contient que `dist/`).
- Sur Mac et Windows, garder les gros dossiers générés dans l'image ou un volume nommé, pas sur le partage de fichiers.

## 9. Makefile : points d'entrée uniques

Un `Makefile` évite de mémoriser les commandes (cibles usuelles : `setup`, `up`, `down`, `logs`, `shell`, `lint`, `test`, `build`, `clean`) :
- `clean` arrête et supprime les conteneurs **sans toucher aux volumes** ;
- `clean-volumes` demande une confirmation explicite avant de supprimer des données ;
- `make help` affiche les cibles documentées.

## 10. Dépannage

| Symptôme | Cause probable | Piste |
|---|---|---|
| Page inaccessible sur `localhost` | Serveur à l'écoute sur `127.0.0.1` dans le conteneur | `host: true` ou `0.0.0.0` ; vérifier le port publié (`docker compose ps`) |
| Modifications non prises en compte | Pas de partage ou événements non transmis | bind mount ou `watch` ; `polling` ; vérifier le chemin |
| `EACCES`, fichiers appartenant à root | UID du conteneur différent de celui de l'hôte | `user: "${UID:-1000}:${GID:-1000}"` ; ne pas lancer en root |
| Module natif introuvable ou erreur d'architecture | `node_modules` de l'hôte monté dans le conteneur | Retirer le montage ; réinstaller dans l'image |
| Port déjà utilisé | Autre service sur le même port | Changer le port hôte dans `.env` |
| Lenteur sur Mac | Partage de fichiers | `watch` à la place du bind mount ; volumes nommés |
| Build qui ne se met pas à jour | Cache de couches | `docker compose build --no-cache <service>` (sans toucher aux volumes) |
| Tests Playwright : navigateur introuvable | Version de l'image différente de celle du paquet | Aligner les deux versions |
| `docker compose watch` sans effet | Service sans `build`, ou chemin aussi monté | Ajouter `build:` ; retirer le bind mount du chemin |
| Disque plein | Images et caches accumulés | `docker system df` pour voir ; **demander avant** tout `prune` |

## 11. Liste de contrôle avant de livrer

- [ ] `docker compose up` depuis un clone propre fonctionne, avec le seul `.env.example` copié en `.env`.
- [ ] Ports liés à `127.0.0.1`, images épinglées, utilisateur non root.
- [ ] `.dockerignore`, `.gitignore` (`.env`, `dist`, `node_modules`, rapports) à jour.
- [ ] Aucun secret dans l'image, le dépôt ou le `README`.
- [ ] Rechargement et build testés.
- [ ] En-têtes de sécurité alignés sur la production.
- [ ] `README` : prérequis, commandes, ports, comment lancer les tests.
- [ ] Les commandes de nettoyage ne suppriment pas de données par défaut.

## Format de rapport

```
[MOYEN] Le service web est exposé sur tout le réseau local
Preuve : compose.yaml:8, ports: "8080:80".
Impact : toute machine du réseau (café, coworking) atteint le serveur de développement.
Correctif : "127.0.0.1:8080:80".
Vérification : docker compose ps montre 127.0.0.1:8080->80/tcp.
```

Terminer par ce qui n'a pas pu être vérifié (comportement sur Mac ou Windows, versions d'images disponibles, parité exacte avec la production).
