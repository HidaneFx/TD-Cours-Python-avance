
"""TD 2 : Gestion bancaire (encapsulation du solde)."""


class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif")
        self.titulaire = titulaire
        self.__solde = solde_initial

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant du dépôt doit être positif")
        self.__solde += montant

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant du retrait doit être positif")
        if montant > self.__solde:
            raise ValueError("Retrait supérieur au solde disponible")
        self.__solde -= montant

    def consulter_solde(self):
        return self.__solde

    def __str__(self):
        return f"Compte de {self.titulaire} : {self.__solde} FCFA"


if __name__ == "__main__":
    compte = CompteBancaire("Jean", 100000)
    compte.deposer(50000)
    compte.retirer(30000)
    print(compte)
    try:
        compte.retirer(1_000_000)
    except ValueError as erreur:
        print("Erreur :", erreur)
