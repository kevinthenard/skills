---
name: kt-image-optimizer
description: Use when changing this WordPress image optimizer, its Docker environment, migration safety, media UI, or tests.
---

# KT Image Optimizer Project Skill

## Project shape

- WordPress plugin PHP lives in `plugin/kt-image-optimizer/`, namespace `KevinThenard\ImageOptimizer`, option/function prefix `ktio_`, and text domain `kt-image-optimizer`.
- The admin UI uses native WordPress screens. TypeScript source/tests are in `admin-ui/` with a Next.js toolchain. Keep frontend behavior authored in TypeScript; WordPress only serves the compiled media-library action and does not need Node/Next at runtime.
- JSON translation catalogs are in `plugin/kt-image-optimizer/languages/`; the site WordPress locale is the default, with a user-selected French/English override.
- Docker Compose creates a local WordPress environment. Never connect this project workflow to production.

## Data integrity and security

- Validate capabilities, nonces, actual MIME, upload paths, and every filesystem operation.
- Preserve attachment IDs and GUIDs. Do not use blind SQL replacements, especially on serialized data.
- Keep image originals by default. A failed conversion must leave the original attachment accessible.
- Static theme-template image processing is a separate explicit opt-in. Back up the original first, create only smaller WebP siblings, and never rewrite theme PHP automatically.
- Theme backups must live in a persistent directory outside the web document root. If that cannot be verified and written, do not modify the original image.
- Stage and verify generated images before updating attachment metadata. Back up recoverable migration state; do not claim SQL and filesystem operations are one atomic transaction.
- Only scan database-referenced attachments for optimization. A file missing from the database is not proof that it is unused.
- No automatic telemetry, remote requests, IP capture, referrer capture, or public-facing advertising.
- `make clean` must not remove Docker volumes. `tests/e2e/run.sh` owns a unique disposable Compose project and may remove only that test project.

## UI and accessibility

- Preserve WordPress-native navigation and controls. Use semantic headings, explicit labels, fieldsets/legends, visible focus, keyboard access, and `aria-current="page"` for current navigation links.
- Keep CSS selectors prefixed with `ktio-` and follow BEM; do not style global WordPress admin elements.
- Author credits link externally only on a deliberate click. The site URL may be included as the UTM source, never sent automatically.

## Validation

- `make frontend-test` runs Jest and enforces 100% branch, function, line and statement coverage for the TypeScript app/helpers.
- `tests/e2e/run.sh` exercises disposable Docker WordPress/Apache over HTTP and Chromium using Playwright, including Axe checks scoped to plugin screens; it cleans its own isolated containers/volumes.
- `make local-upload-test` is an explicitly invoked browser test for the persistent local WordPress site; it creates/deletes only its uniquely named disposable attachment and must never target production.
- `make local-canvas-benchmark` intentionally leaves optimized output attachments for user inspection; only `make local-canvas-benchmark-clean` removes recorded benchmark IDs/files. It reads the workspace fixture folder read-only.
- `make lint` checks PHP syntax and shell scripts; `make test` also requires the local WordPress stack to be installed and running.
- `npm run build` in `admin-ui/` regenerates the static Next.js assets and typed media-library script. Do not hand-edit generated files.
- Report exactly which tests ran and any capability-dependent or destructive scenarios that remain untested.

## Conduite

- Avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).
- Pour l'accessibilité de l'interface d'administration, voir `accessibilite-rgaa` et `accessibilite-react` ; pour la sécurité du plugin, `securite-frontend`.
