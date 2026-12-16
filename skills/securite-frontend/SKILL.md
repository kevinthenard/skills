---
name: securite-frontend
description: Revoit et durcit la sécurité d'un front-end web (React, Next.js, WordPress headless) : XSS, CSP, en-têtes HTTP, secrets, authentification, routes serveur, scripts tiers, dépendances. À utiliser pour une revue de sécurité, avant une mise en production, pour écrire une route API ou un formulaire de contact, ou pour configurer les headers de next.config.
---

# Sécurité front-end

Objectif : trouver et corriger les failles réalistes d'un front moderne (SPA, SSR, Next.js) et de ses routes serveur, sans verser dans la paranoïa. Chaque recommandation est classée par gravité et assortie d'un correctif concret.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## Procédure

1. **Cartographier** : où entre une donnée (formulaire, URL, CMS, API, cookie), où elle est affichée, quels secrets existent, quels scripts tiers tournent, quelles routes serveur sont exposées.
2. **Dérouler la checklist** ci-dessous, par ordre de gravité.
3. **Prouver** : pour chaque défaut, un exemple d'exploitation concret en une ligne, sinon c'est une opinion.
4. **Corriger** par le changement le plus petit qui supprime la classe de défaut. Préférer une règle structurelle (en-tête, helper, wrapper) à une rustine par page.
5. **Vérifier** : relancer la commande ou le test qui montrait le défaut ; `npm audit`, build, test des en-têtes.

Ne jamais tester sur une production qui n'est pas celle de l'utilisateur. Ne jamais lancer de scan intrusif sans autorisation écrite. Ne jamais exécuter ni committer d'échantillon de malware : un fichier suspect (webshell, backdoor) se lit comme du texte, se met en quarantaine hors dépôt et hors racine web.

## Gravité

| Niveau | Exemples |
|---|---|
| **Critique** | Secret exposé dans le bundle ou le dépôt ; route d'écriture sans authentification ; XSS stocké ; contournement d'authentification. |
| **Élevé** | XSS réfléchi ; absence de contrôle d'accès sur une action serveur ; injection SQL ; CSRF sur une action sensible ; SSRF. |
| **Moyen** | CSP absente sur un site avec scripts inline ; cookies sans `HttpOnly`/`SameSite` ; limitation de débit absente sur un formulaire public. |
| **Faible** | En-têtes de durcissement manquants ; fuite de version ; dépendance vulnérable non atteignable. |

## 1. XSS et injection côté client

- React échappe le texte par défaut. Le risque vient de : `dangerouslySetInnerHTML`, `innerHTML`, `document.write`, `href`/`src` contrôlés par l'utilisateur (`javascript:`), `eval`, `new Function`, `setTimeout(chaîne)`, injection dans un `<style>` ou un attribut `style`.
- **`dangerouslySetInnerHTML` avec du HTML qui ne vient pas de vous** (CMS, WooCommerce, Markdown, commentaires) : assainir côté serveur avec **DOMPurify** (ou `sanitize-html`) et une liste blanche de balises. Jamais de regex.
- **JSON-LD et scripts de données** : `JSON.stringify` ne suffit pas, car `</script>` ferme le bloc. Échapper `<` :

  ```tsx
  <script
    type="application/ld+json"
    dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replace(/</g, "\\u003c") }}
  />
  ```
- **URLs dynamiques** : n'accepter que `https:` et `http:` (et `mailto:`, `tel:` si besoin), via `new URL()` et une liste blanche de protocoles ; rejeter `javascript:`, `data:`, `vbscript:`.
- **Redirections** (`?redirect=`, `?next=`) : n'autoriser que les chemins relatifs commençant par un seul `/` (rejeter `//host` et `/\host`) ou une liste blanche de domaines.
- **Liens externes avec `target="_blank"`** : `rel="noopener noreferrer"`.
- **`postMessage`** : toujours vérifier `event.origin` et préciser l'origine cible à l'envoi (jamais `"*"` pour une donnée sensible).
- **`<iframe>` tiers** : `sandbox`, `referrerpolicy`, `allow` minimal, `loading="lazy"`.

