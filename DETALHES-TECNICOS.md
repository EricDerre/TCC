<!-- ! Alteração de IA - Revisar: (05/11/2026) arquivo novo com a parte técnica que saiu do README: arquitetura, instalação em detalhe, os sistemas de teste, cada script e os valores de cada rodada. As seções vieram inteiras, com as tags antigas de cada trecho, e as tabelas de script com células enormes foram quebradas em partes.
     ! Motivo: o Eric pediu (05/11/2026) que as questões mais técnicas, com o dado em si, como o peso de k e os valores específicos de cada rodada, ficassem num documento à parte do README, para a página principal ficar legível; fica na raiz para os links relativos continuarem valendo. -->
<!-- ! Alteração de IA - Revisar: documento inteiro gerado por IA (arquitetura, instalação,
     uso, decisões técnicas e problemas conhecidos do ambiente cobaia).
     ! Motivo: o repositório não tinha nenhuma documentação; quem clonasse não teria como
     saber que o CobaiaFront depende das extensões mbstring/output_buffering do PHP, que o
     banco é compartilhado entre os dois alvos, nem quais bugs foram deixados de propósito.
     Cada afirmação técnica aqui foi verificada executando, não deduzida do código. -->
<!-- ! Alteração de IA - Revisar: (26/10/2026) 4 trecho(s) corrigido(s) por script no fechamento da Pré-Fase 4, depois da revisão deste documento por um revisor (frases desatualizadas, contradições entre seções, números de decisão e de ficha, texto sem travessão nem seta); a lista com o trecho antigo, o novo e o motivo de cada um está em `Documentacao/memorial/5-metodo-e-ferramental/dados/revisao-pre-fase-4-2026-10-26.json`.
     ! Motivo: o fechamento (P7) previa um revisor por documento de texto; as correções entram declaradas, como as das sínteses da pesquisa, para o texto continuar rastreável. -->
<!-- ! Alteração de IA - Revisar: revisão de 30/09/2026 a pedido do Eric: cabeçalho novo (nome do projeto, selos, resumo,
     estado por fase e resultado principal, mapa da documentação), seções de contribuição, citação, licença e autores,
     índice regerado a partir dos títulos, títulos sem travessão, e todos os travessões e setas do texto corrido trocados
     por vírgula, dois-pontos ou palavras (blocos de código, comandos e diagramas ficaram como estavam).
     ! Motivo: o README descrevia só o ambiente cobaia e ainda dizia que a bateria da Fase 3 estava por rodar e que a Fase 4
     era o próximo passo sem nada antes; o repositório passou a ter os padrões de comunidade do GitHub (código de conduta,
     guia de contribuição, licença, política de segurança, modelos de issue e de pull request) e o Eric pediu tom mais sério,
     sem travessões e setas, mantendo a árvore do repositório e o restante do conteúdo. -->
# Detalhes técnicos

A parte técnica do projeto: como cada peça funciona, cada script e os valores de cada rodada. Para entender o projeto e ver os resultados em figuras, comece pelo [README](README.md); os números exatos de cada figura estão em [Dados das figuras](Documentacao/figuras/dados-das-figuras.md).

## Índice

- [Estado e valores de cada rodada](#estado-e-valores-de-cada-rodada)
- [Mapa da documentação](#mapa-da-documentação)
- [Por que dois alvos](#por-que-dois-alvos)
- [Arquitetura](#arquitetura)
- [Stack técnica](#stack-técnica)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Instalação em detalhe](#instalação-em-detalhe)
- [Navegador recomendado para o agente](#navegador-recomendado-para-o-agente)
- [CobaiaFront em detalhe](#cobaiafront-em-detalhe)
- [CobaiaAPI em detalhe](#cobaiaapi-em-detalhe)
- [AgenteCore: experimentos com os modelos locais](#agentecore-experimentos-com-os-modelos-locais)
- [Ferramentas de apoio ao trabalho com IA (`ferramentas/`)](#ferramentas-de-apoio-ao-trabalho-com-ia-ferramentas)
- [Memória do Claude Code entre máquinas](#memória-do-claude-code-entre-máquinas)
- [Testes e lint](#testes-e-lint)
- [O que é versionado e por quê](#o-que-é-versionado-e-por-quê)
- [Decisões técnicas e problemas resolvidos](#decisões-técnicas-e-problemas-resolvidos)
- [Problemas conhecidos (deixados de propósito)](#problemas-conhecidos-deixados-de-propósito)
- [Segurança](#segurança)
- [Troubleshooting](#troubleshooting)

## Estado e valores de cada rodada

### Fases

<!-- ! Alteração de IA - Revisar: (10/11/2026, tarde) a linha da Pós-Fase 4 e o item da avaliação da trilha passaram a dizer que quase todos os relatórios foram lidos por um analista e que o tempo não foi medido; a linha ganhou a curadoria das leituras.
     ! Motivo: o texto da manhã dizia que o revisor tinha sido o Eric; ele declarou que passou os relatórios a um analista (decisão 114), e a curadoria foi aplicada (decisão 115). -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, Pós-Fase 4, pacote Q5) a linha da Pós-Fase 4 diz que o Q5 também está feito, e o item da avaliação da trilha, abaixo, que a medida com revisor humano foi feita.
     ! Motivo: o pacote Q5 fez a medida que estava em aberto pela decisão 95 (ficha 40, opção b, decisão 113); sem as frases, a tabela pararia no Q4 e o item diria que a medida ainda está por fazer. -->
<!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q4) a linha da Pós-Fase 4 diz que o Q4 também está feito.
     ! Motivo: o pacote Q4 entregou a barra de progresso e o protótipo da seleção pelo diff do Git; sem a frase, a tabela pararia no Q3. -->
<!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q3) a linha da Pós-Fase 4 diz que o Q3 também está feito.
     ! Motivo: o pacote Q3 gerou a árvore de decisão de cada caso das corridas vigentes; sem a frase, a tabela pararia no Q2. -->
<!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q2) a linha da Pós-Fase 4 diz o que a fase entrega e que os pacotes Q1 e Q2 estão feitos.
     ! Motivo: a linha ainda dizia "Não iniciada" com o texto da decisão 94; a fase foi especificada e planejada em 07/11/2026 (decisões 101 a 106) e dois pacotes já saíram. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, fechamento da Fase 5) a linha da Fase 5 passou de "Não iniciada" a "Concluída", e o item do documento do TCC, mais abaixo, diz que a fonte já traz a Fase 5.
     ! Motivo: a fase foi medida em 18 e 24/11/2026 e fechada em 25/11/2026 (decisão 156); a tabela ainda a dava como não iniciada. O número vem de `resultados_alvo/fase5/medicao.json`, lido por script. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026) a linha da Pós-Fase 4 da tabela abaixo passou de "Em andamento desde 07/11/2026" a "Concluída em 26/11/2026 (decisão 179)"; o resto da célula não mudou.
     ! Motivo: a fase foi fechada em 26/11/2026 pela decisão 179, e o README e o roadmap já a davam como concluída; esta tabela dizia o contrário. -->
| Fase | O que é | Estado |
|---|---|---|
| 1 | Ambiente e sistemas cobaia | Concluída |
| 2-A | Prompts sem documentação, seis modelos, máquina de desenvolvimento | Concluída |
| 2-B | Biblioteca de documentação escrita à mão, seis condições, máquina-alvo | Concluída |
| 3 | Biblioteca gerida pelo próprio modelo, quatro modelos, três épocas | Concluída em 15/09/2026 |
| 3-B | Pontes de versão, casos inéditos, troca cruzada e sondas | Concluída em 01/10/2026 |
| Pré-Fase 4 | Pesquisa antes da Fase 4: modelos grandes lendo os pesos do disco (repositório colibri), atlas visual das competências e raciocínio aberto | Concluída em 26/10/2026 (relatório fechado; parte B da pesquisa integrada; especificação da trilha aprovada; corrida 13 cancelada) |
| 4 | O agente na tela: interceptação, poda da árvore de acessibilidade, cura de seletor, biblioteca em produção e trilha aberta | Concluída em 06/11/2026: pacotes P0 a P8 e corridas 16 a 24 ([relatório da fase](Documentacao/memorial/3-resultados-e-analises/fase-4-relatorio.md); regra R2 cumprida na corrida 18d, no limite exato, decisões 97 e 98; medida com revisor humano em aberto, decisão 95) |
| Pós-Fase 4 | O que chega ao analista: relatório por caso no molde do relatório de defeitos da seção 5.5 do CTFL 4.0, camada de leitura dos verbetes, filtros determinísticos de prolixidade e objetividade, árvore de decisão e barra de progresso antes da Fase 5; hub central e integração com o Git depois dela (decisões 94 e 101 a 106) | Concluída em 26/11/2026 (decisão 179), depois de aberta em 07/11/2026: Q1 (relatório v3 e camada de leitura) e Q2 (filtros de texto, `filtros_de_texto.py`) feitos em 07/11/2026; Q3 (árvore de decisão por caso, `arvore_de_decisao.py`) e Q4 (barra de progresso, `progresso.py`, e protótipo da seleção pelo diff do Git, `impacto_git.py`) feitos em 08/11/2026; Q5 (a sessão de revisão dos 36 relatórios v3 com a árvore da corrida 24, lidos quase todos por um analista a quem o Eric passou os relatórios, `revisao_v3.py`, `sessao_revisao.py --perfil v3` e `avaliar_fase4.py --revisao_v3`) e a curadoria das 39 leituras dos verbetes (`ferramentas/curadoria_leituras.py`) feitos em 10/11/2026; Q6 (o hub central, uma página local de revisão: `hub.py`, `hub_dados.py`, `hub_revisao.py`, `hub_pagina.py` e `testar_hub.py`; o trace do Playwright só na falha, `--trace-na-falha`) e Q7 (a seleção pelo Git ligada ao executor e ao hub: `--selecao git` no modo `cenarios`, `impacto_git.py --decidir`, `--conferir` e `--conferir-historico`) feitos em 25/11/2026 |
| 5 | Medição de valor (tempo de reparo e sucesso da tarefa) | Concluída em 25/11/2026: o agente medido na corrida 28b, a frio, e três sessões de pessoas pela página; o agente reparou mais rápido nos dez cenários, 66,3 s contra 219,7 s na média ([relatório da fase](Documentacao/memorial/3-resultados-e-analises/fase-5-relatorio.md)) |

### Resultado principal

**Decisão 52, 22/09/2026:**

- Pela regra fixada antes da bateria, o modelo padrão do agente é o `qwen2.5:7b` com a biblioteca no estado L1, a primeira época escrita por ele, curada em 29/09/2026 e guardada em `Programacao/AgenteCore/biblioteca_producao/`.
- O comparativo com o `qwen2.5-coder:7b`, os 36 casos inéditos, a curadoria, o experimento do recuperador, a ablação base × instruct e as cinco rodadas de pesquisa bibliográfica estão no [painel do projeto](https://claude.ai/artifact/LhXeAccx5NMk1HprycHApN), com uma aba por tópico.
- Uma cópia do painel fica em `Documentacao/dashboard/painel-do-projeto.html`.
- Os números citados neste documento vêm dos registros em `resultados_alvo/` e do Memorial.

<!-- ! Alteração de IA - Revisar: (26/10/2026) o parágrafo de estado e a linha da Pré-Fase 4 na tabela de fases passaram a "concluída".
     ! Motivo: a Pré-Fase 4 fechou em 26/10/2026 (relatório fechado, parte B da pesquisa integrada, especificação da trilha aprovada, decisões 75 a 78); o README dizia "em andamento desde 01/10". -->
<!-- ! Alteração de IA - Revisar: (03/11/2026, Fase 4, pacote P5) o parágrafo de estado ganhou o pacote P5 pronto (biblioteca em produção e ciclo de correção) e a corrida 20 à espera do sim do Eric.
     ! Motivo: o parágrafo dizia "próximo pacote: P5"; o P5 foi feito em 03/11 e o README é a porta de entrada do repositório. -->
<!-- ! Alteração de IA - Revisar: (01/11/2026, noite, Fase 4, pacote P4) o parágrafo de estado ganhou o pacote P4 pronto e a corrida 19 feita, com os números de `resultados_alvo/fase4/cura.json` (blocos `tb_f4_cura_resumo`), e o próximo pacote passou a ser o P5.
     ! Motivo: o parágrafo dizia "próximo pacote: P4"; a cura de seletor foi feita e medida em 01/11 à noite, e o README é a porta de entrada do repositório. -->
<!-- ! Alteração de IA - Revisar: (27/10/2026, Fase 4, pacote P3) o parágrafo de estado e a linha da Fase 4 na tabela de fases passaram de "em planejamento" para "em andamento", com os pacotes prontos e as corridas com modelo por rodar; em 28/10/2026 os dois ganharam a corrida 16 feita (calibração do selo, 27/10 à noite).
     ! Motivo: o plano da Fase 4 foi aprovado em 26/10 (decisão 79) e os pacotes P0 a P3 ficaram prontos entre 26 e 27/10; o README ainda dizia que a fase estava em planejamento. A corrida 16 rodou em 27/10 (20:46 a 23:54) e gravou `limiares.json`; sem a atualização o README diria que ela ainda esperava o sim do Eric. Em 01/11/2026 a corrida 18 rodou e não cumpriu a regra R2 (o caso ao vivo volta para revisão, ficha 37); o README passou a dizer isso. -->
<!-- ! Alteração de IA - Revisar: (04/11/2026, Fase 4, pacote P6) o parágrafo de estado ganhou o pacote P6 pronto (os cenários da Fase 5 e o protocolo da linha de base manual) e a corrida 21 à espera da promoção do lote da corrida 20; a data do parágrafo passou a 04/11/2026.
     ! Motivo: o parágrafo dizia "próximo pacote: P6"; o P6 foi feito em 04/11 e o README é a porta de entrada do repositório. -->
<!-- ! Alteração de IA - Revisar: (04/11/2026 à noite, Fase 4, pacote P7) o parágrafo de estado ganhou o pacote P7 pronto (a avaliação da própria trilha) e a corrida 22 à espera do sim do Eric.
     ! Motivo: o parágrafo dizia "próximo pacote: P7"; o P7 foi feito na mesma noite e o README é a porta de entrada do repositório. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) o parágrafo de estado ganhou a corrida 22 feita; as linhas de `avaliar_fase4.py` e `testar_fase4.py` ganharam os relatórios da sessão de revisão, o sinal por gatilho e a contagem de testes.
     ! Motivo: a corrida rodou na noite de 04 para 05/11 e a leitura achou cinco defeitos do P7, consertados com teste; o README é a porta de entrada do repositório. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, pacote P8) o parágrafo de estado foi reescrito com a Fase 4 concluída, a linha da Fase 4 na tabela também, e entraram o relatório da fase na lista de documentos, `testar_sessao_revisao.py` nos testes e o `--colar` pela leitura vigente na linha de `avaliar_fase4.py`.
     ! Motivo: a fase fechou com o relatório; o parágrafo contava pacote por pacote e dizia que a fase estava em andamento. O detalhe de cada corrida está no relatório, no roadmap e no painel. Números de `resultados_alvo/fase4/*.json`, lidos por script. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, pacote P8) 9 trecho(s) corrigido(s) por script no fechamento da Fase 4, depois da revisão deste documento por um revisor; a lista com o trecho antigo, o novo e o motivo de cada um está em `Documentacao/memorial/5-metodo-e-ferramental/dados/revisao-fase-4-2026-11-05.json`.
     ! Motivo: o plano aprovado (P8) prevê um revisor por documento de texto; as correções entram declaradas, para o texto continuar rastreável. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, depois do P8) o parágrafo de estado e a linha da Fase 4 na tabela de fases passaram a dizer que as fichas 42 a 45 foram respondidas e que faltam corridas antes da Fase 5.
     ! Motivo: o README dizia que as fichas estavam abertas e a fase concluída; as decisões 90 a 92 pedem as corridas 18c, 21c, 23 e 24 antes da Fase 5. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) "Resultado principal" e "Estado em 05/11/2026" viraram subseções com listas, um assunto por item.
     ! Motivo: o Eric reclamou (05/11/2026) que os assuntos mais novos estavam sem formatação e poluíam a leitura; os dois blocos eram parágrafos corridos de 10 linhas. Nenhum fato foi tirado. -->
<!-- ! Alteração de IA - Revisar: (06/11/2026) a tabela de fases, o estado e o que a Fase 4 mediu ganham a corrida 24, e a Fase 4 passa a concluída.
     ! Motivo: era a última pendência da fase. Números de `ineditos.json`, lidos por script. -->
<!-- ! Alteração de IA - Revisar: (06/11/2026, decisões 97 a 99) a tabela de fases, o estado e o que a Fase 4 mediu passam às corridas 18d, 21d e 18e, com a regra R2 pelos casos que a tela perde.
     ! Motivo: a regra fechou com os sinais novos da busca, e a corrida seguinte da fila é a 24. Números de `tela_v4.json`, `tela_ineditos.json` e `cenarios_v4.json`, lidos por script. -->
<!-- ! Alteração de IA - Revisar: (06/11/2026, decisão 98) a tabela de fases e o resumo do diagnóstico na tela citam as corridas que faltam e a regra R2 pelos casos que a tela perde.
     ! Motivo: a tabela ainda dizia que só faltava a corrida 24, e a leitura da regra mudou antes da corrida 18d. Números dos campos `b` e `c` de `tela_v3.json`. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) o retrato do estado passa de 06/11 para 25/11/2026: entram a Pós-Fase 4 e a Fase 5, e sai o bloco "O que falta antes da Fase 5".
     ! Motivo: o bloco parava no fechamento da Fase 4 e ainda dizia que faltava encurtar o prompt, repetir as corridas 18 e 21 e rodar o experimento da decisão 55 e os inéditos, tudo feito em 05 e 06/11/2026. -->
### Estado em 25/11/2026

- Fases 1, 2-A, 2-B, 3 e 3-B concluídas.
- Pré-Fase 4, uma pausa de pesquisa antes do agente na tela, concluída em 26/10 (decisões 75 a 78).
- Fase 4, o agente na tela, com os pacotes P0 a P8 feitos em 05/11, as corridas 18d, 21d, 18e e 24 em 06/11 e o [relatório da fase](Documentacao/memorial/3-resultados-e-analises/fase-4-relatorio.md).
- O agente lê a tela, diagnostica, cura localizador em código, propõe acréscimos à biblioteca atrás de validação e grava uma trilha aberta de cada passo.

#### O que a Fase 4 mediu

- Reprodução: a tela reproduz 37 dos 72 casos de avaliação.
- Diagnóstico na tela: 32 acertos de 37 na tela e 30 no caso escrito (corrida 18d, com os sinais novos da busca, decisão 97), mesmo rótulo em 28. A tela perde 3 casos e ganha 5; o limite é de 3 perdidos, e a regra R2 fecha sem folga (decisão 98; pela soma dos dois lados, 8). O verbete certo chega em 36 de 37, e com ele são 32 acertos de 36. Nos 25 inéditos, que a busca nunca viu (corrida 18e): 22 na tela e 18 no caso escrito, com a tela perdendo 0 e ganhando 4.
- Biblioteca final em casos inéditos (corrida 24, em texto): 25 de 36 (69,4%; Wilson 95% de 53,1 a 82,0), contra 31 de 36 nos casos de avaliação, que não são os mesmos. Com o verbete certo, 18 de 20; sem ele, 7 de 16.
- Cura de localizador: 160 de 160 quebras armadas curadas em código.
- Ensaio dos dez cenários, com uma repetição por cenário: 10 de 10 com Task Success (Wilson 95% de 72,2 a 100,0%; a rodada anterior deu 9 de 10, antes de um conserto na cura) e MTTR médio de 74,0 s com o prompt dentro do limite e os sinais novos da busca (72,5 s na corrida anterior; 105,2 s antes do corte), sem linha de base manual ainda.
- Experimento dos itens da decisão 55, nos 90 casos: 70 acertos com o exemplar e 67 com os rótulos em palavras, contra 68 na corrida 16, sem se separar do acaso (decisão 91).
<!-- ! Alteração de IA - Revisar: (10/11/2026, depois das fichas 62 e 63) o item da avaliação da trilha passou a dizer que os 36 relatórios foram lidos por um analista de QA da empresa.
     ! Motivo: o Eric declarou no quadro quem é o analista e que as 36 respostas são dele (decisão 117, que fecha a ficha 62); o item dizia 35 de 36 e que faltava declarar quem ele é. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) a medida com revisor humano passou a em aberto (decisão 95), e a tabela das fases ganhou a Pós-Fase 4 (decisão 94).
     ! Motivo: o Eric pediu "em aberto" nesta data; o texto dizia limitação declarada, sem nova sessão. -->
- Avaliação da trilha: a medida com revisor humano da especificação da trilha foi feita em parte em 09 e 10/11/2026, no pacote Q5 da Pós-Fase 4: os 36 relatórios lidos por um analista de QA da empresa, a quem o Eric passou os relatórios (fichas 40 e 62, decisões 113, 114 e 117; leitura em `resultados_alvo/fase4/leitura_revisao_v3.md`). Ficaram medidas a adesão, a localização do erro e a utilidade; o tempo até a decisão não, e é um leitor só.

#### O que veio depois da Fase 4

- As corridas que as fichas 42 a 46 acrescentaram ao plano (18c, 18d, 18e, 21c, 21d, 23 e 24) rodaram em 05 e 06/11, e os números acima já são os delas.
- A Pós-Fase 4 refez o que o agente entrega a quem revisa (relatório por caso, árvore de decisão, barra de progresso, hub de revisão e seleção de cenários pelo Git) e rodou três experimentos em texto, as corridas 25, 26 e 27, todos dentro do ruído: o agente não mudou ([relatório da fase](Documentacao/memorial/3-resultados-e-analises/pos-fase-4-relatorio.md)).
- A Fase 5 mediu o agente contra três integrantes do grupo nos dez cenários: 66,3 s contra 219,7 s na média, com o agente mais rápido nos dez; o veredito do Task Success depende da sessão de um integrante (decisão 151; [relatório da fase](Documentacao/memorial/3-resultados-e-analises/fase-5-relatorio.md)).

#### Modelo padrão e onde ver os números

- O modelo padrão continua o `qwen2.5:7b` com a biblioteca L1 curada, por acréscimo validado (decisão 52).
- Números, gráficos e a leitura de cada resultado estão no [painel do projeto](https://claude.ai/artifact/LhXeAccx5NMk1HprycHApN).

<!-- ! Alteração de IA - Revisar: a lista abaixo ganhou o item da cópia no repositório da disciplina (22/10/2026, decisão 72).
     ! Motivo: o orientador passou a acompanhar o TCC por um repositório próprio, e quem lê este README precisa saber que aquele é cópia, que este é o principal e qual script mantém os dois iguais. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) a lista abaixo ganhou o item do documento do TCC: a fonte em Markdown e o .docx da versão 2.
     ! Motivo: o README não citava o documento desde a versão 1, de 03/11/2026; quem chegava ao repositório por esta lista achava o projeto de pesquisa, mas não o texto do TCC. O Eric disse sim ao acréscimo em 05/11/2026. -->
## Mapa da documentação

- [Painel do projeto](https://claude.ai/artifact/LhXeAccx5NMk1HprycHApN): estado por fase, pendências, roadmap e os resultados, numa página só; gerado por `ferramentas/gerar_dashboard.py`.
- [Memorial de Desenvolvimento](Documentacao/Memorial%20de%20Desenvolvimento.md): índice de tudo o que foi decidido, pesquisado, medido e analisado, em `Documentacao/memorial/` (decisões numeradas, levantamentos bibliográficos com afirmações verificadas, relatórios por fase, análise decisória, método e ferramental).
- [Roadmap](Documentacao/memorial/roadmap.md) e [pendências](Documentacao/memorial/pendencias.md): o que falta rodar e as decisões, em fichas.
- [Relatório da Fase 4](Documentacao/memorial/3-resultados-e-analises/fase-4-relatorio.md): o agente na tela, corrida a corrida, as regras R1 a R8, as limitações declaradas e o que o documento do TCC precisa carregar.
- [Projeto de pesquisa (ABNT NBR 15287)](Documentacao/Projeto%20de%20Pesquisa%20-%20ABNT%2015287_2025%20-%20V3.md) e o PDF beta gerado a partir dele.
<!-- ! Alteração de IA - Revisar: (26/11/2026, fechamento da Pós-Fase 4) o item do documento do TCC passa a dizer que o texto final está na fonte em Markdown, que o Word e o PDF da versão 5 ainda não foram gerados e o que são os dois Word de 05/11/2026.
     ! Motivo: o item dizia que o texto estava por atualizar e à espera dos números das corridas 18c, 21c, 23 e 24, que entraram na fonte em 25/11/2026, e que o Word sairia com o pacote Q8; a Pós-Fase 4 fechou em 26/11/2026 antes da geração (decisão 179), e existe agora um `TCC_v4_20261105.docx` que não é a versão oficial (decisões 173 e 174). -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, versão 5 do documento do TCC) o item do documento do TCC passa a apontar para o Word e o PDF da versão 5, com o registro da conferência.
     ! Motivo: o item dizia que o Word e o PDF da versão 5 ainda não tinham sido gerados; eles saíram em 26/11/2026 (decisões 179 e 185). -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6 do documento do TCC) o documento do TCC passa a apontar para a versão 6.
     ! Motivo: decisão 189: o Word e o PDF da versão 6 saíram em 27/11/2026, com o capítulo 6 reorganizado, o texto sem depender de citações internas, os Apêndices C e D e as duas subseções novas da Fundamentação; a página apontava para a versão 5. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 192) o documento do TCC passa a apontar para a versão 7, e a 6 fica como versão anterior, com o registro da conferência de cada uma.
     ! Motivo: o Word e o PDF da versão 7 saíram em 27/11/2026, com as páginas de Hammoudi (2016) e de Faceli et al. (2025) conferidas nas fontes (decisão 191); a página apontava para a versão 6. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, decisões 198 a 207) o documento do TCC passa a apontar para a versão 8, e a 7 fica como versão anterior.
     ! Motivo: o Word e o PDF da versão 8 saíram em 01/12/2026, depois da revisão final do documento; a página apontava para a versão 7. -->
- [Documento do TCC (ABNT NBR 14724)](Documentacao/TCC%20-%20ABNT%2014724%20-%20V1.md): a versão final é a 8, de 01/12/2026, em [Word](Documentacao/TCC_v8_20261201.docx) e em [PDF](Documentacao/TCC_v8_20261201.pdf), com 144 páginas; ela é a 7 depois da revisão final, com o texto mais curto, as datas de dia fora do corpo, as normas em vigor e as correções conferidas contra as fontes ([registro da revisão](Documentacao/memorial/5-metodo-e-ferramental/revisao-final-do-tcc.md)). A 7, de 27/11/2026, está em [PDF](Documentacao/TCC_v7_20261127.pdf), com 142 páginas; ela é a 6 com as páginas de Hammoudi (2016) e de Faceli et al. (2025) conferidas nas fontes. A 6, de 27/11/2026, está em [PDF](Documentacao/TCC_v6_20261127.pdf), e a 5, de 26/11/2026, em [PDF](Documentacao/TCC_v5_20261126.pdf), anterior à reorganização do capítulo 6. Os dois arquivos de cada versão saem da fonte em Markdown por `ferramentas/gerar_tcc_docx.py`, no molde do orientador, e por `ferramentas/tcc_docx_para_pdf.py`, e foram conferidos por `ferramentas/conferir_entrega_tcc.py`, que não achou marcação de IA em nenhum dos dois ([registro da versão 7](Documentacao/memorial/5-metodo-e-ferramental/dados/conferencia-entrega-tcc-20261127-v7.json); [da versão 6](Documentacao/memorial/5-metodo-e-ferramental/dados/conferencia-entrega-tcc-20261127.json)). A versão 5 traz a Fase 4 pelas leituras vigentes, a Fase 5 (seção 6.8), a Pós-Fase 4 e o instalador. O [.docx da versão 3](Documentacao/TCC_v3_20261105.docx), de 05/11/2026, é o texto provisório anterior; o `TCC_v4_20261105.docx` é o Word que um coautor entregou sobre a versão 3, com a seção 1.1 que já está na versão 5, e não é a versão oficial (decisões 173 e 174). O nome do arquivo-fonte fica "V1" em todas as versões, porque o gerador lê esse caminho.
- Registros oficiais das baterias em `Programacao/AgenteCore/experimentos/resultados_alvo/` (JSON, logs, gráficos e relatórios navegáveis).
- Cópia no repositório da disciplina, a pedido do orientador: [unicid-projeto-software-2026-2/squad-24-projeto](https://github.com/unicid-projeto-software-2026-2/squad-24-projeto) (privado, acesso pela organização da disciplina), com este repositório, sem a `.claude/` nem a `.venv` da CobaiaAPI, na subpasta `projeto/`, mantida por `ferramentas/sincronizar_orientador.py`, e o épico, as features e os requisitos no modelo do orientador em `docs/`; este repositório é o principal e toda alteração sai primeiro aqui (decisão 72).

## Por que dois alvos

O núcleo da pesquisa é detectar **Contract Drift** (deriva de contrato) na
fronteira de integração Front-to-Back. Um site PHP+MySQL clássico, que
renderiza tudo no servidor, não tem essa fronteira, não há nenhuma
requisição JSON pra interceptar. Por isso o ambiente cobaia tem **dois
alvos**, deliberadamente separados:

| Alvo | O quê | Serve pra testar |
|---|---|---|
<!-- ! Alteração de IA - Revisar: (01/11/2026, Fase 4, pacote P4) a célula do CobaiaFront deixa de dizer "100% intocado": o front ganhou a variante de quebra de localizador (`quebra.php`), ligada só por parâmetro de URL ou cookie e desligada por padrão.
     ! Motivo: ficha 29, opção c (decisão 80): o Eric decidiu medir a cura de seletor também com a quebra feita no HTML que o PHP devolve; sem a correção o README contradiria o código. -->
| **CobaiaFront** | Site PHP+MySQL legado e monolítico (cedido por um integrante do grupo), mantido intocado no código, com uma única exceção: a variante de quebra de localizador da Fase 4 (`quebra.php`, ligada só por `?quebra=<modo>` ou pelo cookie `quebra`; desligada, o site é o de sempre) | Interceptação de requisições de página completa, erros PHP/SQL clássicos, sistemas legados sem API |
| **CobaiaAPI** + a aba "PRODUTOS (API)" dentro do próprio CobaiaFront | API JSON nova (Python/FastAPI), com mecanismo de injeção de falhas controlada | Contract Drift em contratos JSON reais, o foco principal do agente |

Os dois compartilham o **mesmo banco de dados** (`ti93phpdb01`), uma
reserva criada por um dos lados aparece no outro. Isso evita dados
inconsistentes entre os alvos e simula um cenário realista (um backend,
dois clientes diferentes o consumindo).

## Arquitetura

```
                     ┌─────────────────────────────┐
   navegador  ─────► │  CobaiaFront (PHP 8.2)        │
                     │  php -S localhost:8080        │
                     │  produtos_api.php  ──fetch──┐ │
                     └──────────────┬───────────────┘ │
                                    │ mysqli           │ HTTP/JSON
                                    ▼                  ▼
                     ┌─────────────────────────────────────┐
                     │      MariaDB · banco ti93phpdb01      │
                     │  (root sem senha, único pra os dois)  │
                     └─────────────────────────────────────┘
                                    ▲
                                    │ SQLAlchemy + PyMySQL
                     ┌──────────────┴───────────────┐
   navegador/agente ─────► │  CobaiaAPI (FastAPI)          │
                     │  uvicorn localhost:8000       │
                     └────────────────────────────────┘
```

`run.py` sobe os três processos (PHP, MariaDB, uvicorn) juntos.
`install.py` cuida da instalação/configuração de tudo antes disso.

## Stack técnica

### CobaiaFront
- **Linguagem/execução:** PHP 8.2, servidor embutido (`php -S`), sem
  Apache/Nginx (o projeto não usa `.htaccess`/mod_rewrite, então o servidor
  embutido é suficiente e muito mais simples de automatizar).
- **Banco:** MariaDB via extensão `mysqli`, sem ORM, queries diretas.
- **Frontend:** Bootstrap 3, jQuery, um pouco de AngularJS 1.6.9 (área do
  cliente), tudo via CDN ou vendorizado em `css/`/`js/`.
- **Email:** PHPMailer 5.2.27 (vendorizado, `PHPMailer/`), SMTP.
- **Extensões PHP obrigatórias:** `mysqli`, `pdo_mysql`, `mbstring` (ver
  [Decisões técnicas](#decisões-técnicas-e-problemas-resolvidos)).

### CobaiaAPI
- **Linguagem/execução:** Python 3.12+ (testado em 3.14), FastAPI + Uvicorn.
- **Banco:** SQLAlchemy 2.0 (estilo `Mapped`/`mapped_column`) + PyMySQL,
  apontando pro **mesmo** MariaDB do CobaiaFront.
- **Validação:** Pydantic v2 (schemas em `app/schemas.py`).
- **Config:** `pydantic-settings`, lida de `.env` (ver `.env.example`).
- **Testes:** pytest + `fastapi.testclient` (roda contra o banco real).
- **Lint:** ruff.

<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) a lista "Infraestrutura / instalador" passou a descrever o instalador de hoje: pacotes de Linux por família (`apt`, `dnf`) vindos de `instalador/sistema.py`, Python trazido pelo `uv` no Linux e no macOS, e o fim da frase "roda igual nos três sistemas".
     ! Motivo: o texto antigo dizia `apt-get install php php-mysql mariadb-server` (o comando antigo, que trazia o Apache e não trazia o `php-mbstring`) e que o `install.py` roda igual nos três sistemas; no Linux ele segue `instalar_no_linux`, e no Windows e no macOS segue `instalar_no_windows_ou_mac`, com passos diferentes e sem a mesma prova (decisão 153) (nomes da época; hoje `instalar_por_pacotes` e `instalar_no_windows`). -->
### Infraestrutura / instalador
- **Windows:** PHP e MariaDB instalados via `winget`
  (`PHP.PHP.8.2`, `MariaDB.Server`) ou, sem administrador, o MariaDB pelo zip oficial. Passos antigos, sem prova em máquina nova.
- **Linux (`apt` ou `dnf`):** os pacotes vêm de `instalador/sistema.py`: `php-cli`, `php-mysql` (no `dnf`, `php-mysqlnd`), `php-mbstring` e `mariadb-server`, mais o que o Python e o Chromium pedem. Se não há Python 3.12 ou mais novo, o `install.sh` traz um pelo `uv` para `.ferramentas/`.
<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions) a linha do macOS passa a dizer que ele segue os mesmos passos do Linux, com o PHP pela fórmula `php` e o MariaDB pela fórmula `mariadb@11.8`.
     ! Motivo: nas células M-15 e M-15I (macOS 15) de 25/11/2026 o caminho antigo (`brew install php mariadb`) parou em "Não foi possível subir o MariaDB" porque o root do MariaDB só entra pelo usuário root do sistema; a decisão do dono do projeto (decisão 161) é o macOS seguir o fluxo por família, e a fórmula `mariadb` do Homebrew já está na 13.1.2 enquanto o `versoes.json` aceita o MariaDB só até a 13.0. Ainda sem rodada que passe. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, fechamento da frente do instalador) o fim da linha do macOS troca "Ainda sem rodada que passe" pelo que as máquinas de macOS do GitHub Actions mostraram.
     ! Motivo: na terceira e na quarta execução do fluxo (45731004628 e 45807394622) a prova passou nas duas máquinas de macOS; na de processador Intel o instalador parou em "Error: unexpected EOF" ao baixar o `qwen2.5:7b`, o que ficou declarado, sem conserto (decisão 153). -->
- **macOS:** os pacotes vêm do Homebrew, pelos mesmos passos do Linux (`instalar_por_pacotes`): `php` e `mariadb@11.8` (a série testada do MariaDB), com o `uv` trazendo o Python como no Linux. O Mac com processador Intel entra como melhor esforço (como o Fedora): o Homebrew deixou de publicar pacote pronto do PHP e do MariaDB para ele e o `brew install` pode compilar os dois, o que leva mais de uma hora. Nas máquinas de macOS do GitHub Actions a prova passou nas duas (os níveis estão em "O que foi provado"); na de processador Intel o instalador ainda para ao baixar o `qwen2.5:7b`, e a prova baixa o modelo em seguida.
<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions, tarefa E) a linha do macOS ganha a frase do Mac com processador Intel como melhor esforço.
     ! Motivo: decisão do dono do projeto de 25/11/2026: nos arquivos públicos do Homebrew (`Formula/p/php.rb`, `Formula/m/mariadb.rb`, `Formula/m/mariadb@11.8.rb`) o bloco `bottle` só traz pacote pronto de macOS para Apple Silicon; nada disso foi observado em execução ainda. -->

- Todo o resto (schema, seed, venv, dependências Python) é feito por
  `install.py`, mas por caminhos diferentes em cada sistema: ver
  [Instalação em detalhe](#instalação-em-detalhe).

## Estrutura do repositório

<!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q1) a árvore ganhou `biblioteca_producao_leitura/` ao lado de `biblioteca_producao/`.
     ! Motivo: a camada de leitura dos verbetes nasceu nesta data (decisão 103) e mora fora da biblioteca que o modelo lê; sem a linha, quem abre o repositório não saberia de qual das duas pastas o analista lê. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) a árvore abaixo ganhou `instalador/`, `versoes.json`, `restaurar_banco.py`, `testar_instalador.py` e `.github/workflows/`, e as linhas de `install.*` e `run.*` dizem o que cada lançador faz hoje.
     ! Motivo: essas peças existem desde o pacote do instalador único e não estavam na árvore; `.github/` aparecia só com os modelos de issue e de pull request, sem o fluxo `instalador.yml` que roda o instalador no GitHub. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, versão 5 do documento do TCC) na árvore abaixo entra a linha do PDF do documento do TCC, ao lado da do Word.
     ! Motivo: desde a versão 5 o documento do TCC sai em Word e em PDF (decisão 158), e a árvore só trazia o Word. -->
