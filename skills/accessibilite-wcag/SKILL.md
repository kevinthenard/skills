---
name: accessibilite-wcag
description: Audite et corrige du code front-end selon les WCAG 2.2 niveaux A et AA (86 critères de succès, dont les 9 nouveaux de la 2.2). À utiliser pour une revue d'accessibilité internationale, la conformité EN 301 549 / European Accessibility Act, les nouveautés WCAG 2.2 (taille des cibles, focus masqué, glisser-déposer, authentification), ou pour compléter un audit RGAA.
---

# Accessibilité — WCAG 2.2

Les WCAG (Web Content Accessibility Guidelines, W3C) sont le socle international. Le RGAA 4.1.2 français est basé sur les **WCAG 2.1**. Ce skill ajoute ce que le RGAA 4.1.2 ne couvre pas encore : les **9 critères de la version 2.2**.

Référence complète des 86 critères, niveau, correspondance RGAA et point de contrôle développeur : `references/criteres-wcag-22.md`. La lire avant toute citation de numéro.

Pour un audit à la française, utiliser aussi le skill `accessibilite-rgaa`.

## Structure en bref

- **4 principes (POUR)** : Perceptible, Utilisable (*Operable*), Compréhensible, Robuste.
- **3 niveaux** : A (31 critères), AA (24), AAA (31). La cible légale et usuelle est **AA** (A + AA = 55 critères).
- 4.1.1 « Parsing » est supprimé en 2.2 (obsolète). Un HTML invalide reste à éviter, mais ne se note plus comme échec WCAG.

## Les 9 nouveautés de la 2.2 (à vérifier en plus du RGAA)

