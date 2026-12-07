from django.contrib import admin
from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'categoria',
        'tamanho',
        'quantidade_estoque',
        'data_validade',
    )

    search_fields = ('nome', 'descricao')

    list_filter = ('categoria', 'data_validade')