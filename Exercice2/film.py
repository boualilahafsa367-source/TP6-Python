
from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:

    # Informations principales du film
    titre: str
    realisateur: str
    annee: int
    note: float

    # Vérifier les valeurs reçues lors de la création
    def __post_init__(self):

        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")

        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur doit être une chaîne non vide.")

        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")

        if self.annee <= 0:
            raise ValueError("L'année doit être positive.")

        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être un nombre.")

        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")

    # Convertir l'objet Film en chaîne JSON
    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # Vérifier si le film est sorti avant l'année 2000
    def est_classique(self):
        return self.annee < 2000

    # Reconstituer un objet Film depuis une chaîne JSON
    @classmethod
    def from_json(cls, texte_json):

        donnees = json.loads(texte_json)

        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit contenir un objet.")

        champs = {"titre", "realisateur", "annee", "note"}

        if set(donnees.keys()) != champs:
            raise ValueError("Les champs JSON ne correspondent pas à la classe Film.")

        return cls(**donnees)

    # Comparer deux films selon leur note croissante
    def __lt__(self, autre):

        if not isinstance(autre, Film):
            return NotImplemented

        return self.note < autre.note


# Transformer une liste de films en une seule chaîne JSON
def favoris_to_json(favoris):

    return json.dumps(
        [asdict(film) for film in favoris],
        ensure_ascii=False
    )


# Reconstituer une liste d'objets Film depuis le JSON
def favoris_from_json(texte_json):

    donnees = json.loads(texte_json)

    if not isinstance(donnees, list):
        raise ValueError("Le JSON doit contenir une liste de films.")

    return [Film(**film) for film in donnees]
