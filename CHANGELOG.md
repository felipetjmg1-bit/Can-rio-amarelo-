# Changelog

Alterações relevantes serão registradas neste arquivo. Versões e datas serão adicionadas somente quando uma release for efetivamente publicada.

## [Unreleased]
- Documentação de engenharia, critérios de validação e governança do projeto.

## [Unreleased]

- Implementado `flatten.py` com proteção contra ciclos e suporte a `elements`/`@elements`.
- Adicionados testes de travessia e sanitização HTML.
- Relatórios agora escapam conteúdo não confiável e informam o envio do resumo agregado à API OpenAI.
- Adicionado Dockerfile e workflow de build de container.
- Removida dependência `speckle-automate` não instalável via PyPI; o runtime Speckle Automate permanece requisito de execução integral.
