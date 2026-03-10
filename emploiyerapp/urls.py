from django.urls import path

from . import views

app_name = "emploiyerapp"

urlpatterns = [
    path("", views.employe_list, name="employe_list"),
    path("employes/<int:pk>/", views.employe_detail, name="employe_detail"),
    path("employes/nouveau/", views.employe_create, name="employe_create"),
    path("employes/<int:pk>/modifier/", views.employe_update, name="employe_update"),
    path("employes/<int:pk>/supprimer/", views.employe_delete, name="employe_delete"),
    path("departements/nouveau/", views.departement_create, name="departement_create"),
    path("contrats/nouveau/", views.contrat_create, name="contrat_create"),
]

