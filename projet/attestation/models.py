from django.db import models

# ==============================
# 👩‍💼 Modèle Employé
# ==============================
class Employe(models.Model):
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    matricule = models.CharField(max_length=10, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    adresse = models.TextField()
    telephone = models.CharField(max_length=20, default='0000000000')
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100)
    cin = models.CharField(max_length=20)
    cin_date = models.DateField()
    cin_lieu = models.CharField(max_length=100)
    date_embauche = models.DateField()
    contrat_cdi = models.BooleanField(default=True)
    en_poste = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    # 👉 méthode utilitaire utilisée dans admin.py
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"


# ==============================
# 🧾 Historique des postes
# ==============================
class PosteHistorique(models.Model):
    employe = models.ForeignKey(Employe, related_name='postes', on_delete=models.CASCADE)
    intitule = models.CharField(max_length=100)
    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.intitule} ({self.employe.nom})"


# ==============================
# 🌴 Congé
# ==============================
class Conge(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField()
    motif = models.CharField(max_length=255)
    approuve = models.BooleanField(default=False)

    def __str__(self):
        return f"Congé {self.employe.nom} du {self.date_debut} au {self.date_fin}"


# ==============================
# 📄 Attestation de travail
# ==============================
class AttestationTravail(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    date_generation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attestation de travail - {self.employe.nom} {self.employe.prenom}"


# ==============================
# 📃 Certificat de travail
# ==============================
class CertificatTravail(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField()
    date_generation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Certificat de travail - {self.employe.nom} {self.employe.prenom}"
