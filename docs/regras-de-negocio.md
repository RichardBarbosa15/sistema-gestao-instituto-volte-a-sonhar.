
# Regras de Negócio e Segurança
## Sistema de Gestão – Instituto Volte a Sonhar

## 1. Objetivo

Este documento apresenta as principais regras de negócio e medidas de segurança implementadas no sistema, estabelecendo condições para o registro, consulta e gerenciamento das informações.

## 2. Regras do módulo de Famílias

- Cada família possui um cadastro com nome do responsável e bairro.
- O telefone de contato é opcional.
- A data de cadastro é preenchida automaticamente pelo sistema.
- O cadastro é considerado ativo por padrão.
- O sistema permite identificar cadastros ativos e inativos.

## 3. Regras do módulo de Atendimentos

- Todo atendimento deve estar associado a uma família cadastrada.
- A data do atendimento deve ser informada.
- O tipo, a descrição e o profissional responsável são informações necessárias.
- Os atendimentos são organizados por data, apresentando os mais recentes primeiro.

## 4. Regras do módulo de Doações

- Toda doação deve possuir nome do doador, tipo, descrição, quantidade e data.
- O tipo deve corresponder a uma das opções cadastradas no sistema: alimento, roupa, material ou outro.
- A quantidade é registrada como número inteiro não negativo pelo campo do modelo.
- As doações são organizadas por data, apresentando as mais recentes primeiro.
- O registro de uma doação não atualiza automaticamente o estoque nesta versão.

## 5. Regras do módulo de Produtos

- Todo produto deve possuir nome e categoria.
- A categoria deve corresponder às opções disponíveis no sistema.
- A descrição, o tamanho e a data de validade são opcionais.
- A quantidade inicial em estoque é zero por padrão.
- Os produtos são organizados em ordem alfabética.

## 6. Regras do módulo de Estoque

- Toda movimentação deve estar associada a um produto cadastrado.
- O tipo de movimentação deve ser entrada ou saída.
- A quantidade movimentada deve ser maior que zero.
- Uma entrada aumenta a quantidade disponível do produto.
- Uma saída diminui a quantidade disponível do produto.
- O sistema impede saídas superiores ao estoque disponível.
- A data da movimentação é preenchida automaticamente.
- O responsável pela movimentação deve ser informado.
- O modelo impede a edição de movimentações já registradas por meio do método save().
- O relacionamento com produtos utiliza proteção contra exclusão direta quando existem movimentações relacionadas.

## 7. Regras de autenticação e autorização

- O acesso às páginas protegidas exige autenticação.
- O sistema utiliza os mecanismos de autenticação do Django.
- As senhas são gerenciadas pelo sistema de autenticação do framework.
- O grupo Profissionais possui permissões específicas para executar operações autorizadas.
- Os profissionais não possuem permissão para administrar usuários e grupos.
- As permissões administrativas são reservadas aos usuários autorizados.

## 8. Segurança da aplicação

O sistema utiliza recursos do Django para contribuir com a proteção das informações.

Entre os mecanismos utilizados estão:

- Proteção CSRF nos formulários que realizam operações por POST.
- Autenticação de usuários.
- Controle de permissões por grupos.
- Restrição de acesso às páginas protegidas.
- Uso do ORM para interação com o banco de dados.
- Validação das regras de movimentação de estoque.

## 9. Limitações e pontos de atenção

Algumas medidas adicionais poderão ser implementadas em futuras versões:

- Registro de auditoria das operações realizadas pelos usuários.
- Política de backup automatizado.
- Melhorias nas validações de dados.
- Reforço das regras de integridade das movimentações de estoque.
- Implantação em ambiente de hospedagem com banco de dados PostgreSQL.
- Testes específicos de autorização para todos os módulos.

## 10. Considerações finais

As regras descritas neste documento ajudam a manter a consistência dos registros e a organizar as operações do sistema.

O controle de acesso e as validações de negócio contribuem para uma utilização mais segura e confiável da aplicação.
