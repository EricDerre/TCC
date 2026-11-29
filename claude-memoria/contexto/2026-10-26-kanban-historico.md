<!-- ! Alteração de IA - Revisar: registro dos 23 cartões históricos criados em 26/10/2026 no Kanban do orientador (projeto "Squad 24 - Kanban", número 24 da organização unicid-projeto-software-2026-2), com número de issue, título, tipo, sprint e coluna, mais os quatro cartões existentes ajustados no mesmo dia.
     ! Motivo: o Eric pediu "no kanban do github, adicione os cards para todas as tarefas que já passaram e já concluímos também, para manter a organização e o histórico"; sem este arquivo, a próxima sessão não saberia quais tarefas concluídas já têm cartão (e com que número), e repetiria ou duplicaria o trabalho. Os cartões foram criados pelo formulário de issue do modelo task.yml, ligados ao projeto 24, movidos para a coluna Producao e fechados como concluídos; a lista foi confirmada pelo Eric antes da criação. -->
# Kanban do orientador: cartões históricos (26/10/2026)

Escrito para: o Claude (ou o Eric) que precisar saber o que já está no quadro "Squad 24 - Kanban" do orientador, antes de criar cartão novo.

## 1. O que foi feito

Pedido do Eric em 26/10/2026: criar no Kanban do GitHub os cartões das tarefas já concluídas, para manter a organização e o histórico. Levantamento feito a partir de `Documentacao/memorial/roadmap.md` (§1 e §2), `1-decisoes-e-historico/historico-por-commit.md` e `1-decisoes-e-historico/decisoes.md`, só leitura. A lista de 23 cartões foi mostrada ao Eric e confirmada por ele (opção "Sim, criar os 23"); ele também aprovou acertar quatro cartões existentes (ver §3).

Cada cartão entrou pelo formulário `task.yml` do repositório `unicid-projeto-software-2026-2/squad-24-projeto`, com os campos de texto passados na query string da URL (`template`, `title`, `projects`, `task_id`, `descricao`, `criterios_aceite`, `feature_ref`) e os dois menus (Tipo de Tarefa e Sprint) escolhidos no navegador; o projeto 24 foi marcado no formulário; a coluna foi definida no campo Status do painel lateral da issue e a issue fechada como concluída em seguida. Critérios de aceite entraram já marcados (`- [x]`), porque descrevem o que foi entregue. Os caminhos de evidência nas descrições usam o prefixo `projeto/`, que é onde a cópia do repositório principal vive no clone do orientador (decisão 72).

## 2. Os 23 cartões criados (todos em Producao, fechados como concluídos)

| Issue | ID | Título | Tipo | Feature | Sprint |
|---|---|---|---|---|---|
| #29 | TSK-F1-001 | Fase 1: ambiente e cobaias (CobaiaFront, CobaiaAPI, instalador único e injeção de falhas) | Desenvolvimento | FT001 | 1 (Setembro) |
| #30 | TSK-F2A-001 | Fase 2-A: taxonomia de defeitos, banco de 90 casos e bateria de prompts com 6 modelos | Testes | FT002 | 1 |
| #31 | TSK-F2B-001 | Fase 2-B: biblioteca base, recuperação BM25 e bateria A0 a A5 na máquina-alvo | Testes | FT002 / FT003 | 1 |
| #32 | TSK-F3-001 | Fase 3: harness da biblioteca gerida pelo modelo (validação em código, partição 54/36 e piloto) | Desenvolvimento | FT003 | 1 |
| #33 | TSK-F3-002 | Fase 3: bateria de 57h59 na máquina-alvo (4 modelos x 3 épocas x 90 casos) | Testes | FT003 | 1 |
| #34 | TSK-F3-003 | Fase 3: análise decisória e escolha do modelo (qwen2.5:7b com a biblioteca L1, decisão 52) | Pesquisa/Spike | FT003 | 1 |
| #35 | TSK-F3-004 | Curadoria da cópia L1 (biblioteca_producao/) e comparativo qwen2.5:7b x qwen2.5-coder:7b | Desenvolvimento | FT003 | 1 |
| #36 | TSK-F3B-001 | Fase 3-B: pontes de versão do Ollama 0.34.1 (21/09) e 0.34.4 (30/09) | Testes | FT003 | 1 |
| #37 | TSK-F3B-002 | Fase 3-B: 36 casos inéditos, corrida dos inéditos e sonda de correção (efe-3 e efe-10) | Testes | FT003 | 1 |
| #38 | TSK-F3B-003 | Fase 3-B: ablação base x instruct e experimento offline do recuperador (corridas 8 e 9) | Testes | FT003 | 1 |
| #39 | TSK-PESQ-001 | Pesquisa bibliográfica, rodadas 1 e 2: levantamento da Fase 3 (§6.9) e mapa de decisões (§6.10) | Pesquisa/Spike | EP001 | 1 |
| #40 | TSK-PESQ-002 | Pesquisa bibliográfica, rodada 3: LLMs locais e ferramental da Fase 4 (§6.12, decisão 55) | Pesquisa/Spike | FT004 | 1 |
| #41 | TSK-PESQ-003 | Pesquisa bibliográfica, rodada 4: documentação autogerida e filtros contra alucinação (§6.13, decisão 65) | Pesquisa/Spike | FT003 | 1 |
| #42 | TSK-INFRA-001 | Economia de tokens e ferramental do Claude Code (hooks, regras por tipo de arquivo, medição) | Configuracao | EP001 | 1 |
| #43 | TSK-DOC-003 | Memorial de Desenvolvimento em cinco pastas (decisões, pesquisa, resultados, ABNT, método) | Documentacao | EP001 | 1 |
| #44 | TSK-DOC-004 | Painel do projeto (painel-do-projeto.html), pendências em fichas e roadmap | Documentacao | EP001 | 1 |
| #45 | TSK-DOC-005 | Projeto de pesquisa ABNT: itens 1 a 8 aplicados, PDF beta e fichamento das referências | Documentacao | EP001 | 1 |
| #46 | TSK-DOC-006 | README como porta de entrada e padrões de comunidade do GitHub (licença MIT, decisão 67) | Documentacao | EP001 | 1 |
| #47 | TSK-F3B-004 | Fase 3-B: troca cruzada de bibliotecas (corrida 1) e fechamento das Fases 3 e 3-B (decisão 69) | Testes | FT003 | 2 (Outubro) |
| #48 | TSK-PF4-006 | Pré-Fase 4: plano aprovado, sondas de disco e de probabilidades (corrida 11) e veredito sobre modelos grandes pelo disco (colibri) | Pesquisa/Spike | FT002 | 2 |
| #49 | TSK-PF4-007 | Pesquisa bibliográfica, rodada 5 parte A: modelos grandes pelo disco e atlas (§6.14.1 a §6.14.5) | Pesquisa/Spike | EP001 | 2 |
| #50 | TSK-PF4-008 | Pré-Fase 4: atlas visual e trilha de raciocínio aberto com relatório por caso (abas Atlas e Raciocínio aberto) | Desenvolvimento | FT004 | 2 |
| #51 | TSK-PF4-009 | Pré-Fase 4: sonda de confiança e cópia curada (corrida 12) e corridas opcionais 5 e 7 (fichas 17 a 20, decisão 71) | Testes | FT003 | 2 |

