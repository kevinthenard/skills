# Versions d'Edge : instantané daté

**Instantané du 10 décembre 2026**, d'après la page « Microsoft Edge release schedule » de Microsoft Learn (https://learn.microsoft.com/deployedge/microsoft-edge-release-schedule). Les dates annoncées sont approximatives et peuvent bouger. **Avant d'utiliser ce tableau dans un rapport, rouvrir la page de Microsoft et corriger.**

| Version | Statut au 10/12/2026 | Beta | Stable | Extended Stable |
|---|---|---|---|---|
| 150 | publiée | 11 juin 2026 | 2 juillet 2026 | 2 juillet 2026 |
| 151 | publiée | 10 juillet 2026 | 31 juillet 2026 | non |
| 152 | publiée | 6 août 2026 | 27 août 2026 | 27 août 2026 |
| 153 | publiée | 25 août 2026 | 10 septembre 2026 | non |
| 154 | publiée | 8 septembre 2026 | 24 septembre 2026 | non |
| 155 | publiée | 23 septembre 2026 | 8 octobre 2026 | non |
| 156 | publiée | 6 octobre 2026 | 22 octobre 2026 | 22 octobre 2026 |
| 157 | publiée | 20 octobre 2026 | 5 novembre 2026 | non |
| 158 | publiée | 4 novembre 2026 | 19 novembre 2026 | non |
| 159 | prévue | 19 novembre 2026 | semaine du 10 décembre 2026 | non |
| 160 | prévue | 8 décembre 2026 | semaine du 7 janvier 2027 | semaine du 7 janvier 2027 |

Lecture :
- **Cadence Stable** : une version majeure toutes les deux semaines depuis la 152 ; les semaines exactes dépendent des fêtes et des déploiements progressifs (la date de la colonne Stable est le début du déploiement progressif).
- **Extended Stable** : 150, 152, 156, 160 dans cette plage, puis une version sur quatre (164, 168…).
- Une organisation sur Extended Stable 156 reçoit les fonctionnalités des versions 157 à 160 d'un seul bloc avec la 160 : **l'écart à analyser couvre quatre versions**.

## Politiques utiles pour la gestion des versions

| Politique | Rôle |
|---|---|
| `TargetChannel` | Canal cible par application (Stable, Extended Stable, Beta, Dev). |
| `TargetVersionPrefix` | Version cible précise par canal. Épingler sans avancer expose aux failles corrigées plus tard. |
| `RollbackToTargetVersion` | Autorise le retour à la version cible. |
| `UpdateDefault`, `Update` | Comportement des mises à jour (autorisées, manuelles, désactivées). |
| `AutoUpdateCheckPeriodMinutes` | Fréquence de vérification. |
| `UpdatesSuppressed` | Plage quotidienne sans vérification. |

Référence : https://learn.microsoft.com/deployedge/microsoft-edge-update-policies

## Sources à consulter pour chaque transition

- Calendrier : https://learn.microsoft.com/deployedge/microsoft-edge-release-schedule
- Notes de version Stable : https://learn.microsoft.com/deployedge/microsoft-edge-relnote-stable-channel
- Notes de version Beta : https://learn.microsoft.com/deployedge/microsoft-edge-relnote-beta-channel
- Canaux : https://learn.microsoft.com/deployedge/microsoft-edge-channels
- Cycle de vie : https://learn.microsoft.com/deployedge/microsoft-edge-support-lifecycle
- Baseline : https://web.dev/baseline
