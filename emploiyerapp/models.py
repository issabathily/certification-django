from django.core.validators import MinValueValidator, RegexValidator
from django.db import models


class Departement(models.Model):
    nom = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    responsable = models.ForeignKey(
        'Employe',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='departements_diriges',
    )

    class Meta:
        verbose_name = "Département"
        verbose_name_plural = "Départements"
        ordering = ['nom']

    def __str__(self) -> str:
        return self.nom


class Employe(models.Model):
    matricule = models.CharField(max_length=30, unique=True)
    nom = models.CharField(max_length=120)
    prenom = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    telephone = models.CharField(
        max_length=30,
        validators=[
            RegexValidator(
                regex=r'^\+?[0-9 ()-]{6,30}$',
                message="Téléphone invalide (ex: +237 6 12 34 56 78).",
            )
        ],
    )
    date_embauche = models.DateField("Date d'embauche")
    poste = models.CharField(max_length=120)
    departement = models.ForeignKey(
        Departement,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='employes',
    )

    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"
        ordering = ['nom', 'prenom']

    def __str__(self) -> str:
        return f"{self.nom} {self.prenom} ({self.matricule})"


class Contrat(models.Model):
    TYPE_CDI = 'CDI'
    TYPE_CDD = 'CDD'
    TYPE_PRESTATAIRE = 'PRESTATAIRE'
    TYPE_CHOICES = [
        (TYPE_CDI, 'CDI'),
        (TYPE_CDD, 'CDD'),
        (TYPE_PRESTATAIRE, 'Prestataire'),
    ]

    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='contrats')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)
    salaire = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = "Contrat"
        verbose_name_plural = "Contrats"
        ordering = ['-date_debut']

    def __str__(self) -> str:
        return f"{self.employe.matricule} - {self.type} ({self.date_debut})"