| N° | Nom | Niveau | À faire |
|---|---|---|---|
| 2.4.11 | Focus Not Obscured (Minimum) | AA | Un élément focalisé n'est jamais entièrement masqué (en-tête sticky, bandeau cookies, chat, barre d'actions mobile). |
| 2.4.12 | Focus Not Obscured (Enhanced) | AAA | Jamais même partiellement masqué. |
| 2.4.13 | Focus Appearance | AAA | Indicateur de focus d'au moins 2 px, contraste 3:1 entre état focalisé et non focalisé. |
| 2.5.7 | Dragging Movements | AA | Toute action par glisser a une alternative au clic simple. |
| 2.5.8 | Target Size (Minimum) | AA | Cible de pointage ≥ 24×24 px CSS, ou espacement. |
| 3.2.6 | Consistent Help | A | Aide au même endroit relatif sur toutes les pages. |
| 3.3.7 | Redundant Entry | A | Ne pas redemander une donnée déjà saisie dans le parcours. |
| 3.3.8 | Accessible Authentication (Minimum) | AA | Pas de test cognitif sans alternative. |
| 3.3.9 | Accessible Authentication (Enhanced) | AAA | Pas de test cognitif du tout (y compris reconnaissance d'objet). |

### 2.4.11 — Focus masqué

Cause fréquente : en-tête `position: sticky` ou `fixed`. Correctif standard :

```css
html { scroll-padding-top: var(--header-height, 5rem); }
:target, :focus-visible { scroll-margin-top: var(--header-height, 5rem); }
```

Tester : tabuler dans toute la page avec l'en-tête sticky affiché et le bandeau cookies ouvert. Vérifier aussi les modales non plein écran et les barres fixes en bas d'écran mobile.

### 2.5.8 — Taille des cibles

- Visé : **24×24 px CSS** minimum. Viser 44×44 px sur mobile pour les actions principales (bonne pratique, WCAG 2.5.5 AAA).
- Ne pas gonfler visuellement : agrandir la zone cliquable avec `padding` ou `min-block-size` / `min-inline-size`, ou avec un pseudo-élément `::after { inset: -8px }`.
- Exceptions : un lien dans une phrase, un contrôle natif non stylé, une cible dont un cercle de 24 px centré ne chevauche aucune autre cible.
- Cibles typiques à surveiller : bouton de fermeture `×`, pagination, puces de carrousel, icônes de réseaux sociaux, cases à cocher personnalisées.

### 2.5.7 — Glisser-déposer

Tri de liste, curseur de prix, carte, upload par glisser, carrousel par balayage : prévoir des boutons « monter / descendre », un champ de saisie, des flèches ou des boutons précédent / suivant.

### 3.3.7 — Saisie redondante

- Formulaire en plusieurs étapes : conserver et préremplir les valeurs.
- Adresse de livraison et de facturation : case « identique à la livraison ».
- Exceptions : ressaisie essentielle (confirmation de mot de passe), sécurité, donnée devenue invalide.

### 3.3.8 — Authentification accessible

- Autoriser le collage dans les champs mot de passe et code.
- `autocomplete="username"`, `"current-password"`, `"new-password"`, `"one-time-code"` : permet gestionnaires de mots de passe et saisie automatique du code reçu par SMS.
- Pas de CAPTCHA qui demande de reconnaître du texte ou des objets sans alternative. Un CAPTCHA invisible ou une alternative sans test cognitif (lien magique, passkey) convient.
- Les codes à usage unique saisis à la main restent un test de mémoire à transcription : accepter le collage.

### 3.2.6 — Aide cohérente

Lien « Contact », « FAQ » ou chat : même position relative dans l'en-tête, le pied de page ou la barre latérale sur toutes les pages qui le proposent.

## Méthode de contrôle (ordre conseillé)

1. **Automatisé** : axe-core (`@axe-core/playwright`, `jest-axe`) avec les tags `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`. Détecte une partie seulement des défauts.
2. **Clavier seul** : `Tab`, `Maj+Tab`, `Entrée`, `Espace`, flèches, `Échap`. Focus visible, ordre cohérent, aucun piège, aucun focus masqué.
3. **Zoom et reflow** : texte à 200 %, fenêtre à 320 px (zoom 400 %), espacement du texte forcé.
4. **Lecteur d'écran** : NVDA + Firefox ou Chrome (Windows), VoiceOver + Safari (macOS, iOS), TalkBack (Android). Parcours des titres, landmarks, formulaires, messages de statut.
5. **Contrastes** : texte 4,5:1, grand texte et composants 3:1, dans tous les thèmes et tous les états.
6. **Mouvement et préférences** : `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` (mode Contraste élevé de Windows).

## Rappel sur ARIA

1. Utiliser l'élément HTML natif si un existe (`button`, `a`, `input`, `details`, `dialog`).
2. ARIA **complète** la sémantique, elle ne remplace pas le comportement clavier : si on pose un rôle, on implémente aussi les interactions attendues (motifs du *ARIA Authoring Practices Guide*).
3. Un attribut ARIA invalide ou contradictoire fait pire que son absence.
4. `aria-hidden="true"` n'est jamais posé sur un élément focusable.
5. Le nom accessible d'un contrôle contient son texte visible (2.5.3).

## Contexte réglementaire (à vérifier selon le cas)

- **France** : RGAA 4.1.2, obligatoire pour les services publics et les grandes entreprises. Une version 5, alignée sur WCAG 2.2, est annoncée pour fin 2026.
- **Union européenne** : la directive européenne sur l'accessibilité (*European Accessibility Act*) s'applique à de nombreux produits et services numériques (e-commerce, banque, transport) depuis le 28 juin 2025, avec la norme EN 301 549 comme référence technique. Vérifier si le client ou le site est concerné, et les exemptions pour les microentreprises de services.
- Ne pas affirmer « conforme » sans audit complet. Distinguer **conformité** (audit) et **bonnes pratiques** (revue de code).

## Format de rapport

```
WCAG 2.4.11 (AA, nouveau 2.2) — Échec
Page : /produits (≥ tablette)
Constat : l'en-tête sticky de 96 px recouvre le champ focalisé quand on tabule vers l'arrière.
Correction : html { scroll-padding-top: 6rem }.
RGAA 4.1.2 : non couvert (WCAG 2.2). À consigner dans la liste des écarts connus.
```

Terminer par trois listes : **bloquants** (A et AA non satisfaits), **améliorations** (AAA et bonnes pratiques), **non vérifié** (ce que l'audit n'a pas pu tester).
