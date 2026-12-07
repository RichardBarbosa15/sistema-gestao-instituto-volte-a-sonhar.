from django.contrib import admin
from .models import Doacao


@admin.register(Doacao)
class DoacaoAdmin(admin.ModelAdmin):
    list_display = (
        'nome_doador',
        'tipo',
        'quantidade',
        'data_doacao',
    )

    search_fields = ('nome_doador', 'descricao')

    list_filter = ('tipo', 'data_doacao')