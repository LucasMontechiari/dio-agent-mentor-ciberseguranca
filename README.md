# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---
## Especialização: mentor de cibersegurança

Neste projeto, o DIO Agent foi especializado para atuar como **mentor de cibersegurança**, com foco em análise de vulnerabilidades. Em vez de responder de bate-pronto, o agente passou a conduzir a análise como um profissional de segurança: **entende o contexto antes de concluir, avalia impacto, probabilidade e severidade, e orienta a correção sem entregá-la pronta** — para o estudante aprender a fazer a próxima análise sozinho.

A especialização foi feita só com arquivos, sem treinar nenhum modelo: o agente aprende pelo que está escrito no repositório.

### Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: o roteiro que o agente segue ao analisar uma vulnerabilidade (contexto → identificação → exploração → avaliação de risco → orientação da correção → validação) |
| `skills/vulnerability-analysis/README.md` | A explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Base de conhecimento: vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade e disponibilidade) e boas práticas |
| `agent/persona.md` | Ganhou a seção "Quando o assunto é segurança", que dá ao agente o caráter de mentor defensivo |
| `AGENTS.md` | A skill foi registrada na tabela de skills e o `security-basics.md` na base de conhecimento |
| `README.md` | A skill aparece na tabela "As skills do agente" |

### Como foi testado

1. **Código vulnerável:** foi criado um `app.py` com um login que montava a consulta SQL juntando o que a pessoa digitava — e o bypass por SQL Injection (`' OR '1'='1' --`) foi demonstrado na prática.
2. **Análise do agente:** como especialista em AppSec, o agente identificou a falha, explicou a exploração, citou a técnica **T1190 do MITRE ATT&CK** e apontou também a senha em texto puro.
3. **Correção e validação:** a consulta virou parametrizada, a senha passou a ser guardada como hash com salt (`hashlib.scrypt`, comparação com `hmac.compare_digest`), a senha fixa saiu do código (virou a variável de ambiente `DIO_ADMIN_PASSWORD`) e **10 testes automatizados** em `tests/test_app.py` confirmam que login válido funciona, senha errada falha e a injeção é bloqueada.
4. **Teste de conversa:** diante do cenário "servidor Ubuntu de laboratório acessível pela internet", o agente **perguntou o contexto antes de sugerir qualquer comando** (o que está exposto, SSH por chave ou por senha) e só então avaliou o risco.

### A melhoria escolhida

Das ideias de evolução do desafio, a escolhida foi **padronizar a avaliação de risco**: toda análise da skill termina no mesmo formato — **impacto, probabilidade e severidade** (baixa, média, alta ou crítica) — para que casos diferentes possam ser comparados. No teste do servidor, por exemplo, o agente concluiu "severidade alta, provisoriamente", explicando que a nota final depende do contexto que ainda faltava conhecer.

### Como rodar o agente

1. Instale o [Hermes Agent](https://hermesagent.com) (no Windows, pelo PowerShell: `iex (irm https://hermesagent.com/install.ps1)`).
2. Clone este repositório e abra a pasta dele no terminal.
3. Rode `hermes` **de dentro da pasta do projeto** — é assim que ele encontra o `AGENTS.md`, a persona, o conhecimento e as skills.
4. Converse: peça, por exemplo, *"Esse login que eu fiz está seguro?"* ou descreva um cenário de servidor para ver o agente perguntando o contexto.

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha de segurança com você, do contexto à correção, como um profissional de AppSec | "Esse login que eu fiz está seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀


