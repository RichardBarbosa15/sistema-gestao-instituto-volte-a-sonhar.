from io import BytesIO
from datetime import date
from xml.sax.saxutils import escape
import os

from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Sum

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    LongTable,
)

from familias.models import Familia
from atendimentos.models import Atendimento
from doacoes.models import Doacao
from produtos.models import Produto
from estoque.models import MovimentacaoEstoque
from django.contrib.auth.decorators import login_required


def obter_movimentacoes_filtradas(request):
    movimentacoes = MovimentacaoEstoque.objects.select_related(
        'produto'
    ).all()

    tipo = request.GET.get('tipo', '')
    if tipo in dict(MovimentacaoEstoque.TIPO_CHOICES):
        movimentacoes = movimentacoes.filter(tipo=tipo)
    else:
        tipo = ''

    data_inicio = request.GET.get('data_inicio', '')
    if data_inicio:
        try:
            data_inicio_validada = date.fromisoformat(data_inicio)
            movimentacoes = movimentacoes.filter(
                data_movimentacao__gte=data_inicio_validada
            )
        except ValueError:
            data_inicio = ''

    data_fim = request.GET.get('data_fim', '')
    if data_fim:
        try:
            data_fim_validada = date.fromisoformat(data_fim)
            movimentacoes = movimentacoes.filter(
                data_movimentacao__lte=data_fim_validada
            )
        except ValueError:
            data_fim = ''

    return movimentacoes, tipo, data_inicio, data_fim


@login_required
def painel_relatorios(request):
    contexto = {
        'total_familias': Familia.objects.count(),
        'total_atendimentos': Atendimento.objects.count(),
        'total_doacoes': Doacao.objects.count(),
        'total_produtos': Produto.objects.count(),
        'total_itens_estoque': (
            Produto.objects.aggregate(
                total=Sum('quantidade_estoque')
            )['total'] or 0
        ),
    }

    movimentacoes, tipo, data_inicio, data_fim = (
        obter_movimentacoes_filtradas(request)
    )

    contexto['movimentacoes'] = movimentacoes.order_by(
        '-data_movimentacao'
    )[:10]
    contexto['tipos'] = MovimentacaoEstoque.TIPO_CHOICES
    contexto['tipo_selecionado'] = tipo
    contexto['data_inicio'] = data_inicio
    contexto['data_fim'] = data_fim

    return render(request, 'relatorios/painel.html', contexto)


@login_required
def exportar_relatorio_pdf(request):
    movimentacoes, tipo, data_inicio, data_fim = (
        obter_movimentacoes_filtradas(request)
    )

    buffer = BytesIO()

    documento = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    pasta_fontes = os.path.join(
        os.path.dirname(__import__('reportlab').__file__),
        'fonts'
    )

    pdfmetrics.registerFont(
        TTFont('Vera', os.path.join(pasta_fontes, 'Vera.ttf'))
    )
    pdfmetrics.registerFont(
        TTFont('Vera-Bold', os.path.join(pasta_fontes, 'VeraBd.ttf'))
    )

    estilos = getSampleStyleSheet()

    titulo = ParagraphStyle(
        'TituloPersonalizado',
        parent=estilos['Title'],
        fontName='Vera-Bold',
        fontSize=18,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#24543B'),
        spaceAfter=12,
    )

    texto = ParagraphStyle(
        'TextoPersonalizado',
        parent=estilos['Normal'],
        fontName='Vera',
        fontSize=9,
    )

    elementos = [
        Paragraph('Instituto Volte a Sonhar', titulo),
        Paragraph('Relatório de movimentações de estoque', texto),
        Spacer(1, 12),
    ]

    filtros = []
    if tipo:
        tipo_legivel = dict(MovimentacaoEstoque.TIPO_CHOICES)[tipo]
        filtros.append(f'Tipo: {tipo_legivel}')
    if data_inicio:
        filtros.append(
            f'Data inicial: {data_inicio[8:10]}/'
            f'{data_inicio[5:7]}/{data_inicio[:4]}'
        )
    if data_fim:
        filtros.append(
            f'Data final: {data_fim[8:10]}/'
            f'{data_fim[5:7]}/{data_fim[:4]}'
        )

    descricao_filtros = ' | '.join(filtros) if filtros else 'Sem filtros aplicados'
    elementos.append(
        Paragraph(f'Filtros: {escape(descricao_filtros)}', texto)
    )
    elementos.append(Spacer(1, 14))

    dados = [[
        'Data',
        'Produto',
        'Movimentação',
        'Quantidade',
        'Responsável',
        'Observação',
    ]]

    for movimentacao in movimentacoes.order_by('-data_movimentacao'):
        dados.append([
            movimentacao.data_movimentacao.strftime('%d/%m/%Y'),
            Paragraph(escape(movimentacao.produto.nome), texto),
            movimentacao.get_tipo_display(),
            str(movimentacao.quantidade),
            Paragraph(escape(movimentacao.responsavel), texto),
            Paragraph(escape(movimentacao.observacao or '-'), texto),
        ])

    if len(dados) == 1:
        dados.append(['Nenhuma movimentação encontrada.', '', '', '', '', ''])

    tabela = LongTable(
        dados,
        repeatRows=1,
        colWidths=[2.2 * cm, 4.5 * cm, 3.2 * cm, 2.2 * cm, 4.0 * cm, 7.0 * cm],
    )

    tabela.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#24543B')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Vera-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Vera'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))

    elementos.append(tabela)
    documento.build(elementos)

    pdf = buffer.getvalue()
    buffer.close()

    resposta = HttpResponse(pdf, content_type='application/pdf')
    resposta['Content-Disposition'] = (
        'attachment; filename="relatorio_movimentacoes.pdf"'
    )

    return resposta