```
TCC/
├── README.md                                # porta de entrada: o projeto, as figuras e como rodar
├── DETALHES-TECNICOS.md                     # este arquivo
├── Cobaia.exe                               # Windows: instala + roda + abre o navegador no hub central, tudo em 1
├── Cobaia.py / build_exe.ps1 / Cobaia.spec  # fonte do Cobaia.exe e script pra recompilar
├── install.cmd / install.ps1 / install.sh / install.py   # instalador: install.sh (Linux/macOS) traz o Python pelo uv; install.cmd/.ps1 (Windows) usam o winget; chamado por Cobaia.exe também
├── run.cmd / run.ps1 / run.sh / run.py                   # sobe CobaiaFront + CobaiaAPI juntos
├── instalador/                             # peças do instalador: sistema.py (família e pacotes), ferramentas.py (passos do Linux), versoes.py, conferir.py (a prova N1 a N4), registro.py, uv_fixado.txt
├── versoes.json                            # versão testada e faixa aceita de cada ferramenta (gerado por ferramentas/instalador_matriz/atualizar_versoes.py)
├── restaurar_banco.py                      # recria o banco ti93phpdb01 a partir do seed
├── testar_instalador.py                    # bateria de testes do instalador
├── _env_common.py                          # helpers compartilhados por install.py/run.py/Cobaia.py
├── LICENSE / CITATION.cff                  # licença MIT e citação do repositório
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md    # como contribuir, conduta e política de segurança
├── .github/                                # modelos de issue e de pull request, e workflows/instalador.yml (o instalador em quatro máquinas do GitHub)
├── .claude/                                # CLAUDE.md, settings.json (hooks, permissões), rules/ e skills/ do Claude Code (versionados; só settings.local.json fica fora)
├── ferramentas/                            # scripts locais de apoio: painel do projeto, documento do TCC, medição de tokens, resumo de saídas, conferência da documentação, pesquisa, PDF do ABNT
├── claude-memoria/                         # memória do Claude + CLAUDE.md portáteis (importar/exportar.ps1) e os handoffs de sessão em contexto/
├── Documentacao/
│   ├── Projeto de Pesquisa - ABNT 15287_2025 - V3.md   # projeto de pesquisa; o PDF beta V4 é gerado a partir dele
│   ├── TCC - ABNT 14724 - V1.md            # fonte do documento do TCC (o nome fica "V1" em todas as versões, porque o gerador lê esse caminho)
│   ├── TCC_v<versão>_<AAAAMMDD>.docx       # documento do TCC em Word, gerado por ferramentas/gerar_tcc_docx.py
│   ├── TCC_v<versão>_<AAAAMMDD>.pdf        # o mesmo documento em PDF, exportado pelo Word por ferramentas/tcc_docx_para_pdf.py
│   ├── figuras/                            # figuras do README, do documento do TCC e dados-das-figuras.md (geradas por gerar_figuras_documentos.py)
│   ├── Memorial de Desenvolvimento.md      # índice do memorial
│   ├── memorial/                           # decisões numeradas, pesquisa bibliográfica, resultados e análises, projeto ABNT, método e ferramental, pendências, roadmap
│   ├── dashboard/painel-do-projeto.html    # painel do projeto (gerado por ferramentas/gerar_dashboard.py; publicado no claude.ai)
│   ├── dashboard/sessao-revisao-trilha.html    # sessão de revisão dos relatórios da corrida 22 (gerada por ferramentas/sessao_revisao.py; publicada no claude.ai)
│   └── notebooks/                          # (fora do git) notebooks de apoio do livro-texto (Faceli et al., 3. ed.), baixados por quem tem o livro
└── Programacao/
    ├── AgenteCore/
    │   ├── base_conhecimento/              # biblioteca de documentação original do cobaia (Fase 2-B); nunca escrita por script
    │   │   ├── negocio/ contratos/ erros/ falhas_injetadas/ defeitos_conhecidos/
    │   │   └── INDICE.md                   # gerado por validar_banco.py --indice
    │   ├── biblioteca_producao/            # cópia curada da biblioteca L1 do qwen2.5:7b (ponto de partida da Fase 4); é o que o modelo lê
    │   ├── biblioteca_producao_leitura/    # camada de leitura dos verbetes (Pós-Fase 4, decisão 103): o que o analista lê; gerada por biblioteca_leitura.py e curada à mão
    │   ├── experimentos/                   # baterias de avaliação dos modelos locais (Fases 2-A, 2-B, 3, 3-B e 4) e os registros em resultados_alvo/
    │   └── requirements.txt
    ├── CobaiaFront/                        # site PHP legado ("Churrascaria Fornalha")
    │   ├── banco/
    │   │   ├── bancoatualizado.sql         # schema original (tipos, produtos, usuários)
    │   │   ├── schema_completo.sql         # completa o schema (reservas, nível 'cli')
    │   │   └── seed.sql                    # dados de demonstração
    │   ├── admin/                          # painel admin (CRUD produtos/tipos/usuários)
    │   ├── cliente/                        # área do cliente (reservas)
    │   ├── conn/connect.php                # conexão MySQL (intocado)
    │   └── produtos_api.php                # NOVO: página que consome a CobaiaAPI via fetch
    └── CobaiaAPI/
        ├── app/
        │   ├── main.py                     # app FastAPI, CORS, routers
        │   ├── config.py                   # Settings via .env
        │   ├── database.py                 # engine/session SQLAlchemy
        │   ├── models.py                   # ORM nas MESMAS tabelas do CobaiaFront
        │   ├── schemas.py                  # contratos Pydantic (só p/ doc OpenAPI)
        │   ├── fault_injection.py          # mecanismo de injeção de falhas
        │   └── routers/{produtos,pedidos,admin_fault}.py
        ├── tests/
        ├── requirements.txt / requirements-dev.txt
        └── .env.example
```

## Instalação em detalhe

<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7 do instalador único, decisões 140, 141 e 153) a lista de pré-requisitos foi reescrita por sistema, com o que cada um pede hoje e com a nota do que não foi provado; "Windows 10/11, Linux ou macOS" e "distro baseada em Debian/Ubuntu" saíram.
     ! Motivo: a lista prometia Windows 10/11, Linux e macOS, e a prova gravada cobre só o Windows da máquina-alvo e o Linux pelo WSL; "distro baseada em Debian/Ubuntu" estava errada para o Linux de hoje, em que `instalador/sistema.py` reconhece `apt` (Ubuntu, Debian e derivados), `dnf` (Fedora, melhor esforço) e manda o resto instalar à mão. -->
### Pré-requisitos

- Conexão com a internet (o instalador baixa PHP, MariaDB, pacotes Python, o
  Chromium do Playwright, o Ollama e o modelo se não estiverem instalados).
- **Windows:** `winget` (já vem no Windows 10 2004+ e no 11). O PHP vem do `winget` em escopo de usuário,
  sem Administrador. O MariaDB vem do `winget` (MSI, que pede Administrador) ou, sem administrador, do zip oficial (ver abaixo).
  O Windows 10 não foi testado: o texto diz o que o código faz, não o que uma máquina provou.
- **Linux:** `sudo` disponível. Sistemas suportados (regra de `instalador/sistema.py`, decisão 141): Ubuntu 22.04, 24.04 e 26.04 e Debian 12 e 13, pelo `apt`.
  Fedora entra pelo `dnf`, como melhor esforço. Outras distribuições recebem a lista do que instalar à mão e o instalador sai com erro.
  O usuário deve rodar o instalador como comum, sem `sudo` na frente: o instalador recusa rodar como root.
- **macOS:** [Homebrew](https://brew.sh) instalado. Sem ele o instalador avisa e sai. No Mac com processador Intel o instalador segue como melhor esforço: o Homebrew só publica pacote pronto do PHP e do MariaDB para Apple Silicon, e no Intel a instalação pode compilar os dois do código-fonte (mais de uma hora).
<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions, tarefa E) a linha do macOS dos pré-requisitos ganha o Mac Intel como melhor esforço.
     ! Motivo: decisão do dono do projeto de 25/11/2026, a partir do bloco `bottle` das fórmulas `php`, `mariadb` e `mariadb@11.8` do Homebrew (só Apple Silicon e Linux); não observado em execução. -->

- **Python:** 3.12 ou mais novo (regra do `versoes.json`). No Linux e no macOS, se a máquina não tem um, o `install.sh` traz um.

O restante (PHP, MariaDB, venvs, Chromium, Ollama e o modelo) o instalador cuida. O que foi provado em cada sistema
está no bloco "O que foi provado" mais abaixo e no [relatório do instalador](Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md).

<!-- ! Alteração de IA - Revisar: parágrafo novo (26/10/2026, Fase 4, pacote P0) sobre a máquina sem administrador: PHP pelo winget em escopo de usuário e MariaDB pelo zip oficial em `%LOCALAPPDATA%`, que `_env_common.py` passou a procurar.
     ! Motivo: na máquina-alvo i5 (corporativa, sem administrador) as cobaias nunca tinham subido e o MSI do `MariaDB.Server` não foi tentado por exigir elevação; sem o parágrafo, quem clonar o repositório numa máquina assim rodaria o instalador e pararia no MariaDB. -->
**Máquina sem administrador (conferido em 26/10/2026 na máquina-alvo i5):** o PHP continua vindo do `winget` em escopo de usuário (`PHP.PHP.8.2`, zip em `%LOCALAPPDATA%\Microsoft\WinGet\Packages`), e o MariaDB foi instalado pelo zip oficial em vez do MSI: extraído em `%LOCALAPPDATA%\MariaDB\mariadb-<versão>-winx64\`, com a pasta de dados criada por `bin\mariadb-install-db.exe --datadir=%LOCALAPPDATA%\MariaDB\data --port=3306` (root sem senha). `run.py` e `install.py` acham o cliente, o servidor e o `my.ini` nesse lugar (`_env_common.py`), e o servidor sobe como processo comum, sem serviço.
<!-- ! Alteração de IA - Revisar: a frase final passou de "o passo é manual" para o que o install.py faz agora (26/10/2026, à noite).
     ! Motivo: `install.ensure_mariadb_installed` ganhou o caminho portátil (`instalar_mariadb_portatil`: API de downloads, pergunta, SHA-256, extração e `mariadb-install-db.exe`); o README dizia que o passo era manual. -->
Sem administrador, o `install.py` faz isso sozinho: pergunta antes de baixar, confere o SHA-256 que o site do MariaDB publica, extrai, cria a pasta de dados e segue para o schema e o seed.

<!-- ! Alteração de IA - Revisar: parágrafo novo (07/11/2026, ficha 55): a pasta de dados do MariaDB portátil passou de `%LOCALAPPDATA%\MariaDB\data` para `.mariadb\data` dentro do projeto (fora do git); os binários continuam em `%LOCALAPPDATA%\MariaDB`.
     ! Motivo: o aplicativo Claude é um pacote MSIX e o que um processo dele grava em `AppData\Local` vai para a pasta privada do pacote; o servidor subido de dentro do app lia o dicionário do InnoDB da cópia privada e as tabelas da cópia real, respondia `ERROR 1932 ... doesn't exist in engine` em todas as tabelas de `ti93phpdb01` e, em 07/11/2026, apagou os `.ibd` da cópia real. Sem o parágrafo, quem lesse a seção procuraria a pasta de dados no lugar antigo. -->
**Pasta de dados dentro do projeto (desde 07/11/2026):** a pasta de dados do MariaDB portátil fica em `.mariadb\data` na raiz do repositório (ignorada pelo git), criada por `mariadb-install-db.exe --datadir=<projeto>\.mariadb\data --port=3306`; `_env_common.find_mariadb_datadir_config` procura o `my.ini` dela antes dos caminhos antigos, então `install.py`, `run.py`, `restaurar_banco.py` e o `Cobaia.exe` (recompilado em 07/11/2026) usam a mesma pasta, aberta na janela do Eric ou de dentro do app Claude. Motivo: o app Claude é um pacote MSIX, e o que ele grava em `AppData\Local` vai para uma pasta privada do pacote; com a pasta de dados lá, o servidor subido de dentro do app misturava o dicionário do InnoDB de uma cópia com as tabelas da outra e nenhuma tabela existia "no motor" (erro 1932). A pasta do projeto não passa por essa virtualização. `COBAIA_MARIADB_PORTATIL=1` dispensa a pergunta e força o portátil mesmo com administrador; `=0` força o MSI do winget. A API da CobaiaAPI sobe por `python -m uvicorn` da venv dela (`run.py`), não pelo lançador `uvicorn.exe`, porque uma venv movida de pasta deixa os lançadores `.exe` sem funcionar e sem mensagem.

### O que o instalador faz

No Windows, `Cobaia.exe` já faz instalação + run + abrir o navegador em um
só passo; ver [seção dedicada](#cobaiaexe-instalação-execução-e-navegador-em-um-clique)
abaixo. O resto desta seção documenta o instalador "por partes"
(`install.*`), útil pra rodar só a instalação sem subir os serviços, ou no
Linux/macOS.

Um único comando, na raiz do repositório:

```
# Windows: clique duplo em install.cmd, ou pelo terminal:
install.cmd
```
```bash
# Linux / macOS
./install.sh
```

No Windows, use `install.cmd` (não `install.ps1` diretamente), ele evita o
erro comum de *Execution Policy* do PowerShell (ver
[Troubleshooting](#troubleshooting)) sem precisar mudar nenhuma
configuração do sistema. `install.cmd` só chama `install.ps1` por baixo.

<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7 do instalador único, decisões 138 a 143 e 153) a lista de passos foi reescrita a partir do código de hoje (`install.sh`, `install.ps1`, `install.py`: `instalar_no_linux` e `instalar_no_windows_ou_mac`, nomes da época, hoje `instalar_por_pacotes` e `instalar_no_windows`, `instalador/ferramentas.py`, `instalador/conferir.py`, `versoes.json`) e ganhou as subseções "O lançador", "Passos do Linux", "Passos do Windows e do macOS", "Versões", "A prova", "Variáveis de ambiente", "O que foi provado" e "O que não foi testado".
     ! Motivo: a lista antiga dizia que o `install.py` "roda igual nos três sistemas", que o Python vem do `winget`/`apt`/`brew` e que o MariaDB sobe por `systemctl` em qualquer Linux. Hoje o Linux segue outra ordem (o serviço e a entrada do root do MariaDB vêm antes dos `.sql`, porque aplicar os `.sql` antes parava em "Não foi possível subir o MariaDB"), o `install.sh` traz o Python pelo `uv` quando falta, e o Windows e o macOS seguem os passos antigos, que nunca rodaram em máquina nova. -->
O instalador é idempotente: pode rodar de novo a qualquer hora, e o que já
existe é reaproveitado. O caminho muda conforme o sistema, e por isso as
subseções abaixo separam o lançador, o Linux e o Windows/macOS.

#### O lançador

- **Linux e macOS (`install.sh`):** procura um Python 3.12 ou mais novo que rode de
  verdade (`python3` e `python`). Se não acha, baixa o `uv` (um instalador de
  Python), na versão fixada em `instalador/uv_fixado.txt`, confere o SHA-256
  do arquivo baixado contra o que está nesse arquivo e instala o Python em
  `.ferramentas/python`, dentro da pasta do projeto; nada muda no Python do
  sistema. Sem `curl` nem `wget`, em distribuição de `apt` ele instala o `curl` pelo `apt`; nas outras, diz o que instalar.
  Com `COBAIA_FORCAR_UV=1` ignora o Python do sistema e usa o do `uv`. Depois chama `python install.py`.
- **Windows (`install.cmd` e `install.ps1`, e `Cobaia.exe`):** ainda é o lançador antigo. O `install.cmd` chama o
  `install.ps1` com a política de execução liberada só para aquela execução; o `install.ps1` usa o primeiro `python`,
  `python3` ou `py` que achar, sem conferir a versão, e se não achar instala o Python 3.14 pelo `winget`. O `uv` não é usado no Windows.

<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions) o título e o parágrafo de abertura passam a dizer Linux e macOS e o nome novo `instalar_por_pacotes`; o passo 1 ganha a nota do macOS (Homebrew, sem `sudo`, `php` e `mariadb@11.8`).
     ! Motivo: o macOS passa a seguir os mesmos passos do Linux porque o caminho antigo parou em "Não foi possível subir o MariaDB" nas células M-15 e M-15I (macOS 15) de 25/11/2026; a fórmula `mariadb@11.8` é a decisão do dono do projeto (decisão 161). Ainda sem rodada do macOS que passe. -->
#### Passos do Linux e do macOS (`instalar_por_pacotes`)

Valem para `apt`, `dnf` e, no macOS, `brew`, na ordem em que um depende do outro. Um passo que falha para o instalador com a mensagem dele
(`Instalação interrompida: ...`), e cada passo tem o tempo gravado em `.ferramentas/instalacao/passos.json`.
No macOS o passo 1 usa o Homebrew, sem `sudo` (o Homebrew se recusa a rodar como root), e instala `php` e `mariadb@11.8` só se
o Mac ainda não tem PHP e MariaDB; o serviço sobe por `brew services start` da fórmula do MariaDB achado.

1. Pacotes do sistema, com `sudo` (`instalador/sistema.py`): `curl`, `ca-certificates` e `zstd` (e `gawk` no `dnf`), o módulo `venv` do Python, `php-cli`, o driver
   MySQL do PHP (`php-mysql` no `apt`, `php-mysqlnd` no `dnf`), `php-mbstring` e `mariadb-server`. Só instala o que falta.
2. Confere o PHP: as extensões `mysqli`, `pdo_mysql` e `mbstring` precisam estar ligadas.
3. Sobe o serviço do MariaDB, se ele não responde (`_env_common.ensure_mariadb_running`, que também cobre máquina sem systemd).
4. Garante que o `root` do banco entra sem senha, o que o `connect.php` do CobaiaFront espera. Se precisa trocar a entrada,
   pergunta antes (`COBAIA_ROOT_SEM_SENHA=1` aceita sem pergunta, `=0` recusa).
5. Aplica `bancoatualizado.sql`, `schema_completo.sql` e `seed.sql`, nessa ordem.
6. Confere e cria a venv da CobaiaAPI e instala `requirements-dev.txt`.
7. Prepara o `AgenteCore`: venv própria, dependências, o Chromium do Playwright (com as bibliotecas de sistema que ele pede),
   o Ollama (na versão testada, pelo script oficial, se faltar; um Ollama que já existe nunca é trocado) e o modelo padrão
   (`qwen2.5:7b`; `COBAIA_MODELO_LLM` troca o modelo). São alguns GB, e esse passo é o último: quem só quer o site pode interromper.

No fim ele imprime a versão encontrada de cada ferramenta contra o `versoes.json` e sai com erro se alguma impede seguir.

<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions) a seção deixa de falar do macOS (que passou para `instalar_por_pacotes`) e o nome vira `instalar_no_windows`.
     ! Motivo: o ramo do macOS saiu de `ensure_php`, `ensure_mariadb_installed` e `ensure_ollama`; nas células M-15 e M-15I de 25/11/2026 esse caminho antigo parou em "Não foi possível subir o MariaDB". -->
#### Passos do Windows (`instalar_no_windows`)

**Estes são os passos antigos, e nunca rodaram em máquina nova.** O Windows da máquina-alvo (uma máquina em uso, onde a
instalação já estava feita) não tem prova de instalação do zero; a célula do GitHub Actions (`CI-WIN`) foi
escrita para gravar o que acontece. A ordem, no código:

1. PHP: `winget install PHP.PHP.8.2`.
2. MariaDB: o MSI do `winget` ou, sem administrador (ou com `COBAIA_MARIADB_PORTATIL=1`), o zip oficial, extraído em `%LOCALAPPDATA%\MariaDB` com a pasta
   de dados em `.mariadb\data` dentro do projeto. As buscas só aceitam executável do MariaDB (o `--version` tem de dizer MariaDB). Se a máquina já tem um MySQL, o instalador avisa e usa o zip portátil mesmo com administrador, sem mexer no MySQL; se o serviço do MySQL estiver ligado na porta 3306, o MariaDB não sobe nela (o instalador avisa) e é preciso parar o MySQL e rodar o instalador de novo.
<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da revisão depois da primeira execução do Actions) o passo 2 do Windows passa a dizer que só vale executável do MariaDB, que um MySQL na máquina leva ao zip portátil e que um MySQL ligado na 3306 impede o MariaDB de subir.
     ! Motivo: o texto só falava do MSI do `winget` e do zip sem administrador; na primeira execução do Actions (CI-WIN) o `mysql.EXE` do MySQL do executor foi tomado por cliente do MariaDB e o instalador parou em "Não foi possível subir o MariaDB". Não observado em execução depois do conserto. -->
