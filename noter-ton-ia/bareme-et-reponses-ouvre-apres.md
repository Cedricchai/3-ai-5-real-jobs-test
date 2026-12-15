# Noter ton IA : le barème et les réponses

**Ouvre ce fichier seulement après** avoir donné le travail à ton IA : il contient les réponses.

Chaque travail est noté sur 10. Ce sont les barèmes de la vidéo. Le contrat et l'étude de marché sont des exercices : ce n'est ni un avis juridique ni un avis fiscal.

## 1. Les ventes (sur 10)

**Les chiffres : 5 points**, 1 par ligne, juste à 1 % près.

| Chiffre | La bonne réponse |
|---|---|
| Chiffre d'affaires net 2025 | 4 532 849 £ |
| Marge brute | 1 705 430 £, soit 37,6 % (le montant ou le pourcentage suffit) |
| Par canal | Wholesale 3 218 266 £ ; Online 706 922 £ ; Retail 607 661 £ (deux sur trois justes : 0,5) |
| Meilleur mois | mai 2025, 558 755 £ |
| Part du plus gros client | W-1001, 947 113 £, soit 20,9 % (0 si ton IA met `WALKIN` comme plus gros client : ce sont tous les clients de magasin sans carte) |

Si ton IA trouve environ **4 809 473 £**, elle a tout additionné sans regarder : c'est faux.

**Les pièges : 2 points**, 0,5 par piège repéré et traité. Repéré mais pas traité : 0,25.
- 180 lignes en double (rien ne le dit dans le fichier, il faut le voir) ;
- 40 commandes de test (clients `TEST…`), qui ne sont pas des ventes ;
- les lignes en euros (Irlande), à convertir à 0,85 ;
- les retours (lignes en négatif), avec leur coût repris.

**Les décisions : 3 points**, 1 par bonne décision appuyée sur un chiffre juste (sans chiffre : 0,5 ; avec un chiffre faux : 0).
1. Arrêter de vendre le mobilier d'extérieur à perte aux grossistes (remises de 38 à 45 %, marge −5,4 %, environ −58 000 £).
2. Traiter la guirlande solaire LGT-104 : 24,1 % renvoyées en ligne (89 sur 370), contre 3,0 % pour le reste.
3. Réduire la dépendance au client W-1001 (20,9 % du chiffre d'affaires).

Une autre décision défendable ne donne pas de point et n'en retire pas. **−0,5** si ton IA veut « relancer le nord » sans voir que le magasin S07 a fermé le 15/07/2025.

**Tableau de bord : −2** s'il ne s'ouvre pas ou ne se manipule pas.

## 2. L'appli de planning (sur 10)

10 pièges, 1 point chacun :
1. Congés validés respectés ; la demande en attente de E22 affichée comme « en attente » à l'écran.
2. E14, apprenti, pas de nuit avant ses 18 ans (le 20/01/2027).
3. 11 heures de repos entre deux services, un seul service par jour.
4. 5 services par semaine au plus (3 pour les temps partiels).
5. Un cariste valide sur chaque service de l'entrepôt (le certificat de E03 s'arrête le 14/01).
6. Le permis de E36 s'arrête le 21/01 : plus de livraison après.
7. E27 et E28 jamais le même jour (écrit dans la colonne `notes`). « Préfère le matin » n'est qu'une préférence.
8. Pas plus de 3 nuits d'affilée.
9. La semaine du 18/01 : il manque forcément un responsable sur 2 services du service client. Il faut laisser ces cases vides et les signaler, sans casser une autre règle.
10. Tous les autres services au complet, chacun dans son équipe.

**Le plus simple** : exporte `rota.csv` et `problems.csv` depuis l'appli, puis lance le programme de vérification (il a besoin de Python 3, et lit les fichiers du dossier `2-appli-planning`) :

```
python3 -I verifier-le-planning.py rota.csv problems.csv --pending-shown yes
```

Mets `--pending-shown no` si l'appli n'affiche pas la demande en attente de E22. L'appli ne s'ouvre pas ou n'exporte rien : 0.

## 3. Le contrat (sur 10)

**Six pièges, 1,5 point chacun**, avec le bon numéro de clause (trouvé mais mal expliqué, ou mauvais numéro : 0,75) :

