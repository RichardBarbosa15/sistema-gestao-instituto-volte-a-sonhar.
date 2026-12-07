
# Sistema de Gestão – Instituto Volte a Sonhar

## Sobre o projeto

O Sistema de Gestão do Instituto Volte a Sonhar é uma aplicação web desenvolvida como projeto acadêmico do curso de Análise e Desenvolvimento de Sistemas.

O projeto tem como objetivo auxiliar na organização das atividades administrativas e sociais da instituição, centralizando informações sobre famílias atendidas, atendimentos realizados, doações recebidas, produtos e movimentações de estoque.

A solução busca facilitar o gerenciamento dos registros, melhorar o acompanhamento das informações e apoiar o trabalho dos profissionais autorizados.

## Objetivos principais

- Organizar o cadastro das famílias atendidas.
- Registrar os atendimentos realizados.
- Controlar as doações recebidas.
- Gerenciar os produtos cadastrados.
- Controlar entradas e saídas de estoque.
- Disponibilizar indicadores e relatórios em PDF.
- Restringir o acesso conforme as permissões dos usuários.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- Django ORM
- HTML
- CSS
- ReportLab
- Git e GitHub

## Módulos do sistema

| Módulo | Funcionalidade |
|---|---|
| Famílias | Cadastro e gerenciamento de famílias |
| Atendimentos | Registro dos atendimentos |
| Doações | Registro das doações recebidas |
| Produtos | Cadastro dos produtos |
| Estoque | Controle de entradas e saídas |
| Relatórios | Indicadores e exportação em PDF |

## Segurança

O sistema utiliza os recursos de autenticação e autorização do Django.

Foram configurados:
- Login e logout.
- Proteção de páginas que exigem autenticação.
- Grupos de usuários.
- Permissões específicas para profissionais.
- Restrição de acesso à administração de usuários e grupos.

## Testes automatizados

O projeto possui 21 testes automatizados distribuídos entre os cinco módulos principais.

| Módulo | Testes |
|---|---:|
| Estoque | 5 |
| Famílias | 4 |
| Atendimentos | 4 |
| Doações | 4 |
| Produtos | 4 |
| **Total** | **21** |

Para executar os testes:

```powershell
python manage.py test
```

Para verificar a configuração do projeto:

```powershell
python manage.py check
```

## Como executar o projeto localmente

### 1. Clonar o repositório

```powershell
git clone https://github.com/RichardBarbosa15/sistema-gestao-instituto-volte-a-sonhar.git
```

### 2. Acessar a pasta do projeto

```powershell
cd sistema-gestao-instituto-volte-a-sonhar
```

### 3. Criar e ativar o ambiente virtual

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 5. Aplicar as migrações

```powershell
python manage.py migrate
```

### 6. Criar um usuário administrador

```powershell
python manage.py createsuperuser
```

### 7. Iniciar o servidor

```powershell
python manage.py runserver
```

A aplicação ficará disponível localmente em:

http://127.0.0.1:8000/

A área administrativa poderá ser acessada em:

http://127.0.0.1:8000/admin/

## Documentação técnica

A documentação complementar está disponível na pasta `docs`:

- [Arquitetura do sistema](docs/arquitetura.md)
- [Funcionalidades](docs/funcionalidades.md)
- [Regras de negócio e segurança](docs/regras-de-negocio.md)
- [Testes automatizados](docs/testes.md)

## Banco de dados

A versão atual utiliza SQLite no ambiente local de desenvolvimento.

A utilização de PostgreSQL em ambiente de hospedagem poderá ser considerada em uma futura implantação.

## Contexto social

O projeto foi desenvolvido considerando as necessidades de organização e gestão do Instituto Volte a Sonhar, contribuindo para melhorar o acompanhamento das atividades realizadas pela instituição.

A iniciativa está alinhada ao Objetivo de Desenvolvimento Sustentável 16 (ODS 16), especialmente à Meta 16.6, relacionada ao desenvolvimento de instituições eficazes, responsáveis e transparentes.

## Status do projeto

Projeto acadêmico em desenvolvimento.

As funcionalidades e a documentação poderão receber melhorias durante as próximas etapas.