3. Sobe o MariaDB (como processo direto, sem serviço; ver [Decisões técnicas](#decisões-técnicas-e-problemas-resolvidos)).
4. Garante o `root` sem senha, aplica os três `.sql`, cria a venv da CobaiaAPI e prepara o `AgenteCore` (venv, Chromium, o Ollama na versão testada pelo script oficial `https://ollama.com/install.ps1` (sem administrador, em `%LOCALAPPDATA%\Programs\Ollama`) e o modelo; uma falha do Ollama para o instalador com "Instalação interrompida").
<!-- ! Alteração de IA - Revisar: (25/11/2026, consertos da primeira execução do Actions, tarefa D) o passo 4 do Windows deixa de dizer "Ollama pelo `winget`" e passa a dizer o script oficial.
     ! Motivo: o `winget` instala a versão do dia, e a seção 3.2 do plano aprovado pede a versão testada; o `ollama pull` seguinte rodava sem esperar o servidor e sem conferir o resultado. Nenhuma célula gravou falha do `winget`: a máquina do GitHub Actions tem o `winget` v1.11.510 (`estado_inicial.txt` da célula CI-WIN, rodada 20261125-155844). Motivo reescrito em 25/11/2026 (consertos da revisão depois da primeira execução do Actions). Não observado em execução. -->


No Windows o instalador ainda não confere as versões contra o `versoes.json` durante a instalação, e `--reproduzir` só avisa disso; a conferência
fica para a prova (`--conferir`).

#### Versões (`versoes.json` e `--reproduzir`)

O `versoes.json`, na raiz, guarda de cada ferramenta (Python, PHP, MariaDB, Playwright, Chromium, Ollama, o modelo e o `uv`) a versão que o projeto
<!-- ! Alteração de IA - Revisar: (25/11/2026, conserto da revisão do I5/I7) a frase sobre o Linux passa a dizer que só o Ollama é instalado na versão testada, e que o PHP e o MariaDB vêm da distribuição.
     ! Motivo: a frase antiga dizia que o instalador instalava "a versão testada" de qualquer ferramenta que faltasse, mas no código do Linux só o Ollama tem a versão escolhida; o PHP e o MariaDB vêm do `apt` ou do `dnf`, e o Python vem pelo `uv` na série fixada em `instalador/uv_fixado.txt` (`PYTHON_VERSAO`). -->
testou e a faixa que aceita. No Linux, o instalador instala a versão testada do Ollama quando ele falta; o PHP e o MariaDB vêm na versão que a distribuição tiver, e o
Python trazido pelo `uv` é o da série fixada em `instalador/uv_fixado.txt` (`PYTHON_VERSAO`). Com o que já existe dentro da faixa ele segue e avisa a diferença, e
para se a ferramenta está fora da faixa. Com `--reproduzir`, as ferramentas que afetam as medidas (Ollama, Playwright, Chromium e o modelo) precisam estar na versão exata.
O arquivo é gerado por `ferramentas/instalador_matriz/atualizar_versoes.py`; não se edita à mão.

#### A prova (`--conferir`)

`./install.sh --conferir` (Linux e macOS) e `python install.py --conferir` (Windows) rodam a prova da instalação em vez de instalar, em quatro níveis, e gravam
`.ferramentas/prova/registro.json`. `--ate N1`, `N2`, `N3` ou `N4` escolhe o último nível (o padrão é N4); um nível só roda se o anterior da sua cadeia passou.

- **N1:** o banco com o seed, o CobaiaFront na porta 8080 e a CobaiaAPI na 8000 respondem.
- **N2:** o Chromium do Playwright abre o site.
- **N3:** o Ollama responde com um modelo pequeno (`qwen2.5:0.5b` por padrão).
<!-- ! Alteração de IA - Revisar: (25/11/2026, conserto da revisão do I5/I7) o N4 "não coube" passa a valer só para falta de memória.
     ! Motivo: em `instalador/conferir.py`, `classificar_erro_do_ollama` só devolve "não coube" quando o Ollama diz que falta memória; falta de disco é falha. -->
- **N4:** o `qwen2.5:7b` baixa e responde; quando a máquina não tem memória para isso, o nível sai como "não coube", e não como falha.

O mesmo roteiro é o que as células de teste usam: `python -m instalador.conferir --celula <id> --saida <pasta> --ate <nível>`, a partir da raiz.

#### Variáveis de ambiente

| Variável | Efeito |
|---|---|
| `COBAIA_ROOT_SEM_SENHA` | `1` aceita, `0` recusa, sem pergunta, a troca da entrada do `root` do MariaDB para senha vazia (Linux) |
| `COBAIA_MARIADB_PORTATIL` | `1` usa o zip do MariaDB sem a pergunta e mesmo com administrador; `0` força o MSI do `winget` (Windows) |
| `COBAIA_MODELO_LLM` | troca o modelo que o instalador baixa (padrão `qwen2.5:7b`) |
| `COBAIA_FORCAR_UV` | `1` faz o `install.sh` ignorar o Python do sistema e trazer o dele pelo `uv` (Linux e macOS) |

#### O que foi provado

A tabela vem dos arquivos de evidência (`Documentacao/memorial/5-metodo-e-ferramental/dados/instalador/celulas/`), gerada por
`ferramentas/instalador_matriz/relatorio.py`; nenhum nível é digitado à mão. Cada rodada, a primeira falha e as suspeitas levantadas estão no
[relatório do instalador](Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md).

<!-- tb_inst_resumo:inicio -->
| Célula | Sistema | Como a máquina nasce | Onde rodou | Nível alcançado na última rodada | Prova pedida até | Maior nível em rodada novo |
|---|---|---|---|---|---|---|
| ALVO | Windows 11 da máquina-alvo | a máquina do projeto como está: o instalador não rodou nesta célula, só a prova, sobre a instalação que já existia | máquina-alvo | N4 | N4 | N4 |
| L-U2404 | Ubuntu 24.04 | WSL: imagem oficial importada e apagada no fim | WSL | N3 | N3 | N4 |
| L-U2404-SS | Ubuntu 24.04 sem systemd | WSL: imagem oficial, com o systemd desligado na instância | WSL | N3 | N3 | N3 |
| L-U2204 | Ubuntu 22.04 | WSL: imagem oficial importada e apagada no fim | WSL | N3 | N3 | N3 |
| L-U2604 | Ubuntu 26.04 | WSL: imagem oficial importada e apagada no fim | WSL | N3 | N3 | N3 |
| L-D12 | Debian 12 | WSL: imagem oficial importada e apagada no fim | WSL | N3 | N3 | N3 |
| L-D13 | Debian 13 | WSL: imagem oficial importada e apagada no fim | WSL | N3 | N3 | N3 |
| L-F45 | Fedora 45 (melhor esforço) | WSL: imagem oficial importada e apagada no fim | WSL | N1 | N3 | N1 |
| L-ARCH | Arch Linux (sem suporte) | WSL: imagem oficial importada e apagada no fim | WSL | N0 | N1 | N0 |
| L-SUSE | openSUSE (sem suporte) | WSL: imagem oficial importada e apagada no fim | WSL | N0 | N1 | N0 |
| CI-UBU | Ubuntu 24.04 do GitHub Actions | executor do GitHub; já traz Python, PHP e o MySQL 8.0, e a célula remove o MySQL antes do instalador; não é limpo | GitHub Actions | N4 | N4 | N4 |
| CI-WIN | Windows Server 2025 do GitHub Actions | executor do GitHub; já traz Python, PHP e banco, não é limpo | GitHub Actions | N4 | N4 | N4 |
| M-15 | macOS 15, Apple Silicon | executor do GitHub; já traz o Homebrew e o Python, não é limpo | GitHub Actions | N3 | N3 | N3 |
| M-15I | macOS 15, Intel (melhor esforço) | executor do GitHub; já traz o Homebrew e o Python, não é limpo | GitHub Actions | N4 | N4 | N4 |

Cada linha é uma célula de teste, e a coluna "Como a máquina nasce" diz o que ela é: na `ALVO` só a prova rodou. Nível alcançado é o maior nível da prova que passou sem nenhum nível abaixo dele ter falhado; N0 quer dizer que nenhum nível passou, "sem prova" quer dizer que a rodada parou antes de gravar o `registro.json`, e "não terminou" quer dizer que o GitHub cortou a tarefa antes do fim. Rodada `novo` é a que roda o instalador já com os consertos; `como-esta` é a que roda o instalador antes deles, para gravar a falha. A última coluna olha todas as rodadas `novo` da célula, porque a última rodada pode ter pedido menos níveis que uma anterior.
<!-- tb_inst_resumo:fim -->

<!-- ! Alteração de IA - Revisar: (26/11/2026, fechamento da frente do instalador) o parágrafo deixa de dizer que as quatro células do GitHub Actions "ainda não rodaram" e passa a dizer quantas vezes rodaram e onde está o que cada execução mostrou.
     ! Motivo: o fluxo rodou quatro vezes entre 25 e 26/11/2026 (execuções 45650086543, 45727470052, 45731004628 e 45807394622), e a tabela gerada logo acima já traz o nível de cada célula; o texto antigo a contradizia. -->
O fluxo [`.github/workflows/instalador.yml`](.github/workflows/instalador.yml) roda o instalador e a prova em quatro máquinas do GitHub Actions
(Ubuntu, Windows, macOS em Apple Silicon e macOS em Intel) a cada mudança nos arquivos do instalador, uma vez por semana e a pedido. Essas quatro células
rodaram quatro vezes entre 25 e 26/11/2026: as duas primeiras execuções gravaram as falhas do instalador como ele estava, e as duas seguintes rodaram com os consertos. O nível de
cada célula está na tabela acima, e o que cada execução mostrou está nas seções 4 e 5 do
[relatório do instalador](Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md). Os executores do GitHub não são máquinas limpas (já trazem o Python e,
conforme o sistema, o PHP, o MySQL ou o Homebrew), e por isso cada célula grava
o que a máquina trazia antes do instalador. A evidência baixada do GitHub entra no repositório por `ferramentas/instalador_matriz/importar_actions.py`.

<!-- ! Alteração de IA - Revisar: (26/11/2026, decisão 180) a subseção "O que não foi testado" passa a se chamar "Limitações e trabalho futuro" e ganha as duas tabelas geradas por `relatorio.py` (blocos `limites` e `futuro`), antes da lista das células que não rodaram; o parágrafo do fim deixa de dizer que as células do GitHub Actions ainda vão rodar.
     ! Motivo: o Eric pediu que os sistemas em que o instalador não foi provado até o fim fiquem declarados como limitação (o que o projeto entrega hoje) e como trabalho futuro (o que falta provar). O texto antigo listava só as células que não rodaram e dizia que as do GitHub "entram na tabela só depois de rodarem", quando elas já rodaram quatro vezes. -->
#### Limitações e trabalho futuro

**Limitação** é o que o projeto entrega hoje em cada sistema, ou seja, até onde a prova chegou; **trabalho futuro** é o que falta provar (decisão 180). "Até o fim" quer dizer a instalação concluída e a prova até o N4, com o modelo do projeto respondendo, numa máquina em que o instalador rodou. As tabelas são geradas das pastas de rodada.

<!-- tb_inst_limites:inicio -->
**Provado até o fim** (instalação concluída e prova até o N4): Ubuntu 24.04 (`L-U2404`, WSL); Ubuntu 24.04 do GitHub Actions (`CI-UBU`, GitHub Actions); Windows Server 2025 do GitHub Actions (`CI-WIN`, GitHub Actions).

| Célula | Sistema | Onde rodou | Até onde a prova chegou | Maior nível pedido | Instalador na última rodada | Limitação |
|---|---|---|---|---|---|---|
| ALVO | Windows 11 da máquina-alvo | máquina-alvo | N4 | N4 | não rodou | só a prova rodou, sobre a instalação que já existia; o instalador não rodou nesta máquina |
| L-U2404-SS | Ubuntu 24.04 sem systemd | WSL | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| L-U2204 | Ubuntu 22.04 | WSL | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| L-U2604 | Ubuntu 26.04 | WSL | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| L-D12 | Debian 12 | WSL | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| L-D13 | Debian 13 | WSL | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| L-F45 | Fedora 45 (melhor esforço) | WSL | N1 | N3 | concluído | a prova ficou abaixo do nível pedido (melhor esforço) |
| L-ARCH | Arch Linux (sem suporte) | WSL | N0 | N1 | interrompido | sem suporte, de propósito: o instalador para e diz o que instalar à mão |
| L-SUSE | openSUSE (sem suporte) | WSL | N0 | N1 | interrompido | sem suporte, de propósito: o instalador para e diz o que instalar à mão |
| M-15 | macOS 15, Apple Silicon | GitHub Actions | N3 | N3 | concluído | o N4, com o modelo do projeto respondendo, não foi pedido nesta célula |
| M-15I | macOS 15, Intel (melhor esforço) | GitHub Actions | N4 | N4 | interrompido | a prova passou, mas o instalador não foi até o fim (melhor esforço) |

"Até onde a prova chegou" é o maior nível alcançado numa rodada `novo`, que é a do instalador depois dos consertos (na célula em que só a prova rodou, é o nível da última rodada). "Maior nível pedido" existe porque nem toda célula pede o N4. "Instalador na última rodada" diz se o instalador terminou, parou no meio ou nem rodou.
<!-- tb_inst_limites:fim -->

<!-- tb_inst_futuro:inicio -->
| O que falta provar | Por que ficou de fora |
|---|---|
| A prova até o N4, com o modelo do projeto respondendo, em: Ubuntu 24.04 sem systemd (`L-U2404-SS`), Ubuntu 22.04 (`L-U2204`), Ubuntu 26.04 (`L-U2604`), Debian 12 (`L-D12`), Debian 13 (`L-D13`), macOS 15, Apple Silicon (`M-15`) | essas células pediram a prova só até o N3 |
| O instalador até o fim em: macOS 15, Intel (melhor esforço) (`M-15I`) | na última rodada a prova passou e o instalador foi interrompido (seção 5 do relatório do instalador) |
| O nível pedido em: Fedora 45 (melhor esforço) (`L-F45`) (ficou no N1 de N3) | melhor esforço: o instalador não instala tudo de que esse sistema precisa |
| Windows 11 no Windows Sandbox (`W11-SB`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia ligar um recurso do Windows e reiniciar a máquina do projeto |
| Windows 11 Enterprise de avaliação em máquina virtual, com o Defender ligado (`W11-VM-D1`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| Windows 11 Enterprise de avaliação em máquina virtual, com o Defender desligado (`W11-VM-D0`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| Windows Server 2022 de avaliação em máquina virtual (`WS22-VM`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| Ubuntu 24.04 de mesa em máquina virtual (`L-U2404-VM`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem do Ubuntu de mesa e criar uma máquina virtual no Hyper-V |
| Windows 10 de um integrante (`W10-USADO`) | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia o computador de um integrante |
| O MariaDB instalado pelo MSI do `winget`, no Windows com administrador e sem MySQL | a célula do Windows usa o zip portátil do MariaDB; o outro caminho não foi exercitado em máquina nova |
| O Python e o PHP trazidos pelo `winget`, no Windows | a máquina do GitHub já traz os dois |
| Um Mac sem o Homebrew | a máquina do GitHub já traz o Homebrew |
| Windows e Linux em processador ARM | nenhuma célula da matriz roda nesses processadores |
<!-- tb_inst_futuro:fim -->

Células da matriz do plano que não rodaram:

<!-- tb_inst_nao_testadas:inicio -->
| Célula | Sistema | Por que não foi testada |
|---|---|---|
| W11-SB | Windows 11 no Windows Sandbox | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia ligar um recurso do Windows e reiniciar a máquina do projeto |
| W11-VM-D1 | Windows 11 Enterprise de avaliação em máquina virtual, com o Defender ligado | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| W11-VM-D0 | Windows 11 Enterprise de avaliação em máquina virtual, com o Defender desligado | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| WS22-VM | Windows Server 2022 de avaliação em máquina virtual | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem de avaliação e criar uma máquina virtual no Hyper-V |
| L-U2404-VM | Ubuntu 24.04 de mesa em máquina virtual | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia baixar a imagem do Ubuntu de mesa e criar uma máquina virtual no Hyper-V |
| W10-USADO | Windows 10 de um integrante | decisão 153 (25/11/2026): a prova em máquina nova antes da entrega é a do GitHub Actions; esta pedia o computador de um integrante |
<!-- tb_inst_nao_testadas:fim -->

O WSL não é um Linux instalado, e as máquinas do GitHub Actions não são limpas; o que nenhuma célula prova está na seção 6.3 do
[relatório do instalador](Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md).

### Como rodar

```
# Windows: clique duplo em run.cmd, ou pelo terminal:
run.cmd
```
```bash
# Linux / macOS
./run.sh
```

Isso sobe os três processos (MariaDB se ainda não estiver rodando, PHP,
uvicorn) e imprime:

- **CobaiaFront:** http://localhost:8080
- **CobaiaAPI (docs interativas):** http://localhost:8000/docs

`Ctrl+C` encerra tudo.

#### Contas de teste (já vêm no `seed.sql`)

| Login | Senha | Nível | Uso |
|---|---|---|---|
| `admin` | `admin123` | `sup` | Painel admin (`/admin/login.php`), CRUD de produtos/tipos/usuários |
| `11122233344` | `123456` | `cli` | Área do cliente (`/admin/login.php`, mesmo formulário), reservas |

14 produtos de exemplo já vêm cadastrados.

### Cobaia.exe: instalação, execução e navegador em um clique

No Windows, `Cobaia.exe` (raiz do repositório) faz tudo de uma vez: roda a
instalação completa (idempotente, se já estiver tudo instalado, só
confirma e segue), sobe CobaiaFront + CobaiaAPI, e abre as duas URLs no
navegador padrão assim que os serviços respondem. É o jeito mais direto de
usar o projeto, inclusive pra demonstrar ao vivo no dia da banca.

```
# duplo clique em Cobaia.exe, ou pelo terminal:
.\Cobaia.exe
```

Fecha a janela (ou `Ctrl+C`) pra encerrar tudo (PHP, MariaDB, uvicorn).

**Sobre o aviso do Windows Defender/SmartScreen:** `Cobaia.exe` não é
assinado digitalmente (certificado de assinatura de código custa dinheiro e
não faz sentido pra um projeto acadêmico), é esperado que o Windows mostre
"Windows protegeu seu PC" na primeira execução em uma máquina nova. Clique
em "Mais informações" e depois em "Executar assim mesmo". O `.exe` é gerado a partir
do código-fonte deste mesmo repositório (`Cobaia.py`), sem nenhuma
dependência externa além do que já está documentado aqui.

**Reproduzindo/atualizando o `.exe`:** ele não se autoatualiza, depois de
mudar `Cobaia.py`, `install.py`, `run.py` ou `_env_common.py`, rode:
```powershell
.\build_exe.ps1
```
Isso usa [PyInstaller](https://pyinstaller.org) (instalado num venv
temporário só pra compilar, separado do venv da CobaiaAPI) e regrava
`Cobaia.exe` na raiz. **Importante:** o `.exe` empacota um interpretador
Python só pra rodar a lógica de orquestração (winget/pip/php/uvicorn), ele
**não** usa esse interpretador embutido pra criar o venv da CobaiaAPI, isso
quebra (testado ao vivo: o layout do Python embutido no PyInstaller não é o
de uma instalação normal, faltam os arquivos que o módulo `venv` espera
copiar). Por isso, quando rodando como `.exe`, a criação do venv busca (ou
instala via winget, se faltar) um Python "de verdade" no sistema e delega a
criação pra ele via subprocesso; ver `find_or_install_real_python()` em
`_env_common.py`. As dependências da CobaiaAPI continuam indo exclusivamente
pra `Programacao/CobaiaAPI/.venv`, nunca pro ambiente do `.exe`.

Nos scripts (`install.cmd`/`.ps1`/`.sh`, sem ser via `.exe`), isso nem entra
em jogo, `sys.executable` ali já é um Python real, porque foi ele mesmo
quem rodou o script.

## Navegador recomendado para o agente

Esta pergunta é sobre qual navegador o **`AgenteCore` da Fase 4** deve
automatizar (via Playwright) pra interceptar rede/coletar erros, não afeta
o CobaiaFront/CobaiaAPI em si, que funcionam em qualquer navegador
(Bootstrap 3 + jQuery + `fetch()`, nada específico de motor).

**Recomendação: o Chromium que o próprio Playwright baixa e fixa
(`playwright install chromium`), rodando headless, não o Chrome/Edge
instalado no sistema.**

O motor é Chromium em qualquer um dos casos; a diferença é *qual build*.
Motivos, considerando que o projeto precisa rodar em Windows **e Linux**, de
graça e localmente:

<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) "cada um dos 9 integrantes" passou a "cada um dos 7 integrantes".
     ! Motivo: o `CITATION.cff` lista 7 autores (e o README também, na seção Autores); o 9 não tinha origem em arquivo nenhum. O número foi contado nos autores do `CITATION.cff` em 25/11/2026. -->
- **Reprodutibilidade dos resultados (o argumento decisivo pra um TCC).** A
  pesquisa mede MTTR e Task Success. O Chrome/Edge do sistema se
  autoatualiza sozinho e é diferente na máquina de cada um dos 7
  integrantes, dois runs do mesmo experimento podem cair em versões
  diferentes do navegador. O Playwright **fixa uma build exata de Chromium
  por versão do Playwright**: todo mundo (e a banca, meses depois) roda
  exatamente o mesmo motor.
- **Mesmo comando nos dois SOs.** `playwright install chromium` é idêntico
  em Windows e Linux e cabe direto no instalador. Usar o Chrome do sistema
  exigiria um caminho de instalação por SO (winget no Windows, repositório
  `.deb`/`.rpm` no Linux), mais peças pra dar errado no "hit and run".
  No Linux, `playwright install --with-deps chromium` ainda instala
  sozinho as libs de sistema que o headless precisa (libnss3, libgbm1 etc.).
- **Não depende do que está instalado.** Máquina corporativa pode ter
  Chrome antigo, travado por política, ou nenhum.
- **Profundidade de interceptação:** o Chromium é o motor "de origem" do
  Playwright (boa parte da equipe veio do Puppeteer/Chrome DevTools), os
  hooks de rede (`page.on('request'/'response')`, `route()`, corpo via
  `response.body()`) são os mais maduros ali, comparado ao wrapper usado
  para Firefox (Juggler) ou WebKit.
- **Headless** é o modo mais testado do mercado inteiro de automação,
  exatamente o que o agente precisa pra rodar em segundo plano.

**Alternativa (uma linha de diferença):** se em alguma máquina o download
de ~150 MB for um problema, ou se a política de TI só permitir binário já
homologado, dá pra apontar pro Chrome instalado com
`browser_type.launch(channel="chrome")`, funciona em Windows e Linux e não
muda mais nada no código. Só perde a garantia de versão fixa. (`channel="msedge"`
existe também, mas aí a portabilidade pro Linux fica pior, já que o Edge não
é padrão lá, por isso não é a recomendação.)

**WebKit/Firefox** não agregam aqui: não há necessidade de validar
comportamento de Safari, e o Firefox tem hooks de rede menos ricos no
Playwright.

Detalhe à parte: o navegador que o `webbrowser.open()` do `Cobaia.exe` abre
(nesta máquina, Firefox, o seu padrão) é só conveniência pra você olhar o
site, **não tem relação nenhuma** com qual navegador o `AgenteCore` vai
automatizar depois, o Playwright sempre sobe sua própria instância
isolada, independente do navegador padrão do sistema.

## CobaiaFront em detalhe

Site de restaurante ("Churrascaria Fornalha"): cardápio público, busca de
produtos, formulário de contato (PHPMailer), painel admin com CRUD
completo, e área de cliente com reservas.

<!-- ! Alteração de IA - Revisar: (11/11/2026) parágrafo novo com a origem do site: o Projeto CHULETA, o autor e a nota que lista o que mudou.
     ! Motivo: o Eric pediu a citação correta do projeto de onde veio a parte PHP da cobaia; este documento dizia só "cedido por um integrante do grupo", sem nome nem endereço. -->
O site é o [Projeto CHULETA](https://github.com/pedrohtgoncalvesgit/Projeto-CHULETA),
de Pedro Henrique Torres Gonçalves, integrante do grupo, cedido pelo autor. Ele
entrou neste repositório em 31/08/2026 como foi clonado. O que este trabalho
acrescentou e mudou depois, e a diferença contra o repositório público de
origem, estão em [`Programacao/CobaiaFront/ORIGEM.md`](Programacao/CobaiaFront/ORIGEM.md).

Rotas principais:
- `/index.php`: home (destaques + produtos + carrossel)
- `/produtos_busca.php?buscar=X`, `/produtos_por_tipo.php?id_tipo=X`,
  `/produto_detalhes.php?id_produto=X`
- `/produtos_api.php`: **nova**, consome a CobaiaAPI via `fetch()`
- `/admin/login.php`, que leva a `/admin/index.php` (CRUD produtos/tipos/usuários)
- `/admin/login.php`, que leva a `/cliente/index.php?cliente=<login>` (reservas)

O código PHP em si não foi alterado, exceto um link novo de navegação em
`menu_publico.php` (marcado com `! Alteração de IA - Revisar`) apontando
pra `produtos_api.php` e, desde a Fase 4 (pacote P4), a variante de quebra de
localizador da ficha 29, opção c (decisão 80).

<!-- ! Alteração de IA - Revisar: parágrafo novo (01/11/2026, Fase 4, pacote P4) sobre a variante de quebra de localizador do front.
     ! Motivo: quem abre o repositório precisa saber que `quebra.php` existe, como se liga e que, desligada, o front se comporta como antes; sem o parágrafo, as trocas por `quebra_*()` nas quatro páginas pareceriam alterações sem dono. -->
**Variante de quebra de localizador (Fase 4, P4):** `quebra.php` lê o modo
pelo parâmetro de URL `?quebra=<modo>` (que também grava o cookie `quebra`,
para as páginas seguintes do mesmo roteiro) ou pelo cookie; os modos são
`id_renomeado`, `classe_trocada`, `texto_alterado` e `estrutura_alterada`.
Com o modo ligado, quatro páginas devolvem o HTML com o alvo do roteiro
alterado (o campo de busca em `menu_publico.php`, o campo de login e o botão
Entrar em `admin/login.php`, o botão EXCLUIR em `admin/produtos_lista.php` e o
botão Reservar em `cliente/registrar_reserva.php`); sem modo, ou com um valor
fora da lista, cada função devolve o valor normal e o HTML é o de sempre. O
harness da Fase 4 arma as mesmas quebras pelo navegador
(`cenarios_fase4.QUEBRAS`), e a corrida 19 compara as duas formas.

## CobaiaAPI em detalhe

Documentação interativa (Swagger UI) sempre disponível em
`http://localhost:8000/docs` enquanto o servidor estiver rodando.

| Endpoint | Método | Descrição |
|---|---|---|
| `/api/produtos` | GET | Lista todos os produtos |
| `/api/produtos/{id}` | GET | Detalhe de um produto (404 se não existir) |
| `/api/pedidos?login=<cpf>` | GET | Reservas de um cliente |
| `/api/pedidos` | POST | Cria reserva, `{id_clientes, pessoas, data_pedido}` |
| `/api/pedidos/{id}/cancelar` | POST | Cancela uma reserva |
| `/api/admin/fault-mode` | GET/POST | Liga/desliga modos de falha (ver abaixo) |

### Injeção de falhas (fault injection)

Mecanismo pensado pra viabilizar Fuzzing/Mutação Dinâmica contra a
CobaiaAPI, o agente de QA precisa de um jeito determinístico e
reproduzível de provocar falhas conhecidas.

```bash
curl -X POST http://localhost:8000/api/admin/fault-mode \
  -H "Content-Type: application/json" \
  -H "X-Admin-Token: troque-isto-localmente" \
  -d '{"mode": "type_drift", "target_field": "preco"}'
```

Modos disponíveis (`mode`):

| Modo | Efeito |
|---|---|
| `normal` | Comportamento padrão (default) |
| `error_500` | Responde HTTP 500 |
| `latency` | Atraso artificial de 2s antes de responder |
| `type_drift` | Muda o tipo do campo `target_field` (número ou booleano vira string; string vira o inteiro 1) |
| `field_missing` | Remove `target_field` da resposta |
| `field_renamed` | Renomeia `target_field` para `<campo>_v2` |
| `malformed_json` | Responde um corpo JSON sintaticamente quebrado (truncado) |

<!-- ! Alteração de IA - Revisar: tabela dos quatorze modos novos da ficha 28 (26/10/2026, Fase 4, pacote P2), um por
     causa da taxonomia do AgenteCore, com o nome da própria causa e o campo alvo padrão quando o modo usa campo.
     ! Motivo: os sete modos acima produzem só 6 das 23 causas e só 20 dos 72 casos de avaliação reproduzem na tela;
     a Fase 4 avalia o agente na tela e precisa de um modo por causa; a implementação está em
     `app/fault_injection.py` (apply_fault, apply_fault_lista, resposta_especial) com um teste por modo em
     `tests/test_fault_injection.py`. -->
Modos acrescentados na Fase 4 (cada um leva o nome da causa que produz; `target_field` é opcional nos que
têm campo padrão):

| Modo | Efeito | Campo padrão |
|---|---|---|
| `escala_ou_unidade_errada` | Multiplica o campo numérico por 100 (preço em centavos) | `preco` |
| `formato_de_data_divergente` | Data ISO vira `DD/MM/AAAA` (só nos pedidos, que têm data) | `data_pedido` |
| `chave_de_juncao_errada` | Cada item recebe o `tipo` do item seguinte; no detalhe, o tipo de outro produto | `tipo` |
| `contagem_inconsistente` | A lista vem com um item a menos | |
| `nulo_inesperado` | O campo vem `null` | `tipo` |
| `valor_fora_do_dominio` | Preço negativo, `destaque` vira `"talvez"`, `status` vira `"Pendente"` | `preco` |
| `codificacao_incorreta` | O texto do campo sai com os acentos estragados (UTF-8 lido como Latin-1) | `nome` |
| `registro_duplicado` | O primeiro item da lista vem repetido | |
| `estrutura_aninhada_divergente` | O campo vira um objeto `{"valor": ..., "moeda": "BRL"}` | `preco` |
| `colecao_no_lugar_de_objeto` | `GET /api/produtos/{id}` responde uma lista com um item em vez do objeto | |
| `corpo_vazio` | HTTP 200 com corpo vazio | |
| `corpo_nao_e_json` | HTTP 200 com um HTML de erro no lugar do JSON | |
| `limite_de_requisicoes` | HTTP 429 com `Retry-After: 60` | |
| `recurso_inexistente` | HTTP 404 mesmo com id válido (e na lista) | |

`probability` (0.0–1.0, default 1.0) controla a chance da falha disparar
por requisição, útil pra simular intermitência. Nos modos de item ela é
sorteada por item; nos de lista, uma vez por lista; os de resposta inteira
(`malformed_json`, `corpo_vazio`, `corpo_nao_e_json`, `limite_de_requisicoes`,
`recurso_inexistente`) ignoram a probabilidade.

<!-- ! Alteração de IA - Revisar: documenta o modo de ativação por variável de ambiente.
     ! Motivo: só FAULT_MODE era lido do .env; sem FAULT_TARGET_FIELD os modos com
     campo-alvo não faziam nada no boot. Corrigido em app/config.py, e o README precisa
     dizer como usar, porque é o caminho das execuções determinísticas da Fase 5. -->
Para subir a API **já em modo de falha** (execuções determinísticas, sem
chamar o endpoint admin), defina no `.env`:

```
FAULT_MODE=type_drift
FAULT_TARGET_FIELD=preco
```

O token (`X-Admin-Token`) vem de `ADMIN_TOKEN` no `.env` (veja
`.env.example`); sem o header correto, o endpoint responde 403.

**Detalhe técnico importante:** as rotas montam a resposta como `dict` puro
e retornam via `JSONResponse(content=...)` explícito, em vez de deixar o
FastAPI serializar pelo `response_model` declarado, isso é o que permite a
injeção de falha realmente alterar o formato da resposta; se as rotas
dependessem do `response_model` normal, o Pydantic validaria e filtraria
silenciosamente qualquer campo alterado antes de sair pela rede.
`response_model` continua declarado nas rotas só pra gerar a documentação
OpenAPI do contrato "normal".

## AgenteCore: experimentos com os modelos locais

<!-- ! Alteração de IA - Revisar: (05/11/2026) tabelas de script separadas por fase e células longas quebradas em listas e tabelas menores, sem tirar fato.
     ! Motivo: o Eric pediu (05/11/2026) que os assuntos mais novos tivessem formatação legível, porque a tabela da Fase 3-B juntava scripts de três fases (3-B, Pré-Fase 4 e Fase 4) e tinha células de até 4,4 mil caracteres (`executar_fase4.py`, `avaliar_fase4.py`, `testar_fase4.py`); agora cada fase tem a sua tabela, e o que não cabe numa célula vai para lista logo abaixo. Os parágrafos de resultado, custo e testes da Fase 3 e da 3-B viraram listas curtas. Nenhum nome, número, data ou decisão foi tirado. -->

<!-- ! Alteração de IA - Revisar: seção nova descrevendo a bateria de experimentos e a
     biblioteca de documentação da Fase 2-B.
     ! Motivo: o README ainda dizia que o AgenteCore estava vazio; sem esta seção os
     integrantes não sabem a ordem dos scripts nem que nada deve rodar com outro modelo
     residente no Ollama. -->
Tudo em `Programacao/AgenteCore/experimentos/`, rodando com o Python da venv
do AgenteCore (`Programacao/AgenteCore/.venv`, criada pelo instalador).
**Regra de ouro: um modelo por vez**, os scripts conferem em `/api/ps` que
não há outro modelo residente, e toda inferência é forçada para CPU
(`num_gpu=0`) porque a tese afirma operar sob restrição de hardware local.

**Duas máquinas, duas pastas de resultado.** A Fase 2-A foi medida no Ryzen
de desenvolvimento (`resultados/`, `graficos/`, `relatorio.html` na raiz de
`experimentos/`). A Fase 2-B rodou na **máquina-alvo** (notebook corporativo
i5-1235U, 16 GB, sem GPU) e grava em `resultados_alvo/`, é a variável de
ambiente `RESULTADOS_DIR` (lida por `caminhos.py`) que decide onde cada
script grava e lê, para os dois conjuntos nunca se sobrescreverem. Cada
registro leva o nome da máquina, e `maquina.json` guarda CPU, RAM, sistema e
versão do Ollama. Tempos só são comparáveis dentro da mesma pasta.

| Ordem | Script | O que faz |
|---|---|---|
| 1 | `validar_banco.py --indice` | Valida os 90 casos e a biblioteca (`base_conhecimento/`), mede a recuperação BM25 offline e regrava o `INDICE.md`. Não chama o Ollama. |
| 2 | `verificar_cache_prefixo.py` | Mede se o Ollama reaproveita o cache de KV com prefixo idêntico (decide o custo do braço "biblioteca inteira"). |
| 3 | `executar_bateria.py --modelos M --condicao A0..A5` | Roda os 90 casos; `A0` sem biblioteca (Fase 2-A), `A1` inteira, `A2` top-3 recuperada, `A3` só o verbete certo, `A4` distratores, `A5` verbete errado. Resumível: grava JSONL por caso. |
| 4 | `avaliar.py` | Pontua pelos gabaritos; Δ contra A0, McNemar pareado, IC de Wilson, ancoragem, flips de quantização. |
| 5 | `gerar_graficos.py` / `gerar_relatorio.py` | PNG/SVG para o documento e `relatorio.html` navegável, tudo a partir do JSONL. |
| todos | `rodar_fase2b.ps1` | Orquestra a Fase 2-B inteira **na máquina-alvo**: confere Python/Ollama/RAM/disco, baixa os 8 modelos que faltarem, grava `maquina.json`, refaz a linha de base A0 lá, roda A1–A5 e a avaliação, tudo em `resultados_alvo/`. Um modelo por vez, resumível (Ctrl+C e relançar), ~30–45 h: `powershell -ExecutionPolicy Bypass -File .\rodar_fase2b.ps1`. |

A leitura dos resultados fica em `RESULTADO_FASE2.md` (primeira leva, 2 casos) e em
[`Documentacao/memorial/3-resultados-e-analises/fase-2a-relatorio-por-modelo.md`](Documentacao/memorial/3-resultados-e-analises/fase-2a-relatorio-por-modelo.md)
(Fase 2-A, 90 casos × 3 estratégias × 6 modelos) e em
[`fase-2b-relatorio-por-modelo.md`](Documentacao/memorial/3-resultados-e-analises/fase-2b-relatorio-por-modelo.md)
(Fase 2-B, biblioteca de documentação, 2.610 inferências na máquina-alvo).
Decisões, pesquisa e fontes estão em `Documentacao/Memorial de Desenvolvimento.md`
(índice) e na pasta `Documentacao/memorial/`.

### Fase 3: biblioteca gerida pelo modelo

<!-- ! Alteração de IA - Revisar: subseção nova descrevendo a Fase 3 (biblioteca editada pelo
     próprio modelo, por modelo e por época) e os scripts que a implementam.
     ! Motivo: a Fase 3 só estava descrita no plano aprovado
     (`claude-memoria/plano-aprovado-fase-3.md`); sem esta subseção, quem abrisse o repositório
     não saberia que existe uma bateria nova em implementação, o que cada script novo faz, nem
     como rodar o piloto antes de comprometer a máquina pela bateria completa (~60 h). -->
A Fase 2-B mostrou que a biblioteca **recuperada** (top-3) sobe o acerto em
todos os modelos e que documentação errada é seguida em 93–96% dos casos. A
Fase 3 testa se o próprio modelo consegue **melhorar** essa documentação: em
cada "época", ele diagnostica os 90 casos com a biblioteca atual e, só nos
casos de aprendizado (54 dos 90, com gabarito), propõe acréscimos, nunca
reescreve nem apaga, que passam por validação em código antes de entrar.
Cada modelo evolui a **sua própria cópia** da biblioteca (a original em
`base_conhecimento/` nunca é escrita pela Fase 3); a cópia intocada continua
disponível como L0, o ponto de comparação de todas as épocas seguintes.

<!-- ! Alteração de IA - Revisar: em 12/09/2026 a tabela deixou de marcar seis scripts como
     "(em implementação)", passou a dizer "30 códigos de rejeição em 26 checagens" e registra o
     piloto `-Piloto` executado; a árvore de `resultados_alvo/fase3/` ganhou os arquivos que a
     implementação de fato grava (`maquina.json`, `fase3.log`, `diff__E<n>*`,
     `revisao_edicoes__<slug>.md`, gráficos 12–17 na pasta comum) e o parágrafo de custo cita a
     projeção do executor.
     ! Motivo: todos os scripts existem, foram revisados e rodaram juntos no piloto de
     12/09/2026 (1 modelo, 10 casos, 1 época, 00h13; retomada com hash idêntico), a marca
     "(em implementação)" estava obsoleta. `CODIGOS_REJEICAO` em `evolucao_biblioteca.py` tem
     30 códigos (26 é o número de checagens). E a árvore omitia arquivos que existem em
     `resultados_alvo/fase3_piloto/` (conferida em 12/09/2026): os diffs de época são irmãos
     de `epoca-n/`, fora do snapshot (decisão registrada no livro-razão), e os gráficos da
     corrida oficial vão para `resultados_alvo/graficos/`, não para `fase3/`
     (`caminhos.fase3()`). O custo de ~60 h era só o do plano; o executor projeta 67,18 h. -->
| Script | O que faz | Como rodar |
|---|---|---|
| `evolucao_biblioteca.py` | Parser das propostas de edição do modelo, validador com 30 códigos de rejeição em 26 checagens de ordem fixa (cópia do caso, estouro de teto, vocabulário fora do padrão etc.), aplicação só por acréscimo, hash/diff/fechamento de cada época. | Usado pelos scripts abaixo; não é chamado direto. |
| `executar_fase3.py` | Laço por modelo e por época: diagnóstico com a biblioteca da época anterior, proposta de edição nos casos de aprendizado, validação e aplicação na época seguinte. Resumível por `(modelo, época, caso, tipo)`. | `python executar_fase3.py --modelos M --epocas 3 --saida fase3` |
| `avaliar_fase3.py` | Pontua por modelo × versão da biblioteca (L0..L3) × partição (aprendizado/avaliação/geral); McNemar pareado, Cochran Q entre as 4 épocas, IC de Wilson, trocas entre acerto e erro entre épocas. | `python avaliar_fase3.py` |
| `comparar_fases.py` | Junta 2-A, 2-B e Fase 3 num só `comparacao_fases.json`/`.md`, com os pareamentos que fazem sentido entre fases. | `python comparar_fases.py` |
| `gerar_graficos_fase3.py` | Figuras 12–17: acerto por época, recuperação por época, motivos de rejeição das propostas, crescimento da biblioteca, comparação entre as três fases. | `python gerar_graficos_fase3.py` (venv com matplotlib) |
| `gerar_relatorio_fase3.py` | `relatorio_fase3.html` navegável por modelo/época/partição, com cada proposta de edição (prompt, resposta crua, decisão do validador). | `python gerar_relatorio_fase3.py` |
| `testar_fase3.py` | Testes em Python puro (sem pytest) do parser, do validador, da aplicação de edição e do hash/diff, sem chamar o Ollama, < 30 s. | `python testar_fase3.py` |
| `rodar_fase3.ps1` | Orquestrador da Fase 3 nesta máquina: valida a biblioteca, roda os testes, executa os 4 modelos em sequência, avalia, compara as fases e gera gráficos/relatório. | `.\rodar_fase3.ps1 -Piloto` (amostra pequena, 1 modelo, 1 época) antes da bateria completa: `.\rodar_fase3.ps1` |

Sobre o `rodar_fase3.ps1`:

- O piloto `-Piloto` (1 modelo, 10 casos, 1 época) rodou em 12/09/2026 em 00h13, e o teste de retomada reconstruiu a `epoca-1` com o mesmo hash, validação do encanamento feita.
- A bateria completa rodou em 13–15/09/2026 (57h59, 0 falhas; ver "Resultado da Fase 3" abaixo).

<!-- ! Alteração de IA - Revisar: na tabela acima, a linha de `rodar_fase3.ps1` deixou de dizer que "a bateria completa ainda não rodou".
     ! Motivo: a bateria rodou em 13–15/09/2026 (57h59, 0 falhas; parágrafo "Resultado da Fase 3" abaixo) e a frase, esquecida na revisão de 21/09, contradizia o resto da seção. -->
<!-- ! Alteração de IA - Revisar: duração da Fase 3 corrigida de 58h59 para 57h59 em 30/09/2026, na linha de `rodar_fase3.ps1` da tabela acima e no parágrafo "Resultado da Fase 3".
     ! Motivo: a bateria rodou de 13/09 08:45:25 a 15/09 18:44:56 pelos marcos do `fase3.log`; a linha FIM do log diz 58h59 porque o script convertia as horas com `[int]`, que no PowerShell arredonda para o inteiro mais próximo. O defeito apareceu na ponte de 30/09 (1h46 gravadas como 02h46) e foi corrigido nos três scripts de bateria. -->
Cada modelo grava em `resultados_alvo/fase3/`:

<!-- ! Alteração de IA - Revisar: na árvore abaixo, o fase3.log passou a "versionado" (29/09/2026).
     ! Motivo: desde 29/09 o .gitignore tem uma exceção ao *.log para resultados_alvo/**/*.log, a pedido do Eric (decisão 63); a nota antiga dizia que o log ficava fora do git. -->
```
fase3/
  maquina.json               máquina, versão do Ollama, RAM e horário de início (relances são acrescentados, não sobrescrevem)
  particao.json              divisão determinística dos 90 casos em aprendizado (54) e avaliação (36)
  fase3.log                  registro corrido da execução, gravado pelo rodar_fase3.ps1 (versionado: exceção ao *.log no .gitignore)
  bibliotecas/<slug>/
    epoca-0..3/               snapshot completo da biblioteca do modelo ao fechar cada época (verbetes + INDICE.md + fechamento.json)
    diff__E<n>.{json,md}      o que a época n acrescentou em relação à anterior (irmão de epoca-n/, fora do snapshot)
    diff__E<n>__vs_original.{json,md}   idem, em relação à biblioteca original
    historico.jsonl           uma linha por edição aceita
  <slug>/
    diagnosticos__L0..L3.jsonl   diagnóstico dos 90 casos com cada versão da biblioteca
    propostas__E1..E3.jsonl      propostas de edição e a decisão do validador, por época
  avaliacao_fase3.json, resumo_fase3.json      métricas por modelo/época/partição
  comparacao_fases.json/.md                    2-A × 2-B × Fase 3 lado a lado
  revisao_edicoes__<slug>.md                   amostra de até 30 edições aceitas por modelo, para o Eric marcar Correta/Parcial/Errada
  relatorio_fase3.html                         relatório navegável
../graficos/12-…17-…          figuras 12–17 na pasta comum de gráficos (resultados_alvo/graficos/); só o piloto grava em fase3_piloto/graficos/
```

<!-- ! Alteração de IA - Revisar: segunda passada de 12/09/2026, o comando da projeção
     ganhou `--modelos` com os quatro modelos.
     ! Motivo: `python executar_fase3.py --so-projecao` sozinho encerra com "the following
     arguments are required: --modelos" (`required=True` no argparse de `executar_fase3.py`);
     o 67,18 h só se reproduz com os quatro modelos na linha de comando, que é o que
     `rodar_fase3.ps1` faz antes da corrida (saída conferida em 12/09/2026). -->
**Estimativa de custo:**

- No plano: **~60 h de máquina** para os 4 modelos × 3 épocas.
- A projeção que o executor imprime, com os ms/token medidos na 2-B, dá **67,18 h**. `--modelos` é obrigatório, e este é o comando que `rodar_fase3.ps1` roda antes da corrida:

```
python executar_fase3.py --so-projecao --modelos granite4.2:8b qwen2.5:7b qwen2.5-coder:7b qwen2.5-coder:3b
```

- O piloto de 10 casos (`-Piloto`) rodou em 12/09/2026 em 00h13, `qwen2.5-coder:3b`, 1 época, 0 de 6 propostas aceitas. Ele valida o encanamento, não o custo dos quatro modelos.
- A bateria é **retomável**: interromper com Ctrl+C e rodar de novo continua da mesma época e do mesmo caso, sem repetir trabalho já fechado.

<!-- ! Alteração de IA - Revisar: em 21/09/2026 entraram o parágrafo "Resultado da Fase 3", a subseção "Fase 3-B" e a seção "Ferramentas de apoio".
     ! Motivo: a bateria da Fase 3 rodou em 13–15/09/2026 e o README ainda descrevia só a preparação; a Fase 3-B (executor próprio, sem tocar nos scripts oficiais) e a pasta `ferramentas/` são novas no repositório e ninguém saberia para que servem sem esta descrição. Números só com origem: `resultados_alvo/fase3/fase3.log` e `comparacao_fases.md`. -->
**Resultado da Fase 3 (13–15/09/2026):**

- A bateria rodou na máquina-alvo de 13/09 08:45 a 15/09 18:44 (57h59, sem falhas, Ollama 0.34.0).
- A linha `FIM` do `fase3.log` diz 58h59 porque o script arredondava a hora.
- Foram 2.088 inferências, e os resultados estão em `resultados_alvo/fase3/` (commit `b9f9ad9`).
- As tabelas por modelo e fase estão em `resultados_alvo/fase3/comparacao_fases.md`.
- A leitura está no Memorial (`Documentacao/memorial/3-resultados-e-analises/`, relatório e comparação preenchidos em 22/09/2026).
- **Decisão do modelo (22/09/2026, decisão 52): `qwen2.5:7b` com a biblioteca no estado L1**, pela regra pré-registrada (`decidir_modelo.py`, que grava `resultados_alvo/fase3/decisao_modelo.md`).
- Números da decisão: 91,7% de acurácia balanceada nos 36 casos de avaliação, sem veto por autoenvenenamento; P(top-1) de 77,6% no bootstrap.
- Análise completa em `Documentacao/memorial/3-resultados-e-analises/analise-decisoria-modelo-final.md`.
- As tabelas do Memorial saem de `gerar_tabelas_relatorio_fase3.py` como blocos conferidos por `--check` (`resultados_alvo/fase3/tabelas_relatorio.md`).

### Fase 3-B: ponte de versão e testes complementares

Depois da bateria o Ollama atualizou sozinho de 0.34.0 para 0.34.1 e, em 30/09,
para 0.34.4. Qualquer inferência nova passa antes por uma **ponte de versão** (L0
nos 36 casos de avaliação) que mede se o runtime novo reproduz o antigo; só então os
testes complementares escolhidos em 23/09/2026 (decisão 56): os 36 casos inéditos,
que rodaram em 28/09, e a troca cruzada de bibliotecas entre modelos, que rodou de
30/09 para 01/10; a sonda de detecção de correção, a ablação base × instruct e o
experimento do recuperador entraram depois. Tudo roda por um executor **próprio**, que
lê **cópias** dos snapshots oficiais e nunca altera `executar_fase3.py`,
`estrategias.py`, `evolucao_biblioteca.py` nem `resultados_alvo/fase3/`.

| Script | O que faz | Como rodar |
|---|---|---|
| `executar_fase3b.py` | Modos `ponte`, `cruzada` (`--doador`, `--versoes`), `texto_max` (`--texto-max`, só granite), `a5` e `ineditos`; copia o snapshot pedido para a pasta da saída, grava `condicoes_3b.json` e `maquina.json` e chama a "passada final" de `executar_fase3.rodar_epoca` (só diagnóstico). | `python executar_fase3b.py --modo ponte --saida fase3b_ponte --modelos …` |
| `avaliar_fase3b.py` | Avalia a saída de um modo: os quatro primeiros delegam a `avaliar_fase3.avaliar_saida`; `ineditos` agrega com o gabarito de cada registro. | `python avaliar_fase3b.py --saida fase3b_ponte` |
| `testar_fase3b.py` | Testes sem LLM (cópia preserva o hash, modos aplicam e restauram `TEXTO_MAX`/`CONDICAO`, área oficial intocada antes e depois da suíte). | `python testar_fase3b.py` |
| `rodar_fase3b.ps1` | Orquestrador: testes, um modelo por vez com checagem de RAM (pula e lista o modelo se faltar memória; relançar retoma), avaliação ao fim. | `powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo ponte -Saida fase3b_ponte` |
| `decidir_modelo.py` (+ `pesos_decisao.json`, `gerar_graficos_decisao.py`) | Decide modelo e estado da biblioteca pela regra pré-registrada (decisão 36) e mede a robustez; grava `decisao_modelo.json/.md` (documento derivado) e a figura 18. | `python decidir_modelo.py --saida fase3 --saidas-3b fase3b_ponte` (`--check` confere) |
| `gerar_tabelas_relatorio_fase3.py` | Tabelas do relatório da Fase 3, da comparação entre fases e da análise decisória (Memorial) a partir de `resumo_fase3.json`, `comparacao_fases.md`, `decisao_modelo.md` e `fase3.log`, como blocos `<!-- tabela:NOME -->`; `--check` acusa qualquer bloco colado que difira do regerado. | `python gerar_tabelas_relatorio_fase3.py --saida fase3 [--check]` |
| `sonda_correcao.py` | Sonda de **detecção de correção** (28/09/2026, decisão 58): roda uma época de aprendizado do executor oficial sobre uma cópia de um snapshot fechado, só com os casos corrigidos, e imprime o que o modelo diagnosticou e propôs ao rever um caso cuja documentação (escrita por ele mesmo) ficou desatualizada; saída em `resultados_alvo/<saida>/`. | `RESULTADOS_DIR=resultados_alvo python sonda_correcao.py --saida fase3b_correcao --modelo qwen2.5:7b --versao 1 --casos efe-3 efe-10` |
| `curar_biblioteca.py` | Curadoria da biblioteca L1 do `qwen2.5:7b` (29/09/2026, ficha 2), em dois passos (`--listar` e `--curar`, descritos abaixo da tabela); grava `curadoria.json`. | `RESULTADOS_DIR=resultados_alvo python curar_biblioteca.py --listar` |
| `comparar_qwen_coder.py` | Comparativo `qwen2.5:7b` × `qwen2.5-coder:7b` em todas as fases (29/09/2026, ficha 4); grava `resultados_alvo/fase3/comparativo_qwen_coder.{json,md}`. | `RESULTADOS_DIR=resultados_alvo python comparar_qwen_coder.py` |
| `experimento_recuperador.py` | Experimento offline do recuperador (29/09/2026, ficha 11f): BM25 com sinais × embedding denso (`embeddinggemma:300m`, consulta por termos e por texto) × híbrido RRF. | `RESULTADOS_DIR=resultados_alvo python experimento_recuperador.py --embedding embeddinggemma:300m` |
| `analisar_fase3b.py` | Análise de fechamento da Fase 3-B (01/10/2026); grava `resultados_alvo/fase3/analise_fase3b.{json,md}`. | `RESULTADOS_DIR=resultados_alvo python analisar_fase3b.py [--check]` |

O que não coube nas células da tabela:

- `sonda_correcao.py`, desde o P5 (03/11/2026):
  - `--recuperacao-por-id`: os verbetes ligados ao caso pelo id entram no contexto, por `biblioteca_fase4.com_recuperacao_por_id`.
  - `--origem`: outra época fechada no lugar da L1 oficial.
  - `rodar_sonda` e `resumo_da_sonda`: chamados pelo modo `biblioteca` de `executar_fase4.py` na mesma sessão do Ollama.
  - `menciona_correcao`: a resposta fala da correção registrada?
- `decidir_modelo.py`:
  - Mede a robustez com bootstrap, estabilidade, Pareto e escore ponderado com sensibilidade.
  - Pareia as saídas da 3-B com a Fase 3 e apura a revisão das edições.
- `curar_biblioteca.py`:
  - `--listar` escreve a planilha `resultados_alvo/fase3/curadoria_L1__qwen2.5_7b.md` (40 edições da época 1, 10 com veredito da planilha oficial).
  - `--curar --destino ../biblioteca_producao` reconstrói a cópia de produção a partir da época 0, reaplicando só o que não for *Errada*, depois de conferir que reaplicar tudo reproduz o hash oficial; grava `curadoria.json`.
- `comparar_qwen_coder.py`:
  - Faz tabelas, o confronto caso a caso (McNemar exato), o confronto nos 36 inéditos por versão e por classe (06/10/2026) e a lista de toda célula em que o Coder fica à frente.
  - `--colar` cola os blocos em `Documentacao/memorial/3-resultados-e-analises/comparativo-qwen25-7b-vs-coder-7b.md`; `--check` confere.
- `experimento_recuperador.py`:
  - Roda com k = 1/3/5, nos 90 oficiais e nos 36 inéditos, com as bibliotecas L0/L1/L3.
  - Saída em `resultados_alvo/recuperador/` (`.json` registro, `.md` derivado com `--check`).
- `analisar_fase3b.py`:
  - Cobre as pontes de versão, os casos que mudam entre corridas iguais, os inéditos somados aos oficiais (72 casos) e a troca cruzada pareada contra a ponte, contra a própria biblioteca e contra o doador.
  - Desde 06/10/2026 traz também o Coder 7B contra o qwen nos mesmos inéditos (corrida 7) e a adesão cega com a L3 própria (corrida 5).
  - `--colar` cola os blocos em `Documentacao/memorial/3-resultados-e-analises/fase-3b-relatorio.md`; `--check` confere.

Cada modo grava em `resultados_alvo/<saida>/` a mesma árvore da Fase 3 (snapshots
copiados em `bibliotecas/<slug>/`, `diagnosticos__L<n>.jsonl` por modelo,
`avaliacao_fase3.json`, `resumo_fase3.json`) mais `condicoes_3b.json` (modo, doador,
versões, teto de texto, condição, versão do Ollama). A ponte de 21/09/2026 cobriu
`qwen2.5-coder:3b`, `qwen2.5:7b` e `qwen2.5-coder:7b` (b/c 0/0, 1/1 e 0/0 nos 36:
pareáveis com a Fase 3); o `granite4.2:8b` foi pulado duas vezes por RAM (8 GB
exigidos, 7,8 GB livres) e ficou fora da 3-B (decisão 52).

<!-- ! Alteração de IA - Revisar: parágrafo novo (01/10/2026) com o resultado da Fase 3-B, a linha de `analisar_fase3b.py` na tabela acima e o estado da 3-B no topo e na tabela de fases.
     ! Motivo: a troca cruzada rodou de 30/09 para 01/10 e era o último teste previsto; o README ainda dizia que ela estava pendente. Números de `resultados_alvo/fase3/analise_fase3b.json`. -->
**Resultado da Fase 3-B (01/10/2026):**

- A segunda ponte, em Ollama 0.34.4, deixou o `qwen2.5-coder:7b` fora do limite (b/c 3/1 nos 36); por isso a troca cruzada é lida contra essa ponte.
- Nos 36 casos inéditos o ganho da biblioteca L1 não reaparece: 72,2% contra 75,0% com a biblioteca original; a L3 chega a 80,6%.
- Na troca cruzada, a biblioteca escrita pelo `qwen2.5:7b` dá 1 caso de saldo ao Coder 7B e tira 4 do Coder 3B, contra 88,9% de acerto quando lida por quem a escreveu.
- Conclusão: o padrão do agente é o modelo com a biblioteca que ele mesmo escreveu (decisão 69).
- Com a mesma entrada, entre corridas iguais mudam de 0 a 3 casos em 36.
- A análise sai de `analisar_fase3b.py`, e o relatório, com a lista de fechamento das Fases 3 e 3-B, está em `Documentacao/memorial/3-resultados-e-analises/fase-3b-relatorio.md`.

<!-- ! Alteração de IA - Revisar: parágrafo abaixo com os testes da 3-B escolhidos pelo Eric em 23/09/2026, os comandos na forma que o Windows PowerShell aceita por -File (listas separadas por vírgula) e o efeito da decisão do modelo no instalador.
     ! Motivo: o texto anterior dizia "testes a escolher"; a escolha saiu (decisão 56) e o comando registrado antes nas pendências, com a lista separada por espaço, falha na vinculação de parâmetros do PowerShell (conferido em 23/09/2026 com um script de teste). O `install.py` passou a baixar o `qwen2.5:7b` e os outros modelos ficam só como registro. -->
**Testes da 3-B escolhidos (23/09/2026, decisão 56), já rodados: os casos inéditos em 28/09 e a troca cruzada de 30/09 para 01/10.**

Na ordem escolhida, primeiro a **troca cruzada**, as bibliotecas L1 e L3 do `qwen2.5:7b` lidas pelos dois Coder nos 36 casos de avaliação:

```
powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo cruzada -Saida fase3b_cruzada_qwen -Doador qwen2.5:7b -Versoes 1,3 -Modelos qwen2.5-coder:7b,qwen2.5-coder:3b
```

Depois os **casos inéditos** (`banco_casos_ineditos.py`: 36 casos novos, 2 por célula classe × nível, escritos só a partir do código do cobaia, ids `lex-16` a `efe-21`), com o `qwen2.5:7b` e o 3B em L0, L1 e L3:

```
powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo ineditos -Saida fase3b_ineditos -Versoes 0,1,3 -Modelos qwen2.5:7b,qwen2.5-coder:3b
```

- As listas vão separadas por **vírgula** (`-File` do Windows PowerShell 5.1 vincula `a b` como dois argumentos e falha).
- Com a decisão tomada, o `install.py` passou a baixar o `qwen2.5:7b` por padrão.
- Os outros modelos ficam só como registro histórico, resultados, gráficos e o veredito de cada um em `Documentacao/memorial/3-resultados-e-analises/analise-decisoria-modelo-final.md` §8.
- O painel do projeto reúne pendências em fichas, roadmap com os comandos prontos e todos os números dos testes numa página só:
  - arquivo: `Documentacao/dashboard/painel-do-projeto.html` (gerado por `ferramentas/gerar_dashboard.py`);
  - publicado em https://claude.ai/artifact/LhXeAccx5NMk1HprycHApN para leitura de qualquer lugar.
- O estado por fase, com o que falta rodar, está em `Documentacao/memorial/roadmap.md`.
- As decisões que esperam resposta, em fichas, estão em `Documentacao/memorial/pendencias.md`.

### Pré-Fase 4: scripts

<!-- ! Alteração de IA - Revisar: linhas novas (01/10/2026) para os scripts da Pré-Fase 4 nas duas tabelas, a fase na tabela de fases e no estado do topo.
     ! Motivo: decisão 70 (pausa de pesquisa antes da Fase 4); os scripts são novos no repositório e o README é a porta de entrada que diz o que cada um faz. -->
| Script | O que faz | Como rodar |
|---|---|---|
| `viabilidade_modelos_grandes.py` | Para cada família de modelo do repositório colibri, diz se cabe no disco e na RAM desta máquina, quanto o disco custaria por token e quanto levaria a nossa resposta mediana nas velocidades medidas por terceiros. | - |
| `sondar_logprobs.py` | Confere com três chamadas o que o Ollama devolve de probabilidade por token (`logprobs`, `top_logprobs`) e traz o gancho `com_logprobs`, que acrescenta os dois campos à chamada de `cliente_ollama.gerar` sem mudar o que ela devolve. | - |
| `sonda_confianca.py` (+ `rodar_sonda_confianca.ps1`) | O modelo decidido com a biblioteca dele nos 36 casos oficiais de avaliação e nos 36 inéditos, com o mesmo executor e o mesmo prompt da Fase 3; grava a probabilidade de cada token em `logprobs__L<n>.jsonl`. | - |
| `analisar_confianca.py` | Analisa a sonda de confiança: acha nos tokens gravados o trecho do rótulo da causa e mede se a probabilidade dele separa acerto de erro. | - |
| `pre_fase4.py` | Pasta dos derivados da fase (`resultados_alvo/pre_fase4/`) e a rotina comum de gravar, conferir (`--check`) e colar os blocos de tabela de cada script no relatório. | - |
| `trilha.py` | A trilha do agente: o arquivo bruto com uma linha JSON por evento, em três camadas que não se misturam. | - |
| `gerar_relatorio_raciocinio.py` | Gera, só da trilha, o relatório para humanos de cada diagnóstico (passo a passo nas três camadas; a resposta certa aparece numa seção só), o índice de cada corrida e os indicadores somados. | - |
| `gerar_atlas.py` | O atlas do projeto com os dados já medidos, pelo método do `expert_atlas` do colibri: para cada versão da biblioteca, em quantos casos de cada classe de defeito cada verbete entrou no contexto. | - |
| `testar_pre_fase4.py` | Testes sem LLM da Pré-Fase 4 (leitura do disco, gancho das probabilidades, conta de viabilidade, sonda de confiança com Ollama de mentira, trilha, relatório de raciocínio, atlas, pastas oficiais intocadas antes e depois). | - |

O que não coube nas células da tabela:

- `viabilidade_modelos_grandes.py` grava `resultados_alvo/pre_fase4/viabilidade_modelos_grandes.{json,md}` (`--check`, `--colar`).
- `sonda_confianca.py`:
  - Grava a probabilidade ao lado do registro, que mantém as 37 chaves oficiais.
  - Com `--curada` (`-Curada` no `.ps1`) roda também a cópia curada da L1 (`biblioteca_producao/`), gravada como L100 e lida como "L1 curada" nas análises (ficha 18).
- `analisar_confianca.py`:
  - Calcula a probabilidade conjunta do trecho do rótulo (a medida principal, fixada antes da corrida), a do primeiro token e a massa das alternativas que levariam a outra causa.
  - Mede se separam acerto de erro (AUROC com intervalo por reamostragem dos casos, risco por cobertura, quantos erros uma parcela de revisão humana pega), ao lado dos dois sinais que não custam inferência.
  - Desde 06/10/2026 mede também o acerto de cada biblioteca e os pares caso a caso (a cópia curada contra a L1 e a L0; contra as corridas anteriores), com a rota da cópia curada recalculada pela busca.
  - Grava `resultados_alvo/pre_fase4/confianca.{json,md}` (`--check`, `--colar`). O script da noite roda a análise no fim.
- `trilha.py`:
  - Cada evento traz o caso, os verbetes que a busca pontuou e entregou, o prompt, a resposta, o que o modelo declarou e o que o código conferiu.
  - O adaptador remonta a trilha das corridas já gravadas, sem rodar modelo, e diz até onde o prompt remontado está provado.
  - `--errata` recupera do git o texto antigo dos dois casos corrigidos em 28/09.
- `gerar_relatorio_raciocinio.py`: `--vitrine` grava as trilhas e os relatórios versionados em `resultados_alvo/pre_fase4/` (`--check`, `--colar`).
  <!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, Q1) o item do relatório v3 e da opção `--v3`.
       ! Motivo: o gerador ganhou a terceira versão do relatório por caso (decisão 104) e a opção que regera uma corrida inteira; sem o item, quem lê a tabela acharia só a vitrine da Pré-Fase 4. -->
  - Desde 07/11/2026 (Pós-Fase 4, pacote Q1), `--v3 --saida <corrida>` grava em `relatorios_v3/` da pasta da corrida o relatório v3 de cada trilha com nó de decisão, no molde do relatório de defeitos da seção 5.5 do CTFL 4.0 (os onze campos da 5.5 primeiro, com severidade, prioridade e estado em branco para o analista; depois os seis blocos do v2 em linguagem direta), mais um índice; `--check` confere. Os verbetes são citados pela camada de leitura (`biblioteca_leitura.py`). O relatório v2 continua igual, byte a byte.
- `gerar_atlas.py`:
  - Mede também a especialização, a validação deixando um caso de fora, as citações e as trocas entre causas de cada corrida e a rota de cada caso.
  - Grava `resultados_alvo/pre_fase4/atlas.{json,md}` (`--check`, `--colar`).

### Fase 4: o agente na tela

<!-- ! Alteração de IA - Revisar: linhas dos módulos da Fase 4 (26/10/2026, pacotes P0 a P2 do plano aprovado) e, em 27/10/2026, a linha do banco de inéditos da ficha 27 e as opções `--banco` (executor) e `--nome`/`--titulo` (avaliador) com a corrida sobre os inéditos; ainda em 27/10/2026 (pacote P3), a linha de `diagnostico_ao_vivo.py` e os modos `calibracao` e `tela`, as leituras `--calibracao`, `--tela` e `--pontes` e os testes do P3 nas linhas de `executar_fase4.py`, `avaliar_fase4.py` e `testar_fase4.py`.
     ! Motivo: a Fase 4 é a do agente na tela e entrou no harness em arquivos novos (navegador, interceptador, poda, caso ao vivo, cenários, orquestrador, avaliação), mais a trilha v2 e o relatório v2 em `trilha.py` e `gerar_relatorio_raciocinio.py`; quem abre o repositório precisa achar cada um pelo nome. O banco de inéditos da Fase 4 é um arquivo a mais no mesmo molde de `banco_casos_ineditos.py` e precisa constar aqui com o seu estado (ainda não conferido pelo Eric, ainda fora do executor). O P3 é o primeiro pacote com modelo: quem for lançar as corridas 16 e 18 precisa achar aqui o módulo do diagnóstico, os modos e o que cada leitura grava. -->
<!-- ! Alteração de IA - Revisar: (01/11/2026, Fase 4, pacote P4) as linhas de `cenarios_fase4.py`, `executar_fase4.py`, `avaliar_fase4.py` e `testar_fase4.py` ganharam a cura de seletor (modo `cura`, leitura `--cura`, catálogo de quebras, testes do P4) e entrou a linha de `cura_seletor.py`.
     ! Motivo: o pacote P4 é o da cura de seletor e da corrida 19; quem abre o repositório precisa achar o módulo e os modos pelo nome. -->
<!-- ! Alteração de IA - Revisar: (04/11/2026, Fase 4, pacote P6) as linhas de `cenarios_fase4.py`, `executar_fase4.py`, `avaliar_fase4.py` e `testar_fase4.py` ganharam os cenários da Fase 5 (catálogo do ensaio, modo `cenarios`, leitura `--cenarios`, testes do P6) e entrou a linha de `linha_de_base_manual.py`.
     ! Motivo: o pacote P6 é o dos cenários da Fase 5 e da corrida 21; quem abre o repositório precisa achar o módulo, o modo e o ajudante da linha de base manual pelo nome. -->
<!-- ! Alteração de IA - Revisar: (04/11/2026 à noite, Fase 4, pacote P7) as linhas de `executar_fase4.py`, `avaliar_fase4.py` e `testar_fase4.py` ganharam a avaliação da própria trilha (modo `avaliacao_trilha`, leitura `--trilha`, testes do P7) e entrou a linha de `avaliacao_trilha.py`.
     ! Motivo: o pacote P7 é o da avaliação da trilha e da corrida 22; quem abre o repositório precisa achar o módulo, o modo e a leitura pelo nome. -->
<!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q1) entraram as linhas de `biblioteca_leitura.py` e `testar_pos_fase4.py`, e a pasta `biblioteca_producao_leitura/` na árvore do repositório acima.
     ! Motivo: o pacote Q1 é o do relatório v3 no molde da seção 5.5 do syllabus e da camada de leitura dos verbetes (decisões 103 e 104); quem abre o repositório precisa achar o gerador, a pasta e os testes pelo nome. -->
<!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q2) entrou a linha de `filtros_de_texto.py`, e a de `testar_pos_fase4.py` passou a cobrir o Q2.
     ! Motivo: o pacote Q2 é o dos filtros determinísticos de prolixidade e objetividade (plano da Pós-Fase 4, seção 3.3); quem abre o repositório precisa achar o módulo, a calibração e a leitura pelo nome. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, ficha 114, decisão 176) entrou a linha de `etapas_ao_vivo.py`.
     ! Motivo: a hora de cada etapa passou a ser gravada nas corridas do botão do hub, por um arquivo novo e uma opção do executor desligada por padrão; sem a linha, a tabela não diria onde ficam as marcas nem que elas não valem para as corridas de medida. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, coletânea da banca) entraram as linhas de `coletanea.py` e `testar_coletanea.py`, e a de `testar_central.py` passou a citar os testes da coletânea.
     ! Motivo: o botão do hub ganhou os erros sorteados da coletânea (decisões 193 a 197); sem as linhas, a tabela não diria onde estão as cartas, a conferência do gabarito e o sorteio. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, ficha 113, decisão 175) entrou a linha de `hub_molde.py`, e a de `testar_central.py` passou a citar os testes do molde visual.
     ! Motivo: o molde visual do hub ficou num arquivo novo; sem a linha, a tabela dos módulos não diria de onde saem os diagramas da página. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, ficha 109, decisão 170) as linhas de `hub.py`, `hub_dados.py` e `hub_pagina.py` ganharam o que mudou com o hub como central aberta pelo `Cobaia.exe`, e entrou a linha de `testar_central.py`.
     ! Motivo: o Eric pediu o hub como central de tudo; sem as frases, a tabela continuaria descrevendo um hub que só abre pela linha de comando e só mostra o comando de rodar. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacotes Q6 e Q7) entraram as linhas de `hub.py`, `hub_dados.py`, `hub_revisao.py`, `hub_pagina.py`, `testar_hub.py` e `rodar_fumaca_q7.ps1`, a de `impacto_git.py` ganhou o que o Q7 acrescentou, e a linha da Pós-Fase 4 na tabela das fases passou a citar os dois pacotes. A contagem dos testes vem de `resultados_alvo/fase4/hub.json`, lida por script.
     ! Motivo: os dois pacotes foram feitos em 25/11/2026 (decisões 152 e 157); sem as linhas, quem procura o hub ou a seleção pelo Git na tabela dos módulos não acharia nenhum dos arquivos. -->
