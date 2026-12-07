
from django.test import TestCase
from familias.models import Familia


class TestesFamilia(TestCase):

    def test_cadastrar_familia(self):
        familia = Familia.objects.create(
            nome_responsavel='Maria da Silva',
            telefone_contato='11999999999',
            bairro='Vila Mira'
        )

        self.assertEqual(Familia.objects.count(), 1)
        self.assertEqual(familia.nome_responsavel, 'Maria da Silva')

    def test_familia_e_ativa_por_padrao(self):
        familia = Familia.objects.create(
            nome_responsavel='João Santos',
            bairro='Jabaquara'
        )

        self.assertTrue(familia.ativa)

    def test_representacao_da_familia(self):
        familia = Familia.objects.create(
            nome_responsavel='Ana Oliveira',
            bairro='Vila Mira'
        )

        self.assertEqual(str(familia), 'Ana Oliveira')

    def test_listagem_em_ordem_alfabetica(self):
        Familia.objects.create(
            nome_responsavel='Maria',
            bairro='Vila Mira'
        )
        Familia.objects.create(
            nome_responsavel='Ana',
            bairro='Jabaquara'
        )

        familias = Familia.objects.all()

        self.assertEqual(
            list(familias.values_list('nome_responsavel', flat=True)),
            ['Ana', 'Maria']
        )
