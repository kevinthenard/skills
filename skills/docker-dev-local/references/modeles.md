# Modèles : front-end sans framework sous Docker

À adapter. **Vérifier les versions d'images et d'outils avant de les figer** (les numéros ci-dessous sont des exemples, pas des recommandations à jour).

## compose.yaml : site statique avec outils de build

```yaml
name: mon-projet

services:
  web:
    image: nginx:1.27-alpine
    ports:
      - "127.0.0.1:${WEB_PORT:-8080}:80"
    volumes:
      - ./public:/usr/share/nginx/html:ro
      - ./docker/nginx.conf:/etc/nginx/conf.d/default.conf:ro
    read_only: true
    tmpfs:
      - /var/cache/nginx
      - /var/run
      - /tmp
    healthcheck:
      test: ["CMD", "wget", "-q", "--spider", "http://127.0.0.1/"]
      interval: 10s
      timeout: 3s
      retries: 5

  tools:
    build:
      context: .
      target: dev
    user: node
    command: npm run watch
    develop:
      watch:
        - action: sync
          path: ./src
          target: /app/src
        - action: rebuild
          path: package.json
        - action: rebuild
          path: package-lock.json
```

`npm run watch` écrit dans `public/` (Sass, bundle) ; nginx sert `public/`. Si `public/` est produit par `tools`, utiliser un volume nommé partagé ou un montage inscriptible côté `tools` pour la sortie uniquement.

## compose.yaml : serveur de développement avec rechargement (Vite, sans framework)

```yaml
name: mon-projet

services:
  dev:
    build:
      context: .
      target: dev
    user: node
    ports:
      - "127.0.0.1:${DEV_PORT:-5173}:5173"
    command: npm run dev -- --host 0.0.0.0
    environment:
      CHOKIDAR_USEPOLLING: "${USE_POLLING:-false}"
    develop:
      watch:
        - action: sync
          path: ./src
          target: /app/src
          ignore:
            - node_modules/
        - action: sync
          path: ./public
          target: /app/public
        - action: rebuild
          path: package.json
```

## Tests de bout en bout (profil séparé)

```yaml
  e2e:
    profiles: ["test"]
    image: mcr.microsoft.com/playwright:v1.XX.X-noble   # même version que @playwright/test
    working_dir: /work
    volumes:
      - ./:/work
      - /work/node_modules          # node_modules de l'image, pas de l'hôte
    environment:
      BASE_URL: http://web
    depends_on:
      web:
        condition: service_healthy
    command: npx playwright test
```

Lancer : `docker compose --profile test run --rm e2e`.

## Dockerfile à étapes

```dockerfile
# syntax=docker/dockerfile:1
FROM node:22-alpine AS base
WORKDIR /app
COPY package.json package-lock.json ./

FROM base AS dev
RUN --mount=type=cache,target=/root/.npm npm ci --no-audit --no-fund
COPY . .
USER node

FROM dev AS build
RUN npm run build

FROM nginx:1.27-alpine AS prod
COPY --from=build /app/dist /usr/share/nginx/html
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
```

## docker/nginx.conf (en-têtes proches de la production)

```nginx
server {
  listen 80;
  server_name _;
  root /usr/share/nginx/html;
  index index.html;

  gzip on;
  gzip_types text/css application/javascript application/json image/svg+xml;

  add_header X-Content-Type-Options "nosniff" always;
  add_header Referrer-Policy "strict-origin-when-cross-origin" always;
  add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
  # CSP : copier celle de la production et la tester ici.
  # add_header Content-Security-Policy "default-src 'self'" always;

  location / {
    try_files $uri $uri/ =404;
  }

  location ~* \.(?:css|js|woff2|png|jpg|jpeg|webp|avif|svg)$ {
    add_header Cache-Control "public, max-age=31536000, immutable";
    try_files $uri =404;
  }

  error_page 404 /404.html;
}
```

L'en-tête `Cache-Control` « immutable » ne convient qu'aux fichiers dont le nom change quand le contenu change (hachage). En développement, ne pas appliquer de cache long.

## .dockerignore

```
.git
node_modules
dist
playwright-report
test-results
.env
*.log
.DS_Store
```

## .env.example

```
WEB_PORT=8080
DEV_PORT=5173
USE_POLLING=false
```

## Makefile

```make
.PHONY: help setup up down logs shell lint test build clean clean-volumes
.DEFAULT_GOAL := help

help: ## Liste les commandes
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-16s %s\n", $$1, $$2}'

setup: ## Crée .env à partir de l'exemple
	@test -f .env || cp .env.example .env

up: setup ## Démarre l'environnement
	docker compose up -d --build

down: ## Arrête et supprime les conteneurs (volumes conservés)
	docker compose down

logs: ## Suit les journaux
	docker compose logs -f --tail=100

shell: ## Ouvre un shell dans l'outil de build
	docker compose run --rm tools sh

lint: ## Contrôles de qualité
	docker compose run --rm tools npm run lint

test: ## Tests de bout en bout
	docker compose --profile test run --rm e2e

build: ## Construit la version de production
	docker compose build --target prod

clean: ## Arrête et supprime conteneurs et réseaux (volumes conservés)
	docker compose down --remove-orphans

clean-volumes: ## Supprime aussi les volumes (confirmation demandée)
	@printf 'Supprimer les volumes de ce projet ? [o/N] ' && read r && [ "$$r" = "o" ] && docker compose down -v
```
