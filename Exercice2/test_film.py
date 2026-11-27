
import unittest

from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):

    # Vérifier la création d'un film valide
    def test_creation_film(self):

        film = Film("La mémoire du temps", "Salma Idrissi", 1998, 8.4)

        self.assertEqual(film.titre, "La mémoire du temps")
        self.assertEqual(film.note, 8.4)

    # Vérifier la détection d'un film classique
    def test_est_classique(self):

        ancien_film = Film("Les chemins anciens", "Amine Rami", 1985, 7.9)
        film_recent = Film("Horizons nouveaux", "Lina Amrani", 2023, 8.7)

        self.assertTrue(ancien_film.est_classique())
        self.assertFalse(film_recent.est_classique())

    # Vérifier la conversion JSON
    def test_to_json(self):

        film = Film("La mémoire du temps", "Salma Idrissi", 1998, 8.4)

        texte = film.to_json()

        self.assertIn('"titre": "La mémoire du temps"', texte)

    # Vérifier le chargement depuis JSON
    def test_from_json(self):

        texte = '{"titre": "Au-delà des montagnes", "realisateur": "Yassine Karim", "annee": 2017, "note": 9.1}'

        film = Film.from_json(texte)

        self.assertEqual(film.titre, "Au-delà des montagnes")
        self.assertEqual(film.annee, 2017)

    # Vérifier le classement selon les notes
    def test_comparaison(self):

        film1 = Film("Film A", "Réalisateur A", 2015, 7.2)
        film2 = Film("Film B", "Réalisateur B", 2020, 9.0)

        self.assertLess(film1, film2)

    # Vérifier l'immuabilité
    def test_immutabilite(self):

        film = Film("Le dernier voyage", "Nadia Karim", 2005, 8.0)

        with self.assertRaises(AttributeError):
            film.note = 9.5

    # Vérifier le refus d'une note supérieure à 10
    def test_note_superieure_a_10(self):

        with self.assertRaises(ValueError):
            Film("Film invalide", "Amine Rami", 2020, 11.5)

    # Vérifier le refus d'une note négative
    def test_note_negative(self):

        with self.assertRaises(ValueError):
            Film("Film invalide", "Amine Rami", 2020, -1.0)

    # Vérifier le refus d'un titre vide
    def test_titre_vide(self):

        with self.assertRaises(ValueError):
            Film("", "Salma Idrissi", 2021, 7.5)

    # Vérifier le refus d'une valeur nulle pour le réalisateur
    def test_realisateur_none(self):

        with self.assertRaises(ValueError):
            Film("Film test", None, 2021, 7.5)

    # Vérifier le refus d'un type incorrect pour l'année
    def test_annee_invalide(self):

        with self.assertRaises(TypeError):
            Film("Film test", "Yassine Karim", "2021", 7.5)

    # Vérifier le refus d'une note de type texte
    def test_note_type_invalide(self):

        with self.assertRaises(TypeError):
            Film("Film test", "Yassine Karim", 2021, "8.5")

    # Vérifier la sérialisation et le chargement des favoris
    def test_favoris_json(self):

        favoris = [
            Film("La mémoire du temps", "Salma Idrissi", 1998, 8.4),
            Film("Horizons nouveaux", "Lina Amrani", 2023, 8.7)
        ]

        texte = favoris_to_json(favoris)
        favoris_restaures = favoris_from_json(texte)

        self.assertEqual(len(favoris_restaures), 2)
        self.assertEqual(favoris_restaures[0].titre, "La mémoire du temps")


# Lancer tous les tests
if __name__ == "__main__":
    unittest.main()
