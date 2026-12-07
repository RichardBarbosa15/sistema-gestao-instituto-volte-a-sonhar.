
# Funcionalidades do Sistema de Gestão – Instituto Volte a Sonhar

## 1. Objetivo

O sistema tem como objetivo apoiar a gestão das atividades administrativas e sociais do Instituto Volte a Sonhar, centralizando informações e facilitando o acompanhamento dos registros realizados pelos profissionais autorizados.

## 2. Usuários do sistema

O sistema considera dois perfis principais de acesso:

### 2.1 Administrador

Responsável pela administração geral do sistema, incluindo:
- Gerenciamento de usuários.
- Configuração de grupos e permissões.
- Acesso às funcionalidades administrativas.
- Gerenciamento dos registros conforme suas permissões.

### 2.2 Profissionais

Usuários autorizados a utilizar as funcionalidades necessárias às atividades do instituto, conforme as permissões atribuídas ao grupo Profissionais.

O perfil possui permissões limitadas e não tem acesso à administração de usuários e grupos.

## 3. Módulos do sistema

### 3.1 Módulo de Famílias

Responsável pelo cadastro e gerenciamento das famílias atendidas pelo instituto.

Principais informações:
- Nome do responsável.
- Telefone para contato.
- Bairro.
- Data do cadastro.
- Situação do cadastro (ativo ou inativo).

O módulo permite organizar os registros e identificar as famílias cadastradas.

### 3.2 Módulo de Atendimentos

Responsável pelo registro dos atendimentos realizados com as famílias.

Principais informações:
- Família relacionada.
- Data do atendimento.
- Tipo de atendimento.
- Descrição.
- Profissional responsável.

Cada atendimento é associado a uma família cadastrada, permitindo manter um histórico dos registros realizados.

### 3.3 Módulo de Doações

Responsável pelo registro das doações recebidas pelo instituto.

Principais informações:
- Nome do doador.
- Tipo de doação.
- Descrição.
- Quantidade.
- Data da doação.

Os tipos de doação disponíveis são:
- Alimento.
- Roupa.
- Material.
- Outro.

### 3.4 Módulo de Produtos

Responsável pelo cadastro e gerenciamento dos produtos que podem compor o estoque da instituição.

Principais informações:
- Nome do produto.
- Categoria.
- Descrição.
- Tamanho.
- Quantidade em estoque.
- Data de validade.

As categorias disponíveis são:
- Alimento.
- Roupa.
- Higiene.
- Material.
- Outro.

### 3.5 Módulo de Estoque

Responsável pelo controle das movimentações de entrada e saída dos produtos.

Principais informações:
- Produto relacionado.
- Tipo de movimentação.
- Quantidade.
- Data da movimentação.
- Responsável.
- Observação.

O sistema atualiza a quantidade disponível do produto conforme a movimentação registrada.

Regras importantes:
- A quantidade movimentada deve ser maior que zero.
- Não é permitida uma saída superior à quantidade disponível.
- As movimentações registradas não podem ser editadas pelo método de gravação do modelo.
- Os produtos relacionados às movimentações possuem proteção contra exclusão direta.

### 3.6 Módulo de Relatórios

Responsável pela apresentação de indicadores e informações gerais do sistema.

O painel apresenta:
- Quantidade de famílias cadastradas.
- Quantidade de atendimentos.
- Quantidade de doações.
- Quantidade de produtos.
- Total de itens em estoque.

Também disponibiliza:
- Listagem das movimentações recentes.
- Filtro por tipo de movimentação.
- Filtro por período.
- Exportação das movimentações filtradas em arquivo PDF.

## 4. Autenticação e permissões

O sistema utiliza os recursos de autenticação do Django para controlar o acesso às páginas protegidas.

As funcionalidades de relatórios e exportação de PDF exigem autenticação.

O grupo Profissionais possui permissões específicas para consultar e realizar operações autorizadas nos módulos, sem acesso à administração de usuários e grupos.

## 5. Relacionamento entre os módulos

Os módulos possuem relacionamentos que permitem organizar as informações:

- Uma família pode possuir vários atendimentos registrados.
- Cada atendimento está associado a uma família.
- Um produto pode possuir várias movimentações de estoque.
- Cada movimentação está associada a um produto.

As doações são registradas em módulo próprio. O registro de uma doação não gera automaticamente uma movimentação de entrada no estoque nesta versão do sistema.

## 6. Benefícios esperados

A utilização do sistema busca proporcionar:
- Maior organização das informações.
- Centralização dos registros administrativos.
- Facilidade na consulta dos dados.
- Melhor acompanhamento dos atendimentos.
- Controle das quantidades disponíveis em estoque.
- Apoio à elaboração de relatórios.
- Maior controle de acesso às informações.

## 7. Limites da versão atual

A versão atual foi desenvolvida como aplicação em ambiente local, utilizando SQLite.

A integração automática entre doações e entradas de estoque, a implantação em servidor remoto e a utilização de PostgreSQL ainda não fazem parte das funcionalidades configuradas nesta versão.

## 8. Considerações finais

Os módulos foram organizados para atender às necessidades de gestão do Instituto Volte a Sonhar, permitindo que as informações sejam registradas e consultadas de maneira estruturada.

A separação das funcionalidades facilita a manutenção e possibilita futuras melhorias no sistema.
