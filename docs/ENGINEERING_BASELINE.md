# Baseline de engenharia: Canário Amarelo Speckle Automate

> Documento de manutenção baseado nos artefatos e no escopo descritos no repositório. Não equivale a certificação, auditoria de segurança ou validação independente.

## Identificação e maturidade
- **Projeto:** Canário Amarelo Speckle Automate
- **Maturidade observada:** Automação BIM em desenvolvimento
- **Responsável:** Impulso Digital Soluções em IA
- **Repositório:** https://github.com/felipetjmg1-bit/Can-rio-amarelo-

## Escopo verificável
Função Speckle Automate que recebe versão de modelo, resume tipos de objetos e gera relatórios com comentário opcional via API OpenAI. Não há evidência de tokenização ou integração blockchain implementada.

## Arquitetura observável
Python; Speckle Automate; API OpenAI opcional.

## Instalação e execução
Use os pré-requisitos e comandos do [README](../README.md). Se algum passo não estiver documentado, registre-o como pendência em vez de presumir uma instalação funcional.

## Plano mínimo de validação
Testar entrada de versão válida/inválida, árvore vazia, objetos sem tipo, falha da API externa e geração determinística de relatórios sem chave.

## Segurança, privacidade e limites
Segredos apenas em variáveis de ambiente; limitar dados enviados ao provedor externo; distinguir análise heurística de verificação BIM normativa.

## Critérios de versão
- [ ] Instalação limpa reproduzível.
- [ ] Testes automatizados executados, com resultado registrado.
- [ ] Configuração e segredos documentados com segurança.
- [ ] Dados de demonstração e dependências externas identificados.
- [ ] Changelog, versão e rollback preparados.
- [ ] Evidências de execução sem credenciais ou dados pessoais.

## Manutenção
Atualize este documento quando houver mudanças verificadas. Separe sempre o que está **planejado**, **implementado**, **testado** e **validado externamente**.
