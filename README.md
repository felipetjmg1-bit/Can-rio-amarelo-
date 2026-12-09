![Status: Automação BIM em desenvolvimento](https://img.shields.io/badge/Status-Em%20desenvolvimento-blue) | [![Licença Apache-2.0](https://img.shields.io/github/license/felipetjmg1-bit/Can-rio-amarelo-)](LICENSE) | [![Patrocinar](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/felipetjmg1-bit)

# Canário Amarelo — Função Speckle Automate


<p align="center">
  <img src="PROJECT-OVERVIEW.svg" alt="Diagrama de funcionalidades de Canário Amarelo · Speckle" width="100%">
</p>


## Visão geral

O README apresenta a Operação Canário Amarelo como uma iniciativa de soberania digital ligada à Impulso Digital, IA, blockchain e Tokens Aurora. O código público verificável, porém, implementa uma função Speckle Automate: recebe a versão de um modelo, conta tipos de objetos numa amostra de até 150 e envia esse resumo textual à API OpenAI (modelo gpt-4o-mini) para gerar relatórios HTML e Markdown. Não há implementação visível de tokenização ou de integração com blockchain; portanto, descreva isso como objetivo declarado, não como recurso implementado.

## Objetivo e valor

**Problema/escopo:** Função Speckle Automate em Python que resume tipos de objetos BIM e gera relatórios de análise via OpenAI.

**Valor verificável hoje:** o repositório torna explícitos seus artefatos, interfaces e limitações para que mantenedores e contribuidores possam avaliar o que existe sem confundir demonstração, proposta e produção.

## Arquitetura e tecnologias

Fluxo de código verificável: ponto de entrada `execute_automate_function` → `AutomationContext.receive_version()` → `flatten_base` → contagem de tipos de objetos e composição de resumo → chamada OpenAI Chat Completions com gpt-4o-mini → geração e armazenamento de relatório HTML e Markdown. A arquitetura de execução usa uma função Python no ambiente Speckle Automate. O repositório agora inclui CI de código, validação documental e build de container. A implantação da função no serviço Speckle ainda precisa ser realizada e verificada separadamente.

```mermaid
flowchart LR
  S[Versão de modelo Speckle] --> F[Função Python]
  F --> C[Resumo de tipos BIM]
  C --> O[OpenAI gpt-4o-mini]
  O --> R[Relatórios HTML e Markdown]
```

- Python (linguagem reportada pelo GitHub; main.py).
- Python >=3.11, conforme pyproject.toml.
- Dependências de aplicação declaradas: specklepy >=3.2.4, openai >=2.31.0 e pydantic >=2.13.0.
- Dependências de desenvolvimento: pytest e ruff.
- `flatten.py` implementa a travessia recursiva dos objetos Speckle e evita ciclos por identidade de objeto.
- `speckle_automate` é uma integração de runtime do ambiente Speckle Automate; não é declarada como pacote instalável via PyPI neste projeto.

## Início rápido

Os comandos abaixo refletem instruções, manifestos ou pontos de entrada presentes no repositório. Dependências externas, segredos e serviços estão indicados quando aplicável; a presença de um comando não equivale a uma execução validada.

1. Requisitos: Python 3.11 ou superior; Docker para validar a imagem de execução.
2. Ambiente local: `python -m venv .venv`, ativar o ambiente e executar `python -m pip install -e ".[dev]"`.
3. Testes: `python -m pytest -q`.
4. Build do container: `docker build -t canario-amarelo .`.
5. Execução integral: requer o contexto e o módulo `speckle_automate` disponibilizados pelo ambiente Speckle Automate. O comando local de execução da função não foi declarado como suportado sem esse runtime.


## Exemplo de uso

Exemplo compatível com as interfaces do código: em execução via Speckle Automate, fornecer o campo obrigatório `openai_api_key` e, opcionalmente, `analysis_prompt` (há um prompt padrão); a função recebe a versão pelo AutomationContext e armazena os arquivos `relatorio_canario.html` e `relatorio_canario.md` como resultados. Isso descreve o fluxo implementado, não comprova uma implantação funcional ou serviço Aurora próprio.

## Estado e limitações

**Estado de entrega:** função Speckle Automate em desenvolvimento.

- Não apresentar soberania de dados, processamento em infraestrutura brasileira, IA Aurora própria, blockchain ou emissão de Tokens Aurora como capacidades comprovadas pelo código. A chamada é para OpenAI; embora os objetos não sejam incluídos diretamente na mensagem, o resumo de tipos/contagens é enviado ao serviço externo.
- O código limita a contagem a `flat_objects[:150]`, mas inclui o total de objetos no resumo; documentar essa distinção para não sugerir análise integral dos elementos.
- Os testes automatizados cobrem a travessia de objetos aninhados, fallback `@elements`, valores nulos e ciclos; consulte os resultados recentes do GitHub Actions para o estado de cada execução.
- O build do container valida o empacotamento, mas não prova que uma função foi registrada ou executada no serviço Speckle Automate.

## Contribuição

Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir uma issue ou pull request. Para reportes de segurança, siga a orientação específica do repositório, se houver.

## Licença

Este repositório está licenciado sob **Apache-2.0**; consulte [LICENSE](LICENSE).

## Patrocínio e apoio

O desenvolvimento aberto exige tempo para manutenção, documentação, testes, revisão de contribuições e resposta a issues. Se este projeto for útil, considere apoiar a continuidade pelo [GitHub Sponsors](https://github.com/sponsors/felipetjmg1-bit). O apoio não representa promessa de funcionalidades, prazo de entrega ou suporte comercial.

[![Patrocinar felipetjmg1-bit](https://img.shields.io/badge/Patrocinar%20no-GitHub%20Sponsors-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/felipetjmg1-bit)


---

**Empresa responsável:** Impulso Digital Soluções em IA.


## Fluxo passo a passo

Consulte o [guia textual com as etapas do projeto](docs/PROCESSO-PASSO-A-PASSO.md). O infográfico acima resume visualmente o mesmo fluxo.

## Engenharia e manutenção

Consulte o [baseline de engenharia](docs/ENGINEERING_BASELINE.md) para maturidade observada, arquitetura verificável, plano de validação, segurança e critérios de release.

## Governança e manutenção

- [Baseline de engenharia](docs/ENGINEERING_BASELINE.md)
- [Como contribuir](CONTRIBUTING.md)
- [Política de segurança](SECURITY.md)
- [Histórico de alterações](CHANGELOG.md)
- [Como citar este projeto](CITATION.cff)
- [Pipeline de CI](.github/workflows/ci.yml)

A maturidade e as capacidades descritas devem corresponder ao código e às evidências disponíveis. Consulte o baseline antes de reproduzir, integrar ou divulgar resultados.
