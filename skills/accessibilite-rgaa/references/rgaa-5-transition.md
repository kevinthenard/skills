# Préparer la transition vers le RGAA 5

> **Statut : document provisoire, non officiel.** Le RGAA 5 a été présenté par la DINUM le 3 novembre 2026. Sa publication est annoncée pour décembre 2026 et son entrée en vigueur par décret en 2027. À la date de rédaction, **le RGAA 4.1.2 reste le référentiel applicable** et la liste officielle des critères du RGAA 5 n'est pas publiée. Ce fichier ne contient donc **aucun numéro de critère RGAA 5** : ne jamais en inventer.
> Source : « Ce qui change avec le RGAA 5 », design.numerique.gouv.fr/articles/2026-11-03-rgaa5/.

## Ce qui est annoncé

| Sujet | Annonce |
|---|---|
| Référentiels | Trois : **web**, **applications mobiles**, **documents bureautiques**. Mêmes critères quand ils s'appliquent, tests techniques propres à chaque support. |
| Critères | **40 nouveaux critères** pour couvrir WCAG 2.2 et EN 301 549 v4.1.1. Critères et tests existants actualisés, simplifiés et réorganisés. Le nombre total n'est pas publié. |
| Nouveaux sujets | Chats, captchas, surcouches (overlays) et réglages d'accessibilité, outils d'édition, visioconférence, téléphonie, identification biométrique. |
| Points bloquants | L'auditeur identifie les défauts qui empêchent d'atteindre une information essentielle ou de terminer un parcours. **Un seul point bloquant rend le service « non conforme »**, quel que soit le taux. Exemples donnés : un élément animé impossible à arrêter, un bouton d'envoi de formulaire inaccessible au clavier. |
| Taux | « Partiellement conforme » réservé aux services à **50 % ou plus et sans point bloquant**. La moyenne des taux par page disparaît. |
| Déclaration | Les organismes publics passent par un téléservice qui génère et héberge la déclaration. Elle doit mettre en avant les moyens de contact et expliquer les points bloquants tant qu'ils ne sont pas corrigés. Le schéma pluriannuel suit un format prédéfini. |
| Calendrier | Sortie prévue en décembre 2026, décret en 2027. Une note de version comparant les critères RGAA 4 et RGAA 5 doit être publiée. |
| Contrôle | L'Arcom peut contrôler les services publics depuis 2023 : mise en demeure, puis sanction. |

Ce que les sources ne disent pas (à ne pas affirmer) : le nombre total de critères, la liste des thématiques, la correspondance critère par critère entre RGAA 4.1.2 et 5, la durée de validité des déclarations antérieures (une source secondaire avance 18 mois, non confirmée par la DINUM : à vérifier à la sortie).

## Ce que le code peut anticiper dès maintenant

Les nouveautés WCAG 2.2 sont documentées dans `../accessibilite-wcag/references/criteres-wcag-22.md`. Celles qui touchent le plus souvent le front :

| WCAG 2.2 | Niveau | À faire dans le code |
|---|---|---|
| 2.4.11 Focus Not Obscured (Minimum) | AA | Le focus clavier n'est jamais entièrement masqué : en-têtes et bandeaux `sticky`, `scroll-padding-top`, `scroll-margin`. |
| 2.5.7 Dragging Movements | AA | Toute action par glisser-déposer a une alternative au simple pointeur (boutons, menu). |
| 2.5.8 Target Size (Minimum) | AA | Cibles d'au moins 24 × 24 px, ou espacement suffisant. |
| 3.2.6 Consistent Help | A | L'aide (contact, FAQ, chat) est au même endroit d'une page à l'autre. |
| 3.3.7 Redundant Entry | A | Ne pas redemander une information déjà saisie dans le même parcours : pré-remplir ou proposer de réutiliser. |
| 3.3.8 Accessible Authentication (Minimum) | AA | Pas de test cognitif à l'authentification : autoriser le collage et les gestionnaires de mots de passe (`autocomplete`), pas de captcha à reconnaissance sans alternative. |
| 4.1.1 Parsing | supprimé | Ne plus s'en servir comme critère. Le RGAA 4.1.2 contient encore le critère 8.2 sur la validité du code : le conserver tant que le RGAA 5 n'a pas statué. |

Les niveaux AAA de WCAG 2.2 (2.4.12, 2.4.13, 3.3.9) ne sont pas exigés par un niveau de conformité AA.

Les sujets cités comme nouveaux (chat, captcha, surcouches, réglages d'accessibilité) se préparent ainsi :
- **Captcha** : proposer une alternative non visuelle et non cognitive, ou un contrôle sans interaction (jeton côté serveur).
- **Chat et surcouches** : composant atteignable et fermable au clavier, annoncé aux lecteurs d'écran (`role="dialog"` ou `role="log"` selon le cas), sans piège au focus, sans masquer le contenu au focus.
- **Surcouches d'accessibilité** (« overlays » tiers) : ne remplacent pas la correction du code ; les considérer comme un composant à auditer.

## Points bloquants : les tester en priorité

À vérifier à chaque revue, car un seul suffit à rendre le service « non conforme » :

- [ ] Tout parcours essentiel (formulaire, paiement, connexion, contact) se termine **au clavier seul**, y compris le bouton d'envoi.
- [ ] Aucune animation, vidéo ou carrousel qui démarre seul et dure plus de 5 secondes sans pause ni arrêt.
- [ ] Aucun piège au clavier (modale, menu, éditeur riche, iframe).
- [ ] Le focus est toujours visible et jamais entièrement masqué.
- [ ] Les erreurs de formulaire sont annoncées et identifient le champ.
- [ ] Le contenu essentiel n'est pas uniquement accessible par la souris, le survol ou le glisser.
- [ ] Le captcha ou l'authentification a une alternative.
- [ ] Les contenus qui se mettent à jour (notifications, résultats) sont annoncés (`aria-live` ou `role="status"`).

## Rapport d'audit : colonnes à ajouter dès maintenant

Dans la grille `grille-audit-rgaa-4.1.2.csv`, renseigner en plus :
- **bloquant (oui/non)** : pour chaque non-conformité, selon les critères ci-dessus ;
- **écart WCAG 2.2 (oui/non)** : le défaut relève-t-il d'un critère de succès nouveau ?

Cela permet de recalculer le résultat selon les règles du RGAA 5 (seuil de 50 %, absence de point bloquant) sans refaire l'audit.

## Quand le RGAA 5 sera publié

1. Récupérer le fichier officiel des critères sur accessibilite.numerique.gouv.fr (ou le dépôt DINUM) et la note de version RGAA 4 → RGAA 5.
2. Régénérer les références : `python3 scripts/generer_references.py --source <criteres.json> --version 5.0 --out references`. Si la structure du JSON a changé, le script s'arrête avec un message : adapter la fonction `lire_themes`, ne pas compléter à la main.
3. Mettre à jour `SKILL.md` (nombre de critères, de tests, de thématiques, version applicable) et la section « Déclaration ».
4. Supprimer ce fichier ou le réduire à la table de correspondance 4.1.2 → 5.
5. Tant que le décret n'est pas paru, auditer et déclarer en RGAA 4.1.2.
