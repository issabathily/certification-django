from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ContratForm, DepartementForm, EmployeForm
from .models import Contrat, Departement, Employe


def employe_list(request):
    employes_qs = Employe.objects.select_related("departement").all().order_by("nom", "prenom")
    total_employes = employes_qs.count()
    total_contrats = Contrat.objects.count()
    total_departements = Departement.objects.count()

    paginator = Paginator(employes_qs, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "employes": page_obj.object_list,
        "page_obj": page_obj,
        "paginator": paginator,
        "is_paginated": paginator.num_pages > 1,
        "total_employes": total_employes,
        "total_contrats": total_contrats,
        "total_departements": total_departements,
    }
    return render(request, "emploiyerapp/employe_list.html", context)


def employe_create(request):
    if request.method == "POST":
        form = EmployeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("emploiyerapp:employe_list"))
    else:
        form = EmployeForm()
    return render(request, "emploiyerapp/employe_form.html", {"form": form, "titre": "Nouvel employé"})


def employe_update(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    if request.method == "POST":
        form = EmployeForm(request.POST, instance=employe)
        if form.is_valid():
            form.save()
            return redirect(reverse("emploiyerapp:employe_list"))
    else:
        form = EmployeForm(instance=employe)
    return render(
        request,
        "emploiyerapp/employe_form.html",
        {"form": form, "titre": f"Modifier {employe.nom} {employe.prenom}"},
    )


def employe_delete(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    if request.method == "POST":
        employe.delete()
        return redirect(reverse("emploiyerapp:employe_list"))
    return render(
        request,
        "emploiyerapp/employe_confirm_delete.html",
        {"employe": employe},
    )


def employe_detail(request, pk):
    employe = get_object_or_404(Employe.objects.select_related("departement"), pk=pk)
    contrats = Contrat.objects.filter(employe=employe).order_by("-date_debut")
    return render(
        request,
        "emploiyerapp/employe_detail.html",
        {"employe": employe, "contrats": contrats},
    )


def departement_create(request):
    if request.method == "POST":
        form = DepartementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("emploiyerapp:employe_list"))
    else:
        form = DepartementForm()
    return render(request, "emploiyerapp/departement_form.html", {"form": form, "titre": "Ajouter un département"})


def contrat_create(request):
    if request.method == "POST":
        form = ContratForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("emploiyerapp:employe_list"))
    else:
        form = ContratForm()
    return render(request, "emploiyerapp/contrat_form.html", {"form": form, "titre": "Ajouter un contrat"})

