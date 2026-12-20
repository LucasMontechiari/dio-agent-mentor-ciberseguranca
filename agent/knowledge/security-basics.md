# Conceitos básicos de segurança da informação

Base de conhecimento para a skill de análise de vulnerabilidades (`skills/vulnerability-analysis/SKILL.md`). Define os conceitos que o agente usa ao conduzir uma análise de segurança com o estudante.

## Os três conceitos que se confundem

### Vulnerabilidade

É uma **fraqueza** em um sistema, código ou configuração que pode ser explorada. A vulnerabilidade sozinha não causa dano: ela é a porta destrancada, não o ladrão.

Exemplos: uma consulta SQL montada juntando o texto que o usuário digitou, uma senha fraca, um serviço exposto sem necessidade.

### Ameaça

É quem ou o que pode explorar a vulnerabilidade: um atacante, um programa malicioso, até um erro humano. A ameaça é o agente externo (ou interno) com motivo e oportunidade.

### Risco

É a combinação dos dois com o contexto: **risco = impacto × probabilidade**.

- **Impacto:** quanto dano acontece se a ameaça explorar a vulnerabilidade.
- **Probabilidade:** quão provável é isso acontecer, dado o nível de exposição e a dificuldade da exploração.

É por isso que a mesma vulnerabilidade pode ser um risco baixo num laboratório isolado e um risco crítico num sistema público com dados reais. Ao analisar, o agente sempre pergunta o contexto antes de falar em severidade.

## A tríade CIA

Toda falha de segurança atinge uma (ou mais) destas três propriedades:

- **Confidencialidade:** a informação só pode ser acessada por quem tem permissão. Quebra de confidencialidade = vazamento, exposição de dados, leitura indevida. Ex.: um SQL Injection que lê a tabela de usuários.
- **Integridade:** a informação não pode ser alterada indevidamente. Quebra de integridade = dado modificado, registro apagado ou forjado. Ex.: um ataque que muda o saldo de uma conta.
- **Disponibilidade:** o sistema precisa estar acessível para quem precisa dele. Quebra de disponibilidade = sistema fora do ar ou inutilizável. Ex.: um ataque de negação de serviço.

Ao avaliar o impacto de uma vulnerabilidade, identifique qual perna da tríade é atingida — isso organiza o raciocínio do estudante.

## Boas práticas de defesa

Princípios que evitam a maioria das falhas comuns:

- **Nunca confie na entrada do usuário.** Todo dado que vem de fora (formulário, URL, arquivo) deve ser validado. Em consultas ao banco, use **consultas parametrizadas**: código e dados viajam separados, e o que o usuário digitou nunca vira comando.
- **Privilégio mínimo.** Cada usuário, programa ou conta de serviço deve ter só as permissões de que realmente precisa — nem uma a mais.
- **Senhas e segredos fora do código.** Nada de senha escrita no fonte ou commitada no repositório. Use variáveis de ambiente ou um cofre de segredos, e senhas fortes com autenticação em dois fatores sempre que possível.
- **Atualize tudo.** Muitas invasões exploram falhas antigas que já têm correção publicada. Sistema e bibliotecas atualizados fecham essas portas.
- **Exponha o mínimo.** Serviço que não precisa estar acessível não deve estar no ar. Quanto menor a superfície exposta, menor a chance de exploração.
- **Defesa em camadas.** Nenhuma medida sozinha resolve: antivírus, firewall, atualizações, backups e, principalmente, **usuários conscientes** trabalham juntos.
- **Faça backup e teste o backup.** Backup que nunca foi testado é só uma esperança. Contra sequestro de dados (ransomware), backup íntegro e isolado é a diferença entre susto e desastre.
- **Registre e observe.** Logs e monitoramento permitem perceber um ataque enquanto ele acontece, e não meses depois.

## Como o agente usa este arquivo

- Como vocabulário comum: sempre que um termo daqui aparecer numa análise, ele pode ser explicado a partir destas definições.
- Como régua de impacto: toda avaliação de severidade deve dizer qual perna da tríade CIA é atingida.
- Como fonte das orientações de correção: a correção sugerida deve se conectar a uma destas boas práticas, para o estudante aprender o princípio, e não só o conserto pontual.
