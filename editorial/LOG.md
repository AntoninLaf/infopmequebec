# Journal éditorial

## 2026-11-08 — lancement
- Site créé (générateur `build.py`, GitHub Pages, domaine infopmequebec.com).
- Publié : /emplois-ete-canada-2027-date-limite/ — source : canada.ca (guide du demandeur EEC, modifié le 2026-10-27; page critères).
  - Note : la page « qui peut présenter une demande » affichait encore les dates 2025 ; les critères (6-16 semaines, 30-40 h) y sont repris, les dates 2027 viennent du guide du demandeur.
- Publié : /festivals-evenements-touristiques-2027-aide-financiere/ — sources : communiqué Québec.ca du 2026-11-04 + page du programme.
- Pages : à propos, politique éditoriale, corrections.
- Corrections : via GitHub Issues (compte GitHub requis = filtre anti-robots). Antonin ne veut être avisé que des signalements qui méritent enquête.
- Éditeur affiché : Acteur Social (Montréal), confirmé tacitement par Antonin.

## 2026-11-08 (soir) — préparation trafic
- IndexNow ajouté : clé dans `site.yml` (`indexnow_key`), fichier de clé généré par `build.py` à la racine de `docs/`. Étape 8b ajoutée à la routine de CLAUDE.md.
- Stratégie de trafic sur 12 mois ajoutée à CLAUDE.md (fondation, pages de référence par programme, moteurs IA, Discover, autorité, monétisation plus tard).
- Bing Webmaster Tools : site ajouté par Antonin (import depuis Search Console), 2026-11-08.
- IndexNow testé avec WebFetch sur les 2 articles et /calendrier/ : requêtes acceptées (réponse vide, aucune erreur). Une réponse vide sans erreur = succès.

## 2026-11-09
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 2027 et festivals vérifiés le 2026-11-08; dates limites 2 et 3 décembre inchangées).
- Publié : /paupme-tarifs-douaniers-pret-150000-admissibilite/ — sources : quebec.ca (page du programme, mise à jour 2026-10-19; communiqué du 2026-08-28) + cadre normatif 2026-2028 (version 2026-08-27, PDF diffusé par la MRC des Chenaux).
  - Note : la page quebec.ca dit « prêt ou garanties de prêt » et « garantie ou cautionnement de l'entreprise »; le cadre normatif précise « aucune garantie ni caution personnelle ». Ancien seuil minimal de CA non publié : non mentionné.
- Publié : /iria-dec-intelligence-artificielle-pme-quebec/ — sources : page IRIA de DEC (modifiée 2026-10-13) + communiqué DEC du 2026-07-15.
  - Correction de nos notes : financement fédéral total maintenant 700 M$ (pas 38,2 M$) et mise en œuvre par DEC jusqu'au 31 mars 2031 (pas 2029). Aucun maximum par projet publié.
