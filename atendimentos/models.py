from django.db import models
from familias.models import Familia


class Atendimento(models.Model):
    familia = models.ForeignKey(
        Familia,
        on_delete=models.CASCADE,
        related_name="atendimentos",
        verbose_name="Família"
    )

    data_atendimento = models.DateField(
        verbose_name="Data do atendimento"
    )

    tipo = models.CharField(
        max_length=100,
        verbose_name="Tipo de atendimento"
    )

    descricao = models.TextField(
        verbose_name="Descrição"
    )

    profissional_responsavel = models.CharField(
        max_length=150,
        verbose_name="Profissional responsável"
    )

    def __str__(self):
        return f"{self.familia} - {self.data_atendimento}"

    class Meta:
        verbose_name = "Atendimento"
        verbose_name_plural = "Atendimentos"
        ordering = ["-data_atendimento"]