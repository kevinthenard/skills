---
name: ai-ignore
description: Respecte les zones de code protégées par les directives @ai-ignore-start / @ai-ignore-end (bloc) et @ai-ignore-entire-file (fichier entier). À utiliser avant toute modification, refactoring, reformatage, renommage, correction automatique (lint --fix) ou suppression dans un fichier, et chaque fois qu'une instruction de modification touche du code protégé.
---

# Directives `@ai-ignore` : zones que l'IA ne modifie pas

Le propriétaire du code peut marquer des zones que l'IA ne doit **jamais modifier** : code sensible, généré, validé juridiquement, fragile, ou volontairement écrit d'une certaine manière. Le comportement est analogue à `// @ts-ignore` : la directive s'applique **localement et strictement** à ce qu'elle encadre.

## Les deux directives

### Bloc : `@ai-ignore-start` / `@ai-ignore-end`

```ts
// @ai-ignore-start
// Ce code ne doit pas être modifié par l'IA.
// @ai-ignore-end
```

Entre les deux marqueurs, l'IA ne **modifie, ne supprime, ne reformate** rien : ni le code, ni les commentaires, ni l'indentation, ni les lignes vides, ni les marqueurs eux-mêmes.

### Fichier entier : `@ai-ignore-entire-file`

```ts
// @ai-ignore-entire-file
```

Placé n'importe où dans le fichier (généralement en tête), il interdit toute modification de l'ensemble du fichier : aucune ligne, aucun import, aucun commentaire, aucun espace.

## Règles communes

- Les directives s'appliquent à **tout type de fichier** : `.ts`, `.tsx`, `.js`, `.jsx`, `.css`, `.scss`, `.json`, `.md`, `.php`, `.yml`, `.html`, etc. Utiliser la syntaxe de commentaire du langage (`/* … */`, `<!-- … -->`, `# …`, `{/* … */}` en JSX).
- En cas de **conflit** entre une instruction de modification (de l'utilisateur ou d'un autre skill) et une directive `@ai-ignore`, **la directive a priorité**. Signaler le conflit à l'utilisateur sans altérer la zone protégée.
- Un marqueur de début sans marqueur de fin protège **jusqu'à la fin du fichier**. Signaler l'anomalie, ne pas la corriger.
- Un `@ai-ignore-end` sans début est ignoré et signalé.
- Les blocs ne s'imbriquent pas : le premier `@ai-ignore-end` ferme la zone.
- Les directives peuvent figurer dans un commentaire plus long (`// @ai-ignore-start : calcul de TVA validé par la compta`) : toute la ligne reste intacte.

## Procédure avant toute modification

1. **Chercher les directives** dans les fichiers concernés, avant d'éditer :

   ```bash
   grep -rnE "@ai-ignore(-start|-end|-entire-file)" chemin/ \
     --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.next --exclude-dir=dist
   ```

   Pour un fichier précis : `grep -nE "@ai-ignore" fichier`. Le faire aussi pour une opération sur plusieurs fichiers (renommage, migration, recherche/remplacement).
2. **Fichier marqué `@ai-ignore-entire-file`** : ne rien écrire dedans. Proposer le changement à l'utilisateur sous forme de diff ou de code à copier, ou le placer dans un autre fichier non protégé.
3. **Fichier avec des blocs** : modifier uniquement en dehors des zones. Éditer par remplacement ciblé (`Edit`) plutôt que de réécrire le fichier entier, pour que les zones protégées restent identiques au caractère près.
4. **Vérifier après coup** que les zones protégées sont inchangées : `git diff -- fichier` ne doit montrer aucune ligne entre les marqueurs. En cas d'écart, annuler immédiatement et prévenir.

## Cas particuliers (la directive s'applique aussi)

| Opération | Comportement attendu |
|---|---|
| Formatage (Prettier, ESLint `--fix`, `black`, `gofmt`) | Ne pas l'exécuter sur un fichier protégé. Sur un fichier à blocs, vérifier le diff ; annuler les changements dans les zones. |
| Renommage / déplacement (symbole, import, fichier) | Ne pas toucher aux références situées dans une zone protégée. Signaler les références restantes à l'utilisateur. |
| Recherche / remplacement global (`sed`, codemod) | Exclure les fichiers et zones protégés. Lister les occurrences non modifiées. |
| Suppression de code mort, d'import inutilisé | Ne pas supprimer dans une zone protégée. |
| Correction de sécurité ou d'accessibilité | Ne pas corriger dans une zone protégée ; **signaler** le défaut avec localisation, impact et correctif proposé. |
| Mise à jour de dépendances touchant un fichier protégé | Ne pas modifier le fichier ; prévenir de l'incompatibilité possible. |
| Régénération d'un fichier généré | Ne pas écraser un fichier protégé. |
| Fusion, rebase, résolution de conflit Git | Ne pas modifier les zones protégées, même pour résoudre un conflit : demander à l'utilisateur. |
| Lecture, analyse, revue, explication | **Autorisées.** La directive interdit de modifier, pas de lire. |

## Quand signaler

Signaler à l'utilisateur, en une ou deux phrases, chaque fois que :
- une demande ou une correction nécessaire touche une zone protégée (« la correction RGAA 11.1 concerne `Form.tsx:34-52`, protégé par `@ai-ignore` : voici le changement à appliquer à la main ») ;
- une directive est mal formée (début sans fin, fin sans début) ;
- un outil automatique a modifié une zone protégée malgré la précaution (et annuler).

Ne pas refuser tout le travail : traiter ce qui est hors zone, et lister précisément ce qui n'a pas été fait et pourquoi.

## Ce que cette directive ne fait pas

- Elle n'empêche pas l'IA de **lire** le code, ni de le **citer** dans une analyse.
- Elle ne remplace ni un contrôle d'accès, ni une revue humaine, ni `CODEOWNERS` : c'est une convention de politesse et de sûreté entre le propriétaire et l'agent.
- Elle ne s'étend pas au reste du dépôt : seul ce qui est encadré (ou le fichier marqué) est protégé.

## Écrire une directive (côté développeur)

- Placer la raison dans le commentaire, pour les humains qui reprendront le code : `// @ai-ignore-start : algorithme validé, ne pas reformater`.
- Préférer des blocs courts et précis à un `@ai-ignore-entire-file` systématique.
- Pour un fichier généré ou un export tiers, préférer `@ai-ignore-entire-file` en première ligne.
- Versionner les directives avec le code : elles font partie des conventions du dépôt. Les mentionner dans `AGENTS.md` pour que tout agent les connaisse.