Numeração dos IDs: os módulos F1, F2A, F2B, F3, F3B, PESQ e INFRA são novos; PF4 continua de TSK-PF4-005 e DOC continua de TSK-DOC-002, que são os últimos dos 15 cartões de 22/10/2026.

## 3. Cartões existentes ajustados no mesmo dia (com o sim do Eric)

| Issue | ID | O que mudou |
|---|---|---|
| #21 | TSK-PF4-001 (corridas 14 e 15) | Já estava em Producao; fechada como concluída. |
| #22 | TSK-PF4-002 (parte B da pesquisa) | De A Fazer para Producao; fechada como concluída (feita em 23/10). |
| #23 | TSK-PF4-003 (especificação da trilha) | De A Fazer para Producao; fechada como concluída (aprovada em 23/10, decisão 77). |
| #24 | TSK-PF4-004 (corrida 13, colibri) | Já estava fechada como "not planned" (decisão 75); movida de A Fazer para Producao para o quadro mostrar só o que está em curso nas outras colunas. |

## 4. Estado do quadro ao fim (conferido no próprio quadro, filtro `status:Producao`)

- No Status: 11 (Status Reports #3 a #13 do orientador).
- Backlog: 4 (#19 FT005, #20 FT006, #25 fechamento da Pré-Fase 4, #26 plano da Fase 4).
- Refinamento: 1 (#18 FT004).
- A Fazer: 1 (#28, o .docx do TCC).
- Fazendo: 2 (#14 EP001, #27 cópia neste repositório).
- Producao: 32 (#1, #2, #15, #16, #17, #21, #22, #23, #24 e os 23 novos, #29 a #51).

Não houve cartão que o GitHub tenha recusado criar ou mover. Dois cartões (#41 e #50) saíram do formulário sem o painel de projeto renderizado na página da issue; recarregar a página resolveu e o campo Status foi definido normalmente.

## 5. O que não foi feito e o que fica para o Eric

- Nenhum arquivo do repositório principal foi alterado além deste registro; nada foi commitado (regra do projeto).
- Os 15 cartões de 22/10 que seguem abertos (#14, #18, #19, #20, #25, #26, #27, #28) não foram tocados.
- O script descartável que montou as URLs dos formulários ficou só no scratchpad da sessão (`kanban_historico.py`), sem versão no git; a lista dos cartões está inteira na tabela acima.

## 6. Como repetir para um cartão novo

Formulário com os campos na URL, por exemplo `https://github.com/unicid-projeto-software-2026-2/squad-24-projeto/issues/new?template=task.yml&title=...&projects=unicid-projeto-software-2026-2%2F24&task_id=...&descricao=...&criterios_aceite=...&feature_ref=...` (valores codificados para URL). Os menus Tipo de Tarefa e Sprint não aceitam valor pela URL e precisam de clique. Depois de criar, o campo Status fica no painel lateral da issue (seção Projects); se a seção não aparecer logo após a criação, recarregar a página.

<!-- ! Alteração de IA - Revisar: seção nova (03/11/2026) com os 12 cartões da Fase 4 criados no Kanban do orientador (issues #52 a #63) e os cinco cartões existentes movidos no mesmo dia, com número, ID, título, tipo, feature, sprint e coluna.
     ! Motivo: o Eric pediu em 03/11/2026 "vamos replicar os commits que fizemos no principal para lá também, atualizando o kanban tbm"; sem esta seção a próxima sessão não saberia que os pacotes P0 a P4 e as corridas 16 a 19 já têm cartão (e com que número), nem que P5 a P8 já estão no quadro, e repetiria ou duplicaria o trabalho. Mesmo método da seção 1: formulário task.yml com os campos na URL, menus no navegador, Status no painel da issue e fechamento como concluída; a lista foi confirmada pelo Eric no quadro de perguntas da sessão antes da criação. -->
## 7. Cartões da Fase 4 (03/11/2026)

Pedido do Eric em 03/11/2026: levar ao Kanban o que foi concluído desde 26/10 (Fase 4) e o que está em curso, com o mesmo método dos 23 cartões históricos. Levantamento, só leitura, em `Documentacao/memorial/roadmap.md` (§1, §2 linhas 16 a 19, §2.8 a §2.11 e §4.6), `decisoes.md` (decisões 79 a 82), `pendencias.md` (fichas 25 a 38), `claude-memoria/plano-aprovado-fase-4.md` (§5 e §6) e nos commits 3befaa2e, 4f3b3e26 e 633ebb27. O Eric confirmou a lista no quadro de perguntas ("Sim, criar os 11", "Sim, mover os 5" e "Sim, criar" o cartão da ficha 25).

### 7.1 Os 12 cartões criados

| Issue | ID | Título | Tipo | Feature | Sprint | Coluna |
|---|---|---|---|---|---|---|
| #52 | TSK-F4-002 | Fase 4, pacotes P0 e P1: ambiente da Fase 4 (Playwright, Chromium, PHP 8.2 e MariaDB portátil), fixtures reais, trilha v2 e relatório v2 | Desenvolvimento | FT001 / FT004 | 2 (Outubro) | Producao, fechada |
| #53 | TSK-F4-003 | Fase 4, pacote P2: caso ao vivo na tela (interceptador, poda, sintoma por molde, seis cenários) e corrida 17 de reprodução (37 de 72 casos reproduzem) | Desenvolvimento | FT004 / FT001 | 2 | Producao, fechada |
| #54 | TSK-F4-004 | Fase 4: banco de 36 casos inéditos (ficha 27, lex-22 a efe-27) e corrida 17 sobre eles (25 de 36 reproduzem) | Testes | FT004 | 2 | Producao, fechada |
| #55 | TSK-F4-005 | Fase 4, pacote P3: diagnóstico ao vivo com selo de confiança e corrida 16 de calibração (k = 3, limiares do selo, ponte 0.40.2) | Desenvolvimento | FT004 | 2 | Producao, fechada |
| #56 | TSK-F4-006 | Fase 4: corridas 18 e 18b (diagnóstico lido da tela contra o fixture), revisão do caso ao vivo e regra R2 como limitação declarada (fichas 37 e 38, decisões 81 e 82) | Testes | FT004 | 3 (Novembro) | Producao, fechada |
| #57 | TSK-F4-007 | Fase 4, pacote P4: cura de seletor em código (seis candidatos, 16 quebras nas duas formas) e corrida 19 (160 de 160 curadas, MTTR mediana 0,639 s) | Desenvolvimento | FT005 | 3 | Producao, fechada |
| #58 | TSK-F4-008 | Fase 4, pacote P5: biblioteca em produção e ciclo de correção; corrida 20 (regras R4 e R5) | Desenvolvimento | FT003 | 3 | A Fazer |
| #59 | TSK-F4-009 | Fase 4, pacote P6: cenários da Fase 5, MTTR e Task Success; corrida 21 (ensaio dos dez cenários) | Desenvolvimento | FT006 | 3 | Backlog |
| #60 | TSK-F4-010 | Fase 4, pacote P7: avaliação da própria trilha (mutações, intervenções, pós-racionalização); corrida 22 | Testes | FT004 | 3 | Backlog |
| #61 | TSK-F4-011 | Fase 4, pacote P8: painel da Fase 4, relatório da fase e documentação (roadmap, README, handoff) | Documentacao | EP001 | 3 | Backlog |
| #62 | TSK-DOC-007 | Réplica dos commits do repositório principal (26/10 a 03/11/2026) na pasta projeto/ deste repositório (decisão 72) | Deploy | EP001 | 3 | A Fazer |
| #63 | TSK-DOC-008 | Projeto de pesquisa ABNT versão 5: achados da Pré-Fase 4 no texto formal (ficha 25, opção b) | Documentacao | EP001 | 3 | A Fazer |

Numeração dos IDs: F4 continua de TSK-F4-001 (#26, o plano da Fase 4) e DOC continua de TSK-DOC-006 (#46). Sprint 2 (Outubro) para o que foi feito até 31/10 e Sprint 3 (Novembro) de 01/11 em diante, inclusive os pacotes planejados. Os critérios de aceite dos seis cartões concluídos entraram marcados; os dos seis planejados, em aberto. Os caminhos de evidência usam o prefixo `projeto/`, como na seção 2. O script descartável que montou as URLs (`kanban_fase4.py`, mesma forma do de 26/10) ficou só no scratchpad da sessão.

### 7.2 Cartões existentes movidos no mesmo dia (com o sim do Eric)

| Issue | ID | O que mudou |
|---|---|---|
| #25 | TSK-PF4-005 (fechamento da Pré-Fase 4) | Do Backlog para Producao; fechada como concluída (feito em 26/10, P7 da Pré-Fase 4). |
| #26 | TSK-F4-001 (plano da Fase 4) | Do Backlog para Producao; fechada como concluída (aprovado em 26/10, decisão 79). |
| #28 | TSK-DOC-002 (.docx do TCC) | De A Fazer para Fazendo (versão 1 provisória em escrita em 03/11). |
| #18 | FT004 (diagnóstico de causa raiz) | De Refinamento para Fazendo (P3 feito; P5 e P7 ainda pendentes). |
| #19 | FT005 (self-healing de localizadores) | Do Backlog para Testes em DEV (P4 feito e medido na corrida 19; falta a Fase 5). |

Ficaram como estavam: #14 (EP001, Fazendo), #20 (FT006, Backlog) e #27 (TSK-DOC-001, Fazendo).

### 7.3 Estado do quadro ao fim (filtros `-status:Producao` e `status:Producao`)

- No Status: 9 (Status Reports #5 a #13; os #3 e #4 aparecem em Producao, fechados, e não foram tocados por esta sessão).
- Backlog: 4 (#20, #59, #60, #61).
- Refinamento: 0.
- A Fazer: 3 (#58, #62, #63).
- Fazendo: 4 (#14, #18, #27, #28).
- Merge, Testes em HOM: 0.
- Testes em DEV: 1 (#19).
- Producao: 42 (os 32 de 26/10, mais #3, #4, #25, #26 e os seis novos #52 a #57).

Nenhum cartão recusado pelo GitHub. Em três issues (#56, #59 e #60) o painel de projeto não apareceu logo após a criação; recarregar a página resolveu, como em 26/10. A sessão do GitHub no navegador interno do aplicativo tinha expirado antes do primeiro cartão (o formulário redirecionou para o login); o Eric entrou de novo e a criação seguiu, sem credenciais digitadas pela IA.

### 7.4 O que não foi feito e o que fica para o Eric

- Nada foi commitado; este registro é o único arquivo do repositório principal tocado por esta sessão.
- A réplica dos três commits no clone do orientador (#62) e o commit e push lá são do Eric, com a ferramenta `ferramentas/replicar_commits_orientador.py` em preparação na sessão principal.
- Os 36 casos inéditos da ficha 27 (#54) seguem à espera da conferência do Eric; o cartão diz isso na descrição.

<!-- ! Alteração de IA - Revisar: seção nova (05/11/2026) com os 11 cartões criados no Kanban do orientador (issues #65 a #75), os cartões existentes movidos ou corrigidos no mesmo dia e o estado do quadro ao fim, com número, ID, título, tipo, feature e coluna.
     ! Motivo: o quadro tinha parado em 03/11, com P5 a P8 ainda em A Fazer e Backlog embora feitos, e sem cartão para as decisões 90 a 95; sem esta seção a próxima sessão não saberia quais cartões já existem nem com que número, e duplicaria o trabalho. Títulos, tipos, features e sprints da tabela 8.1 foram lidos das próprias issues depois de criadas, não copiados do pedido. -->
## 8. Fase 4 até o fechamento, pendências e Pós-Fase 4 (05/11/2026)

Pedido do Eric em 05/11/2026, repassado pela sessão principal com a lista de cartões: "Vamos sincronizar o repositorio do orientador com o que fizemos aqui, juntamente com o kanban". Conferência, só leitura, em `Documentacao/memorial/roadmap.md`, `decisoes.md` (decisões 83 a 95), `pendencias.md`, `fase-4-relatorio.md` e `claude-memoria/contexto/2026-11-05-fase-4-fechada.md`. O pedido cobria mover e criar, sem novo sim; a réplica dos commits ficou com a sessão principal.

### 8.1 Os 11 cartões criados

| Issue | ID | Título | Tipo | Feature | Coluna |
|---|---|---|---|---|---|
| #65 | TSK-F4-012 | Fase 4: sessão de revisão da corrida 22 e decisões 85 a 89 (a medida com revisor humano fica em aberto, decisão 95) | Testes | FT004 | Producao, fechada |
| #66 | TSK-DOC-009 | Documentação de 05/11/2026: README com figuras, DETALHES-TECNICOS.md, gerar_figuras_documentos.py, explicações Como ler no painel e documento do TCC, versões 2 e 3 | Documentacao | EP001 | Producao, fechada |
| #67 | TSK-F4-013 | Fase 4: corte do caso ao vivo e corridas 18c e 21c (decisão 90) | Desenvolvimento | FT004 | Fazendo |
| #68 | TSK-F4-014 | Fase 4: experimento dos itens da decisão 55 e corrida 23 (decisão 91) | Testes | FT002 | A Fazer |
| #69 | TSK-F4-015 | Fase 4: conferência dos 36 inéditos da ficha 27 e corrida 24 (decisão 92) | Testes | FT004 | A Fazer |
| #70 | TSK-DOC-010 | Réplica dos commits de 05/11/2026 na pasta projeto/ deste repositório (decisão 84) | Deploy | EP001 | Fazendo |
| #71 | TSK-DOC-011 | Pós-Fase 4: ajustes e ideias focadas no visual do projeto (decisão 94, a especificar pelo Eric) | Documentacao | EP001 | Backlog |
| #72 | TSK-DOC-012 | Rever o entregável da LLM ao analista (roadmap §7, a especificar pelo Eric) | Documentacao | FT004 | Backlog |
| #73 | TSK-F4-016 | Interface para o analista: trace na falha, Cérebro ao vivo e explorador com a trilha v2 (decisão 93) | Desenvolvimento | FT004 | Backlog |
| #74 | TSK-F4-017 | Sessão com revisor humano depois da Pós-Fase 4 (ficha 40, decisão 95) | Testes | FT004 | Backlog |
| #75 | TSK-F5-001 | Fase 5: sessão da linha de base manual com o grupo e noite medida | Testes | FT006 | Backlog |

Todos na Sprint 3 (Novembro). F4 continua de TSK-F4-011, DOC continua de TSK-DOC-008 e TSK-F5-001 abre o módulo da Fase 5. A numeração das issues pula o #64, um comunicado de atendimento presencial aberto por `rcotrin` em 04/11, que está fora do quadro. Os caminhos de evidência usam o prefixo `projeto/`.

O que difere da lista pedida:

- **O #74 não estava na primeira lista.** A lista tinha dez cartões. A decisão 95 saiu às 17:48 do mesmo dia, com o trabalho em curso, e reabriu a ficha 40: a medida com revisor humano fica em aberto e será feita depois da Pós-Fase 4. Sem o #74 ela ficaria sem cartão, e a sessão principal pediu o mesmo cartão depois (seção 8.7).
- **O título do #65 mudou pelo mesmo motivo.** A lista dizia "limitação declarada", o que a decisão 95 reviu. O corpo do #65 e o do #71 apontam para o #74.
- **O #72 entrou como Documentacao.** O formulário não tem o tipo Refinamento, e a lista já previa essa troca.

### 8.2 Cartões existentes mudados no mesmo dia

| Issue | ID | O que mudou |
|---|---|---|
| #58 | TSK-F4-008 (P5 e corrida 20) | De A Fazer para Producao; fechada como concluída; critérios marcados; nota de fechamento com os números do roadmap §2. |
| #59 | TSK-F4-009 (P6 e corridas 21 e 21b) | Do Backlog para Producao; fechada como concluída; critérios marcados; nota de fechamento. |
| #60 | TSK-F4-010 (P7 e corrida 22) | Do Backlog para Producao; fechada como concluída; nota de fechamento. O terceiro critério foi reescrito: a sessão de revisão teve 11 relatórios, porque a corrida teve 5 erros e não 6 (origem: `resultados_alvo/fase4/leitura_revisao_trilha.md`), e a medida com revisor humano fica em aberto (decisão 95, #74). |
| #61 | TSK-F4-011 (P8) | Do Backlog para Producao; fechada como concluída; critérios marcados; a nota de fechamento diz que o `painel_fase4.py` previsto no cartão não foi criado. |
| #62 | TSK-DOC-007 (réplica de 26/10 a 03/11) | De A Fazer para Producao; fechada como concluída; critérios marcados. O primeiro critério foi reescrito, porque a réplica foi além dos três commits citados: o `main` do clone está em 3dc21b2. |
| #63 | TSK-DOC-008 (ficha 25) | De A Fazer para Producao; fechada como concluída; comentário de uma linha. Os critérios 1 e 2 foram reescritos: saiu como documento do TCC (decisão 83, versões 1 a 3), e a revisão final das referências na norma segue pendente. O critério 3, "Entregue antes da próxima reunião", ficou sem marcar, porque nada nos arquivos registra a data da reunião. |
| #28 | TSK-DOC-002 (.docx do TCC) | Continua em Fazendo; comentário de uma linha com a versão atual, a 3. |
| #20 | FT006 | Do Backlog para Fazendo, aberta: o P6 montou a medição e a Fase 5 ainda não mediu. |
| #52 a #57 | TSK-F4-002 a TSK-F4-007 | Coluna igual. Caminhos de evidência corrigidos de `projeto/resultados_alvo` para `projeto/Programacao/AgenteCore/experimentos/resultados_alvo`: o erro foi desta sessão, em 03/11. Cada corpo salvo foi comparado com o antigo e só difere nessa troca. |

Ficaram como estavam: #14 (EP001, Fazendo), #18 (FT004, Fazendo), #19 (FT005, Testes em DEV) e #27 (TSK-DOC-001, Fazendo).

### 8.3 Estado do quadro ao fim (contagem por coluna no próprio quadro, por volta de 18:20 de 05/11/2026)

- No Status: 8 (Status Reports #6 a #13).
- Backlog: 5 (#71, #72, #73, #74, #75).
- Refinamento: 0.
- A Fazer: 2 (#68, #69).
- Fazendo: 7 (#14, #18, #20, #27, #28, #67, #70).
- Merge, Testes em HOM: 0.
- Testes em DEV: 1 (#19).
- Producao: 51 (os 42 de 03/11, mais #58 a #63, #65, #66 e o Status Report #5, que saiu de No Status sem ação desta sessão).

São 74 itens no quadro. As issues abertas no repositório são 28: as 23 fora de Producao, mais #1, #15, #16 e #17 (abertas em Producao, não tocadas por esta sessão) e o comunicado #64.

### 8.4 Falhas

Nenhum cartão foi recusado pelo GitHub, e a sessão do navegador interno ficou válida até o fim. O que deu errado:

- **O #74 sumiu do quadro.** A issue mostrava Status Backlog, mas o quadro não a listava nem por filtro, e trocar o status não resolveu. Retirar do projeto e incluir de novo pelo painel da issue resolveu. A linha do tempo da issue guarda essas idas e voltas.
- **Painel de projeto ausente.** Em #66, #72 e #74 ele não apareceu logo após a criação; recarregar a página resolveu, como em 26/10 e 03/11.
- **Área de transferência.** Um clique em critério de aceite, com a referência da página já velha, escreveu na área de transferência do Windows, e o aplicativo avisou. Os critérios passaram a ser marcados pela edição do corpo da issue.
- **Clique errado no #60.** Ele caiu no botão de itálico da caixa de comentário e deixou "__" no rascunho. O rascunho foi limpo e nada foi publicado.
- **Formulário do #74.** O aviso de possíveis duplicatas deslocou as referências, e o clique abriu a prévia do #65, sem mudar nada nele. O formulário continuou intacto.
- **Um `git log` rodou.** Foi só de leitura, uma vez em cada repositório, antes de pesar a instrução de não rodar git. Nada mudou e não se repetiu.

### 8.5 Forma mais rápida de preencher, achada nesta rodada

- Abrir `issues/new?template=task.yml&projects=unicid-projeto-software-2026-2%2F24` sem os campos na URL e preencher com `form_input`, que funciona no formulário do GitHub. Tipo e Sprint continuam pelos menus.
- Se o título lembrar uma issue existente, aparece o aviso de possíveis duplicatas e as referências mudam. Ler o resultado de `find` antes de clicar em Sprint e em Create.
- Para marcar critérios, editar o corpo da issue e conferir por JavaScript que só a troca pretendida mudou, em vez de clicar nas caixas de marcar.
- Issue fechada abre rolada até o fim. Subir a página antes de pegar a referência do menu do corpo.

### 8.6 O que não foi feito e o que fica para o Eric

- Nada foi commitado nem replicado; este registro é o único arquivo do repositório principal tocado por esta sessão.
- O comando e o push da réplica dos commits de 05/11 são do Eric, e o #70 fecha quando o push sair.
- Os comentários em #63 e #28 dizem que a versão 3 do documento entra no `main` do orientador com esse push. Hoje ela está só no clone, e o `main` no GitHub tem a versão 1.
- O #63 está fechado com o critério "Entregue antes da próxima reunião" sem marcar; falta o Eric dizer a data.
- #71, #72 e #74 dependem de especificação do Eric: o que muda no visual, o que muda no entregável e, pela ficha 40, quem revisa e quais relatórios.
- O comunicado #64 segue aberto, e esta sessão só viu o título.

<!-- ! Alteração de IA - Revisar: subseção nova (05/11/2026) com o acréscimo pedido depois da atualização do quadro; o título do #74 na tabela 8.1 e o item sobre ele foram acertados junto.
     ! Motivo: a sessão principal pediu dois cartões que já existiam, porque o relato que ela recebe traz só os primeiros 400 caracteres; criar de novo duplicaria o #71 e o #74 no Backlog. A subseção registra por que não há issue nova e o que mudou nos dois cartões. -->
### 8.7 Acréscimo pedido no mesmo dia

Depois da atualização do quadro, a sessão principal repassou a decisão do Eric: a medida com revisor humano está em aberto pela decisão 95. O pedido tinha três itens, e nenhum gerou issue nova.

- **Cartão da sessão de revisão.** O #65 já dizia que a medida está em aberto e citava as decisões 85 a 87 e 95, então não foi editado. Entre os 29 cartões lidos, só #56 e #57 falam em limitação declarada, e sobre outra coisa: a regra R2 e a quebra armada de seletor.
- **Cartão da sessão com revisor.** O #74 já era esse cartão. O título passou a ser o pedido, "Sessão com revisor humano depois da Pós-Fase 4 (ficha 40, decisão 95)", e o corpo passou a citar a seção 12 c da especificação da trilha, que saiu do título.
- **Cartão da Pós-Fase 4.** O #71 já era esse cartão e manteve o título. "Painel do analista" não está na decisão 94: a interface para o analista é a decisão 93, no #73. O corpo do #71 ganhou a frase que o liga a #72 e #73, como no roadmap §4.8.

A contagem por coluna da seção 8.3 não mudou, e as duas edições foram conferidas nas próprias issues.

<!-- ! Alteração de IA - Revisar: seção nova (25/11/2026) com os 17 cartões criados no Kanban do orientador (issues #79 a #95), os 13 cartões existentes movidos ou corrigidos, o comentário no Status Report #12 e o estado do quadro ao fim, com número, ID, título, tipo, feature e coluna.
     ! Motivo: o quadro tinha parado em 05/11, com a Fase 4 ainda aberta e sem cartão para a Pós-Fase 4, a Fase 5, o instalador único e a revisão geral de 25/11; sem esta seção a próxima atualização não saberia quais cartões existem nem com que número. A lista foi aprovada pelo Eric no quadro de perguntas antes de qualquer mudança, e os títulos da tabela 9.1 são os das issues criadas. -->
## 9. Fase 4 fechada, Pós-Fase 4, Fase 5 e instalador único (25/11/2026)

Pedido do Eric em 25/11/2026, repassado pela sessão principal: "vamos atualizar o kanban agora". Levantamento, só leitura, no roadmap (§1, §2 e §6), no README (seção Onde o projeto está), nos livros-razão de `.superpowers/sdd/` (fase-4, pos-fase-4, fase-5 e instalador), nas decisões 96 a 169 e nas fichas 92 a 108. O Eric aprovou as três partes no quadro de perguntas: "Sim, aplicar os 13", "Sim, criar os 17" e "Sim, comentar no #12".

### 9.1 Os 17 cartões criados

| Issue | ID | Título | Tipo | Feature | Coluna |
|---|---|---|---|---|---|
| #79 | TSK-F4-018 | Fase 4: busca do caso ao vivo com os sinais novos e corridas 18d, 21d e 18e; fase concluída em 06/11/2026 (fichas 47 e 48, decisões 96 a 99) | Testes | FT004 | Producao, fechada |
| #80 | TSK-POS4-001 | Pós-Fase 4, pacote Q0: especificação, pesquisa (levantamento §6.15) e plano aprovado (fichas 49 a 54, decisões 101 a 106) | Pesquisa/Spike | EP001 | Producao, fechada |
| #81 | TSK-POS4-002 | Pós-Fase 4, pacotes Q1 e Q2: relatório v3 no molde da seção 5.5 do CTFL 4.0, camada de leitura dos verbetes com a curadoria e filtros de texto (decisões 103, 104, 108 e 115) | Desenvolvimento | FT004 | Producao, fechada |
| #82 | TSK-POS4-003 | Pós-Fase 4, pacotes Q3 e Q4: árvore de decisão por caso e barra de progresso, com a fumaça real (decisões 109 a 112) | Desenvolvimento | FT004 | Producao, fechada |
| #83 | TSK-POS4-004 | Pós-Fase 4: corridas 25, 26 e 27 em texto, sem mudar o agente, e a revisão às cegas da 27 (decisões 116, 120 a 123 e 129) | Testes | FT003 | Producao, fechada |
| #84 | TSK-DOC-013 | Painel do projeto por fase, glossário e citação do Projeto CHULETA (decisões 124, 125 e 128) | Documentacao | EP001 | Producao, fechada |
| #85 | TSK-F5-002 | Fase 5, pacotes F0 e F1: plano aprovado, leitura em código e lançador da noite (decisões 130 a 133) | Desenvolvimento | FT006 | Producao, fechada |
| #86 | TSK-F5-003 | Fase 5, pacote F2: protocolo versão 2, tutorial do integrante e sessões pela página publicada (decisões 131 e 134 a 137) | Testes | FT006 | Producao, fechada |
| #87 | TSK-F5-004 | Fase 5, pacotes F5 e F6: leitura, painel, relatório da fase e seções do TCC; fase concluída em 25/11/2026 (fichas 91 e 96, decisões 151 e 156) | Documentacao | FT006 | Producao, fechada |
| #88 | TSK-INS-001 | Instalador único, pacotes I0 e I1: plano aprovado, versoes.json e as peças sem rede (decisões 138 a 143) | Infraestrutura | EP001 | Producao, fechada |
| #89 | TSK-INS-002 | Instalador único, pacotes I2 e I3: Linux pelo WSL e consertos no install.py e no `_env_common.py` (decisões 147 e 148) | Infraestrutura | EP001 | Producao, fechada |
| #90 | TSK-DOC-014 | Revisão geral de 25/11/2026: fichas 92 a 98 e os ODS 9, 8 e 17 (decisões 152 a 159) | Documentacao | EP001 | Producao, fechada |
| #91 | TSK-POS4-005 | Pós-Fase 4, pacote Q7: seleção de cenários pelo Git, à espera da corrida curta da ficha 99 (decisões 152 e 163) | Desenvolvimento | EP001 | Testes em DEV |
| #92 | TSK-POS4-006 | Pós-Fase 4, pacote Q8: texto final do TCC e relatório da fase; Word e PDF pela decisão 168 (decisões 158 e 164 a 168) | Documentacao | EP001 | Fazendo |
| #93 | TSK-INS-003 | Instalador único, pacote I5: GitHub Actions em Windows, Ubuntu e macOS recém-criados (decisões 153 e 160 a 162) | Testes | EP001 | Testes em DEV |
| #94 | TSK-INS-004 | Instalador único, pacote I7: relatório e texto do que foi provado em cada sistema; I4 e I6 declarados como não testados (decisão 153) | Documentacao | EP001 | Fazendo |
| #95 | TSK-DOC-015 | Réplica dos commits de 07/11 a 25/11/2026 na pasta projeto/ deste repositório (decisão 84) | Deploy | EP001 | Fazendo |

Todos na Sprint 3 (Novembro). F4 continua de TSK-F4-017, DOC de TSK-DOC-012 e F5 de TSK-F5-001; TSK-POS4 abre o módulo da Pós-Fase 4, porque TSK-PF4 já é a Pré-Fase 4, e TSK-INS abre o do instalador único. A numeração começa no #79 porque o professor abriu #76 a #78 depois de 05/11. Os caminhos de evidência usam o prefixo `projeto/` e foram achados no disco antes de entrar nos cartões. Nenhum cartão cita nome de integrante da linha de base (decisão 154).

Como a lista foi montada:

- **Sem cartão novo para o Q5 e para o hub.** A revisão humana do Q5 fechou o #74, e o hub do Q6 levou o #73 a Testes em DEV, porque os dois cartões já descreviam esse trabalho.
- **Sem cartão novo para as corridas 28 e 28b e para as sessões das pessoas.** Elas ficaram no #75, que já era a sessão da linha de base manual com o grupo e a noite medida.
- **I4 e I6 sem cartão.** Estão declarados como não testados no #94 (decisão 153).

### 9.2 Cartões existentes mudados no mesmo dia

| Issue | ID | O que mudou |
|---|---|---|
| #67 | TSK-F4-013 (corridas 18c e 21c) | De Fazendo para Producao; fechada como concluída; nota de fechamento com o roadmap §2.16 e §2.17. |
| #68 | TSK-F4-014 (corrida 23) | De A Fazer para Producao; fechada como concluída; nota com o roadmap §2.18. |
| #69 | TSK-F4-015 (inéditos e corrida 24) | De A Fazer para Producao; fechada como concluída; nota com a decisão 100 e o roadmap §2.22. |
| #70 | TSK-DOC-010 (réplica de 05/11) | De Fazendo para Producao; fechada como concluída: os commits de 05/11 estão no main do orientador. |
| #72 | TSK-DOC-012 (entregável ao analista) | Do Backlog para Producao; fechada como concluída: atendido pela camada de leitura (decisões 103 e 115). |
| #74 | TSK-F4-017 (revisão humana) | Do Backlog para Producao; fechada como concluída: feita no Q5 (decisões 113, 114 e 117). O corpo foi corrigido pela decisão 166 e os dois critérios foram marcados, o segundo com o tempo de leitura como não medido. |
| #75 | TSK-F5-001 (sessões e noite medida) | Do Backlog para Producao; fechada como concluída: corrida 28b e sessões lidas em 24/11 (decisões 145, 146 e 149 a 151). |
| #19 | FT005 | De Testes em DEV para Producao; fechada como concluída: medido na Fase 5 (decisão 156). |
| #20 | FT006 | De Fazendo para Producao; fechada como concluída: Fase 5 concluída (ficha 96, decisão 156). |
| #71 | TSK-DOC-011 (Pós-Fase 4) | Do Backlog para Fazendo, aberta, com comentário que aponta os cartões TSK-POS4. |
| #73 | TSK-F4-016 (interface do analista) | Do Backlog para Testes em DEV, aberta: feita no hub do Q6; o trace na falha espera a corrida curta da ficha 99. |
| #60 | TSK-F4-010 | Critério 3 corrigido pela decisão 166: o relatório 1 foi respondido pelo analista de QA e colado pelo Eric, e a medida com revisor humano foi feita depois, no Q5. |
| #65 | TSK-F4-012 | Corpo e critério 1 corrigidos pela decisão 166, e a frase da medida passou a dizer que ela foi feita no Q5. |

Ficaram como estavam: #14 (EP001, Fazendo), #18 (FT004, Fazendo), #27 (TSK-DOC-001, Fazendo) e #28 (TSK-DOC-002, Fazendo). Nos nove cartões fechados nesta rodada, só o #74 teve os critérios marcados; as notas de fechamento dizem onde está cada leitura.

### 9.3 Status Report #12

Com o sim do Eric, um comentário no Status Report #12 (reunião de 27/11/2026), nas quatro seções do modelo do professor: status do projeto, em andamento, impedimentos e próximos passos. O corpo da issue, que é do professor, ficou intacto, e o comentário não cita nome de integrante. A issue continua aberta.

### 9.4 Estado do quadro ao fim (contagem por coluna no próprio quadro, 25/11/2026 à noite)

- No Status: 5 (Status Reports #9 a #13).
- Backlog, Refinamento, A Fazer, Merge e Testes em HOM: 0.
- Fazendo: 8 (#14, #18, #27, #28, #71, #92, #94, #95).
- Testes em DEV: 3 (#73, #91, #93).
- Producao: 75 (os 54 de antes, mais os 9 fechados e os 12 criados já fechados).

São 91 itens no quadro. As issues abertas no repositório são 23, conferidas pela busca de issues abertas e fechadas.

### 9.5 Falhas

Nenhum cartão foi recusado pelo GitHub, e a sessão do navegador interno ficou válida até o fim. O que deu errado:

- **Status que não pegou.** No #87, o primeiro clique em Producao não mudou o status; a conferência por JavaScript parou o lote, e o segundo clique resolveu.
- **Painel de projeto ausente.** No #91 ele não apareceu logo após a criação; recarregar a página resolveu, como nas rodadas anteriores.
- **Identificador velho.** Nos #72 e #74 o lote parou porque o identificador previsto do menu não existia mais; nada foi clicado fora do lugar.
- **Leitura do estado.** O estado lido do JSON da página deu "aberta" em todas as issues novas; a busca de issues fechadas confirmou #79 a #90 fechadas e #91 a #95 abertas.

### 9.6 Divergências e o que fica para o Eric

- **Réplica.** A sessão principal anotou que a cópia do orientador estava no commit de 05/11, mas o main do orientador já tinha as réplicas até 8f7b279e, feitas em 25/11. Faltam 9badcba8, f305dee1 e 35617a47 (#95). Os commits do principal foram lidos no arquivo `.git/logs/HEAD`, sem rodar git.
- **Issues do professor.** #76 (atendimento de 06/11), #77 (cota de Actions da organização esgotada) e #78 (apresentação em 04/12/2026, das 19h às 22h) estão abertas e não foram tocadas. O #64, de 04/11, aparece fechado.
- **Cartões abertos.** Fecham quando a corrida curta da ficha 99 for lida (#91 e #73), quando o Word e o PDF saírem (#92), quando a próxima execução do instalador for lida (#93 e #94) e quando o push dos três commits sair (#95).
- Nada foi commitado nem replicado; este registro é o único arquivo do repositório principal tocado por esta sessão.

<!-- ! Alteração de IA - Revisar: seção nova (26/11/2026) com o ajuste de encerramento do Kanban do orientador: 4 cartões criados (issues #96 a #99), 12 cartões existentes fechados ou comentados, o segundo comentário no Status Report #12 e o estado do quadro ao fim.
     ! Motivo: o Eric pediu o Kanban ajustado para o fechamento do projeto, e o quadro ainda tinha o Q7, a interface do analista, a réplica, a Pós-Fase 4 e as features abertas, sem cartão para o hub de 25 e 26/11; sem esta seção a próxima sessão não saberia o que já foi fechado nem por quê. A lista foi aprovada pelo Eric no quadro de perguntas, e o #71 seguiu a decisão 179, que saiu durante a execução. -->
## 10. Encerramento do projeto no Kanban (26/11/2026)

Pedido do Eric em 26/11/2026, repassado pela sessão principal: "Também atualizar o readme com o documento/versão final dele, além de ajustar o kanban". Levantamento, só leitura, no roadmap, no README e nas fichas 99 e 109 a 117 de `pendencias.md`, com as decisões 169 a 179. O Eric aprovou no quadro de perguntas: "Sim, aplicar tudo", "Sim, criar os 3", "Sim, em Fazendo" para o cartão da banca e "Sim, acrescentar" para o Status Report #12.

### 10.1 Os 4 cartões criados

| Issue | ID | Título | Tipo | Feature | Coluna |
|---|---|---|---|---|---|
| #96 | TSK-POS4-007 | Pós-Fase 4: o hub vira a central aberta pelo Cobaia.exe, com Início, Métricas e o botão de rodar os cenários (fichas 109 e 110, decisões 170 e 171) | Desenvolvimento | FT004 | Producao, fechada |
| #97 | TSK-POS4-008 | Pós-Fase 4: molde visual do hub em diagramas e a hora de cada etapa nas corridas do botão (fichas 113 e 114, decisões 175 e 176) | Desenvolvimento | FT004 | Producao, fechada |
| #98 | TSK-POS4-009 | Pós-Fase 4: molde aprovado, painel local aberto pelo hub e gráficos sem internet (fichas 115 e 116, decisões 177 e 178) | Desenvolvimento | EP001 | Producao, fechada |
| #99 | TSK-POS4-010 | Testes de campo para a banca (decisão 170, a especificar pelo Eric) | Testes | EP001 | Fazendo |

Todos na Sprint 3 (Novembro), e o módulo POS4 continua de TSK-POS4-006. O #99 tem só a decisão 170 como fonte: os commits de 26/11 falam em casos e interface para a banca, sem registro ainda no roadmap nem nas fichas.

### 10.2 Cartões existentes mudados no mesmo dia

| Issue | ID | O que mudou |
|---|---|---|
| #91 | TSK-POS4-005 (Q7) | De Testes em DEV para Producao; fechada; critério 2 marcado: a corrida curta rodou e foi lida em 25/11 (ficha 99), e a seleção parcial ainda não rodou de verdade. |
| #73 | TSK-F4-016 (interface do analista) | De Testes em DEV para Producao; fechada; os três critérios marcados: o hub do Q6 virou a central, e o trace na falha ficou provado na corrida curta. |
| #95 | TSK-DOC-015 (réplica) | De Fazendo para Producao; fechada; critério 2 marcado: as réplicas até 4c98bf72 estão no main do orientador, inclusive as de 26/11. |
| #18 | FT004 | De Fazendo para Producao; fechada: todas as tarefas da feature estão fechadas, e a nota diz que as duas pré-condições foram cumpridas, sem editar o corpo. |
| #15, #16, #17 | FT001 a FT003 | Já estavam em Producao; fechadas no encerramento, com os critérios já marcados. |
| #71 | TSK-DOC-011 (Pós-Fase 4) | De Fazendo para Producao; fechada pela decisão 179 (seção 10.3). |
| #92 | TSK-POS4-006 (Q8) | Continua em Fazendo; comentário: o Word e o PDF da versão 5 saem hoje (decisões 174 e 179), e a seção 1.1 tem o texto de um coautor (decisão 173). |
| #93 | TSK-INS-003 (I5) | Continua em Testes em DEV; comentário: a terceira execução ainda não foi lida. |
| #28 | TSK-DOC-002 (.docx do TCC) | Continua em Fazendo; comentário: a versão final é a 5 e sai hoje (decisões 174 e 179). |

Ficaram como estavam: #14 (EP001, Fazendo), #27 (TSK-DOC-001, Fazendo) e #94 (TSK-INS-004, Fazendo).

### 10.3 O que mudou durante a execução

- **O #71 foi fechado.** A ficha 117 estava aberta quando a lista foi ao quadro, e o #71 ia só ganhar um comentário. Durante a execução, a sessão do texto final fechou a ficha (decisão 179): a Pós-Fase 4 fechou em 26/11/2026, e o Word e o PDF saem no mesmo dia. A sessão principal tinha pedido para mover o cartão se o roadmap já desse a fase como concluída, e o roadmap passou a dizer isso.
- **Três comentários editados.** Os de #92, #93 e #28, publicados minutos antes com o prazo de 30/11 da decisão 172, foram editados para a decisão 179.

### 10.4 Status Report #12

Com o sim do Eric, um segundo comentário no Status Report #12 (reunião de 27/11/2026), com o que mudou em 26/11, ao lado do de 25/11. O corpo da issue, que é do professor, ficou intacto, e o comentário não cita nome de integrante.

### 10.5 Estado do quadro ao fim (contagem por coluna no próprio quadro, 26/11/2026 à tarde)

- No Status: 5 (Status Reports #9 a #13).
- Fazendo: 6 (#14, #27, #28, #92, #94, #99).
- Testes em DEV: 1 (#93).
- Producao: 83 (os 75 de 25/11, mais #18, #71, #73, #91, #95 e os três cartões novos fechados).
- Backlog, Refinamento, A Fazer, Merge e Testes em HOM: 0.

São 95 itens no quadro. As issues abertas no repositório são 16, conferidas pela busca de issues abertas.

### 10.6 Falhas

Nenhum cartão foi recusado pelo GitHub, e a sessão do navegador interno ficou válida até o fim. O que deu errado:

- **Área de transferência.** Em três cliques, no menu de status do #91 e do #95 e no fechamento do #95, a página do GitHub escreveu na área de transferência do Windows; o aplicativo avisou, e o status e o fechamento ficaram certos.
- **Caixas de critério desabilitadas.** Nas issues criadas pelo formulário, as caixas não aceitam clique; os critérios foram marcados pela edição do corpo, com conferência por JavaScript antes de salvar.

### 10.7 O que fica

- #92 e #28 fecham quando o Word e o PDF da versão 5 saírem.
- #93 e #94 fecham quando a terceira execução do instalador for lida e entrar no relatório, ou ficam com a segunda no texto, pela decisão 179.
- #99 depende do escopo dos testes de campo, que é do Eric.
- #14 (o épico) e #27 (a cópia e a sincronização) seguem até a última réplica.
- Nada foi commitado nem replicado; os commits do principal foram lidos no arquivo `.git/logs/HEAD`, sem rodar git; este registro é o único arquivo do repositório principal tocado por esta sessão.

<!-- ! Alteração de IA - Revisar: seção nova (28/11/2026) com o fechamento do Kanban do orientador e dos Status Reports: comentários nos Status Reports #12 e #13, 5 cartões fechados na coluna Producao (concluído), o #99 movido para Testes em DEV, o comentário no épico #14, os 2 cartões novos já fechados (issues #100 e #101) e o estado do quadro ao fim.
     ! Motivo: o Eric aprovou no quadro de perguntas a lista de `.superpowers/sdd/pos-fase-4/kanban-28-11.md` para o fechamento do projeto; sem esta seção a próxima sessão não saberia o que já foi fechado, por que os cartões novos são TSK-DOC-016 e 017 e não os 010 e 011 da lista (esses IDs já eram das issues #70 e #71), nem como o quadro ficou. -->
## 11. Fechamento do Kanban e dos Status Reports (28/11/2026)

Pedido do Eric em 28/11/2026, repassado pela sessão principal, com a lista e os textos em `.superpowers/sdd/pos-fase-4/kanban-28-11.md`. As respostas dele no quadro de perguntas: "#12 de hoje e #13 final", "Publicar os dois", "Criar dois, já fechados" e "Push feito". Cada comentário e cada nota saiu palavra por palavra do arquivo: antes de publicar, a soma SHA-256 do campo no navegador foi comparada com a do texto lido do arquivo por script, e só se publicou com as duas iguais. A coluna Producao é a de concluído.

### 11.1 Status Reports

- **#12** (reunião de 27/11/2026): terceiro comentário, a atualização de 27/11 (o TCC na versão 7, com o que mudou nas versões 6 e 7; a coletânea de erros sorteados; `docs/` no estado final; o roteiro de arguição). Segue aberto.
- **#13** (o Status Report final): comentário com o status do projeto (o resultado central da Fase 5, o TCC na versão 7, os ODS, o hub como central), o que está em andamento, os impedimentos e a apresentação de 04/12/2026. Segue aberto.

O corpo das duas issues, que é do professor, ficou intacto, e nenhum comentário cita nome de integrante.

### 11.2 Os 5 cartões fechados em Producao, cada um com a sua nota

| Issue | ID | Coluna antes | O que a nota de fechamento diz |
|---|---|---|---|
| #92 | TSK-POS4-006 (Q8) | Fazendo | O texto final saiu em Word e PDF nas versões 5, 6 e 7; a final é a 7, conferida sem marcação de IA. |
| #28 | TSK-DOC-002 (.docx do TCC) | Fazendo | A versão final, no template ABNT da disciplina, está em `TCC/`, com o PDF ao lado. |
| #93 | TSK-INS-003 (I5) | Testes em DEV | As execuções do GitHub Actions foram lidas; o resumo está na FT008 e no relatório do instalador. |
| #94 | TSK-INS-004 (I7) | Fazendo | O relatório do instalador e o texto do TCC dizem o que cada sistema provou, com a limitação e o trabalho futuro. |
| #27 | TSK-DOC-001 (cópia e sincronização) | Fazendo | A pasta `projeto/` está em dia até o commit da coletânea (28/11/2026), replicada commit a commit. |

### 11.3 Os que seguem abertos

- **#99** (TSK-POS4-010): de Fazendo para Testes em DEV, com o comentário da coletânea (64 cartas, `coletanea.py`, feature FT007); vai para Producao depois da rodada de 5 casos com o modelo pelo botão do hub. O título continua "Testes de campo para a banca (decisão 170, a especificar pelo Eric)", porque a lista não pedia mudança nele.
- **#14** (épico EP001): continua em Fazendo, aberto, com o comentário de que fica aberto até a rodada da coletânea com o modelo (#99).

### 11.4 Os 2 cartões criados, já fechados em Producao

| Issue | ID | Título | Tipo | Feature | Sprint |
|---|---|---|---|---|---|
| #100 | TSK-DOC-016 | Versões 6 e 7 do documento do TCC | Documentacao | EP001 | Sprint 3 (Novembro) |
| #101 | TSK-DOC-017 | Atualização final do repositório da disciplina | Documentacao | EP001 | Sprint 3 (Novembro) |

A descrição e o critério de aceite saíram do arquivo da lista, com a primeira letra em maiúscula, porque no formulário o texto abre o campo, e com o critério já marcado. Antes de marcar os critérios, três conferências:

- Os dois arquivos da versão 7 (`TCC_v7_20261127.docx` e `.pdf`) estão em `TCC/` do clone.
- O passo "Verificar estrutura de docs" do `.github/workflows/ci.yml` rodou na pasta do clone e imprimiu "Documentacao OK" (1 épico e 8 features).
- A página de commits do GitHub mostrou no topo do main, nessa ordem, 1ea858c ("Coletânea de erros sorteados para a banca"), 57b3cc6 e 8da9c7a ("Atualização final: docs/ no estado final, README e TCC v7").

### 11.5 O que não bateu com a lista

- **IDs dos cartões novos.** A lista dizia que o próximo TSK-DOC livre era o 010, porque "o registro do Kanban vai até TSK-DOC-009". No GitHub, a busca por TSK-DOC achou de 001 a 015, e o 010 e o 011 são o #70 e o #71 (seção 8 deste registro). Os dois cartões saíram como TSK-DOC-016 e TSK-DOC-017, com o título e o texto da lista; a busca por "TSK-DOC-016" e por "TSK-DOC-017" não achou nada antes da criação.
- **Área de transferência.** No clique em "Comment" do #13, a página do GitHub escreveu na área de transferência do Windows, e o aplicativo avisou; o comentário saiu certo.

### 11.6 Estado do quadro ao fim (contagem por coluna no próprio quadro, 28/11/2026)

- No Status: 5 (Status Reports #9 a #13).
- Fazendo: 1 (#14).
- Testes em DEV: 1 (#99).
- Producao: 90 (os 83 de 26/11, mais #27, #28, #92, #93, #94, #100 e #101).
- Backlog, Refinamento, A Fazer, Merge e Testes em HOM: 0.

São 97 itens no quadro. As issues abertas no repositório são 11 (#1, #9 a #14, #76, #77, #78 e #99), conferidas pela busca de issues abertas: as 16 de 26/11 menos as 5 fechadas hoje.

### 11.7 O que fica

- O #99 vai para Producao, e o épico #14 pode fechar, depois da rodada de 5 casos da coletânea com o modelo, pelo botão do hub.
- Os Status Reports #9 a #13 seguem abertos, como estavam.
- Nada foi commitado nem replicado, e nenhum comando git rodou. No repositório principal, esta sessão tocou só este registro; no clone, só leu arquivos (o `ci.yml`, o modelo `task.yml` e a pasta `TCC/`).
