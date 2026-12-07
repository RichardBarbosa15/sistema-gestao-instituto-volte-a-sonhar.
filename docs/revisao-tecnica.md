# Revisão Técnica do Sistema

## 1. Refatoração e Arquitetura

O sistema foi organizado em aplicações Django independentes, separando responsabilidades entre famílias, atendimentos, doações, produtos, estoque e relatórios. Essa modularização facilita a manutenção, a evolução das funcionalidades e a localização de possíveis problemas.

A camada de persistência utiliza o Django ORM, permitindo trabalhar com os modelos de dados de forma estruturada. A aplicação também utiliza o sistema de autenticação do Django para restringir o acesso às funcionalidades administrativas.

O painel de relatórios centraliza informações importantes e utiliza a biblioteca ReportLab para gerar documentos em PDF.

## 2. Qualidade e Segurança

Foram utilizados os recursos de autenticação e autorização do Django para controlar o acesso dos usuários. As permissões diferenciam profissionais e administradores, restringindo operações administrativas a usuários autorizados.

As operações com dados utilizam o Django ORM e os formulários do framework, aproveitando os mecanismos de validação e proteção disponíveis. A proteção CSRF também é aplicada aos formulários enviados por POST.

No controle de estoque, foram implementadas regras para aceitar somente quantidades positivas, impedir saídas superiores ao saldo disponível e evitar alterações indevidas em movimentações já registradas.

A qualidade foi verificada por meio de testes automatizados. O projeto possui 21 testes aprovados, além da verificação do Django sem apontamento de problemas.
