# WCAG 2.2 — 86 critères de succès

Les WCAG 2.2 (W3C, recommandation d'octobre 2023) comptent **86 critères de succès** : 31 de niveau A, 24 de niveau AA, 31 de niveau AAA. Le critère 4.1.1 « Parsing » est obsolète et a été supprimé.
Neuf critères sont nouveaux par rapport aux WCAG 2.1 : 2.4.11 (AA), 2.4.12 (AAA), 2.4.13 (AAA), 2.5.7 (AA), 2.5.8 (AA), 3.2.6 (A), 3.3.7 (A), 3.3.8 (AA), 3.3.9 (AAA). **Aucun n'est couvert par le RGAA 4.1.2** (basé sur WCAG 2.1).

La colonne « RGAA » donne les critères du RGAA 4.1.2 qui s'y rattachent. La cible usuelle est le niveau **AA** (A + AA = 55 critères).


## Principe 1. Perceptible

| N° | Nom | Niveau | RGAA 4.1.2 | Ce que le développeur vérifie |
|---|---|---|---|---|
| 1.1.1 | Non-text Content | A | 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.9, 4.7, 4.8, 4.9, 6.1, 6.2, 7.2, 10.2, 13.3, 13.4, 13.5, 13.6 | Alternative textuelle pour toute image, icône, SVG, bouton-image, CAPTCHA, ou `alt=""` si décoratif. |
| 1.2.1 | Audio-only and Video-only (Prerecorded) | A | 4.1, 4.2 | Transcription pour l'audio seul ; transcription ou audiodescription pour la vidéo seule. |
| 1.2.2 | Captions (Prerecorded) | A | 4.3, 4.4 | Sous-titres synchronisés pour toute vidéo avec son. |
| 1.2.3 | Audio Description or Media Alternative (Prerecorded) | A | 4.1, 4.2 | Audiodescription ou alternative textuelle complète pour la vidéo. |
| 1.2.4 | Captions (Live) | AA | — | Sous-titres pour les directs avec son. |
| 1.2.5 | Audio Description (Prerecorded) | AA | 4.5, 4.6 | Audiodescription pour les vidéos préenregistrées. |
| 1.2.6 | Sign Language (Prerecorded) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.2.7 | Extended Audio Description (Prerecorded) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.2.8 | Media Alternative (Prerecorded) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.2.9 | Audio-only (Live) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.3.1 | Info and Relationships | A | 3.1, 5.1, 5.2, 5.4, 5.5, 5.6, 5.7, 5.8, 7.3, 8.9, 9.1, 9.2, 9.3, 9.4, 10.1, 10.2, 11.1, 11.5, 11.6, 11.7, 11.8, 12.6, 13.3, 13.4 | Structure en HTML sémantique : titres, listes, tableaux avec `th`, `label`, `fieldset`/`legend`, landmarks. Ce qui se voit doit se lire. |
| 1.3.2 | Meaningful Sequence | A | 5.3, 8.10, 10.1, 10.3, 10.8, 13.3, 13.4 | L'ordre du DOM reste logique ; pas de `order` ou de positionnement CSS qui change le sens de lecture. |
| 1.3.3 | Sensory Characteristics | A | 10.9, 10.10 | Ne pas désigner un élément par sa forme, sa couleur ou sa position seule (« le bouton rond à droite »). |
| 1.3.4 | Orientation | AA | 13.9 | Ne pas verrouiller portrait ou paysage. |
| 1.3.5 | Identify Input Purpose | AA | 11.13 | `autocomplete` correct sur les champs de données personnelles. |
| 1.3.6 | Identify Purpose | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.4.1 | Use of Color | A | 3.1, 10.6, 10.7, 10.9, 10.10 | L'information n'est jamais portée par la couleur seule ; lien dans du texte souligné ou distinct par plus que la couleur. |
| 1.4.2 | Audio Control | A | 4.10 | Son auto de plus de 3 s : pause, arrêt ou volume indépendant. |
| 1.4.3 | Contrast (Minimum) | AA | 3.2, 10.5 | Texte 4,5:1 ; texte large (≥ 24 px, ou ≥ 18,66 px en gras) 3:1. |
| 1.4.4 | Resize Text | AA | 10.4 | Zoom texte jusqu'à 200 % sans perte de contenu ni de fonction ; unités relatives. |
| 1.4.5 | Images of Text | AA | 1.8 | Du vrai texte, pas du texte dans une image, sauf logo. |
| 1.4.6 | Contrast (Enhanced) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.4.7 | Low or No Background Audio | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.4.8 | Visual Presentation | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.4.9 | Images of Text (No Exception) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 1.4.10 | Reflow | AA | 10.11 | Aucun défilement horizontal à 320 px de large (400 % de zoom), sauf contenu à deux dimensions (carte, tableau, image). |
| 1.4.11 | Non-text Contrast | AA | 3.3 | Contour des champs, boutons, icônes porteuses d'information, anneau de focus et états : 3:1 contre le fond adjacent. |
| 1.4.12 | Text Spacing | AA | 10.12 | Aucune perte quand l'utilisateur impose interlignage 1,5, espace entre paragraphes 2, lettres 0,12, mots 0,16 (en multiples de la taille de police). |
| 1.4.13 | Content on Hover or Focus | AA | 10.13 | Contenu au survol ou au focus : fermable sans bouger le pointeur (`Échap`), survolable, persistant. |

## Principe 2. Utilisable

| N° | Nom | Niveau | RGAA 4.1.2 | Ce que le développeur vérifie |
|---|---|---|---|---|
| 2.1.1 | Keyboard | A | 4.11, 4.12, 7.3, 10.14, 12.9, 12.11 | Toute fonction au clavier, sans minuterie de frappe. |
| 2.1.2 | No Keyboard Trap | A | 4.11, 4.12, 12.9 | Le focus entre et sort de chaque composant au clavier (modale : `Échap`). |
| 2.1.3 | Keyboard (No Exception) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.1.4 | Character Key Shortcuts | A | 12.10 | Raccourci à une touche : désactivable, remappable, ou actif uniquement quand le composant a le focus. |
| 2.2.1 | Timing Adjustable | A | 13.1, 13.8 | Limite de temps : désactivable, ajustable ou prolongeable (au moins 10× avant expiration). |
| 2.2.2 | Pause, Stop, Hide | A | 13.1, 13.8 | Mouvement automatique de plus de 5 s, ou contenu mis à jour automatiquement : pause, arrêt ou masquage. |
| 2.2.3 | No Timing | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.2.4 | Interruptions | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.2.5 | Re-authenticating | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.2.6 | Timeouts | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.3.1 | Three Flashes or Below Threshold | A | 13.7 | Pas plus de 3 flashs par seconde. |
| 2.3.2 | Three Flashes | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.3.3 | Animation from Interactions | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.4.1 | Bypass Blocks | A | 9.1, 12.6, 12.7, 13.3, 13.4 | Lien d'évitement, ou landmarks, ou titres, pour passer les blocs répétés. |
| 2.4.2 | Page Titled | A | 8.5, 8.6 | `<title>` unique et descriptif par page, y compris après navigation côté client. |
| 2.4.3 | Focus Order | A | 10.3, 12.7, 12.8, 13.3, 13.4 | Ordre de focus logique ; pas de `tabindex` positif ; le focus entre dans une modale puis revient au déclencheur. |
| 2.4.4 | Link Purpose (In Context) | A | 6.1, 6.2 | Destination du lien claire par son texte ou son contexte immédiat. |
| 2.4.5 | Multiple Ways | AA | 12.1, 12.3, 12.4 | Au moins deux moyens de trouver une page : menu, plan, recherche. |
| 2.4.6 | Headings and Labels | AA | 9.1, 11.1, 11.2 | Titres et étiquettes décrivent le sujet ou l'objectif. |
| 2.4.7 | Focus Visible | AA | 7.3, 10.7 | Indicateur de focus visible au clavier ; jamais `outline: none` sans remplaçant. |
| 2.4.8 | Location | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.4.9 | Link Purpose (Link Only) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.4.10 | Section Headings | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.4.11 | Focus Not Obscured (Minimum) | AA | — | **Nouveau 2.2.** L'élément focalisé n'est pas entièrement masqué par un en-tête fixe, un bandeau cookies ou un chat. Prévoir `scroll-padding-top` égal à la hauteur de l'en-tête sticky. |
| 2.4.12 | Focus Not Obscured (Enhanced) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.4.13 | Focus Appearance | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.5.1 | Pointer Gestures | A | 13.10 | Geste multipoint ou tracé (pincer, balayer) : alternative à un seul pointeur. |
| 2.5.2 | Pointer Cancellation | A | 13.11 | Déclencher l'action au relâchement (`click`, `pointerup`), pas à l'appui ; permettre d'annuler. |
| 2.5.3 | Label in Name | A | 6.1, 7.1, 11.2, 11.9 | Le nom accessible contient le texte visible (`aria-label` cohérent avec l'intitulé affiché). |
| 2.5.4 | Motion Actuation | A | 13.12 | Fonction déclenchée par secousse ou inclinaison : alternative par bouton, et possibilité de désactiver. |
| 2.5.5 | Target Size (Enhanced) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.5.6 | Concurrent Input Mechanisms | AAA | — | _Niveau AAA, non requis par défaut._ |
| 2.5.7 | Dragging Movements | AA | — | **Nouveau 2.2.** Tout glisser-déposer (tri, curseur, carte) a une alternative à simple clic ou tap (boutons monter/descendre, saisie). |
| 2.5.8 | Target Size (Minimum) | AA | — | **Nouveau 2.2.** Cible de pointage d'au moins 24×24 px CSS, ou espacement suffisant ; exceptions : lien dans une phrase, contrôle natif non modifié. |

## Principe 3. Compréhensible

| N° | Nom | Niveau | RGAA 4.1.2 | Ce que le développeur vérifie |
|---|---|---|---|---|
| 3.1.1 | Language of Page | A | 8.3, 8.4, 13.3, 13.4 | `lang` sur `<html>`. |
| 3.1.2 | Language of Parts | AA | 8.7, 8.8 | `lang` sur chaque passage dans une autre langue. |
| 3.1.3 | Unusual Words | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.1.4 | Abbreviations | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.1.5 | Reading Level | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.1.6 | Pronunciation | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.2.1 | On Focus | A | 7.4, 13.2 | Le focus ne déclenche aucun changement de contexte. |
| 3.2.2 | On Input | A | 7.4 | Saisir ou choisir une valeur ne soumet ni ne redirige sans avertissement préalable. |
| 3.2.3 | Consistent Navigation | AA | 12.2, 12.4, 12.5, 12.7 | Navigation répétée dans le même ordre sur toutes les pages. |
| 3.2.4 | Consistent Identification | AA | 11.3 | Même fonction, même nom et même icône partout. |
| 3.2.5 | Change on Request | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.2.6 | Consistent Help | A | — | **Nouveau 2.2.** Aide (contact, FAQ, chat) au même endroit relatif sur chaque page où elle apparaît. |
| 3.3.1 | Error Identification | A | 11.10 | Erreur détectée : identifier le champ et la décrire en texte. |
| 3.3.2 | Labels or Instructions | A | 11.1, 11.2, 11.4, 11.5, 11.6, 11.7, 11.10 | Étiquette ou consigne pour chaque champ, format attendu et caractère obligatoire inclus. |
| 3.3.3 | Error Suggestion | AA | 11.11 | Proposer la correction quand elle est connue. |
| 3.3.4 | Error Prevention (Legal, Financial, Data) | AA | 11.12 | Paiement, engagement juridique, suppression : annulation, vérification ou confirmation. |
| 3.3.5 | Help | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.3.6 | Error Prevention (All) | AAA | — | _Niveau AAA, non requis par défaut._ |
| 3.3.7 | Redundant Entry | A | — | **Nouveau 2.2.** Ne pas redemander une information déjà saisie dans le même parcours (préremplir ou proposer « même adresse »). |
| 3.3.8 | Accessible Authentication (Minimum) | AA | — | **Nouveau 2.2.** Pas de test cognitif à l'authentification sans alternative : autoriser le collage et les gestionnaires de mots de passe (`autocomplete="current-password"`, `"one-time-code"`), pas de CAPTCHA de reconnaissance sans alternative. |
| 3.3.9 | Accessible Authentication (Enhanced) | AAA | — | _Niveau AAA, non requis par défaut._ |

## Principe 4. Robuste

| N° | Nom | Niveau | RGAA 4.1.2 | Ce que le développeur vérifie |
|---|---|---|---|---|
| 4.1.2 | Name, Role, Value | A | 1.2, 1.3, 1.9, 2.1, 2.2, 4.13, 5.3, 7.1, 7.2, 8.2, 9.1, 10.8, 11.1, 11.9, 12.6, 13.3, 13.4 | Nom, rôle, état et valeur exposés pour tout composant d'interface ; ARIA correct et à jour. |
| 4.1.3 | Status Messages | AA | 7.5 | Messages de statut annoncés sans prendre le focus : `role="status"`, `role="alert"`, `aria-live`. |
