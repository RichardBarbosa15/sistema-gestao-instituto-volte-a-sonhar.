
# Testes automatizados

## Objetivo

Os testes automatizados verificam o funcionamento das principais regras e funcionalidades do sistema de gestão do Instituto Volte a Sonhar.

## Organização dos testes

Os testes estão distribuídos nos módulos:

- **Famílias:** cadastro, situação ativa, representação do objeto e ordenação.
- **Atendimentos:** cadastro, vínculo com famílias, representação e ordenação por data.
- **Doações:** cadastro, identificação do tipo, representação e ordenação.
- **Produtos:** cadastro, quantidade inicial, representação e ordenação.
- **Estoque:** entradas, saídas, validação de quantidade, prevenção de estoque insuficiente e histórico de movimentações.

## Execução

Para executar todos os testes, utilize o comando:

```powershell
python manage.py test
```

Para executar os testes de um módulo específico:

```powershell
python manage.py test familias
python manage.py test atendimentos
python manage.py test doacoes
python manage.py test produtos
python manage.py test estoque
```

## Resultado

A suíte completa possui 21 testes automatizados, todos executados com sucesso durante a validação do projeto.

## Importância

Os testes ajudam a identificar erros, verificar as regras de negócio e reduzir o risco de alterações comprometerem funcionalidades existentes.