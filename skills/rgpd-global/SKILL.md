---
name: rgpd-global
description: Intègre la protection des données personnelles (RGPD, loi Informatique et Libertés) dans la conception, le code et l'exploitation d'un site ou d'une application : bases légales, minimisation, durées de conservation, droits des personnes, sécurité, sous-traitants, cookies et mesure d'audience, violations, environnements de développement. À utiliser pour concevoir un formulaire ou un compte, auditer un traitement de données, rédiger une page de confidentialité ou préparer une mise en conformité.
---

# RGPD : guide global pour le développement

Le RGPD s'applique dès qu'un site ou une application traite une **donnée personnelle** : toute information qui permet d'identifier une personne, directement (nom, e-mail) ou indirectement (identifiant, adresse IP, identifiant de cookie, combinaison de données). Il concerne le développeur parce que de nombreux choix techniques sont des choix de conformité : ce qu'on collecte, où on le range, combien de temps, qui y accède.

Ce skill est un guide d'ingénierie, **pas un avis juridique**. Il aide à repérer les sujets et à poser les bonnes questions. Pour un traitement sensible, à grande échelle ou à risque élevé, recommander un juriste ou le délégué à la protection des données (DPO). Ne jamais inventer d'identité, d'adresse, de numéro d'immatriculation ni de durée de conservation : les demander au responsable du site.

> **Zones protégées** : avant toute modification, chercher les directives `@ai-ignore` et les respecter (voir le skill `ai-ignore`).

## 1. Qui fait quoi

| Rôle | Définition | Exemple |
|---|---|---|
| **Responsable de traitement** | Décide des finalités et des moyens | Le propriétaire du site ou de la boutique |
| **Sous-traitant** | Traite les données pour le compte du responsable | Hébergeur, outil d'e-mailing, paiement, support, mesure d'audience hébergée par un tiers |
| **Personne concernée** | La personne dont on traite les données | Visiteur, client, candidat |

Un développeur freelance qui livre un site est souvent **sous-traitant** de son client ; sur son propre site, il est responsable de traitement. Si le client manipule des données sur un outil que vous administrez, un **contrat de sous-traitance** (article 28) est nécessaire.

## 2. Les principes à intégrer dans le code

1. **Licéité, loyauté, transparence** : une base légale pour chaque traitement, une information claire.
2. **Finalité** : une raison précise et annoncée ; pas de réutilisation incompatible.
3. **Minimisation** : ne collecter que le nécessaire. Un champ « date de naissance » ou « téléphone » doit être justifié.
4. **Exactitude** : permettre la correction.
5. **Limitation de la conservation** : une durée définie, puis suppression ou anonymisation.
6. **Intégrité et confidentialité** : sécurité adaptée au risque.
7. **Responsabilité** : pouvoir **prouver** la conformité (registre, journaux de consentement, documentation).

Dès la conception (« privacy by design ») : se demander, avant d'ajouter un champ ou un outil, *pourquoi*, *combien de temps*, *qui y accède*, *où est-ce stocké*.

## 3. Bases légales (article 6)

Chaque traitement repose sur **une** base :

| Base | Quand | Remarque pour le développement |
|---|---|---|
| Consentement | Newsletter, traceurs non exemptés, prospection selon le cas | Libre, spécifique, éclairé, univoque ; **aussi simple à retirer qu'à donner** ; ne pas précocher. |
| Contrat | Exécuter une commande, un compte, un abonnement | Limiter aux données nécessaires à l'exécution. |
| Obligation légale | Facturation, comptabilité | Durées imposées par la loi. |
| Intérêt légitime | Sécurité, prévention de la fraude, mesure interne | À mettre en balance avec les droits des personnes ; droit d'opposition. |
| Mission d'intérêt public, intérêts vitaux | Rares pour un site privé | |

Le choix de la base se répercute dans le code : un consentement exige un mécanisme d'enregistrement et de retrait ; un contrat non. Voir la fiche « bases légales » du guide RGPD du développeur de la CNIL.

## 4. Collecter : formulaires et comptes

- **Un seul message d'information au point de collecte** : qui est responsable, pourquoi on collecte, base légale, durée, destinataires, droits, comment les exercer, lien vers la politique complète.
- Cases de consentement **non précochées**, une case par finalité (newsletter distincte de la commande).
- Ne pas conditionner un service à un consentement qui n'est pas nécessaire.
- Champs facultatifs marqués comme tels ; pas de donnée sensible sans nécessité (santé, opinions, origine, orientation, biométrie, données judiciaires) : régime renforcé, souvent AIPD.
- **Mineurs** : en France, le consentement numérique d'un mineur de moins de 15 ans requiert l'accord d'un titulaire de l'autorité parentale (à vérifier dans la loi en vigueur) ; éviter de collecter des données de mineurs sans nécessité.
- Pas de **numéro de sécurité sociale** ni de pièce d'identité sans base légale précise.
- Messages d'erreur qui ne révèlent pas si une adresse e-mail a un compte.
- Attributs `autocomplete` corrects : c'est de l'accessibilité et cela évite les saisies répétées.

