from django.urls import path
from . import views

urlpatterns = [
    # --- Employés ---
    path('employes/', views.employe_list),
    path('employes/<int:pk>/', views.employe_detail),

    # --- Postes ---
    path('postes/', views.poste_list),
    path('postes/<int:pk>/', views.poste_detail),

    # --- Congés ---
    path('conges/', views.conge_list),
    path('conges/<int:pk>/', views.conge_detail),

    # --- PDF Automatiques ---
    path('attestation-travail/', views.generate_attestation_travail),
    path('certificat-travail/', views.generate_certificat_travail),
    path('attestation-conge/', views.generate_attestation_conge),
]