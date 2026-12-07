from django.db import models


class Doacao(models.Model):
    TIPO_CHOICES = [
        ('alimento', 'Alimento'),
        ('roupa', 'Roupa'),
        ('material', 'Material'),
        ('outro', 'Outro'),
    ]

    nome_doador = models.CharField(
        max_length=150,
        verbose_name="Nome do doador"
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
        verbose_name="Tipo de doação"
    )

    descricao = models.TextField(
        verbose_name="Descrição da doação"
    )

    quantidade = models.PositiveIntegerField(
        verbose_name="Quantidade"
    )

    data_doacao = models.DateField(
        verbose_name="Data da doação"
    )

    def __str__(self):
        return f"{self.nome_doador} - {self.get_tipo_display()}"

    class Meta:
        verbose_name = "Doação"
        verbose_name_plural = "Doações"
        ordering = ["-data_doacao"]