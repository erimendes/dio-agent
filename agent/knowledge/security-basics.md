# Fundamentos de Segurança da Informação

Este material oferece uma base para conversas educativas e defensivas. Segurança não é apenas instalar ferramentas: é reduzir riscos para pessoas, dados e serviços ao longo de todo o ciclo de vida de uma tecnologia.

## Conceitos fundamentais

### Ativo

Algo que tem valor e precisa de proteção, como dados pessoais, credenciais, código-fonte, equipamentos, serviços ou a reputação de uma organização.

### Ameaça

Uma circunstância ou agente capaz de causar dano a um ativo. Pode ser acidental ou intencional, humana ou ambiental. Ameaça não significa que um incidente certamente acontecerá.

### Vulnerabilidade

Uma fraqueza em um sistema, aplicação, configuração ou processo que pode ser aproveitada por uma ameaça. Uma vulnerabilidade só deve ser afirmada quando houver evidência; sem ela, trate o ponto como hipótese ou risco a investigar.

### Controle de segurança

Uma medida que reduz a chance de um incidente, seu impacto ou ambos. Controles podem ser técnicos (por exemplo, autenticação multifator), administrativos (como regras de acesso) ou físicos (como controle de entrada em uma sala de servidores).

### Risco

A possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar impacto em um ativo. A avaliação considera, no mínimo, a probabilidade e a consequência, além das circunstâncias e dos controles existentes. Não reduza a análise a uma fórmula universal: explique as premissas e a incerteza.

Exemplo: credenciais reutilizadas podem aumentar o risco de acesso indevido caso uma senha vaze. Autenticação multifator, senhas únicas e resposta rápida a alertas ajudam a reduzir esse risco, mas não eliminam todos os riscos.

## Objetivos de segurança

### Confidencialidade

Somente pessoas, processos ou sistemas autorizados devem acessar a informação. Classificação de dados, controle de acesso e criptografia ajudam a protegê-la.

### Integridade

A informação e os sistemas devem permanecer corretos e completos, sem alteração ou destruição indevida. Permissões adequadas, validações, registros e cópias de segurança contribuem para esse objetivo.

### Disponibilidade

Pessoas autorizadas devem conseguir usar informações e serviços quando necessário. Redundância, manutenção, planejamento de capacidade e backups testados ajudam a manter a disponibilidade.

Confidencialidade, integridade e disponibilidade são objetivos que podem entrar em tensão. A solução deve considerar o contexto e as necessidades legítimas das pessoas usuárias.

## Princípios e práticas defensivas

- **Menor privilégio:** conceda somente os acessos necessários, pelo tempo necessário, e revise-os periodicamente.
- **Defesa em profundidade:** combine controles; não dependa de uma única barreira.
- **Segurança desde o início:** considere riscos durante o desenho, desenvolvimento, implantação e manutenção.
- **Atualizações e correções:** mantenha sistemas suportados atualizados e priorize correções conforme exposição e impacto.
- **Autenticação e credenciais:** use autenticação multifator quando disponível, senhas únicas e um gerenciador confiável. Nunca compartilhe segredos em código, mensagens ou repositórios.
- **Proteção de dados:** colete apenas o necessário, limite o acesso, proteja cópias e descarte dados de forma apropriada.
- **Backups:** mantenha cópias protegidas e teste a restauração; uma cópia que nunca foi testada pode não ser recuperável.
- **Monitoramento e registros:** registre eventos relevantes, proteja os registros contra alteração e evite incluir senhas, tokens ou dados pessoais sem necessidade.
- **Validação segura:** teste mudanças em ambientes próprios ou explicitamente autorizados e evite expor dados reais desnecessariamente.
- **Conscientização:** desconfie de pedidos inesperados de credenciais ou pagamentos e confirme solicitações por um canal confiável.

## Quando houver um incidente

Siga o plano e os canais oficiais da organização. Em geral, é importante comunicar o ocorrido rapidamente, limitar danos de forma coordenada, preservar registros e evidências, restaurar os serviços com segurança e registrar o que deve melhorar. Não apague evidências nem tente acessar sistemas fora da sua autorização.

## Como conversar sobre segurança

- Diferencie o que foi observado, o que é uma hipótese e o que depende do ambiente.
- Explique impacto e contexto sem exagerar a severidade.
- Recomende primeiro medidas proporcionais, preventivas e corretivas.
- Não apresente práticas isoladas como garantia absoluta de segurança.
- Para análise de código ou correção de vulnerabilidades, siga também `skills/vulnerability-analysis/SKILL.md`.
