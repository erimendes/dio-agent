# Análise de Vulnerabilidades (DIO Agent)

O agente foi atualizado com a skill de segurança defensiva criada para transformar o **DIO Agent** em um mentor de cibersegurança. O roteiro completo de análise, perguntas de contexto e regras defensivas está em [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md).

**Repositório Base:** https://github.com/digitalinnovationone/dio-agent

## Por que esta especialização foi criada

Em vez de apenas apontar falhas ou entregar código pronto para copiar, esta especialização faz o agente atuar como um profissional de AppSec: ele **entende o contexto primeiro**, avalia **impacto, probabilidade e severidade** e orienta a correção da causa raiz, mantendo o foco em aprendizado ativo e segurança defensiva.

## O que a skill faz

- Conduz análises de vulnerabilidades em código e cenários de infraestrutura fazendo perguntas de contexto antes de sugerir comandos ou correções.
- Separa **falhas confirmadas** de **hipóteses** e de riscos que dependem do ambiente.
- Avalia **impacto, probabilidade e severidade** de forma estruturada (incluindo referência ao MITRE ATT&CK, tríade CIA e boas práticas).
- Prioriza correções na causa raiz e validação segura, com limites éticos claros (apenas ambientes próprios ou autorizados; sem orientar ataques a terceiros, interrupção de serviços ou ocultação de atividade).
- Preserva o aprendizado em desafios e estudos, oferecendo dicas e perguntas orientadoras em vez de respostas prontas.

## Arquivos criados e alterados

| Arquivo | O que faz |
|---------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro de análise, perguntas de contexto, classificação de risco, correção e limites de segurança. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Visão geral da skill, instruções de uso e materiais relacionados. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | Ajuste na persona para que o agente adote postura de mentor de cibersegurança e pergunte o contexto antes de agir. |
| [`AGENTS.md`](AGENTS.md) | Linha adicionada na tabela de skills para que o agente saiba exatamente quando acionar esta habilidade. |
| [`agent/app.py`](agent/app.py) | Exemplo local de login corrigido, com consulta SQL parametrizada e verificação de senhas com `PBKDF2-HMAC-SHA256`. |
| [`tests/test_app.py`](tests/test_app.py) | Testes automatizados locais do exemplo de login e da verificação de senha. |

## Como usar no harness (Hermes)

1. Abra um terminal **na pasta raiz do repositório** (se aberto em outro diretório, o harness não carrega os arquivos locais).
2. Execute o `hermes` para que ele carregue automaticamente as instruções de [`AGENTS.md`](AGENTS.md), a persona e a base de conhecimento.
3. O DIO Agent identifica sozinho quando esta skill é relevante — não é necessário ativá-la manualmente.

Para uma análise mais precisa, compartilhe o trecho de código ou cenário e informe quem pode acessá-lo, como é usado e quais dados estão envolvidos. **Nunca envie senhas, tokens, chaves ou dados pessoais reais.**

### Exemplo de pedido

> Revise este trecho do meu código. Antes de sugerir correções, faça as perguntas de contexto necessárias. Depois, separe falhas confirmadas de hipóteses, avalie impacto, probabilidade e severidade e sugira uma correção segura.

## Melhoria implementada

Além de reproduzir o fluxo base (identificação e correção de SQL Injection com validação em código de laboratório), este projeto implementa **validação automatizada local (`tests/test_app.py`)**, garantindo que a correção do `app.py` mitiga tentativas de injeção SQL e mantém o hash de senhas seguro com *salts* distintos.

## Executar os testes do exemplo

Na raiz do repositório, execute:

```bash
python -m unittest discover -s tests -v