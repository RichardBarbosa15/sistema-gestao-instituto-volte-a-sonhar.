
from django.db import models


class Familia(models.Model):
    nome_responsavel = models.CharField(
        max_length=150,
        verbose_name="Nome do responsável"
    )

    telefone_contato = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Telefone para contato"
    )

    bairro = models.CharField(
        max_length=100,
        verbose_name="Bairro"
    )

    data_cadastro = models.DateField(
        auto_now_add=True,
        verbose_name="Data do cadastro"
    )

    ativa = models.BooleanField(
        default=True,
        verbose_name="Cadastro ativo"
    )

    def __str__(self):
        return self.nome_responsavel

    class Meta:
        verbose_name = "Família"
        verbose_name_plural = "Famílias"
        ordering = ["nome_responsavel"]
