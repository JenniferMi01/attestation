from django.contrib import admin                                           # Import du module admin
from .models import Employe, PosteHistorique, Conge                         # Import des modèles locaux


@admin.register(Employe)                                                    # Enregistre le modèle Employe dans l'admin
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'nom_complet', 'poste_actuel', 'en_poste') # Colonnes dans la liste
    search_fields = ('matricule', 'nom', 'prenom', 'cin')                   # Champs pour la recherche

    def nom_complet(self, obj):                                            # Méthode : affiche nom + prénom
        return obj.nom_complet()                                           # Appelle la méthode du modèle
    nom_complet.short_description = "Nom complet"                          # Titre de colonne

    def poste_actuel(self, obj):                                           # Méthode : poste en cours
        poste = obj.postes.filter(date_fin__isnull=True).first()           # Filtre poste sans date_fin
        return poste.intitule if poste else "-"                            # Retourne intitulé ou "-"
    poste_actuel.short_description = "Poste actuel"                       # Titre de colonne


@admin.register(PosteHistorique)                                           # Enregistre PosteHistorique
class PosteHistoriqueAdmin(admin.ModelAdmin):
    list_display = ('employe', 'intitule', 'date_debut', 'date_fin')       # Colonnes affichées
    list_filter = ('date_debut',)                                          # Filtre par date de début
    search_fields = ('employe__nom', 'employe__prenom', 'intitule')        # Recherche via relation


@admin.register(Conge)                                                     # Enregistre le modèle Conge
class CongeAdmin(admin.ModelAdmin):
    list_display = ('employe', 'date_debut', 'date_fin', 'motif', 'approuve')  # Colonnes dans la liste
    list_filter = ('approuve', 'date_debut')                               # Filtres : statut + date
    search_fields = ('employe__nom', 'employe__prenom', 'motif')           # Recherche employé + motif