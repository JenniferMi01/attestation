from rest_framework import serializers
from .models import Employe, PosteHistorique, Conge, AttestationTravail, CertificatTravail

# ---------- Employé ----------
class EmployeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employe
        fields = '__all__'


# ---------- Poste Historique ----------
class PosteHistoriqueSerializer(serializers.ModelSerializer):
    employe_nom = serializers.CharField(source='employe.nom', read_only=True)
    employe_prenom = serializers.CharField(source='employe.prenom', read_only=True)

    class Meta:
        model = PosteHistorique
        fields = '__all__'


# ---------- Congé ----------
class CongeSerializer(serializers.ModelSerializer):
    employe_nom = serializers.CharField(source='employe.nom', read_only=True)
    employe_prenom = serializers.CharField(source='employe.prenom', read_only=True)

    class Meta:
        model = Conge
        fields = '__all__'


# ---------- Attestation de Travail ----------
class AttestationTravailSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttestationTravail
        fields = '__all__'


# ---------- Certificat de Travail ----------
class CertificatTravailSerializer(serializers.ModelSerializer):
    class Meta:
        model = CertificatTravail
        fields = '__all__'
