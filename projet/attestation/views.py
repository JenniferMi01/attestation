from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import FileResponse
from reportlab.pdfgen import canvas
from io import BytesIO

from .models import Employe, PosteHistorique, Conge, AttestationTravail, CertificatTravail
from .serializers import (
    EmployeSerializer,
    PosteHistoriqueSerializer,
    CongeSerializer,
    AttestationTravailSerializer,
    CertificatTravailSerializer
)


# ============================================================
# 🧩 CRUD COMPLET POUR TOUS LES MODÈLES (API_VIEW)
# ============================================================

# ---------- EMPLOYE ----------
@api_view(['GET', 'POST'])
def employe_list(request):
    if request.method == 'GET':
        employes = Employe.objects.all()
        serializer = EmployeSerializer(employes, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = EmployeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def employe_detail(request, pk):
    try:
        employe = Employe.objects.get(pk=pk)
    except Employe.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = EmployeSerializer(employe)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = EmployeSerializer(employe, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        employe.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------- POSTE HISTORIQUE ----------
@api_view(['GET', 'POST'])
def poste_list(request):
    if request.method == 'GET':
        postes = PosteHistorique.objects.all()
        serializer = PosteHistoriqueSerializer(postes, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = PosteHistoriqueSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def poste_detail(request, pk):
    try:
        poste = PosteHistorique.objects.get(pk=pk)
    except PosteHistorique.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PosteHistoriqueSerializer(poste)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = PosteHistoriqueSerializer(poste, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        poste.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------- CONGÉ ----------
@api_view(['GET', 'POST'])
def conge_list(request):
    if request.method == 'GET':
        conges = Conge.objects.all()
        serializer = CongeSerializer(conges, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = CongeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def conge_detail(request, pk):
    try:
        conge = Conge.objects.get(pk=pk)
    except Conge.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CongeSerializer(conge)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = CongeSerializer(conge, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        conge.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ============================================================
# 📄 GÉNÉRATION AUTOMATIQUE DE PDF
# ============================================================

# --- ATTESTATION DE TRAVAIL ---
@api_view(['POST'])
def generate_attestation_travail(request):
    serializer = AttestationTravailSerializer(data=request.data)
    if serializer.is_valid():
        instance = serializer.save()
        employe = instance.employe

        buffer = BytesIO()
        p = canvas.Canvas(buffer)
        p.setFont("Helvetica-Bold", 14)
        p.drawString(200, 800, "ATTESTATION DE TRAVAIL")
        p.setFont("Helvetica", 12)
        p.drawString(100, 760, f"Nom : {employe.prenom} {employe.nom}")
        p.drawString(100, 740, f"Téléphone : {employe.telephone}")
        p.drawString(100, 720, f"Adresse : {employe.adresse}")
        p.drawString(100, 700, f"Date d'embauche : {employe.date_embauche}")
        p.drawString(100, 680, "Certifie que l'intéressé(e) travaille actuellement dans notre entreprise.")
        p.showPage()
        p.save()

        buffer.seek(0)
        return FileResponse(buffer, as_attachment=True, filename='attestation_travail.pdf')
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- CERTIFICAT DE TRAVAIL ---
@api_view(['POST'])
def generate_certificat_travail(request):
    serializer = CertificatTravailSerializer(data=request.data)
    if serializer.is_valid():
        instance = serializer.save()
        employe = instance.employe

        buffer = BytesIO()
        p = canvas.Canvas(buffer)
        p.setFont("Helvetica-Bold", 14)
        p.drawString(200, 800, "CERTIFICAT DE TRAVAIL")
        p.setFont("Helvetica", 12)
        p.drawString(100, 760, f"Nom : {employe.prenom} {employe.nom}")
        p.drawString(100, 740, f"Période : du {instance.date_debut} au {instance.date_fin}")
        p.drawString(100, 720, "Certifie que la personne susmentionnée a travaillé dans notre société.")
        p.showPage()
        p.save()

        buffer.seek(0)
        return FileResponse(buffer, as_attachment=True, filename='certificat_travail.pdf')
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- ATTESTATION DE CONGÉ ---
@api_view(['POST'])
def generate_attestation_conge(request):
    serializer = CongeSerializer(data=request.data)
    if serializer.is_valid():
        instance = serializer.save()
        employe = instance.employe

        buffer = BytesIO()
        p = canvas.Canvas(buffer)
        p.setFont("Helvetica-Bold", 14)
        p.drawString(200, 800, "ATTESTATION DE CONGÉ")
        p.setFont("Helvetica", 12)
        p.drawString(100, 760, f"Nom : {employe.prenom} {employe.nom}")
        p.drawString(100, 740, f"Période de congé : du {instance.date_debut} au {instance.date_fin}")
        p.drawString(100, 720, f"Motif : {instance.motif}")
        p.drawString(100, 700, "Certifie que ce congé a été approuvé par la direction.")
        p.showPage()
        p.save()

        buffer.seek(0)
        return FileResponse(buffer, as_attachment=True, filename='attestation_conge.pdf')
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