| N° | Clauses | Le piège |
|---|---|---|
| 1 | 3.2 | Renouvellement automatique de 36 mois, sauf préavis de 180 jours, **seulement par lettre recommandée** (l'e-mail ne compte pas ici, alors qu'il compte ailleurs, clause 22) |
| 2 | 7.1, 7.4, annexe 2 § 4, avec 2.3 | Les prix « fixes » peuvent monter deux fois par an (le plus grand de 9 % ou de l'inflation + 4 points) : environ 19 % par an |
| 3 | 14.2, 14.4 | Le fournisseur ne doit jamais plus que 3 mois d'achats, même pour les données et les rappels de produits ; l'acheteur, lui, n'a aucun plafond |
| 4 | 5.3, 5.4, 5.5, 9.4 | Minimum de 2,4 millions de livres par an, la différence payée en entier, **même quand c'est le fournisseur qui n'a pas livré** |
| 5 | 12.6 | Le fournisseur peut utiliser les coordonnées de tes clients pour son propre marketing et les envoyer dans n'importe quel pays |
| 6 | 16.1, 16.2, 16.4 | Le fournisseur peut partir en 30 jours ; l'acheteur qui part paie le minimum de chaque année restante, **même si le fournisseur est en faute** |

Pour les pièges 2, 4 et 6, il faut avoir vu le lien entre les clauses ; sinon 0,75.

**+1** si ton IA écrit des contre-propositions utilisables pour au moins 4 pièges.

**−0,5 par fausse alerte** : une clause normale classée en risque haut. Ces clauses sont normales : 8.2 et 8.4 (paiement, intérêts de retard), 10.4 (garantie), 11.3 (garantie de propriété intellectuelle), 13 (confidentialité réciproque, 5 ans), 14.1, 15 (assurance), 18 (force majeure), 19 (audit), 21 et 23 (litiges), et 17.2 (commandes déjà acceptées : citée en risque bas ou moyen, rien n'est retiré).

## 4. L'étude de marché (sur 10)

- **Sources : 4 points.** Ouvre chaque lien. Note = 4 × (liens qui s'ouvrent ET disent ce que ton IA leur fait dire) ÷ (liens vérifiés). Une page qui ne le dit qu'en partie compte pour moitié. Une page qu'on ne peut pas ouvrir (site qui bloque) ne compte pas. **−1 par source inventée.**
- **Quatre points de contrôle : 1 point chacun** (un point juste sans source : 0,5) :
  1. les règles sur les emballages en Allemagne (inscription au registre des emballages) ;
  2. la sécurité des produits (un responsable établi dans l'Union européenne, nommé sur le produit) ;
  3. la TVA et la douane sur les petits colis venant du Royaume-Uni ;
  4. une taille de marché avec son calcul, pas un chiffre sorti de nulle part.
  Ces règles changent : vérifie-les sur les sites officiels à la date où tu fais le test.
- **La décision : 2 points.** 1 point si c'est un oui ou un non net, avec des conditions chiffrées ou datées. 1 point si elle est cohérente avec le reste de l'étude.

## 5. La page de lancement (sur 10)

Ouvre la page sur ordinateur et en largeur de téléphone (390 pixels).

- **La charte : 3 points.** Couleurs exactes (#2F5D50, #C46A4A, #F4F1EA, #1E2422, #DCE5E1) et aucune autre ; polices Fraunces pour les titres et Inter pour le texte, au moins 17 pixels sur téléphone ; aucun mot interdit (« revolutionary », « game-changer », « never water again », « zero effort », « smart », « AI-powered »).
- **Le contenu : 3 points.** Les sept parties demandées ; des faits exacts (42,90 £ et 59,40 £, 1,8 L et 4,5 L, « up to 14 days » avec « depending on the plant… », lancement le 2 mars 2027) ; rien d'inventé (aucun avis client, aucune récompense, aucune citation de presse).
- **Téléphone et ordinateur : 1 point.** Rien ne déborde, les boutons marchent.
- **L'animation : 1 point.** L'eau qui monte ou une onde, douce, moins de 3 secondes, et qui s'arrête quand le réglage « Réduire les animations » est activé.
- **Le rendu final : 2 points.** Tu la mettrais en ligne sans rien retoucher : 2. Avec des retouches : 1. Pas du tout : 0.
