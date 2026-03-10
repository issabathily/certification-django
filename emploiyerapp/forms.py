from django import forms

from .models import Contrat, Departement, Employe


class DepartementForm(forms.ModelForm):
    responsable = forms.ModelChoiceField(
        queryset=Employe.objects.all(),
        required=False,
        empty_label="Aucun responsable",
    )

    class Meta:
        model = Departement
        fields = ["nom", "description", "responsable"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            widget.attrs["class"] = "input"
            if name == "description":
                widget.attrs.setdefault("rows", 3)

class EmployeForm(forms.ModelForm):
    departement = forms.ModelChoiceField(
        queryset=Departement.objects.all(),
        required=False,
        empty_label="Aucun département",
    )

    class Meta:
        model = Employe
        fields = [
            "matricule",
            "nom",
            "prenom",
            "email",
            "telephone",
            "date_embauche",
            "poste",
            "departement",
        ]
        widgets = {
            "date_embauche": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            # classe UI demandée (wrapper gère les bordures)
            widget.attrs["class"] = "input"
            if name == "telephone":
                widget.attrs.setdefault("placeholder", "+237 6 12 34 56 78")


class ContratForm(forms.ModelForm):
    class Meta:
        model = Contrat
        fields = ["employe", "type", "date_debut", "date_fin", "salaire"]
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}),
            "date_fin": forms.DateInput(attrs={"type": "date"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        date_debut = cleaned_data.get("date_debut")
        date_fin = cleaned_data.get("date_fin")
        if date_fin and date_debut and date_fin < date_debut:
            self.add_error("date_fin", "La date de fin doit être postérieure à la date de début.")
        return cleaned_data

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for _, field in self.fields.items():
            widget = field.widget
            widget.attrs["class"] = "input"