## 2. Content Security Policy (CSP)

La CSP est la défense en profondeur la plus utile contre le XSS. Sur un site avec des scripts inline (script de thème anti-flash, Matomo, JSON-LD), un `script-src 'self'` seul **casse** ces scripts : il faut des **nonces** ou des hash.

Démarche :
1. Déployer d'abord en **`Content-Security-Policy-Report-Only`** avec `report-to` / `report-uri`, observer les violations.
2. Inventorier les origines réelles : analytics, polices, images, captcha (ex. Cloudflare Turnstile), iframes, API.
3. Passer en mode bloquant.

Base de départ stricte pour un site Next.js :

```
default-src 'self';
script-src 'self' 'nonce-<nonce>' 'strict-dynamic';
style-src 'self' 'nonce-<nonce>';
img-src 'self' data: https:;
font-src 'self';
connect-src 'self' https://stats.example.org;
frame-src https://challenges.cloudflare.com;
frame-ancestors 'none';
base-uri 'self';
form-action 'self';
object-src 'none';
upgrade-insecure-requests
```

Points propres à Next.js (vérifier la doc **de la version installée** dans `node_modules/next/dist/docs/`, les conventions changent entre versions) :
- Le nonce se génère par requête (dans le middleware, nommé **`proxy`** à partir de Next 16) et se transmet dans un en-tête de requête ; Next l'applique à ses propres scripts. Les pages doivent alors être rendues dynamiquement, ce qui coûte du cache : arbitrer.
- `<Script nonce={nonce}>` pour les scripts tiers ; pas de `'unsafe-inline'` dans `script-src`.
- Site statique (`output: "export"`) : pas de middleware, donc pas de nonce par requête. Utiliser des hash (`'sha256-…'`) pour les scripts inline connus, ou une CSP posée par l'hébergeur / CDN.
- `style-src 'unsafe-inline'` est un compromis courant et moins dangereux que pour les scripts ; le documenter plutôt que le cacher.

## 3. En-têtes HTTP de durcissement

À poser une fois pour tout le site (`headers()` dans `next.config`), pas page par page :

```ts
async headers() {
  return [{
    source: "/:path*",
    headers: [
      { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" },
      { key: "X-Content-Type-Options", value: "nosniff" },
      { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
      { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=(), payment=(), usb=()" },
      { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
      { key: "X-Frame-Options", value: "DENY" }, // redondant avec frame-ancestors, utile pour les vieux navigateurs
    ],
  }];
}
```

| En-tête | Rôle | Remarque |
|---|---|---|
| `Strict-Transport-Security` | Force HTTPS | Ajouter `preload` seulement après avoir vérifié que **tous** les sous-domaines sont en HTTPS. Souvent déjà posé par l'hébergeur : tester avant de dupliquer. |
| `X-Content-Type-Options: nosniff` | Bloque le sniffing de type MIME | Sans coût. |
| `Referrer-Policy` | Limite les fuites d'URL | `strict-origin-when-cross-origin` est le bon défaut. |
| `Permissions-Policy` | Désactive les API navigateur inutiles | Lister seulement celles qu'on n'utilise pas. |
| `frame-ancestors` (CSP) ou `X-Frame-Options` | Anti-clickjacking | Un panneau d'administration : `DENY`. |
| `X-Robots-Tag: noindex, nofollow` | Garde l'admin hors des moteurs | Ce n'est **pas** une protection d'accès. |
| `Cross-Origin-Opener-Policy` | Isole la fenêtre | Casse certains flux OAuth en popup : tester. |

Tester : `curl -sI https://site | grep -iE 'strict|content-security|x-content|referrer|permissions|x-frame'`, ou securityheaders.com et Mozilla Observatory.

Gravité : l'absence de CSP sur un site qui exécute des scripts inline ou tiers est un défaut **moyen** ; l'absence des autres en-têtes est un défaut **faible**, à regrouper dans une seule correction avant la prochaine mise en production.

