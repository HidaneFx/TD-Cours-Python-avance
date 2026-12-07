
"""TD 3 : Héritage et polymorphisme."""

from abc import ABC, abstractmethod


class Employe(ABC):
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    @abstractmethod
    def calculer_salaire(self):
        """Chaque type d'employé calcule son salaire à sa façon."""

    def __str__(self):
        return f"{self.nom} : {self.calculer_salaire():.0f} FCFA"


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, projets_livres=0):
        super().__init__(nom, salaire_base)
        self.projets_livres = projets_livres

    def calculer_salaire(self):
        # Prime de 50 000 FCFA par projet livré
        return self.salaire_base + 50000 * self.projets_livres


class DataAnalyst(Employe):
    def __init__(self, nom, salaire_base, rapports_produits=0):
        super().__init__(nom, salaire_base)
        self.rapports_produits = rapports_produits

    def calculer_salaire(self):
        # Prime de 20 000 FCFA par rapport produit
        return self.salaire_base + 20000 * self.rapports_produits


if __name__ == "__main__":
    equipe = [
        Developpeur("Paul", 400000, projets_livres=2),
        DataAnalyst("Marie", 350000, rapports_produits=5),
    ]
    for employe in equipe:  # polymorphisme
        print(employe)
