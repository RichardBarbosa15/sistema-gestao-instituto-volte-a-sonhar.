from django import forms
from django.contrib import admin
from .models import MovimentacaoEstoque


class MovimentacaoEstoqueForm(forms.ModelForm):

    class Meta:
        model = MovimentacaoEstoque
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()

        produto = cleaned_data.get('produto')
        tipo = cleaned_data.get('tipo')
        quantidade = cleaned_data.get('quantidade')

        if produto and tipo == 'saida' and quantidade:
            if quantidade > produto.quantidade_estoque:
                self.add_error(
                    'quantidade',
                    'Estoque insuficiente! '
                    f'Quantidade disponível: {produto.quantidade_estoque}.'
                )

        return cleaned_data


@admin.register(MovimentacaoEstoque)
class MovimentacaoEstoqueAdmin(admin.ModelAdmin):
    form = MovimentacaoEstoqueForm

    list_display = (
        'produto',
        'tipo',
        'quantidade',
        'data_movimentacao',
        'responsavel',
    )

    search_fields = (
        'produto__nome',
        'responsavel',
    )

    list_filter = (
        'tipo',
        'data_movimentacao',
    )

    def has_delete_permission(self, request, obj=None):
        return False