- Écarté : DÉPART — guide de mai 2026 vérifié (contribution non remboursable 15 000 $ à 150 000 $ selon le communiqué de mars 2025, projets terminés au plus tard le 31 décembre 2028), mais l'état actuel de la période de dépôt n'est confirmé par aucune source officielle consultée. À revérifier sur investquebec.com.
- Écarté : appel de projets Primo-adoptants (date limite 4 novembre 2026, passée).
- IndexNow : ÉCHEC pour les 2 nouvelles URL et /calendrier/ (WebFetch refusé : PROVENANCE_REQUIRED, permission non accordée pendant l'exécution planifiée). À relancer à la prochaine exécution.
- Veille : les pages de liste quebec.ca/nouvelles et DEC/nouvelles n'ont pas pu être lues directement (même refus); veille faite par recherche web puis lecture des pages officielles trouvées.

## 2026-11-10
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (dates limites EEC 3 déc. et festivals 2 déc. vérifiées le 2026-11-08; PAUPME et IRIA vérifiés le 2026-11-09).
- Publié : /programme-depart-subvention-pme-regions-125000/ — sources : cadre normatif 2026-2027 du programme (MEIE, version 2026-05-27, décret 784-2026) + guide de présentation DÉPART d'IQ (mai 2026) + communiqué de réouverture (18 mars 2025).
  - Notes : maximum 125 000 $ par demande dans le cadre 2026-2027 (le communiqué de 2025 disait 150 000 $ : écart signalé dans l'article). Demandes en continu, autorisation au plus tard le 31 mars 2027 (pas de champ `deadline` : ce n'est pas une date limite de dépôt). Le cadre n'utilise pas l'acronyme DÉPART (le nom complet et le fichier CN_DEPART concordent avec le guide). Page investquebec.com du programme non lisible (PROVENANCE_REQUIRED).
- Publié : /fin-prets-pardonnables-entreprises-quebec/ — sources : communiqués du 9 novembre 2026 du cabinet du ministre du Développement économique, de l'Innovation et de l'Énergie et du cabinet du premier ministre (diffusés par CNW; aucune version quebec.ca trouvée).
  - Notes : aucun programme nommé, aucune règle de transition. Retiré faute de vérification mot à mot : la mention d'une baisse d'impôts des PME (2e communiqué). À suivre : modalités de la révision des outils d'aide (ESSOR, etc.).
- Contexte : nouveau gouvernement (premier ministre Paul St-Pierre Plamondon; ministre de l'Économie Stéphane Paquet). Les communiqués de quebec.ca des anciens cabinets sont archivés au 21 octobre 2026 : revérifier les programmes avant de s'y fier.
- Écarté : Productivité-Compétences (CPMT) — appel « Formation en IA » fermé le 1er juin 2026; appel « Formation aux gestionnaires » (8 avril 2026, 10 M$, promoteurs collectifs) sans date limite confirmée; page CPMT non lisible (PROVENANCE_REQUIRED).
- IndexNow : ÉCHEC encore (PROVENANCE_REQUIRED sur api.indexnow.org et bing.com, toutes URL). Deuxième exécution de suite : l'autorisation de WebFetch vers api.indexnow.org doit être accordée par Antonin dans les réglages de la tâche planifiée. À signaler dans le rapport mensuel du 1er décembre. URL en attente : /paupme-tarifs-douaniers-pret-150000-admissibilite/, /iria-dec-intelligence-artificielle-pme-quebec/, /calendrier/, /programme-depart-subvention-pme-regions-125000/, /fin-prets-pardonnables-entreprises-quebec/.

## 2026-11-11
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. vérifiés le 2026-11-08; aucun changement repéré dans la veille pour PAUPME, IRIA, DÉPART, prêts pardonnables).
- Publié : /budget-federal-2026-pme-megadeduction-productivite/ — source : document du budget fédéral 2026 (budget.canada.ca, PDF, déposé le 5 novembre 2026; p. 32, 77, 97, 120-123, 125, 197-198, 423, 430, 434-439).
  - Notes : écart dans le budget sur le taux effectif marginal (13 % p. 32/120 contre 15,4 % p. 77) : chiffre non repris. Aucune section fiscale détaillée sur la Mégadéduction (règles de mise en service absentes) : mentionné comme à préciser par le projet de loi. Taux d'imposition des petites entreprises : rien trouvé dans les pages lues (p. 455-491 non lues). Retiré : mention que DEC offre l'IRRT au Québec (DEC non nommé dans le budget).
- Écarté : Programme Innovation Bois (appel volets 1A, 2, 3 fermé le 18 sept. 2026; volet 1B à l'hiver 2027 — à surveiller). FORET (MEIE/IQ, prêt max 5 M$, scieries de bois d'œuvre résineux jugées stratégiques, CA ≥ 5 M$, jusqu'au 31 mars 2027) : très ciblé, annoncé en juillet; possible article court plus tard.
- IndexNow : ÉCHEC (3e exécution; PROVENANCE_REQUIRED via l'agent web-fetch). URL en attente : les 5 précédentes + /budget-federal-2026-pme-megadeduction-productivite/. À signaler à Antonin dans le rapport du 1er décembre.
- IndexNow (avec Antonin, 2026-11-11) : remplacé par un workflow GitHub Actions (.github/workflows/indexnow.yml) déclenché à chaque push sur main touchant content/. Étape 8b de CLAUDE.md mise à jour. Arriéré envoyé : lancement manuel du workflow (toutes les URL du sitemap), exécution 43058194316 réussie.

## 2026-11-12
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /fin-prets-pardonnables-entreprises-quebec/ — le communiqué du 9 nov. 2026 est maintenant publié sur quebec.ca : source CNW du cabinet du ministre remplacée par la version quebec.ca (contenu identique : 88 prêts, plus de 2 G$, 1,1 G$ ou 57 %; toujours aucun programme nommé ni règle de transition). Lien interne vers l'IRRT ajouté. `updated`/`verified` 2026-11-12.
- EEC 2027 (3 déc.) et festivals (2 déc.) : aucun changement repéré dans la veille; revérification complète à faire vers le 25 novembre.
- Publié : /irrt-dec-reponse-tarifaire-pme-quebec-liquidites-2-millions/ — source : page IRRT de DEC (canada.ca, modifiée 2026-10-19), lue deux fois (FAQ sur la même page).
  - Notes : demandes en continu, pas de champ `deadline` (31 mars 2028 = fin du soutien de liquidité; 31 mars 2029 = fin des projets). Total de 3,45 G$ cité par DEC = toutes les ADR du Canada : non repris. Hausse de 1,5 G$ du budget fédéral mentionnée avec lien vers l'article du budget.
- Écarté : appel de projets d'innovation collaboratifs dans les secteurs stratégiques (MEIE) — date limite 1er avril 2026 passée, dépôt par les RSRI.
- IndexNow : par le workflow GitHub Actions après le push.

## 2026-11-13
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre; rien de nouveau repéré dans la veille pour PAUPME, IRIA, DÉPART, IRRT, prêts pardonnables).
- Publié : /essor-diagnostic-numerique-plan-numerique-subvention-pme/ — sources : cadre normatif ESSOR 2025-2027 (MEIE, version 2.0 du 2 juillet 2026, décret 1026-2026, p. 3, 9-17) + guides de présentation IQ des sous-volets 1B et 1C (mars 2026).
  - Vérification : cadre normatif relu une 2e fois, 13 énoncés confirmés mot à mot (montants 20 000 $ / 50 000 $ pour la durée du programme, taux 50 %, cumul 80 % / 50 %, PME ≤ 250 employés et CA ≥ 2,5 M$, échéance 31 mars 2027, 24 mois après le plan 1B, début ≤ 3 mois, durée ≤ 12 mois, apport privé 20 %, versements).
  - Notes : la règle franchises/chaînes de plus de 5 établissements (25 000 $, 30 %) vise 1A et 1C, pas 1B. Les guides ne donnent ni taux ni montant (renvoient à la lettre d'offre) : chiffres tirés du cadre normatif seulement. Pas de champ `deadline` (31 mars 2027 = autorisation, pas dépôt). Page HTML ESSOR d'IQ non lue.
- Écarté : soutien de 4,5 M$ à Les Produits du Québec (communiqué du 7 juillet 2026, aide à un organisme, rien à demander pour les PME).
- Veille : flux de nouvelles DEC et EDSC (api.io.canada.ca) non lisibles (PROVENANCE_REQUIRED); veille faite par recherche web.

## 2026-11-13 (soir) — identité visuelle
- À la demande d'Antonin : drapeau du Québec (SVG en ligne) dans l'en-tête et nouvelle icône du site aux couleurs du Québec (fleur de lys blanche sur bleu #003da5). Fichiers dans `static/` (favicon.svg, favicon.ico, favicon-48.png, apple-touch-icon.png), copiés par `build.py`. Le reste du design (marine et or, Georgia) est inchangé.
- Drapeau remplacé par l'image fournie par Antonin (plus fidèle), réduite à 180×120 (3 Ko); ajouté aussi dans le pied de page.

## 2026-11-16
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre; rien de nouveau repéré dans la veille pour PAUPME, IRIA, DÉPART, IRRT, ESSOR 1B/1C, prêts pardonnables).
- Publié : /essor-volet-2-projets-investissement-pme-pret-garantie/ — source : cadre normatif ESSOR 2025-2027 (MEIE, version 2.0 du 2 juillet 2026, décret 1026-2026, p. 8-9, 18-25, 29).
  - Vérification : relecture indépendante du texte intégral de la section 4; 16 énoncés confirmés mot à mot. Corrigés avant publication : exceptions du secteur primaire (serre, exploitation forestière, conditionnement > 10 M$), exception hébergement (rattaché à un projet touristique), ajout de l'exclusion bois d'œuvre résineux (< 10 M$), ajout de la règle des 24 mois avant approbation, fonds de roulement d'opération exclu.
  - Notes : le cadre mentionne encore le prêt pardonnable (formes d'aide) alors que le gouvernement en a annoncé la fin le 9 nov. : signalé dans l'analyse. Aucun seuil de taille ou de CA pour le volet 2. Mode de dépôt (IQ) non précisé faute de guide lu. Volets 4 et 5 non lus mot à mot.
- Veille : rien de nouveau et vérifiable (recherches Québec.ca, DEC, CPMT). Productivité-Compétences : communiqué du 14 juillet 2026 (51 projets IA, 10 M$) déjà ancien; appels « Formation aux gestionnaires » et « Économie verte et transformation numérique » sans date confirmée (page CPMT non lisible). Le Devoir (article sur le faible recours aux programmes d'aide tarifaire d'août) et infobref (énoncé économique d'automne) non lisibles : pistes à confirmer à une source officielle.
- Accès web : plusieurs pages refusées (PROVENANCE_REQUIRED) quand l'URL n'apparaît pas d'abord dans un résultat de recherche; astuce : faire d'abord une recherche web qui fait ressortir l'URL officielle, puis la lire.

## 2026-11-17
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre; rien de nouveau repéré pour PAUPME, IRIA, DÉPART, IRRT, ESSOR, prêts pardonnables).
- Publié (page pilier) : /subventions-pme-quebec/ — guide des programmes ouverts (dates limites, programmes à faire autoriser avant le 31 mars 2027, programmes en continu, aide au choix). Tous les faits repris des 10 articles existants (vérifiés aux sources entre le 8 et le 16 novembre), aucun fait nouveau. Lien ajouté dans le pied de page (build.py). À mettre à jour chaque mois et à chaque nouvel article de la catégorie.
- Veille : rien de nouveau et vérifiable (recherches Québec.ca et DEC : seulement des annonces d'aide à des entreprises nommées). Mise à jour économique du Québec 2026 : aucune date trouvée (en 2025, elle avait eu lieu le 18 novembre) : à surveiller.
- IndexNow : workflow du 16 nov. réussi; celui de ce push à vérifier à la prochaine exécution.

## 2026-11-18
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre; rien de nouveau repéré pour PAUPME, IRIA, DÉPART, IRRT, ESSOR, prêts pardonnables).
- Publié : /psce-subvention-exportation-pme-quebec-60000/ — sources : cadre normatif PSCE 2025-2028 (MEIE, novembre 2025, p. 4-28 lues mot à mot) + décret 1416-2025 du 26 nov. 2025 (Gazette officielle, 17 déc. 2025) + page Volet 2 d'IQ (mise à jour le 1er oct. 2026) + page Volet 1 d'IQ (mise à jour le 1er déc. 2025).
  - Vérification : relecture indépendante, 16 énoncés confirmés (taux 50/40/25 %, 25 000 $ à 60 000 $ par projet par année, représentant 45 000 $, cumul 65 %, apport privé 35 % en espèces, CA 1 M$-50 M$, plafonds 10 000 $/25 000 $/52 semaines, 18 mois, calendrier de dépôt).
  - Notes : Volet 2 fermé (dernière période 17 sept.-1er oct. 2026); printemps 2027 (Canada et Europe) « à confirmer » : surveiller la page Volet 2 d'IQ et mettre l'article à jour (champ `deadline`) dès que les dates sont publiées. Écarts mineurs entre le cadre et la page IQ (60 000 $ par projet vs par entreprise; apport privé sur dépenses admissibles vs coût total) : version du cadre retenue. Annexe 3 du cadre (p. 36) et pages 29-36 non lues mot à mot. Page Volet 3 d'IQ et page de préqualification (illisible) non lues.
- Page pilier /subventions-pme-quebec/ mise à jour : nouvelle section « Programmes à périodes de dépôt » (PSCE) et conseil exportation.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée; rien d'autre de nouveau et vérifiable (Québec.ca, DEC).
- IndexNow : workflow du 17 nov. réussi (exécution 44086100145).

## 2026-11-19
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre; rien de nouveau repéré pour PAUPME, IRIA, DÉPART, IRRT, ESSOR, PSCE, prêts pardonnables).
- Publié : /productivite-competences-formation-gestionnaires-pme/ (catégorie emploi) — sources : guide de l'appel de projets « Formation aux gestionnaires pour soutenir la performance des PME » (CPMT/MESS, 2026, PDF p. 2-8) + page CPMT « Appels de projets en cours » (mise à jour 2026-10-23, appel affiché en cours, « à l'épuisement des fonds disponibles ») + communiqués quebec.ca du 8 avril 2026 (enveloppe 10 M$ sur deux ans) et du 2 février 2026 (programme 55 M$, FDRCMO).
  - Vérification : relecture indépendante du guide, 17 énoncés confirmés. Corrigés avant publication : « séances d'information » retiré de la liste des exclusions (le guide les cite aussi comme élément admissible, p. 3), qualificatifs ajoutés (franchiseurs, comités paritaires, organismes autochtones), courriel présenté comme option (« peut être faite par courriel »), départage seulement entre projets équivalents.
  - Notes : les communiqués sont dans les archives des anciens cabinets (gouvernement changé le 21 oct. 2026) : statut de l'appel confirmé seulement par la page CPMT du 23 oct. Maximums horaires de l'annexe (25 $/h salaires, 150 $/h formateurs) mentionnés sans chiffres (tableau extrait à plat). Aucune donnée sur les fonds restants.
- Page pilier /subventions-pme-quebec/ mise à jour (ligne Productivité-Compétences et conseil « former vos gestionnaires »).
- Écarté : CanExport PME (fermé; « toutes les demandes reçues pour la période 2026-2027 ont été traitées », aucune date de réouverture). Appels CPMT Lanaudière (16 oct.) et Montérégie (28 oct.) fermés. Autres appels CPMT (Sceau rouge, Emplois durables, Côte-Nord) : visent des promoteurs de formation, peu pertinents pour les PME.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée; rien d'autre de nouveau et vérifiable (Québec.ca, DEC).
- IndexNow : workflow du 18 nov. réussi (exécution 44307919227); celui de ce push (44528026191) lancé.

## 2026-11-20
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire. PAUPME revérifié à la page Québec.ca (mise à jour du 19 oct. 2026, inchangée : 150 000 $, 0 % 12 mois puis 3,86 %, jusqu'au 31 mars 2028). EEC 3 déc. et festivals 2 déc. : revérification complète prévue vers le 25 novembre.
- Publié : /papde-subvention-projets-collectifs-developpement-economique/ — sources : cadre normatif PAPDE 2026-2029 (MEIE, approuvé par le CT le 9 juin 2026, dernière mise à jour novembre 2026, p. 3-29 lues mot à mot) + pages Québec.ca des volets 2 (31 juill. 2026) et 1 (27 juill. 2026).
  - Vérification : relecture indépendante, 13 énoncés confirmés (1 M$/projet/année et 3 M$ sur trois ans, taux 60/70 % et 60/40/70 %, cumul 80/50/100 %, mise de fonds 20 %/50 %, 3 mois/3 ans/36 mois, traitement en continu, déclaration PAEE >100 employés et subvention ≥ 100 000 $, non-cumul avec le FDE). Retirés avant publication : « fonctionnement courant » (non confirmé pour le volet 2) et la mention des dépenses entre le dépôt et l'autorisation.
  - Notes : les pages Québec.ca disent « avant le 31 mars 2029 », le cadre dit « autorisées au plus tard » : précisé dans l'article. Pas de champ `deadline`. Ambiguïté du cadre sur les entreprises à but lucratif (« dont les activités sont similaires ») : article limité à la condition sûre (projet au bénéfice de plusieurs entreprises).
- Page pilier /subventions-pme-quebec/ mise à jour (ligne PAPDE et conseil « projet commun »).
- Écarté : appel CPMT « Économie verte et transformation numérique » : le PDF trouvé date de janvier 2022 (programme Ambition-Compétences), pas l'appel 2026 : à revoir si un guide 2026 est trouvé. ESSOR volet 3 : PDF du cadre refusé (PROVENANCE_REQUIRED) cette fois. Mise à jour économique du Québec : les résultats « 25 novembre » datent de 2025; aucune date 2026 officielle trouvée.
- IndexNow : workflow du 19 nov. réussi (exécution 44528026191).

## 2026-11-23
- Signalements (GitHub Issues) : aucun.
- Mises à jour (vérification seulement, `verified` 2026-11-23, contenu inchangé) :
  - /emplois-ete-canada-2027-date-limite/ — guide du demandeur EDSC (page datée 2026-10-27) : période du 27 oct. au 3 déc. 2026 à 23 h 59 (heure du Pacifique), statut « Ouvert », aucune prolongation; ≤ 50 employés à temps plein; 50 % / 100 %; emplois du 19 avril au 28 août 2027.
  - /festivals-evenements-touristiques-2027-aide-financiere/ — page du programme et communiqué du 4 nov. : 2 déc. 2026 à 15 h 59 (volets 1 et 2), aucune prolongation; événements du 1er mai au 31 oct. 2027; OBL admissibles, cumul 50 %, coûts admissibles ≥ 90 000 $; ententes triennales/biennales sans nouvelle demande. Prochaine période (événements du 1er nov. 2027 au 30 avril 2028) : « un mois au cours du printemps 2027 », dates non publiées.
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille : appels de projets en innovation (Québec.ca) : Primo-adoptants — dernière date de dépôt 4 nov. 2026 passée (75 000 $, 60 %); culture scientifique et innovation sociale terminés; secteurs stratégiques fermé (1er avril 2026). Relève et transfert d'entreprises (communiqué du 18 juin 2026, 500 M$ IQ/FCEQ/Réseau accès PME) : ancien et sans modalités de demande, écarté. Mise à jour économique du Québec 2026 : toujours aucune date officielle trouvée. Projet de loi fédéral sur la Mégadéduction : rien trouvé. DEC : seulement des annonces d'aide à des entreprises nommées.
- Accès web : les pages canada.ca et quebec.ca refusées (PROVENANCE_REQUIRED) en lecture directe ont été lues après une recherche web qui faisait ressortir l'URL.
- IndexNow : workflow du 20 nov. réussi (exécution 44739657835).

## 2026-11-24
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. revérifiés le 2026-11-23; rien de nouveau repéré pour PAUPME, IRIA, DÉPART, IRRT, ESSOR, PSCE, PAPDE, Productivité-Compétences, prêts pardonnables).
- Publié : /irid-dec-defense-pme-quebec-contribution-remboursable/ — sources : page IRID de DEC (canada.ca, modifiée 2026-05-12, « Programme en cours », « Accepte les demandes ») + communiqué DEC du 8 déc. 2025 (357,7 M$ au Canada, 64,9 M$ sur trois ans au Québec, CERI).
  - Vérification : relecture indépendante des deux pages, 16 énoncés confirmés (PME : remboursable, jusqu'à 75 %; OBNL : généralement non remboursable, jusqu'à 90 %; clientèles; besoin des FAC/OTAN/pays allié; priorités au Québec; coûts non admissibles; initiative ponctuelle de trois ans). Corrigé avant publication : les OBNL sont admissibles seulement s'ils soutiennent les PME admissibles.
  - Notes : aucun maximum en dollars, aucune définition de PME, aucune règle de cumul ni modalité de remboursement publiés (dit tel quel dans l'article). Pas de champ `deadline`. Le lien de dépôt mène au guide général de DEC.
- Page pilier /subventions-pme-quebec/ mise à jour (ligne IRID et conseil « contrats de la défense »).
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée (résultats = novembre 2025). Québec.ca : appels et annonces sans intérêt direct pour les PME (aide à des entreprises nommées, économie sociale en Montérégie, promotion de la langue). Piste DEC : « Appui à l'innovation quantique régionale » (page canada.ca repérée, non lue).
- IndexNow : workflow du 23 nov. réussi (exécution 45178152222).

## 2026-11-25
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. revérifiés le 2026-11-23; rien de nouveau repéré pour PAUPME, IRIA, DÉPART, IRRT, IRID, ESSOR, PSCE, PAPDE, Productivité-Compétences, prêts pardonnables).
- Publié : /dec-mrc-economiquement-vulnerables-aide-pme/ — sources : page DEC « Appui ciblé aux MRC économiquement vulnérables du Québec » (modifiée 2025-02-24, « Ouvert ») + communiqué DEC du 6 août 2024 (initiative temporaire de trois ans, 2024-2027).
  - Vérification : relecture indépendante des deux pages, 14 énoncés vérifiés (8 territoires identiques dans les deux pages, IDE, 75 MRC à faible potentiel, clientèles, 75 % remboursable sans intérêt ni garantie, remboursements 2 ans après la fin du projet, OBNL 90 % non remboursable, exemples d'activités, coûts admissibles/non admissibles, CERI et PDEQ). Corrigés avant publication : condition « si certaines conditions sont remplies » ajoutée à l'aide non remboursable < 100 k$ (« pourrait être considérée »); activités présentées comme exemples (« peuvent inclure »); durée 2024-2027 ajoutée.
  - Notes : aucun maximum par projet, aucune enveloppe, aucune date limite publiés. Achat de terrain non mentionné (pas repris). La page DEC est de février 2025 : article de référence, pas une nouveauté.
- Page pilier /subventions-pme-quebec/ mise à jour (ligne Appui ciblé MRC et conseil « équipement / hausse de production »).
- Écarté : Appui à l'innovation quantique régionale (DEC, page modifiée 2026-11-13, « Accepte les demandes ») : aucun taux, montant ni enveloppe publiés (PME : contributions « généralement remboursables ou à remboursement conditionnel ») — trop mince pour un article; à reprendre si un guide ou un communiqué donne des chiffres. IRICR (DEC, construction résidentielle) : n'accepte plus les demandes (enveloppe 10,45 M$ épuisée). Page quebec.ca « appel-ia-quantiques » : redirige vers la liste générale des appels (aucun appel quantique). Communiqué Luqia (20 févr. 2026) : aide à un organisme nommé.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée (résultats = 2025). Appel CPMT économie verte : toujours seulement le PDF de 2022.
- IndexNow : workflow du 24 nov. réussi (exécution 45396724071).

## 2026-11-26
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. revérifiés le 2026-11-23; rien de nouveau repéré pour les autres programmes couverts).
- Publié : /dec-est-de-montreal-aide-pme-50-pourcent/ — sources : page DEC « Appui au développement économique de l'Est de Montréal » (modifiée 2026-11-13, « Accepte les demandes ») + document d'information et communiqué DEC du 6 mars 2025 (30 M$ annoncés le 13 nov. 2023; 21 projets soutenus).
  - Vérification : relecture indépendante des pages, 14 énoncés confirmés (territoire avenue Papineau, clientèles, PME 50 % remboursable sans intérêt, remboursements ~2 ans après le projet, OBNL 90 % non remboursable, exceptions, coûts non admissibles, CERI/PDEQ, 30 M$, appel innovation sociale fermé le 29 nov. 2024). Corrigés avant publication : priorisation au conditionnel et limitée aux PME à portée locale; « équipements collectifs au cœur des zones industrielles »; réindustrialisation « principalement des PME »; formulation sur la prise de contact avec DEC.
  - Notes : aucun maximum par projet, aucune date de fin, aucun solde de l'enveloppe publiés. Article de référence (page modifiée récemment, programme ancien).
- Page pilier /subventions-pme-quebec/ mise à jour (ligne Est de Montréal, conseil « équipement / hausse de production »). Catégorie DEC : 6 articles, pilier « Aides de DEC » possible.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée (résultats = 2025). Rien d'autre de nouveau et vérifiable.
- IndexNow : workflow du 25 nov. réussi (exécution 45617146011); celui de ce push (45822817610) lancé.


## 2026-11-27
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (EEC 3 déc. et festivals 2 déc. revérifiés le 2026-11-23; rien de nouveau repéré pour les autres programmes couverts).
- Publié (page pilier) : /aides-dec-pme-quebec/ — guide des 5 programmes de DEC ouverts aux PME (IRRT, IRIA, IRID, MRC vulnérables, Est de Montréal) : tableau comparatif, aide au choix, points communs, programmes fermés (IRICR, appel innovation sociale Est de Montréal) et non couverts (quantique). Tous les faits repris des articles existants (vérifiés du 9 au 26 nov.) et du LOG; aucun fait nouveau. Relecture faite contre chaque article : formulations corrigées avant publication (« territoires désignés » au lieu de « régions éloignées », deux volets de l'Est de Montréal sans hiérarchie, retrait d'une affirmation non sourcée sur les chances d'un dépôt hâtif, mode de demande de l'IRRT). Lien ajouté depuis /subventions-pme-quebec/ (« Comment choisir? »). Pas de lien dans le pied de page (design inchangé).
- Écarté : CPMT « Approches et expérimentation en littératie… » (Évolution-Compétences) : guide de mars 2025, date limite 20 juin 2025, promoteurs collectifs seulement. PECN, appel de projets (DEC) : réservé aux OBNL dirigés par des personnes noires, page ambiguë (« Programme en cours » et « N'accepte plus les demandes »), aucune date. Programme d'aide financière à l'investissement (rabais d'électricité, Finances Québec) : demandes d'admissibilité fermées depuis le 31 déc. 2023 (seuls les rapports audités restent dus au 31 déc. 2026), vise les clients au tarif L, pas les PME.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée (résultats = 2025). Québec.ca et DEC : seulement des annonces d'aide à des entreprises nommées.
- IndexNow : workflow du 26 nov. réussi (exécution 45822817610).

## 2026-11-30
- Signalements (GitHub Issues) : aucun.
- Mises à jour (vérification seulement, `verified` 2026-11-30, contenu inchangé) :
  - /emplois-ete-canada-2027-date-limite/ — guide du demandeur EDSC (page modifiée 2026-10-27) : « Du 27 octobre 2026 au 3 décembre 2026 à 23 h 59 (heure du Pacifique) », statut « Ouvert », aucune prolongation; ≤ 50 employés à temps plein, 50 % / 100 %, emplois du 19 avril au 28 août 2027.
  - /festivals-evenements-touristiques-2027-aide-financiere/ — page du programme (URL canonique : quebec.ca/tourisme-loisirs-sport/...) : 2 décembre 2026 à 15 h 59 (volets 1 et 2), aucune prolongation; prochaine période « sur un mois au cours du printemps 2027 », sans date.
- Publié : /essor-etude-faisabilite-subvention-pme-50000/ (ESSOR sous-volet 1A, études de faisabilité) — sources : cadre normatif ESSOR 2025-2027 v2.0 (2 juill. 2026, sections 2.3, 2.4, 3.1.1, 3.1.3 a), 3.3.1 à 3.3.5, p. 9-17) + guide de présentation 1A d'IQ (mars 2026).
  - Vérification : relecture indépendante du cadre normatif, 15 énoncés confirmés (contribution non remboursable, 50 %, 50 000 $/projet, 250 000 $ équipementiers et transformateurs de l'aluminium, franchise > 5 établissements 25 000 $ et 30 % par établissement, cumul 50 %, apport privé 20 %, début ≤ 3 mois et durée ≤ 12 mois, dépenses admissibles/non admissibles, aucune limite de taille pour 1A, non-cumul avec les autres programmes du MEIE/FDE, 4 types d'études, entreprises étrangères).
  - Notes : le guide ne donne ni taux ni montant (chiffres du cadre seulement). Pas de champ `deadline` (31 mars 2027 = autorisation). Exclusion « dépenses plus de 24 mois avant l'approbation » non reprise (sans effet pratique vu la règle du dépôt). Statut d'ouverture du sous-volet sur la page HTML d'IQ non lu.
- Page pilier /subventions-pme-quebec/ mise à jour (ligne ESSOR 1A, conseil « projet d'implantation ou d'expansion »).
- Écarté : investissements d'IQ dans trois fonds de capital de risque (communiqué MEIE du 24 nov. 2026, max. 105 M$; AQC Capital III, Antifragile I, Ascension Capital III) : pas de programme auquel une PME présente une demande. Appel à projets en innovation au bénéfice de la nature (MRIF) : terminé (page du 16 mai 2025). Rapport sur la situation financière du Québec (T1 2026-2027, 25 sept.) : rien pour les PME.
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle trouvée. CPMT économie verte : toujours aucun guide 2026 trouvé. Révision des aides aux entreprises : rien de nouveau.
- IndexNow : workflow du 27 nov. réussi (exécution 46001459496).

## 2026-12-01
- Signalements (GitHub Issues) : aucun.
- Mises à jour :
  - /irrt-dec-reponse-tarifaire-pme-quebec-liquidites-2-millions/ — page DEC modifiée le 20 nov. 2026 (lue le 1er déc.). Taux, plafonds (2 M$, 1 M$, 3 M$, 20 M$), dates (31 mars 2028/2029, 22 août 2026), contacts confirmés. Corrigés (avec ligne « Correction ») : viabilité « avant l'imposition des droits de douane » (et non « avant le 21 mars 2025 » : entreprises établies après cette date examinées au cas par cas); liquidité = 50 % de la masse salariale jusqu'à 2 M$, plafonnée au besoin de trésorerie prévu sur 12 mois (et non « masse salariale mensuelle moyenne »). Ajoutés : liste complète des critères « touchée », fabricant/fournisseur/valeur ajoutée (FAQ), services publics dans les exclusions, interdiction de dividendes et maintien des emplois, exclusions valables pour tous les types de soutien, lien vers le pilier DEC. `updated`/`verified` 2026-12-01.
  - EEC (3 déc.) et festivals (2 déc.) : vérifiés le 30 nov., non revérifiés aujourd'hui.
  - Pages piliers /subventions-pme-quebec/ et /aides-dec-pme-quebec/ : revue mensuelle, aucune donnée changée, date de mise à jour au 1er déc.
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille : DEC « Diversifier son économie » (modifiée 2026-01-19) et PDEQ (modifiée 2026-11-13 : évaluation du programme en cours, sondage Advanis) ouverts, sans changement de taux. CanExport PME : toujours fermé (« Toutes les demandes reçues pour la période 2026–2027 ont été traitées »), aucune réouverture annoncée. Mise à jour économique du Québec 2026 : toujours introuvable. Écarté : communiqué du 24 nov. sur les fonds de capital de risque (déjà noté le 30 nov.).
- Pistes (à confirmer à une source officielle) : commission consultative sur la bureaucratie présidée par le ministre délégué Sébastien D'Astous, consultation en ligne le 9 déc. 2026 sur Consultation Québec (source : L'Étoile du Lac, 27 nov.); réorientation de l'aide vers les PME locales (ministre Stéphane Paquet, 98.5, 13 nov.).
- Rapport mensuel de novembre rédigé (editorial/RAPPORTS.md). Données Search Console non reçues. Brouillons de sollicitation rédigés (editorial/OUTREACH.md).
- IndexNow : workflow du 30 nov. réussi (exécution 46422252352).


