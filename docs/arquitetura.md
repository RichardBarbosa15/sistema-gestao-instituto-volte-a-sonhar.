
# Arquitetura do Sistema de Gestão – Instituto Volte a Sonhar

## 1. Visão geral

O Sistema de Gestão do Instituto Volte a Sonhar é uma aplicação web desenvolvida para auxiliar na organização das atividades administrativas e sociais da instituição.

O sistema centraliza informações sobre famílias atendidas, atendimentos realizados, doações recebidas, produtos cadastrados e movimentações de estoque.

Seu objetivo é facilitar o acesso às informações, melhorar o controle dos registros e apoiar a tomada de decisões pelos profissionais autorizados.

## 2. Tecnologias utilizadas

As principais tecnologias utilizadas no desenvolvimento são:

- **Python:** linguagem de programação principal.
- **Django:** framework utilizado no desenvolvimento da aplicação web.
- **SQLite:** banco de dados utilizado no ambiente local de desenvolvimento.
- **Django ORM:** ferramenta de comunicação entre a aplicação e o banco de dados.
- **HTML e CSS:** utilizados na construção das páginas e na apresentação das informações.
- **ReportLab:** biblioteca utilizada para gerar relatórios em PDF.
- **Git e GitHub:** ferramentas previstas para versionamento e armazenamento remoto do código-fonte.

## 3. Arquitetura da aplicação

O sistema utiliza uma arquitetura monolítica em camadas, organizada em módulos por responsabilidade.

A aplicação é desenvolvida em um único projeto Django, mas possui separação lógica entre apresentação, regras de negócio e persistência de dados.

### 3.1 Camada de apresentação

Responsável pela interação com os usuários.

Inclui:
- Páginas de autenticação.
- Painel de relatórios.
- Interface administrativa do Django.
- Formulários e exibição das informações.

### 3.2 Camada de regras de negócio

Responsável pelo processamento das operações e aplicação das regras do sistema.

Inclui:
- Cadastro e gerenciamento de famílias.
- Registro de atendimentos.
- Controle de doações.
- Gerenciamento de produtos.
- Regras de entrada e saída de estoque.
- Controle de autenticação e permissões.
- Geração de relatórios.

### 3.3 Camada de persistência de dados

Responsável pelo armazenamento e recuperação das informações.

Utiliza os modelos do Django ORM para acessar o banco de dados SQLite no ambiente local.

Os principais dados armazenados são:
- Famílias.
- Atendimentos.
- Doações.
- Produtos.
- Movimentações de estoque.
- Usuários e permissões.

## 4. Organização dos módulos

O projeto está dividido nos seguintes aplicativos Django:

| Módulo | Responsabilidade |
|---|---|
| familias | Cadastro e gerenciamento de famílias |
| atendimentos | Registro dos atendimentos realizados |
| doacoes | Registro das doações recebidas |
| produtos | Cadastro e gerenciamento de produtos |
| estoque | Controle de entradas e saídas de produtos |
| relatorios | Painel de indicadores e exportação de relatórios em PDF |

## 5. Fluxo de funcionamento

O usuário acessa o sistema por meio da autenticação.

Após entrar, os profissionais autorizados podem acessar as funcionalidades de acordo com suas permissões.

As operações realizadas são processadas pela aplicação Django, que utiliza o ORM para consultar ou atualizar os registros armazenados no banco de dados.

No módulo de estoque, as movimentações de entrada e saída atualizam a quantidade disponível dos produtos, respeitando a regra de impedir saídas superiores ao estoque existente.

O módulo de relatórios reúne informações dos registros e permite gerar documentos em PDF.

## 6. Segurança e controle de acesso

O sistema utiliza os recursos de autenticação e autorização do Django.

Foram configurados:
- Tela de login.
- Verificação de credenciais.
- Restrição de acesso às páginas protegidas.
- Grupo de permissões denominado Profissionais.
- Separação entre usuários administrativos e profissionais com acesso limitado.

As permissões são utilizadas para restringir operações conforme o perfil de cada usuário.

## 7. Testes e qualidade

Foram desenvolvidos testes automatizados utilizando o framework de testes do Django.

Os testes verificam funcionalidades como:
- Cadastro e representação de famílias.
- Registro e ordenação de atendimentos.
- Cadastro e classificação de doações.
- Cadastro e ordenação de produtos.
- Entrada e saída de estoque.
- Prevenção de movimentações com quantidade inválida.
- Bloqueio de saídas superiores ao estoque disponível.

Até esta etapa, foram executados 21 testes automatizados com sucesso.

Também foi executado o comando `python manage.py check`, sem identificação de problemas na configuração do projeto.

## 8. Considerações finais

A arquitetura adotada permite organizar o sistema por módulos, facilitando a manutenção, a evolução das funcionalidades e a realização de testes.

A utilização do Django e de seu ORM contribui para a organização do código e para o desenvolvimento de uma aplicação voltada às necessidades administrativas e sociais do Instituto Volte a Sonhar.
