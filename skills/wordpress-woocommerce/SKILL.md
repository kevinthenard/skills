---
name: wordpress-woocommerce
description: Développer, sécuriser et maintenir un site WordPress / WooCommerce (thème, plugin, blocs Gutenberg, contenu scripté, WP-CLI, Docker local, SEO, RGPD, performance). À utiliser pour écrire du PHP WordPress, modifier un thème ou un plugin, générer des pages, auditer un site ou une boutique, ou préparer une mise en production.
---

# WordPress et WooCommerce

Guide de travail pour un site WordPress ou une boutique WooCommerce, issu de projets réels : un thème de boutique (PHP 8.2, MariaDB 10.11, Docker, contenu Gutenberg généré par scripts) et un plugin open source (espace de noms PHP, interface TypeScript, tests Jest et Playwright).

Règle d'or : **lire le projet avant d'écrire**. Chaque dépôt WordPress a ses conventions (préfixes, indentation, ce qui est versionné). Lire `AGENTS.md`, `README`, `.gitignore` et un fichier voisin de celui qu'on modifie, puis **suivre ce fichier** plutôt qu'une règle générale.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## 1. Cadrer avant d'agir

| Question | Pourquoi |
|---|---|
| Que versionne le dépôt ? | Souvent seulement le thème et les scripts. Le cœur, les médias, la base, `.env` et les logs ne se commitent pas. |
| Où est la source de vérité d'une page ? | La base de données, ou un script qui la génère ? Modifier le mauvais endroit est sans effet ou écrasé. |
| Quel extension gère le SEO, le cache, la sécurité ? | Éviter deux acteurs qui écrivent les mêmes balises ou les mêmes règles. |
| Site local, préproduction ou production ? | Ne jamais lancer de script d'écriture sur la production sans l'avoir décidé. |

## 2. Thème et plugin : conventions

