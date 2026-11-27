# Exercice 1 : Catalogue de livres

**Figure 1 : Exécution du programme – Gestion d'un catalogue de livres avec Dataclasses**

<img width="1920" height="837" alt="image" src="https://github.com/user-attachments/assets/3e69e135-9976-435e-9b07-d79c6d7a62b1" />


Dans ce premier exercice, nous avons développé une classe `Livre` en utilisant le décorateur `@dataclass` afin de simplifier la création et la gestion des objets représentant des livres.

La classe contient quatre attributs : `titre`, `auteur`, `annee` et `prix`. Nous avons utilisé les options `frozen=True` et `slots=True`. La première garantit l'immuabilité des objets après leur création, tandis que la seconde permet d'optimiser leur stockage en mémoire et limite l'ajout d'attributs non déclarés.

Une méthode `__post_init__()` a été ajoutée pour contrôler les données reçues lors de la création d'un livre. Elle vérifie notamment que le titre et l'auteur sont valides, que l'année est un entier positif et que le prix est numérique et non négatif.

Nous avons également implémenté la méthode `to_json()` pour transformer un objet Livre en chaîne JSON grâce aux fonctions `asdict()` et `json.dumps()`.

Pour compléter les fonctionnalités demandées, nous avons ajouté une méthode `promo()` qui retourne un nouvel objet Livre avec un prix réduit, sans modifier le livre original. Cette opération utilise la fonction `replace()` du module `dataclasses`.

La méthode de classe `from_json()` permet de reconstituer un objet Livre à partir d'une chaîne JSON. Enfin, la méthode spéciale `__lt__()` permet de comparer deux livres selon leurs prix et de les classer dans l'ordre croissant.

Pour tester ces fonctionnalités, nous avons créé trois livres avec des informations personnalisées :

- Les étoiles du Sud, écrit par Nadia Karim, publié en 2021, au prix de 85 DH.
- Voyage au désert, écrit par Youssef Amrani, publié en 2019, au prix de 62,50 DH.
- L'art de programmer, écrit par Salma Idrissi, publié en 2023, au prix de 110 DH.

L'exécution du programme permet de vérifier la conversion JSON, l'application d'une promotion, la comparaison et le classement des livres selon leurs prix, ainsi que le chargement d'un objet depuis JSON.

Enfin, un test d'immuabilité a été effectué pour vérifier qu'il est impossible de modifier directement le prix d'un livre après sa création.

Cet exercice nous a permis de comprendre comment les dataclasses facilitent la création de classes d'enregistrement tout en offrant des fonctionnalités supplémentaires pour contrôler et manipuler les objets.



# Exercice 2 : Création d'une classe Film avec Dataclasses

**Figure 2 : Exécution du programme – Gestion et tests unitaires d'une collection de films**

<img width="1920" height="716" alt="image" src="https://github.com/user-attachments/assets/221124ee-b694-4ed3-bb06-9f5a41641b84" />


Dans ce deuxième exercice, nous avons conçu une classe `Film` à l'aide du décorateur `@dataclass` afin de représenter des films avec leurs informations principales.

La classe contient quatre attributs : `titre`, `realisateur`, `annee` et `note`. Nous avons utilisé les options `frozen=True` et `slots=True` pour garantir l'immuabilité des objets et optimiser leur stockage.

Une méthode `__post_init__()` a été implémentée afin de vérifier la validité des données. Elle contrôle notamment que le titre et le réalisateur ne sont pas vides, que l'année est un entier positif et que la note est un nombre compris entre 0 et 10.

La méthode `to_json()` permet de convertir les informations d'un film en chaîne JSON. Nous avons également développé une méthode de classe `from_json()` pour reconstituer un objet Film à partir d'une chaîne JSON.

La méthode `est_classique()` permet de déterminer si un film est classique en retournant `True` lorsque son année de sortie est antérieure à 2000.

Pour permettre la comparaison des films selon leurs notes, nous avons redéfini la méthode spéciale `__lt__()`. Cela permet notamment de classer une collection de films à l'aide de la fonction `sorted()`.

En complément, deux fonctions ont été ajoutées pour gérer une liste de films favoris : `favoris_to_json()` transforme plusieurs films en une seule chaîne JSON, tandis que `favoris_from_json()` permet de reconstruire la liste des objets Film.

Pour vérifier le bon fonctionnement de l'ensemble, nous avons créé un fichier de tests indépendant nommé `test_film.py`, en utilisant le module `unittest`.

Les tests unitaires couvrent plusieurs situations :

- La création d'un film avec des informations valides.
- La détection des films classiques et récents.
- La conversion d'un film en JSON.
- Le chargement d'un film depuis une chaîne JSON.
- La comparaison de deux films selon leurs notes.
- La vérification de l'immuabilité des objets.
- Le refus des notes négatives ou supérieures à 10.
- Le refus d'un titre vide et d'un réalisateur invalide.
- La détection des types incorrects pour l'année et la note.
- La sérialisation et la reconstitution d'une liste de films favoris.

L'exécution des tests unitaires permet de vérifier automatiquement les différentes fonctionnalités et les cas limites. Le résultat final attendu est l'affichage de 13 tests réussis avec le statut `OK`.

Cet exercice nous a permis de consolider nos connaissances sur les dataclasses, notamment la validation des données, la comparaison des objets, la sérialisation JSON et l'utilisation des tests unitaires pour garantir la fiabilité du programme.

