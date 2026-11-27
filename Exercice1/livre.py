
from dataclasses import dataclass, asdict, replace
import json


# frozen=True : empêche la modification des attributs
# slots=True : optimise le stockage des attributs
@dataclass(frozen=True, slots=True)
class Livre:

    # Attributs du livre
    titre: str
    auteur: str
    annee: int
    prix: float

    # Vérification des données lors de la création
    def __post_init__(self):

        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")

        if not isinstance(self.auteur, str) or not self.auteur.strip():
            raise ValueError("L'auteur doit être une chaîne non vide.")

        # bool est un sous-type de int en Python : on le refuse explicitement
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")

        if self.annee <= 0:
            raise ValueError("L'année doit être positive.")

        if isinstance(self.prix, bool) or not isinstance(self.prix, (int, float)):
            raise TypeError("Le prix doit être numérique.")

        if self.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")

    # Transformer le livre en JSON
    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # Retourner un nouveau livre avec un prix réduit
    # L'objet original reste inchangé grâce à frozen=True
    def promo(self, prix_reduit):

        if isinstance(prix_reduit, bool) or not isinstance(prix_reduit, (int, float)):
            raise TypeError("Le prix réduit doit être numérique.")

        if prix_reduit < 0 or prix_reduit >= self.prix:
            raise ValueError("Le prix réduit doit être positif ou nul et inférieur au prix initial.")

        return replace(self, prix=prix_reduit)

    # Reconstituer un livre à partir d'une chaîne JSON
    @classmethod
    def from_json(cls, texte_json):

        donnees = json.loads(texte_json)

        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit contenir un objet.")

        # Vérifier que les quatre champs nécessaires sont présents
        champs = {"titre", "auteur", "annee", "prix"}

        if set(donnees.keys()) != champs:
            raise ValueError("Les champs JSON ne correspondent pas à la classe Livre.")

        return cls(**donnees)

    # Comparer deux livres selon leur prix croissant
    def __lt__(self, autre):

        if not isinstance(autre, Livre):
            return NotImplemented

        return self.prix < autre.prix