## 4. Secrets et configuration

- Toute variable préfixée **`NEXT_PUBLIC_`** (ou `VITE_`, `REACT_APP_`) est **publique**, embarquée dans le JavaScript. Y mettre une clé de service, un secret Stripe, une clé WooCommerce, un token d'API est une faille critique.
- Les modules qui lisent des secrets commencent par `import "server-only"` : une importation depuis un composant client casse alors le build au lieu de fuiter.
- `.env*` dans `.gitignore`, avec un `.env.example` sans valeur réelle. Vérifier l'historique : `git log -p -S'SECRET' -- .` ; un secret déjà commité est **compromis**, il faut le révoquer, pas seulement le supprimer.
- Valider les variables au démarrage (zod ou équivalent) : échec explicite si un secret manque, pas de valeur par défaut silencieuse.
- Ne jamais logger de jeton, de cookie, d'email complet ou de corps de requête.
- Clés tierces côté client (carte, analytics) : restreindre par domaine d'origine et par API chez le fournisseur.

## 5. Routes serveur, Server Actions, API

Modèle à suivre pour une route publique (exemple : formulaire de contact) :

1. **Limiter la taille** avant de lire le corps (`Content-Length` borné, par exemple 16 Ko) → `413`.
2. **Vérifier le `Content-Type`** attendu → `415`.
3. **Limiter le débit** par IP, avec l'IP **hachée** (HMAC avec un secret) pour ne pas stocker de donnée personnelle, fenêtre glissante, réponse `429` avec `Retry-After`. Prévoir le nettoyage des anciennes lignes.
4. **Vérifier un captcha côté serveur** (Turnstile, hCaptcha) : le jeton se valide auprès du fournisseur avec le secret, et on contrôle le `hostname` renvoyé.
5. **Valider et normaliser** chaque champ (type, longueur, format) avec un schéma ; ne jamais faire confiance à la validation du navigateur.
6. **Neutraliser l'injection d'en-têtes d'email** : rejeter les retours à la ligne dans le sujet, le nom, l'email.
7. **Répondre sans détails internes** (pas de stack trace, pas de message SQL), code HTTP exact.
8. Échecs fermés : si le secret de captcha est absent, répondre `503`, jamais « laisser passer ».

Pour toutes les routes et actions privées :
- **Authentification et autorisation sur chaque entrée** : page, route et action serveur, sans exception. Un helper unique (`requireUser()`) appelé en première ligne. Un contrôle dans le layout seul ne suffit pas : un layout n'est pas réexécuté à chaque navigation côté client et ne protège ni les actions serveur ni les routes API.
- **Liste blanche d'identifiants** pour les comptes autorisés (e-mails admin), et exiger `email_verified`.
- Comparer les secrets avec `crypto.timingSafeEqual` (longueurs égales vérifiées avant).
- **CSRF** : les Server Actions Next.js vérifient l'origine ; les **Route Handlers** (`route.ts`) non. Pour un `POST` qui modifie un état avec un cookie de session : vérifier `Origin`/`Host`, `SameSite=Lax` ou `Strict`, ou jeton CSRF.
- **Cookies de session** : `HttpOnly`, `Secure`, `SameSite=Lax` (ou `Strict`), durée limitée. Aucun jeton d'authentification dans `localStorage` (lisible par tout XSS). `localStorage` convient pour une préférence non sensible (thème).
- **Raccourcis de développement** (connexion de test, mock) : désactivés en production **par défaut**, et il faut deux drapeaux explicites pour les activer avec de vraies données.
- **SQL** : requêtes paramétrées uniquement (tagged template `sql\`…\`` de `@vercel/postgres`, `$1` de `pg`), jamais de concaténation.
- **SSRF** : ne pas récupérer une URL fournie par l'utilisateur côté serveur sans liste blanche d'hôtes et blocage des adresses privées.
- **Appels vers un back-end tiers fragile** (WooCommerce, hébergement mutualisé) : sérialiser les appels, espacer, mettre en cache, gérer le `429` et le `403` ; un pare-feu peut bannir l'IP du serveur.