<!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q4) entraram as linhas de `progresso.py`, `impacto_git.py` e `rodar_fumaca_progresso.ps1`, e a de `testar_pos_fase4.py` passou a cobrir o Q4.
     ! Motivo: o pacote Q4 é o da barra de progresso e do protótipo da seleção pelo diff do Git (plano da Pós-Fase 4, seções 3.5 e 3.7); quem abre o repositório precisa achar os módulos, os derivados e os testes pelo nome. -->
<!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q3) entrou a linha de `arvore_de_decisao.py`, e a de `testar_pos_fase4.py` passou a cobrir o Q3.
     ! Motivo: o pacote Q3 é o da árvore de decisão por caso (plano da Pós-Fase 4, seção 3.4); quem abre o repositório precisa achar o módulo, a pasta `arvores/` e os testes pelo nome. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, pacote F2) a linha de `linha_de_base_manual.py` passou a dizer que o ajudante está na versão 2 do protocolo, entrou a linha de `testar_linha_de_base.py`, e a lista dos comandos do ajudante, mais abaixo, ganhou os da versão 2.
     ! Motivo: (o tutorial do integrante, `tutorial_do_integrante.py` e o comando `tutorial`, entrou no mesmo dia pela decisão 135.) A linha dizia "quatro comandos", e o ajudante agora grava o registro da sessão e tem o `entregar`, o `treino`, o `planilha`, o `perfil` e os textos fixos (decisão 131); quem abre o repositório precisa achar pelo nome a bateria desses comandos e saber qual deles o facilitador usa em cada hora da sessão. -->
