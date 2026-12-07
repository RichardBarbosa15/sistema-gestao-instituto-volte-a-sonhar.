from django.urls import path
from . import views

urlpatterns = [
    path('', views.painel_relatorios, name='painel_relatorios'),
    path('exportar-pdf/', views.exportar_relatorio_pdf, name='exportar_relatorio_pdf'),
]