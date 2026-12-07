from django.contrib import admin
from .models import Atendimento


@admin.register(Atendimento)
class AtendimentoAdmin(admin.ModelAdmin):
    list_display = (
        'familia',
        'data_atendimento',
        'tipo',
        'profissional_responsavel',
    )

    search_fields = (
        'familia__nome_responsavel',
        'tipo',
        'profissional_responsavel',
    )

    list_filter = ('tipo', 'data_atendimento')