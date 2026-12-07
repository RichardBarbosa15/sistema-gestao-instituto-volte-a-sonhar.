from django.db import models, transaction
from django.core.exceptions import ValidationError
from produtos.models import Produto


class MovimentacaoEstoque(models.Model):
    TIPO_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]

    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT,
        related_name="movimentacoes",
        verbose_name="Produto"
    )

    tipo = models.CharField(
        max_length=10,
        choices=TIPO_CHOICES,
        verbose_name="Tipo de movimentação"
    )

    quantidade = models.PositiveIntegerField(
        verbose_name="Quantidade"
    )

    data_movimentacao = models.DateField(
        auto_now_add=True,
        verbose_name="Data da movimentação"
    )

    responsavel = models.CharField(
        max_length=150,
        verbose_name="Responsável"
    )

    observacao = models.TextField(
        blank=True,
        verbose_name="Observação"
    )

    def save(self, *args, **kwargs):
        if self.pk:
            raise ValidationError(
                "Não é permitido editar uma movimentação já registrada."
            )

        if self.quantidade <= 0:
            raise ValidationError(
                "A quantidade deve ser maior que zero."
            )

        with transaction.atomic():
            produto = Produto.objects.select_for_update().get(
                pk=self.produto_id
            )

            if self.tipo == 'saida':
                if produto.quantidade_estoque < self.quantidade:
                    raise ValidationError(
                        "Estoque insuficiente para realizar esta saída."
                    )

                produto.quantidade_estoque -= self.quantidade

            elif self.tipo == 'entrada':
                produto.quantidade_estoque += self.quantidade

            else:
                raise ValidationError("Tipo de movimentação inválido.")

            produto.save(update_fields=['quantidade_estoque'])

            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.produto.nome}"

    class Meta:
        verbose_name = "Movimentação de estoque"
        verbose_name_plural = "Movimentações de estoque"
        ordering = ["-data_movimentacao"]