<!-- ! Alteração de IA - Revisar: (18/11/2026, código da corrida 28b, decisões 145 e 146) entrou a linha de `rodar_sondagem_frio.ps1`, e a de `rodar_fase5.ps1` passou a dizer que a noite é a corrida 28b, a frio, e o que a leitura ganhou.
     ! Motivo: a corrida 28 não vale como medida e a noite foi refeita em pasta nova, uma repetição por vez; quem abre o repositório precisa achar pelo nome a sondagem que vem antes da noite. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, pacote F1) entraram as linhas de `avaliar_fase5.py`, `testar_fase5.py` e `rodar_fase5.ps1`.
     ! Motivo: são a leitura da Fase 5, a bateria dela e o lançador da noite medida (plano aprovado da Fase 5, seções 3, 4.6 e 5); quem abre o repositório precisa achar pelo nome o arquivo que lê a corrida 28 e a planilha da linha de base manual e o comando que o Eric lança. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026, decisões 120 e 121) entraram as linhas de `experimento_segundo_passe.py` (corrida 26), `portoes_de_edicao.py` (medida M1), `experimento_analista.py` (corrida 27) e `rodar_fila_pre_fase5.ps1` (a fila das corridas 25, 26 e 27); os modos e as leituras das duas corridas entraram nas tabelas de `executar_fase4.py` e de `avaliar_fase4.py`, mais abaixo.
     ! Motivo: são os experimentos em texto e a medida sem modelo que o Eric pediu antes da Fase 5 (fichas 66 e 67); quem abre o repositório precisa achar os módulos, as prévias sem modelo e o lançador pelo nome. A corrida 25 (`experimento_sem_notas.py` e `rodar_experimento_sem_notas.ps1`) ainda não tem linha nesta tabela. -->
