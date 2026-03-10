from django.contrib import admin

from .models import Contrat, Departement, Employe


@admin.register(Departement)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ('nom', 'responsable')
    search_fields = ('nom',)


@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'nom', 'prenom', 'email', 'telephone', 'departement', 'poste', 'date_embauche')
    search_fields = ('matricule', 'nom', 'prenom', 'email')
    list_filter = ('departement',)


@admin.register(Contrat)
class ContratAdmin(admin.ModelAdmin):
    list_display = ('employe', 'type', 'date_debut', 'date_fin', 'salaire')
    list_filter = ('type',)