- **Tout est préfixé** : fonctions (`louv_…`, `ktio_…`), options, hooks personnalisés, classes CSS (BEM préfixé), noms de transients. Ou un espace de noms PHP pour un plugin (`KevinThenard\ImageOptimizer`).
- Pas de logique dans les gabarits : fonctions et classes dans `inc/` ou `src/`, gabarits en affichage.
- **Crochets, pas de modification du cœur ni des plugins tiers** : `add_action`, `add_filter`, thème enfant ou thème autonome.
- Un fragment non filtrable (en-tête, pied de page d'un thème tiers) se capture avec `ob_start()` / `ob_get_clean()` puis se corrige par un filtre maison ; le commenter, c'est un arbitrage.
- **Commentaires en français qui expliquent le pourquoi**, jamais le quoi.
- `functions.php` charge des fichiers thématiques ; il ne contient pas toute la logique.
- Vérification minimale quand aucun linter n'existe : `php -l fichier.php`, puis le rendu réel (`curl`).
- Plugin distribuable : en-tête de plugin complet, `Text Domain`, `uninstall.php` qui nettoie ses options, aucune écriture en dehors de ce qu'il annonce.

## 3. Sécurité (point le plus important)

Chaque donnée entrante est **non fiable** ; chaque sortie est **échappée au dernier moment**.

| Besoin | À utiliser |
|---|---|
| Sortie HTML texte | `esc_html()` ; traductions : `esc_html__()`, `esc_html_e()` |
| Attribut HTML | `esc_attr()` |
| URL (href, src) | `esc_url()` (affichage), `esc_url_raw()` (stockage ou requête) |
| HTML limité autorisé | `wp_kses_post()` ou `wp_kses()` avec une liste explicite |
| JSON dans un script | `wp_json_encode()` ; `wp_add_inline_script()` plutôt que `echo <script>` |
| Entrée texte | `sanitize_text_field()`, `sanitize_email()`, `absint()`, `sanitize_key()` |
| SQL | `$wpdb->prepare()` **toujours**, jamais de concaténation |
| Formulaire ou action | **nonce** (`wp_nonce_field`, `check_admin_referer`, `check_ajax_referer`) **et** contrôle de droits |
| Droit | `current_user_can( 'manage_options' )` (ou la capacité précise), vérifié **côté serveur** |
| Route REST | `permission_callback` **obligatoire** et réel, jamais `__return_true` pour une écriture |
| Envoi de fichier | `wp_handle_upload`, types MIME limités, jamais d'exécution dans `uploads/` |

À éviter : `extract()`, `eval`, `unserialize()` sur une donnée utilisateur, `$_REQUEST` (préférer `$_POST` ou `$_GET` ciblés), `wp_ajax_nopriv_*` sans raison et sans nonce, `file_get_contents` sur une URL fournie par l'utilisateur (SSRF : passer par `wp_safe_remote_get`).

Durcissement du site :
- **Vérifier l'intégrité** : `wp core verify-checksums` et `wp plugin verify-checksums --all`. Un fichier PHP inconnu dans `wp-admin`, `wp-includes` ou `uploads` est une alerte.
- **Rechercher des portes dérobées** (fichiers à noms trompeurs, code obfusqué, `eval(base64_decode(`, `shell_exec`) et ne **jamais** exécuter, commiter ni déployer un fichier suspect : le signaler au propriétaire, qui doit le supprimer et changer ses secrets.
- Mettre à jour le cœur, les plugins et le thème ; supprimer les plugins inactifs, `readme.html`, `license.txt`.
- `DISALLOW_FILE_EDIT` à `true` dans `wp-config.php`, `wp-config.php` hors du dépôt, clés et sels uniques, préfixe de table non nécessairement changé mais jamais `admin` comme identifiant.
- Pas de listing de répertoires, pas de PHP exécutable dans `uploads/`, pas d'accès public à `.env`, `.git`, sauvegardes `.sql`, `debug.log`.
- En-têtes HTTP (CSP, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`) : voir `securite-frontend`. Les poser côté serveur ou par un filtre `send_headers`, et tester le checkout et l'admin avant de les durcir.
- Pas d'énumération d'utilisateurs (`?author=1`, `/wp-json/wp/v2/users`) si le site n'en a pas besoin ; limiter les tentatives de connexion.

## 4. Contenu Gutenberg et pages scriptées

Quand un site génère ses pages par scripts (modèle utile pour un site reproductible) :
- **Source des textes séparée de la construction des blocs** : dictionnaires de textes (tableaux PHP), constructeurs de blocs (`louv_heading()`, `louv_columns()`…), un script par page.
- **Scripts idempotents** : n'écrire que si le contenu diffère, sauvegarder une révision avant d'écraser, pouvoir relancer sans dégât.
- **Garde-fou local** au début de chaque script (`home_url()` doit être l'hôte local), pour ne jamais écrire en production par erreur.
- Après avoir modifié un dictionnaire, **relancer le script** : le fichier seul ne change pas la page.
- Une page produite par script reste **éditable à la main** dans l'administration ; le dire clairement dans la documentation.
- Un seul `h1` par page, sections nommées (`aria-labelledby`), images avec `alt` : voir `accessibilite-react` et `accessibilite-rgaa`.
- Ne jamais modifier la base à la main : passer par l'API WordPress (`wp_insert_post`, `update_post_meta`).

## 5. WooCommerce

- Personnaliser par **crochets** (`woocommerce_*`) et par **surcharge de gabarits** dans le thème (`woocommerce/…`) ; noter la version du gabarit surchargé et le revoir après chaque mise à jour de WooCommerce (Statut > Système signale les gabarits périmés).
- Utiliser les API WooCommerce (`wc_get_product`, `WC_Order`, `wc_get_price_to_display`) plutôt que des requêtes SQL sur `wp_posts` ; avec le stockage des commandes haute performance (HPOS), les commandes ne sont plus des articles.
- **Prix, taxes, stock** : ne jamais recalculer à la main ; `get_price()` n'est pas le prix affiché TTC.
- **Paiement** : le site ne manipule jamais de numéro de carte ; tout passe par la passerelle. Ne jamais journaliser de données de paiement ni de jeton.
- Tester le **tunnel complet** (panier, commande, e-mails, paiement en mode test) après toute modification de thème ou d'extension. Un courriel de commande qui n'arrive plus est un bug de production.
- Taxonomies et pages sans valeur (panier, compte, remerciement, résultats de filtres) : `noindex`, hors sitemap.
- Produits : fiches avec `Product` et `Offer` en JSON-LD, variantes gérées par la page parente, produit épuisé conservé (voir `seo-frontend`).
- Évènements de commande envoyés **côté serveur** quand c'est possible ; ne pas ajouter de suivi publicitaire par défaut.

## 6. RGPD, cookies et mesure d'audience

- Une mesure d'audience peut être **exemptée de consentement** par la CNIL si elle est strictement statistique : finalité limitée à l'éditeur, pas de suivi individuel, pas de croisement, traceur de 13 mois maximum, données conservées 25 mois maximum, information claire et moyen simple de s'opposer.
- Matomo auto-hébergé, réglé ainsi : IP tronquée, pas d'identifiant utilisateur, pas de suivi e-commerce, pas de cartes de chaleur ni d'enregistrement de session, paramètres sensibles exclus (`key`, `token`, `email`, `_wpnonce`), pas de suivi des comptes d'administration. **Tout ajout de ces fonctions sort de l'exemption.**
- **Un seul traceur soumis à consentement fait tomber l'exemption** pour le reste : vérifier les extensions (Site Kit, Jetpack, pixels de réseaux sociaux, suivi de visiteurs d'un outil e-mail) et les désactiver.
- Page de confidentialité qui informe et propose l'**opposition** (formulaire officiel de Matomo en iframe, via un shortcode).
- Le thème n'ajoute pas de fonctions de suivi : chaque ajout se discute.
- Formulaires : ne collecter que le nécessaire, mentionner la finalité ; cases d'abonnement non pré-cochées.
- Les mentions légales (éditeur, hébergeur) et les politiques de vente sont des **pages à écrire**, à partir des informations du propriétaire ; ne jamais inventer d'adresse, de numéro d'immatriculation ni d'identité.

## 7. Performance

- Mesurer d'abord (`performance-frontend`) : Lighthouse, Search Console (Core Web Vitals), temps de réponse serveur.
- **Requêtes** : `WP_Query` avec `no_found_rows => true` si pas de pagination, `fields => 'ids'` si seuls les identifiants servent, `posts_per_page` borné ; jamais de requête dans une boucle (N+1) ; `update_post_meta_cache` et `update_post_term_cache` désactivés quand ils ne servent pas.
- **Cache objet** (transients, `wp_cache_get/set`) pour ce qui coûte cher ; invalider à la modification.
- Scripts et styles : `wp_enqueue_*` avec versions, `defer` ou `async` (`strategy`), chargés **seulement sur les pages concernées** (`is_product()`, `is_cart()`…) ; supprimer les scripts WooCommerce sur les pages qui n'en ont pas besoin, avec prudence.
- Images : WebP ou AVIF, dimensions déclarées, `srcset`, `loading="lazy"` sous la ligne de flottaison, pas d'image d'origine de plusieurs Mo ; voir `kt-image-optimizer`.
- Désactiver `wp-embed`, emojis, `xmlrpc.php` s'ils ne servent pas.
- Base : surveiller `autoload` des options, révisions illimitées, transients expirés, journaux d'extensions.

## 8. SEO et fichiers de découverte

- Une seule extension (ou le thème, en l'absence d'extension) écrit les balises, le JSON-LD, le sitemap et `robots.txt` : vérifier qui agit avant de modifier (`louv_has_seo_plugin()` dans l'exemple).
- Les fichiers `robots.txt`, `humans.txt`, `llms.txt` générés à la volée n'existent pas sur disque : lire le fichier **servi**.
- Redirections : `CSV ancienne;nouvelle;code`, testées avant la bascule. **Un fichier de redirections vide n'est pas un plan de migration.**
- Voir `seo-frontend`, `seo-reseaux-sociaux` et `geo-moteurs-ia`.

## 9. Environnement local (Docker)

- `docker compose up -d`, WP-CLI en conteneur (`docker compose run --rm wp-cli …`), Adminer ou phpMyAdmin pour la base, un capteur de courriels (Mailpit) pour tester les envois.
- Les scripts et le plugin sont montés en volume ; on édite sur le disque hôte, pas dans le conteneur.
- Ne jamais commiter `.env`, dumps SQL, médias, logs. Un `.env.example` avec des valeurs factices suffit.
- Commandes WP-CLI utiles : `wp core version`, `wp plugin list --update=available`, `wp option get siteurl`, `wp cache flush`, `wp rewrite flush`, `wp cron event list`, `wp search-replace ancien nouveau --dry-run` (toujours `--dry-run` d'abord, sauvegarde avant).
- **Internationalisation** : textes avec `__()` / `_x()` et un `Text Domain`, `load_plugin_textdomain()` ou `load_theme_textdomain()` appelé réellement ; un thème monolingue sans traduction filtre ses chaînes en dur de façon documentée.

## 10. Interagir avec la production : en faire le moins possible

Une rafale de requêtes vers un hébergeur mutualisé peut **faire bannir l'adresse IP** de la personne, y compris pour l'administration. Règles :
- Se demander si une seule requête ou un seul calcul suffit.
- Pour lire ou corriger des données (médias, options, contenus), préférer **une requête SQL** (phpMyAdmin) à des centaines d'appels HTTP ou REST.
- Jamais de boucle ni de `Promise.all` sur des centaines d'URL ; si c'est inévitable : lots de quelques unités, pause entre les lots, arrêt dès un 403 ou 429.
- Ne pas tester un chemin de production par `HEAD` en série : échantillonner.
- Prévenir le propriétaire avant toute action en écriture sur la production, et préparer le retour arrière (sauvegarde, révision).

## 11. Mise en production : liste de contrôle

- [ ] Sauvegarde de la base et des fichiers, restauration testée.
- [ ] Mises à jour appliquées en préproduction d'abord ; tunnel de commande testé.
- [ ] `robots.txt` sans `Disallow: /` hérité de la préproduction ; pas de `noindex` global restant.
- [ ] HTTPS partout, redirections cohérentes (www ou non, slash final).
- [ ] Un seul outil de mesure ; page de confidentialité avec le moyen d'opposition.
- [ ] Mentions légales et politiques à jour ; aucune donnée inventée.
- [ ] `wp core verify-checksums` propre ; aucun fichier suspect.
- [ ] Courriels transactionnels reçus (commande, mot de passe perdu, contact).
- [ ] Core Web Vitals mesurés sur les gabarits principaux.
- [ ] Redirections de migration testées, sitemap soumis.

## Format de rapport

```
[CRITIQUE] Route REST d'écriture sans contrôle de droits
Preuve : register_rest_route(...) avec 'permission_callback' => '__return_true' (inc/api.php:42).
Impact : n'importe quel visiteur peut modifier l'option ktio_settings.
Correctif : permission_callback vérifiant current_user_can('manage_options') et un nonce REST.
Vérification : requête sans authentification → 401 ou 403.
```

Terminer par ce qui n'a pas pu être vérifié (production, données réelles, extensions tierces, configuration du serveur).