## 6. Scripts tiers et vie privée

- Chaque script tiers (analytics, widget, chat, pixel) est du code qui s'exécute avec les droits de la page. Le justifier, le charger en différé (`strategy="lazyOnload"` ou `"afterInteractive"`), le restreindre par CSP.
- **SRI** (`integrity` + `crossorigin`) pour les scripts statiques servis par un CDN ; impossible pour un script qui change (Matomo auto-hébergé : le servir depuis son propre domaine).
- Préférer l'auto-hébergement des polices et bibliothèques ; éviter les CDN publics pour du code.
- Mesure d'audience : en France, un outil de mesure peut être exempté de consentement s'il respecte les conditions de la CNIL (finalité limitée à la mesure, pas de recoupement, durées limitées, anonymisation, opposition possible). Vérifier la configuration de l'outil avant d'affirmer l'exemption. Éviter de multiplier les outils qui font la même chose.
- Paramètres d'URL sensibles à exclure du suivi (token, email, nom) : la liste d'exclusion d'un outil doit rester à jour.

## 7. Dépendances et chaîne d'approvisionnement

- **Verrouiller** : `package-lock.json` commité, `npm ci` en CI, versions exactes pour les dépendances critiques (framework, auth, base de données).
- `npm audit --omit=dev` : trier par **atteignabilité** (la fonction vulnérable est-elle appelée ?) et par exposition (build seulement vs runtime).
- Relire les diffs de lockfile : un paquet nouveau ou un `resolved` qui change d'hôte est suspect. Surveiller les scripts `postinstall`.
- Dependabot ou Renovate, avec regroupement ; CI qui échoue sur une vulnérabilité haute atteignable.
- Supprimer les dépendances inutiles : chaque paquet est une surface d'attaque.
- Un framework dont l'API a changé (Next.js, Auth.js) : lire le journal de sécurité de la version installée.

## 8. Hygiène du dépôt et du poste

- Ne jamais committer : `.env*`, clés privées, dumps SQL, exports de clients, archives `.zip` de livraison, sauvegardes, logs, fichiers de test avec données réelles.
- Dossiers `_to_delete/`, `tmp/`, `BAK/`, `*.patch` à la racine : à ignorer ou supprimer, car ils finissent par contenir des données sensibles.
- Un échantillon de malware, un webshell ou un fichier d'attaque capturé pour analyse n'est **jamais** dans la racine web, ni dans un dépôt, ni dans un projet synchronisé.
- Activer l'authentification à deux facteurs sur GitHub, l'hébergeur, le registre npm et le DNS.

## 9. WordPress / WooCommerce utilisé comme back-end

- Clés API WooCommerce : jamais dans le navigateur ; un seul module serveur les lit, avec les droits minimaux (lecture seule si possible).
- Désactiver XML-RPC, limiter l'API REST aux routes nécessaires, bloquer l'énumération des utilisateurs (`/?author=1`, `/wp-json/wp/v2/users`).
- Masquer `wp-login.php` ou l'entourer d'une limitation de tentatives et d'une 2FA ; supprimer les comptes inutilisés.
- Mises à jour du cœur, des thèmes et des extensions ; supprimer les extensions inactives. Surveiller les fichiers PHP inattendus dans `wp-content/uploads` (aucun fichier `.php` ne doit s'y trouver).

## Format de rapport

```
[ÉLEVÉ] XSS stocké via la description produit
Fichier : src/components/ProductDescription.tsx:42
Preuve : une description contenant <img src=x onerror=…> s'exécute à l'affichage.
Correctif : assainir côté serveur avec DOMPurify (liste blanche p, ul, li, strong, em, a[href]).
Vérification : test unitaire sur la fonction d'assainissement + essai manuel de la charge.
```

Terminer par : ce qui a été vérifié, ce qui ne l'a pas été (code non lu, service tiers, infrastructure), et l'ordre de correction recommandé.
