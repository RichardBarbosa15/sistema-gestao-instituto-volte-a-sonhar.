from django.db import models


class Produto(models.Model):
    CATEGORIA_CHOICES = [
        ('alimento', 'Alimento'),
        ('roupa', 'Roupa'),
        ('higiene', 'Higiene'),
        ('material', 'Material'),
        ('outro', 'Outro'),
    ]

    nome = models.CharField(
        max_length=150,
        verbose_name="Nome do produto"
    )

    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        verbose_name="Categoria"
    )

    descricao = models.TextField(
        blank=True,
        verbose_name="Descrição"
    )

    tamanho = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Tamanho"
    )

    quantidade_estoque = models.PositiveIntegerField(
        default=0,
        verbose_name="Quantidade em estoque"
    )

    data_validade = models.DateField(
        null=True,
        blank=True,
        verbose_name="Data de validade"
    )

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]