## 5. Stocker et sécuriser

- Mots de passe : algorithme dédié (Argon2id, bcrypt, scrypt), jamais de hachage rapide seul, jamais en clair.
- Chiffrement : HTTPS partout ; chiffrement au repos pour les données sensibles ; clés hors du dépôt.
- **Accès minimal** : rôles, journal des accès aux données sensibles, comptes d'administration nominatifs avec authentification forte.
- **Pseudonymisation** quand l'identité n'est pas nécessaire (identifiant interne plutôt que e-mail dans les analyses).
- **Journaux (logs)** : pas de donnée personnelle superflue (pas de corps de formulaire, de jeton, de mot de passe, d'e-mail complet) ; durée de conservation définie ; adresses IP tronquées quand possible.
- **Sauvegardes** : chiffrées, avec durée de vie définie ; une suppression doit aussi finir par sortir des sauvegardes (documenter le délai).
- **Séparer** les données d'identité et les données d'usage quand c'est possible.
- Voir `securite-frontend` et `wordpress-woocommerce` pour la mise en œuvre technique.

## 6. Conserver : durées

Une donnée ne se garde pas indéfiniment : la durée dépend de la finalité. La CNIL distingue trois phases : **base active**, **archivage intermédiaire** (accès restreint, pour obligation légale ou preuve), puis **suppression ou anonymisation**.

Repères courants (à confirmer avec le responsable du site et la réglementation applicable) :
- clients : durée de la relation, puis archivage intermédiaire pour les obligations comptables ;
- prospects : durée liée à la prospection, à renouveler après absence d'interaction ;
- cookies et traceurs : le choix de l'internaute (accepté ou refusé) se conserve **6 mois** (bonne pratique CNIL, appréciée au cas par cas) ; un traceur de mesure d'audience exempté dure **13 mois** au plus, ses données **25 mois** au plus ;
- candidatures, comptes inactifs, journaux : à fixer explicitement.

Dans le code : un champ de date de collecte ou de dernière activité, et une **tâche de purge planifiée** qui supprime ou anonymise. Une durée écrite dans la politique mais sans purge n'est pas respectée.

## 7. Droits des personnes

Accès, rectification, effacement, limitation, opposition, portabilité, retrait du consentement, et ne pas faire l'objet d'une décision purement automatisée. Délai de réponse : **un mois** (prolongeable dans des cas précis, avec information de la personne).

À prévoir techniquement :
- **Retrouver** toutes les données d'une personne (base, fichiers, logs, outils tiers, sauvegardes) : cartographier les emplacements dès la conception.
- **Exporter** dans un format lisible et réutilisable (JSON, CSV).
- **Supprimer ou anonymiser** de façon cohérente (cascade), en conservant ce que la loi impose de garder.
- **Vérifier l'identité** du demandeur sans collecter plus de données que nécessaire.
- Un canal de contact clairement indiqué (formulaire, adresse e-mail) et un journal des demandes et de leur traitement.

## 8. Cookies, traceurs et mesure d'audience

Règle de base : le dépôt ou la lecture d'un traceur sur le terminal exige le **consentement**, sauf traceurs strictement nécessaires au service demandé et certains traceurs de mesure d'audience qui respectent des conditions strictes.

Si un bandeau est nécessaire :
- aucun traceur non exempté avant le choix ;
- boutons « Tout accepter » et « Tout refuser » au même niveau et sous une forme équivalente ;
- finalités expliquées avant le choix ; retrait du consentement possible à tout moment, aussi simplement que l'acceptation ;
- choix mémorisé (6 mois conseillés) ;
- preuve du consentement conservée.

Mesure d'audience **sans consentement** possible si : finalité limitée à l'éditeur seul, données statistiques anonymes, aucun croisement, traceur limité à 13 mois sans prolongation, données gardées 25 mois au plus, information claire et moyen simple de s'opposer. Aucun outil n'est exempté par défaut : chaque éditeur vérifie sa configuration. Un seul traceur soumis à consentement fait tomber l'exemption pour l'ensemble. Détails dans le skill `wordpress-woocommerce` (Matomo) et dans les pages « mesure d'audience » de la CNIL.

Inventaire à produire : tous les cookies, `localStorage`, `sessionStorage`, pixels, scripts et iframes tiers (réseaux sociaux, vidéos, cartes, polices, captcha), avec leur finalité, leur durée, leur éditeur et leur base légale.

## 9. Sous-traitants et transferts hors de l'Union européenne

- Pour chaque service tiers qui reçoit des données (hébergeur, e-mailing, analytics, paiement, CDN, support, polices et scripts chargés depuis un tiers) : **contrat de sous-traitance**, localisation des données, finalité.
- **Transferts hors UE** : exigent un mécanisme valable (décision d'adéquation, clauses contractuelles types…) ; à documenter, à faire valider par le responsable.
- Privilégier l'**auto-hébergement** ou des services situés dans l'UE quand cela réduit la complexité.
- Ne pas charger de scripts ou polices depuis un tiers sans nécessité (chaque appel transmet l'adresse IP) ; auto-héberger les polices.
- Ne jamais envoyer de donnée personnelle à un outil tiers (y compris un assistant IA) sans cadre : voir section 11.

## 10. Documentation à tenir

| Document | Contenu |
|---|---|
| **Registre des activités de traitement** | Pour chaque traitement : finalité, catégories de données et de personnes, destinataires, durée, transferts, mesures de sécurité. Modèle dans `references/modeles.md`. |
| **Politique de confidentialité** | Information complète et lisible, en français clair. |
| **Mentions légales** | Éditeur et hébergeur (LCEN) : distinct du RGPD. |
| **Registre des violations** | Toute violation, notifiée ou non. |
| **Analyse d'impact (AIPD)** | Pour les traitements susceptibles d'engendrer un risque élevé ; consulter la liste de la CNIL. |
| **Contrats de sous-traitance** | Avec chaque prestataire. |

Un site personnel ou une petite boutique a malgré tout des obligations : registre, information, durées, sécurité. La taille change l'effort, pas le principe.

## 11. Violations de données

Une violation est une atteinte à la sécurité qui entraîne la destruction, la perte, l'altération, la divulgation ou l'accès non autorisé à des données personnelles (fuite, piratage, mauvais envoi, perte d'appareil).

1. **Contenir** : couper l'accès, changer les secrets, isoler le système.
2. **Documenter** dans le registre interne (nature, personnes et données concernées, conséquences, mesures) : **toute** violation, notifiée ou non.
3. **Notifier la CNIL** dans les **72 heures** si possible après en avoir pris connaissance, lorsqu'elle présente un risque pour les droits et libertés des personnes ; si le délai est dépassé, expliquer le retard. Téléservice de notification de la CNIL.
4. **Informer les personnes** dans les meilleurs délais si le risque est **élevé**.

À tenir prêt avant l'incident : qui décide, qui contacte, où est le registre, comment révoquer les accès. Pour un développeur sous-traitant : **prévenir le client sans délai** (c'est lui, responsable de traitement, qui notifie).

## 12. Développer sans risquer de fuite

- **Pas de données réelles dans les environnements de test ou de développement** : données fictives ou anonymisées ; si une copie de production est inévitable, la protéger comme la production et la purger.
- Pas de dump de base, de `.env`, de logs ou de captures d'écran avec des données personnelles dans le dépôt (voir `.gitignore`).
- **Outils d'assistance IA et services tiers** : ne pas coller de données personnelles (listes de clients, e-mails, extraits de base) dans un outil externe sans accord du responsable et cadre contractuel. Utiliser des échantillons fictifs.
- Captures d'écran et démonstrations : masquer ou inventer les noms et e-mails.
- Journalisation de débogage : désactivée en production, et sans donnée personnelle.
- Dépendances et scripts tiers : chaque ajout est un destinataire potentiel de données ; vérifier ce qu'il envoie (onglet Réseau).

## 13. Procédure d'audit

1. **Cartographier** les données : formulaires, comptes, paiements, e-mails, logs, outils tiers, cookies, sauvegardes.
2. Pour chaque traitement : finalité, base légale, données, durée, accès, destinataires, localisation.
3. **Contrôler le site réel** : onglet Réseau (requêtes tierces avant tout choix), Application (cookies, stockage), code source (scripts, pixels), formulaires (cases, textes d'information).
4. **Contrôler la sécurité** : HTTPS, en-têtes, mots de passe, droits d'accès, journaux.
5. **Contrôler l'exercice des droits** : un canal existe-t-il, une procédure est-elle écrite, l'export et la suppression fonctionnent-ils ?
6. **Contrôler les documents** : politique, registre, contrats.
7. Prioriser : exposition de données ou traceur non consenti > durée sans purge > information manquante > documentation.

## Format de rapport

```
[ÉLEVÉ] Traceur tiers chargé avant tout consentement
Preuve : requête vers pixel.exemple.com au chargement de la page d'accueil (onglet Réseau), cookie _px déposé (13 mois).
Impact : dépôt de traceur sans consentement ; traitement hors exemption de mesure d'audience.
Correctif : charger le script seulement après consentement, ou le retirer.
Vérification : onglet Réseau et Application après refus : aucune requête ni cookie.
```

Terminer par ce qui n'a pas pu être vérifié (outils tiers non inspectés, durées de conservation à confirmer, contrats non consultés) et rappeler que ce rapport n'est pas un avis juridique.

## Références officielles

- CNIL, guide RGPD du développeur : https://www.cnil.fr/fr/guide-rgpd-du-developpeur
- CNIL, cookies et autres traceurs : https://www.cnil.fr/fr/cookies-et-autres-traceurs
- CNIL, mesure d'audience : https://www.cnil.fr/fr/solutions-pour-la-mesure-daudience
- CNIL, violations de données : https://www.cnil.fr/fr/violations-de-donnees-personnelles-les-regles-suivre
- CNIL, registre des traitements et AIPD : https://www.cnil.fr/fr/rgpd-et-programmes-de-conformite