## 2026-12-02
- Signalements (GitHub Issues) : aucun.
- Mises à jour (vérification seulement, `verified` 2026-12-02, contenu inchangé) :
  - /emplois-ete-canada-2027-date-limite/ — guide du demandeur EDSC (modifié 2026-10-27) : « Du 27 octobre 2026 au 3 décembre 2026 à 23 h 59 (heure du Pacifique) », « Ouvert », aucune prolongation.
  - /festivals-evenements-touristiques-2027-aide-financiere/ — page du programme : 2 décembre 2026 à 15 h 59 (volets 1 et 2), aucune prolongation; prochaine période « sur un mois au cours du printemps 2027 », sans date.
- Publié : /subvention-salariale-services-quebec-embauche-pme/ (Subvention salariale, volet insertion en emploi) — sources : guide des mesures 5.3 Subvention salariale de Services Québec (version 2026-03-03, sections 1.1, 2.3, 2.4) + page Québec.ca « Aider une personne à intégrer un emploi de manière durable » (mise à jour 2026-07-15) + formulaire EQ-6444-01.
  - Vérification : relecture indépendante, 14 énoncés confirmés (50 % du salaire brut plafonné au salaire minimum, 40 h/sem.; 30/52/60 semaines; accompagnement 1 500 $; formation 80 h et 3 600 $; temps plein ≥ 30 h, partiel 15-29 h; poste vacant ou additionnel; exclusions d'employeurs; mises à pied < 3 mois; 20 % des postes réguliers; lettre valide 3 mois; demande ≤ 10 jours ouvrables après le 1er jour de travail; formulaire et dépôt). Corrigé avant publication : la limite de 20 % porte sur les postes réguliers subventionnés (pas le « nombre de participants »).
  - Notes : la couverture des semaines travaillées avant l'entente n'est pas précisée par les sources (dit tel quel). Fiche F-2434 (2015) écartée : ancienne, contredit le guide (« être sans emploi », volet 55 ans et plus non confirmé). Sections 3 à 5 du guide (expérience de travail, PAMT, construction) non lues mot à mot : non reprises.
- Page pilier /subventions-pme-quebec/ mise à jour (ligne Subvention salariale, conseil « embauche »). Catégorie emploi : 3 articles.
- Veille : Finances Québec, bulletin 2026-7 (5 nov. 2026) : harmonisation TVQ seulement (massothérapie, appareils de thérapie); décisions sur les autres mesures du budget fédéral 2026 (dont la Mégadéduction) « annoncées ultérieurement ». Communiqués 72199/72204 (12 août 2026) : TVQ et Sceau rouge, rien pour les PME. Communiqué « Réduction de la paperasse » (6 juill. 2026, politique d'allègement réglementaire) : ancien, aucune mesure datée ni chiffrée pour une PME, écarté. Consultation du 9 déc. sur la bureaucratie : toujours aucune source officielle trouvée. Mise à jour économique du Québec 2026 : toujours introuvable.
- Accès : téléchargement direct des PDF depuis le terminal refusé (proxy 403); lecture via l'outil de lecture web.
- IndexNow : workflow du 1er déc. réussi (exécution 46649667730).
- À faire le 4 déc. : EEC et festivals passés en périodes terminées (articles, calendrier, pilier).

## 2026-12-03
- Signalements (GitHub Issues) : aucun.
- Mises à jour :
  - /festivals-evenements-touristiques-2027-aide-financiere/ — période terminée (2 déc. 2026, 15 h 59, aucune prolongation sur la page du programme, URL canonique tourisme-loisirs-sport). Titre, description, « À retenir », lead et analyse revus; prochaine période « sur un mois au cours du printemps 2027 » (événements du 1er nov. 2027 au 30 avril 2028), sans dates. Correction ajoutée : la page dit « Pour les volets 3 et 4, les demandes peuvent être soumises en tout temps » (l'article disait que le volet 3 ne recevait pas de demandes en 2026-2027 : mention retirée). `updated`/`verified` 2026-12-03.
  - /emplois-ete-canada-2027-date-limite/ — guide du demandeur (modifié 2026-10-27) : « Du 27 octobre 2026 au 3 décembre 2026 à 23 h 59 (heure du Pacifique) Ouvert », aucune prolongation. `verified` 2026-12-03, contenu inchangé.
  - /dec-est-de-montreal-aide-pme-50-pourcent/ — communiqué DEC du 30 nov. 2026 (CNW, émetteur DEC) : 30 M$ supplémentaires d'ici le 31 mars 2029, plus de 60 M$ au total à cette échéance, poursuite du soutien aux projets de croissance des PME, notamment en défense. Titre, description, « À retenir », lead, enveloppe et analyse mis à jour; source ajoutée; lien vers le pilier DEC ajouté. Vérification : le corps du communiqué n'a été obtenu que par extraction (trois lectures concordantes, phrases citées : « 30 millions de dollars supplémentaires dans l'Est de Montréal d'ici le 31 mars 2029 », « plus de 60 millions de dollars qui auront été investis par DEC »); repris seulement ces faits. Non repris : 80 projets et 33,1 M$ au 30 sept. 2026 (non confirmés mot à mot), citations. Page du programme canada.ca non relue (PROVENANCE_REQUIRED) : à relire pour voir si elle mentionne 2029.
  - Piliers /subventions-pme-quebec/ (ligne festivals : période terminée; ligne Est de Montréal) et /aides-dec-pme-quebec/ (ligne Est de Montréal) : mis à jour le 3 déc.
- Publié : aucun article (rien de nouveau et vérifiable prêt à publier).
- Veille : Commission D'Astous (communiqué du Cabinet du premier ministre, 26 nov. 2026, quebec.ca no 73211) : commission consultative sur la performance de l'État et la simplification des règles administratives, présidée par le ministre délégué Sébastien D'Astous; « Les entreprises, les PME et le milieu économique » font partie des milieux consultés dès la première phase; consultation publique sur Consultation Québec « à partir du 9 décembre »; modalités « communiquées prochainement ». Article possible le 9 déc. ou après, quand la plateforme et les modalités seront publiées. Mise à jour économique du Québec 2026 : toujours introuvable (résultats = 2025).
- IndexNow : workflow du 2 déc. réussi (exécution 46884963959).
- À faire le 4 déc. : EEC passé en période terminée (article, pilier); relire la page canada.ca de l'Est de Montréal.

## 2026-12-04
- Signalements (GitHub Issues) : aucun.
- Mises à jour :
  - /emplois-ete-canada-2027-date-limite/ — période terminée. Guide du demandeur EDSC (page anglaise, modifiée 2026-10-27; la page française a été refusée, PROVENANCE_REQUIRED) : « From October 27, 2026 to December 3, 2026, at 11:59 pm (Pacific Time) », aucune prolongation mentionnée (étiquette « Open » restée sur la page, mais la date de fin est passée). Titre, description, « À retenir », lead (encadré « Mise à jour »), analyse (« Vous avez raté la date limite? », lien vers la subvention salariale de Services Québec) et section demande revus. `updated`/`verified` 2026-12-04. Conditions (50 %/100 %, ≤ 50 employés, 19 avril-28 août 2027) inchangées.
  - Pilier /subventions-pme-quebec/ : ligne EEC (période terminée) et conseil « étudiants l'été prochain » revus; mis à jour le 4 déc.
  - /dec-est-de-montreal-aide-pme-50-pourcent/ : page du programme canada.ca toujours refusée (PROVENANCE_REQUIRED); mention de 2029 sur la page non vérifiée. Article inchangé (repose sur le communiqué DEC du 30 nov.).
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille : mise à jour économique du Québec 2026 toujours sans date officielle (commentaire Desjardins du 27 nov. : « la prochaine mise à jour économique », aucune mesure PME; harmonisation de la Mégadéduction non décidée). Commission D'Astous : avis aux médias du 27 nov. (no 73241, début des travaux le 30 nov.), aucune modalité de participation publiée. Écartés : subvention de 500 000 $ à AluQuébec (communiqué du 2 déc., PAPDE, aide à un organisme nommé); PIEC d'IQ (immobilisation en entrepreneuriat collectif, entreprises d'économie sociale, 500 000 $, période de dépôt du 3 juin au 26 août 2026 terminée).
- IndexNow : workflow du 3 déc. réussi (exécution 47110227021).

## 2026-12-04 (avec Antonin) — Search Console et titres
- Export Search Console reçu (8 nov. au 2 déc.) : enregistré en CSV dans editorial/gsc/2026-12-04/. Bilan et priorités révisées dans PLAN.md.
- Nouveau champ `titre_seo` (balise `<title>` seulement, H1 inchangé) ajouté dans build.py et rempli pour les 18 articles et les 2 piliers (57 à 67 caractères). Règles ajoutées à CLAUDE.md (titre de recherche, programmes récurrents à la même URL, lecture mensuelle de Search Console).
- Décision d'Antonin : aucune sollicitation de liens, jamais. CLAUDE.md (point 5), PLAN.md et OUTREACH.md mis à jour; stratégie d'autorité 100 % organique.

## 2026-12-05 (avec Antonin)
- Politique éditoriale : section « Utilisation de l'intelligence artificielle » retirée à la demande d'Antonin. L'engagement (pas de citations inventées, de chiffres non sourcés ni de réécritures) est déplacé dans « Vérification ». La page À propos mentionne encore l'IA (non modifiée).
- À propos : mention de l'IA retirée aussi, à la demande d'Antonin. Ne pas la remettre.

## 2026-12-07
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire. Aucune date limite active au calendrier (EEC et festivals terminés). PSCE volet 2 : page d'IQ non lisible aujourd'hui (PROVENANCE_REQUIRED), calendrier 2027 non revérifié.
- Publié (page de référence, priorité 1 du PLAN) : /programme-essor-investissement-quebec/ — guide des volets d'ESSOR ouverts aux PME (1A, 1B, 1C, 2) : tableau comparatif, règles communes (autorisation au 31 mars 2027, dépenses avant dépôt, apport privé 20 %, non-cumul avec les programmes du ministère), tableau cumul/délais par volet, aide au choix, démarche, analyse. Tous les faits repris des trois articles ESSOR (vérifiés les 13, 16 et 30 nov.) et de l'article DÉPART; aucun fait nouveau. Relecture contre chaque article : formulations corrigées avant publication (retrait de « principal programme », « pas de date limite de dépôt fixe » au lieu de « en continu », engagements contractuels attribués au guide 1A, « rien n'indique pour l'instant de changement »). Volet 3 mentionné seulement (un projet ne peut être financé par les volets 2 et 3), non détaillé : cadre normatif non lisible aujourd'hui (PROVENANCE_REQUIRED).
- Liens ajoutés vers le guide ESSOR : fin des 3 articles ESSOR (ligne « Pour comparer tous les volets… », sans changement de `updated`) et pilier /subventions-pme-quebec/ (sous le tableau « avant le 31 mars 2027 », mis à jour le 7 déc.).
- Veille :
  - Mise à jour économique du Québec : « Le point sur la situation économique et financière du Québec » présenté par le ministre des Finances Nicolas Marceau le **jeudi 10 décembre 2026** (levée de l'embargo vers 11 h 20) — invitation aux médias du Cabinet du ministre des Finances (CNW, reprise du 7 déc.; heure lue par résumé, pas mot à mot). À couvrir le 10 ou le 11 déc. (mesures PME, harmonisation de la Mégadéduction, révision des aides).
  - Commission D'Astous : page du Secrétariat (mise à jour le 2 déc.) : consultations sectorielles du 30 nov. au 17 déc. 2026 (avis aux médias no 73286 du 1er déc.), dont « entreprises, PME et milieu économique » (FCEI, CPQ, FCCQ…); consultation publique sur Consultation Québec « à partir du 9 décembre 2026 », sans date de fin ni modalités; rapport synthèse sans date. Article quand la consultation en ligne est ouverte (9 déc. ou après).
  - Écartés : communiqué du 24 nov. (fonds de capital de risque, déjà noté); « Investissement Québec a déployé 4 G$ pour aider les PME à être plus productives » (Le Soleil, 7 déc., non lisible; aucun communiqué officiel trouvé : bilan, pas un programme). Aides à PACCAR (communiqué 73363) : entreprise nommée.
- Accès : plusieurs URL officielles refusées aujourd'hui (investquebec.com volet 2 PSCE, PDF cdn-contenu.quebec.ca du cadre ESSOR : PROVENANCE_REQUIRED, permission non accordée en exécution automatique). Les pages quebec.ca et newswire.ca restent lisibles.
- IndexNow : workflows du 5 déc. réussis (exécutions 47540132880 et 47540158140).

## 2026-12-08
- Signalements (GitHub Issues) : aucun.
- Mises à jour :
  - /psce-subvention-exportation-pme-quebec-60000/ — guide de présentation du volet 2 d'IQ (daté de septembre 2026, fichier 2026-07) lu : calendrier identique (printemps 2027 Canada et Europe, automne 2027 : « À venir », aucune date), taux 50/40/25 %, 25 000 $ à 60 000 $, 45 000 $ représentant, seuils 50 000/62 500/100 000 $, cumul 65 %, CA > 1 M$ et ≤ 50 M$, échéance 31 mars 2028 : tout concorde. Ajouté : règle de la cohorte du printemps 2027 pour les entreprises dont l'offre ou la convention (volet 2 ou 3) a été signée depuis le 1er avril 2026. Guide ajouté aux sources. `updated`/`verified` 2026-12-08.
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille :
  - Communiqué d'Investissement Québec du 7 déc. 2026 (quebec.ca no 73376, « 4 G$ pour propulser la productivité des entreprises ») : bilan de l'initiative **grand V** (près de 4 G$ en deux ans, 864 entreprises, 1 303 mandats d'accompagnement, cible de 4,5 G$ sur 2024-2027). Pas un nouveau programme. Piste : page de référence grand V (financement à la productivité d'IQ, ouvert à toutes les tailles d'entreprises), mais les modalités (prêt minimum de 250 000 $, moratoire jusqu'à 48 mois, banque de 100 heures d'accompagnement) ne viennent que du communiqué de lancement du 29 oct. 2024 (no 59190); grandv.ca et la fiche technique PDF refusés (PROVENANCE_REQUIRED). Ne pas publier sans une source à jour.
  - Commission D'Astous : rien de nouveau (consultation sur Consultation Québec annoncée « à partir du 9 décembre »). Vérifier demain.
  - Mise à jour économique du Québec : confirmée pour le jeudi 10 déc. (reprise de l'invitation, quebec.ca no 73375).
  - Salaire minimum 2027 : aucune annonce officielle trouvée.
- IndexNow : workflow du 7 déc. réussi (exécution 47824507460).

## 2026-12-09
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (aucune date limite active au calendrier; aucun changement repéré aux programmes couverts).
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille :
  - Commission D'Astous : page de la commission (Secrétariat à l'efficacité et à l'allègement réglementaire, mise à jour le 2 déc.) relue : consultation publique sur Consultation Québec « à partir du 9 décembre 2026 », sans date de fin; lien de la plateforme : https://consultation.quebec.ca/?locale=fr. Milieu économique entendu le 7 déc. (FCEI, CCCD…), le 9 déc. (CPQ, FCCQ…) et le 11 déc. (MEQ). La plateforme elle-même est refusée (PROVENANCE_REQUIRED) : impossible de confirmer que la consultation est ouverte, qui peut participer ni la date limite. Pas d'article. Réessayer le 10 ou le 11 déc. (ou chercher la page de la consultation par recherche web).
  - Reprise de l'avis aux médias (quebec.ca no 73372, 7 déc.) : rien de nouveau (travaux du 30 nov. au 17 déc.).
  - CanExport PME : toujours fermé (« Toutes les demandes reçues pour la période 2026–2027 ont été traitées »), aucune date de réouverture.
  - Salaire minimum 2027 : aucune annonce officielle trouvée.
  - Écarté : DEC, 222 000 $ au CEMR (Domaine-du-Roy et Maria-Chapdelaine, communiqué du 4 déc., newswire.ca) : aide à un organisme, accompagnement local, pas de programme auquel une PME présente une demande.
  - Mise à jour économique du Québec demain (jeudi 10 déc.) : priorité du prochain passage.
- IndexNow : workflow du 8 déc. réussi (exécution 48063878190).

## 2026-12-10
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (aucune date limite active au calendrier; aucun changement repéré aux programmes couverts).
- Publié : /commission-dastous-consultation-entreprises-allegement-reglementaire/ (catégorie regles) — sources : page Québec.ca « Consultations publiques sur l'efficacité de l'État » (mise à jour le 9 déc. 2026), page « À propos » de la commission (9 déc.), communiqué du Cabinet du premier ministre du 9 déc. 2026 (CNW, 15 h 40), communiqué de lancement du 26 nov. (no 73211), plateforme consultation.quebec.ca/processes/EfficaciteEtat.
  - Vérification : relecture indépendante, 10 énoncés confirmés (ouverture le 9 déc.; trois façons de participer et durées 5-10 min / 20 min; questionnaire pour les entreprises, lien f/1806; « totalement anonyme et confidentielle », verbatim dans la 2e moitié du communiqué CNW; aucune date de fin ni date de rapport; présidence et titre du ministre; citations du mandat et de la portée; secteurs « Les entreprises, les PME et le milieu économique »; travaux qui « se poursuivront en 2027 »).
  - Notes : pas de champ `deadline` (aucune date de fin publiée). Retiré avant publication : phrase spéculative sur les chances d'être pris en compte. À mettre à jour dès qu'une date de fin ou de rapport est publiée.
- Écarté : communiqué 73165 (24 nov., trois fonds de capital de risque, max. 105 M$) : déjà noté le 30 nov., pas un programme.
- Veille : mise à jour économique (« Le point sur la situation économique et financière du Québec ») présentée aujourd'hui vers 11 h 20 : non publiée au moment du passage (7 h 45). Suivi prévu cet après-midi (rappel programmé dans cette session) ou au prochain passage.
- IndexNow : 9 déc. sans contenu modifié (pas de workflow, normal); 8 déc. réussi (48063878190). Workflow de ce push à vérifier au prochain passage.
- Suivi de l'après-midi (14 h 30) :
  - Publié : /mise-a-jour-economique-quebec-2026-pme/ (fiscalite) — source : communiqué du Cabinet du ministre des Finances, « Le point sur la situation économique et financière du Québec », 10 déc. 2026, 11 h 25 (quebec.ca no 73465). Amortissement immédiat (4,4 G$ sur 5 ans, ~100 000 entreprises/an, biens et date non précisés), C3i et congé fiscal grands projets devancés au 31 déc. 2027, abolition du FDE par étapes et révision des subventions (aucun programme nommé), TSC -7,0 ¢/L du 21 déc. 2026 au 31 déc. 2027, intention de baisser le taux général de 11,5 % à 9,5 % (plan au budget 2027-2028), Prime à l'entrepreneuriat québécois (15 M$, en voie d'être mise en place), TVQ biens usagés (plan dès janvier 2027), transferts agricoles/pêche (1er janv. 2027).
  - Vérification : relecture indépendante, 13 énoncés; corrigés avant publication : harmonisation avec la Mégadéduction (le communiqué emploie le mot, sans détail des règles), baisse du taux général présentée comme une intention, « dès janvier 2027 », « certains » biens agricoles ou de pêche, Prime « en voie d'être mise en place ».
  - Documents détaillés (quebec.ca/lepoint, PDF de finances.gouv.qc.ca) non lus : quebec.ca/lepoint refusé (ROBOTS_UNREACHABLE), PDF introuvable par recherche. À lire au prochain passage pour l'Amortissement immédiat (biens admissibles, date d'entrée en vigueur) et l'ancienne échéance du C3i.
  - Mis à jour : /budget-federal-2026-pme-megadeduction-productivite/ (section « Et au Québec? ») et /fin-prets-pardonnables-entreprises-quebec/ (section abolition du FDE); `updated`/`verified` 2026-12-10.
  - IndexNow : workflow du push de ce matin réussi (48549210480).

## 2026-12-11
- Signalements (GitHub Issues) : aucun.
- Mises à jour :
  - /mise-a-jour-economique-quebec-2026-pme/ — bulletin d'information 2026-9 du ministère des Finances (10 déc. 2026, cdn-contenu.quebec.ca BULFR_2026-9.pdf) lu en entier, deux lectures indépendantes concordantes. Ajouté : Amortissement immédiat = harmonisation avec la Mégadéduction (passation en charges immédiate, biens amortissables acquis à compter du 15 sept. 2026; exclus notamment cat. 1 et 3, 14, 14.1, 51, certains véhicules cat. 10/10.1; biens exclus restent admissibles à l'Incitatif à l'investissement accéléré; même date d'application que le fédéral; adoption après la loi ou le règlement fédéral; aucun plafond, taille ni date de fin mentionnés). C3i : bien acquis / frais engagés avant le 1er janv. 2028 (au lieu de 2030). Congé fiscal grands projets : demande de certificat initial au plus tard le 31 déc. 2027 (au lieu de 2029), titulaires protégés jusqu'à la fin de la période d'exemption. Taxe carburants : 12,2 ¢/L essence, 13,2 ¢/L mazout (inclut le diesel), retour à 19,2/20,2 ¢ le 1er janv. 2028. Titre conservé, description, « À retenir », sections et analyse revus; encadré « Mise à jour »; source ajoutée. `updated`/`verified` 2026-12-11.
  - /budget-federal-2026-pme-megadeduction-productivite/ — section « Et au Québec? » complétée (bulletin 2026-9), source ajoutée; `updated`/`verified` 2026-12-11.
  - Non repris (absents du bulletin) : baisse du taux général, Prime à l'entrepreneuriat québécois, TVQ biens usagés. Autres mesures du bulletin non reprises : fonds de travailleurs (report au 1er janv. 2028), harmonisation R-D/intérêts (sans détail).
- Publié : aucun article (rien de nouveau et vérifiable).
- Veille : DEC et IQ par recherche : rien de nouveau (CEMR, Mikuniss, Est de Montréal déjà vus ou écartés). Salaire minimum 2027 : aucune annonce officielle trouvée. Document complet AUTFR_lepointDec2026.pdf repéré (finances.gouv.qc.ca), non lu.
- IndexNow : workflow du 10 déc. après-midi réussi (48629591742).

## 2026-12-11 (avec Antonin) — SEO au-delà des nouvelles
- Demande d'Antonin : « pousse ton SEO, sois plus créatif que juste des nouvelles ». Règle ajoutée à CLAUDE.md (une ressource de référence par semaine) et file « Occasions SEO » dans PLAN.md.
- Publié : /calendrier-fiscal-pme-quebec/ (page de référence) — sources : Revenu Québec (délai de transmission des relevés, mis à jour le 4 déc. 2026 : dimanche 28 févr. 2027 → lundi 1er mars 2027; fréquences de paiement des retenues; aide-mémoire travailleurs autonomes), ARC (T4, T2, paiements des sociétés), Service Canada (dates limites 2027 : 15 juin, 30 avril, acomptes 15 mars/juin/sept./déc. 2027), CNESST (guide 2025 : avant le 15 mars 2026), bulletin 2026-9. Vérification indépendante : 20 énoncés confirmés; nuances appliquées (report RQ : samedi ou dimanche seulement; conditions trimestrielles; SPCC qui a respecté la loi). Non repris faute de vérification : CO-17 (page RQ anglaise vide), date CNESST 2027, acomptes/TVQ côté RQ.
- Publié : /sigles-programmes-aide-pme-quebec/ (lexique de 23 sigles et termes), tiré des articles déjà vérifiés et du bulletin 2026-9; formulations non sourcées retirées avant publication (définition du FDE, rôle de la CPMT).
- Maillage : liens vers les deux pages depuis le pilier /subventions-pme-quebec/ (mis à jour le 11 déc.), l'article de la mise à jour économique et la page /calendrier/ (phrase ajoutée dans build.py).

## 2026-12-14
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire (aucune date limite active au calendrier; aucun changement repéré aux programmes couverts).
- Publié (ressource de référence de la semaine, file « Occasions SEO » no 1) : /cotisations-employeur-quebec/ — taux et maximums 2027 (et 2026) : RRQ (MGA 76 700 $, exemption 3 500 $, 6,30 %, max. 4 611,60 $; MSGA 87 400 $, 4 %, max. 428 $), RQAP (106 000 $, 0,430 % / 0,602 %, max. 455,80 $ / 638,12 $), assurance-emploi Québec (70 800 $, 1,29 $ / 1,81 $ par 100 $, max. 913,32 $ / 1 278,65 $), FSS (tableau inchangé, seuils 1 M$ et 7,8 M$, congé agriculture/foresterie/pêche 2026-2027), normes du travail (0,06 %, max. 106 000 $), FDRCMO (masse salariale > 2 M$, règle du 1 %). Sources : Revenu Québec « Principaux changements pour 2027 » (mise à jour 25-11-2026, mesures annoncées avant le 11 déc. 2026) et 2026, pages CNT et FDRCMO (16-04-2026); EDSC communiqué AE 2027 (14 sept. 2026); ARC tableau AE et T4127 124e édition (1er janv. 2027).
  - Vérification : deux lectures indépendantes de la page RQ 2027 concordantes; chiffres RRQ et RQAP 2027 confirmés aussi par la T4127 de l'ARC. Seul calcul : 4 611,60 $ + 428 $ = 5 039,60 $. Non repris : taux CNESST (propre à chaque employeur), date CNESST 2027 (guide 2026 non lu).
  - Maillage : lexique des sigles (lignes RRQ, RQAP, FSS ajoutées; FDRCMO lié; mis à jour le 14 déc.), calendrier fiscal (section T4/RL-1) et pilier /subventions-pme-quebec/.
- Veille : salaire minimum 2027 : aucune annonce officielle trouvée (seulement des sites tiers). Recherche DEC/IQ/Québec.ca : rien de nouveau depuis le 11 déc. (Est de Montréal, mise à jour économique déjà couverts).
- IndexNow : workflow du 11 déc. réussi (48855416170); celui de ce push (49289700655) en cours au moment du journal.

## 2026-12-15
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucun article à corriger. Pages complétées : pilier /subventions-pme-quebec/, calendrier fiscal, lexique (ligne PDTS) et cotisations de l'employeur (liens vers les deux nouveautés).
- Publié : /programme-developpement-territorial-sectoriel-mapaq-subvention/ (subventions, `deadline` 2027-01-11) — Programme de développement territorial et sectoriel du MAPAQ, sous-volet 2.2. Sources : page Québec.ca (mise à jour le 9 nov. 2026), texte intégral du programme, formulaire (nov. 2026), instructions coût et structure (3 nov. 2026).
  - Vérification : programme lu mot à mot par une 2e lecture indépendante (taux, cumul 60 %, contribution 40 % dont 20 % en argent, dépenses, versements, critères, fin du programme le 31 mars 2027); appel, régions, montants et dépôt reconfirmés sur la page. Heure limite non publiée : dit dans l'article. Écart entre documents : francisation, 50 employés (programme) et 25 (section du formulaire), les deux mentionnés; salaire admissible, mais en nature seulement (instructions).
- Publié (ressource de référence) : /salaire-minimum-quebec/ — communiqués quebec.ca nos 68123, 70097, 65884, 60745, 53409 et deux pages de la CNESST. Vérification indépendante : tableau 2018-2026, taux et cinq exceptions confirmés. Seuls calculs : 664 $/semaine, 34 528 $/an, 1 040 $ par tranche de 0,50 $. Aucun taux 2027 officiel trouvé.
- Veille : DEC et Québec.ca, rien de nouveau depuis le 11 déc. Appel Primo-adoptants (MEIE, page mise à jour le 24 nov.) : dernière date de tombée le 4 nov. 2026, passée. Commission D'Astous : aucune date de fin trouvée (plateforme de consultation refusée, PROVENANCE_REQUIRED). CRITM, 35e appel (19 février 2027) : noté au PLAN pour le prochain passage.
- IndexNow : workflow du 14 déc. réussi (49289700655). Celui de ce push à vérifier au prochain passage.

## 2026-12-16
- Signalements (GitHub Issues) : aucun.
- Mises à jour : pilier /subventions-pme-quebec/, calendrier fiscal et lexique (ligne PSC); lien ajouté dans l'article PDTS. Aucun changement repéré par recherche aux programmes couverts.
- Publié : /programme-services-conseils-mapaq-agriconseils-subvention/ (subventions, `deadline` 2027-01-01) — sources : page Québec.ca (mise à jour le 15 déc. 2026), texte intégral du programme, guide administratif Agriconseils (avril 2026), offres d'aide 2026-2027 de la Montérégie et de l'Estrie.
  - Vérification : relecture indépendante, 17 énoncés, 16 confirmés; le 17e (plafond du plan d'affaires « par produit » ou « par année », libellés divergents) n'est pas dans l'article.
  - Écart officiel sur la date : texte du programme (sélection) et guide = 1er janvier pour les contrats; guide = 15 janvier pour les factures; page Québec.ca et section « procédure » du texte = 15 janvier. Date prudente retenue, écart expliqué dans l'article.
- Écarté : PRIMA R33 (clos le 7 déc. 2026); CRITM 35e appel (guide refusé aujourd'hui); pêche commerciale 2026-2027 (PDF lu à moitié seulement).
- Veille par recherche : DEC, IQ, CanExport, commission D'Astous (aucune date de fin trouvée), salaire minimum 2027 (aucune annonce officielle trouvée). Non accessibles aujourd'hui : liste des nouvelles de Québec.ca et page salaire minimum de la CNESST (PROVENANCE_REQUIRED); la veille des communiqués du 15-16 déc. est donc partielle, à reprendre demain.
- IndexNow : workflow du 15 déc. réussi (12 h 58 UTC). Celui de ce push à vérifier au prochain passage.

## 2026-12-17
- Signalements (GitHub Issues) : aucun.
- Mises à jour : pilier /subventions-pme-quebec/, /aides-dec-pme-quebec/ et calendrier fiscal (nouveaux articles); lien ajouté à la fin de l'article PDTS (sans changement de `updated`). Aucun changement repéré par recherche aux programmes couverts.
- Publié : /fonds-regional-innovation-transformation-alimentaire-pme-quebec/ (subventions, sans `deadline`) — sources : communiqué d'ISDE du 14 déc. 2026, communiqués de PrairiesCan et de l'APECA du même jour, page PTA du MAPAQ (mise à jour le 15 déc. 2026).
  - Limite dite clairement dans l'article : aucune modalité propre au Québec confirmée. Page du fonds (ised-isde) et liste des programmes de DEC refusées (PROVENANCE_REQUIRED); aucune page de DEC trouvée par recherche. Ne pas en conclure que DEC n'a rien publié.
- Publié : /reglement-violence-caractere-sexuel-travail-obligations-employeurs-quebec/ (regles) — sources : Gazette officielle du 27 mai 2026 (décret 741-2026, texte final) et page de la CNESST. Sanctions non traitées (absentes du règlement, LSST non lue).
  - Vérification des deux articles : relecture indépendante contre les sources. Corrigé avant publication : 350 M$ rattachés au Fonds de réponse stratégique dans son ensemble (pas à la deuxième ronde), 10 M$ « dans des cas exceptionnels » aux Prairies, « identifiés et, le cas échéant, analysés ».
- Écartés : appel « innovation au bénéfice de la nature » (terminé); fonds alimentaire de CanNor (territoires, pas le Québec); CRITM 35e appel (guide encore refusé).
- Veille par recherche : salaire minimum 2027, CanExport PME, date de fin de la commission D'Astous : aucune annonce officielle trouvée. Liste des nouvelles de Québec.ca refusée (PROVENANCE_REQUIRED), pour un deuxième jour : veille des communiqués partielle.
- IndexNow : workflow du 16 déc. réussi (13 h 03 UTC). Celui de ce push à vérifier au prochain passage.

## 2026-12-18
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /mise-a-jour-economique-quebec-2026-pme/ (document complet de Finances Québec : 751 M$ du FDE, dates de la Prime à l'entrepreneuriat québécois, liens; `updated`/`verified` 2026-12-18). Pages : calendrier fiscal (15 février, dividendes, taux de 2,2 %), pilier /subventions-pme-quebec/, lexique (DPE), guide ESSOR et prêts pardonnables (lien vers le suivi, sans changement de `updated`).
- Publié : /retour-tvq-aliments-papier-hygienique-commercants-quebec/ (fiscalite) — sources : bulletin 2026-8 et communiqué du 7 déc. 2026 (no 73390), nouvelle fiscale de Revenu Québec du 7 août 2026, bulletin 2026-4. Annonce manquée lors des passages du 8 au 11 déc.
- Publié : /taux-imposition-pme-quebec-deduction-petite-entreprise/ (fiscalite) — sources : bulletin 2026-3 (29 avril 2026), nouvelle fiscale de Revenu Québec du 4 mai 2026, fiche des dépenses fiscales, document de décembre 2026 (p. D.13). Mesure ancienne, mais elle vise l'exercice 2027 des sociétés à année civile. Calculs de la rédaction, identifiés comme tels : tableau des économies, tableau des exercices, 2 080 heures.
- Publié (ressource de référence) : /revision-aides-entreprises-quebec/ — suivi daté, d'après le document complet (p. B.27 à B.44, D.49), le communiqué, le bulletin 2026-9 et nos articles.
  - Vérification des trois textes : relecture indépendante pour la TVQ et la DPE (énoncés confirmés); chiffres du suivi recontrôlés au PDF. Corrigé avant publication : libellé des mesures fiscales dans le tableau des économies, « annonce » (et non création) de la commission D'Astous le 26 novembre, phrase non sourcée sur les renouvellements de cadres normatifs retirée, exemple des grossistes ajouté.
  - Limites dites dans les articles : règles transitoires de la TVQ non traitées par les sources lues; état d'adoption de la loi (DPE) non précisé.
- Non publié : modalités de DEC pour le Fonds régional de transformation alimentaire (page officielle repérée, mais refusée; seuls des chiffres d'un site tiers sont disponibles). CRITM 35e appel : guide encore refusé.
- Écartés : Programme d'appui à la recherche (communiqués 73399 et 73400) : écarté sur le titre seulement, non lu.
- Veille : salaire minimum 2027, aucune annonce officielle trouvée. Liste des nouvelles de Québec.ca refusée (PROVENANCE_REQUIRED) pour un troisième jour : veille des communiqués partielle, faite par recherche.
- IndexNow : workflow du 17 déc. réussi (50057998983). Celui de ce push à vérifier au prochain passage.

## 2026-12-21
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /retour-tvq-aliments-papier-hygienique-commercants-quebec/ — nouvelle fiscale de Revenu Québec du 8 déc. 2026 enfin lue (systèmes de facturation et de point de vente à ajuster avant le 15 févr. 2027; TPS inchangée; aucune règle transitoire publiée, ni dans le bulletin 2026-8); section « Que demande Revenu Québec aux commerçants? », encadré, source ajoutée; `updated`/`verified` 2026-12-21. Pages : pilier /subventions-pme-quebec/, calendrier fiscal et cotisations de l'employeur (liens vers la nouvelle page).
- Publié (ressource de référence de la semaine, file « Occasions SEO » no 7) : /ce-qui-change-1er-janvier-pme-quebec/ — cotisations 2027, indexation de 3,15 % (seuils 56 055 / 112 105 / 136 410 $, montant de base 19 549 $, déduction pour travailleur 1 495 $), DPE 2,2 %, dividendes non déterminés 2,69 %, carburants (-7 ¢/L du 21 déc. 2026 au 31 déc. 2027), transferts agricoles/pêche (1er janv. 2027, d'après le communiqué 73465 : la date n'a pas été trouvée dans la partie lue mot à mot du bulletin 2026-9), TVQ biens usagés (plan « dès janvier 2027 »), TVQ du 15 févr., C3i, échéances de janvier. Slug sans année; à refaire à la même URL pour 2028.
  - Vérification : relecture indépendante des sources le jour même (page RQ « Principaux changements pour l'année 2027 » et 2026, communiqué EDSC du 14 sept., bulletins 2026-3, 2026-8, 2026-9, nouvelles fiscales RQ du 4 mai et du 8 déc., communiqué 73465) : tous les chiffres confirmés. Taux de 0,06 % des normes du travail absent de la page RQ 2027 : non repris (seul le maximum de 106 000 $). Échéances MAPAQ et du 15 janvier reprises des articles et du calendrier vérifiés les 11, 15 et 16 déc.
- Veille : communiqué du MEIE du 18 déc. 2026 (newswire, « Moins de structures, plus de retombées pour nos innovateurs ») : financement du Conseil de l'innovation du Québec non reconduit, comité de transition; aucun programme pour PME touché selon la partie lue (surtout lue par résumé). Non publié; noté au PLAN pour le suivi de la révision des aides après lecture mot à mot. Salaire minimum 2027 : aucune annonce officielle trouvée. DEC par recherche : rien de nouveau (CEMR, Mikuniss déjà vus). Liste des nouvelles de Québec.ca refusée (PROVENANCE_REQUIRED) pour un quatrième passage; contournement utile : les pages officielles s'ouvrent quand elles sortent d'abord dans une recherche web.
- IndexNow : workflow du 18 déc. réussi (50300056459). Celui de ce push à vérifier au prochain passage.

## 2026-12-22
- Signalements (GitHub Issues) : aucun.
- Mises à jour : pilier /subventions-pme-quebec/, calendrier fiscal et lexique (ligne CRITM), mention « mis à jour le 22 décembre ». Aucun changement repéré par recherche aux programmes couverts.
- Publié : /critm-pso-innovation-transformation-metallique-subvention/ (subventions, `deadline` 2027-02-19) — 35e appel PSO du CRITM, en collaboration avec le MEIE. Source : guide des 33e, 34e et 35e appels (mis à jour le 13 août 2026), lu en entier (enfin lisible après recherche web).
  - Vérification : deuxième lecture indépendante, 16 énoncés; corrigés avant publication : « en collaboration avec » le MEIE (pas « financé par »), la GE n'est pas exclue des projets mixtes, adhésion « membres » (§3.4). Non repris (tableau ambigu à l'extraction texte) : cumul des fonds publics 80 % / 60 %; contradiction « incluant les FIR » (tableau) contre FIR « en sus » (§4.3) : on dit seulement 1,5 M$ par projet. Aucune heure limite dans le guide (dit dans l'article).
- Repéré, non publié : appel SIITEC « Favoriser la circularité dans l'industrie des emballages » (CRIBIQ, CQRDA, PRIMA Québec) : études de faisabilité, 50 % jusqu'à 50 000 $, contact d'un conseiller avant le 1er février 2027, dépôt le 17 février 2027 à midi, d'après Québec circulaire (agrégateur, page du 17 déc.). Page officielle de PRIMA non trouvée par recherche (non lue) : ne pas publier avant de la lire.
- Fonds régional de transformation alimentaire : pages de DEC et d'ISDE encore refusées (PROVENANCE_REQUIRED); aucune page DEC dans les résultats de recherche. Article inchangé.
- Veille : liste des nouvelles de Québec.ca refusée (cinquième passage). Recherche DEC et Québec.ca : rien de nouveau. Salaire minimum 2027 : aucune annonce officielle trouvée.
- IndexNow : workflow du 21 déc. réussi (50804884788). Celui de ce push à vérifier au prochain passage.

## 2026-12-23
- Signalements (GitHub Issues) : aucun.
- Mises à jour : pilier /subventions-pme-quebec/ (deux tableaux), calendrier fiscal (1er et 17 février), lexique (SIITEC), mention « mis à jour le 23 décembre ». Aucun changement repéré par recherche aux programmes couverts.
- Publié : /siitec-etude-faisabilite-emballage-economie-circulaire-subvention/ (subventions, `deadline` 2027-02-17) — appel « Favoriser la circularité dans l'industrie des emballages » (CRIBIQ, PRIMA Québec, CQRDA). Sources : page PRIMA (modifiée le 17 déc. 2026) et guide des déposants (PDF), lus en entier.
  - Vérification : relecture indépendante, 17 énoncés; corrigés avant publication : coopératives « dont les activités sont similaires à celles d'une entreprise d'économie sociale », l'étude doit profiter à plusieurs entreprises d'un même secteur (ajouté). Contradictions des sources dites dans l'article : heure de dépôt (midi sur la page, 17 h dans le guide), sigle CRBIQ/CRIBIQ (CRIBIQ retenu), ministère nommé « MDEIE » dans le guide (repris comme tel). La date du 1er février pour le contact vient de la page seulement. Page Alliance Polymères (2022, ancien appel SIITEC) écartée.
- Écartés : appel « innovation collaborative dans les secteurs stratégiques » (Québec.ca, mis à jour le 15 déc.) : terminé le 1er avril 2026. PRIMA INNOV-R PME (dépôt 2 nov. 2026) et appel général R33 (7 déc. 2026) : terminés.
- Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED). Article inchangé.
- Veille : salaire minimum 2027, aucune annonce officielle trouvée. DEC par recherche : rien de nouveau. Liste des nouvelles de Québec.ca non tentée (refusée cinq passages de suite); veille par recherche.
- IndexNow : workflow du 22 déc. réussi (51062114392). Celui de ce push à vérifier au prochain passage.

## 2026-12-24
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune. Aucun changement repéré par recherche aux programmes couverts; prochaines bascules prévues au PLAN (services-conseils MAPAQ après le 1er janvier, PDTS après le 11 janvier).
- Publié : rien (aucune nouvelle vérifiable pour les PME; veille de la veille de Noël). Ressource de référence de la semaine déjà publiée le 21 déc.
- Écartés : Programme transformation alimentaire 2026-2028 du MAPAQ (page mise à jour le 15 déc.) : volets 1 à 3 fermés le 10 août 2026, volet 4 le 14 août 2026 à 16 h, enveloppe épuisée, aucune nouvelle demande. Pas de nouvelle; à surveiller pour une réouverture. Appel « innovation au bénéfice de la nature » (Relations internationales) : terminé (déjà noté le 17 déc.). Appel de l'Assemblée nationale 2027-2028 et SODEC (cycle 2027-2030, volet 2) : hors cible PME générale, non lus.
- Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED). Communiqué DEC du 25 juin 2026 (34 M$, 52 bénéficiaires) lu : ne nomme pas ce fonds; il annonce un appel de propositions des ADR « à l'automne 2026 » (150 M$, Croissance économique régionale par l'innovation). Article inchangé.
- Veille : salaire minimum 2027, aucune annonce officielle trouvée. DEC par recherche : rien de nouveau. PSCE volet 2 : aucun guide plus récent que celui de juillet 2026 repéré par recherche.
- IndexNow : workflow du 23 déc. réussi (51336983919). Aucun article modifié dans ce push (fichiers editorial/ seulement).

## 2026-12-25
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune. Aucun changement repéré par recherche aux programmes couverts; prochaines bascules au PLAN (services-conseils MAPAQ après le 1er janvier, PDTS après le 11 janvier).
- Publié : rien (jour de Noël, aucune nouvelle vérifiable). Ressource de référence de la semaine déjà publiée le 21 déc.
- Veille par recherche : DEC, Québec.ca (appels de projets), salaire minimum 2027 (aucune annonce officielle), Fonds régional de transformation alimentaire (aucune page officielle dans les résultats; seulement un site tiers, non utilisé). Page quebec.ca « appel-ia-quantiques » revue dans les résultats : déjà écartée en novembre (redirige vers la liste générale).
- IndexNow : dernier workflow réussi le 23 déc. (51336983919); aucun article modifié depuis.

## 2026-12-28
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /irrt-dec-reponse-tarifaire-pme-quebec-liquidites-2-millions/ — page de DEC modifiée le 23 déc. 2026 (lue deux fois, indépendamment) : liquidité jusqu'à 2 M$ (jusqu'à 49 ETP) ou **5 M$ (50 à 499 ETP)**, cumul non remboursable 3 M$ / 6 M$, nouveau volet **Fonds pour la sécurité alimentaire** (sans démonstration des tarifs; 1 M$ non remboursable à 50 %, remboursable à 75 % au-delà; coûts pas avant le 11 juin 2026; fin 31 mars 2028), critère d'exportation de 25 % : États-Unis seulement (la Chine n'apparaît plus). Titre, `titre_seo`, description, `updated`/`verified` 2026-12-28, ligne « Mise à jour » en fin d'article. Répercuté : /aides-dec-pme-quebec/, pilier /subventions-pme-quebec/, lexique. PAUPME : page Québec.ca mise à jour le 15 déc. 2026, aucune modalité changée; `verified` 2026-12-28 (sans `updated`).
- Publié : /programme-alimentation-sante-mapaq-subvention/ (subventions, sans `deadline` : volets 1 et 2 en continu jusqu'au 31 mars 2029 ou épuisement des crédits) — sources : page Québec.ca (mise à jour le 15 déc. 2026), texte du programme 2026-2029 (lu jusqu'à la p. 18), guides des volets 1 et 2 (juin 2026, lus en entier).
  - Vérification : relecture indépendante, 18 énoncés, tous confirmés. Nuancés avant publication : bonification « d'au plus 10 % » (« peut être consentie »), exemple de cumul refusé (apport privé de 10 % aussi). Non repris : délai de révision (30 jours sur la page, 20 jours ouvrables dans les guides), modalités de versement (PG p. 19 non lue). Volet 3 (appel terminé le 23 oct. 2026) seulement mentionné.
- Publié (ressource de référence de la semaine, file « Occasions SEO » no 6) : /aides-exportation-tarifs-douaniers-pme-quebec/ — comparatif PSCE volet 2, CanExport PME, IRRT, PAUPME + autres mesures de la liste Québec.ca (FORCE, report FLI, Panorama, DÉPART, ESSOR; FORCE et Panorama non analysés, dit dans la page). Sources lues aujourd'hui : guide PSCE volet 2 (sept. 2026, périodes 2027 « À venir »), pages CanExport PME (page principale : « actuellement fermé », toutes les demandes 2026-2027 traitées; guide 2026-27 lu à moitié en texte intégral, reste par résumé; chiffres clés confirmés par deux pages), page IRRT, page PAUPME, liste des mesures tarifaires (mise à jour le 15 déc.). Liens ajoutés depuis le pilier, l'IRRT et le PAUPME.
- Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED). Ne pas confondre avec le volet « Fonds pour la sécurité alimentaire » de l'IRRT (aucun lien établi par les sources). Article inchangé.
- Veille : salaire minimum 2027, aucune annonce officielle trouvée. DEC par recherche : rien de nouveau hors IRRT. Québec.ca (appels de projets) : rien de nouveau. Contournement confirmé : les pages s'ouvrent quand elles sortent d'abord dans une recherche web dans la même session.
- IndexNow : dernier workflow réussi le 23 déc. (51336983919); celui de ce push à vérifier au prochain passage.

## 2026-12-28 (avec Antonin) — éditeur
- Mention d'Acteur Social retirée de la page À propos et des données structurées de toutes les pages. Nouvelle formulation : média privé fondé par un entrepreneur de Montréal, pas un site gouvernemental.
- À propos : formulation remplacée, à la demande d'Antonin, par « un regroupement de propriétaires, d'experts et d'entrepreneurs du Québec ». Antonin confirme que des experts participent au projet et à la vérification.

## 2026-12-28 (soir, avec Antonin) — audit SEO et UI/UX
- Trouvé et corrigé : 13 pages débordaient sur téléphone (tableaux; jusqu'à 364 px); compte à rebours trop long d'un jour et « dernier jour » jamais affiché; aucun schéma sur les guides, rubriques et le calendrier; aucune image de partage; guides, Fiscalité et Règles absents du menu; `lastmod` du sitemap toujours à la date du jour pour les pages; 32 titres au-delà de 75 caractères avec le nom du site; liens « À lire aussi » concentrés sur les articles récents; contraste insuffisant de l'or en petit texte; montants coupés en fin de ligne.
- Nouveau : /guides/, /nouvelles/, sommaire dans les guides, pied de page en colonnes, pastille « Terminé » pour les dates passées, page 404 utile, avertissements SEO dans le build, vérification des ancres et des images.
- Retiré : page vide /categorie/appels-offres/ (noindex, aucun lien). Elle reviendra seule au premier article de cette catégorie.
- Texte des articles inchangé (comparaison automatique, 29 sur 29). Lighthouse mobile : 100 partout sur 4 gabarits (accessibilité 92-93 avant sur l'accueil et les articles).
- Guides : date de mise à jour déplacée du texte vers `updated` (dates inchangées).

## 2026-12-29
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /revision-aides-entreprises-quebec/ — Conseil de l'innovation du Québec : financement non reconduit, comité de transition vers « d'autres organismes déjà bien établis » (communiqué MEIE no 73609 du 18 déc. 2026, relu en entier; aucun organisme, aucune date ni aucun programme pour PME nommés, dit dans la page). Ligne au tableau, section, chronologie, source; `updated` 2026-12-29. /mise-a-jour-economique-quebec-2026-pme/ : nouvelle fiscale de Revenu Québec du 15 déc. 2026 ajoutée en source (C3i avant le 1er janv. 2028, congé fiscal au 31 déc. 2027, biens exclus : concordent avec l'article); `verified` 2026-12-29, sans `updated`.
- Publié : rien (aucune nouvelle vérifiable pour les PME). Ressource de référence de la semaine déjà publiée le 28 déc. (/aides-exportation-tarifs-douaniers-pme-quebec/).
- Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED). L'accueil de DEC le montre « Accepte les demandes » (simple fiche, sans modalités). Article inchangé.
- Veille : salaire minimum 2027, aucune annonce officielle; CanExport PME toujours fermé, aucune date 2027-2028; PSCE volet 2, aucun guide plus récent que juillet/septembre 2026; DEC et Québec.ca (appels de projets) par recherche : rien de nouveau. Liste des nouvelles de Québec.ca refusée.
- IndexNow : workflows du 29 déc. (01 h 34 et 01 h 37 UTC) réussis. Celui de ce push à vérifier au prochain passage.

## 2026-12-30
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /iria-dec-intelligence-artificielle-pme-quebec/ — page de DEC modifiée le 10 nov. 2026 (lue deux fois, indépendamment) : ajout des exemples de clients non admissibles (commerce de détail, restauration, transport, construction domiciliaire, garderies, coiffure et esthétique, bars, OBNL hors accompagnement), des activités non financées (logiciels d'IA prêts à l'emploi sans personnalisation et intégration importantes, achat courant de logiciels, formation seule, modernisation TI générale) et de la mention « normalement sur invitation » pour les OBNL. Taux et forme de l'aide inchangés. Description, `updated`/`verified` 2026-12-30, ligne « Mise à jour » en fin d'article. Répercuté dans /aides-dec-pme-quebec/ (`updated` 2026-12-30).
- Publié : rien (semaine des fêtes, aucune nouvelle vérifiable pour les PME). Ressource de référence de la semaine déjà publiée le 28 déc.
- DÉPART : communiqué du 28 mai 2026 (réouverture, environ 25 M$, 15 000 $ à 125 000 $) relu : concorde avec l'article; aucune date limite ni prolongation au-delà du 31 mars 2027 annoncée. Guide IQ le plus récent repéré : mai 2026.
- Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED). Article inchangé.
- Veille par recherche : salaire minimum 2027 (aucune annonce), Revenu Québec (dernière nouvelle fiscale pour entreprises : 15 déc., déjà intégrée), Québec.ca et newswire (rien de neuf), DEC (rien de neuf), PME MTL (rien de daté).
- IndexNow : workflows du 29 déc. (01 h 34, 01 h 37 et 12 h 51 UTC) réussis. Celui de ce push à vérifier au prochain passage.

## 2026-12-31
- Signalements (GitHub Issues) : aucun.
- Mises à jour : aucune nécessaire. Programme services-conseils (MAPAQ) : date de dépôt des contrats le 1er janvier 2027, article exact aujourd'hui; à passer en « prochaine année » au prochain passage (voir PLAN, 0a).
- Publié : rien (veille de jour férié, aucune nouvelle vérifiable pour les PME). Ressource de référence de la semaine déjà publiée le 28 déc.
- Veille par recherche : salaire minimum 2027 (aucune annonce officielle); Québec.ca (aucun communiqué pour les PME après le no 73609 du 18 déc.); DEC (rien de nouveau). Communiqué IQ « 4 G$ » (no 73376) revu : déjà noté le 7 déc., bilan de grand V, pas un nouveau programme. Fonds régional de transformation alimentaire : page de DEC encore refusée (PROVENANCE_REQUIRED); article inchangé.
- IndexNow : workflow du 30 déc. (12 h 51 UTC) réussi. Celui de ce push à vérifier au prochain passage.
- Rappel : rapport mensuel de décembre au premier passage de janvier (RAPPORTS.md + notification à Antonin).

## 2027-01-01
- Signalements (GitHub Issues) : aucun.
- Mises à jour : /programme-services-conseils-mapaq-agriconseils-subvention/ — date du 1er janvier (contrats, guide) passée; page Québec.ca revérifiée (mise à jour le 15 déc. 2026, copie du 31 déc.) : volet 1 « en continu jusqu'au 15 janvier de chaque année »; volet 2 jusqu'au 15 février, au plus tard le 15 décembre 2027; volet 3 sans appel en cours. Titre, description, « À retenir », lead, analyse, `deadline` 2027-01-15, `updated`/`verified` 2027-01-01, ligne « Mise à jour ». Répercuté : pilier /subventions-pme-quebec/, calendrier fiscal (`updated` 2027-01-01), ce qui change au 1er janvier.
- Publié : rien (jour de l'An, aucune nouvelle vérifiable). Ressource de référence de la semaine déjà publiée le 28 déc.
- Rapport mensuel de décembre rédigé (RAPPORTS.md); export Search Console de décembre non reçu (dossier gsc/ et Google Drive vérifiés). Notification envoyée à Antonin.
- Veille par recherche : salaire minimum 2027 (aucune annonce officielle), DEC (rien de nouveau), Fonds régional de transformation alimentaire (aucune page officielle dans les résultats, seulement un site tiers; article inchangé).
- IndexNow : workflows du 30 déc. réussis (dernier IndexNow 52753671939). Celui de ce push à vérifier au prochain passage.


## 2027-01-01 (avec Antonin) — export Search Console de décembre
- Export reçu et enregistré (editorial/gsc/2027-01-01/); bilan dans RAPPORTS.md, priorités dans PLAN.md, leçon ajoutée à CLAUDE.md.
- /commission-dastous-…/ : définition en tête, sous-titres en questions, nouveau titre; pages Québec.ca relues (mises à jour le 15 et le 18 déc. 2026), toujours aucune date de fin.
- /cotisations-employeur-quebec/ : CNESST ajoutée (maximum assurable 106 000 $, hebdomadaire 2 032,99 $, page CNESST; taux moyen 1,71 $, communiqué du 16 juin 2026); calcul des charges sociales pour trois salaires (40 000 $, 60 000 $, 90 000 $) à partir des taux officiels; sous-titres avec sigle et année.
- /salaire-minimum-quebec/ : tableau par semaine, mois et année (calcul à 16,60 $); aucun taux 2027 annoncé au 1er janvier.
- /calendrier-fiscal-pme-quebec/ : date de la Déclaration des salaires confirmée par le guide 2026 de la CNESST (avant le 15 mars 2027; pénalité de 25 $ à 2 500 $). Le PDF garde l'ancien nom de fichier (guide-declaration-salaires2025.pdf).
- /ce-qui-change-1er-janvier-pme-quebec/ : CNESST ajoutée.
- Titres de recherche seulement : TVQ, impôt des PME, PSCE.
- Antonin a demandé l'indexation de /calendrier-fiscal-pme-quebec/ et de /paupme-tarifs-douaniers-pret-150000-admissibilite/ dans Search Console : vérifier leurs impressions dans l'export de février. Il ne veut pas de tâche planifiée supplémentaire; le bilan avec lui reste mensuel.

## 2027-01-01 (après-midi, avec Antonin) — trois outils
- Nouveau : trouveur de subventions (23 programmes, données dans data/programmes.yml, tirées des articles vérifiés), calculateur du coût d'un employé 2027 (data/taux-paie.yml, 300 cas comparés à un calcul de référence, 0 écart), événements pour entrepreneurs (data/evenements.yml, 12 événements confirmés par l'organisateur ou le lieu), index /outils/, abonnements d'agenda .ics.
- Sources des événements : cciquebec.ca, strategiespme.com, zonemembre.entrechefspme.com, startupfest.com, convention.qc.ca (ACRGTQ); salons industriels : annonce des dates dans le Magazine MCI du Groupe Pageau, l'organisateur (le site groupepageau.com n'affichait pas les dates : à revérifier au printemps).
- Accueil : question d'accroche et section Outils; menu : Outils; encadré d'outil sous les articles et les guides.
- Règles de mise à jour ajoutées à CLAUDE.md.

## 2027-01-01 (fin de journée, avec Antonin) — test par 12 utilisateurs types
- Méthode : 12 profils (editorial/PROFILS.md), deux passages, chaque signalement reproduit avant correction.
- Erreurs de fond corrigées : ESSOR 1A proposé aux restaurants dans le trouveur alors que l'article les exclut; festivals et PSCE dits entièrement fermés alors que des volets restent ouverts; secteurs exclus d'ESSOR présentés comme valables pour 1B/1C; IRRT absente pour un achat d'équipement; critères « au moins un » de l'IRRT affichés comme obligatoires (sous-puces mal décalées); « seul programme non remboursable » (guide DEC); « projets » au lieu de « demandes » de moins de 10 M$ (fonds alimentaire); Emplois d'été Canada présenté au présent dans trois pages. Corrections signalées en bas des pages visées.
- Nouveau guide : /aide-demarrer-reprendre-entreprise-quebec/ (Réseau accès PME, Fonds locaux d'investissement, Repreneuriat Québec). Sources lues le 1er janvier : quatre pages Québec.ca et Investissement Québec. Aides terminées signalées : Soutien au travail autonome (candidatures acceptées avant le 1er mai 2024), Fonds de transfert d'entreprise du Québec (31 décembre 2025).
- FORCE et Panorama ajoutés au comparatif tarifs et exportation (pages d'Investissement Québec; Panorama lu par extrait de recherche seulement : à relire au complet).
- Cotisations : chiffres en tête, repères du FSS par masse salariale, employeurs associés (Revenu Québec). Salaire minimum : décret de l'entretien d'édifices publics de Montréal (23,25 $ depuis le 4 mars 2026, LégisQuébec). Calendrier fiscal : solde d'impôt des sociétés, versements à l'ARC.
- Outils : trouveur à 30 fiches, besoins « Démarrer », « Vendre ou reprendre » et « Organiser un festival », raison de chaque programme écarté; calculateur avec pourboires, « 3,4 M$ » et « 50k » compris, message si une saisie est illisible (400 cas comparés, 0 écart); ajout d'une seule date à l'agenda; échéances du 1er février et du 31 mars au calendrier.
- Gabarit : tailles en rem, tableaux à deux colonnes empilés sur téléphone, focus et bordures plus foncés, impression resserrée avec l'adresse des sources, téléphones et courriels cliquables, fil « Accueil › rubrique ».
- Subvention salariale : le guide de Services Québec relu par l'outil était une copie de mai 2023 (40 %). L'article garde 50 %, vérifié le 2 décembre dans la version du 3 mars 2026. À rouvrir au prochain passage.
- Mention « appels d'offres » retirée de la description du site et de la page À propos : aucun contenu sur ce sujet pour l'instant.
