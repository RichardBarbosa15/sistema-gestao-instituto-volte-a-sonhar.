
from django.contrib import admin
from .models import Familia


@admin.register(Familia)
class FamiliaAdmin(admin.ModelAdmin):
    list_display = (
        'nome_responsavel',
        'telefone_contato',
        'bairro',
        'data_cadastro',
        'ativa',
    )

    search_fields = ('nome_responsavel', 'bairro')
    list_filter = ('ativa', 'data_cadastro')