| Script | O que faz | Como rodar |
|---|---|---|
| `ambiente_fase4.py` | (P0) Grava `resultados_alvo/fase4/ambiente.json` com as versões do Python, do Playwright, do navegador e do Ollama, o canal do navegador e o que a máquina tem das cobaias (`--check` compara com a máquina atual). | - |
| `navegador.py` | (P0) Abre o Chromium fixo do Playwright em headless (ou o Edge pelo canal `msedge`) e captura a árvore de acessibilidade como texto (snapshot ARIA) e como nós (papel, nome, profundidade, atributos); `--fixture URL` grava uma amostra em `fixtures_fase4/`. | - |
| `interceptador.py` | (P2) Escuta as chamadas da página à CobaiaAPI (método, caminho, status, tempo, hash do corpo) e monta a aresta "chamada HTTP" entre a página PHP e a rota. | - |
| `poda.py` | (P2) A poda em código: reduz a árvore ao que o roteiro toca e ao entorno, na forma textual dos casos gravados, com contagens e regras; compara o corpo HTTP com o contrato textual e devolve só o diff e o trecho em disputa. | - |
| `caso_ao_vivo.py` | (P2) O caso ao vivo no formato dos casos gravados, sem gabarito: contrato, sintoma e a montagem com as chaves que o prompt congelado conhece. | - |
| `cenarios_fase4.py` | (P2) O catálogo de cenários das duas cobaias em dados, o executor que roda os passos no Playwright e o critério de Task Success da Fase 5; cresceu nos pacotes P4 e P6 (lista abaixo). | - |
| `diagnostico_ao_vivo.py` | (P3) O diagnóstico ao vivo do agente, sem gabarito: contexto da busca, prompt congelado, uma inferência com as probabilidades por token e o registro com as 37 chaves oficiais; lista por pacote abaixo. | - |
| `cura_seletor.py` | (P4) A cura de seletor, sem modelo: gera os seis candidatos da árvore podada e do alvo registrado na corrida de referência, verifica cada um em código e escolhe o primeiro que passa. | - |
| `biblioteca_fase4.py` | (P5) A biblioteca em produção e o ciclo de correção, sem mudar `evolucao_biblioteca.py`; lista abaixo. | - |
| `banco_casos_ineditos_fase4.py` | (ficha 27) Mais 36 casos inéditos para o conjunto de avaliação (2 por célula classe × nível, ids `lex-22` a `efe-27`, no mesmo formato de `banco_casos.py`). | - |
| `executar_fase4.py` (+ `rodar_fase4.ps1`) | Orquestrador no molde do da 3-B, com um modo por corrida (tabela de modos abaixo). | - |
| `avaliar_fase4.py` | Lê as corridas e grava os derivados em `resultados_alvo/fase4/`, com uma opção por leitura (tabela abaixo). | - |
| `testar_fase4.py` | Testes sem LLM da Fase 4, listados por pacote abaixo. | - |
| `linha_de_base_manual.py` | (P6; Fase 5, F2) O ajudante da sessão da linha de base manual da Fase 5 ([protocolo](Documentacao/memorial/5-metodo-e-ferramental/protocolo-linha-de-base-manual.md), versão 2): arma cada cenário pelas mesmas funções da corrida, grava o tempo num registro da sessão (`resultados_alvo/fase5_manual/sessao.jsonl`) e preenche a planilha a partir dele (lista dos comandos abaixo). | `python linha_de_base_manual.py armar --vez 1 3` |
| `tutorial_do_integrante.py` | (Fase 5, decisões 135 e 136) O tutorial que os integrantes da linha de base manual leem antes de começar: o conteúdo em blocos, de onde saem o Markdown do Memorial (`Documentacao/memorial/5-metodo-e-ferramental/tutorial-do-integrante.md`) e o trecho que abre a página de cada sessão, com o botão Começar no fim. Exemplos de um sistema inventado, nada das cobaias. | `python linha_de_base_manual.py tutorial --gravar` |
| `sessao_pelo_artefato.py` | (Fase 5, decisão 136) A sessão da linha de base manual por uma página publicada: captura aqui o material dos dez cenários e do treino (`resultados_alvo/fase5_material/material.json`), monta a página de cada integrante (`Documentacao/dashboard/sessao-integrante-N.html`) e traz para o registro a sessão que a página gravou, rodando o roteiro de verdade com os seletores. | `python linha_de_base_manual.py paginas --gravar` |
| `testar_linha_de_base.py` | Testes sem LLM do ajudante da linha de base manual (Fase 5, F2): o registro da sessão, o `entregar`, o `conferir`, a planilha preenchida pelo registro, o treino, o perfil, os textos fixos colados no protocolo, os comandos da versão 1 como eram, uma sessão inteira aceita pela leitura de `avaliar_fase5.py`, e o aviso do integrante com a anulação decidida na importação (decisão 137). Cobaias, banco, navegador, teclado e relógio são trocados por versões de teste. | `python testar_linha_de_base.py` |
| `avaliacao_trilha.py` | (P7) A avaliação da própria trilha (especificação da trilha, seção 12); lista abaixo. | usado por `executar_fase4.py --modo avaliacao_trilha` e `avaliar_fase4.py --trilha` |
| `corridas_em_texto.py` | (decisões 91 e 92) As corridas 23 e 24, em texto: as condições do experimento como transformação do prompt pronto, a leitura da linha CAUSA_RAIZ inteira e os resumos das duas. | modos `experimento_prompt` e `ineditos` de `executar_fase4.py` |
| `conferir_corte_tela.py` | (decisões 90, 96, 97 e 99) Hoje compara com as corridas 18d, 18e e 21d, diz se o prompt ficou igual byte a byte, mede com o Ollama os que mudaram de tamanho (`--medir-tokens`) e grava `teto_prompt_tela.json`; as conferências anteriores ficam em `corte_prompt_tela.json` e `busca_prompt_tela.json`. Monta sem modelo, com as cobaias de verdade, o prompt das corridas 18c e 21c e compara com o guardado: tokens estimados, verbetes recuperados e verbete certo. | grava `resultados_alvo/fase4/corte_prompt_tela.json` |
| `gerar_conferencia_ineditos.py` | (decisão 92) O documento da conferência dos 36 inéditos: cada caso, o que a corrida 17 viu e a pré-análise. | grava `resultados_alvo/fase4/conferencia_ineditos.{json,md}` |
| `biblioteca_leitura.py` | (Pós-Fase 4, Q1, decisão 103) A camada de leitura dos verbetes: gera um arquivo por verbete de `biblioteca_producao/` em `biblioteca_producao_leitura/` (mesmo id e mesmos campos do cabeçalho, mais os blocos "O que é", "Como aparece na tela", "O que conferir" e "Onde está no código"; notas do modelo rotuladas como texto do modelo) e confere a camada contra a biblioteca. Um arquivo com `curado: sim` no cabeçalho nunca é regravado. A biblioteca que o modelo lê não muda. | `python biblioteca_leitura.py --gerar` e `--check` |
| `filtros_de_texto.py` | (Pós-Fase 4, Q2) Os filtros determinísticos de prolixidade e objetividade: mede qualquer texto que chega ao analista (relatório v3, camada de leitura, frase do modelo) e devolve as oito métricas da base D do levantamento §6.15.4, cada uma com o limiar e a fonte (palavras por frase, Flesch adaptado ao português com separador silábico próprio, preenchimento e jargão por listas fechadas, repetição de trigramas, compressão, densidade do domínio, tamanho só como covariável). `--calibrar` mede o corpus de referência (os "! Motivo:" dos comentários de IA do repositório e o exemplo canônico do resumo técnico do Eric, sem copiar texto) e grava os limiares no percentil 95; `--medir` lê arquivos contra eles. Só biblioteca padrão. | `python filtros_de_texto.py --calibrar [--check]` grava `resultados_alvo/fase4/limiares_texto.json`; `python filtros_de_texto.py --medir <arquivo.md>` |
| `arvore_de_decisao.py` | (Pós-Fase 4, Q3) A árvore de decisão de cada caso, lida da trilha v2 pelo mesmo leitor do relatório v3 e emitida em Markdown (para o analista) e em JSON (para o hub do Q6): um bloco por decisão, na ordem (o que o modelo lê depois da poda e por qual regra; que verbetes entram, com os que ficaram de fora e o sinal que decidiu; a causa contra a segunda, com a confiança em palavras e a taxa de acerto da faixa na calibração, a evidência e a divergência; a cura, quando houve, com os candidatos descartados e o motivo). Cada afirmação leva o rótulo de origem (observado, conferido, declarado, desconhecido; o desconhecido nunca vira percentual), e as linhas do modelo ficam à parte como texto do modelo. Grava `arvores/` (um `.md` e um `.json` por trilha, mais `INDICE.md` e `INDICE.json`) na pasta da corrida, sem tocar no resto, e mede cada Markdown com os filtros do Q2. | `RESULTADOS_DIR=resultados_alvo python arvore_de_decisao.py --saida fase4_tela_v4 [--check]`; `--trilha <id>` imprime uma árvore; `--pasta <pasta>` no lugar de `--saida` |
| `progresso.py` | (Pós-Fase 4, Q4) A barra de progresso da inferência: estima o tempo em duas fases com as taxas gravadas das respostas anteriores do mesmo modelo nesta máquina (prefill pelos tokens do prompt, estimados pelos caracteres, divididos pela taxa de prefill; geração pela mediana de tokens gerados dividida pela taxa de geração, com o teto como máximo), começa indeterminada com a etapa nomeada, vira determinada sem trocar de forma, nunca recua, chega a 90% na estimativa e segue devagar depois, e Ctrl+C grava "cancelado". Observa a chamada ao modelo por dentro de `cliente_ollama` (`observando`), sem mudar o corpo enviado nem o registro; grava `progresso.json` e `progresso_medidas.jsonl` na pasta da corrida; no terminal redesenha a linha, num log imprime só os marcos. Só biblioteca padrão. | `RESULTADOS_DIR=resultados_alvo python progresso.py --taxas [--check]` grava `resultados_alvo/fase4/taxas_progresso.{json,md}`; `--erro [--check]` grava `erro_progresso.{json,md}`; `--fumaca <pasta da corrida>` resume as medidas de uma corrida real em `fumaca_progresso.{json,md}`; `--demo` mostra a barra sem modelo; a barra entra sozinha em `executar_fase4.py` nos modos com modelo |
| `impacto_git.py` | (Pós-Fase 4, Q4; protótipo do Q7) A seleção de cenários pelo diff do Git, sem ligar ao agente nem ao hub: o mapa dos verbetes (`arquivos:` e `endpoints:` do cabeçalho da biblioteca de produção, só leitura) e dos cenários (página, páginas abertas pelos passos, includes do PHP, endpoint e os verbetes e arquivos ligados a ele); dado o `git diff --name-only` entre dois commits, diz quais cenários e verbetes são atingidos e por quê, com as três regras da base E (arquivo da aplicação fora do mapa roda tudo, nunca nada; rodada completa periódica; o que ficou de fora é registrado para a conferência contra a rodada completa). Só comandos git de leitura. | `RESULTADOS_DIR=resultados_alvo python impacto_git.py --prova [--check]` grava `resultados_alvo/fase4/impacto_git.{json,md}` (a seleção em cada par de commits que mexeram nas cobaias); `--desde <commit> [--ate HEAD]` mostra a seleção para o que mudou; `--mapa` imprime o mapa; desde 25/11/2026 (Q7) também decide a corrida: `decidir` e `decidir_para_a_corrida` (o modo completa, selecionada ou nada, com as três regras, o diff do último commit testado até a pasta de trabalho e o que ainda não foi commitado nas cobaias), o registro `resultados_alvo/hub/commits_testados.jsonl` (`registrar`, `ler_registro`), `--decidir`, `--conferir <selecionada> --completa <completa>` (a regra 3, gravada na pasta da corrida selecionada) e `--conferir-historico [--check]`, que grava `resultados_alvo/fase4/conferencia_git.{json,md}` |
| `hub.py` | (Pós-Fase 4, Q6) O servidor do hub central: `python hub.py` sobe o `http.server` só em `127.0.0.1` (porta 8765) e abre a página de revisão; `--corridas a,b` escolhe as pastas, `--permitir-execucao` libera o botão que lança o `rodar_fase4.ps1`, `--conferir` monta todos os casos sem subir servidor e `--resumo [--check]` grava `resultados_alvo/fase4/hub.{json,md}`. Atende a página, o estilo, o programa, a lista, o caso, a revisão, a corrida ao vivo, a execução, a seleção pelo Git e o trace; não serve arquivo do disco, só aceita gravação em JSON vinda do próprio endereço e grava tudo como analista. Desde a ficha 109 (decisão 170) é a central aberta pelo `Cobaia.exe`: com `--pelo-exe` (que o `run.py` passa ao subi-lo) o botão de rodar fica liberado e chama o `executar_fase4.py --modo cenarios --casos 10 --cobaias-no-ar` direto, depois de conferir que o Ollama responde (`garantir_ollama_no_ar`); `/api/central` diz se o site, a API e o Ollama respondem e dá os atalhos, e `/api/metricas` entrega as métricas por corrida. Desde 26/11/2026 (decisão 177) o hub serve em `/painel` o painel do projeto desta máquina, lido do disco, com regras próprias e isolado do resto, e `/api/central` diz se ele existe e se foi gerado antes da última mudança em `pendencias.md`, `roadmap.md` ou `decisoes.md` |
| `hub_dados.py` | (Pós-Fase 4, Q6) `Acervo`: lê as trilhas v2 das corridas do hub (por padrão 18d, 21d, 24 e 28b) e monta em memória a lista de casos, as iterações do mesmo caso, o caso com o relatório v3 em blocos, a evidência, a árvore e os eventos, e o que mudou entre duas iterações; `AoVivo`: a corrida que gravou `progresso.json` por último e o último diagnóstico dela. Só lê. Desde a ficha 109: o acervo acha sozinho as pastas `hub_<data>_<hora>` das corridas lançadas pelo botão (`descobrir=False` desliga), e `metricas` monta, por corrida, os casos, a confiança e, do `cenarios.jsonl`, as execuções, o Task Success, a detecção e o tempo médio de reparo (a média dos cenários, a conta da leitura da Fase 5), além do resultado da Fase 5 copiado de `fase5/medicao.json` |
| `hub_revisao.py` | (Pós-Fase 4, Q6) A revisão: um JSONL por caso em `resultados_alvo/hub/revisoes/`, só com acréscimo (comentário preso a um trecho, estado da conversa, veredito de cinco valores, os campos da seção 5.5, a causa corrigida e a marca de lido); `validar` recusa veredito, 5.5 e causa em nome do agente; `estado` refaz o que a página mostra |
| `hub_pagina.py` | (Pós-Fase 4, Q6) A apresentação: `md_para_html` (todo texto escapado antes da marcação), `arvore_para_html`, e a página, o estilo e o programa servidos em `/`, `/hub.css` e `/hub.js`, sem biblioteca de fora. Desde a ficha 109 a página abre na vista "Início" (o que está no ar e os atalhos) e tem a vista "Métricas", ao lado do caso e da "Corrida ao vivo" |
| `testar_hub.py` | Testes do hub, sem LLM e sem banco: 44 testes, 11 deles abrindo a página no Chromium do Playwright sem janela (com o Python do PATH esses e os do trace são pulados com aviso; rodar com `../.venv/Scripts/python.exe testar_hub.py`) |
| `etapas_ao_vivo.py` | (Pós-Fase 4, ficha 114, decisão 176) As marcas da hora de cada etapa do agente: `marcar(etapa, caso)` acrescenta uma linha a `etapas_ao_vivo.jsonl`, na pasta da corrida, quando a corrida foi lançada com `executar_fase4.py --etapas-ao-vivo` (desligada por padrão; só o botão do hub passa); desligado, volta sem fazer nada. `ler` e `tempos_por_caso` são o que o hub usa para o tempo das seis etapas e para a etapa acesa ao vivo. As chamadas ficam em `Tela.rodar_caso`, `Cura.executar`, no laço dos cenários e em `diagnostico_ao_vivo.diagnosticar` |
| `hub_molde.py` | (Pós-Fase 4, molde visual, ficha 113) O estilo e o programa dos diagramas da página do hub, em SVG gerado no navegador, sem biblioteca de fora: a linha de produção de cada caso (seis etapas, três saídas e a trilha, com o estado, o tempo gravado e o cartão que amplia), a rede da decisão, o desenho de como as peças se ligam e os gráficos de barras das métricas; `hub_pagina.py` junta o `CSS` e o `JS` dele ao que a página serve, e os dados vêm de `hub_dados.processo_do_caso` (a etapa sem tempo gravado sai sem tempo, nunca estimada). `hub.py --botao [--check]` grava o resumo das corridas lançadas pelo botão em `resultados_alvo/fase4/botao_do_hub.{json,md}` |
| `coletanea.py` | (27/11/2026, coletânea da banca, decisões 193 a 197) A coletânea de erros sorteados do botão do hub: 64 cartas no formato dos cenários do ensaio (42 de contrato da API, com a prova em `reproducao.jsonl` da corrida 17 ou em `cenarios.jsonl` da 28b; 16 de localizador, com a prova em `cura.jsonl` da corrida 19; 6 sem erro, com a prova na linha da referência do `fase4.log`); `validar` confere o gabarito de cada carta contra o código da API (lido pelo `ast`, sem importar o FastAPI) e contra a prova; a pilha é a ordem do SHA-256 de "número|carta"; `sortear` tira as próximas cartas a partir da posição lida de `resultados_alvo/hub/sorteios.jsonl`, e `gravar_sorteio` grava o `sorteio.json` na pasta da corrida e a linha no registro. `python coletanea.py --listar`, `--conferir` e `--sortear --numero N --quantas k --posicao p` |
| `testar_coletanea.py` | Testes da coletânea, sem LLM, sem cobaias e sem banco: 17 testes (as 64 cartas, o gabarito pelo modo, as classes, os dez da medida marcados, a conferência recusando carta errada, a pilha refeita só com o SHA-256, nenhuma repetição até a pilha acabar, a posição pelo registro e o comando que refaz a lista) |
| `testar_central.py` | Testes do hub como central aberta pelo `Cobaia.exe` (ficha 109) e do molde visual (ficha 113: o processo do caso, a rede, a etapa ao vivo e a página), sem LLM, sem banco e sem bater nas portas de verdade: o `run.py` subindo o hub e encerrando os três processos, o `Cobaia.py` abrindo uma aba só (e voltando ao site e à API quando o hub não sobe), a opção `--cobaias-no-ar` do executor, a corrida lançada pelo hub aberto pelo `.exe`, a conferência do Ollama, a descoberta das corridas `hub_...`, `/api/central`, `/api/metricas` (com o tempo de reparo da 28b e da 21d conferido contra as leituras gravadas) e a página; desde 27/11/2026, também a coletânea da banca (as opções do botão e o comando, a recusa fora do `.exe` e com a pilha vazia, o log escondido enquanto a rodada roda, a carta escondida até a resposta, a grade, a conferência do mesmo agente da medida e o resumo do botão separando as cartas sem erro); rodar com `../.venv/Scripts/python.exe testar_central.py` |
| `rodar_fumaca_q7.ps1` | (Pós-Fase 4, Q6 e Q7) Lançador da corrida curta com o modelo: os dez cenários, uma repetição, com `-Selecao git -Desde 717f68c2 -TraceNaFalha`, depois `impacto_git.py --decidir`, `--conferir` contra a corrida 28b e a lista dos traces; para a janela do Eric |
| `testar_pos_fase4.py` | Testes sem LLM da Pós-Fase 4 (Q1: o relatório v3 e a camada de leitura, com as trilhas gravadas das corridas 18d, 21d e 24, o hash do prompt fixo e o da biblioteca; Q2: os filtros de texto com três textos de controle, a separação silábica conferida em amostra, o corpus sem cópia de texto, a calibração, a leitura antes e depois com `--check` e a fumaça de que todo relatório v3 passa; Q3: os rótulos de origem e o desconhecido sem percentual, a confiança em palavras com e sem calibração, a árvore de um caso de teste, dois casos reais com divergência e um com cura conferidos campo a campo, as 120 trilhas vigentes geradas com cada nó virando decisão e o Markdown passando nos filtros do Q2, a gravação em `arvores/` com `--check` e a fumaça das árvores gravadas; Q4: a estimativa das duas fases com taxas conhecidas, a fração que nunca recua nem para no fim, a barra indeterminada que vira determinada sem trocar de forma, o estado em JSON gravado e lido de volta, o cancelamento, a integração com um Ollama de mentira com o registro e o corpo enviado iguais aos de antes, as taxas e o erro da estimativa extraídos das corridas vigentes com `--check`, a ligação ao executor e ao `.ps1`, e, no protótipo do Git, o mapa sem alterar a biblioteca, a seleção com as três regras, o diff de um repositório temporário e de um commit conhecido e a prova no histórico com `--check`), no formato de `testar_fase4.py`; roda com o Python do PATH, sem a venv. | `python testar_pos_fase4.py` |
| `rodar_pendencias_fase4.ps1` | Fila das corridas 18c, 21c e 23 pelo `rodar_fase4.ps1`, parando na primeira que falhar. | janela do Eric |
| `rodar_fumaca_progresso.ps1` | (Pós-Fase 4, Q4, ficha 60) A fumaça real da barra de progresso num comando só: `rodar_fase4.ps1 -Modo ineditos -Saida fase4_fumaca_progresso -Casos 1`, depois `progresso.py --fumaca` (grava `resultados_alvo/fase4/fumaca_progresso.{json,md}`, com `--check`) e o painel regerado e testado; para na primeira etapa que falhar. | janela do Eric, com o VS Code e o aplicativo Claude fechados (6,5 GB de RAM livre) |
| `experimento_segundo_passe.py` | (decisão 120) A corrida 26, em texto: um segundo pedido de diagnóstico só nos casos das corridas 22 e 24 com o selo baixo ou a FONTE divergente, com os três verbetes seguintes da mesma busca, e a escolha entre as duas respostas por regra em código fixada antes. | modo `segundo_passe` de `executar_fase4.py`; `python experimento_segundo_passe.py --previa [--check]` grava `segundo_passe_previa.{json,md}` |
| `portoes_de_edicao.py` | (decisão 121) Os três portões por edição da proposta do analista de documentação (a forma de instrução, os filtros de texto e a busca) e a medida M1: os três aplicados, sem modelo, às propostas da corrida 20, contra a revisão humana do lote. | `python portoes_de_edicao.py --m1 [--check]` grava `portoes_m1.{json,md}` |
| `experimento_analista.py` | (decisão 121) A corrida 27, a medida M2: o modelo como analista de documentação nos casos de aprendizado da corrida 20, com instruções próprias (hash gravado em cada registro), o verbete da causa certa e a ficha curta do caso; cada proposta passa por cinco portões em código. | modo `analista` de `executar_fase4.py`; `python experimento_analista.py --previa [--check]` grava `analista_previa.{json,md}` |
| `rodar_fila_pre_fase5.ps1` | Fila das corridas 25, 26 e 27: o lançador da corrida 25 (com a ponte da versão do Ollama), `rodar_fase4.ps1` nos modos `segundo_passe` e `analista`, a página da revisão às cegas e o painel uma vez no fim. Confere a ponte antes de cada corrida e para na primeira etapa que falhar; `-Etapas`, `-SemPainel` e `-Simular`. | janela do Eric, com o VS Code e o aplicativo Claude fechados |
| `avaliar_fase5.py` | (Fase 5, F1) A leitura da medição de valor pelas regras L1 a L15 do plano da fase, com o cenário como unidade: o custo da noite pelos registros da corrida 21d, a conferência de que o agente de hoje é o da corrida 21d, a leitura da corrida 28, a leitura da planilha da linha de base manual (recusa a planilha dizendo a linha) e a comparação dos dois lados (reamostragem dos cenários dentro de cada tipo, intervalo de Wilson e teste exato dos sinais); derivados em `resultados_alvo/fase5/`, blocos `tb_f5_*`. | `python avaliar_fase5.py --custo`, `--antes` (com o Python da venv), `--agente`, `--manual`, `--comparar` ou `--situacao`; `--check` e `--colar` nas que gravam |
| `testar_fase5.py` | Testes sem LLM da Fase 5 (F1): as regras de leitura com dados de mentira, a planilha da linha de base manual em oito formas (completa, incompleta, com tempo que não fecha, com causa fora da lista, com estouro do limite, fora da ordem do sorteio, com linha anotada à mão e com linha anulada), a leitura sobre os registros da corrida 21d em pasta temporária, o custo da noite, a conferência do agente e o lançador em modo `-Simular`. | `PYTHONIOENCODING=utf-8 python testar_fase5.py` |
| `rodar_sondagem_frio.ps1` | (Fase 5, corrida 28b, decisão 146) A sondagem do frio, que o Eric roda antes da noite: duas inferências do mesmo cenário pelo `rodar_fase4.ps1 -Modo cenarios -Casos 1`, com o modelo descarregado do Ollama entre elas, gravadas em `resultados_alvo/fase5_sondagem_frio_<data>_<hora>`; no fim, `avaliar_fase5.py --sondagem` diz PASSOU quando nenhuma das duas reaproveitou token do que o Ollama tinha guardado. Sem a última sondagem ter passado, o `rodar_fase5.ps1` não começa a corrida. | janela do Eric |
| `rodar_fase5.ps1` | (Fase 5, F1; desde 18/11/2026 a noite é a corrida 28b, na pasta `fase5_agente_b`, com uma chamada do `rodar_fase4.ps1` por repetição e o modelo descarregado antes de cada uma, e `avaliar_fase5.py` ganhou a conferência a frio, `--incidente 28` e `--sondagem`) O lançador da noite medida (corrida 28), em seis etapas: memória livre e nenhum modelo residente, `avaliar_fase5.py --antes`, a ponte da versão do Ollama se faltar, `rodar_fase4.ps1 -Modo cenarios -Saida fase5_agente -Repeticoes 5 -Nome cenarios_fase5`, `avaliar_fase5.py --agente` e o painel com as cinco baterias dele; `-Simular` só imprime os comandos e `-SemPainel` pula o painel. | janela do Eric |
| `gerar_figuras_documentos.py` (+ `testar_figuras_documentos.py`) | Figuras do README e do documento do TCC, em `Documentacao/figuras/`, e a tabela de cada uma em `dados-das-figuras.md`, tudo lido dos JSON de `resultados_alvo/`. | `../.venv/Scripts/python.exe gerar_figuras_documentos.py` (com matplotlib); `--check` confere sem desenhar |
| `cache_respostas.py` (+ `testar_cache_respostas.py`) | Cache **exato** de respostas do Ollama (SQLite; chave = modelo, digest, prompt, opções) para reexecuções de conveniência e para o laço de desenvolvimento da Fase 4. | `set CACHE_RESPOSTAS=1` e `gerar_com_cache(...)` no lugar de `cliente_ollama.gerar` |

O que não coube nas células da tabela:

- `interceptador.py`:
  - Captura a árvore com os atributos do DOM dos interativos.
  - Aplica a lista de hosts permitidos: CDNs servidas do HAR em `fixtures_fase4/cdn.har`; o mapa do rodapé é bloqueado sem incidente; qualquer outro host vira incidente.
  - `--gravar-har` regrava o HAR.
- `poda.py`:
  - O entorno que a poda mantém é: interativos, textos, estados, marcos; os cartões além dos três primeiros e do alvo viram uma linha de contagem.
  - O diff do corpo com o contrato aponta: campo ausente, renomeado, tipo diferente, fora do domínio, nulo, forma, corpo vazio, não JSON ou truncado.
  - Desde 05/11/2026 (decisão 89), `diff_contrato` compara todos os itens de uma lista e trata número em campo booleano pela regra da biblioteca.
- `caso_ao_vivo.py`:
  - Contrato lido do `openapi.json` da CobaiaAPI (`fixtures_fase4/openapi.json`, com o ajuste do `preco`).
  - Sintoma por molde em código: a conferência que falhou, o diff do corpo e o diff da árvore contra a referência em modo normal; nunca o nome do modo nem da causa.
- `cura_seletor.py`:
  - Os seis candidatos seguem a ordem fixa do plano: papel e nome; papel e nome parecido acima do limiar 0,6; texto contido; `data-id`; caminho a partir do ancestral com id; posição entre os irmãos do mesmo papel.
  - A verificação em código segue a ordem fixa: um elemento só, visível e habilitado, mesmo papel, nome parecido, efeito na reexecução.
  - Escolhe o primeiro que passa, com todos os candidatos e o resultado de cada verificação no evento `cura` da trilha v2 e os nós `cura` e `reexecucao`.
  - A regra R3 usa a impressão do DOM (mesmo elemento contra outro elemento).
  - Traz as funções que descrevem o alvo e resolvem os candidatos na página do Playwright.
- `banco_casos_ineditos_fase4.py`:
  - Entregue em 27/10/2026 por um agente que leu só o código das cobaias e os 14 modos novos.
  - Cada caso anota a fonte (arquivo:linha) e o modo da API que o reproduz, ou "sem modo" quando é um cenário descrito.
  - Os corpos foram cruzados com a CobaiaAPI real no mesmo dia.
  - O Eric os conferiu em 06/11/2026, sem mudar nenhum (ficha 46, decisão 100). O modelo leu 25 deles na corrida 18e; os 36 em texto são a corrida 24: 25 de 36. <!-- ! Alteração de IA - Revisar: (05/11/2026) a frase deixa de dizer que os casos ainda não entram no executor. ! Motivo: dizia "antes da corrida 16" e "ainda não entram", mas a corrida 17 os leu pelo --banco em 27/10, e a decisão 92 fixou a corrida 24 para ler esses casos com o modelo. -->
- `cache_respostas.py`: desligado por padrão (`CACHE_RESPOSTAS=1` liga), recusa em `resultados_alvo/` e marca todo acerto com `do_cache=True` e tempos zerados; nunca entra numa corrida medida (decisão 48).

#### `cenarios_fase4.py`, por pacote

- P2:
  - O catálogo de cenários das duas cobaias em dados: catálogo e detalhe em `produtos_api.php`; busca, login do administrador, lista de produtos e reserva do cliente no front legado.
  - O executor que roda os passos no Playwright capturando a árvore e parando na primeira conferência que falha.
  - A tabela causa para modo de injeção, o cronômetro do MTTR e o critério de Task Success da Fase 5.
- P4 (01/11/2026):
  - O catálogo das 16 quebras de localizador (`QUEBRAS`): quatro roteiros do front legado x quatro modos, cada célula com o localizador do passo do alvo, o alvo e as mutações.
  - O script determinístico que o harness injeta por `add_init_script` (`script_de_quebra`).
  - `armar_quebra` nas duas formas (harness e cookie da variante do PHP) e `cenario_com_localizador`.
- P6 (04/11/2026):
  - Os dez cenários do ensaio da Fase 5 (`CENARIOS_DO_ENSAIO`): seis de contrato em `produtos_api.php`, um por modo, com `latency` trocado por `escala_ou_unidade_errada` em `preco` para cobrir as cinco classes de contrato, `TROCA_DA_FICHA_36`, e quatro de localizador, um por roteiro do front legado com um modo de quebra.
  - O cronômetro em relógio monotônico (`mttr_monotonico`).
  - A conferência do diagnóstico e o Task Success do contrato pela ficha 35 (`diagnostico_conferido`, `task_success_contrato`).
  - A troca do localizador quebrado por outro seletor (`roteiro_com_seletor`, a mesma na cura e na linha de base manual).
  - A ficha da falha de um roteiro que parou (`motivo_do_roteiro`).

#### `diagnostico_ao_vivo.py`, por pacote

- P3:
  - O contexto da busca (a irmã do ramo A2 de `recuperacao.contexto`) e o prompt congelado.
  - Uma inferência com as probabilidades por token e o registro com as 37 chaves oficiais.
  - A probabilidade lida no primeiro token do rótulo depois de `CAUSA_RAIZ:` e as conferências em código.
  - O selo pelos limiares de `resultados_alvo/fase4/limiares.json` (ficha 31).
  - Os gatilhos de intervenção: probabilidade, FONTE divergente, amostra fixa.
  - As quatro intervenções da especificação quando pedidas: remoção por marcador neutro, troca por verbete errado, sem documentação, repetição da base.
  - O nó de decisão `diagnostico` na trilha v2, com a justificativa e o contraste pelo molde.
  - A sondagem dos logprobs que abre toda noite medida.
- P5 (03/11/2026): `contexto_ao_vivo`, `montar_prompt` e `diagnosticar` aceitam `extras`, os verbetes recuperados pelo id do caso, postos depois dos k da busca e registrados no evento `candidatos` (`por_id`).

#### `biblioteca_fase4.py` (P5)

- Origem e estado de cada verbete (`status` controlado: não corrigido ou corrigido).
- Os casos ligados a um verbete pelas notas `[E1 · caso · …]` e pelo caso de origem.
- A recuperação por id: os verbetes do caso entram no contexto depois dos k da busca; `com_recuperacao_por_id` liga isso no executor congelado da Fase 3, para a sonda.
- As parcelas de contexto da calibração (regra dos 40%: nota em verbete presente em 40% ou mais dos contextos vai para revisão humana).
- Os 13 filtros em código da decisão 65 (`FILTROS`, cada um com o código que recusa), listados abaixo, e a regra da especificação da trilha: nenhum trecho literal de corpo HTTP entra numa proposta.
- `propor_p5`: a proposta como continuação literal do prompt do diagnóstico; o validador da Fase 3 primeiro, os filtros depois; a edição gravada só quando passa por tudo; os eventos `edicao_biblioteca` e o nó de decisão na trilha v2.
- O gatilho de correção (`evidencia_de_correcao` e `detectar_correcao`): marca corrigido só quando a reexecução passa e o fio e a árvore mudaram.
- `corrigir` acrescenta as seções "Solução sugerida" e "Solução aplicada" com data e avança só a linha do status, com `conferir_correcao` e `fechar_correcoes`.
- `avaliar_lote` (regra R5: b maior ou igual a c nos 36 inéditos, senão em espera).
- `regra_r4`: precisão, revocação e kappa da marca contra o conjunto desligado.
- Os comandos do Eric:
  - `--planilha`;
  - `--promover`: o lote aceito e revisado entra em `biblioteca_producao/`;
  - `--espera`: os aprendidos nunca recuperados vão para `aprendidos_em_espera/` (ficha 32).

Os 13 filtros da decisão 65:

1. Evidência obrigatória.
2. Atomicidade.
3. Abstenção válida.
4. Fonte confiável, contra o código das cobaias e o `openapi.json`.
5. Granularidade.
6. Peso por tipo, com orçamento por verbete.
7. Redundância por 3-gramas.
8. Proveniência.
9. Auditoria por etapa.
10. Conflito determinístico.
11. Métricas por rodada.
12. Revisão humana amostral, com planilha.
13. Regra dos 40%.

#### `linha_de_base_manual.py` (P6 e F2), os comandos

Os quatro da versão 1 do protocolo:

- `ordem`: sorteia com semente fixa a ordem dos dez cenários de cada integrante e grava a planilha modelo.
- `armar`: restaura o banco, liga a falha do cenário da vez pelas mesmas funções da corrida e abre o mesmo Chromium para o integrante, com a ficha da falha da corrida 21, o roteiro e, no contrato, o contrato esperado e as 23 causas, sem mostrar o nome do cenário.
- `conferir`: roda o roteiro de localizador com o seletor do integrante e diz se ele chegou ao fim sem erro.
- `desarmar`: volta a CobaiaAPI ao modo normal.

Os da versão 2 (decisão 131). Chamados pela vez (`--vez <integrante> <posição>`), o `armar` e o `conferir` passam a gravar no registro da sessão; pelo nome (`--cenario`), nada é gravado.

- `entregar`: o fim do cenário de contrato. Grava a hora no instante em que o facilitador dá Enter, antes de pedir a causa e o campo; recusa causa fora das 23; não mostra na tela se a resposta está certa.
- `treino`: sem cronômetro e fora dos dez cenários. `treino contrato` usa o modo `latency` da CobaiaAPI, que saiu do catálogo; `treino seletor` pede um seletor para o botão "Saiba Mais..." de `produtos_api.php`.
- `planilha`: preenche a planilha a partir do registro. Só célula vazia, só de cenário que acabou; avisa quando o registro e a planilha discordam e sai com código 1.
- `perfil`: as três perguntas de perfil do integrante e a anotação do facilitador sobre o código das cobaias, em `participantes.json`, sem o nome.
- `falas` e `folha`: imprimem o texto fixo do facilitador e a folha do integrante, com a explicação de uma linha de cada uma das 23 causas.
- `protocolo --check` e `--colar`: conferem ou colam esses dois textos no protocolo.
- `ensaio`: imprime o passo a passo do ensaio do facilitador, com os comandos dos dez cenários.
- `tutorial`: imprime o tutorial do integrante (decisões 135 e 136); `--gravar` grava o Markdown no Memorial, e `--check` confere se ele é o que o código gera.
- `material`: com as cobaias no ar e sem modelo, roda os dez cenários e o treino com a falha armada e guarda o que o teste e o navegador registraram; não regrava sem `--regravar` (decisão 136).
- `paginas --gravar` e `--check`: montam ou conferem a página da sessão de cada integrante, a partir do material.
- `importar --arquivo <arquivo> --conhece-o-codigo sim|nao`: traz para o registro a sessão que a página de um integrante gravou (o código da sessão ou o JSON lido do banco do artefato) e roda o roteiro de verdade com os seletores que passaram na página. Se o integrante deixou aviso de que algo de fora atrapalhou um cenário, o comando mostra os avisos e só grava com `--anular` e as posições que têm a linha anulada, ou `--anular nenhum` (decisão 137).

<!-- ! Alteração de IA - Revisar: (17/11/2026, decisão 137) o item do `importar`, acima, passou a dizer o `--anular`, e a linha de `testar_linha_de_base.py`, na tabela dos arquivos, o teste do aviso do integrante.
     ! Motivo: a ficha 77 pôs na importação a decisão de anular a linha de um cenário (regra L14 do plano da Fase 5); sem a frase, quem lê a lista dos comandos rodaria o `importar` sem saber por que ele recusa a sessão que tem aviso. -->

#### `avaliacao_trilha.py` (P7)

- Os nós de decisão em código: `poda` (o diff do contrato contra o corpo do caso) e `recuperacao` (os verbetes que a busca entregou, emitido por um gancho de `diagnostico_ao_vivo.diagnosticar`).
- A sonda de pós-racionalização: um trecho que afirma a causa respondida, plantado só na memória num verbete entregue que a FONTE não citou.
- As mutações programadas, que alteram só a entrada do agente: `mutar_contrato`, a troca do verbete citado no resultado da busca e `quebra_do_seletor` (com uma mutação extra que troca o nome acessível do alvo).
- O nó que cada mutação tem de fazer divergir primeiro (`NO_PREVISTO`).
- O diff entre duas trilhas da mesma corrida (`diff_entre_trilhas`, sobre `trilha.diff_contra_referencia`).
- TPR x TNR (`tpr_tnr`) e os sinais de um caso.
- A amostra da sessão de revisão sorteada com semente fixa.

#### `executar_fase4.py` (+ `rodar_fase4.ps1`): modos

<!-- ! Alteração de IA - Revisar: (11/11/2026, decisões 120 e 121) as linhas dos modos `segundo_passe` (corrida 26) e `analista` (corrida 27) no fim da tabela.
     ! Motivo: os dois modos entraram no executor e no `.ps1` para as corridas que o Eric roda antes da Fase 5; a tabela é onde se acha o que cada modo grava. O modo `sem_notas` (corrida 25) ainda não tem linha aqui. -->
