
"""TD 1 : Gestion des étudiants."""


class Etudiant:
    def __init__(self, matricule, nom, prenom, filiere, notes=None):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.notes = list(notes) if notes else []

    def ajouter_note(self, note):
        if not 0 <= note <= 20:
            raise ValueError("La note doit être comprise entre 0 et 20")
        self.notes.append(note)

    def calculer_moyenne(self):
        if not self.notes:
            return 0.0
        return sum(self.notes) / len(self.notes)

    def est_admis(self, seuil=10):
        return self.calculer_moyenne() >= seuil

    def afficher(self):
        print(f"Matricule : {self.matricule}")
        print(f"Nom       : {self.nom} {self.prenom}")
        print(f"Filière   : {self.filiere}")
        print(f"Notes     : {self.notes}")
        print(f"Moyenne   : {self.calculer_moyenne():.2f}")
        print(f"Résultat  : {'Admis' if self.est_admis() else 'Ajourné'}")

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.matricule})"


if __name__ == "__main__":
    e = Etudiant("L3-001", "Dupont", "Paul", "Informatique", [14, 16])
    e.ajouter_note(12)
    e.afficher()
