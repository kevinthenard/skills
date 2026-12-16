# Critères RGAA 4.1.2 — 106 critères, 13 thématiques

Source : RGAA 4.1.2, DINUM (https://accessibilite.numerique.gouv.fr), Licence ouverte Etalab 2.0. Chaque critère renvoie aux critères de succès WCAG 2.1 correspondants (niveau entre parenthèses).

Un critère est **conforme** si tous ses tests sont validés, **non conforme** si l'un échoue, **non applicable** si le contenu concerné n'existe pas. Le détail des tests unitaires est dans `tests.md`.

## 1. Images (9 critères)

- **1.1** — Chaque image porteuse d’information a-t-elle une alternative textuelle ? _(WCAG : 1.1.1 Non-text Content (A))_
- **1.2** — Chaque image de décoration est-elle correctement ignorée par les technologies d’assistance ? _(WCAG : 1.1.1 Non-text Content (A) ; 4.1.2 Name, Role, Value (A))_
- **1.3** — Pour chaque image porteuse d’information ayant une alternative textuelle, cette alternative est-elle pertinente (hors cas particuliers) ? _(WCAG : 1.1.1 Non-text Content (A) ; 4.1.2 Name, Role, Value (A))_
- **1.4** — Pour chaque image utilisée comme CAPTCHA ou comme image-test, ayant une alternative textuelle, cette alternative permet-elle d’identifier la nature et la fonction de l’image ? _(WCAG : 1.1.1 Non-text Content (A))_
- **1.5** — Pour chaque image utilisée comme CAPTCHA, une solution d’accès alternatif au contenu ou à la fonction du CAPTCHA est-elle présente ? _(WCAG : 1.1.1 Non-text Content (A))_
- **1.6** — Chaque image porteuse d’information a-t-elle, si nécessaire, une description détaillée ? _(WCAG : 1.1.1 Non-text Content (A))_
- **1.7** — Pour chaque image porteuse d’information ayant une description détaillée, cette description est-elle pertinente ? _(WCAG : 1.1.1 Non-text Content (A))_
- **1.8** — Chaque image texte porteuse d’information, en l’absence d’un mécanisme de remplacement, doit si possible être remplacée par du texte stylé. Cette règle est-elle respectée (hors cas particuliers) ? _(WCAG : 1.4.5 Images of Text (AA))_
- **1.9** — Chaque légende d’image est-elle, si nécessaire, correctement reliée à l’image correspondante ? _(WCAG : 1.1.1 Non-text Content (A) ; 4.1.2 Name, Role, Value (A))_

## 2. Cadres (2 critères)

- **2.1** — Chaque cadre a-t-il un titre de cadre ? _(WCAG : 4.1.2 Name, Role, Value (A))_
- **2.2** — Pour chaque cadre ayant un titre de cadre, ce titre de cadre est-il pertinent ? _(WCAG : 4.1.2 Name, Role, Value (A))_

## 3. Couleurs (3 critères)

- **3.1** — Dans chaque page web, l’information ne doit pas être donnée uniquement par la couleur. Cette règle est-elle respectée ? _(WCAG : 1.3.1 Info and Relationships (A) ; 1.4.1 Use of color (A))_
- **3.2** — Dans chaque page web, le contraste entre la couleur du texte et la couleur de son arrière-plan est-il suffisamment élevé (hors cas particuliers) ? _(WCAG : 1.4.3 Contrast (Minimum) (AA))_
- **3.3** — Dans chaque page web, les couleurs utilisées dans les composants d’interface ou les éléments graphiques porteurs d’informations sont-elles suffisamment contrastées (hors cas particuliers) ? _(WCAG : 1.4.11 Non-text Contrast (AA))_

## 4. Multimédia (13 critères)

- **4.1** — Chaque média temporel pré-enregistré a-t-il, si nécessaire, une transcription textuelle ou une audiodescription (hors cas particuliers) ? _(WCAG : 1.2.1 Audio-only and Video-only (Prerecorded) (A) ; 1.2.3 Audio Description or Media Alternative (Prerecorded) (A))_
- **4.2** — Pour chaque média temporel pré-enregistré ayant une transcription textuelle ou une audiodescription synchronisée, celles-ci sont-elles pertinentes (hors cas particuliers) ? _(WCAG : 1.2.1 Audio-only and Video-only (Prerecorded) (A) ; 1.2.3 Audio Description or Media Alternative (Prerecorded) (A))_
- **4.3** — Chaque média temporel synchronisé pré-enregistré a-t-il, si nécessaire, des sous-titres synchronisés (hors cas particuliers) ? _(WCAG : 1.2.2 Captions (Prerecorded) (A))_
- **4.4** — Pour chaque média temporel synchronisé pré-enregistré ayant des sous-titres synchronisés, ces sous-titres sont-ils pertinents ? _(WCAG : 1.2.2 Captions (Prerecorded) (A))_
- **4.5** — Chaque média temporel pré-enregistré a-t-il, si nécessaire, une audiodescription synchronisée (hors cas particuliers) ? _(WCAG : 1.2.5 Audio Description (Prerecorded) (AA))_
- **4.6** — Pour chaque média temporel pré-enregistré ayant une audiodescription synchronisée, celle-ci est-elle pertinente ? _(WCAG : 1.2.5 Audio Description (Prerecorded) (AA))_
- **4.7** — Chaque média temporel est-il clairement identifiable (hors cas particuliers) ? _(WCAG : 1.1.1 Non-text Content (A))_
- **4.8** — Chaque média non temporel a-t-il, si nécessaire, une alternative (hors cas particuliers) ? _(WCAG : 1.1.1 Non-text Content (A))_
- **4.9** — Pour chaque média non temporel ayant une alternative, cette alternative est-elle pertinente ? _(WCAG : 1.1.1 Non-text Content (A))_
- **4.10** — Chaque son déclenché automatiquement est-il contrôlable par l’utilisateur ? _(WCAG : 1.4.2 Audio Control (A))_
- **4.11** — La consultation de chaque média temporel est-elle, si nécessaire, contrôlable par le clavier et tout dispositif de pointage ? _(WCAG : 2.1.1 Keyboard (A) ; 2.1.2 No Keyboard Trap (A))_
- **4.12** — La consultation de chaque média non temporel est-elle contrôlable par le clavier et tout dispositif de pointage ? _(WCAG : 2.1.1 Keyboard (A) ; 2.1.2 No Keyboard Trap (A))_
- **4.13** — Chaque média temporel et non temporel est-il compatible avec les technologies d’assistance (hors cas particuliers) ? _(WCAG : 4.1.2 Name, role, Value (A))_

## 5. Tableaux (8 critères)

- **5.1** — Chaque tableau de données complexe a-t-il un résumé ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.2** — Pour chaque tableau de données complexe ayant un résumé, celui-ci est-il pertinent ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.3** — Pour chaque tableau de mise en forme, le contenu linéarisé reste-t-il compréhensible ? _(WCAG : 1.3.2 Meaningful Sequence (A) ; 4.1.2 Name, Role, Value (A))_
- **5.4** — Pour chaque tableau de données ayant un titre, le titre est-il correctement associé au tableau de données ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.5** — Pour chaque tableau de données ayant un titre, celui-ci est-il pertinent ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.6** — Pour chaque tableau de données, chaque en-tête de colonne et chaque en-tête de ligne sont-ils correctement déclarés ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.7** — Pour chaque tableau de données, la technique appropriée permettant d’associer chaque cellule avec ses en-têtes est-elle utilisée (hors cas particuliers) ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **5.8** — Chaque tableau de mise en forme ne doit pas utiliser d’éléments propres aux  tableaux de données. Cette règle est-elle respectée ? _(WCAG : 1.3.1 Info and Relationships (A))_

## 6. Liens (2 critères)

- **6.1** — Chaque lien est-il explicite (hors cas particuliers) ? _(WCAG : 1.1.1 Non-text Content (A) ; 2.4.4 Link Purpose (In Context) (A) ; 2.5.3 Label in Name (A))_
- **6.2** — Dans chaque page web, chaque lien a-t-il un intitulé ? _(WCAG : 1.1.1 Non-text Content (A) ; 2.4.4 Link Purpose (In Context) (A))_

## 7. Scripts (5 critères)

- **7.1** — Chaque script est-il, si nécessaire, compatible avec les technologies d’assistance ? _(WCAG : 2.5.3 Label in Name (A) ; 4.1.2 Name, Role, Value (A))_
- **7.2** — Pour chaque script ayant une alternative, cette alternative est-elle pertinente ? _(WCAG : 1.1.1 Non-text Content (A) ; 4.1.2 Name, Role, Value (A))_
- **7.3** — Chaque script est-il contrôlable par le clavier et par tout dispositif de pointage (hors cas particuliers) ? _(WCAG : 1.3.1 Info and Relationships (A) ; 2.1.1 Keyboard (A) ; 2.4.7 Focus Visible (AA))_
- **7.4** — Pour chaque script qui initie un changement de contexte, l’utilisateur est-il averti ou en a-t-il le contrôle ? _(WCAG : 3.2.1 On Focus (A) ; 3.2.2 On Input (A))_
- **7.5** — Dans chaque page web, les messages de statut sont-ils correctement restitués par les technologies d’assistance ? _(WCAG : 4.1.3 Status Messages (AA))_

## 8. Éléments obligatoires (10 critères)

- **8.1** — Chaque page web est-elle définie par un type de document ? _(WCAG : 4.1.1 Parsing (A))_
- **8.2** — Pour chaque page web, le code source généré est-il valide selon le type de document spécifié ? _(WCAG : 4.1.1 Parsing (A) ; 4.1.2 Name, Role, Value (A))_
- **8.3** — Dans chaque page web, la langue par défaut est-elle présente ? _(WCAG : 3.1.1 Language of Page (A))_
- **8.4** — Pour chaque page web ayant une langue par défaut, le code de langue est-il pertinent ? _(WCAG : 3.1.1 Language of Page (A))_
- **8.5** — Chaque page web a-t-elle un titre de page ? _(WCAG : 2.4.2 Page Titled (A))_
- **8.6** — Pour chaque page web ayant un titre de page, ce titre est-il pertinent ? _(WCAG : 2.4.2 Page Titled (A))_
- **8.7** — Dans chaque page web, chaque changement de langue est-il indiqué dans le code source (hors cas particuliers) ? _(WCAG : 3.1.2 Language of Parts (AA))_
- **8.8** — Dans chaque page web, le code de langue de chaque changement de langue est-il valide et pertinent ? _(WCAG : 3.1.2 Language of Parts (AA))_
- **8.9** — Dans chaque page web, les balises ne doivent pas être utilisées uniquement à des fins de présentation. Cette règle est-elle respectée ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **8.10** — Dans chaque page web, les changements du sens de lecture sont-ils signalés ? _(WCAG : 1.3.2 Meaningful Sequence (A))_

## 9. Structuration de l’information (4 critères)

- **9.1** — Dans chaque page web, l’information est-elle structurée par l’utilisation appropriée de titres ? _(WCAG : 1.3.1 Info and Relationships (A) ; 2.4.1 Bypass Blocks (A) ; 2.4.6 Headings and Labels (AA) ; 4.1.2 Name, Role, Value (A))_
- **9.2** — Dans chaque page web, la structure du document est-elle cohérente (hors cas particuliers) ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **9.3** — Dans chaque page web, chaque liste est-elle correctement structurée ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **9.4** — Dans chaque page web, chaque citation est-elle correctement indiquée ? _(WCAG : 1.3.1 Info and Relationships (A))_

## 10. Présentation de l’information (14 critères)

- **10.1** — Dans le site web, des feuilles de styles sont-elles utilisées pour contrôler la présentation de l’information ? _(WCAG : 1.3.1 Info and Relationships (A) ; 1.3.2 Meaningful Sequence (A))_
- **10.2** — Dans chaque page web, le contenu visible porteur d’information reste-t-il présent lorsque les feuilles de styles sont désactivées ? _(WCAG : 1.1.1 Non-text Content (A) ; 1.3.1 Info and Relationships (A))_
- **10.3** — Dans chaque page web, l’information reste-t-elle compréhensible lorsque les feuilles de styles sont désactivées ? _(WCAG : 1.3.2 Meaningful Sequence (A) ; 2.4.3 Focus Order (A))_
- **10.4** — Dans chaque page web, le texte reste-t-il lisible lorsque la taille des caractères est augmentée jusqu’à 200 %, au moins (hors cas particuliers) ? _(WCAG : 1.4.4 Resize Text (AA))_
- **10.5** — Dans chaque page web, les déclarations CSS de couleurs de fond d’élément et de police sont-elles correctement utilisées ? _(WCAG : 1.4.3 Contrast (Minimum) (AA))_
- **10.6** — Dans chaque page web, chaque lien dont la nature n’est pas évidente est-il visible par rapport au texte environnant ? _(WCAG : 1.4.1 Use of Color (A))_
- **10.7** — Dans chaque page web, pour chaque élément recevant le focus, la prise de focus est-elle visible ? _(WCAG : 1.4.1 Use of Color (A) ; 2.4.7 Focus Visible (AA))_
- **10.8** — Pour chaque page web, les contenus cachés ont-ils vocation à être ignorés par les technologies d’assistance ? _(WCAG : 1.3.2 Meaningful Sequence (A) ; 4.1.2 Name, Role, Value (A))_
- **10.9** — Dans chaque page web, l’information ne doit pas être donnée uniquement par la forme, taille ou position. Cette règle est-elle respectée ? _(WCAG : 1.3.3 Sensory Characteristics (A) ; 1.4.1 Use of Color (A))_
- **10.10** — Dans chaque page web, l’information ne doit pas être donnée par la forme, taille ou position uniquement. Cette règle est-elle implémentée de façon pertinente ? _(WCAG : 1.3.3 Sensory Characteristics (A) ; 1.4.1 Use of Color (A))_
- **10.11** — Pour chaque page web, les contenus peuvent-ils être présentés sans perte d’information ou de fonctionnalité et sans avoir recours soit à un défilement vertical pour une fenêtre ayant une hauteur de 256 px, soit à un défilement horizontal pour une fenêtre ayant une largeur de 320 px (hors cas particuliers) ? _(WCAG : 1.4.10 Reflow (AA))_
- **10.12** — Dans chaque page web, les propriétés d’espacement du texte peuvent-elles être redéfinies par l’utilisateur sans perte de contenu ou de fonctionnalité (hors cas particuliers) ? _(WCAG : 1.4.12 Text Spacing (AA))_
- **10.13** — Dans chaque page web, les contenus additionnels apparaissant à la prise de focus ou au survol d’un composant d’interface sont-ils contrôlables par l’utilisateur (hors cas particuliers) ? _(WCAG : 1.4.13 Content on Hover or Focus (AA))_
- **10.14** — Dans chaque page web, les contenus additionnels apparaissant via les styles CSS uniquement peuvent-ils être rendus visibles au clavier et par tout dispositif de pointage ? _(WCAG : 2.1.1 Keyboard (A))_

## 11. Formulaires (13 critères)

- **11.1** — Chaque champ de formulaire a-t-il une étiquette ? _(WCAG : 1.3.1 Info and Relationships (A) ; 2.4.6 Headings and Labels (AA) ; 3.3.2 Labels or Instructions (A) ; 4.1.2 Name, Role, Value (A))_
- **11.2** — Chaque étiquette associée à un champ de formulaire est-elle pertinente (hors cas particuliers) ? _(WCAG : 2.4.6 Headings and Labels (AA) ; 2.5.3 Label in Name (A) ; 3.3.2 Labels or Instructions (A))_
- **11.3** — Dans chaque formulaire, chaque étiquette associée à un champ de formulaire ayant la même fonction et répétée plusieurs fois dans une même page ou dans un ensemble de pages est-elle cohérente ? _(WCAG : 3.2.4 Consistent Identification (AA))_
- **11.4** — Dans chaque formulaire, chaque étiquette de champ et son champ associé sont-ils accolés (hors cas particuliers) ? _(WCAG : 3.3.2 Labels or Instructions (A))_
- **11.5** — Dans chaque formulaire, les champs de même nature sont-ils regroupés, si nécessaire ? _(WCAG : 1.3.1 Info and Relationships (A) ; 3.3.2 Labels or Instructions (A))_
- **11.6** — Dans chaque formulaire, chaque regroupement de champs de même nature a-t-il une légende ? _(WCAG : 1.3.1 Info and Relationships (A) ; 3.3.2 Labels or Instructions (A))_
- **11.7** — Dans chaque formulaire, chaque légende associée à un regroupement de champs de même nature est-elle pertinente ? _(WCAG : 1.3.1 Info and Relationships (A) ; 3.3.2 Labels or Instructions (A))_
- **11.8** — Dans chaque formulaire, les items de même nature d’une liste de choix sont-ils regroupés de manière pertinente ? _(WCAG : 1.3.1 Info and Relationships (A))_
- **11.9** — Dans chaque formulaire, l’intitulé de chaque bouton est-il pertinent (hors cas particuliers) ? _(WCAG : 2.5.3 Label in Name (A) ; 4.1.2 Name, Role, Value (A))_
- **11.10** — Dans chaque formulaire, le contrôle de saisie est-il utilisé de manière pertinente (hors cas particuliers) ? _(WCAG : 3.3.1 Error Identification (A) ; 3.3.2 Labels or Instructions (A))_
- **11.11** — Dans chaque formulaire, le contrôle de saisie est-il accompagné, si nécessaire, de suggestions facilitant la correction des erreurs de saisie ? _(WCAG : 3.3.3 Error Suggestion (AA))_
- **11.12** — Pour chaque formulaire qui modifie ou supprime des données, ou qui transmet des réponses à un test ou à un examen, ou dont la validation a des conséquences financières ou juridiques, les données saisies peuvent-elles être modifiées, mises à jour ou récupérées par l’utilisateur ? _(WCAG : 3.3.4 Error Prevention (Legal, Financial, Data) (AA))_
- **11.13** — La finalité d’un champ de saisie peut-elle être déduite pour faciliter le remplissage automatique des champs avec les données de l’utilisateur ? _(WCAG : 1.3.5 Identify Input Purpose (AA))_

## 12. Navigation (11 critères)

- **12.1** — Chaque ensemble de pages dispose-t-il de deux systèmes de navigation différents, au moins (hors cas particuliers) ? _(WCAG : 2.4.5 Multiple Ways (AA))_
- **12.2** — Dans chaque ensemble de pages, le menu et les barres de navigation sont-ils toujours à la même place (hors cas particuliers) ? _(WCAG : 3.2.3 Consistent Navigation (AA))_
- **12.3** — La page « plan du site » est-elle pertinente ? _(WCAG : 2.4.5 Multiple Ways (AA))_
- **12.4** — Dans chaque ensemble de pages, la page « plan du site » est-elle accessible à partir d’une fonctionnalité identique ? _(WCAG : 2.4.5 Multiple Ways (AA) ; 3.2.3 Consistent Navigation (AA))_
- **12.5** — Dans chaque ensemble de pages, le moteur de recherche est-il atteignable de manière identique ? _(WCAG : 3.2.3 Consistent Navigation (AA))_
- **12.6** — Les zones de regroupement de contenus présentes dans plusieurs pages web (zones d’en-tête, de navigation principale, de contenu principal, de pied de page et de moteur de recherche) peuvent-elles être atteintes ou évitées ? _(WCAG : 1.3.1 Info and Relationships (A) ; 2.4.1 Bypass Blocks (A) ; 4.1.2 Name, Role, Value (A))_
- **12.7** — Dans chaque page web, un lien d’évitement ou d’accès rapide à la zone de contenu principal est-il présent (hors cas particuliers) ? _(WCAG : 2.4.1 Bypass Blocks (A) ; 2.4.3 Focus Order (A) ; 3.2.3 Consistent Navigation (AA))_
- **12.8** — Dans chaque page web, l’ordre de tabulation est-il cohérent ? _(WCAG : 2.4.3 Focus Order (A))_
- **12.9** — Dans chaque page web, la navigation ne doit pas contenir de piège au clavier. Cette règle est-elle respectée ? _(WCAG : 2.1.1 Keyboard (A) ; 2.1.2 No Keyboard Trap (A))_
- **12.10** — Dans chaque page web, les raccourcis clavier n’utilisant qu’une seule touche (lettre minuscule ou majuscule, ponctuation, chiffre ou symbole) sont-ils contrôlables par l’utilisateur ? _(WCAG : 2.1.4 Character Key Shortcuts (A))_
- **12.11** — Dans chaque page web, les contenus additionnels apparaissant au survol, à la prise de focus ou à l’activation d’un composant d’interface sont-ils si nécessaire atteignables au clavier ? _(WCAG : 2.1.1 Keyboard (A))_

## 13. Consultation (12 critères)

- **13.1** — Pour chaque page web, l’utilisateur a-t-il le contrôle de chaque limite de temps modifiant le contenu (hors cas particuliers) ? _(WCAG : 2.2.1 Timing Adjustable (A) ; 2.2.2 Pause, Stop, Hide (A))_
- **13.2** — Dans chaque page web, l’ouverture d’une nouvelle fenêtre ne doit pas être déclenchée sans action de l’utilisateur. Cette règle est-elle respectée ? _(WCAG : 3.2.1 On focus (A))_
- **13.3** — Dans chaque page web, chaque document bureautique en téléchargement possède-t-il, si nécessaire, une version accessible (hors cas particuliers) ? _(WCAG : 1.1.1 Non-text Content (A) ; 1.3.1 Info and Relationships (A) ; 1.3.2 Meaningful Sequence (A) ; 2.4.1 Bypass Blocks (A) ; 2.4.3 Focus Order (A) ; 3.1.1 Language of Page (A) ; 4.1.2 Name, Role, Value (A))_
- **13.4** — Pour chaque document bureautique ayant une version accessible, cette version offre-t-elle la même information ? _(WCAG : 1.1.1 Non-text Content (A) ; 1.3.1 Info and Relationships (A) ; 1.3.2 Meaningful Sequence (A) ; 2.4.1 Bypass Blocks (A) ; 2.4.3 Focus Order (A) ; 3.1.1 Language of Page (A) ; 4.1.2 Name, Role, Value (A))_
- **13.5** — Dans chaque page web, chaque contenu cryptique (art ASCII, émoticône, syntaxe cryptique) a-t-il une alternative ? _(WCAG : 1.1.1 Non-text Content (A))_
- **13.6** — Dans chaque page web, pour chaque contenu cryptique (art ASCII, émoticône, syntaxe cryptique) ayant une alternative, cette alternative est-elle pertinente ? _(WCAG : 1.1.1 Non-text Content (A))_
- **13.7** — Dans chaque page web, les changements brusques de luminosité ou les effets de flash sont-ils correctement utilisés ? _(WCAG : 2.3.1 Three Flashes or Below Threshold (A))_
- **13.8** — Dans chaque page web, chaque contenu en mouvement ou clignotant est-il contrôlable par l’utilisateur ? _(WCAG : 2.2.1 Timing Adjustable (A) ; 2.2.2 Pause, Stop, Hide (A))_
- **13.9** — Dans chaque page web, le contenu proposé est-il consultable quelle que soit l’orientation de l’écran (portrait ou paysage) (hors cas particuliers) ? _(WCAG : 1.3.4 Orientation (AA))_
- **13.10** — Dans chaque page web, les fonctionnalités utilisables ou disponibles au moyen d’un geste complexe peuvent-elles être également disponibles au moyen d’un geste simple (hors cas particuliers) ? _(WCAG : 2.5.1 Pointer Gestures (A))_
- **13.11** — Dans chaque page web, les actions déclenchées au moyen d’un dispositif de pointage sur un point unique de l’écran peuvent-elles faire l’objet d’une annulation (hors cas particuliers) ? _(WCAG : 2.5.2 Pointer Cancellation (A))_
- **13.12** — Dans chaque page web, les fonctionnalités qui impliquent un mouvement de l’appareil ou vers l’appareil peuvent-elles être satisfaites de manière alternative (hors cas particuliers) ? _(WCAG : 2.5.4 Motion Actuation (A))_
