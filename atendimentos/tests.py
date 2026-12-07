
from django.test import TestCase
from familias.models import Familia
from atendimentos.models import Atendimento


class TestesAtendimento(TestCase):

    def setUp(self):
        self.familia = Familia.objects.create(
            nome_responsavel='Maria da Silva',
            telefone_contato='11999999999',
            bairro='Vila Mira'
        )

    def test_cadastrar_atendimento(self):
        atendimento = Atendimento.objects.create(
            familia=self.familia,
            data_atendimento='2026-12-05',
            tipo='Acompanhamento social',
            descricao='Atendimento de acompanhamento familiar.',
            profissional_responsavel='Profissional de teste'
        )

        self.assertEqual(Atendimento.objects.count(), 1)
        self.assertEqual(atendimento.familia, self.familia)

    def test_atendimento_pertence_a_familia(self):
        atendimento = Atendimento.objects.create(
            familia=self.familia,
            data_atendimento='2026-12-05',
            tipo='Orientação',
            descricao='Orientação familiar.',
            profissional_responsavel='Profissional de teste'
        )

        self.assertEqual(
            atendimento.familia.nome_responsavel,
            'Maria da Silva'
        )

    def test_representacao_do_atendimento(self):
        atendimento = Atendimento.objects.create(
            familia=self.familia,
            data_atendimento='2026-12-05',
            tipo='Acompanhamento',
            descricao='Registro de teste.',
            profissional_responsavel='Profissional de teste'
        )

        self.assertEqual(
            str(atendimento),
            'Maria da Silva - 2026-12-05'
        )

    
    def test_listagem_por_data_mais_recente(self):
        Atendimento.objects.create(
            familia=self.familia,
            data_atendimento='2026-12-01',
            tipo='Orientação',
            descricao='Primeiro atendimento.',
            profissional_responsavel='Profissional de teste'
        )

        Atendimento.objects.create(
            familia=self.familia,
            data_atendimento='2026-12-05',
            tipo='Acompanhamento',
            descricao='Segundo atendimento.',
            profissional_responsavel='Profissional de teste'
        )

        atendimentos = Atendimento.objects.all()

        self.assertEqual(
            atendimentos.first().data_atendimento.isoformat(),
            '2026-12-05'
        )

