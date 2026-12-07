
"""TD 4 : Application de gestion universitaire.

Relations mises en oeuvre :
- Association  : Cours -> Enseignant
- Agrégation   : Departement contient des Enseignants (qui existent seuls)
- Composition  : Universite crée et possède ses Departements
- Association  : Cours <-> Etudiants inscrits
"""


class Etudiant:
    def __init__(self, matricule, nom):
        self.matricule = matricule
        self.nom = nom
        self.notes = {}  # {titre du cours: note}

    def moyenne(self):
        return sum(self.notes.values()) / len(self.notes) if self.notes else 0.0

    def __str__(self):
        return f"{self.nom} ({self.matricule})"


class Enseignant:
    def __init__(self, nom, specialite):
        self.nom = nom
        self.specialite = specialite

    def __str__(self):
        return f"{self.nom} - {self.specialite}"


class Cours:
    def __init__(self, titre, enseignant):
        self.titre = titre
        self.enseignant = enseignant  # association
        self.etudiants = []

    def inscrire(self, etudiant):
        if etudiant not in self.etudiants:
            self.etudiants.append(etudiant)

    def noter(self, etudiant, note):
        if etudiant not in self.etudiants:
            raise ValueError(f"{etudiant.nom} n'est pas inscrit à {self.titre}")
        if not 0 <= note <= 20:
            raise ValueError("La note doit être comprise entre 0 et 20")
        etudiant.notes[self.titre] = note

    def __str__(self):
        return f"{self.titre} (par {self.enseignant.nom}, {len(self.etudiants)} inscrits)"


class Departement:
    def __init__(self, nom):
        self.nom = nom
        self.enseignants = []  # agrégation
        self.cours = []

    def ajouter_enseignant(self, enseignant):
        self.enseignants.append(enseignant)

    def ajouter_cours(self, cours):
        self.cours.append(cours)


class Universite:
    def __init__(self, nom):
        self.nom = nom
        self.departements = []  # composition : créés par l'université

    def creer_departement(self, nom):
        departement = Departement(nom)
        self.departements.append(departement)
        return departement

    def afficher(self):
        print(f"=== {self.nom} ===")
        for dep in self.departements:
            print(f"Département {dep.nom}")
            for ens in dep.enseignants:
                print(f"  Enseignant : {ens}")
            for c in dep.cours:
                print(f"  Cours : {c}")


if __name__ == "__main__":
    uac = Universite("Université d'Abomey-Calavi")
    info = uac.creer_departement("Informatique")

    prof = Enseignant("M. Dupont", "Python")
    info.ajouter_enseignant(prof)

    python = Cours("Python avancé", prof)
    info.ajouter_cours(python)

    paul = Etudiant("L3-001", "Paul")
    marie = Etudiant("L3-002", "Marie")
    python.inscrire(paul)
    python.inscrire(marie)
    python.noter(paul, 15)
    python.noter(marie, 17)

    uac.afficher()
    print("Moyenne de Paul :", paul.moyenne())