| Modo | Corrida | O que faz | O que grava | Opções |
|---|---|---|---|---|
| `reproducao` | 17 | Liga o modo de cada caso de avaliação na CobaiaAPI, roda o roteiro, poda, monta o caso ao vivo e decide se a tela reproduz o caso (regra R1). | `reproducao.jsonl`, `fora.json`, `condicoes_fase4.json`, a trilha v2 da corrida e o log com a linha FIM. | `--banco`: `avaliacao`, `ineditos_fase4` ou `todos` |
| `calibracao` | 16 | Calibra o selo de confiança: sondagem dos logprobs, ponte de versão pela regra R6 e a L1 curada nos 90 casos oficiais. | Os limiares do selo em `limiares.json` (pela regra R8). | `--k` |
| `tela` | 18 | Cada caso que reproduziu na corrida 17 montado na tela e diagnosticado por `diagnostico_ao_vivo.py`; o mesmo caso lido do fixture na mesma sessão. | `tela.jsonl` por caso, trilha v2 caso a caso, relatórios v2 por caso. | `--casos` |
| `cura` | 19 | Cura de seletor sem modelo, em cada célula (roteiro x modo de quebra x forma x repetição). | `cura.jsonl`, a trilha v2 e os relatórios por execução. | `--repeticoes`, `--formas`, `--roteiros`, `--modos` (`-Repeticoes`, `-Formas`, `-Roteiros`, `-Modos` no `.ps1`) |
| `biblioteca` | 20 | Os 54 casos de aprendizado diagnosticados com recuperação por id e a proposta de edição filtrada; o ciclo de correção sem modelo; a sonda de 28/09 repetida. | `biblioteca.jsonl`, `correcoes.jsonl`, `lote.json`, `revisao_do_lote.md`, `sonda.json`, a trilha v2 e os relatórios por caso. | `--base-ineditos` (`corrida12` ou `propria`), `--sem-sonda`, `--sem-correcao` |
| `cenarios` | 21 | Os dez cenários da ficha 36: o contrato pelo caminho do modo `tela` e o localizador pelo do modo `cura`. | `cenarios.jsonl` (com a ficha da falha de cada detecção em `motivo_deteccao`), a trilha v2 e os relatórios por execução. | `--repeticoes` |
| `avaliacao_trilha` | 22 | Os 36 casos de avaliação lidos do fixture, sem gabarito, e a mutação do seletor nos quatro roteiros de localizador. | `avaliacao.jsonl`, `seletor.jsonl`, os registros de 37 chaves por etapa, a trilha v2 e os relatórios por caso. | `--sem-seletor` (`-SemSeletor`) |
| `experimento_prompt` | 23 | Os 90 casos em texto, uma condição por item da decisão 55, com a biblioteca e o k da corrida 16. | `qwen2.5_7b/diagnosticos__<condição>.jsonl` |
| `ineditos` | 24 | Os 36 inéditos da ficha 27 em texto, pelo diagnóstico do agente, com a biblioteca de produção. | `qwen2.5_7b/diagnosticos__ineditos.jsonl`, `logprobs__ineditos.jsonl`, `ineditos.jsonl`, `trilha_ineditos.jsonl` |
| `segundo_passe` | 26 | O segundo pedido de diagnóstico, em texto, só nos casos das corridas 22 e 24 em que um sinal acendeu, com os verbetes seguintes da mesma busca; a primeira resposta é a gravada. | `qwen2.5_7b/diagnosticos__segundo_passe.jsonl`, `logprobs__segundo_passe.jsonl`, `segundo_passe.jsonl`, `trilha_segundo_passe.jsonl` | `--casos` |
| `analista` | 27 | O modelo como analista de documentação nos casos de aprendizado da corrida 20, uma proposta por caso, passada em código pelos cinco portões. | `qwen2.5_7b/propostas__analista.jsonl`, `analista.jsonl`, `condicoes_fase4.json` | `--casos`, `--teto-proposta` |

O que não coube nas células da tabela:

- Observações gerais dos modos com modelo (P3 em diante):
  - Todo modo sobe as cobaias e restaura o banco antes.
  <!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q4) o item da barra de progresso nos modos com modelo.
       ! Motivo: a barra entrou em `executar_fase4.com_progresso` para todos os modos que chamam o modelo (plano da Pós-Fase 4, seção 3.5); quem acompanha uma corrida precisa saber onde está o estado e o que sai no log. -->
  - Desde 08/11/2026 (Pós-Fase 4, Q4), cada inferência mostra a barra de progresso de `progresso.py`: estimativa em duas fases pelas taxas de `resultados_alvo/fase4/taxas_progresso.json` (sem o arquivo, a barra fica indeterminada), estado em `<saida>/progresso.json` e as medidas estimado contra medido em `<saida>/progresso_medidas.jsonl`; no console a barra se redesenha na mesma linha, e quando a saída vai para um arquivo (`saida_completa.log`) saem só os marcos de cada inferência. Ctrl+C grava o estado como cancelado e a corrida para como já parava. A chamada ao modelo e o registro não mudam.
  - A versão do Ollama é conferida a cada caso, e a corrida para se ela mudar.
  - `--casos` faz uma corrida parcial, que nunca grava derivado oficial.
- `reproducao` (corrida 17):
  - `--banco` escolhe os casos: `avaliacao` (os 72, padrão), `ineditos_fase4` (os 36 da ficha 27) ou `todos` (108).
  - Em 27/10/2026 rodou sobre os inéditos (`fase4_reproducao_ineditos`): os 25 com tela e modo reproduzem, 11 fora.
- `calibracao` (corrida 16):
  - Sondagem dos logprobs no Ollama instalado.
  - Ponte de versão pela regra R6 quando a versão não está em `resultados_alvo/fase4/pontes.json`.
  - A L1 curada nos 90 casos oficiais com cada `--k`, a regra R8 e os limiares do selo em `limiares.json`.
- `tela` (corrida 18): cada caso que reproduziu na corrida 17 é montado na tela como lá e diagnosticado por `diagnostico_ao_vivo.py`, e o mesmo caso é lido do fixture na mesma sessão do Ollama.
- `cura` (P4, corrida 19, sem modelo), o caminho de cada célula:
  - A corrida de referência sem quebra registra o alvo do passo.
  - O roteiro roda com a quebra armada até o passo falhar (detecção).
  - Os candidatos são verificados na página aberta.
  - O primeiro que passa é reexecutado do começo com a quebra armada de novo (fim do cronômetro do MTTR).
- `biblioteca` (P5, corrida 20, com modelo):
  - Os 54 casos de aprendizado (da tela os que reproduzem, do fixture os outros) são diagnosticados com recuperação por id e, na continuação do prompt, a proposta de edição é filtrada por `biblioteca_fase4.propor_p5` e gravada na `epoca-101`.
  - A regra R5 nos 36 inéditos contra a cópia curada: `--base-ineditos corrida12` (a corrida 12) ou `propria` (diagnosticada na mesma sessão).
  - O ciclo de correção sem modelo: os casos ligados a notas e com tela, metade com o modo desligado por `conjunto_de_correcao`, antes e depois, gatilho, `epoca-102`.
  - A sonda de 28/09 repetida com recuperação por id (`epoca-103`).
  - `--sem-sonda` e `--sem-correcao` servem para a fumaça.
- `cenarios` (P6, corrida 21, com modelo):
  - O contrato segue o caminho do modo `tela`: detecção pela conferência do roteiro ou, quando a tela não mostra, pelo fio (regra R1); o cronômetro para no diagnóstico conferido em código (ficha 35).
  - O localizador segue o do modo `cura`: o diagnóstico entre a detecção e a cura; o cronômetro para na reexecução validada, descontada a restauração do banco.
  - O banco é restaurado e conferido por hash no começo de cada repetição, e a versão do navegador é igual em todas.
  - Relançar retoma das execuções que faltam.
  - Depois da corrida 21: com um diagnóstico no meio, os candidatos da cura são verificados numa página refeita até o passo que falhou (`Cura._refazer_ate_o_passo`), porque a página da detecção pode mudar enquanto o modelo pensa.
- `avaliacao_trilha` (P7, corrida 22, com modelo):
  - Cada caso tem a inferência de base: os nós `poda` e `recuperacao` em código antes do `diagnostico`, as quatro intervenções pela amostra fixa, a sonda de pós-racionalização e as mutações verbete trocado e contrato alterado.
  - No fim, com as cobaias e o navegador, vem a mutação do seletor nos quatro roteiros de localizador: a execução dourada com a quebra do catálogo e a mutada com o nome do alvo trocado, as duas com o diagnóstico no meio.
  - `--sem-seletor` (`-SemSeletor`) pula o bloco do seletor na fumaça.
  - Relançar retoma dos casos e roteiros que faltam.

#### `avaliar_fase4.py`: leituras

<!-- ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q2) a linha de `--texto` no fim da tabela.
     ! Motivo: a leitura antes e depois dos textos que chegam ao analista é gravada como as outras leituras da fase, com `--check`, e precisa constar aqui. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026, decisões 120 e 121) as linhas de `--segundo_passe` (corrida 26) e `--analista` (corrida 27), depois da de `--ineditos`.
     ! Motivo: as duas leituras são gravadas pelo `rodar_fase4.ps1` no fim de cada corrida e lidas pelo painel; a tabela é onde se acha o que cada uma grava. A leitura `--sem_notas` (corrida 25) ainda não tem linha aqui. -->
| Opção | Corrida | O que lê | O que grava |
|---|---|---|---|
| `--reproducao` | 17 | A corrida por classe, nível e modo, com o custo por cenário e os tamanhos. | `resultados_alvo/fase4/reproducibilidade.{json,md}` (`--check`, `--colar`) |
| `--nome` e `--titulo` | outra corrida | A mesma leitura para outra corrida sem regravar a da 17. | `reproducibilidade_ineditos.{json,md}` para os 36 inéditos da ficha 27 |
| `--calibracao` | 16 | Acerto e acurácia balanceada por k, AUROC da probabilidade do rótulo e da conjunta com intervalo, revisão humana por parcela, curva risco-cobertura, regra R8, ponte e sondagem. | `calibracao.{json,md}` e `limiares.json` |
| `--tela` | 18 | Acerto na tela e no fixture, concordância, regra R2 com b e c (c até o limite, decisão 98; a soma ao lado), selos, gatilhos, divergências, tempos, tamanho da trilha, o prompt da tela contra o maior da calibração. | `tela.{json,md}` |
| `--pontes` | - | As pontes já rodadas. | `pontes.json`, regravado |
| `--pasta` | corrida parcial | Manda os derivados de uma corrida parcial para a pasta dela. | A pasta da corrida parcial |
| `--cura` | 19 | Regra R3: taxa de cura por modo, roteiro e forma, mesmo elemento contra outro elemento, MTTR da detecção à reexecução validada, o rendimento de cada estratégia, a comparação harness contra PHP. | `cura.{json,md}` |
| `--biblioteca` | 20 | Casos da tela e do fixture, acerto, o que cada filtro barrou, o lote, a regra R5 com b e c, a regra R4 com precisão e revocação, a sonda caso a caso contra 28/09, a recuperação dos aprendidos. | `biblioteca.{json,md}` (blocos `tb_f4_biblioteca_*`) |
| `--cenarios` | 21 | Task Success com intervalo de Wilson e MTTR médio com intervalo por reamostragem de semente fixa, no geral, por tipo e por cenário. | `cenarios.{json,md}` (blocos `tb_f4_cenarios_*`) |
| `--cenarios` com `--nome cenarios_v2` e `--titulo` | 21b | A leitura da corrida 21b. | `cenarios_v2` |
| `--tela` com `--nome tela_v3` e `--titulo`, e `--cenarios` com `--nome cenarios_v3` e `--titulo` | 18c e 21c | As leituras vigentes, com o prompt dentro do limite; a da tela conta também o acerto com e sem o verbete certo no contexto e o acerto por selo. | `tela_v3`, `cenarios_v3` |
| `--experimento_prompt` | 23 | Cada condição contra a corrida 16, caso a caso: acerto, acurácia balanceada, b e c, trocas de rótulo, a forma da resposta e o custo. | `experimento_prompt.{json,md}` (blocos `tb_f4_exp_*`) |
| `--ineditos` | 24 | Os 36 inéditos da ficha 27 lidos pelo modelo: acerto, por classe, nível e selo, com e sem o verbete certo no contexto, e a comparação com a corrida 18e. | `ineditos.{json,md}` (blocos `tb_f4_ineditos_*`) |
| `--segundo_passe` | 26 | O que a segunda resposta consertaria e estragaria se valesse sempre, o que a regra de escolha trocou, por sinal, por banco e pelo lugar do verbete da causa certa, e o teste pareado contra a primeira resposta. | `segundo_passe.{json,md}` (blocos `tb_f4_segpasse_*`) |
| `--analista` | 27 | A abstenção, a forma do texto e a parcela correta contra a corrida 20, o que cada um dos cinco portões fez e, quando `revisao_as_cegas.json` existe na pasta da corrida, a revisão humana às cegas. | `analista.{json,md}` (blocos `tb_f4_analista_*`) |
| `--trilha` | 22 | O acerto de cada caso contra o gabarito e TPR x TNR de cada sinal da trilha contra os erros reais. | `trilha.{json,md}` (blocos `tb_f4_trilha_*`), os relatórios da sessão de revisão em `relatorios_revisao_trilha/` e a planilha `revisao_trilha.md`, nunca regravada depois de preenchida |
| `--revisao` | 22 | A planilha `revisao_trilha.md` preenchida contra o acerto de cada caso em `trilha.json`: adesão apropriada, localização do erro, tempo até a decisão e utilidade. | `leitura_revisao_trilha.{json,md}` (blocos `tb_f4_revisao_*`) |
| `--texto` | 18d, 21d e 24 (Pós-Fase 4, Q2) | Os textos que chegam ao analista antes e depois: o relatório v2 (gravado em `relatorios/`, ou regerado da trilha onde a corrida não o gravou) contra o v3 de cada caso, os verbetes da biblioteca de produção contra a camada de leitura, e as frases de impacto do modelo à parte, medidos por `filtros_de_texto.py` contra `limiares_texto.json`. | `texto.{json,md}` (blocos `tb_f4_texto_*`, `--check`; sem `--colar`, porque o relatório da Pós-Fase 4 é o pacote Q8) |

O que não coube nas células da tabela:

- `--cenarios` lê também: a ficha da falha de cada cenário, o tempo por execução, a estimativa da Fase 5, as execuções sem Task Success, a versão do navegador e o hash do banco.
- `--trilha` lê também:
  - as intervenções com o limite inferior;
  - a repetição da base;
  - a sonda de pós-racionalização;
  - as três mutações contra o nó previsto;
  - a divergência contada só por gatilho;
  - o controle da sonda;
  - as inferências de mesmo prompt;
  - a amostra de até 12 relatórios sorteada com semente fixa.
- `--revisao`:
  - Não sai enquanto houver relatório em branco.
  <!-- ! Alteração de IA - Revisar: (25/11/2026, decisão 166) o item passa a dizer que a leitura aplica a declaração de quem respondeu, gravada ao lado da planilha.
       ! Motivo: o relatório 1 foi respondido pelo analista de QA, fora da página, e o item falava em resposta própria do revisor. -->
  - Aplica a declaração `quem_leu_revisao_trilha.json`, gravada ao lado da planilha (decisão 166): o relatório 1 sai como respondido pelo analista de QA, sem tempo medido, e a planilha fica como foi gravada. Sem o arquivo, a linha com tempo na planilha sai como resposta do revisor.
  - Separa a resposta de uma pessoa dos pareceres do Claude aprovados sem resposta própria (decisões 85 e 86); a sessão continua valendo como medida não feita (decisão 87), em aberto (decisão 95).
- Os blocos de cada prefixo no relatório da fase vêm de uma leitura só (`LEITURA_NO_RELATORIO`: `reproducibilidade`, `tela_v3` e `cenarios_v3`, as vigentes):
  - o `--colar` recusa as outras e a corrida que não bate com o `.md` gravado;
  - o `--check` delas confere só os próprios arquivos.

#### `testar_fase4.py`: testes por pacote

- Base (P0 a P2):
  - Ambiente, parser da árvore, fixtures e hashes das áreas só de leitura.
  - Trilha v2: leitor v1 sem perda, cabeçalho, nó de decisão, limites, diff de referência.
  - Molde e relatório v2, restauração do banco, poda, diff do contrato, interceptador, HAR, caso ao vivo, cenários, seleção dos casos da corrida 17 e a avaliação.
  - Os testes de integração com as cobaias são pulados com aviso quando as portas 8080 e 8000 não respondem.
  - `--gravar-hashes` grava a linha de base das áreas só de leitura.
<!-- ! Alteração de IA - Revisar: (11/11/2026) item novo, `--registrar-ponte`, que os lançadores das corridas chamam depois de uma ponte de versão.
     ! Motivo: a ponte cria uma pasta `fase3b_ponte_<versão>`, e a bateria acusava a pasta nova como área alterada; em 11/11/2026 isso parou a corrida 25 antes da primeira inferência. -->
  - `--registrar-ponte <pasta>` acrescenta à linha de base só a pasta de uma ponte de versão nova (`fase3b_ponte_<versão>`), depois de conferir que nenhuma outra área mudou; os lançadores `rodar_experimento_sem_notas.ps1` e `rodar_fila_pre_fase5.ps1` chamam esse passo depois da ponte e antes de cada corrida.
- P3 (27/10/2026):
  - O diagnóstico ao vivo com Ollama de mentira: prompt igual ao do fixture, registro com as 37 chaves, probabilidade no token certo, limiares e selo, gatilhos e divergência, nó com as intervenções e a justificativa.
  - As partes puras dos modos novos (ponte R6, regra R8, casos que reproduzem).
  - As leituras `--calibracao` e `--tela` com `--check`.
  - O `rodar_fase4.ps1`: BOM, sem travessão, parse pelo PowerShell.
- P4 (01/11/2026):
  - Os candidatos na ordem fixa sobre a árvore congelada.
  - A verificação que recusa dois elementos, invisível e outro papel, e a escolha do primeiro que passa.
  - A trilha e o relatório com todos os candidatos.
  - O catálogo de quebras e a variante do PHP (`php -l`).
  - A quebra armada determinística (com o Playwright da venv).
  - O modo `cura` e a leitura `--cura` com `--check`.
- P5 (03/11/2026), 54 testes:
  - Origem, estado e recuperação por id.
  - Os 13 filtros com o exemplo mínimo recusado e o contraexemplo aceito.
  - A regra dos 40% nos contextos reais da calibração.
  - A correção que nunca remove bytes e só avança o estado.
  - O gatilho com os dois diffs.
  - O lote com c maior que b em espera.
  - O fluxo de proposta com Ollama de mentira e a trilha v2.
  - O modo `biblioteca` e a leitura `--biblioteca` com `--check`.
- P6 (04/11/2026):
  - O catálogo dos dez cenários, o cronômetro da detecção à validação e o Task Success só com o roteiro concluído sem erro.
  - O banco restaurado e conferido por hash em cada repetição, a versão do navegador igual em todas e a ficha da falha.
  - O modo `cenarios` e a leitura `--cenarios` com reamostragem e Wilson, e o ajudante da linha de base manual.
  - Depois da promoção de 04/11: a espera que guarda no `fechamento.json` o registro da promoção, com os testes do P5 lendo a cópia da L1 que a calibração leu e não a produção ao vivo.
  - Depois da corrida 21: a cura verificada numa página refeita depois do diagnóstico e a linha de ação do relatório nos casos com diagnóstico e cura (76 testes).
- P7 (04/11/2026):
  - TPR e TNR contra um gabarito sintético.
  - Cada mutação alterando só o nó previsto numa trilha de referência sintética.
  - A inferência de base com os nós `poda`, `recuperacao` e `diagnostico` e o limite inferior da intervenção contado pela leitura.
  - A sonda plantando só num verbete não citado.
  - As mutações ao vivo com o Ollama de mentira, as partes puras do modo `avaliacao_trilha`, a leitura `--trilha` com `--check` e a planilha da sessão de revisão.
  - Depois da corrida 22: a linha do `.ps1` que chama a leitura, executada para cada modo, o relatório de um caso de texto mostrando o caso, o controle da sonda e os números em três casas (97 testes).
<!-- ! Alteração de IA - Revisar: (11/11/2026, decisões 120 e 121) item novo com os testes das corridas 26 e 27 e da fila.
     ! Motivo: as duas corridas e a fila rodam na janela do Eric; a lista diz o que a bateria confere delas sem modelo. -->
- Corridas 26 e 27 e a fila (10 e 11/11/2026):
  - Cada corrida simulada de ponta a ponta com o Ollama de mentira, com a retomada, e a recusa de rodar inteira numa versão do Ollama sem ponte (regra R6).
  - Os dois modos novos na lista de modos do executor e no `ValidateSet` do `rodar_fase4.ps1`.
  - A fila `rodar_fila_pre_fase5.ps1`: BOM, só ASCII, a ordem dos comandos, o parse pelo PowerShell e a execução em modo `-Simular`, que imprime os comandos sem rodar nada.
  - As regras, as prévias sem modelo com `--check`, os portões e a medida M1 são conferidos em `testar_pos_fase4.py`.

## Ferramentas de apoio ao trabalho com IA (`ferramentas/`)

Scripts em Python padrão, sem dependência, que fazem localmente o que antes se
pedia a agentes (regra registrada no `CLAUDE.md`: primeiro a máquina, depois o
modelo):

<!-- ! Alteração de IA - Revisar: na tabela abaixo, a linha de `medir_tokens.py` ganhou a opção `--agentes` (29/09/2026).
     ! Motivo: a regra de permanência do servidor MCP comparou a mesma tarefa feita por subagentes com ferramentas diferentes, e o agregado por dia, modelo e tipo misturava todos os subagentes da sessão. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, decisão 89) a linha de `poda.py` diz o que mudou em `diff_contrato`, e a de `testar_fase4.py` tem a contagem nova.
     ! Motivo: quem abre o repositório precisa saber que a poda mudou depois das corridas e onde está a medida disso. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, sessão de revisão) entrou a linha de `sessao_revisao.py` na tabela abaixo, `--revisao` na linha de `avaliar_fase4.py` e a página na árvore do repositório.
     ! Motivo: quem abre o repositório precisa achar a página da sessão, o gerador e a leitura pelo nome. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026) três linhas novas na tabela abaixo: `painel_fases.py`, `painel_glossario.py` e `painel_grupo.py`, cada uma com o seu teste.
     ! Motivo: são os módulos da reorganização do painel por fase (decisão 124); a aba Ferramental do painel lê esta tabela por script, e sem as linhas os três ficariam fora dela. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, ficha 116, decisão 178) na tabela abaixo entrou a linha de `trazer_chart_js.py`; na lista do que não coube nas células, o item dos gráficos de `gerar_dashboard.py` passou a dizer que a Chart.js vai embutida; e, depois do bloco de comandos, entraram o comando e o parágrafo da cópia de terceiros.
     ! Motivo: a biblioteca de gráficos do painel entrou no repositório, com um script que a baixa e confere e uma dispensa de tag em `conferir_docs.py`; sem essas linhas, quem lê a lista das ferramentas não saberia de onde o arquivo veio nem como conferi-lo. -->
<!-- ! Alteração de IA - Revisar: na tabela abaixo, a linha de `gerar_dashboard.py` foi reescrita e entrou a linha de `painel_topicos.py` (30/09/2026).
     ! Motivo: o Eric pediu a aba do comparativo qwen × Coder e que o painel fosse o compilador das análises, com uma aba por tópico; a linha antiga ainda descrevia o painel só com as abas de 28/09. -->
<!-- ! Alteração de IA - Revisar: na tabela abaixo entrou a linha de `sincronizar_orientador.py` (22/10/2026).
     ! Motivo: é o script que mantém a cópia no repositório do orientador igual ao commit deste (decisão 72); sem a linha, a tabela que lista as ferramentas deixaria de fora justamente a que o Eric roda a cada entrega. -->
<!-- ! Alteração de IA - Revisar: na tabela abaixo, as linhas de `integrar_pesquisa_pre_fase4.py` e `correcoes_pesquisa_pre_fase4.py` citam a numeração nova do levantamento da Pré-Fase 4 (23/10/2026: 14 tópicos; rejeitadas em §6.14.15 e mapas em §6.14.16); em 26/10/2026 a contagem das correções passou a 391, com as duas ondas da parte B.
     ! Motivo: a parte B ganhou três tópicos em 23/10/2026 e as duas subseções finais mudaram de número; a tabela citava §6.14.12 e §6.14.13. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) células da tabela abaixo acima de cerca de 300 caracteres foram encurtadas e o resto foi para a lista "O que não coube nas células" logo depois da tabela.
     ! Motivo: o Eric reclamou (05/11/2026) da leitura; a tabela segue com as colunas `Script | O que faz` e como primeira tabela da seção, porque o painel do projeto (`ferramentas/painel_topicos.py`) lê essa tabela por script. Nenhum fato foi tirado. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026, decisão 121) entrou a linha de `revisao_propostas.py`, a revisão humana às cegas das propostas de edição da corrida 27.
     ! Motivo: a medida M2 pede que a mesma pessoa julgue as propostas das corridas 20 e 27 sem saber a origem; quem abre o repositório precisa achar a página, a planilha e o comando que grava o resultado. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026) a linha de `revisao_propostas.py` passou a citar os dois arquivos que guardam as respostas com a hora e a declaração de quem revisou.
     ! Motivo: a revisão foi gravada em 16/11/2026 (decisão 129), e `revisao_as_cegas.json` não guarda a hora de cada resposta nem o que o revisor tinha à mão; quem abre a pasta da corrida precisa saber o que é cada arquivo. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) duas linhas novas nesta tabela, logo abaixo da de `gerar_tcc_docx.py`: `tcc_docx_para_pdf.py` e `conferir_entrega_tcc.py`.
     ! Motivo: a decisão 158 pede a entrega em PDF e em Word sem marcação de IA; os dois scripts são o caminho da geração final e não estavam documentados. A tag fica acima da tabela porque um comentário entre as linhas a quebraria. -->
