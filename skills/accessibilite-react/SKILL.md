---
name: accessibilite-react
description: Concevoir et modifier des interfaces React, TypeScript et Web Components accessibles en s'appuyant sur le Design System du projet, ESLint avec eslint-plugin-jsx-a11y, le DOM rendu, le clavier et le focus. À utiliser lors de changements d'UI, de formulaires, de navigation, de modales ou de composants interactifs.
---

# Composants accessibles : React, TypeScript, Web Components

Guide de **développement et de vérification** des interfaces. Il complète `accessibilite-rgaa` (référentiel et audit par critère) et `accessibilite-wcag` (critères WCAG 2.2). Pour retrouver le numéro d'un critère, ouvrir ces skills ; ne jamais le citer de mémoire.

Ce skill n'est pas un audit exhaustif. **Ne jamais annoncer une conformité globale, un taux de conformité ou une certification** sur la seule base du code, d'ESLint ou d'un outil automatique : dire précisément ce qui a été vérifié.

Référence de départ : RGAA 4.1.2. Si le projet impose une autre version (par exemple RGAA 5 lorsqu'elle sera publiée), l'identifier et l'utiliser explicitement. Ne pas présenter une recommandation WCAG supplémentaire comme une exigence RGAA sans vérifier la correspondance.

## 1. Lire le contexte avant de modifier

- Lire les instructions du dépôt (`AGENTS.md`, `CONTRIBUTING.md`, README), `package.json`, les configurations ESLint, les composants voisins et les tests pertinents.
- Respecter les zones protégées par la directive `@ai-ignore` (voir le skill `ai-ignore`).
- Identifier le gestionnaire de paquets, les scripts et les versions **réellement installées**.
- Chercher les composants, wrappers, hooks, tokens, exemples et documentations internes avant de créer une solution.
- Limiter la recherche et les modifications au périmètre utile. Pas de refonte globale, pas de dépendance ajoutée sans nécessité.
- Ne jamais inventer une API, une prop, un import, un comportement ou un résultat de test.
- Si un comportement métier ou un contexte essentiel manque, poser la question ; avancer sur les points indépendants.

## 2. Privilégier le Design System existant

Repérer d'abord ce que le projet utilise réellement (`package.json`, imports, dossier `components/ui`, fichier `components.json`) avant de supposer un nom. Pistes de recherche : système de design d'organisation interne, DSFR (`@codegouvfr/react-dsfr`), shadcn/ui (Radix UI), React Aria, Headless UI, MUI, Chakra UI, Carbon, Fluent UI, composants web maison. Ces noms sont des pistes : vérifier les paquets et intégrations réels, sans supposer qu'ils sont interchangeables.

Ordre de décision :

1. Réutiliser un composant ou un wrapper du projet qui répond au besoin.
2. Utiliser un composant adapté selon les conventions locales.
3. Utiliser du HTML natif quand le Design System ne couvre pas le besoin.
4. Créer un composant spécifique seulement si nécessaire, avec un comportement accessible documenté.

Pour chaque composant retenu :

- Vérifier l'API **de la version installée** et les possibilités de personnalisation documentées.
- Contrôler dans le **DOM rendu** : sémantique, nom accessible, états, clavier, focus.
- Vérifier que libellés, descriptions, références d'identifiants et attributs ARIA atteignent bien les éléments utiles.
- **Web Components** : vérifier le Shadow DOM, les limites des références entre arbres (`aria-labelledby`, `for` ne traversent pas une racine d'ombre) et l'exposition à l'arbre d'accessibilité.
- Ne pas considérer un composant comme accessible parce qu'il appartient au Design System.
- Préférer une correction locale par l'API publique ou un wrapper compatible ; éviter les manipulations fragiles du DOM interne.
- Si le composant empêche une correction : documenter le défaut, proposer une alternative accessible cohérente, le signaler à l'équipe qui le maintient.
- Ne pas remplacer un composant uniquement pour satisfaire une règle de lint mal configurée.
- Ne pas ajouter une nouvelle bibliothèque d'UI quand une solution adaptée existe déjà.

### Tailwind CSS (cas fréquent) et autres systèmes

**Tailwind CSS** est un moteur de classes utilitaires, pas un système de composants : il ne garantit **aucune** accessibilité. Chaque classe est un choix de style que le développeur doit contrôler.

| Besoin | Pratique |
|---|---|
| Focus visible | `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-<couleur>` (ou `ring`). Jamais de suppression du contour sans remplacement visible. |
| Supprimer le contour par défaut | Tailwind v4 : `outline-none` supprime vraiment le contour ; `outline-hidden` le masque sauf en mode contraste élevé (forced colors), ce que l'ancien `outline-none` de la v3 faisait. Lors d'une migration v3 → v4, remplacer `outline-none` par `outline-hidden` et ajouter un style de focus visible. |
| Texte réservé aux lecteurs d'écran | `sr-only` (annule avec `not-sr-only`). Pour un bouton-icône : `<span class="sr-only">Fermer</span>` ou `aria-label`. Pas `hidden` ni `invisible`, qui retirent aussi le texte de l'arbre d'accessibilité. |
| Animation | `motion-safe:` pour n'animer que si l'utilisateur ne demande pas de réduction, ou `motion-reduce:` pour la couper (`motion-reduce:transition-none motion-reduce:animate-none`). |
| Mode contraste élevé | variante `forced-colors:` pour ajuster bordures et icônes qui disparaissent (`forced-colors:border`). |
| États ARIA | variantes `aria-expanded:`, `aria-selected:`, `aria-current:`, `aria-disabled:`, ou `data-[state=open]:` : le style doit **suivre** l'attribut, pas l'inverse. |
| Cibles tactiles et souris | Au moins 24 × 24 px (WCAG 2.2, 2.5.8) : `size-6` = 24 px, `min-h-6 min-w-6` ; viser 44 px (`size-11`) pour les contrôles principaux. |
| Taille du texte | Unités relatives (`text-sm`, `text-base`) ; éviter les tailles arbitraires en pixels (`text-[11px]`) qui ne suivent pas le réglage du navigateur, et les hauteurs fixes qui coupent le texte agrandi. |
| Survol | Dans Tailwind v4, `hover:` ne s'applique que sur les appareils qui gèrent le survol. Ne jamais cacher une information ou une action **uniquement** derrière `hover:` ; doubler par `focus-visible:` et `group-focus-within:`. |
| Désactivé | `disabled:` s'applique à l'attribut `disabled` ; `pointer-events-none` n'empêche pas l'activation au clavier. |
| Contraste | Les palettes par défaut ne garantissent rien (par exemple un gris clair sur fond blanc échoue facilement). Calculer chaque couple de couleurs : 4,5:1 (texte), 3:1 (grand texte, composants d'interface). |
| Liens et boutons | Un lien ne se distingue pas par la seule couleur (`underline`), et son état focus est visible. |
| Ordre visuel | `order-*`, `flex-row-reverse`, `absolute` changent l'ordre à l'écran sans changer l'ordre du DOM : le focus suit le DOM. Garder les deux cohérents. |

Avec **shadcn/ui** (composants copiés dans le projet, construits sur Radix UI) : le code est le vôtre, donc la responsabilité aussi. Après chaque ajout ou mise à jour d'un composant (`components/ui/*`), contrôler le DOM rendu, les libellés des boutons-icônes, le focus des modales et des menus, et ne pas retirer les attributs ARIA que Radix pose. Headless UI, Radix et React Aria gèrent clavier et focus ; **le style et les libellés restent à vérifier**.

**Material Design** (Google) et **Vitamin** (système de design de Decathlon) sont des pistes de référence plutôt que des garanties : Material fournit des principes d'accessibilité et des composants, Vitamin des composants CSS et des jetons de design (paquet `@vtmn/css`). La version actuelle de Vitamin ne reçoit plus que des correctifs : vérifier son état avant de l'adopter sur un nouveau projet. Dans les deux cas, appliquer la même règle : contrôler le DOM rendu, le nom accessible, le clavier et le contraste dans **votre** thème, pas dans la démonstration de l'éditeur.

## 3. Sémantique HTML et ARIA

- Éléments natifs d'abord : `button` pour une action, `a` avec `href` pour une navigation.
- Donner aux boutons un `type` explicite, notamment `type="button"` hors soumission.
- Pas de `div` ou `span` cliquables. Si un composant personnalisé est inévitable, implémenter tout son contrat sémantique **et** clavier.
- Structurer par régions : `main`, `nav`, `header`, `footer` ; distinguer les régions similaires par un nom (`aria-label`, `aria-labelledby`).
- Titres selon la structure du contenu, jamais choisis pour leur apparence.
- `ul` / `ol` pour les listes, `table` pour les données tabulaires.
- ARIA uniquement quand nécessaire. **Un `role` n'ajoute aucun comportement clavier.**
- Vérifier rôles, attributs autorisés, valeurs et états ; synchroniser ces états avec l'interface.
- Vérifier l'existence et l'**unicité** des identifiants référencés par `aria-labelledby`, `aria-describedby`, `aria-controls`.
- En React, générer les identifiants avec `useId` (stable, compatible SSR), pas avec un compteur ni `Math.random()`.
- Pas de contenu focalisable dans un sous-arbre `aria-hidden="true"`.
- Le nom accessible d'un contrôle reprend son **libellé visible** ; éviter les `aria-label` qui le remplacent sans raison.
- Respecter la langue de la page et signaler les changements de langue pertinents (`lang`).

## 4. Clavier et gestion du focus

- Toute fonctionnalité accessible au clavier, sans dépendance exclusive à la souris, au survol, au glisser-déposer ou au tactile.
- `Tab` et `Maj+Tab` pour naviguer ; `Entrée`, `Espace`, flèches et `Échap` selon le composant et son motif documenté.
- Préserver les comportements natifs. Éviter les gestionnaires clavier redondants et les doubles activations.
- Ordre de focus logique ; **jamais de `tabindex` positif**.
- Focus clairement visible, suffisamment contrasté, non masqué par un élément fixe (en-tête sticky, bandeau).
- Ne jamais supprimer l'outline sans indicateur équivalent.
- `tabindex="-1"` seulement pour un focus programmatique justifié.
- Ne pas déplacer le focus de façon inattendue, ni à chaque rendu React.
- Quand l'élément actif est supprimé ou remplacé, replacer le focus sur une cible logique.
- Prévoir un lien d'évitement vers le contenu principal si nécessaire.
- **SPA et App Router** : après une navigation côté client, mettre à jour le titre de page et déplacer le focus (ou annoncer la navigation) selon le fonctionnement du projet.

## 5. Formulaires et messages d'erreur

- Chaque champ a un libellé **visible et programmatique** ; un `placeholder` ne remplace pas un `label`.
- Regrouper les champs liés avec `fieldset` / `legend` quand c'est pertinent.
- Donner les formats attendus, contraintes et instructions **avant** la saisie.
- Signaler les champs obligatoires de façon compréhensible et programmatique (`required`, ou `aria-required`).
- Types de champs et valeurs `autocomplete` pertinents pour les données personnelles.
- Associer aides et erreurs aux champs (`aria-describedby`).
- `aria-invalid` quand le champ est effectivement invalide, selon la stratégie de validation.
- Expliquer l'erreur **et** comment la corriger ; jamais par la couleur ou une icône seules.
- Conserver les valeurs saisies après un échec.
- Après une soumission invalide : erreurs repérables (synthèse liée aux champs et/ou focus logique selon le parcours).
- Annoncer les résultats asynchrones utiles sans répéter chaque message ni chaque frappe.
- Ne pas désactiver systématiquement le bouton d'envoi sans permettre de comprendre ce qui manque.

## 6. Composants interactifs et mises à jour dynamiques

### Dialogues et modales
- Privilégier le composant du Design System ; sinon, évaluer `<dialog>` natif ou un motif éprouvé.
- Nom accessible, description si utile.
- À l'ouverture : focus sur une cible adaptée au contenu.
- Vraie modale : empêcher l'interaction avec l'arrière-plan (`inert`) et contenir le focus ; `aria-modal` seul ne suffit pas.
- Fermeture accessible, `Échap` attendu sauf nécessité métier explicitée.
- À la fermeture : restaurer le focus sur le déclencheur, ou sur une cible logique s'il a disparu.
- Pas de piège de focus sur un panneau **non** modal.

### Accordéons, onglets, menus
- Divulgation simple : envisager `details` / `summary` si compatible avec le Design System et le besoin.
- Accordéon personnalisé : boutons + `aria-expanded` synchronisé avec le panneau.
- Onglets, menus applicatifs : motif clavier complet et relations ARIA documentées (*ARIA Authoring Practices Guide*).
- Pas de `role="menu"` pour une navigation ordinaire.
- Les panneaux masqués ne restent pas dans le parcours clavier (`hidden`, `inert`).

### Chargements et annonces
- Distinguer chargement, succès, erreur, absence de résultat.
- `role="status"`, `aria-live` ou `role="alert"` selon la priorité réelle ; éviter les annonces urgentes superflues.
- Régions d'annonce **stables**, présentes dans le DOM avant l'injection du texte ; ne pas ré-annoncer des blocs entiers à chaque mise à jour.
- `aria-busy` et gestion des doubles soumissions quand pertinent.
- Vérifier dans le navigateur les changements d'état, contenus conditionnels, infobulles et notifications.

## 7. Présentation, contenus et médias

- Contraste : **4,5:1** pour le texte courant, **3:1** pour le grand texte et pour les composants et informations graphiques essentiels, selon les cas applicables.
- **Mesurer les couleurs réellement rendues**, états interactifs compris, dans chaque thème ; ne pas conclure d'après les tokens seuls.
- Aucune information transmise uniquement par la couleur, la position, la forme ou le son.
- Zoom 200 %, réagencement à 320 px CSS de large, ajustement de l'espacement du texte, en tenant compte des exceptions du référentiel.
- Pas de hauteurs fixes ni de coupures qui empêchent la lecture ; fonctionnalités conservées en responsive.
- Respecter `prefers-reduced-motion` et permettre d'arrêter les animations ou défilements concernés.
- Alternatives pertinentes pour les images informatives ; `alt=""` pour les images décoratives.
- Boutons-icônes nommés ; icônes décoratives masquées aux technologies d'assistance (`aria-hidden="true"`).
- Intitulés de liens compréhensibles dans leur contexte ; signaler l'ouverture d'une nouvelle fenêtre.
- Tableaux de données : en-têtes associés (`th`, `scope`), légende (`caption`) quand nécessaire.
- Médias : sous-titres, transcription, audiodescription selon le cas.
- Documents téléchargeables, iframes et contenus tiers : vérifier leur accessibilité dans le parcours, signaler les limites hors du périmètre de code.
- Limites de temps, contenus clignotants, mécanismes de pause quand ils existent.

## 8. ESLint et eslint-plugin-jsx-a11y

Vérifier que `eslint-plugin-jsx-a11y` est installé **et effectivement actif**, sans le réinstaller automatiquement.

Après toute création ou modification de JSX / TSX :

1. Lire la configuration ESLint existante : overrides, ignores, presets.
2. Vérifier que les règles `jsx-a11y` s'appliquent aux fichiers modifiés ; au besoin, inspecter la configuration résolue d'un fichier représentatif (`npx eslint --print-config chemin/fichier.tsx`).
3. Exécuter ESLint sur les fichiers modifiés avec les outils locaux et le gestionnaire de paquets du dépôt.
4. Corriger les erreurs introduites et les problèmes d'accessibilité pertinents dans le périmètre.
5. Analyser les avertissements : corriger les pertinents, expliquer les autres.
6. Relancer le lint après correction ; élargir le contrôle si la configuration ou un composant partagé a changé.

Ne pas lancer le lint complet après chaque petite modification. Ne pas télécharger un outil par une commande qui installerait un paquet absent (`npx` sans `--no-install`, par exemple). Si le lint ne peut pas s'exécuter, indiquer la commande tentée et le blocage exact.

### Composants personnalisés
- Vérifier le preset existant et les règles pertinentes, sans imposer de migration de configuration.
- Examiner `settings["jsx-a11y"].components` et, si besoin, les correspondances d'attributs ou la configuration polymorphe supportées par la version installée.
- Ne mapper un composant à un élément HTML que si sa sémantique réelle est **vérifiée et stable**.
- Un composant `Button` qui rend parfois un lien demande d'analyser sa prop polymorphe : un mapping fixe donne des résultats trompeurs.
- Ne pas attribuer artificiellement une sémantique à un Web Component pour rendre le lint vert.
- Si une modification de configuration est nécessaire : la limiter, l'expliquer, vérifier qu'elle ne masque pas d'autres défauts.

### Règles de correction
- Ne jamais désactiver une règle pour masquer un défaut réel.
- Éviter `eslint-disable`. Une exception localisée exige un faux positif démontré ou une limite documentée, une justification technique et une vérification du comportement rendu.
- Ne pas réduire la sévérité d'une règle ni élargir les fichiers ignorés pour contourner un problème.
- Distinguer problèmes préexistants et problèmes introduits, sans ignorer un défaut bloquant du parcours modifié.

## 9. Vérifications complémentaires

ESLint analyse le code source : il ne garantit ni l'accessibilité du DOM final ni la conformité RGAA. Choisir des contrôles proportionnés au changement :

- Examiner le DOM rendu, le nom accessible, les relations sémantiques.
- Tester le parcours clavier, le focus visible, l'ouverture, la fermeture et les états dynamiques concernés.
- `axe-core`, `jest-axe` ou l'intégration navigateur existante, quand disponibles. Ne pas ajouter une dépendance uniquement pour obtenir un rapport vert.
- Si des tests Testing Library existent : privilégier les requêtes par rôle et nom accessible (`getByRole`) et les interactions utilisateur (`userEvent`).
- Composant complexe ou régression : ajouter des tests utiles (clavier, focus, erreurs, annonces, relations ARIA).
- Zoom, responsive et contrastes quand la présentation change.
- Interactions sensibles : lecteur d'écran dans l'environnement de référence du projet (NVDA, VoiceOver, selon la plateforme).
- Si l'environnement ne permet pas un contrôle, le noter **« non effectué »** et préciser le scénario à vérifier ; ne pas le déduire d'une lecture de code.
- **Ne jamais annoncer « testé au lecteur d'écran » ou « validé au clavier » sans avoir exécuté le contrôle correspondant.**

En revue RGAA, rattacher les constats aux critères et tests officiels applicables après vérification de leur numéro (`accessibilite-rgaa`). Pas de correspondance WCAG/RGAA inventée, pas de statut « non applicable » sans justification.

## 10. Critères de fin et compte rendu

Terminer quand la correction demandée est implémentée, que les contrôles disponibles sont exécutés et que les limites sont explicites. Ne pas bloquer une correction utile faute d'audit global.

Répondre brièvement avec :

- les modifications et les composants du Design System réutilisés ;
- les commandes de lint exécutées, le périmètre, le nombre d'erreurs et d'avertissements restants si connus ;
- les autres vérifications réellement effectuées et leurs résultats ;
- les points à vérifier à la main, les défauts connus, les blocages.

Pour une **revue sans modification**, présenter chaque constat avec sa localisation, son impact utilisateur, la correction proposée et le critère RGAA vérifié quand il est disponible. Prioriser : fonctionnalités inaccessibles au clavier, pertes de focus, contrôles sans nom, formulaires impossibles à utiliser.

Ne pas conclure « conforme RGAA » à partir de ces contrôles partiels.

## Références

- RGAA : <https://accessibilite.numerique.gouv.fr/>
- Critères et tests : <https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/>
- WAI-ARIA Authoring Practices (motifs de composants) : <https://www.w3.org/WAI/ARIA/apg/>
- eslint-plugin-jsx-a11y : <https://github.com/jsx-eslint/eslint-plugin-jsx-a11y>

Consulter uniquement les références nécessaires à la tâche. Les motifs APG complètent la conception ; ils ne remplacent pas la méthode de test RGAA.