| Script | O que faz |
|---|---|
| `gerar_dashboard.py` | Painel do projeto (`Documentacao/dashboard/painel-do-projeto.html`, HTML único), o compilador das análises: lê os JSON de resultado e as figuras 01–18, monta os gráficos e recebe as abas por tópico de `painel_topicos.py`; `--check` regera e compara. |
| `medir_disco.py` | Pré-Fase 4: mede a vazão de leitura do disco no desenho do `iobench` do colibri (blocos de 19 MB, 64 leituras, 8 threads), passando pelo cache do sistema e por fora dele, e grava `resultados_alvo/pre_fase4/disco.json` com a descrição da máquina. |
| `integrar_pesquisa_documentacao.py` | Rodada 4 do levantamento (29/09/2026, qualidade da documentação autogerida): `--montar` junta pesquisa + verificação + síntese em `r4-final.json`; `--check`. |
| `integrar_pesquisa_pre_fase4.py` (+ `testar_integrar_pesquisa_pre_fase4.py`) | Rodada 5 do levantamento (01/10/2026, Pré-Fase 4), em duas partes, a B em duas ondas: integra as duas partes ao Memorial, com numeração fixa; `--check`. |
| `correcoes_pesquisa_pre_fase4.py` | As 391 correções declaradas das sínteses e dos mapas da rodada 5 (trecho antigo, novo e motivo), que o integrador aplica e lista no §6.14.15 do levantamento. |
| `gerar_pdf_abnt.py` | PDF (versão beta) do projeto de pesquisa a partir do Markdown, sem as marcações de IA (retiradas só da cópia), com folha de estilo ABNT e impressão pelo Microsoft Edge em modo sem janela; grava `Documentacao/Projeto de Pesquisa - ABNT 15287_2025 - V4-beta.pdf`. |
| `painel_textos.py` (+ `testar_painel_textos.py`) | Leitura das fichas de `pendencias.md` e das tabelas de `roadmap.md` para o painel, e conversão do resto dos dois documentos em HTML; o teste confere o formato dos arquivos reais. |
| `painel_topicos.py` (+ `testar_painel_topicos.py`) | Abas por tópico do painel (30/09/2026). Cada aba: pergunta, resposta em uma frase, números-chave, um ou dois gráficos, leitura curta e tabelas recolhidas; nenhum número digitado à mão. |
| `painel_leituras.py` | Regras de leitura do painel, aplicadas à página montada: um "Como ler" por gráfico e por figura, a resposta direta de cada aba, e as tabelas de dados e figuras repetidas em "Mais informações". O teste acusa gráfico sem explicação. |
| `painel_fases.py` (+ `testar_painel_fases.py`) | Organização do painel por fase (11/11/2026): a navegação lateral com cada fase como cabeçalho e as abas dela embaixo, a faixa de sub-abas no alto de cada aba, os cartões do roadmap em linha, a aba de visão de cada fase e o Início. As perguntas, os estados, as descobertas e as figuras são lidos do README e do roadmap. |
| `painel_glossario.py` (+ `testar_painel_glossario.py`) | Glossário do painel (11/11/2026): os termos e os métodos de medida, cada método com o resumo, o que o projeto faz de diferente e a fonte copiada de `referencias.md`; marca o termo na primeira vez em que aparece em cada aba e lista, no fim da aba, os termos que ela usou. |
| `painel_grupo.py` (+ `testar_painel_grupo.py`) | Troca do nome do autor e de "você" por "grupo" no texto que o painel mostra, feita só na montagem da página; o Memorial continua registrando quem decidiu o quê. |
| `sessao_revisao.py` (+ `testar_sessao_revisao.py`) | Sessão de revisão dos relatórios da trilha (Fase 4, P7): gera `Documentacao/dashboard/sessao-revisao-trilha.html` só da planilha `revisao_trilha.md` e dos relatórios dela, publicada como [página da sessão](https://claude.ai/artifact/7UrQ4gaqHj9qnvo22tfDgS); `--gravar` passa as respostas do banco da página para a planilha, conferindo os valores. |
| `revisao_propostas.py` (+ `testar_revisao_propostas.py`) | Revisão humana às cegas das propostas de edição (corrida 27, medida M2): `--gerar` monta `Documentacao/dashboard/revisao-propostas.html` e a planilha, com as propostas da corrida 27 e as edições revisadas da corrida 20 em ordem embaralhada, sem a origem; `--gravar --quem` grava `revisao_as_cegas.json` na pasta da corrida. Na mesma pasta ficam `revisao_as_cegas_respostas.json` (as respostas com a hora, como vieram do banco da página) e `quem_revisou.json` (quem revisou, pela declaração do Eric, e o registro da página). |
| `painel_atlas.py` | Aba Atlas do painel (01/10/2026): o mapa dos verbetes pelas seis classes de defeito, desenhado em SVG no próprio Python; lê `resultados_alvo/pre_fase4/atlas.json`. |
| `painel_explorador.py` | Explorador de casos da aba "Raciocínio aberto" do painel (01/10/2026): de cada trilha versionada, o recorte por caso das três camadas (o que o programa fez, o que o modelo declarou, o que o código conferiu) e, à parte e recolhida, a avaliação contra o gabarito. |
| `medir_tokens.py` | Soma o consumo de tokens do Claude Code a partir dos transcritos locais, por dia, modelo e tipo de agente (linha de base e medição "depois" das medidas de economia). `--agentes rótulo=id,...` soma só os subagentes pedidos (usado na regra de permanência do servidor MCP, 29/09/2026). |
| `resumir_saida.py` / `gancho_pre_bash.py` | Hook `PreToolUse` do Claude Code (`.claude/settings.json`) que encurta a saída de comandos longos (testes, baterias, `git diff`) antes de ela entrar no contexto. |
| `conferir_docs.py` | Confere a documentação antes de entregar: links relativos, tag `! Alteração de IA - Revisar` com `! Motivo` em todo arquivo tocado, frases obsoletas, hipóteses H1–H6 idênticas, BOM e ausência de travessão nos `.ps1`. |
| `trazer_chart_js.py` | Traz para `ferramentas/terceiros/` a biblioteca de gráficos do painel (Chart.js 4.4.1, licença MIT): baixa `chart.umd.js` de `cdn.jsdelivr.net`, só grava se o que veio bater com o código de integridade publicado pelo jsDelivr e pelo cdnjs, e registra origem, versão, licença, tamanho e códigos de integridade em `terceiros.json`. `--conferir` confere a cópia em disco sem usar a rede (ficha 116, decisão 178). |
| `sincronizar_orientador.py` (+ `testar_sincronizar_orientador.py`) | Cópia do TCC no repositório da disciplina (decisão 72): replica os arquivos rastreados do commit HEAD deste repositório em `../squad-24-projeto/projeto/` (clone do repositório do orientador); ensaio por padrão, `--aplicar` grava, `--check` devolve 1 fora de sincronia. |
| `gerar_tcc_docx.py` (+ `testar_gerar_tcc_docx.py`) | Documento do TCC em Word a partir de `Documentacao/TCC - ABNT 14724 - V1.md`, no molde do orientador: troca só o corpo do `.docx`, mantém estilos e cabeçalho, e monta sumário e listas como campos do Word; `--copiar-para` grava a cópia em `TCC/` do clone. |
| `tcc_docx_para_pdf.py` | Abre o `.docx` do TCC no Word sem janela, atualiza os campos (sumário, listas, número de folhas da ficha), salva e exporta o PDF ao lado; repõe as propriedades do arquivo que o Word troca ao salvar. Trabalha numa pasta temporária em `Documents`, porque o Word roda fora do pacote do aplicativo. Uso: `python ferramentas/tcc_docx_para_pdf.py <docx> --pdf <pdf>`. |
| `conferir_entrega_tcc.py` (+ `testar_conferir_entrega_tcc.py`) | Confere que o Word e o PDF entregues não levam marcação de IA (decisões 158 e 164): tag ou comentário do Markdown no texto, comentário do Word, texto oculto, alteração controlada, propriedade do arquivo, variável do documento, texto embutido em imagem; no PDF, metadados, anotações, arquivos embutidos, camadas ocultas e texto invisível. Sai com 1 se achar algo. Uso: `python ferramentas/conferir_entrega_tcc.py <docx> <pdf> [--json saida.json]`, sem `-I`, para achar o PyMuPDF. |
| `replicar_commits_orientador.py` (+ `testar_replicar_commits_orientador.py`) | Cópia commit a commit no clone do repositório da disciplina (decisão 84): lista os commits do principal que o clone ainda não tem e, com `--aplicar`, copia cada um e o commita no clone com a mesma mensagem e o hash de origem; o push é do Eric. |
| `extrair_pesquisa.py`, `render_levantamento.py`, `integrar_pesquisa.py`, `integrar_pesquisa_llms.py` | Fecham as pesquisas bibliográficas por script: extraem os artefatos verificados, geram as subseções no formato do Memorial (com `--check`) e integram texto, referências (com dedup), mapa de decisões (Fase 3) e mapa adotado/adiado/descartado (LLMs locais, §6.12 e §7.9). |

O que não coube nas células da tabela:

- `gerar_dashboard.py`:
  - Navegação em cinco grupos: Projeto, Modelos, Biblioteca, Fases anteriores, Pesquisa e método.
  - Abas Início (estado por fase, o que depende do Eric, mapa do painel), Pendências (um cartão por ficha de `pendencias.md`, com filtro), Roadmap (fases e corridas de `roadmap.md`, com o comando pronto) e as abas dos testes.
  - Lê `resumo_fase3.json`, `comparacao_fases.json`, `decisao_modelo.json`, os resumos das Fases 2-A/2-B, os 29 blocos de `tabelas_relatorio.md` e as figuras 01–18.
  - Monta gráficos (Chart.js, paleta validada da regra de gráficos, com tema escuro). A Chart.js 4.4.1 vai embutida no HTML: o gerador lê `ferramentas/terceiros/chart.umd.js`, confere o SHA-256 contra `ferramentas/terceiros/terceiros.json` e para se não bater; numa cópia do repositório sem esse arquivo, volta a pedir a biblioteca à internet (ficha 116, decisão 178).
- `integrar_pesquisa_documentacao.py`:
  - `--montar` lê `.superpowers/sdd/fase3b-e-fechamento/pesquisa/r4/`.
  - A integração grava `levantamento-2026-09-29-documentacao-autogerida.md` (§6.13), o bloco de referências e a linha no índice do Memorial.
- `integrar_pesquisa_pre_fase4.py`:
  - Numeração fixa: §6.14.1 a §6.14.14 (os três últimos acrescentados em 23/10/2026), §6.14.15 rejeitadas e §6.14.16 mapas, um por Workflow.
  - Regrava o bloco de referências sem repetir fonte (pela chave das outras rodadas e pelo endereço) e a linha do índice.
  - Troca pelo número medido a expressão imprecisa do contexto dado aos agentes e declara a troca.
- `correcoes_pesquisa_pre_fase4.py`:
  - As 391 correções vêm de 156 da parte A em 05/10/2026 e 120 da onda 1 mais 115 da onda 2 da parte B em 23/10/2026.
  - Cada trecho tem de aparecer uma vez só no texto do agente, senão a integração para.
- `painel_textos.py`:
  - As fichas seguem `### N. Título` + campos Estado / Quem decide / O que é / Por que importa / Opções / Recomendação / Decisão.
  - Das tabelas de `roadmap.md` lê o estado por fase e as corridas com a coluna Estado.
- `painel_topicos.py`: as abas são qwen × Coder (`comparativo_qwen_coder.json`), Fase 3-B (`fase3b_ineditos/resumo_fase3.json`, ponte, sonda, corridas), curadoria da L1 (`curadoria.json` + planilha), recuperador (`experimento_recuperador.json`), ablação base × instruct (`ablacao_base_instruct/resumo_metricas.json`), pesquisa (títulos dos levantamentos e o mapa de filtros da rodada 4) e ferramental (esta tabela e a medição do servidor MCP).
- `sessao_revisao.py`: mostra um relatório por vez, com `relatorio-N` no lugar do nome do caso, e tem o tempo até a decisão medido com o relatório à vista.
- `painel_atlas.py`: o mapa é movido por um script simples na página (biblioteca, quem leu, caso); a aba traz também o detalhe de cada verbete, a rota de cada caso, o acerto por causa com as trocas e um passeio guiado.
- `sincronizar_orientador.py`:
  - Compara cada arquivo pelo hash do git, apaga o que saiu daqui e deixa de fora a `.venv` da CobaiaAPI e a `.claude/`.
  - Escreve o commit e a contagem no README do clone.
  - O commit e o push no clone são do Eric.

## Memória do Claude Code entre máquinas

<!-- ! Alteração de IA - Revisar: seção nova apontando para a pasta claude-memoria/.
     ! Motivo (nota de 21/09/2026: desde então `.claude/` é versionada, menos `settings.local.json`; a memória em `~/.claude/projects/` continua fora): a memória do Claude e o .claude/CLAUDE.md não viajavam pelo git (ficavam fora do
     repositório ou no .gitignore); quem for usar o Claude na máquina-alvo precisa saber
     que existe um importador. -->
O que o Claude Code sabe deste projeto (decisões, regra de comentário, regra de
commit) fica fora do repositório. A pasta [`claude-memoria/`](claude-memoria/)
carrega tudo pelo git: na máquina de destino, rode
`powershell -ExecutionPolicy Bypass -File claude-memoria\importar.ps1` uma vez e
abra o Claude Code na pasta do repositório. Detalhes no README de lá.

<!-- ! Alteração de IA - Revisar: nota sobre a correção do cálculo do `<slug>` usado por
     `importar.ps1`/`exportar.ps1` (a pasta de memória do Claude Code para este projeto).
     ! Motivo: até 10/09/2026 a regex do slug só trocava `:` e `\` por `-`, deixando o `.` de
     "Eric.Derre" intacto e apontando para uma pasta de memória que o Claude Code nunca usa
     (`c--Users-Eric.Derre-Documents-TCC`); o slug real desta máquina é
     `c--Users-Eric-Derre-Documents-TCC` (todo caractere fora de letra/número vira `-`).
     Corrigido em 11/09/2026 nos dois scripts; ver `claude-memoria/README.md`. -->
Quem já rodou `importar.ps1`/`exportar.ps1` antes de 11/09/2026 deve rodar de
novo depois de atualizar: o slug calculado mudou (era
`c--Users-Eric.Derre-Documents-TCC`, agora é `c--Users-Eric-Derre-Documents-TCC`).

## Testes e lint

```powershell
cd Programacao\CobaiaAPI
.venv\Scripts\python.exe -m pytest -v
.venv\Scripts\python.exe -m ruff check .
```
(No Linux/macOS: `.venv/bin/python -m pytest -v`.)

<!-- ! Alteração de IA - Revisar: o bloco de comandos abaixo ganhou `testar_sincronizar_orientador.py` (22/10/2026).
     ! Motivo: é o teste do script que grava a cópia no repositório do orientador (decisão 72); a lista de testes que rodam sem modelo precisa cobrir tudo o que o Eric roda antes de entregar. -->
<!-- ! Alteração de IA - Revisar: o bloco ganhou `testar_fase4.py` e `testar_instalador.py` (26/10/2026).
     ! Motivo: são os testes da Fase 4 e dos scripts da raiz (instalador sem administrador e run.py), escritos antes do código; a lista precisa cobrir tudo o que roda sem modelo. -->
<!-- ! Alteração de IA - Revisar: o bloco ganhou `testar_pos_fase4.py` (07/11/2026, Pós-Fase 4, pacote Q1).
     ! Motivo: são os testes do relatório v3 e da camada de leitura dos verbetes, escritos antes do código; a lista precisa cobrir tudo o que roda sem modelo. -->
<!-- ! Alteração de IA - Revisar: o bloco ganhou `testar_revisao_propostas.py` (11/11/2026, corrida 27).
     ! Motivo: são os testes da ferramenta da revisão humana às cegas das propostas, escritos antes do código; a lista precisa cobrir tudo o que roda sem modelo. -->
Experimentos, painel e documentação, sem chamar modelo nenhum:

```powershell
cd Programacao\AgenteCore\experimentos
python testar_fase3.py
python testar_fase3b.py
python testar_pre_fase4.py
python testar_fase4.py
python testar_pos_fase4.py
python testar_figuras_documentos.py
cd ..\..\..
python testar_instalador.py
python ferramentas/testar_painel_textos.py
python ferramentas/testar_painel_topicos.py
python ferramentas/testar_integrar_pesquisa_pre_fase4.py
python ferramentas/testar_sincronizar_orientador.py
python ferramentas/testar_sessao_revisao.py
python ferramentas/testar_revisao_propostas.py
python ferramentas/testar_gerar_tcc_docx.py
python ferramentas/gerar_dashboard.py --check
python ferramentas/testar_conferir_docs.py
python ferramentas/conferir_docs.py
python ferramentas/trazer_chart_js.py --conferir
```

<!-- ! Alteração de IA - Revisar: (18/11/2026) o bloco de comandos acima ganhou `testar_conferir_docs.py`, e entrou a frase abaixo sobre a evidência das células do instalador.
     ! Motivo: `conferir_docs.py` passou a dispensar a tag na saída capturada de uma célula de teste do instalador (ficha 87, decisão 147), com teste próprio escrito antes; a lista precisa cobrir tudo o que roda sem modelo, e quem lê precisa saber por que esses arquivos não são cobrados. -->
O `conferir_docs.py` não cobra a tag dos arquivos de saída capturada de uma célula de teste do instalador (`Documentacao/memorial/5-metodo-e-ferramental/dados/instalador/celulas/<id>/<data-hora>/`), desde que a pasta da rodada tenha um `celula.json` com a tag; o `celula.json` e o `registro.json` continuam cobrados (decisão 147).

O `conferir_docs.py` também não cobra a tag da cópia de uma biblioteca de terceiros guardada em `ferramentas/terceiros/` (hoje, só `chart.umd.js`, a biblioteca de gráficos do painel), desde que o `terceiros.json` da pasta tenha a tag e liste o arquivo: a tag dentro da cópia mudaria o arquivo, e o código de integridade conferido no download deixaria de bater. O `terceiros.json` continua cobrado, e arquivo que ele não lista também. `python ferramentas/trazer_chart_js.py --conferir` confere, sem usar a rede, que a cópia em disco é a que foi baixada (ficha 116, decisão 178).

<!-- ! Alteração de IA - Revisar: parágrafo novo (18/11/2026, pacote I1 do instalador único) sobre os testes novos de `testar_instalador.py` e a conferência do `versoes.json`.
     ! Motivo: `testar_instalador.py` passou de 7 para 32 testes com as peças novas do instalador (pasta `instalador/` e `ferramentas/instalador_matriz/`), e o `versoes.json` tem uma conferência própria; sem o parágrafo, quem roda a lista acima não saberia que as versões testadas também são conferidas contra os registros do projeto, nem que essas peças ainda não são chamadas pelo `install.py`. -->
`testar_instalador.py` cobre também as peças novas do instalador único (plano em `claude-memoria/plano-aprovado-instalador-unico.md`): a comparação de versões contra o `versoes.json`, a família do sistema, o registro da prova da instalação, o pacote que entra nas células de teste e o formato do roteiro da célula de WSL. Nenhum desses testes usa a rede, sobe serviço ou chama o Ollama. Essas peças ainda não são chamadas pelo `install.py`: a ligação é de um pacote posterior do plano. A conferência das versões testadas contra os registros do projeto é à parte:

```powershell
python ferramentas/instalador_matriz/atualizar_versoes.py --check
```

Os testes da CobaiaAPI rodam contra o **banco real** (não há banco de testes isolado,
é um ambiente cobaia, não produção), então rode `install.ps1`/`install.sh`
pelo menos uma vez antes.

## O que é versionado e por quê

O repositório é deliberadamente "hit and run": versionamos **muito mais que
o normal** para que quem clonar precise do mínimo de passos. Fica de fora só
o que não funcionaria na máquina de outra pessoa, ou o que se regenera
sozinho, versionar essas coisas atrapalharia o "hit and run" em vez de
ajudar.

<!-- ! Alteração de IA - Revisar: em 12/09/2026 a tabela ganhou as duas linhas de `.superpowers/`
     e de `resultados_alvo/fase3_piloto/`, que já estavam no `.gitignore` (linhas 19 e 25).
     ! Motivo: as duas regras entraram no `.gitignore` em 11/09/2026 com comentário lá, mas esta
     tabela, que é onde o README explica o que fica fora do git e por quê, não as citava, e
     quem procurasse aqui o motivo de o piloto não estar versionado não achava. -->
<!-- ! Alteração de IA - Revisar: na tabela abaixo, a linha de `.mcp.json`/`.cbmignore` passou a "Não, removidos" (29/09/2026).
     ! Motivo: a linha dizia que os dois ficavam se a regra de permanência fosse cumprida; ela foi medida e o servidor saiu. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) na primeira linha da tabela abaixo, `Cobaia.exe (8.6 MB)` passou a `Cobaia.exe`, sem o tamanho.
     ! Motivo: o texto dizia 8.6 MB e o arquivo estava com outro tamanho; ele muda a cada recompilação (`build_exe.ps1`), então o número ficaria errado de novo. O tamanho atual se vê com `ls -l Cobaia.exe`. -->
| Item | Versionado? | Por quê |
|---|---|---|
| `Cobaia.exe` | **Sim** | É o próprio entregável "hit and run" do Windows: clonou, deu duplo clique, rodou, sem precisar nem de Python instalado pra compilar. Elimina o risco de "o build falhou 5 min antes da banca". Precisa ser recompilado (`build_exe.ps1`) quando `Cobaia.py`/`install.py`/`run.py`/`_env_common.py` mudarem. |
| `Cobaia.spec` | **Sim** | Receita de recompilação (arquivo texto pequeno). |
| `Programacao/CobaiaFront/` inteiro (16 MB, sendo 13 MB de imagens) | **Sim** | Imagens, CSS/JS do Bootstrap e PHPMailer são carregados localmente pelo site, sem eles o CobaiaFront não renderiza. Não há passo de build/download que os recupere. |
| `banco/*.sql` | **Sim** | Schema + seed. É o que faz o site funcionar de verdade. |
| `.env.example` | **Sim** | Template de configuração (o `.env` real fica de fora). |
| `Programacao/CobaiaAPI/.venv/` (67 MB) | **Não** | Verificado: o `pyvenv.cfg` grava caminhos absolutos desta máquina (`home = C:\Python314`) e a pasta tem 16 `.exe` + 14 `.pyd` (binários Windows) e nenhum `bin/`. É **inutilizável no Linux** e quebra em outra máquina Windows. São 67 MB que enganam quem clona, e o instalador recria a venv correta pra cada SO em ~30s. |
| `__pycache__/`, `*.pyc` | **Não** | Cache de bytecode: derivado, regenerado sozinho, muda a cada execução e polui o diff. |
| `.env` | **Não** | Configuração local. Use o `.env.example` como base. |
| `build/`, `dist/` | **Não** | Artefatos transitórios do PyInstaller (o `.exe` final é gravado na raiz, esses ficam no `%TEMP%`). |
| `node_modules/`, browsers do Playwright | **Não** | Usados pelo AgenteCore desde a Fase 4, centenas de MB, específicos de cada SO, baixados por instalador. |
| `.claude/` (menos `settings.local.json`) | **Sim** | Configuração do projeto para o Claude Code: `CLAUDE.md`, `settings.json` (hook que resume saídas longas, permissões de leitura, plugin de estilo desligado), `rules/` por tipo de arquivo e `skills/` copiadas, precisa chegar à outra máquina pelo git (decisão do Eric, 21/09/2026). Só `settings.local.json` (permissões concedidas nesta máquina) fica de fora. |
| `.superpowers/` | **Não** | Rascunho de sessão do Claude Code (livro-razão, briefs e relatórios de tarefa da Fase 3); mesma natureza de `.claude/`. |
| `.mcp.json`, `.cbmignore` | **Não, removidos em 29/09/2026** | Registro do servidor `codebase-memory-mcp` em escopo de projeto e as exclusões do índice (22/09/2026, decisão 49). A regra de permanência foi medida em 29/09 com três tarefas fixas (grep × servidor, duas vezes cada): o servidor gastou 8,6% a mais de tokens no total e 4,3% a menos nos novos, sem chegar aos 20% de corte, e saiu junto com o pacote npm (decisão 62; ferramental §7.2). |
| `Documentacao/notebooks/` | **Não** | Notebooks e dados de apoio do livro-texto (Faceli et al., 3. ed., 2025), baixados pelo QR code do livro: material dos autores e da editora, sem licença declarada, 330 MB em 53 mil arquivos que nenhum script do projeto usa. Quem tem o livro baixa a pasta por conta própria; ela é citada no fichamento (decisão 68). |
| `resultados_alvo/**/*.log` | **Sim** | Registro corrido de cada bateria (início e fim de cada modelo, relances, falhas, versão do Ollama); exceção ao `*.log` genérico desde 29/09/2026 (decisão 63). |
| `Documentacao/dashboard/painel-do-projeto.html` | **Sim** | Gerado por `ferramentas/gerar_dashboard.py` a partir dos registros; versionado para o painel abrir em qualquer clone, e `--check` acusa qualquer edição manual. |
| `ferramentas/terceiros/chart.umd.js` | **Sim** | Cópia sem alteração da Chart.js 4.4.1 (licença MIT), que `ferramentas/gerar_dashboard.py` embute no painel; a origem e o código de integridade estão em `ferramentas/terceiros/terceiros.json`, e o `.gitattributes` impede a troca de fim de linha, que mudaria o arquivo (ficha 116, decisão 178). |
| `Programacao/AgenteCore/experimentos/resultados_alvo/fase3_piloto/` | **Não** | Piloto da Fase 3 (1 modelo, 10 casos, 1 época): existe para conferir o encanamento e calibrar o tempo antes das ~60 h; seus JSONL e snapshots confundiriam a leitura de `resultados_alvo/fase3/`, que é o que vale. |

O "hit and run" continua íntegro sem a venv, porque os dois caminhos a
recriam automaticamente:
<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) a lista abaixo diz que o Linux e o macOS usam `./install.sh && ./run.sh` e aponta o relatório para o que foi provado em cada um.
     ! Motivo: "faz a mesma coisa" prometia o mesmo resultado nos dois caminhos; a prova gravada cobre o Linux pelo WSL e o Windows da máquina-alvo, e o macOS ainda não rodou (decisão 153). -->
- **Windows:** duplo clique em `Cobaia.exe`: instala (inclui criar a venv), sobe tudo (o site, a API e o hub central) e abre o navegador no hub (`http://127.0.0.1:8765`), de onde se chega ao site e à API; se o hub não subir, abre o site e a API, como antes (ficha 109).
- **Linux/macOS:** `./install.sh && ./run.sh` recria a venv pelo mesmo caminho. O que foi provado em cada sistema está em [Instalação em detalhe](#instalação-em-detalhe) e no [relatório do instalador](Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md).

## Decisões técnicas e problemas resolvidos

Documentado aqui porque cada um foi descoberto testando ao vivo, não
teorizado, importante pra quem for mexer no ambiente depois entender o
porquê:

<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) no item do XAMPP, "em 3 SOs" passou a "em Windows, Linux e macOS" e a lista de gerenciadores ganhou o `dnf`.
     ! Motivo: o instalador de Linux hoje reconhece `apt` e `dnf` (`instalador/sistema.py`); a lista antiga só citava `apt`. O objetivo (instalar em três sistemas) continua sendo o objetivo, não uma prova: o que foi provado está em "Instalação em detalhe". -->
- **XAMPP foi descartado.** O objetivo era um instalador silencioso e
  roteirizável em Windows, Linux e macOS; o instalador GUI do XAMPP não se presta bem a
  isso. PHP e MariaDB nativos, instalados via linha de comando
  (`winget`/`apt`/`dnf`/`brew`), resolvem sem essa fricção.
- **MariaDB no Windows não registra serviço.** Testado nesta máquina sem
  privilégios de administrador: o `winget install MariaDB.Server` instala
  os binários e já inicializa o data dir (root sem senha), mas não registra
  um Windows Service (isso exigiria elevação). Por isso o MariaDB é sempre
  gerenciado como subprocesso direto no Windows, igual ao PHP e ao uvicorn; 
  ver `_env_common.py::ensure_mariadb_running`.
- **`extension_dir` do PHP vem hardcoded errado.** O build Windows do PHP
  aponta por padrão pra `C:\php\ext`, que não bate com o caminho real de
  instalação do winget. `_env_common.py::php_extension_flags` calcula o
  caminho certo dinamicamente a partir do binário encontrado.
- **`mbstring` é obrigatória, não opcional.** `mb_strimwidth()` é usada em
  5 páginas de produtos (incluindo a home), sem a extensão carregada, é
  **erro fatal**, não warning. Só foi percebido testando a home page a
  fundo (um teste superficial só com `grep` não pegou, porque o conteúdo
  antes do ponto de falha ainda aparecia no HTML).
- **`output_buffering` precisa estar ligado.** `cliente/index.php` ecoa
  HTML antes de `reserva_cli.php` incluir `admin/acesso_com.php`, que só
  então chama `session_start()`, um bug de ordenação pré-existente no
  código original. Um XAMPP/Apache real normalmente mascara isso porque
  `output_buffering` costuma vir ligado por padrão. Sem isso, a sessão de
  login não é retomada corretamente e a página trunca logo após a
  saudação. Resolvido via flag de configuração do PHP (não altera nenhum
  arquivo `.php`).
- **`vw_tbpedidos` usa `LEFT JOIN`, não `JOIN`.** Na primeira versão da
  view (criada do zero, o dump original não tinha essa tabela/view), um
  `JOIN` normal a partir de `tbpedido_reserva` fazia um cliente **sem
  nenhuma reserva ainda** sumir inteiramente da view, quebrando a
  saudação com "Trying to access array offset on value of type null".
  Corrigido fazendo `LEFT JOIN` a partir de `tbusuarios`, e usando
  `u.id_usuario` (não `pr.id_clientes`) como `id_clientes`, assim o campo
  continua correto mesmo sem nenhuma reserva prévia.

## Problemas conhecidos (deixados de propósito)

Decisão do grupo: manter `CobaiaFront` como veio, sem correções de código,
exceto o único caso de segurança justificado abaixo.

| Item | Situação |
|---|---|
| Link "Saiba Mais..." nas listagens de produtos | Aspas do `href` no lugar errado (bug do código original), sempre abre `id_produto=` vazio. Não corrigido. |
| Senha de usuário: texto puro no insert, MD5 no update, sem hash no login | Inconsistência do código original. Não corrigido, o `seed.sql` sempre insere em texto puro, então não afeta o login das contas de teste. |
| Credencial SMTP real hardcoded em `rodape_contato_envia.php` | Decisão explícita do grupo: como é ambiente de teste sem dados reais, foi mantida como está. |

## Segurança

Este é um **ambiente de teste** (cobaia), não um sistema em produção:
credenciais fracas/hardcoded, SQL injection nas queries do CobaiaFront, e
CORS liberado (`*`) na CobaiaAPI são conhecidos e intencionalmente não
corrigidos, fazem parte do escopo de cenários que o agente de QA deve ser
capaz de lidar. Não reutilize esses padrões fora deste projeto. A política de
segurança do repositório, com o canal privado para relatar problemas reais nos
instaladores e nas ferramentas, está em [SECURITY.md](SECURITY.md).

## Troubleshooting

- **`.\install.ps1 : ... a execução de scripts foi desabilitada neste
  sistema` (PSSecurityException):** é a Execution Policy padrão do Windows,
  que bloqueia scripts `.ps1` não assinados, não é um bug do projeto. Use
  `install.cmd`/`run.cmd` em vez de chamar os `.ps1` diretamente (eles
  chamam o PowerShell com `-ExecutionPolicy Bypass`, que vale só pra aquela
  execução, sem mudar nenhuma configuração persistente do sistema). Se
  preferir rodar o `.ps1` direto mesmo assim:
  `powershell -ExecutionPolicy Bypass -File .\install.ps1`.
- **`winget install` parece ter funcionado mas o comando ainda não é
  encontrado:** normal, o PATH só atualiza numa sessão de terminal nova.
  `install.py`/`run.py` já lidam com isso procurando o executável
  diretamente nos caminhos de instalação conhecidos, sem depender do PATH.
- **Porta 8080 ou 8000 já em uso:** edite `FRONT_PORT`/`API_PORT` no topo
  de `run.py`.
- **Erro de conexão com o banco (`Access denied for user 'root'`):** o
  `connect.php` do CobaiaFront espera `root` sem senha. Rode o instalador
  de novo, ele tenta corrigir isso automaticamente; se persistir, ajuste
  manualmente (`ALTER USER 'root'@'localhost' IDENTIFIED BY '';`).
<!-- ! Alteração de IA - Revisar: (25/11/2026, pacote I7) o item do `ModuleNotFoundError` manda rodar `install.cmd` (Windows) ou `./install.sh` (Linux e macOS); o item novo do `--conferir` diz como ver até onde a instalação chegou.
     ! Motivo: o item antigo mandava rodar `install.ps1`, que no Windows esbarra na política de execução do PowerShell (o primeiro item desta lista); o nome certo é `install.cmd`. O `--conferir` e o `registro.json` não tinham menção no Troubleshooting. -->
- **`ModuleNotFoundError` ao rodar a CobaiaAPI:** o venv não foi
  criado/atualizado. Rode `install.cmd` (Windows) ou `./install.sh` (Linux e
  macOS) de novo.
- **Não sei até onde a instalação chegou:** rode `./install.sh --conferir`
  (Linux e macOS) ou `python install.py --conferir` (Windows). A prova diz,
  nível a nível (N1 a N4), o que subiu e o que falhou, e grava o resultado
  em `.ferramentas/prova/registro.json`; `--ate N1` para no primeiro nível.
- **`Instalação interrompida: a versão de ... impede seguir` (Linux):** o
  `versoes.json` marca uma ferramenta fora da faixa aceita. A lista impressa
  logo acima da mensagem mostra a versão encontrada, a testada e a faixa.
- **`Rode o instalador como usuário comum` (Linux):** o instalador recusa rodar
  como root e chama o `sudo` sozinho nos passos que precisam; rode sem `sudo`
  na frente.
