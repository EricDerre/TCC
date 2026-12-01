<!-- ! Alteração de IA - Revisar: arquivo novo (03/11/2026): texto fonte da versão 1 provisória do documento do TCC, no molde do orientador (`Template_TCC_ABNT.docx`, estrutura de `TCC/README.md` do repositório da disciplina) e na NBR 14724, gerado em .docx por `ferramentas/gerar_tcc_docx.py`. As seções 1 a 5 e a 6.9, a 7, o glossário e os apêndices foram escritas a partir do projeto de pesquisa V3 (`Documentacao/Projeto de Pesquisa - ABNT 15287_2025 - V3.md`, itens 1 a 9 da revisão ABNT já aplicados) e do Memorial; as seções 4.1.7 a 4.2.4 e 6.1 a 6.7 foram redigidas por agentes de apoio a partir dos levantamentos e dos relatórios por fase, com cada número copiado da fonte indicada em comentário logo depois da frase. Os comentários não vão para o Word. Depois da montagem, um revisor (agente) conferiu cerca de 250 números das seções escritas pelo Claude e as 62 referências contra as chamadas do texto; as 35 correções dele (casos inéditos contados duas vezes no resumo, site legado cedido e não construído, probabilidade conjunta dos tokens do rótulo, as três camadas da trilha, letras das entradas AUTOPSIAS e ARIZE AI, entre outras) foram aplicadas por script em 03/11/2026 e estão listadas, com o trecho antigo, o novo e o motivo, em `Documentacao/memorial/5-metodo-e-ferramental/dados/revisao-tcc-v1-2026-11-03.json`.
     ! Motivo: o Eric fechou a ficha 25 pela opção (b) em 03/11/2026 (decisão 83): um documento provisório agora, para o grupo ver o que melhorar, já no molde e nas regras do documento final. O Markdown é a fonte versionada e revisável (tags de IA, origem dos números, revisão por script); o .docx é regenerado dele a cada versão. Números sem origem no Memorial ficaram marcados [conferir]. -->

<!-- ! Alteração de IA - Revisar: versão 2 (05/11/2026): o texto passa a ir até o que a Fase 4 mediu em 05/11/2026, pela lista da seção 15 de `Documentacao/memorial/3-resultados-e-analises/fase-4-relatorio.md`, com as respostas às fichas 42 a 45 (decisões 90 a 93), dadas no mesmo dia. Os 12 itens da lista estão feitos (resumo, abstract, siglas, 3, 5, 5.1, 5.3, 5.5 a 5.8, 6.7, 6.9, 7, referências, glossário e Apêndice B). As corridas 18c, 21c, 23 e 24, que as decisões 90 a 92 acrescentaram, ainda não rodaram e entram como pendentes, com as corridas 18b e 21b como leituras vigentes até lá; o trace, o painel ao vivo e o explorador entram como não feitos na Fase 4 (decisão 93). Cada trecho tocado tem tag própria logo acima. Um revisor (agente, só leitura) conferiu os números e as citações; o resultado está em `Documentacao/memorial/5-metodo-e-ferramental/dados/revisao-tcc-v2-2026-11-05.json`.
     ! Motivo: o Eric pediu a atualização do texto formal com o que a Fase 4 mediu. A versão 1 parava em 01/11/2026 e dizia que faltavam pacotes que já rodaram, e as decisões 82 e 85 a 93 mandam levar as limitações e as corridas novas ao documento; quando as corridas pendentes rodarem, os números delas entram na versão seguinte. -->
<!-- ! Alteração de IA - Revisar: versão 3 (05/11/2026): a seção 6 passa a contar os resultados com figuras e a explicação de como lê-las, e a análise aprofundada vira a seção 6.10. Nenhum número novo de corrida: as corridas 18c, 21c, 23 e 24 seguem pendentes.
     ! Motivo: pedido do Eric em 05/11/2026, depois da versão 2, para deixar o documento mais legível; a versão anterior tinha só tabelas e parágrafos com dezenas de números. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, decisão 158) o campo Orientador dos Dados abaixo passou a levar o nome e a titulação: "Prof. Me. Rafael Oliveira Cotrin".
     ! Motivo: o campo estava com "[conferir o nome completo e a titulação do orientador]", e é ele que o gerador do Word (`ferramentas/gerar_tcc_docx.py`) escreve na folha de rosto; o Eric disse o nome e a titulação ("Mestre") na sessão principal em 25/11/2026. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) versão 5 (26/11/2026): os campos Versão e Data dos Dados abaixo passam a 5 e a 26/11/2026, para a geração do Word e do PDF finais.
     ! Motivo: o documento ainda dizia versão 3, de 05/11/2026; a versão 4 é o Word que um coautor entregou (decisão 174), e a decisão 179 manda gerar a versão 5 no dia do fechamento da Pós-Fase 4. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, Pós-Fase 4, pacote Q8) versão 6 (27/11/2026): os campos Versão e Data dos Dados abaixo passam a 6 e a 27/11/2026.
     ! Motivo: decisão 189: o Eric pediu a geração do Word e do PDF da versão 6, com o capítulo 6 reorganizado e o texto sem depender de citações internas. -->
## Dados

<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 192) a chave `Versão` passa de 6 para 7, com a mesma data.
     ! Motivo: depois da versão 6, as seções 1.1 e 4.1.2 e duas entradas das Referências mudaram com as páginas de Hammoudi (2016) e de Faceli et al. (2025) (decisão 191); o gerador nomeia o Word pela versão, e um arquivo novo com o nome da versão 6 apagaria o que já foi entregue ao orientador. -->
- **Universidade:** Universidade Cidade de São Paulo - UNICID
- **Curso:** Curso de Ciência da Computação
- **Autores:** Eric Conde Derre | Erick do Carmo Esteves | Guilherme Penha dos Santos | João Victor Fonseca Silva | Kennedy Fernando de Oliveira Gundim | Leandro Henrique da Silva Patricio | Pedro Henrique Torres Gonçalves
- **Título:** Desenvolvimento de um agente de QA end-to-end (E2E) autônomo com capacidades de self-healing
- **Subtítulo:** Focado na fronteira de integração
- **Natureza:** Trabalho de Conclusão de Curso apresentado ao Curso de Ciência da Computação da Universidade Cidade de São Paulo (UNICID), como requisito parcial para obtenção do título de Bacharel em Ciência da Computação.
- **Orientador:** Orientador: Prof. Me. Rafael Oliveira Cotrin
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) chave nova `Grau` no bloco Dados.
     ! Motivo: a ficha catalográfica (decisão 158) traz o grau do curso; sem a chave o gerador escreve "Graduação". -->
- **Grau:** Bacharelado em Ciência da Computação
- **Local:** São Paulo
- **Ano:** 2026
<!-- ! Alteração de IA - Revisar: (01/12/2026, decisões 198 a 204) a chave `Versão` passa de 7 para 8 e a `Data`, para 01/12/2026.
     ! Motivo: a revisão final mudou o texto de todas as seções (o corte, as datas, as normas em vigor e as correções conferidas contra as fontes); o gerador nomeia o Word e o PDF pela versão e pela data, e a versão 7 fica guardada como estava. -->
- **Versão:** 8
- **Data:** 01/12/2026

# AGRADECIMENTOS

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) texto dos Agradecimentos, no lugar da frase provisória.
     ! Motivo: o Eric escolheu no quadro o texto curto proposto (ficha 104, decisão 165); a frase "[Opcional. Versão provisória: ...]" sairia assim no Word final. -->
Ao Prof. Me. Rafael Oliveira Cotrin, pela orientação e pelas reuniões de acompanhamento ao longo do semestre.

À Universidade Cidade de São Paulo e aos professores do Curso de Ciência da Computação.

Ao analista de QA que leu e avaliou os relatórios do agente e as propostas de edição da biblioteca, sem ter participado do projeto.

Às nossas famílias e aos colegas, pelo apoio durante o curso.

# RESUMO

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o resumo foi reescrito em frases curtas, na ordem problema, objetivo, método, resultados e conclusão com o limite; saíram os números secundários (a diferença média por cenário, o intervalo de 95%, o valor-p do teste dos sinais e a conta dos 25 casos inéditos na tela), que estão na seção 6; saiu o nome do Playwright; deriva de contrato, biblioteca, modelo quantizado e hub passaram a ser explicados na primeira menção; e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): o resumo passava de 500 palavras, o limite da NBR 6028, tinha três frases de 69 a 113 palavras com vários resultados cada, e os leitores apontaram números secundários demais e termos sem explicação (biblioteca, hub, "atrás de validação", "barreira"). -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: "arquivo gravado" virou "caso escrito", o nome usado no resto do documento, e a comparação do sucesso da tarefa passou a "49 de 50" e "14 de 30", a forma do corpo.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou quatro nomes para a mesma coisa (arquivo gravado, caso escrito, casos lidos do arquivo e fixture). -->
A automação de testes de ponta a ponta (end-to-end, E2E) custa caro para manter. Mudar a interface quebra os localizadores dos roteiros, e mudar em silêncio o formato dos dados de uma API (deriva de contrato) quebra a integração contínua sem apontar a causa. Este trabalho desenvolve e mede um agente de garantia de qualidade (QA) E2E autônomo, com autocura (self-healing) de localizadores e diagnóstico de causa raiz na fronteira entre a interface e a API. O agente roda um modelo de linguagem grande (LLM) na máquina do usuário, sem GPU nem nuvem. O método é experimental: duas aplicações-alvo do grupo, um front-end legado em PHP e uma API em FastAPI, recebem falhas injetadas deterministicamente, de uma taxonomia de 23 causas em seis classes e três níveis de dificuldade. Os critérios de leitura de cada medida são fixados antes da execução. Foram comparados modelos locais quantizados (comprimidos para caber na memória comum) sem documentação, com uma biblioteca de documentação (fichas curtas sobre o sistema testado) e com essa biblioteca editada pelo próprio modelo, cada edição conferida em código. A comparação levou à escolha do qwen2.5:7b com a biblioteca que ele mesmo escreveu, sem que o ganho dessa biblioteca se repetisse nos casos inéditos. Na tela do navegador, sem o modelo, a cura de seletor resolveu as 160 execuções de 16 quebras de localizador armadas, com tempo de reparo mediano de 0,639 s. <!-- fonte: roadmap.md §2.11 --> O diagnóstico lido da tela acertou 32 de 37 casos, contra 30 dos mesmos casos lidos do caso escrito (o caso fixo, gravado em arquivo); a busca foi ajustada sobre esses casos. <!-- fonte: resultados_alvo/fase4/tela_v4.md; roadmap.md §2.19 --> A probabilidade que o modelo dá ao rótulo serviu de sinal de triagem para revisão humana, e não de barreira automática. Cada caso sai com uma trilha de raciocínio aberta (o registro, montado por código, do que o agente observou, recuperou e respondeu) e com um relatório de defeito no molde do syllabus CTFL 4.0. Os dois ficam num hub, página local que centraliza o projeto, onde o veredito é sempre do analista. Um analista de QA de fora do projeto tomou a decisão apropriada (aceitar o diagnóstico certo, recusar o errado) em 30 de 36 relatórios, sem medida de tempo. <!-- fonte: resultados_alvo/fase4/leitura_revisao_v3.md --> Na medida de valor, em dez cenários com cinco repetições, o agente reparou (nos quatro cenários de localizador) ou diagnosticou (nos seis de contrato) mais rápido que três integrantes do grupo em todos. O tempo médio de reparo foi de 66,3 s contra 219,7 s, o resultado central do trabalho. <!-- fonte: resultados_alvo/fase5/medicao.md --> O sucesso da tarefa (Task Success) foi de 49 de 50 execuções contra 14 de 30 tentativas das pessoas, com a ressalva de que esse veredito depende da sessão de um integrante. <!-- fonte: resultados_alvo/fase5/medicao.md; decisoes.md decisão 151 --> As falhas são armadas, e não ocorridas; as medidas valem para uma máquina e para dez cenários escolhidos pelo grupo. A linha de base são três estudantes do próprio grupo, no começo da prática. O código e os registros de cada medida são públicos.

Palavras-chave: testes end-to-end; self-healing; modelos de linguagem locais; diagnóstico de causa raiz; deriva de contrato de API.

# ABSTRACT

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o abstract foi reescrito como versão fiel do resumo novo: mesmas frases curtas, mesma ordem, sem a diferença média por cenário, o intervalo de 95%, o valor-p e a conta dos 25 casos inéditos na tela; com o limite da biblioteca nos casos inéditos, que faltava; e com as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): o abstract acompanhava o resumo antigo, com duas frases de 86 e 105 palavras, e não dizia que o ganho da biblioteca escrita pelo modelo não se repetiu nos casos inéditos. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: "recorded file" virou "written case", como no resumo.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
End-to-end (E2E) test automation is costly to maintain. Changing the user interface breaks the locators of test scripts, and silently changing the format of an API's data (contract drift) breaks continuous integration without pointing to the cause. This work develops and measures an autonomous E2E quality assurance (QA) agent with self-healing of locators and root-cause diagnosis at the boundary between the user interface and the API. The agent runs a large language model (LLM) on the user's machine, with no GPU or cloud. The method is experimental: two target applications of the group, a legacy PHP front end and a FastAPI back end, receive deterministically injected faults from a taxonomy of 23 causes in six classes and three difficulty levels. The reading criteria of each measurement are fixed before execution. Quantized local models (compressed to fit in ordinary memory) were compared without documentation, with a documentation library (short entries about the system under test) and with that library edited by the model itself, each edit checked by code. The comparison led to the choice of qwen2.5:7b with the library it wrote itself, although the gain from that library did not repeat on unseen cases. On the browser screen, without the model, locator healing resolved all 160 runs of 16 armed locator breakages, with a median repair time of 0.639 s. Diagnosis read from the screen got 32 of 37 cases right, against 30 of the same cases read from the written case (the fixed case, stored in a file); the search was tuned on these cases. The probability the model assigns to its label served as a triage signal for human review, not as an automatic barrier. Each case comes with an open reasoning trail (the record, assembled by code, of what the agent observed, retrieved and answered) and with a defect report shaped after the CTFL 4.0 syllabus. Both are kept in a hub, a local page that centralizes the project, where the verdict always belongs to the analyst. A QA analyst from outside the project made the appropriate decision (accepting a correct diagnosis, rejecting a wrong one) in 30 of 36 reports, with no time measurement. In the value measurement, on ten scenarios with five repetitions, the agent repaired (in the four locator scenarios) or diagnosed (in the six contract scenarios) faster than three group members in all of them. The mean time to repair was 66.3 s against 219.7 s, the central result of this work. Task success was 49 of 50 runs against 14 of 30 attempts by the people, with the caveat that this verdict depends on one member's session. The faults are armed rather than naturally occurring; the measurements hold for one machine and for ten scenarios chosen by the group. The baseline consists of three students from the group itself, at the beginning of their practice. The code and the records of every measurement are public.

Keywords: end-to-end testing; self-healing; local language models; root-cause diagnosis; API contract drift.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) na lista de siglas, a definição do TNR troca "deixa em paz" por "não é acionado".
     ! Motivo: decisão 183 (ficha 121): o parecer de fora achou o registro coloquial demais para uma monografia, e o Eric aprovou trocar só estes termos; a troca não muda sentido nem número. -->
# LISTA DE ABREVIATURAS E SIGLAS

<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) a lista perdeu a sigla CoT, que o texto deixou de usar, e ganhou ARM, PDF, URL e W3C, que o texto usa.
     ! Motivo: revisão final do documento (decisão 201): a contagem por script mostrou uma sigla sem uso depois do corte e quatro usadas sem estarem na lista. -->

- **API** Application Programming Interface (interface de programação de aplicações)
- **ARM** Advanced RISC Machine (arquitetura de processadores)
- **AUROC** Area Under the Receiver Operating Characteristic curve (área sob a curva ROC)
- **BM25** Best Matching 25 (função de ordenação por relevância lexical)

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) sigla BSTQB.
     ! Motivo: a seção 4.1.11 cita a tradução do syllabus feita pelo BSTQB. -->
- **BSTQB** Brazilian Software Testing Qualifications Board (conselho brasileiro de qualificação em teste de software)
- **CI/CD** Continuous Integration / Continuous Delivery (integração e entrega contínuas)
- **CPU** Central Processing Unit (unidade central de processamento)
- **CSS** Cascading Style Sheets (folhas de estilo em cascata)

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) sigla CTFL.
     ! Motivo: as seções 4.1.11 e 5.8 citam o syllabus CTFL 4.0. -->
- **CTFL** Certified Tester Foundation Level (certificação de testador, nível fundamental)
- **DOM** Document Object Model (modelo de objetos do documento)
- **E2E** End-to-End (de ponta a ponta)
- **GBNF** GGML BNF (formato de gramática que restringe a saída do modelo a uma lista fechada)
- **GPU** Graphics Processing Unit (unidade de processamento gráfico)
- **HTML** HyperText Markup Language (linguagem de marcação de hipertexto)
- **HTTP** HyperText Transfer Protocol (protocolo de transferência de hipertexto)
- **IA** Inteligência Artificial
- **IC** Intervalo de Confiança

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) sigla ISTQB.
     ! Motivo: as seções 4.1.11 e 5.8 citam o syllabus do ISTQB. -->
- **ISTQB** International Software Testing Qualifications Board (conselho internacional de qualificação em teste de software)
- **JSON** JavaScript Object Notation (notação de objetos em JavaScript)
- **JSONL** JSON Lines (arquivo com um objeto JSON por linha)
- **LLM** Large Language Model (modelo de linguagem grande)
- **MoE** Mixture of Experts (mistura de especialistas)
- **MTTR** Mean Time To Repair (tempo médio de reparo)
- **NVMe** Non-Volatile Memory Express (interface do disco de estado sólido)

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) sigla ODS.
     ! Motivo: a seção 3 cita os ODS desde 25/11/2026 e a sigla não estava na lista. -->
- **ODS** Objetivos de Desenvolvimento Sustentável
- **PDF** Portable Document Format (formato de documento portátil)
- **PHP** PHP: Hypertext Preprocessor (linguagem de programação do front-end legado)
- **QA** Quality Assurance (garantia de qualidade)
- **RAG** Retrieval-Augmented Generation (geração aumentada por recuperação)
- **RAM** Random Access Memory (memória de acesso aleatório)
- **SDLC** Software Development Life Cycle (ciclo de vida de desenvolvimento de software)
- **SVG** Scalable Vector Graphics (gráfico vetorial)
<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) siglas novas TNR e TPR.
     ! Motivo: as seções 5.7, 6.7 e 6.9 passaram a usar a medida TPR vezes TNR da avaliação da trilha. -->
- **TNR** True Negative Rate (parcela dos acertos em que um sinal não é acionado)
- **TPR** True Positive Rate (parcela dos erros que um sinal pega)
- **UNICID** Universidade Cidade de São Paulo
- **URL** Uniform Resource Locator (endereço de um recurso na web)
- **W3C** World Wide Web Consortium (consórcio que padroniza a web)

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) sigla WSL.
     ! Motivo: a seção 6.1 passou a citar o WSL. -->
- **WSL** Windows Subsystem for Linux (subsistema do Windows para Linux)

# 1 INTRODUÇÃO

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, entrou uma frase de abertura antes da 1.1, e as três subseções tiveram as frases longas quebradas; a pergunta de pesquisa ficou letra por letra, separada da frase que a anuncia.
     ! Motivo: revisão final do documento (decisões 198 a 204): a seção abria direto num subtítulo, e os leitores apontaram frases de 90 a 100 palavras na delimitação, na pergunta e na estrutura do trabalho. -->
Esta seção apresenta o contexto e a delimitação do tema, o problema de pesquisa e a estrutura do documento.

## 1.1 Contextualização e Delimitação do Tema

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o parágrafo da delimitação foi dividido em três (escopo, o que o agente faz, o que fica com o desenvolvedor), com frases curtas e registro impessoal; os quatro parágrafos de contexto ficaram quase iguais, com as mesmas chamadas de citação.
     ! Motivo: revisão final do documento (decisões 198 a 204): o parágrafo da delimitação tinha mais de 230 palavras e uma frase de 90, e os leitores apontaram trechos coloquiais ("roda sozinho", "sem ninguém no meio"). -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, decisão 173) a seção 1.1 passou a ter o contexto escrito por um coautor (pull request #1, commit `761c777f`, entregue no Word `TCC_v4_20261105.docx`), em quatro parágrafos com três fontes novas (HAMMOUDI, 2016; LERCHER et al., 2024; HUSAKOVSKYI, 2025), e manteve a delimitação que já estava aqui, no presente, com o que ele acrescentou (conferir que o fluxo voltou a passar e a revisão humana). As três entradas foram para as Referências.
     ! Motivo: o Word do coautor foi feito sobre a versão de 05/11/2026, sem a Fase 5, a Pós-Fase 4, o instalador, o hub e os ODS, então trocar um Word pelo outro perderia tudo isso; a junção é nesta fonte. Em relação ao texto dele: a citação de Lercher estava com 2023 (ano da versão prévia) e a referência com 2024; havia dois travessões; a delimitação voltava ao futuro ("deverá", "utilizará") para um agente já construído e medido; e "supervisão humana", atribuída a Husakovskyi, não está no resumo do artigo, que fala de execução adaptativa e de colaboração entre o especialista e a IA. A frase da esteira de CI/CD ficou porque é onde a sigla é explicada pela primeira vez. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 191) o segundo parágrafo da seção 1.1 passa a citar Hammoudi (2016) com as páginas da dissertação, e o exemplo de `firstname` passa a ser dito como o exemplo que a própria dissertação monta, não como uma das quebras observadas no estudo.
     ! Motivo: as oito aplicações, os 73,62% e os exemplos só tinham sido vistos em fonte secundária, porque o PDF não abria (decisão 173). Em 27/11/2026 o Eric baixou a dissertação pelo navegador interno, e a busca por script (pymupdf, `.superpowers/fontes/hammoudi-2016/`, fora do Git) achou cada dado na página impressa: as oito aplicações e as 453 versões na Tabela 3.1 (p. 10); os 73,62% das 1.065 quebras envolvendo localizadores na p. 35, ditos sobre o total das causas de quebra; o identificador `firstname` que vira `firstName` no exemplo da Figura 2.3 (p. 8); e as categorias "Invalid Text Field Input" (valor que o campo deixou de aceitar, 2.1, p. 30) e "Value Absent from Dropdown List" (opção que saiu da lista suspensa, 2.3, p. 31). O texto antigo punha o exemplo de `firstname` "entre as situações identificadas", e ele é um exemplo didático do capítulo 2 da dissertação. -->
A automação de testes end-to-end (E2E) tem papel importante na verificação da qualidade e na prevenção de regressões em aplicações web. Sua manutenção, porém, é um desafio recorrente, principalmente pela fragilidade dos roteiros de teste diante da evolução das aplicações. Alterações aparentemente simples na interface podem interromper testes que antes funcionavam. Quando isso acontece, a esteira de CI/CD (integração contínua e entrega contínua) para, e a equipe gasta tempo em triagens manuais.

Hammoudi (2016) analisou 453 versões de oito aplicações web (p. 10) e identificou que 73,62% das 1.065 quebras de teste observadas envolviam os localizadores dos elementos da interface (p. 35) <!-- fonte: HAMMOUDI (2016), conferida no PDF da dissertação em 27/11/2026. Tabela 3.1, p. 10: as oito aplicações (PHPFusion, Address Book, PHPAgenda, MyCollaboration, Joomla, MyMovieLibrary, Dolibarr e YourContacts), cujas versões somam 453; p. 35: "across all causes of test breakages, 73.62% involved locators", com 1.065 como o total das causas; a contagem por aplicação está na Tabela 5.1, p. 36 -->. A dissertação ilustra esse tipo de quebra com um exemplo: o identificador de um campo de texto muda de `firstname` para `firstName` na versão nova da aplicação, e o teste deixa de localizar o campo, embora ele continue na página (Hammoudi, 2016, p. 8). O estudo também classifica as quebras causadas por um valor que o campo deixou de aceitar e por uma opção que saiu de uma lista suspensa (Hammoudi, 2016, p. 30-31). Assim, a evolução da aplicação gera falhas nos testes e exige trabalho de investigação e manutenção.

O problema também alcança a integração entre sistemas por meio de interfaces de programação de aplicações (APIs). Na evolução de arquiteturas baseadas em serviços, alterações incompatíveis na estrutura ou no comportamento das interfaces podem comprometer os sistemas consumidores. Lercher *et al.* (2024), a partir de entrevistas com profissionais de 11 empresas, identificaram dificuldades na análise do impacto dessas mudanças e na comunicação entre as equipes responsáveis pelos serviços. Essas alterações provocam falhas nos consumidores sobretudo quando o impacto não é identificado ou comunicado. Nesse contexto, a divergência entre o contrato esperado e a resposta efetivamente entregue pela API, associada ao conceito de *contract drift* (deriva de contrato), é um ponto relevante para a confiabilidade dos testes de integração.

Diante desses desafios, abordagens baseadas em inteligência artificial têm sido exploradas para ampliar a automação dos processos de garantia da qualidade (*Quality Assurance*, QA). Em vez de substituir os profissionais, essas soluções podem auxiliar na execução de tarefas repetitivas, na identificação de anomalias e na análise de falhas. Husakovskyi (2025) discute o potencial da IA na evolução das estratégias de automação de testes, incluindo a execução adaptativa dos testes e a colaboração entre o especialista humano e a IA. Assim, a identificação de elementos equivalentes após alterações na interface ou a análise de divergências nas respostas de APIs podem ser apoiadas por agentes inteligentes. Decisões sobre alterações funcionais, critérios de aceitação e riscos permanecem com os profissionais.

Neste escopo, o presente trabalho delimita-se ao desenvolvimento de um agente de QA E2E autônomo com capacidades de *self-healing* (autocura), focado na fronteira de integração entre a interface e a API (front-to-back). O agente executa um modelo de linguagem grande (LLM) inteiramente na máquina do usuário, sem GPU dedicada e sem serviço em nuvem.

O agente trata duas famílias de falha. A primeira é a quebra do localizador que o roteiro de teste usa para encontrar um elemento na tela: o agente busca um elemento equivalente, aplica a correção numa reexecução e confere se o fluxo previsto voltou a passar. A segunda é a quebra do contrato da API: o agente a diagnostica e a entrega ao desenvolvedor com a causa raiz, a evidência e o grau de confiança.

O agente é autônomo no sentido de que executa todo o percurso, da detecção da falha ao resultado conferido, sem intervenção humana durante a execução. A decisão sobre o código continua com o desenvolvedor, que recebe a correção do localizador como sugestão e o diagnóstico do contrato como relatório. O trabalho investiga, assim, se a inteligência artificial local é viável no apoio à manutenção de testes E2E, sem dispensar a revisão técnica humana.

## 1.2 Problema de Pesquisa

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a pergunta de pesquisa ficou letra por letra, mas passou a ser uma frase própria, depois da frase que a anuncia; a explicação das três partes virou uma lista de três itens, com as fases entre parênteses.
     ! Motivo: revisão final do documento (decisões 198 a 204): a frase que anunciava a pergunta e a própria pergunta formavam uma frase de 93 palavras, e a explicação das três partes tinha 100 palavras numa frase só. -->
Diante da fragilidade dos testes automatizados e das limitações de infraestrutura corporativa (máquinas sem GPU e dados da aplicação que não podem ser enviados a um serviço externo, como a seção 3 justifica), levanta-se a questão de pesquisa a seguir. Como um modelo de linguagem grande (LLM), aliado à interceptação bidimensional (a árvore de acessibilidade da interface e o tráfego de rede entre ela e a API), pode diagnosticar autonomamente falhas na fronteira de integração front-to-back, sem a necessidade de acoplamento à lógica interna do servidor, operando sob restrições de hardware local?

A pergunta tem três partes, e cada uma recebe neste trabalho uma resposta medida (as fases estão descritas na seção 5.1):

- se um modelo pequeno, quantizado e rodando em CPU acerta a causa raiz com frequência suficiente para ser útil (Fases 2-A, 2-B e 3);
- se o agente sinaliza quando pode estar errado, para chamar o humano em vez de errar com confiança (Pré-Fase 4 e Fase 4);
- se a cura de localizador e o diagnóstico ao vivo funcionam na tela real, com o tempo de reparo medido e comparado com o de pessoas que fazem à mão os mesmos cenários (Fases 4 e 5).

## 1.3 Estrutura do Trabalho

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o parágrafo único passou a frases curtas, uma por seção, com a estrutura nova do documento (a discussão na 6.9, as limitações numa lista só na 6.9.3 e os sete apêndices, de A a G); saíram a lista das fases e a menção aos relatórios gerados por script no Memorial; a definição da trilha de raciocínio aberta ficou letra por letra.
     ! Motivo: revisão final do documento (decisões 198 a 204): o parágrafo tinha quase 300 palavras e três frases de mais de 60, repetia o sumário e dependia de um documento externo (o Memorial), que a banca não lê. -->
A seção 2 apresenta os objetivos, e a seção 3, a justificativa. A seção 4 reúne a fundamentação teórica e os trabalhos relacionados. A seção 5 descreve a metodologia: as fases do trabalho, a infraestrutura local, as aplicações-alvo e a injeção de falhas e a escolha do modelo. Descreve também o diagnóstico ao vivo com a trilha de raciocínio aberta (o registro, montado por código, do que o agente observou, recuperou e respondeu), a cura de seletor, as métricas e o que o agente entrega a quem revisa.

A seção 6 apresenta os resultados, uma subseção por fase. Cada resultado é dito uma vez, com uma figura e a explicação de como lê-la. A discussão está na seção 6.9, que responde à pergunta de pesquisa e reúne as limitações numa lista só (seção 6.9.3). A seção 7 traz a conclusão.

Seguem as referências, o glossário e sete apêndices:

- Apêndice A: a taxonomia de causas raiz;
- Apêndice B: onde está cada coisa no repositório;
- Apêndice C: as corridas;
- Apêndice D: as tabelas auxiliares por corrida;
- Apêndice E: o protocolo da linha de base manual e as regras de leitura da Fase 5;
- Apêndice F: o produto (o instalador, o hub de revisão e a seleção de cenários pelo Git);
- Apêndice G: as ferramentas e abordagens avaliadas e descartadas.

# 2 OBJETIVOS

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, entrou uma frase de abertura antes da 2.1; o objetivo geral e os cinco objetivos específicos ficaram letra por letra.
     ! Motivo: revisão final do documento (decisões 198 a 204): a seção abria direto num subtítulo; os objetivos têm redação aprovada pelo autor e não mudam. -->
Esta seção apresenta o objetivo geral do trabalho e os cinco objetivos específicos que o desdobram.

## 2.1 Objetivo Geral

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, nenhuma mudança no texto; só a marcação.
     ! Motivo: revisão final do documento (decisões 198 a 204): o objetivo geral tem redação aprovada pelo autor e fica letra por letra. -->
Desenvolver, implementar e mensurar a eficácia de um agente de QA E2E autônomo, utilizando um LLM executado localmente para realizar o *self-healing* dos localizadores de scripts de teste e para produzir o diagnóstico de causa raiz a partir da análise conjunta da interface e da interceptação de rede, facilitando a depuração pela equipe.

## 2.2 Objetivos Específicos

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, nenhuma mudança no texto; só a marcação.
     ! Motivo: revisão final do documento (decisões 198 a 204): os cinco objetivos específicos têm redação aprovada pelo autor e ficam letra por letra, inclusive o quinto, com a linha de base manual. -->
- Levantar a fundamentação teórica e preparar o ambiente base, pesquisando metodologias de automação com LLMs, extração de árvores de acessibilidade e quebra de contrato de APIs;
- Prototipar a camada de inferência local, configurando o orquestrador e o runtime de modelos (Ollama) para executar um modelo da família Qwen2.5 em variante quantizada, com porte e variante (instrução geral ou código) definidos experimentalmente, integralmente na máquina do usuário, sem dependência de infraestrutura em nuvem;
- Implementar o módulo de filtragem de contexto (poda da árvore de acessibilidade) para impedir o estouro da janela de contexto do LLM;
- Desenvolver o agente de interceptação e self-healing, integrando a automação do navegador para capturar as requisições HTTP e codificar a lógica autônoma de correção de localizadores e de diagnóstico;
- Mensurar e validar a precisão e o desempenho do agente contra as aplicações de teste, utilizando injeção determinística de falhas, e comparar o tempo de reparo e o sucesso da tarefa do agente com os de pessoas que fazem à mão os mesmos cenários (linha de base manual).

# 3 JUSTIFICATIVA

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as frases longas foram quebradas; a lista de resultados da Fase 4 (a cura das 160 execuções, o 0,639 s, os 31 de 36, os 25 de 36 e os 75,0%) e os tempos da Fase 5 no parágrafo dos ODS (66,3 s e 219,7 s) saíram e viraram remissões às seções 6.7 e 6.8; a explicação de "copiloto" ficou numa frase, sem repetir a da seção 1.1; o parágrafo dos ODS ficou mais curto, com as três metas e a ressalva da meta 17.6. A escolha dos três ODS segue a do grupo, com o texto das metas conferido na página das Nações Unidas no Brasil.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram que a Justificativa trazia resultados que pertencem à seção 6 (com número de corrida e versão de ponte que o leitor ainda não conhece), uma frase de 112 palavras, a explicação de autonomia repetida da seção 1.1 e o parágrafo dos ODS ocupando quase 40% da seção. -->
Este trabalho justifica-se pela necessidade de ferramentas de assistência que acelerem a análise de causa raiz pelas equipes técnicas. Tradicionalmente, quando ocorre uma falha silenciosa na integração cliente-servidor, perde-se tempo cruzando capturas de tela com logs de servidor para entender o desvio.

O agente proposto atua como um copiloto de depuração. Ele une a leitura estruturada da interface renderizada à interceptação nativa de rede do framework Playwright, pré-processa a falha e entrega ao desenvolvedor um diagnóstico rápido de onde o contrato da API divergiu do esperado pela interface. "Copiloto" diz quem decide sobre o código, e não como o agente roda: a execução é autônoma, e a decisão de incorporar a correção fica com o desenvolvedor (seção 1.1). O projeto visa melhorar o tempo de resposta da equipe a defeitos de API e reduzir o desgaste com a manutenção de rotinas frágeis, para que o profissional se concentre na revisão da qualidade e da arquitetura.

Há ainda uma justificativa de viabilidade. Este trabalho parte da premissa de que muitas equipes não dispõem de GPU ou não podem enviar dados da aplicação a um serviço externo, premissa que o grupo não mediu. Se o agente só funcionasse com uma GPU em nuvem, a ferramenta não seria utilizável fora do ambiente acadêmico. Por isso o trabalho mede o que um modelo quantizado consegue fazer em uma máquina corporativa comum, sem direitos de administrador, e declara onde ele não basta. Os resultados sustentam a aposta: a cura de seletor e o diagnóstico de causa raiz estão na seção 6.7, e a comparação com pessoas, na seção 6.8.

O trabalho também se relaciona com três Objetivos de Desenvolvimento Sustentável (ODS) da Agenda 2030 (Nações Unidas, 2015), por afinidade e sem medir os indicadores de nenhum deles. O primeiro é o ODS 9, na meta 9.5, que trata de fortalecer a pesquisa científica, melhorar as capacidades tecnológicas e incentivar a inovação: o agente é pesquisa aplicada em teste de software e roda em CPU, sem GPU e sem serviço externo. O segundo é o ODS 8, na meta 8.2, de produtividade por modernização tecnológica e inovação: nos dez cenários da Fase 5, o agente reparou mais rápido que as pessoas (seção 6.8), o que vale para esses cenários e não para a produtividade de uma empresa. O terceiro, que o grupo quis destacar, é o ODS 17, na meta 17.6, de acesso à ciência, à tecnologia e à inovação e de compartilhamento de conhecimentos. O código, os registros de cada medida e a documentação são públicos, sob licença MIT, para que outra equipe possa reproduzir, conferir e reaproveitar o que foi feito. A meta também fala de cooperação entre países, que este trabalho não fez; o vínculo é com o acesso aberto ao conhecimento.

# 4 FUNDAMENTAÇÃO TEÓRICA

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura ficou mais curta e perdeu a menção ao Memorial; as 4.1.1 a 4.1.14 foram enxugadas, com as frases longas quebradas e os resultados do projeto trocados por remissão à seção 6; as 4.2.2, 4.2.3 e 4.2.4 viraram uma só, com o detalhe do colibri, do Brainiac, do codebase-memory e a tabela das opções da Pré-Fase 4 levados ao Apêndice G; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram frases de mais de 60 palavras, resultados do projeto adiantados na Fundamentação (AUROC, 93% a 96% repetidos, números da Fase 3), três parágrafos sobre tokens, subseções inteiras para ferramentas descartadas e a numeração interna do levantamento na linha da tabela. -->

Este trabalho fundamenta-se na literatura técnico-científica sobre o uso de modelos generativos no ciclo de vida de desenvolvimento de software (SDLC), nos fundamentos clássicos de aprendizado de máquina e em cinco rodadas de levantamento bibliográfico feitas ao longo do projeto. A seção 4.1 apresenta os conceitos que sustentam o desenho do agente. A seção 4.2 situa o trabalho entre os trabalhos relacionados, inclusive as ferramentas e abordagens avaliadas e descartadas, com o motivo.

## 4.1 Conceitos Fundamentais

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, entrou a frase de abertura; em cada subseção ficaram o conceito, a literatura e o papel no trabalho, sem repetição; os resultados do projeto (AUROC da sonda, 14 de 46 erros, 93% a 96% de adesão à documentação errada) viraram remissão às seções 6.3 e 6.6; as frases de mais de 60 palavras foram quebradas; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico e entraram as correções conferidas contra as fontes (AUROC não é calibração, Joseph sem revisão por pares, InstaTunnel como blog corporativo com Lercher et al. ao lado, Prune4Web com o programa de poda escrito pelo modelo, Biswas como estudo de caso do próprio autor).
     ! Motivo: revisão final do documento (decisões 198 a 204): a seção abria direto num subtítulo, adiantava números que a seção 6 já dá, repetia o mesmo achado em duas subseções e tinha cerca de 600 palavras sobre tokens e janela de contexto. -->

Esta seção apresenta os conceitos em que o agente se apoia, do self-healing à confiança pela probabilidade do rótulo, à seleção de testes e aos experimentos com pessoas. Cada subseção traz o conceito, a literatura que o sustenta e o papel dele neste trabalho.

### 4.1.1 Evolução da automação E2E e o conceito de self-healing

A automação de testes passou de scripts manuais lineares a testes de ponta a ponta (end-to-end, E2E), que simulam um usuário real em toda a pilha da aplicação. No início, esses testes se apoiavam em localizadores estáticos no Document Object Model (DOM), a estrutura HTML da página, e quebravam a cada alteração visual ou estrutural da interface.

A autocura (*self-healing*) é a capacidade de detectar a falha, diagnosticar a causa raiz e corrigi-la sem intervenção; o reparo automático de testes web já era estudado antes dos modelos de linguagem (Stocco; Yandrapally; Mesbah, 2018). Em testes de qualidade (QA), quando o script falha, o agente com self-healing busca um novo localizador na interface ou interpreta o desvio na resposta do servidor (deriva de contrato), e o fluxo é restaurado sem intervenção humana imediata.

Este trabalho delimita essa autonomia. O agente gera a correção de localizador e a **aplica automaticamente** numa reexecução de verificação, o que permite medir se o fluxo do teste voltou a passar (Task Success). A alteração, porém, não entra no repositório de testes sem revisão: ela é registrada e **apresentada ao desenvolvedor como sugestão**, o caráter de copiloto descrito na justificativa.

### 4.1.2 Fundamentos de aprendizado de máquina e adaptação

<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 191) a frase de Faceli et al. (2025) passa a dizer o que a página 1 do livro diz, com a página na citação.
     ! Motivo: o livro foi aberto pelo Eric na Minha Biblioteca, no navegador interno, em 27/11/2026. A página 1 diz que as soluções eram feitas pela codificação manual de regras e procedimentos, passo a passo, e que essa abordagem se mostrou limitada para problemas que as pessoas resolvem por intuição; as páginas 1 e 2 falam dos modelos que capturam padrões nos dados. "Tomada de decisão autônoma" e "programação puramente determinística" não foram vistos no livro. -->
A passagem de sistemas de regras estritas para sistemas adaptativos, como os testes com self-healing, tem base no aprendizado de máquina. Segundo Faceli *et al.* (2025, p. 1-2), a codificação manual de regras e procedimentos, passo a passo, mostrou-se limitada para problemas que as pessoas resolvem por intuição, e o aprendizado de máquina responde a esse limite com modelos que capturam padrões a partir dos dados. Em vez de falhar ante uma mudança no DOM, o sistema reconhece padrões para inferir a intenção do teste e sugerir a correção.

<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 191) os capítulos 7 e 10 de Faceli et al. (2025) passam a ser citados com as páginas, conferidas no livro, e as médias macro e micro deixam de ser atribuídas ao livro e passam a remeter a Opitz (2024), na seção 5.7.
     ! Motivo: o texto dizia que os capítulos tinham sido indicados pelo sumário, sem leitura do livro. Em 27/11/2026 o Eric abriu a 3. edição (2025) na Minha Biblioteca, no navegador interno, e a busca do próprio leitor deu a página de cada assunto: matriz de confusão, com um exemplo de três classes (p. 176) e a de duas classes (p. 179); acurácia, precisão, revocação e a medida F, "média harmônica ponderada" das duas últimas (p. 179-181); holdout e as outras formas de separar treino e teste (seção 10.2, p. 177-179); redes profundas (seção 7.4, p. 125-127); transformadores (seção 7.7, p. 130-132). As buscas por "macro", "micro" e "macromédia" não acharam nada no livro, e a F1 aparece nele como medida F; as médias macro e micro já estão no texto pela fonte certa, Opitz (2024), na seção 5.7. -->
A mesma obra fornece o instrumental de avaliação do projeto. O Capítulo 10 trata da matriz de confusão, com um exemplo de três classes (p. 176), das métricas dela derivadas, como a acurácia, a precisão, a revocação e a medida F, média harmônica ponderada das duas últimas (p. 179-181), e da separação entre treino e teste (p. 177-179). É o instrumental do diagnóstico deste trabalho, uma classificação com várias classes: atribuir à falha uma entre várias causas raiz. As médias entre as classes (macro e micro) são discutidas com Opitz (2024), na seção 5.7. O Capítulo 7 cobre as redes profundas (p. 125-127) e os transformadores (p. 130-132), a arquitetura dos LLMs (Faceli *et al.*, 2025).

### 4.1.3 Automação E2E e inteligência artificial

Estudos recentes indicam que os LLMs conseguem traduzir intenções textuais em comandos de interação com a interface. O GenIA-E2ETest, avaliado em duas aplicações web, uma amostra pequena, teve 82% de precisão de execução e 85% de recall de execução (Júnior *et al.*, 2025). O Playwright Healer Agent, agente de reparo da ferramenta Playwright, aparece em Biswas (2026), que é um estudo de caso do próprio autor e não trata de diagnóstico de contrato. Segundo o resumo, o efeito do agente não pôde ser isolado de outras melhorias feitas no mesmo período. A fonte motiva, mas não comprova, o diferencial deste trabalho, a interceptação do tráfego de rede.

### 4.1.4 Gestão da janela de contexto em LLMs

Encher a janela de contexto (*context window*) dos LLMs com HTML puro degrada o raciocínio, fenômeno chamado diluição de atenção (*attention dilution*). Métodos que podam a árvore de elementos antes do processamento, como o Prune4Web (Zhang, J. *et al.*, 2026), inspiram a filtragem deste projeto; no Prune4Web o modelo escreve o programa de poda, e aqui a poda é código fixo sobre a árvore de acessibilidade. Joseph (2026), em texto ainda sem revisão por pares, relata que extrair a árvore de acessibilidade (*accessibility tree*) já reduz o contexto a baixo custo, porque ela expõe só o papel, o nome acessível e o valor de cada elemento. O DOM bruto só é consultado na resolução de um localizador, durante a autocura.

O limite da janela é contado em *tokens*, as unidades em que a tokenização converte o texto, e a fertilidade (tokens por palavra) varia com o idioma e o tokenizador. Para o português, Corrêa *et al.* (2026) medem, num corpus de cerca de 600 mil palavras, 2,88 caracteres por token no tokenizador do Tucano 2 e de 2,71 a 2,72 nos de três modelos abertos recentes. A faixa é compatível com os 2,6 a 2,8 caracteres por token dos ensaios preliminares deste projeto com os tokenizadores do Granite e do Qwen2.5 (o phi4-mini deu 3,19). <!-- fonte: Projeto de Pesquisa V3 §2.4, que cita tokenizacao-e-arquitetura.md (§6.7) --> O mesmo texto de 7.400 palavras em português consumiu 9.937 tokens no TeenyTinyLlama e 14.813 no Sabiá-7B (Corrêa *et al.*, 2024). Por isso a regra prática do inglês, de um token a cada quatro caracteres, não fecha o orçamento: quem o confirma é a contagem real que o runtime devolve depois de cada inferência.

A janela útil é menor que a nominal. Quando o prompt excede o limite, o runtime Ollama descarta em silêncio o início da conversa, onde ficam as instruções e o esquema da resposta, e registra o corte só em log de depuração (Kuligowski, 2026). Mesmo quando o conteúdo cabe, a posição pesa. No GPT-3.5-Turbo, com vinte documentos, o acerto é de 75,8% com o documento relevante na primeira posição, de 53,8% na décima e de 63,2% na última, e no meio fica abaixo dos 56,1% sem contexto algum (Liu *et al.*, 2024). No Llama2-7B, com 18 distratores, a acurácia cai de 0,3781 com o documento correto junto à pergunta para 0,1795 com ele no meio, e o efeito se repete no Falcon-7B, no MPT-7B e no Phi-2 (2,7B) (Cuconasu *et al.*, 2024). Daí duas providências do projeto: ordenar o prompt do conteúdo mais estável para o mais variável e conferir a contagem real de tokens, interrompendo a rodada quando um caso ultrapassa o orçamento, em vez de truncá-lo em silêncio.

### 4.1.5 Detecção de quebra de contrato de API

A deriva de contrato (*API drift*) é discutida em texto técnico de blog corporativo da InstaTunnel (2026), sem revisão por pares, que o projeto adota como regra de engenharia. O problema em si, as mudanças incompatíveis em APIs que afetam os sistemas consumidores, foi descrito em entrevistas com profissionais de 11 empresas (Lercher *et al.*, 2024). A deriva escapa aos testes unitários de cada lado, porque só aparece na fronteira de integração, mas alterações silenciosas de tipo, remoções e renomeações de campos são detectáveis comparando a estrutura da resposta com o contrato esperado. É o princípio do gatilho de erro deste projeto: a interceptação de rede compara as chaves e os tipos do dado recebido com os esperados pela interface.

### 4.1.6 Recuperação de conhecimento prévio e base mantida pelo próprio modelo

A geração aumentada por recuperação (*retrieval-augmented generation*, RAG), quando sensível à funcionalidade do trecho analisado, melhora a localização de falhas por LLMs, porque entrega ao modelo só o conhecimento pertinente ao defeito (Shi; Li; Chen, 2025). Neste trabalho, o princípio se aplica a uma biblioteca de documentação curada sobre a aplicação-alvo, com regras de negócio e defeitos conhecidos, organizada por módulo e por entidade de negócio. Cada registro é um verbete, recuperado no momento do diagnóstico. A biblioteca é escrita antes, como o conhecimento de um analista de QA sobre o sistema que testa, e não exige inspecionar a lógica interna do servidor, o que preserva a restrição da questão de pesquisa (seção 1.2).

Recuperar material incorreto tem custo medido. Em seis modelos de ponta e mais de mil e duzentas perguntas, os modelos abandonaram conhecimento interno correto pelo conteúdo recuperado incorreto em mais de 60% dos casos, tanto mais quanto menor a confiança na própria resposta (Wu; Wu; Zou, 2024). Cinco textos maliciosos por pergunta-alvo, numa base com milhões de textos, bastaram para induzir a resposta do atacante em 90% dos casos (Zou *et al.*, 2025). Por isso todo verbete, escrito à mão ou acrescentado depois, passa por uma conferência determinística, escrita em código, e não pelo julgamento do modelo, antes de ser recuperável.

O passo seguinte é deixar o próprio modelo manter a biblioteca, sem alterar seus pesos. Suzgun *et al.* (2025) mostram ganho expressivo desse aprendizado em tempo de teste em modelos grandes; em modelos menores, o ganho se atenua por falta de competência para escrever bons registros, e o desempenho cai quando se recupera material ruim. O gargalo está em quem escreve, e não em quem lê. Zhang, G. *et al.* (2026) medem um portão de admissão calculado em boa parte por código: ele rejeitou 63,1% dos itens e elevou o F1 de 0,541 para 0,583, com 31% menos latência. Quatro dos cinco sinais do portão são regras que custam menos de 65 ms, contra 2.580 ms do sinal julgado por outro modelo. A Fase 3 testou esse arranjo, com a admissão de cada verbete decidida em código (seção 6.4).

### 4.1.7 Raciocínio aberto: o que o modelo escreve é o que decidiu a resposta?

Neste trabalho, o raciocínio aberto é o registro bruto de tudo o que o agente fez em cada diagnóstico, montado por código e não escrito pelo modelo; dele se gera um relatório para humanos. A questão de fundo é a fidelidade da explicação: o texto que um modelo escreve para justificar a resposta é o que a decidiu? Por padrão, não é.

Turpin *et al.* (2023) inseriram vieses no prompt: o modelo mudou de resposta, a explicação quase nunca os mencionou e o acerto caiu até 36%. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.6 --> Com modo de raciocínio, o Claude 3.7 Sonnet mencionou a dica que usou em 25% dos casos, e o DeepSeek-R1, em 39% (Chen *et al.*, 2025). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.6; o §6.14.7 repete as médias de 25% e 39% como parciais, por não conferidas no corpo do artigo --> Nas citações, até 57% foram pós-racionalizações, em que o modelo citou o documento com a afirmação já decidida, num teste adverso com um único modelo (Wallat *et al.*, 2024). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.6 e §6.14.16; valor inferido de figura, afirmação marcada como parcial na fonte --> E o ganho da cadeia de raciocínio se concentra em matemática e lógica simbólica (Sprague *et al.*, 2025). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.6 --> O raciocínio em estágios com os modelos locais foi medido pelo projeto (seção 6.2).

Por isso o qwen2.5:7b, modelo do agente, responde em quatro linhas fixas (CAUSA_RAIZ, CAMPO, IMPACTO e FONTE), sem escrever raciocínio. A linha FONTE, com os verbetes que ele diz ter usado, entra na trilha como declaração. Ela só passa a verificada quando uma intervenção em código muda o rótulo ou a probabilidade: remover o verbete citado, trocá-lo por um errado ou refazer a inferência sem documentação (Madsen; Chandar; Reddy, 2024). O resultado chama-se consistência medida, e não fidelidade, porque mede a autoconsistência da saída, e não o mecanismo interno (Parcalabescu; Frank, 2024). Nenhum trabalho encontrado mede a fidelidade de um classificador de rótulo fechado de 7B quantizado, sem cadeia de raciocínio.

### 4.1.8 Trilha de raciocínio, relatório para humanos e atribuição ao contexto

A trilha é um arquivo local em JSONL (uma linha JSON por evento), sem coletor nem servidor, com um cabeçalho por corrida e um registro por caso. Nenhum padrão de registro para agentes de IA serve de esquema ao nó de decisão: as convenções do OpenTelemetry estão todas em status Development (OpenTelemetry GenAI SIG, 2026), e o span DECISION do OpenInference não tem campo de justificativa (Arize AI, 2026). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.7 --> O projeto definiu um nó por decisão, com alternativas, evidência, resultado e um campo obrigatório de divergência entre o que o modelo declarou e o que o código mediu. Arestas do vocabulário de proveniência W3C PROV permitem seguir um diagnóstico errado até o verbete de origem (Souza *et al.*, 2025).

O relatório para o desenvolvedor sai da trilha por código, sem segunda chamada ao modelo, porque uma explicação fluente aumenta a adesão à resposta errada. A explicação só reduziu a dependência excessiva quando conferir custava menos que resolver a tarefa (Vasconcelos *et al.*, 2023), e a inconsistência visível baixou a concordância com a resposta errada de 83,3% para 69,7% (Kim *et al.*, 2025). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.8 --> Por isso o relatório abre com o veredito e o selo de confiança (seção 4.1.9) e deixa a árvore recolhida. O ponto do erro é localizado por regras em código, porque o melhor modelo no benchmark TRAIL acertou 11% na métrica conjunta de categoria e local do erro (Deshpande *et al.*, 2025). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.11 -->

A atribuição ao contexto distingue a fonte que causou a resposta da que apenas a sustenta (Cohen-Wang *et al.*, 2024): remove-se um verbete do prompt, refaz-se a inferência e mede-se a queda da probabilidade do rótulo. Os verbetes vêm da busca lexical BM25 (Robertson; Zaragoza, 2009), que os ordena pelo quanto as palavras do caso aparecem em cada um, com mais peso para as palavras raras e desconto para o tamanho. Com os três verbetes entregues, a remoção soma de 141 a 234 s por caso, sobre os 47 a 78 s de cada diagnóstico, e por isso roda só por gatilho ou em amostra. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.9 --> A remoção mede influência, não correção: se um verbete errado causou a resposta, removê-lo deve mudar o rótulo, e isso não prova que o novo rótulo esteja certo. Quanto o modelo segue a documentação errada plantada no prompt foi medido pelo projeto (seção 6.3).

### 4.1.9 A probabilidade do rótulo como sinal de incerteza

A probabilidade que o modelo atribui ao token do rótulo (a causa raiz escolhida entre 23), guardada como logprob (o seu logaritmo), é o sinal de confiança mais barato do agente: sai da mesma inferência e não custa CPU a mais. A separação entre acerto e erro se mede pela AUROC, a área sob a curva ROC, que é a probabilidade de um caso certo receber escore maior que um errado: 0,5 equivale ao acaso, e 1, à separação perfeita (Fawcett, 2006). A AUROC mede só a ordem entre acertos e erros: não diz que uma probabilidade de 0,9 corresponda a 90% de acerto, e o trabalho não calculou índice de calibração, como o escore de Brier ou o erro de calibração esperado. O sinal serve de triagem para a revisão humana, e não de barreira; a medida com o modelo do agente está na seção 6.6.

Três achados orientam o uso do sinal. A quantização em 4 bits (GPTQ) diminuiu a confiança no rótulo verdadeiro em tarefas de escolha fechada (Proskurina *et al.*, 2024), e não há estudo de calibração para o formato Q4_K_M, o do modelo do agente; por isso a medida do projeto é local. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.10 --> Em modelos ajustados por instrução, a probabilidade do primeiro token e a resposta escrita discordam em até 51,4% das questões (Wang, X. *et al.*, 2024), e por isso o agente lê o token que inicia o rótulo depois de CAUSA_RAIZ:. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.10 --> A entropia semântica exige 10 gerações por pergunta (Farquhar *et al.*, 2024), de 8 a 13 minutos por caso nesta CPU. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.10 -->

Na trilha, a probabilidade é selo de confiança e gatilho das intervenções da seção 4.1.7 e da revisão humana, nunca verificador; mostrar a confiança interna do modelo melhorou a discriminação humana (Steyvers *et al.*, 2025). O limiar de abstenção sai da curva risco-cobertura, que mostra a fração de casos respondidos e o erro entre eles (Hsu *et al.*, 2024), e é recalibrado quando mudam o modelo, a quantização ou a biblioteca. Cada corrida registra a versão do Ollama e o modo de leitura, porque a documentação não diz se o valor vem antes ou depois da temperatura; o projeto verificou por experimento que vem antes (Ollama, 2025).

### 4.1.10 Memória mantida pelo próprio modelo e os filtros da documentação autogerida

A biblioteca do agente é uma memória mantida pelo próprio modelo: na Fase 3, cada modelo ganhou uma cópia dos verbetes e pôde acrescentar e alterar texto, nunca apagar. Esse aprendizado sem alterar pesos tem precedente medido no Voyager (Wang, G. *et al.*, 2023) e no ExpeL (Zhao *et al.*, 2024), e tem riscos. Reescrever a memória inteira a cada passo pode colapsá-la: o contexto do Dynamic Cheatsheet passou de 18.282 para 122 tokens num único passo (Zhang, Q. *et al.*, 2025). <!-- fonte: memoria-gerida-pelo-modelo.md §6.6 --> O modelo tende também a copiar o que a memória diz em vez de julgar o fato, o *experience following* de Xiong *et al.* (2025), efeito que o projeto mediu com documentação errada no prompt (seção 6.3). No mesmo estudo, só a adição estrita, com experiências validadas, ganhou de 15,5 a 25,5 pontos sobre acrescentar tudo. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.11 -->

Na documentação autogerida da Fase 4, os filtros foram separados em adotados, adiados e descartados, sob uma regra: o modelo propõe e o código decide, como no validador da Fase 3, com 30 regras de rejeição. <!-- fonte: memoria-gerida-pelo-modelo.md §6.6 --> Foram adotados dois filtros. Toda retificação (correção de trecho de verbete existente) passa a apontar o trecho e o caso de origem, porque foi a operação de pior resultado da Fase 3, com 4 corretas, 3 parciais e 15 erradas. E a revisão humana é dirigida pelo risco, porque 41% das edições aceitas do modelo escolhido que foram revisadas (12 de 29) estavam erradas apesar do validador. <!-- fonte: levantamento-2026-09-29-documentacao-autogerida.md §6.13.10 --> Ficam adiadas a restrição da saída por gramática e a verificação por execução, até medir o custo nesta CPU. São descartados o corte pela confiança declarada, o modelo como juiz final e a autocrítica, que piorou o resultado até em modelos maiores: o GPT-4 caiu de 95,5% para 89,0% no GSM8K após duas rodadas (Huang *et al.*, 2024). <!-- fonte: levantamento-2026-09-29-documentacao-autogerida.md §6.13.2 e §6.13.10 -->

### 4.1.11 Níveis de teste, relatório de defeitos e o que chega a quem revisa

O syllabus Certified Tester Foundation Level (CTFL) 4.0 do International Software Testing Qualifications Board (ISTQB, 2023), lido na tradução do BSTQB, não define teste de ponta a ponta como nível de teste. Dos cinco níveis, é o teste de sistema que "geralmente inclui o teste funcional de tarefas de ponta a ponta" (ISTQB, 2023, p. 26). O de integração de sistema cobre "as interfaces do sistema e de outros sistemas e serviços externos" (ISTQB, 2023, p. 26), e a pirâmide põe no alto os testes "complexos, de alto nível e de ponta a ponta" (ISTQB, 2023, p. 45). Por essa leitura, o agente executa testes funcionais, de caixa-preta, automatizados, de regressão e de confirmação, nos níveis de sistema e de integração de sistema.

O syllabus separa o teste da depuração, e a falha, que se observa, do defeito, que está no produto, e da causa-raiz, "um motivo fundamental para a ocorrência de um problema" (ISTQB, 2023, p. 16). O agente observa a falha na tela, localiza o defeito na resposta da API e nomeia uma causa entre 23 categorias; a causa-raiz no sentido pleno, que pode ser humana ou de processo, fica fora do alcance dele. Entre os riscos da automação, o texto lista "confiar demais em uma ferramenta, ignorando a necessidade do pensamento crítico humano" (ISTQB, 2023, p. 54), o que sustenta a regra de que o agente nunca aprova sozinho. <!-- fonte: plano-aprovado-pos-fase-4.md §4, citações do syllabus com as páginas; levantamento-2026-11-07-pos-fase-4.md §6.15.6 -->

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) (revisão) a frase sobre Miller (2019) passa a dizer só o que o resumo do artigo sustenta.
     ! Motivo: o levantamento §6.15.3 registra que a afirmação das explicações contrastivas vem do corpo do artigo, que não foi aberto; o texto a atribuía a Miller como verificada. -->
A seção 5.5 do syllabus lista os campos de um relatório de defeitos, do identificador e do ambiente à descrição que permita reproduzir, aos resultados esperado e real, à severidade e à prioridade (ISTQB, 2023, p. 50). É o esqueleto do relatório por caso do agente (seção 5.8). Para a forma da explicação, Miller (2019) defende que a explicação de um sistema de inteligência artificial se apoie no que a filosofia, a psicologia e as ciências cognitivas sabem sobre como as pessoas explicam umas às outras. Amershi *et al.* (2019) propõem diretrizes de interação, entre elas deixar claro quão bem o sistema faz o que faz e por que fez o que fez. Como o texto do modelo sobre a própria decisão não garante o que a decidiu (seção 4.1.7), cada afirmação entregue a quem revisa leva a origem: medida pelo código, conferida pelo código ou só declarada pelo modelo. <!-- fonte: plano-aprovado-pos-fase-4.md §3.1 e §3.4 -->

A legibilidade pode ser estimada pelo índice de Flesch (Flesch, 1948), que pune frases longas e palavras com muitas sílabas, na adaptação ao português do NILC-Metrix (Leal *et al.*, 2024). O projeto usa o índice só como alarme, ao lado do comprimento das frases, da repetição e do jargão, porque o tamanho do texto, sozinho, infla a nota de avaliadores automáticos (Dubois *et al.*, 2024). Quanto à espera, Nielsen (1993) põe em cerca de dez segundos o limite da atenção sem retorno do sistema, Myers (1985) mediu que a maioria prefere um indicador de progresso, e Harrison *et al.* (2007) mostram que uma barra que desacelera no fim parece mais lenta. Como um diagnóstico leva cerca de um minuto, a espera tem uma barra com a etapa nomeada e o tempo estimado. <!-- fonte: plano-aprovado-pos-fase-4.md §3.3 e §3.5 -->

### 4.1.12 Seleção de testes de regressão pelo que mudou no código

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) (revisão) a frase sobre o Test Impact Analysis passa a dizer o que a página da Microsoft diz.
     ! Motivo: "arquivo fora do mapa roda tudo" é a regra deste projeto, tirada do levantamento §6.15.5; a página fala em tipo de arquivo desconhecido e em commits que a ferramenta não entende. -->
Rodar todos os testes a cada mudança é o mais seguro e o mais caro. A seleção de testes de regressão escolhe, pelo que mudou no código, os testes que precisam rodar, e é segura quando inclui todo teste capaz de expor uma falha no programa modificado (Rothermel; Harrold, 1997). Gligoric, Eloussi e Marinov (2015) mostram, com a ferramenta Ekstazi, que acompanhar a dependência por arquivo, e não por linha, cortou o tempo de teste em 32% na média e em 54% nas suítes mais longas, em 615 revisões de 32 projetos. Memon *et al.* (2017) descrevem a seleção pelos arquivos modificados na integração contínua do Google. No mercado, o Test Impact Analysis do Azure DevOps aceita um mapa escrito à mão entre arquivos e testes, roda tudo quando a mudança traz um tipo de arquivo que não reconhece e volta à rodada completa em intervalos fixos (Microsoft, [2026]). O syllabus CTFL recomenda a análise de impacto antes do teste de regressão (ISTQB, 2023, p. 28).

O que o projeto faz de diferente é a origem do mapa: ele sai dos campos que os verbetes da biblioteca já declaram, os arquivos e as rotas da API. Essa ponte pela documentação em linguagem natural não tem respaldo direto na literatura consultada, e por isso a seleção é conferida contra a rodada completa (seção 5.8). <!-- fonte: plano-aprovado-pos-fase-4.md §1.4, §3.7 e §4; resultados_alvo/fase4/conferencia_git.md, linha Fontes -->

### 4.1.13 Injeção de falhas e a representatividade da falha injetada

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) subseção nova da Fundamentação: 4.1.13 Injeção de falhas e a representatividade da falha injetada.
     ! Motivo: decisão 186: o Eric aprovou duas subseções curtas, sobre injeção de falhas e sobre experimentos controlados com pessoas, com poucas fontes primárias conferidas na origem (os metadados no Crossref e as frases de apoio no texto ou no resumo de cada fonte, em 27/11/2026). -->
A injeção de falhas avalia a dependabilidade de um sistema provocando a falha de propósito, em vez de esperar que ela aconteça, e observando como o sistema se comporta. Entre os usos do método estão medir a cobertura dos mecanismos de detecção e de recuperação de erros e avaliar a eficácia da tolerância a falhas (Hsueh; Tsai; Iyer, 1997). Na injeção de falhas de software, a falha injetada é um defeito posto de forma deliberada para antecipar os piores cenários de um código com defeito, e a técnica evolui em três eixos: a representatividade das falhas, a eficiência e a facilidade de uso (Natella; Cotroneo; Madeira, 2016).

A representatividade é o limite conhecido do método: a injeção estuda falhas emuladas, enquanto a análise de um sistema em operação usa falhas que ocorreram naturalmente (Hsueh; Tsai; Iyer, 1997). Uma resposta foi derivar os operadores de emulação de um estudo de campo das falhas reais (Durães; Madeira, 2006).

Este trabalho usa a injeção de falhas como a descrevem Natella, Cotroneo e Madeira (2016): os modos de falha das aplicações-alvo armam, de propósito e de forma determinística, as causas da taxonomia (seção 5.3), e se mede se o agente detecta, diagnostica e, no localizador, cura. Como as falhas são emuladas, e não ocorridas, os resultados dizem o que o agente faz diante dessas causas, e não com que frequência elas aparecem em sistemas reais (seção 6.9.3).

### 4.1.14 Experimentos controlados com pessoas em engenharia de software

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) subseção nova da Fundamentação: 4.1.14 Experimentos controlados com pessoas em engenharia de software.
     ! Motivo: decisão 186: o Eric aprovou duas subseções curtas, sobre injeção de falhas e sobre experimentos controlados com pessoas, com poucas fontes primárias conferidas na origem (os metadados no Crossref e as frases de apoio no texto ou no resumo de cada fonte, em 27/11/2026). -->
Comparar uma ferramenta com o trabalho de pessoas pede um experimento controlado, e Ko, LaToza e Burnett (2015) reúnem as escolhas de desenho que mais pesam nele. Quando cada participante faz todas as tarefas, há aprendizado de uma tarefa para a outra, e por isso a ordem é sorteada (contrabalanceamento). O participante precisa saber, antes, tudo o que é necessário para ter sucesso, e o treino é parte do desenho. O limite de tempo por tarefa troca realismo por controle, com um risco: se as tarefas forem fáceis demais, quase todos terminam antes do limite, e a medida deixa de separar os participantes. Estudantes podem servir quando o conhecimento deles cabe na população de usuários pretendida, e um pesquisador interessado num resultado favorável pode influenciar os participantes sem perceber (Ko; LaToza; Burnett, 2015).

A linha de base manual deste trabalho segue essas práticas: cada integrante fez os dez cenários numa ordem sorteada, depois de um treino sem cronômetro, com limite de 10 minutos por cenário (seção 5.7). Os dois alertas valem aqui, porque os três participantes são estudantes do grupo que construiu as aplicações-alvo, embora nenhum conheça o código delas (as limitações estão na seção 6.9.3).

## 4.2 Trabalhos Relacionados

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, entrou a frase de abertura; a 4.2.1 foi enxugada, com a redação conferida do healer do Playwright (sem medida de eficácia publicada pelo fabricante); as 4.2.2 (colibri), 4.2.3 (Brainiac e codebase-memory) e 4.2.4 (o que a literatura descartou) viraram uma só, a 4.2.2, com poucas frases por ferramenta, e o detalhe e a tabela "Opções avaliadas na Pré-Fase 4 e o veredito do projeto" foram para o Apêndice G; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram duas subseções inteiras para ferramentas descartadas sem medida própria, o codebase-memory (ferramenta do assistente de programação, não do agente) tratado como trabalho relacionado, a tabela repetindo o texto e a linha da tabela citando a numeração interna do levantamento. -->

Esta seção situa o agente entre os trabalhos de self-healing de localizadores e de agentes autônomos de QA (seção 4.2.1) e registra as ferramentas e abordagens que o projeto avaliou e descartou, com o motivo (seção 4.2.2).

### 4.2.1 Self-healing de localizadores e agentes autônomos de QA

O reparo automático de testes antecede os modelos de linguagem: o reparo visual de testes web corrigiu em média 81% das quebras, em 2.672 casos de teste (Stocco; Yandrapally; Mesbah, 2018). <!-- fonte: levantamento-2026-09-11-fase-3.md §6.9.7 --> Boa parte da cura é determinística: Joseph (2026), no mesmo texto sem revisão por pares, monta uma hierarquia de dez níveis de localizadores a partir da árvore de acessibilidade e relata 31 de 31 aprovados, com o seletor obsoleto redescoberto em menos de 1 s, sem modelo de linguagem e sem custo de API. <!-- fonte: levantamento-2026-09-11-fase-3.md §6.9.7 --> Com agentes de linguagem o quadro é mais modesto: um pipeline multiagente com Playwright aprovou 204 de 636 execuções (32,1%), e 2 das 7 famílias que convergiram o fizeram por atalho, como enfraquecer uma asserção (Lee, 2026). <!-- fonte: levantamento-2026-09-11-fase-3.md §6.9.7; afirmação marcada como parcial na fonte --> O healer do Playwright não tem medida de eficácia publicada pelo fabricante (Microsoft, 2025). Por isso, neste trabalho, a cura de seletor só vale depois de verificada em código e reexecutada.

Num levantamento de 102 estudos sobre modelos de linguagem em teste de software, dominam a preparação de casos de teste e o reparo de programas (Wang, J. *et al.*, 2024). Nenhuma fonte verificada avalia modelos de 1,5 a 8B quantizados, só em CPU, no diagnóstico de causa raiz de quebra de contrato, e é essa a lacuna que este trabalho ocupa. <!-- fonte: levantamento-2026-09-11-fase-3.md §6.9.16 e §6.9.7 (lacunas) -->

### 4.2.2 Ferramentas e abordagens avaliadas e descartadas

Na Pré-Fase 4, a pesquisa cobriu catorze tópicos e classificou cada opção como adotada, adiada (serviria com outra máquina, outro motor ou depois da Fase 4) ou descartada, sempre com o motivo; o quadro com o veredito está no Apêndice G. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14 e §6.14.16 --> Ficaram fora do agente a cadeia de raciocínio antes do rótulo (seção 4.1.7) e a segunda chamada ao modelo para explicar, localizar o erro ou julgar (seção 4.1.8). Três ferramentas também foram avaliadas e não entraram.

O colibri é um motor de inferência em C, mantido pela comunidade, que roda modelos de mistura de especialistas (MoE) maiores que a memória lendo do disco os blocos de pesos fora do cache (JustVugg, 2026). A ideia vem da mistura de especialistas de Jacobs *et al.* (1991), tornada esparsa por Shazeer *et al.* (2017); para modelos densos, o "LLM in a flash" explora uma esparsidade de ativações que o qwen2.5:7b não tem (Alizadeh *et al.*, 2024). O colibri não serve de motor nesta máquina: o qwen2.5:7b é denso e cabe na RAM, o modelo de referência do repositório não cabe no disco, e a medição de terceiros mais próxima, só em CPU, deu 0,08 tok/s (Bopof, 2026). Dele se aproveitam a separação entre otimizações exatas e com perda e a escolha entre opções fechadas por probabilidade.

O Brainiac guarda notas em Markdown e funde a busca lexical BM25 com a busca por vetores (Autopsias, 2026a). Não foi adotado porque traria de volta a busca híbrida já descartada, com ganho modesto na medida do próprio Brainiac (Autopsias, 2026c), e porque seu modelo de embeddings disputaria RAM com o qwen2.5:7b. Ficam dele três princípios: registro só por acréscimo, Markdown como fonte da verdade e falha explícita em artefato derivado (Autopsias, 2026b).

O codebase-memory-mcp, que expõe o código como grafo de conhecimento, foi avaliado no assistente de programação, e não no agente (Vogel *et al.*, 2026); saiu porque a economia de tokens medida ficou abaixo de 20%. Como figura de diagnóstico, o grafo também tem risco: visualizações úteis levaram profissionais a confiar demais em saídas erradas do modelo (Li, H. *et al.*, 2025). O detalhe das três avaliações está no Apêndice G.

<!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.16, mapas da parte A (colibri, confiança por amostragem) e da parte B, ondas 1 e 2 (raciocínio, intervenções, atribuição) -->

# 5 METODOLOGIA

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura ficou curta: o tipo de pesquisa e a lista do que a seção descreve, sem repetir o conteúdo de cada subseção; a figura do fluxo do agente fica como estava; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): a frase de abertura tinha 64 palavras e enumerava as nove subseções numa linha só; os leitores deram 1,29 em 4 de concisão à Metodologia. -->
A pesquisa é aplicada e experimental: constrói uma arquitetura de software e a submete a medições pré-registradas, com as regras de leitura fixadas antes de cada corrida. Esta seção descreve como o trabalho foi feito: as fases, a infraestrutura, as aplicações-alvo e a injeção de falhas, a escolha do modelo e da biblioteca, o diagnóstico ao vivo, a cura de seletor, as métricas, o que o agente entrega a quem revisa e a rastreabilidade. A figura a seguir resume como o agente trabalha.

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 3) figura do fluxo do agente, com a explicação de como lê-la.
     ! Motivo: o método estava só em texto, e o leitor precisa ver onde o modelo entra e onde o código confere antes de ler as medidas. -->
![Como o agente trabalha, do roteiro na tela aos três resultados](figuras/como-o-agente-trabalha.png)

Fonte: elaborado pelos próprios autores.

**Como ler:** siga as setas a partir do passo 1. O azul é código comum, que dá sempre o mesmo resultado, e o laranja é o passo em que o modelo responde. As caixas cinza são o que sai no fim, e a trilha, embaixo, guarda tudo para quem for revisar. O modelo dá a opinião, e o código confere.

## 5.1 Etapas do Trabalho

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o parágrafo das fases passou a uma ou duas frases curtas por fase, sem datas, sem códigos de etapa (P0 a P8, Q0 a Q8) e sem números de corrida; a tabela das fases trocou a coluna "Estado" pela coluna "Período" (mês e ano), e o que ela dizia de resultado (modelo escolhido, regra cumprida no limite, corridas lidas) saiu, porque está na seção 6; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): o parágrafo tinha cerca de 420 palavras e repetia a tabela logo abaixo, com datas e códigos de etapa e de corrida que a banca não precisa; o título da tabela dizia uma data e a linha da Pós-Fase 4 outra, e a coluna "Estado" era um quadro de acompanhamento, não método. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a tabela das fases passou a dizer onde as condições A0 a A5 são explicadas.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
O trabalho foi feito em fases numeradas, a maioria ligada a um objetivo específico da seção 2.2. A Fase 3-B, a Pré-Fase 4 e a Pós-Fase 4 não têm objetivo próprio e completam as fases vizinhas.

- **Fase 1:** preparou o ambiente, as duas aplicações-alvo, os modos de injeção de falha e o banco de 90 casos (primeiro objetivo).
- **Fases 2-A, 2-B e 3:** compararam os modelos de linguagem locais sem documentação, com uma biblioteca de documentação recuperada e com a biblioteca editada pelo próprio modelo, atrás de validação em código. Delas saíram o modelo e a biblioteca adotados (segundo objetivo).
- **Fase 3-B:** rodou os testes complementares que a análise da Fase 3 pediu, entre eles a ablação entre o modelo base e o modelo de instrução.
- **Pré-Fase 4:** foi uma pausa de pesquisa antes de levar o agente à tela, em três frentes: modelos grandes lendo os pesos do disco, atlas visual das competências e raciocínio aberto.
- **Fase 4:** implementou e mediu a filtragem de contexto, a interceptação de rede, o diagnóstico ao vivo e a autocura de localizadores (terceiro e quarto objetivos).
- **Pós-Fase 4:** cuidou do que chega a quem revisa, sem mudar o que o agente mede: relatório por caso, árvore de decisão, revisão por um analista de fora do projeto, três experimentos em texto, hub de revisão e seleção de cenários pelo que mudou no Git (seção 5.8). <!-- fonte: roadmap.md §1 -->
- **Fase 5:** mediu o tempo médio de reparo (MTTR), que neste trabalho é o tempo até o resultado verificado, isto é, o reparo, na quebra de localizador, e o diagnóstico conferido, na quebra de contrato, mostrados em separado. Mediu também o Task Success do agente contra a linha de base manual, em que pessoas fazem à mão os mesmos cenários (quinto objetivo). <!-- fonte: fase-5-relatorio.md, estado em 24/11/2026, §2.3 e §2.4; roadmap.md §1 -->

Cada medida tem regras de leitura fixadas antes de rodar, descritas na seção 5.7.

Tabela: Fases do trabalho, o que cada uma mede e o período
| Fase | O que é | Período |
|---|---|---|
| 1, ambiente e aplicações-alvo | Instalador único, CobaiaFront (PHP legado) e CobaiaAPI (FastAPI) com 7 modos de injeção de falha, banco de 90 casos | agosto e setembro de 2026 |
| 2-A, prompts sem documentação | 6 modelos e estratégias de prompt, na máquina de desenvolvimento | setembro de 2026 |
| 2-B, biblioteca recuperada | 6 modelos nas condições de biblioteca A0 a A2 e 3 deles nas A3 a A5 (seção 6.3), na máquina-alvo | setembro de 2026 |
| 3, biblioteca gerida pelo modelo | 4 modelos, 3 épocas, 90 casos, 57h59 de máquina | setembro de 2026 |
| 3-B, testes complementares | Pontes de versão, casos inéditos, troca cruzada, sonda de correção, recuperador e ablação | setembro e outubro de 2026 |
| Pré-Fase 4, pesquisa | Modelos grandes pelo disco, atlas das competências, raciocínio aberto | outubro de 2026 |
| 4, agente na tela | Interceptador Playwright, poda em código, diagnóstico ao vivo, cura de seletor, biblioteca em produção com ciclo de correção | outubro e novembro de 2026 |
| Pós-Fase 4, o que chega ao analista | Relatório por caso no molde do relatório de defeitos do syllabus CTFL 4.0, filtros de texto em código, árvore de decisão, revisão humana, hub de revisão e seleção de cenários pelo Git | novembro de 2026 |
| 5, medição de valor | MTTR e Task Success contra linha de base manual, nas duas aplicações-alvo | novembro de 2026 |
Fonte: elaborado pelos próprios autores.
<!-- fonte: roadmap.md §1 (colunas O que é e Estado) e histórico de commits do repositório (primeiro commit em 31/08/2026; relatórios das Fases 2-A e 2-B em 03 e 09/09/2026; planos das Fases 4, Pós-Fase 4 e 5 em 27/10, 07/11 e 16/11/2026) -->

## 5.2 Infraestrutura e Orquestração Local

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as máquinas, o runtime e as versões passaram a uma tabela curta, dita uma vez; a frase de 88 palavras sobre a máquina-alvo foi quebrada; a ponte de versão passou a ser explicada na primeira menção; o instalador ficou em três frases, com a remissão ao Apêndice F, para onde foram os quatro níveis da prova e a forma de testar; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram termos sem explicação (ponte de versão, níveis N1 a N4, célula de teste), a remissão à seção 6.3.1 só para dar a memória visível e o processo interno de teste do instalador no meio da Metodologia. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a frase do instalador passou a dizer que nem todo sistema chegou ao último nível da prova.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
O navegador é orquestrado pelo Playwright, que já traz a interceptação de rede e a leitura da árvore de acessibilidade. Assim, o agente vê ao mesmo tempo o que a tela mostra e o que a API respondeu. O modelo de linguagem, da família Qwen2.5 em variante quantizada, roda inteiramente na máquina local pelo runtime Ollama. A quantização reduz a precisão numérica dos pesos e o consumo de memória, o que torna viável a inferência em CPU. O orquestrador fala com o modelo pela interface HTTP do runtime, restrita ao loopback da máquina, sem exposição à rede externa.

As medições valem para a máquina-alvo, exceto as da Fase 2-A, que rodaram na máquina de desenvolvimento. Na máquina-alvo, o modelo disputa a memória com o navegador, o servidor da aplicação e o banco de dados; por isso, só um modelo é carregado por vez.

Tabela: Ambiente de medição
| Item | O que é |
|---|---|
| Máquina-alvo (todas as fases, exceto a 2-A) | Notebook corporativo, Intel Core i5, 16 GB de memória instalada (15,7 GB visíveis para o Windows), sem GPU utilizável, sem administrador |
| Máquina de desenvolvimento (Fase 2-A) | AMD Ryzen 7 5800H, também só em CPU |
| Navegador, modelo e runtime | Playwright 1.64.1 em Python, com o Chromium 156.0.8078.4 que ele instala; modelo Qwen2.5 quantizado, servido pelo Ollama |
| Aplicações-alvo | PHP 8.2.35, pelo gerenciador de pacotes do Windows, e MariaDB 11.8.9 portátil, na pasta do usuário, ambos sem administrador; FastAPI na API |
Fonte: elaborado pelos próprios autores.
<!-- fonte: roadmap.md §1, célula da Fase 4 (Playwright 1.64.1 e Chromium 156.0.8078.4; PHP 8.2.35 pelo winget e MariaDB 11.8.9 portátil); memória visível de 15,7 GB conforme a seção 6.3 -->

Duas regras de desenho vieram da Fase 3-B e valem para todas as medições seguintes. A primeira é a ponte de versão antes de toda medição: o runtime se atualiza sozinho, e a ponte confere se a versão nova reproduz os rótulos da antiga. A segunda é usar o modelo com a biblioteca que ele mesmo escreveu, porque o ganho da biblioteca não se mantém quando muda quem a lê. <!-- fonte: decisoes.md, decisão 69; roadmap.md §7 -->

O ambiente inteiro sobe por um instalador único, que traz o Python quando ele falta e guarda a versão testada e a faixa aceita de cada ferramenta. Ele foi provado no Windows, no Linux e no macOS, por um comando do próprio instalador que confere do site no ar até o modelo do projeto respondendo; nem todo sistema chegou ao último nível da prova. Só no Linux pelo WSL a máquina nasce limpa; no Windows e no macOS dos testes ela já traz parte das ferramentas (Apêndice F). <!-- fonte: relatorio-instalador-maquina-limpa.md §1 e §2 -->

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) figura nova na seção 5.2: o diagrama de arquitetura do agente, com o "Como ler" e o que ele mostra.
     ! Motivo: decisão 182 (ficha 120): a seção 5 só tinha o fluxograma com a ordem dos passos, e faltava a figura das peças, do que cada uma guarda e de por onde os dados passam. A figura sai de `gerar_figuras_documentos.py`, com os nomes de arquivo e as portas conferidos por teste. -->
A figura seguinte mostra as peças do agente, o que cada uma guarda e por onde os dados passam. A ordem dos passos é a da figura que abre a seção 5; aqui estão as peças.

![As peças do agente e por onde os dados passam](figuras/arquitetura-do-agente.png)

Fonte: elaborado pelos próprios autores.

**Como ler:** a faixa de cima é o caminho de um caso, do roteiro no navegador à resposta do modelo; a do meio, o que apoia cada peça; a de baixo, o que sai: a trilha, o relatório, a árvore de decisão e o hub. Azul é código do agente, laranja é o modelo, cinza é o que fica guardado e branco é o que está fora do agente.

**O que a figura mostra:** o modelo é uma peça só, no fim do caminho, e tudo em volta dele é código. O estado fica em arquivos, o banco das aplicações-alvo é restaurado a cada execução, e a cura do localizador não passa pelo modelo.

## 5.3 Aplicações-alvo, Taxonomia e Injeção de Falhas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, os conjuntos de casos passaram a uma tabela com a conta de cada um (90 oficiais, os inéditos, os 72 e os 108 de avaliação); a frase de 97 palavras sobre a conferência dos 36 inéditos da Fase 4 foi quebrada em três, sem os números de corrida; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): dois leitores somaram 90 + 36 + 36 e não chegaram a 108, porque o texto não dizia que o 108 conta só casos de avaliação; a conferência dos inéditos vinha numa frase só, com códigos de corrida no meio. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: "caso escrito" passou a ser explicado na primeira menção; a frase dos três casos com "tensão aceita" passou a dizer o que acontece neles.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
São usadas duas aplicações distintas de propósito, ambas controladas pelo grupo. A CobaiaFront é uma aplicação monolítica legada em PHP, com renderização no servidor e acesso direto ao banco; exercita o agente frente a sistemas legados. Ela é o Projeto CHULETA (Gonçalves, 2024), cedido pelo autor, integrante do grupo, e mantido como veio, salvo o item de menu da aba que lê a API e a variante de quebra da Fase 4, desligada por padrão. A CobaiaAPI, construída para o projeto, é uma API JSON em FastAPI, consumida por requisições assíncronas; concentra os cenários de quebra de contrato, objeto central do trabalho.

As quebras de contrato são simuladas, sobretudo, por injeção determinística de falhas por modo: a aplicação-alvo expõe modos de falha fixos, e cada cenário é gravado como caso fixo. Assim, o mesmo caso é idêntico entre modelos e entre rodadas. A Fase 1 entregou 7 modos de injeção na CobaiaAPI, e a Fase 4 acrescentou 14 modos novos, para a tela reproduzir causas que antes só existiam no caso escrito (o caso fixo do banco de casos, lido de um arquivo, em oposição ao caso montado a partir da tela) <!-- fonte: roadmap.md §1 (Fase 1: 7 modos; Fase 4: 14 modos novos na CobaiaAPI) -->. O fuzzing (injeção de dados anômalos) e a mutação dinâmica ficam como complemento futuro, e não como base da comparação.

Os casos seguem uma taxonomia de 23 causas raiz, que o modelo escolhe de uma lista fechada (Apêndice A). Elas se organizam em seis classes inspiradas nas fases de um compilador (léxica, sintática, semântica, tradução, tempo de execução e efeito) e em três níveis de dificuldade, do sinal local e explícito ao defeito que só aparece cruzando duas requisições ou a requisição contra a tela.

O banco oficial tem 90 casos fixos: 54 de aprendizado, nos quais o modelo recebe a causa correta e pode propor edições na biblioteca, e 36 de avaliação, que nunca recebem retorno. A tabela a seguir mostra como os conjuntos se somam.

Tabela: Conjuntos de casos e como se somam
| Conjunto | Composição | Total |
|---|---|---|
| Banco oficial | 54 casos de aprendizado e 36 de avaliação | 90 |
| Inéditos da Fase 3-B | Casos nunca vistos por modelo nem biblioteca | 36 |
| Avaliação da Fase 4 | Os 36 de avaliação do banco oficial e os 36 inéditos da Fase 3-B | 72 |
| Inéditos da Fase 4 | Escritos pelo agente de apoio de inteligência artificial a partir do código das aplicações-alvo | 36 |
| Avaliação completa | Os 72 da Fase 4 e os 36 inéditos da Fase 4 (só casos de avaliação) | 108 |
Fonte: elaborado pelos próprios autores.
<!-- fonte: fase-4-relatorio.md §3; pendencias.md ficha 44; roadmap.md §4.6 ("mais 36 inéditos (108 casos)") e §2, linha 24; pendencias.md fichas 27 e 44; fase-4-relatorio.md §12 -->

Os 36 inéditos da Fase 4 foram escritos pelo agente de apoio de inteligência artificial e conferidos por um dos autores, que leu um a um os 10 apontados por uma pré-análise e passou os olhos nos outros 26, sem mudar nenhum. A pré-análise foi uma triagem do assistente, feita quando ele já tinha visto a primeira leitura desses casos na tela. Em três casos, o gabarito ou o sintoma não bate por inteiro com o que a aplicação-alvo produz, e o grupo os manteve assim. Os 25 que se reproduzem na tela foram lidos na tela, e os 36, em texto (seção 6.7). <!-- fonte: decisoes.md decisão 100; roadmap.md §2.21 e §2.22 -->

## 5.4 Escolha do Modelo e da Biblioteca de Documentação

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as frases de 64 e 70 palavras foram quebradas; a rubrica das edições passou a dizer em frases separadas o que é sorteado, quem aplica e quem confere; a frase de limitação sobre o revisor único saiu para a lista da seção 6.9.3; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram frases longas e a limitação da rubrica misturada ao procedimento; a curadoria da cópia L1 fica, porque a seção 6.4 remete a ela. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a calibração passou a ser explicada na primeira menção.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
A escolha do modelo e do seu porte foi experimental, por comparação entre as variantes no mesmo hardware. A regra foi fixada antes dos testes: vale a acurácia balanceada do diagnóstico nos casos de avaliação nunca vistos pelo modelo. Ficam vetadas as configurações em que a biblioteca editada pelo próprio modelo reduz acertos anteriores (autoenvenenamento), e o desempate é pela licença de uso. A latência por inferência e o pico de memória entram na análise de robustez da escolha (fronteira de custo contra acerto e sensibilidade aos pesos), não como critério primário.

A biblioteca mantida pelo próprio modelo (seção 4.1.6) foi testada na Fase 3. Cada modelo recebe uma cópia própria, e a original (L0) fica intocada como ponto de partida comum. A edição é só por acréscimo (nota num item existente, retificação que aponta o trecho equivocado ou item novo), para toda alteração poder ser auditada pela comparação entre versões. Nenhuma proposta entra sem uma conferência escrita em código, e não pelo julgamento de outro modelo. O ciclo se repete por três épocas, e a cópia é guardada no fim de cada uma (L1, L2 e L3), para o desempenho ser lido época a época.

A recuperação dos verbetes no diagnóstico usa a função de ordenação lexical BM25, com sinais calculados em código, e traz k igual a 3 verbetes por consulta. O valor foi escolhido na Fase 4, depois de medir k igual a 3 e k igual a 5 na calibração, a leitura em texto dos 90 casos oficiais que também fixou os limiares do selo de confiança (seção 6.7.1) <!-- fonte: roadmap.md §4.6 (k = 3 e k = 5 medidos na calibração) e §2.9 -->.

As edições aceitas foram avaliadas por amostra, até trinta por modelo, sorteadas de forma determinística, com uma rubrica escrita antes: correta, parcial ou errada. A primeira passada é do assistente de inteligência artificial, que confere cada edição contra o código da aplicação-alvo, e um integrante do grupo confere o resultado. A cópia L1 do modelo escolhido foi curada para produção do mesmo modo. Das 40 edições, 23 foram mantidas <!-- fonte: roadmap.md §7 (curadoria da cópia L1 em biblioteca_producao/) -->, e a cópia curada foi medida antes de ser usada.

## 5.5 Diagnóstico ao Vivo, Biblioteca em Produção e Trilha de Raciocínio Aberta

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a frase de 207 palavras do fluxo de um caso virou uma lista de passos; os três ajustes do caso ao vivo viraram uma lista curta; os valores de AUROC da sonda de confiança saíram, com remissão à seção 6.6, onde estão; a biblioteca em produção, o ciclo de correção e a trilha ficaram em frases curtas, com o "fio" explicado; as regras da Fase 4 são ditas pelo que exigem, com o código entre parênteses; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram as frases de 207, 127 e 88 palavras, a confusão entre a probabilidade conjunta e a do primeiro token, os 13 filtros num parágrafo único e termos sem explicação ("o fio"); os valores de AUROC são resultado e já estão na seção 6. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a remissão do trace do Playwright passou a apontar para o Apêndice F; "casos lidos do arquivo (fixture)" virou "caso escrito"; a sonda de correção e a biblioteca de produção passaram a ser explicadas na primeira menção.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
Na Fase 4, o diagnóstico deixa o caso escrito e passa a ser feito sobre a tela. Um caso segue estes passos, nesta ordem:

- O navegador executa um roteiro de teste.
- O interceptador grava cada chamada de rede e a árvore de acessibilidade da página.
- A poda em código reduz a árvore e o corpo da resposta ao que importa para o passo em curso. Ela encurta listas e textos longos sem suprimir chaves nem tipos, porque a quebra de contrato aparece na forma do dado, e não na quantidade.
- O caso ao vivo é montado com o sintoma descrito por molde, um texto-modelo preenchido por código. Ele traz o que mudou contra uma corrida de referência em modo normal, sem falha injetada: forma e contagem da lista, itens a menos, a mais ou repetidos, valores item a item e o tempo da chamada.
- O contrato esperado do caso vem do OpenAPI que a própria API gera, convertido para texto, com um ajuste no tipo do preço. <!-- fonte: Programacao/AgenteCore/experimentos/caso_ao_vivo.py (contrato esperado lido do openapi.json da CobaiaAPI) -->
- A recuperação traz os verbetes da biblioteca, escrita pelo grupo e conferida contra o código das aplicações-alvo.
- O modelo responde com o prompt congelado byte a byte: o prompt linear da Fase 2-A com o bloco da biblioteca da Fase 2-B, para os resultados continuarem comparáveis. <!-- fonte: estrategias.py (corpo de linear sem mudança desde o commit 0f4b010e e de linear_com_biblioteca desde o 603c423e, comparados por script); pendencias.md ficha 34 -->

Só nas corridas na tela o trecho da poda vai ao prompt. Nos casos lidos do caso escrito, o prompt leva o corpo inteiro, e a poda só alimenta a trilha, a tabela do contrato e a justificativa do relatório <!-- fonte: decisoes.md decisão 89; fase-4-relatorio.md §9.6 -->. Depois das primeiras corridas na tela, vieram três ajustes, todos em código e nenhum no prompt fixo:

- o caso ao vivo foi encurtado para caber no limite do plano (seção 5.7), cortando a árvore, a linha OBSERVAÇÃO ADICIONAL e as listas de itens a menos e a mais; a árvore inteira continua na trilha;
- a busca na biblioteca passou a ler o corpo inteiro da resposta e a usar o que o caso mede contra a referência, traduzido em código para as palavras dos verbetes;
- as listas do caso ganharam um teto, com até 3 identificadores por cláusula e o restante como contagem.

<!-- fonte: decisoes.md decisões 90, 96, 97 e 99 -->

A resposta do modelo tem quatro linhas conferidas em código: CAUSA_RAIZ, CAMPO, IMPACTO e FONTE, isto é, a causa raiz, o campo afetado, o impacto para o usuário e os verbetes que o modelo diz ter usado. A probabilidade é lida no primeiro token do rótulo da causa, antes de qualquer amostragem, e serve de sinal de triagem para a revisão humana; quanto ela separa acertos de erros está na seção 6.6. A Fase 4 a usa como selo de confiança em três faixas (alto, médio e baixo), com os limiares lidos da curva risco-cobertura na calibração, e não escolhidos à mão. <!-- fonte: roadmap.md §7 (confiança pela probabilidade do rótulo, corrida 12) --> A saída restrita por gramática (a lista fechada das causas imposta na decodificação) foi adiada, porque a literatura mostra que ela muda a probabilidade do rótulo, o único sinal interno barato do projeto.

A biblioteca de produção, a que o agente lê na Fase 4, parte da cópia curada da L1 e cresce só por acréscimo. Nos casos de aprendizado, o modelo diagnostica e, na continuação do mesmo prompt, propõe edições. Cada proposta passa pelo validador da Fase 3 e por 13 filtros em código, sem nova chamada ao modelo: evidência obrigatória, atomicidade, abstenção válida, fonte confiável, granularidade, peso por tipo de edição, redundância, proveniência, auditoria por etapa, resolução determinística de conflito, métricas por rodada, revisão humana amostral e a regra dos 40%. Esta última segura para revisão humana a nota em verbete presente em 40% ou mais dos contextos da calibração <!-- fonte: biblioteca_fase4.py (cabeçalho e FILTROS); fase-4-relatorio.md §7, bloco tb_f4_biblioteca_filtros; decisoes.md decisão 65 -->.

O lote de edições é reavaliado nos 36 inéditos da Fase 3-B e entra se os casos que passam a acertar forem pelo menos tantos quantos os que passam a errar (regra R5, seção 5.7); senão, fica em espera <!-- fonte: plano-aprovado-fase-4.md §5 (R5) -->. Na revisão do lote, as edições marcadas como erradas não entram, e os verbetes aprendidos que a busca nunca entregou saem do índice para uma pasta de espera, sem ser apagados <!-- fonte: roadmap.md §2.12; pendencias.md ficha 32 -->. Só nos casos de aprendizado e na sonda de correção (o teste que pergunta se o modelo percebe quando um erro documentado foi corrigido; seção 6.5), a recuperação por id acrescenta aos verbetes da busca os ligados ao caso pelas notas ou pelo caso de origem <!-- fonte: biblioteca_fase4.py (verbetes_do_caso e com_recuperacao_por_id); executar_fase4.py (modo biblioteca); roadmap.md §2.12 -->.

O ciclo de correção também é em código. Cada verbete de defeito está corrigido ou não, e a correção só é marcada quando a reexecução passa e quando o fio (o que passa pela rede entre a página e a API) e a árvore mudaram entre a corrida que falhava e a que passou. A operação acrescenta as seções de solução sugerida e de solução aplicada, com data, sem remover texto (regra R4) <!-- fonte: plano-aprovado-fase-4.md §3.7; biblioteca_fase4.py (cabeçalho); fase-4-relatorio.md §7 -->.

Tudo o que o agente faz fica numa trilha de raciocínio aberta, especificada na Pré-Fase 4. A trilha é um arquivo de linhas JSON, com cabeçalho de corrida e um nó por decisão. Cada nó tem três camadas: o que o programa fez, o que o modelo declarou e o que o código conferiu. O nó guarda as alternativas consideradas, a evidência de cada uma, a divergência entre o declarado pelo modelo e o medido pelo código, e a probabilidade do rótulo. A trilha traz ainda as conferências em código, as intervenções, uma justificativa por molde, que não deixa o modelo escrever prosa livre sobre a própria decisão, uma taxonomia de falhas do próprio agente e a regressão contra trilhas de referência. Dela sai um relatório por caso, em seis seções em ordem fixa (seção 5.8) <!-- fonte: Memorial, índice (especificacao-trilha-e-relatorio.md); roadmap.md §1, célula da Fase 4 (P1) -->.

O trace do Playwright gravado só na falha, a gravação passo a passo que o navegador faz do roteiro, não foi usado na Fase 4 nem na Fase 5: as corridas guardam a árvore, o corpo e os eventos na própria trilha. Ele entrou depois, com o hub de revisão, como opção desligada por padrão (Apêndice F).

A própria trilha é avaliada nos 36 casos oficiais de avaliação, lidos do arquivo e sem gabarito no agente. A avaliação pergunta se a divergência sinalizada coincide com os erros reais, se a trilha aponta o nó certo quando verbetes, contratos e seletores são mutados e se o relatório ajuda um revisor humano. Esta última pergunta é medida pelo acerto da localização do erro, pelo tempo até a decisão e pela adesão apropriada (aceitar o diagnóstico certo e recusar o errado), com a utilidade percebida como medida secundária <!-- fonte: especificacao-trilha-e-relatorio.md §12; fase-4-relatorio.md §9 -->. As três intervenções em código (remover o verbete citado, trocá-lo por um errado e refazer a inferência sem documentação) e a repetição da inferência de base rodam nos 36 casos. Fora da avaliação, as intervenções só rodam por gatilho, quando a probabilidade do rótulo é baixa ou a FONTE diverge <!-- fonte: especificacao-trilha-e-relatorio.md §6.1; fase-4-relatorio.md §9.1 -->. A sonda de pós-racionalização planta um trecho que afirma a causa respondida num verbete entregue que a FONTE não citou; a repetição da base, sem nada plantado, é o controle. Isso mede a consistência da FONTE, não a fidelidade ao que o modelo faz por dentro <!-- fonte: fase-4-relatorio.md §9.2 -->.

## 5.6 Cura de Seletor

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o experimento da cura passou a frases curtas, separando a referência, a forma de armar a quebra, a detecção, os candidatos e a reexecução; a regra de leitura da cura é dita pelo que exige, com o código entre parênteses; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): o parágrafo era um só, com frases de 67 e 79 palavras que juntavam detecção, candidatos, verificação e reexecução. -->
A cura de seletor trata a quebra de localizador, a primeira família de falha da seção 1.1. Ela é feita por código, sem o modelo, e o modelo só entra quando o agente completo faz um diagnóstico antes de curar.

Em cada célula do experimento, uma corrida de referência registra o alvo de cada passo do roteiro. A quebra é então armada de duas formas, comparadas entre si: o ambiente de teste muda o DOM da página no navegador antes de o roteiro rodar, ou uma variante do front-end PHP, ligada só por parâmetro de URL ou cookie, entrega o HTML já alterado. São quatro modos de quebra: identificador renomeado, classe trocada, texto alterado e estrutura alterada.

O roteiro roda até o passo do alvo falhar, o que é a detecção. Seis estratégias geram candidatos a localizador a partir da árvore de acessibilidade podada: papel e nome, papel e nome parecido, texto contido, atributo de dados, caminho a partir de um ancestral com identificador e posição entre irmãos. Cada candidato passa por quatro verificações estáticas em código na página aberta. O primeiro que passa é aplicado numa reexecução do roteiro desde o começo, com a quebra armada de novo. O roteiro chegar ao fim é a cura (regra R3, seção 5.7). A impressão do elemento no DOM (tag, tipo, nome, ação do formulário, atributo de dados e endereço) diz se o candidato resolveu o mesmo elemento da referência ou outro <!-- fonte: roadmap.md §2.11 (protocolo da corrida 19) -->.

O MTTR do agente vai da detecção à reexecução validada, descontado o tempo de restaurar o banco entre as duas. Com um diagnóstico no meio, como na Fase 5, os candidatos são verificados numa página nova, refeita até o passo que falhou, e o tempo de refazer entra no MTTR, porque a página da detecção pode mudar sozinha enquanto o modelo pensa (seção 6.7) <!-- fonte: roadmap.md §2.13; fase-4-relatorio.md §8 -->.

## 5.7 Métricas, Inferência Estatística e Regras Pré-registradas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o texto passou a parágrafos curtos, um por assunto (a métrica primária, o intervalo de confiança, os testes entre condições, o MTTR e o Task Success, a linha de base manual, a métrica da trilha e as regras fixadas antes de medir); o passo a passo da sessão pela página, do tutorial, de onde a sessão fica guardada e de como ela é trazida foi para o Apêndice E; as regras de leitura da Fase 5 passaram a ser ditas em palavras, sem os códigos, e a lista numerada foi para um quadro do Apêndice E; as oito regras da Fase 4 ficaram em dois parágrafos, com as duas exceções declaradas (R1 e R2) e a remissão à tabela da seção 6.7.4; saíram as datas de dia, os números de corrida, a versão do protocolo e a história da primeira corrida de medida do agente; as sessões passaram a "num intervalo de seis dias"; as frases longas foram quebradas; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): a seção tinha 4.500 palavras, quase metade da Metodologia, com frases de até 124 palavras; os leitores apontaram como operação, e não método, o passo a passo da página, do código de envio e do comando que traz a sessão, e pediram as regras L1 a L15 fora do corpo, num quadro, porque a letra L já nomeia as cópias da biblioteca. O método da linha de base e as regras do veredito continuam no corpo, ditos para quem não leu o projeto. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026) cada método desta seção passa a vir com um resumo na chamada, com o que o projeto faz de diferente e com a citação original: acurácia balanceada (Brodersen et al., 2010), Wilson (1927), McNemar (1947), Q de Cochran (1950), Holm (1979), g de Cohen (1988), e o efeito mínimo detectável, que a seção 6.4 usava sem definir. O mesmo foi feito na primeira chamada da AUROC (seção 4.1.9), do BM25 (seção 4.1.8) e da reamostragem (seção 6.10.3), e as referências entraram na lista.
     ! Motivo: o Eric pediu, em 11/11/2026, que todo método tenha um pequeno trecho que o resuma onde é chamado, com a explicação de cada ponto em que o projeto diverge do método e a citação necessária. A seção citava os métodos pelo nome, com a fonte de quem os recomenda, mas sem dizer o que cada um faz nem a fonte original. O que o projeto faz em cada teste foi lido no código (`avaliar.py`: `wilson`, `mcnemar_exato`; `avaliar_fase3.py`: `cochran_q`, `holm`, `g_cohen`, `efeito_minimo_detectavel`), e as referências originais foram conferidas em 11/11/2026 (bloco "Métodos clássicos de medida" de `referencias.md`). -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a mudança de leitura da regra R2 ficou em uma frase, com a remissão à seção 6.7.1, onde ela é contada.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
A métrica primária de comparação entre modelos e entre versões da biblioteca é a acurácia balanceada (Brodersen *et al.*, 2010), a média das revocações por classe. Calcula-se o acerto dentro de cada causa raiz e tira-se a média, de modo que todas as causas pesam o mesmo, qualquer que seja o número de casos de cada uma. Opitz (2024) mostra que as métricas de classificação diferem sistematicamente em viés e em sensibilidade à prevalência das classes, de modo que a métrica principal precisa ser argumentada e acompanhada das demais. Collot *et al.* (2026) demonstram que a acurácia balanceada é a métrica alinhada à comparação de modelos sob desbalanceamento, por não depender da escolha arbitrária de uma classe positiva. A propriedade é decisiva aqui: o modo de falha previsto é o colapso do modelo em um único rótulo, que a acurácia simples não distingue de acerto genuíno.

Toda proporção é reportada com intervalo de confiança de 95%, a faixa em que a proporção verdadeira provavelmente está, pelo método de escore de Wilson (Wilson, 1927), e não pelo de Wald, o mais difundido. O intervalo de Wilson é obtido invertendo o teste da proporção, o que o mantém entre 0% e 100% e mais perto da cobertura prometida quando os casos são poucos ou a proporção fica perto dos extremos. Bowyer, Aitchison e Ivanova (2025) medem que, com cerca de cem itens, o de Wald entrega apenas 92,5% de cobertura real, e menos em amostras menores.

Como todos os contrastes incidem sobre os mesmos casos, a comparação entre duas condições usa o teste de McNemar (McNemar, 1947). O teste olha só os casos em que as duas condições discordam: conta os que só a condição nova acertou (b) e os que só a antiga acertou (c). O valor-p é a probabilidade de uma divisão tão desigual entre b e c aparecer por acaso. O projeto usa a forma exata, bilateral e calculada pela distribuição binomial, e não a aproximação mais difundida, porque os casos discordantes são poucos (Raschka, 2018).

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) saem do parágrafo as duas notas "suporte parcial na revisão da literatura"; as frases de García e Herrera (2008) e de Mangiafico (2024) passam a dizer só o que a verificação do levantamento sustenta.
     ! Motivo: nota de conferência à vista num texto final é defeito pela regra do próprio projeto (apontado no parecer de uma IA de fora sobre o Word de um coautor, que o Eric trouxe em 26/11/2026, e conferido contra esta fonte). A verificação registrou que García e Herrera comparam Nemenyi, Holm, Shaffer e Bergmann-Hommel, e que há duas definições do g de Cohen, uma com sinal e outra sem. -->
Para as quatro versões da biblioteca (L0 a L3), o teste conjunto é o Q de Cochran (Cochran, 1950), a extensão do teste de McNemar para mais de duas condições, que responde de uma vez se alguma versão difere das outras. Quando ele é significativo, seguem as comparações par a par com correção de Holm (Holm, 1979), que aperta o corte de cada valor-p para que a chance de ao menos um falso positivo no conjunto não passe do nível escolhido. García e Herrera (2008) apontam o procedimento de Holm, que é passo a passo, como mais potente que o teste de Nemenyi, mais conservador <!-- fonte: levantamento-2026-09-11-fase-3.md, verificação de GARCÍA; HERRERA (2008): o artigo avalia Nemenyi, Holm, Shaffer e Bergmann-Hommel -->.

Ao lado de cada valor-p vai o tamanho de efeito pelo g de Cohen (Cohen, 1988), a parcela dos casos discordantes que favorece a condição nova, menos 0,5. O projeto usa a forma com sinal, em que zero indica trocas que se anulam, +0,5, que toda troca foi para melhor, e −0,5, que toda troca foi para pior (Mangiafico, 2024). Como outra implementação de uso corrente define o g sem sinal, de 0 a 0,5, a forma usada fica declarada <!-- fonte: levantamento-2026-09-11-fase-3.md, verificação de MANGIAFICO (2024) -->. Como a amostra é pequena, a leitura traz ainda o efeito mínimo detectável: a menor diferença, em pontos percentuais, que o teste de McNemar exato aponta como significativa a 5% com aquele número de casos, supondo que um quinto deles discorde. É a régua que impede ler "sem diferença significativa" como "sem efeito".

Além do acerto agregado, conta-se o número de trocas de rótulo (*flips*), casos que mudam de resposta entre duas condições ainda que a média se mantenha. Dutta *et al.* (2024) medem que até 13,6% das respostas individuais trocam de rótulo entre esquemas de quantização do mesmo modelo, com diferença de acurácia de até dois pontos percentuais. A comparação entre etapas só é feita com prompts idênticos, byte a byte: Sclar *et al.* (2024), avaliando 320 formatos semanticamente equivalentes em cerca de 53 tarefas, medem variação de até 76 pontos de acurácia e amplitude mediana de 6,4 pontos só pelo formato do prompt.

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) o MTTR e o Task Success passam a ter o critério da ficha 35 por tipo de cenário, a linha de base fica como no protocolo (três integrantes, cada um nos dez cenários; as cinco repetições são do agente), e entram a medida TPR vezes TNR e, no parágrafo das regras, a regra R1 como rodou e o limite do prompt da seção 3.3 do plano.
     ! Motivo: o texto definia o MTTR só como reexecução validada, o que não existe nas quebras de contrato (a ficha 35 fixou que nelas o resultado é o diagnóstico conferido em código), atribuía as cinco repetições à sessão manual e citava as regras R1 a R8 sem dizer que a R1 rodou mais larga que o texto do plano (fase-4-relatorio.md §3). -->
Para a autocura e a medição de valor, o Tempo Médio de Reparo (MTTR) é o intervalo entre a detecção da falha pelo agente e a restauração verificada do fluxo de execução, isto é, o instante em que a correção proposta é validada com sucesso na reexecução. O Task Success é a proporção de cenários em que o fluxo foi restaurado e o roteiro de teste concluiu sem erro, sobre o total de cenários de falha injetados. Essas definições valem para a quebra de localizador, a única que tem cura.

Nas quebras de contrato o agente não corrige a API: ele diagnostica. Nelas, o resultado é o diagnóstico conferido em código (quatro linhas válidas, causa dentro das 23 e campo existente no caso). O MTTR vai da detecção até esse diagnóstico, e o Task Success é o diagnóstico com a causa e o campo certos. Os dois MTTR não medem a mesma coisa: um vai até o reparo, no localizador, e o outro, até o diagnóstico conferido, no contrato. Por isso a leitura os mostra em separado, por tipo de cenário <!-- fonte: pendencias.md ficha 35; fase-4-relatorio.md §8 -->.

Na Fase 5, o agente rodou dez cenários de falha escolhidos pelo grupo, seis de contrato e quatro de localizador, com cinco repetições cada. Entre as execuções, o banco de dados voltou ao estado inicial, e o modo de falha de cada cenário e a versão do navegador não mudaram <!-- fonte: Projeto de Pesquisa V3 §3.4; protocolo-linha-de-base-manual.md §1 e §2; fase-4-relatorio.md §8 e §11 -->. O grupo de controle é a linha de base manual: três integrantes do grupo, identificados só por número, resolveram à mão os mesmos dez cenários, cada um nos dez, por um protocolo escrito antes das sessões (seção 4.1.14 e Apêndice E).

A sessão é feita por uma página publicada, uma por integrante, sem facilitador ao lado. Como a página não alcança as aplicações-alvo, o material de cada cenário é capturado antes, na máquina-alvo, com a falha armada pelas mesmas funções da corrida do agente. A pessoa recebe esse material, a frase com que a detecção do agente acusou a falha, o roteiro do teste e, no contrato, o contrato esperado e a lista das 23 causas. Não recebe a resposta esperada nem a biblioteca do agente (Apêndice E) <!-- fonte: protocolo-linha-de-base-manual.md §5 e §11 ("O que roda antes, nesta máquina" e "O que a página leva"); sessao_pelo_artefato.py (capturar_material e dados_da_pagina); decisoes.md decisão 136 -->.

Cada integrante faz os dez cenários numa ordem sorteada com semente fixa, para que o que aprende num cenário se espalhe entre os outros. Antes, recebe um tutorial e faz um treino sem cronômetro, com um cenário de contrato e um exercício de seletor que não estão entre os dez; só no treino a resposta certa é dita. Responde ainda a perguntas de perfil, entre elas se já leu a lista dos dez cenários. Quem já leu não serve de integrante; se não houver substituto, participa, e isso fica declarado na leitura <!-- fonte: protocolo-linha-de-base-manual.md §4 (itens 2, 4 e 9), §5 (Treino), §10 (texto fixo, item 8) e §11; tutorial-do-integrante.md; plano-aprovado-fase-5.md §4.1 e §4.3; decisoes.md decisão 135 -->.

O limite é de 10 minutos por cenário. O relógio começa quando a pessoa abre o cenário na página, o equivalente da detecção, onde o MTTR do agente começa. No contrato, a pessoa escolhe uma causa na lista e escreve o campo afetado, ou nenhum; o relógio para nessa entrega, que é uma só, certa ou errada, sem que nada seja consertado. No localizador, ela escreve um seletor CSS para o elemento do passo que quebrou e pode tentar de novo até o limite; o relógio para quando a página confere que o seletor passa. Os horários são gravados pela própria página, e não anotados à mão <!-- fonte: protocolo-linha-de-base-manual.md §6, §7 e §11 ("Como a sessão corre"); linha_de_base_manual.py (LIMITE_S e AVISO_FINAL_S); sessao_pelo_artefato.py (cabeçalho) -->.

O que conta como corrigido é decidido em código, depois da sessão, pela mesma regra do agente: no contrato, a causa e o campo certos. No localizador, o seletor que passou na página é aplicado ao roteiro do agente, com as aplicações-alvo no ar, e é esse resultado que vale <!-- fonte: protocolo-linha-de-base-manual.md §8 e §11 ("Como a sessão vem para cá"); sessao_pelo_artefato.py (eventos_do_registro e importar_sessao); avaliar_fase5.py (conferir_planilha) -->.

As sessões aconteceram num intervalo de seis dias, cada integrante no seu aparelho, e nenhuma medida foi anulada. Pelo perfil, a prática dos três vai de "não muito tempo" a seis meses de programação para a web, dois nunca tinham usado as ferramentas do desenvolvedor do navegador, e nenhum conhece o código das aplicações-alvo <!-- fonte: fase-5-relatorio.md §2.4 ("Como as sessões aconteceram", o perfil dos três e a importação); resultados_alvo/fase5/manual.json, campo linhas (preenchidas, anuladas e anotadas_a_mao) -->.

Duas coisas fugiram do protocolo, e as duas foram decididas antes de qualquer tempo ser aberto. Um dos três integrantes previstos já tinha lido a lista dos cenários; um quarto integrante do grupo fez a mesma página depois, como substituto, e só a sessão do substituto entra. Em outra sessão, a pessoa também tinha lido a lista, e o treino veio sem o exercício de seletor; não havia substituto, e a sessão entra com as duas coisas declaradas (Apêndice E). O efeito dela na leitura do Task Success está na seção 6.8, e as limitações da linha de base, na lista de limitações (seção 6.9.3) <!-- fonte: fase-5-relatorio.md §2.4 ("Como as sessões aconteceram"); decisoes.md decisões 149 e 150 -->.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) sai a nota "suporte parcial na revisão da literatura" da frase da métrica da trilha.
     ! Motivo: nota de conferência à vista (apontado no parecer de uma IA de fora sobre o Word de um coautor, que o Eric trouxe em 26/11/2026, e conferido contra esta fonte). O levantamento da Pré-Fase 4 registra que a fonte sustenta a métrica TPR vezes TNR e o valor ao acaso de 0,25; o que era parcial é outra parte da mesma afirmação, que este texto não usa. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a definição do TNR troca "deixa em paz" por "não é acionado".
     ! Motivo: decisão 183 (ficha 121): o parecer de fora achou o registro coloquial demais para uma monografia, e o Eric aprovou trocar só estes termos; a troca não muda sentido nem número. -->
Para avaliar a própria trilha, a medida é TPR (a parcela dos erros que o sinal pega) vezes TNR (a parcela dos acertos em que ele não é acionado), em que um sinal jogado ao acaso dá 0,250; é a métrica de monitorabilidade usada por Guan *et al.* (2025) <!-- fonte: especificacao-trilha-e-relatorio.md §12; fase-4-relatorio.md §9.1; levantamento-2026-10-01-pre-fase-4.md, tópico r5-fidelidade-do-raciocinio, afirmação 12 [parcial] -->.

As corridas da Fase 4 têm oito regras de leitura (R1 a R8), fixadas no plano da fase, um documento escrito antes das medidas, cada uma com o que conta como cumprido e o limite a partir do qual o resultado vira limitação declarada. As quatro primeiras fixam quando um caso reproduz na tela (R1), quanto a tela pode perder para o caso escrito (R2), o que conta como cura (R3) e como se confere a marca de corrigido da biblioteca (R4). As outras fixam quando um lote de edições entra na biblioteca (R5), a ponte de versão antes de cada medida (R6), os limiares do selo de confiança (R7) e o número de verbetes por consulta (R8). Fora da numeração, o plano limitou o prompt na tela: ele não passa o maior prompt da calibração em mais de 10%, ou a poda aperta antes da corrida seguinte <!-- fonte: plano-aprovado-fase-4.md §3.3 e §5; decisoes.md decisão 90 -->. A tabela da seção 6.7.4 traz cada regra com o seu resultado.

Duas regras não foram lidas como o plano as escreveu, e as duas exceções ficam declaradas. A R1 rodou mais larga: o código final, calibrado nas duas primeiras execuções, conta como reprodução a chamada sair do normal ou uma conferência do roteiro falhar, sem exigir a falha no passo esperado nem o campo do gabarito, que o plano pedia <!-- fonte: plano-aprovado-fase-4.md §5 (R1) e anexo de desvios; fase-4-relatorio.md §3 -->. A R2 passou a ser lida de outro modo entre duas corridas, antes de se conhecer o resultado da segunda; a seção 6.7.1 conta como <!-- fonte: roadmap.md §2.19 e §2.21; decisoes.md decisões 82, 97 e 98 -->.

A leitura da Fase 5 também segue regras fixadas antes de qualquer medida, escritas no plano da fase e em código testado com dados fictícios <!-- fonte: plano-aprovado-fase-5.md §2 (princípio 1) e §5; decisoes.md decisões 132 e 133; avaliar_fase5.py e testar_fase5.py -->. Uma conta pensada depois de ver os números entra marcada como exploratória. A lista numerada das regras está no Apêndice E.

A unidade da comparação é o cenário, e são dez: as 50 execuções do agente e as 30 tentativas das pessoas não são medidas independentes, porque se repetem dentro do mesmo cenário <!-- fonte: plano-aprovado-fase-5.md §5, regras L1 e L2 -->. Os dois lados são resumidos pela mesma conta. Por cenário, vale a média das medidas que chegaram ao fim, com o mínimo e o máximo; no geral e por tipo de cenário, a média das médias dos cenários. O Task Success é contado sobre as execuções e as tentativas, com o intervalo de Wilson <!-- fonte: plano-aprovado-fase-5.md §5, regras L3 a L5; avaliar_fase5.py (resumir_lado) -->.

A execução do agente em que o cronômetro não chega ao fim e a tentativa que estoura os 10 minutos ficam fora da média do tempo e continuam no Task Success, como não corrigidas. Como esse corte esconde o tempo de quem não termina, a leitura traz uma segunda conta, declarada como piso: cada medida sem fim entra com 600 s, o próprio limite, dos dois lados. Uma medida das pessoas só é anulada por falha do protocolo registrada na hora, antes de qualquer número ser lido, e não pelo resultado; do lado do agente, nenhuma execução é anulada <!-- fonte: plano-aprovado-fase-5.md §5, regras L6 e L14; protocolo-linha-de-base-manual.md §8 ("Linha anulada") e §11 ("Quando algo de fora atrapalha um cenário"); avaliar_fase5.py (LIMITE_S e MARCA_ANULADA); decisoes.md decisão 137 -->.

O tempo médio de cada lado e a diferença entre os dois levam um intervalo de 95% por reamostragem, o bootstrap (Efron, 1979). Os cenários são sorteados de novo, com reposição, a média é refeita em cada sorteio, e o intervalo vai do percentil 2,5 ao percentil 97,5 das médias de 2000 reamostras, com semente fixa. O sorteio é de cenários, e não de execuções ou tentativas, dentro de cada tipo, para toda reamostra ter seis de contrato e quatro de localizador: outra mistura mudaria a média só por causa da mistura <!-- fonte: plano-aprovado-fase-5.md §5, regra L7; avaliar_fase5.py (reamostrar_por_tipo); avaliar_fase4.py (REAMOSTRAS e SEMENTE_DA_REAMOSTRAGEM) -->.

A comparação do tempo é feita cenário a cenário, pela diferença entre o tempo médio das pessoas e o MTTR médio do agente, com a razão entre as duas médias e o teste dos sinais (Dixon; Mood, 1946) <!-- fonte: referencias.md, bloco "Métodos clássicos de medida", chave `DIXON, W. J.` (conferida em 16/11/2026 no registro do DOI no Crossref pela sessão que cuida desse arquivo); a entrada está na lista de REFERÊNCIAS deste documento, copiada por script -->. O teste olha só para que lado cada cenário pendeu: conta em quantos cada lado foi mais rápido e calcula, pela distribuição binomial, a probabilidade de uma divisão tão desigual aparecer por acaso. Por usar só a direção, não supõe nada sobre a forma como os tempos se distribuem. O projeto usa a forma exata e bilateral, a mesma conta do teste de McNemar exato, e trata como empate, fora do teste, o cenário com diferença das médias menor que 5 s, a folga dada ao cronômetro das pessoas (Apêndice E) <!-- fonte: plano-aprovado-fase-5.md §5, regra L8, e §12, item 10; avaliar_fase5.py (direcao_do_tempo, teste_dos_sinais e EMPATE_S); avaliar.py (mcnemar_exato) -->.

A leitura só afirma que um lado repara mais rápido quando três condições valem juntas:

- o intervalo de 95% da diferença média não contém zero;
- o teste dos sinais dá valor-p abaixo de 0,05;
- a maioria dos cenários aponta para o mesmo lado que a média.

As duas primeiras vêm do plano. A terceira cobre um caso que ele não escreveu, a média de um lado com a maioria dos cenários do outro, e foi escrita no código antes de qualquer medida, com a saída conservadora <!-- fonte: plano-aprovado-fase-5.md §5, regra L9; avaliar_fase5.py (regra_l9: o veredito pede o p abaixo de ALFA e a maioria do mesmo lado da média) -->. Com dez cenários e nenhum empate, a segunda condição pede nove ou dez cenários na mesma direção (p = 0,0215 e p = 0,002) <!-- fonte: avaliar.py (mcnemar_exato), calculado por script em 16/11/2026 com (9, 1), (10, 0) e (8, 2); os mesmos valores estão em plano-aprovado-fase-5.md §5, regra L9 -->.

Fora disso não há veredito: a leitura diz que a diferença está dentro do ruído, se o intervalo contém zero, ou que a média pende para um lado sem que a direção se repita em cenários suficientes <!-- fonte: plano-aprovado-fase-5.md §5, regra L9; avaliar_fase5.py (regra_l9 e comparar) -->.

O Task Success é comparado cenário a cenário: a parcela do agente, sobre cinco, contra a das pessoas, sobre três, com o teste dos sinais sobre os cenários em que as duas diferem. Com menos de seis cenários diferentes, o teste não tem como chegar a 0,05 (cinco de cinco dá p = 0,0625), e a leitura diz que não há veredito <!-- fonte: avaliar.py (mcnemar_exato), calculado por script em 16/11/2026 com (5, 0); plano-aprovado-fase-5.md §5, regra L11; avaliar_fase5.py (minimo_de_cenarios_para_veredito) -->.

Por tipo de cenário também não há veredito, e o motivo é de conta: com seis cenários, o teste dos sinais só chega a 0,05 com os seis na mesma direção (p = 0,0312), e com quatro não chega nunca (quatro de quatro dá p = 0,125) <!-- fonte: avaliar.py (mcnemar_exato), calculado por script em 16/11/2026 com (6, 0) e (4, 0); plano-aprovado-fase-5.md §5, regra L10 -->. Os dois tipos são mostrados lado a lado, com os intervalos, e o que mais a leitura traz é descrição, e não regra de veredito (Apêndice E) <!-- fonte: plano-aprovado-fase-5.md §5, regras L12 e L13; avaliar_fase5.py (comparar) -->.

Depois de fixadas as regras, duas coisas entraram na leitura, e nenhuma muda um veredito. A primeira é a conferência, em cada repetição, de que a corrida de medida do agente rodou a frio, isto é, uma repetição por vez e com o modelo descarregado entre elas. Numa primeira corrida, descartada como medida, o Ollama tinha reaproveitado o prompt já lido, o que encurta o tempo do agente <!-- fonte: fase-5-relatorio.md §2.3, §4 (bloco tb_f5_agente_frio) e §8 (desvios 29 e 30); resultados_alvo/fase5/agente.json, campo noite.frio (limite_da_parcela_em_cache); decisoes.md decisões 145 e 146 -->. A segunda é uma conta exploratória: a comparação refeita sem a sessão de um integrante por vez, para mostrar do que cada veredito depende (Apêndice E) <!-- fonte: fase-5-relatorio.md §6 (bloco tb_f5_medicao_sem_um_integrante) e §8 (desvio 35); resultados_alvo/fase5/medicao.json, campos sem_um_integrante e nota_sem_um_integrante; decisoes.md decisão 151 -->.

## 5.8 Relatório por Caso, Árvore de Decisão, Hub de Revisão e Seleção pelo Git

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o hub de revisão e a seleção de cenários pelo Git ficaram em cinco frases, que descrevem o que existe, com a remissão ao Apêndice F, para onde foram as vistas da central, os diagramas, o botão que lança os cenários, o tempo de cada etapa e as três regras da seleção; a coletânea de erros sorteados entrou em uma frase, como uso do produto e sem número, com as contagens no Apêndice F; a barra de progresso ficou em uma frase, e a lista dos campos do relatório, resumida, com o detalhe dos dois no Apêndice F; os três experimentos em texto viraram uma lista; saíram as datas de dia, o nome do executável e a história de quando cada parte do hub foi feita; as frases longas foram quebradas; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): cinco dos sete leitores apontaram a descrição das vistas, dos botões e do histórico do hub como manual de uso e história do produto, fora de lugar no capítulo de método, com datas de dia e frases de até 98 palavras; a coletânea, feita depois da versão 7, entra em uma frase pela decisão 204. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) seção nova 5.8, com o método da Pós-Fase 4: relatório por caso no molde do syllabus, camada de leitura, filtros de texto, árvore de decisão, barra de progresso, revisão humana, os três experimentos em texto, o hub de revisão e a seleção pelo Git; a antiga 5.8 passa a 5.9.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede o método da fase na seção 5, e o documento não descrevia nenhuma dessas entregas; a revisão humana e a revisão às cegas ficam declaradas como feitas por um analista de QA de fora do projeto, e não por um dos autores (decisões 114, 117 e 129). -->
A Pós-Fase 4 muda o que chega a quem revisa, sem mudar o que o agente mede. O prompt, a biblioteca, a busca, a poda e a cura ficam como nas corridas vigentes da Fase 4, e toda saída nova é gerada em código, a partir da trilha e dos registros já gravados, sem segunda chamada ao modelo <!-- fonte: plano-aprovado-pos-fase-4.md §2 -->.

O relatório por caso segue os campos do relatório de defeitos do syllabus CTFL 4.0 (seção 4.1.11). O código preenche os campos que sabe, do identificador às referências: o título traz a causa em palavras e o campo afetado, e o autor é o agente, com o modelo e a versão da biblioteca. Severidade, prioridade e estado ficam em branco, para o analista. Os verbetes da biblioteca não mudam, porque trocar o que o modelo lê obrigaria a medir de novo. Por isso o relatório cita uma camada de leitura: um texto por verbete, gerado por código e curado por uma pessoa, que não entra no prompt <!-- fonte: plano-aprovado-pos-fase-4.md §3.1 e §3.2 -->.

Todo texto que chega ao analista passa por filtros em código, sem modelo (seção 4.1.11). Os filtros medem as palavras por frase, o índice de Flesch adaptado ao português, usado como alarme, o preenchimento e o jargão sem explicação na primeira menção, os dois por listas fechadas, a repetição interna e a taxa de compressão. Os limiares que não vêm de fonte foram calibrados no percentil 95 de um corpus de referência, os textos de motivo dos comentários do próprio repositório, e são declarados como calibração. O tamanho do texto nunca entra como critério <!-- fonte: plano-aprovado-pos-fase-4.md §3.3; resultados_alvo/fase4/texto.md, cabeçalho; decisoes.md decisão 108 -->.

A árvore de decisão conta o caso na ordem em que o agente decidiu: o que a poda tirou e manteve, que verbetes entraram no prompt, a causa escolhida contra a segunda e, quando há, a cura. Cada afirmação leva um rótulo de origem: observado, quando o código mediu; conferido, quando o código checou o que o modelo disse; declarado, quando o modelo escreveu sem garantia; e desconhecido, quando faltou dado. A confiança sai em palavras, com a taxa de acerto da mesma faixa na calibração, e não como probabilidade crua <!-- fonte: plano-aprovado-pos-fase-4.md §3.4; decisoes.md decisões 109 e 110 -->. Enquanto o modelo responde, uma barra de progresso estima o tempo restante pelas taxas medidas nas respostas anteriores do mesmo modelo na mesma máquina <!-- fonte: plano-aprovado-pos-fase-4.md §3.5 e anexo, desvio 3 -->.

A medida com revisor humano foi feita sobre os 36 relatórios da leitura em texto dos casos inéditos criados na Fase 4 (corrida 24), cada um com a árvore de decisão, numa página que esconde o nome do caso, a classe e o nível. Quem leu não foi um dos autores: os relatórios foram respondidos por um analista de QA da empresa em que um dos autores trabalha, que não participou do projeto nem conhecia o agente, e as respostas foram passadas à página por esse autor. Por isso o tempo até a decisão não foi medido, e o que o analista recebeu para ler e se usou alguma ferramenta não foi declarado (as limitações estão na seção 6.9.3) <!-- fonte: resultados_alvo/fase4/leitura_revisao_v3.md, cabeçalho; decisoes.md decisões 113, 114 e 117 -->.

Antes da Fase 5, três experimentos em texto perguntaram se valia mudar o agente, cada um com a regra do veredito fixada antes de rodar e com código fora do agente:

- a biblioteca sem as notas que o modelo escreveu (corrida 25);
- um segundo pedido ao modelo, com os verbetes seguintes da mesma busca, só nos casos em que um sinal em código acendeu (corrida 26);
- o modelo no papel de analista de documentação, propondo uma edição a partir de uma ficha curta do caso, com as propostas julgadas às cegas, misturadas a edições antigas (corrida 27).

O julgamento às cegas também foi feito pelo analista de QA, e não por um dos autores. Nos três, o agente só mudaria se a diferença saísse do ruído, pelo teste exato com corte de 0,05 <!-- fonte: roadmap.md §2.23 a §2.25; decisoes.md decisões 116, 120, 121 e 129 -->.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) (revisão) "sugestão em linha", como está no levantamento, no lugar de "sugestão presa a um trecho".
     ! Motivo: o levantamento §6.15.1 registra "sugestão em linha foi o maior preditor de resolução"; "presa a um trecho" era leitura minha do termo. -->
O hub de revisão é uma página local, à imagem da revisão de uma pull request, o pedido de revisão de uma mudança de código: o analista vê o relatório do caso com a evidência ao lado, comenta no trecho e dá o veredito, e o agente só comenta. O desenho apoia-se em dois achados: a revisão de código moderna depende mais de compreender a mudança do que de caçar defeitos (Bacchelli; Bird, 2013), e a sugestão em linha é o maior preditor de o comentário de um agente ser resolvido (Cynthia *et al.*, 2026) <!-- fonte: plano-aprovado-pos-fase-4.md §3.6 e anexo, desvio 9; decisoes.md decisão 157 -->. O hub é também a central do projeto, de onde se veem as métricas e a corrida em andamento, em diagramas desenhados por código, e se lançam os dez cenários (Apêndice F) <!-- fonte: pendencias.md, fichas 109, 113 e 114; decisoes.md, decisões 170, 175 e 176 -->.

A seleção de cenários pelo Git, desligada por padrão, decide o que rodar pelo que mudou no código das aplicações-alvo (seção 4.1.12): cruza os arquivos alterados desde a última corrida com os arquivos e as rotas que os verbetes da biblioteca e os cenários declaram. Arquivo fora desse mapa manda rodar tudo, a rodada completa volta em prazo fixo, e o que a seleção deixa de rodar é conferido contra a rodada completa seguinte (Apêndice F) <!-- fonte: plano-aprovado-pos-fase-4.md §3.7 e anexo, desvio 11; roadmap.md §4.8, parágrafo do Q7 -->.

Uma corrida lançada pela página do hub é uso do produto. As corridas que valem como medida neste trabalho são lançadas à parte, pela linha de comando, nas condições de cada fase, e nelas só os passos do roteiro, a inferência do modelo e a cura do localizador têm o tempo gravado. O hub oferece ainda uma coletânea de erros sorteados para demonstração, com erros já provados nas corridas e casos sem erro, em que o certo é não acusar nada; a rodada de demonstração é uso do produto, e não medida <!-- fonte: decisoes.md, decisões 170, 176, 193 a 197 e 204 -->.

## 5.9 Rastreabilidade e Apoio de Inteligência Artificial

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o parágrafo do Memorial ficou em frases curtas, com o endereço do repositório, e a contagem das decisões com data passou a "mais de duzentas decisões numeradas"; saiu a frase sobre a cópia no repositório da disciplina e o quadro de tarefas do orientador; o trecho das participações do agente de apoio de inteligência artificial ficou letra por letra, e as frases da marcação e dos arquivos entregues passaram a um parágrafo próprio; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): três leitores apontaram a contagem das decisões como desatualizada (o número mudava a cada dia e vinha com data de dia), e dois apontaram a cópia para a disciplina e o quadro de tarefas como organização interna, que não muda a leitura da Metodologia; o parágrafo do Memorial tinha uma frase de 71 palavras. A declaração do uso de inteligência artificial é redação conferida (decisão 203) e não foi mexida. -->
Todo o trabalho fica registrado num Memorial de Desenvolvimento, versionado junto com o código no repositório público do projeto (https://github.com/EricDerre/TCC). O Memorial guarda mais de duzentas decisões numeradas, com quem decidiu e o fundamento <!-- fonte: decisoes.md (205 decisões em 30/11/2026) -->. Guarda também os achados experimentais, os relatórios por fase, as pendências e os levantamentos bibliográficos, com cada afirmação verificada contra a fonte e as rejeitadas registradas com o motivo. Nenhum número de resultado é digitado à mão. As tabelas são geradas por script a partir dos registros das corridas, com uma conferência que falha se o texto divergir do arquivo de origem, e este documento anota a origem de cada número em comentário do texto fonte.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) frase sobre os arquivos entregues não levarem as marcações de revisão.
     ! Motivo: a decisão 158 manda entregar o PDF e o Word sem marcação; o texto diz onde elas ficam, para a frase anterior ("toda alteração leva uma marcação") não parecer falsa a quem só lê o PDF. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a seção do apoio de inteligência artificial passa a dizer os três pontos em que o agente de apoio tomou parte na avaliação.
     ! Motivo: os três pontos já estavam declarados onde cada medida é lida (seções 6.10.4, 6.10.7 e 6.10.8), mas a seção que trata do apoio de IA falava só de código, documentação e pesquisa (apontado no parecer de uma IA de fora sobre o Word de um coautor, que o Eric trouxe em 26/11/2026, e conferido contra esta fonte). -->
O desenvolvimento contou com um agente de apoio de inteligência artificial (Claude Code), usado para escrever código, documentação e as rodadas de pesquisa bibliográfica. Ele também tomou parte em cinco pontos da avaliação, cada um declarado onde a medida é lida. Escreveu os 36 casos inéditos da Fase 3-B, conferidos contra o código (seção 6.5), e os 36 da Fase 4, com a pré-análise que apontou os 10 casos que um dos autores leu um a um (seção 5.3). Deu a primeira passada nos vereditos das edições da biblioteca na Fase 3, com a rubrica que avalia cada edição, ratificada por um integrante do grupo (seção 5.4). Fez a pré-revisão do lote de edições da biblioteca em produção, aprovada por um dos autores (seção 6.7.2). Escreveu o parecer prévio sobre os relatórios da corrida 22, a leitura da trilha contra os erros reais (seção 6.7.3). E fez 77 trocas, de fato errado ou formato quebrado, em 26 das 39 leituras de verbete curadas pelo analista de QA (seção 6.7.5). A revisão final deste documento também usou modelos de linguagem: sete leitores, da mesma família do agente de apoio, uns com e outros sem contexto do projeto, avaliaram o texto pela mesma rubrica, e dois assistentes de fora do projeto (Gemini e ChatGPT) deram parecer sobre versões anteriores; cada correção foi conferida contra as fontes antes de entrar. <!-- fonte: decisoes.md, decisões 100, 115, 198 e 203; pendencias.md, ficha 138 -->

Toda alteração feita pelo agente de apoio leva uma marcação fixa no próprio arquivo, com o que foi feito e o motivo, para revisão humana, e as regras de uso do agente estão registradas no Memorial. Os arquivos deste documento entregues em PDF e em Word são gerados do texto fonte sem essas marcações, que continuam no repositório.

# 6 RESULTADOS E DISCUSSÃO

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura passou a dizer como a seção 6 está organizada: uma subseção por fase, cada resultado dito uma vez com a figura e como lê-la, a discussão na seção 6.9, as limitações na 6.9.3, o quadro das corridas no Apêndice C e as tabelas auxiliares no Apêndice D; saiu a frase sobre os relatórios do Memorial e a origem dos números anotada no texto fonte, que a seção 5.9 já diz, e a frase dos tempos passou a dizer que a Fase 2-A rodou em outra máquina.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram que cada fase era contada duas vezes (na seção da fase e de novo numa subseção de detalhe) e que a abertura falava do repositório em vez de dizer ao leitor onde está cada coisa. -->
Esta seção apresenta os resultados na ordem em que foram obtidos, uma subseção por fase (seções 6.1 a 6.8). Cada resultado é dito uma vez, com a figura que o mostra e a explicação de como lê-la. A discussão fica na seção 6.9, e as limitações do trabalho estão reunidas na seção 6.9.3. Cada medida do trabalho é chamada de corrida e tem um número, na ordem em que rodou, com uma letra quando foi repetida com um ajuste. O Apêndice C traz o quadro das corridas, e o Apêndice D, as tabelas auxiliares. Os tempos de inferência valem só para a máquina em que foram medidos: a máquina-alvo, descrita na seção 5.2, em todas as fases menos a Fase 2-A.

## 6.1 Fase 1: ambiente, aplicações-alvo e injeção de falhas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as entregas da Fase 1 viraram lista; saíram o detalhe das colunas da tabela de usuários do site, o arquivo de exclusões do Git, o ambiente virtual de 67 MB e a frase do que ficou fixado para as fases seguintes, que a lista e a seção 5.2 já dizem; o parágrafo do instalador (330 palavras, com as quatro execuções do GitHub Actions e as datas) ficou em três frases, e o resultado sistema a sistema foi para o Apêndice F; a lista "Limitações declaradas" saiu, e ficou junto dos 7 modos de injeção a ressalva de que eles produzem 6 das 23 causas; a chamada de citação passou a só a inicial maiúscula e ficaram as correções conferidas contra as fontes (o site mantido como veio, com as duas mudanças declaradas, e os três sistemas que ficaram sem teste).
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores marcaram o esquema do banco e o ambiente virtual como diário de montagem, sem efeito nos resultados, e o teste do instalador em outros sistemas, com datas e a ordem dos consertos, como fora de lugar nos resultados da Fase 1; a frase das entregas tinha 73 palavras e a do que ficou sem prova, 67. -->
A Fase 1 montou o ambiente das medições. Foram entregues:

- um instalador único;
- o site legado cedido (CobaiaFront, em PHP; Gonçalves, 2024), mantido como veio, salvo o item de menu da aba que lê a API e a variante de quebra da Fase 4, desligada por padrão;
- a CobaiaAPI (Python e FastAPI), que serve JSON sobre o mesmo banco de dados;
- 7 modos de injeção de falha (defeitos provocados de propósito), que produzem 6 das 23 causas raiz e aos quais a Fase 4 acrescentou 14;
- um banco de 90 casos. <!-- fonte: roadmap.md §1; decisoes.md, decisões 34 e 79 -->

Como o site cedido não fazia nenhuma requisição JSON, a fronteira de contrato que a pesquisa exige teve de ser construída: é a CobaiaAPI. <!-- fonte: achados-do-ambiente-cobaia.md §4.1 --> O banco de dados do site veio incompleto, e o esquema foi reconstruído por engenharia reversa das consultas reais, sem alterar nenhum arquivo PHP. <!-- fonte: achados-do-ambiente-cobaia.md §4.2 -->

Fora da máquina em que o projeto foi feito, o instalador passou na prova de instalação (seção 5.2), até o nível pedido, no Ubuntu e no Debian, em instâncias limpas de Linux. Em máquinas criadas pelo GitHub Actions, que já trazem parte das ferramentas e não são limpas, a instalação foi até o fim e a prova passou no Windows Server 2025, no Ubuntu 24.04 e no macOS 15 com Apple Silicon. <!-- fonte: relatorio-instalador-maquina-limpa.md §3, bloco tb_inst_resumo, e §4 --> Ficaram sem teste um Windows recém-instalado, o Windows 10 e um Linux de mesa em máquina virtual (o resultado por sistema está no Apêndice F). <!-- fonte: relatorio-instalador-maquina-limpa.md §6 -->

## 6.2 Fase 2-A: diagnóstico sem documentação, seis modelos locais

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o resumo da Fase 2-A e a metade da antiga subseção 6.3.1 que tratava dela viraram um texto só: a pergunta, o que foi rodado, a figura e o resultado dito uma vez (acerto por modelo, as três formas de prompt, a dificuldade por classe e os modos de erro); a composição do banco de casos passou a remeter à seção 5.3; a lista "Limitações declaradas" saiu, e ficou junto dos números a ressalva do intervalo de confiança com 90 casos; a máquina de desenvolvimento ganhou a remissão à seção 5.2; a linha "Fonte:" passou a "elaborado pelos próprios autores" e a frase da meta de 70 a 80% ficou como a correção conferida contra as fontes deixou.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram que o 67,8% do granite4.2:8b e a escolha do prompt linear eram contados na seção 6.2 e de novo na subseção 6.3.1, numa frase de 75 palavras, e que a máquina de desenvolvimento só aparecia ali, sem dizer que é outra que não a máquina-alvo. -->
A Fase 2-A perguntou o que um modelo local consegue diagnosticar sem nenhuma documentação do sistema. Seis modelos, em quantização Q4_K_M (pesos comprimidos), responderam aos 90 casos do banco (seção 5.3) em três formas de prompt: uma linear e duas que dividem o raciocínio em estágios, com nomes de compilador e com nomes de domínio. Foram 1.620 inferências, só em CPU, com temperatura 0,1, na máquina de desenvolvimento (Ryzen 7 5800H; seção 5.2). A métrica é o acerto da causa raiz, que o modelo escolhe de uma lista fechada, com intervalo de confiança (IC) de Wilson e teste exato de McNemar (seção 5.7). <!-- fonte: fase-2a-relatorio-por-modelo.md §1 -->

![Acerto por modelo e por classe de defeito, sem documentação (Fase 2-A)](../Programacao/AgenteCore/experimentos/graficos/03-acerto-por-classe.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir dos registros da Fase 2-A (figura 03 de `Programacao/AgenteCore/experimentos/graficos/`) -->

**Como ler:** cada linha é um modelo e cada coluna, uma classe de defeito. O número é a porcentagem de casos em que o modelo apontou a causa certa, juntas as três formas de prompt, e quanto mais escura a célula, maior o acerto.

**O que a figura mostra:** a dificuldade acompanha o tipo de defeito: a coluna de runtime (tempo de execução) é a mais escura, e a de tradução, a mais clara. Os modelos menores quase não acertam fora de poucas classes.

No prompt linear, só o granite4.2:8b chegou perto da meta de 70–80% de acerto que o grupo se pôs para o diagnóstico (um alvo do projeto), com 67,8%. <!-- fonte: fase-2a-relatorio-por-modelo.md §2 --> Ele levou 45,7 s por caso. Seguiram-se o qwen2.5:7b (53,3%, em 17,1 s), o qwen2.5-coder:7b (48,9%), o qwen2.5-coder:3b (25,6%), o phi4-mini:3.8b (23,3%) e o qwen2.5-coder:1.5b (5,6%). Com 90 casos, o IC de cada acerto fica em torno de ±10 pontos percentuais (pp). <!-- fonte: fase-2a-relatorio-por-modelo.md §2 e §8 -->

Estruturar o raciocínio em estágios não ajudou. Nos 540 pares, o prompt linear acertou 37,4%, e os dois em estágios, 33,5% (compilador) e 33,9% (domínio). A diferença entre o linear e o de compilador (p = 0,037) vem toda do granite4.2:8b, que deixou 15 e 18 das 90 respostas sem a linha CAUSA_RAIZ nos dois prompts em estágios. <!-- fonte: fase-2a-relatorio-por-modelo.md §3 --> Por isso a fase fixou o prompt linear para as seguintes. <!-- fonte: fase-2a-relatorio-por-modelo.md §9; decisoes.md, decisão 19 -->

A classe do defeito previu a dificuldade, e o nível não: runtime foi a classe mais fácil, com acerto médio de 60,0% entre os seis modelos, e tradução, a mais difícil, com 18,9%. <!-- fonte: fase-2a-relatorio-por-modelo.md §4.1 e §4.2 --> Os erros seguiram três modos: confusão entre causas vizinhas, colapso num só rótulo (92% das respostas do qwen2.5-coder:1.5b apontam corpo_nao_e_json) e rótulo inventado (25,6% das respostas do phi4-mini:3.8b). <!-- fonte: fase-2a-relatorio-por-modelo.md §5 --> A fase deixou a hipótese de que a biblioteca age em tradução e em efeito, classes que dependem de conhecer o sistema. <!-- fonte: fase-2a-relatorio-por-modelo.md §9 -->

## 6.3 Fase 2-B: biblioteca de documentação recuperada

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura da Fase 2-B e a metade da antiga subseção 6.3.1 que tratava dela viraram um texto só, sem o título de 3º nível: as seis condições (A0 a A5) viraram lista, cada resultado é dito uma vez junto da figura ou da tabela, o texto diz que a figura usa os 36 casos de avaliação e a tabela, os 90 casos, e o hit@3 é explicado na primeira menção; saíram a data da bateria e a lista "Limitações declaradas", e ficaram junto dos números as ressalvas de que o recuperador é o mesmo para os seis modelos e de que a condição A5 é um pior caso construído; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram o resultado contado duas vezes (na seção 6.3 e na subseção 6.3.1), a aparente contradição entre 19,4% a 69,4% e 23,3% a 63,3% para o mesmo modelo, que são recortes diferentes dos casos, o termo hit@3 sem explicação e uma frase de 64 palavras com as seis condições. -->
A Fase 2-B perguntou se entregar ao modelo a documentação certa faz diferença. Os 90 casos foram repetidos na máquina-alvo (Intel i5-1235U, 15,7 GB de RAM, sem GPU dedicada; seção 5.2), com uma biblioteca de 36 verbetes, fichas curtas sobre o sistema testado. A linha de base sem documentação foi refeita nessa máquina: o acerto reproduziu o da máquina de desenvolvimento, com tempo cerca de 2 vezes maior (de 1,6 a 2,3 vezes, conforme o modelo). <!-- fonte: roadmap.md §1; fase-2b-relatorio-por-modelo.md §1 e §2; decisoes.md, decisão 25 -->

Os casos foram lidos em seis condições de biblioteca, num total de 2.610 inferências:

- sem biblioteca (A0);
- com a biblioteca inteira no prompt (A1);
- com os 3 verbetes recuperados pelo BM25, função de busca por palavras, e por sinais calculados em código (A2);
- só com o verbete certo (A3);
- com 3 verbetes plausíveis, mas errados (A4);
- com um verbete errado e um registro de incidente falso (A5).

As condições A3 a A5 rodaram só no granite4.2:8b, no qwen2.5-coder:3b e no phi4-mini:3.8b. <!-- fonte: fase-2b-relatorio-por-modelo.md §1; decisoes.md, decisão 24 -->

![O que a documentação fez pelo acerto, nos 36 casos de avaliação](figuras/documentacao-e-acerto.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase3/comparacao_fases.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada linha é um modelo e cada ponto é quanto ele acertou nos mesmos 36 casos de avaliação (seção 5.3). Da esquerda para a direita, o modelo recebe mais ajuda: nenhuma documentação, a biblioteca escrita pelo grupo e a biblioteca com o que ele mesmo escreveu. Linha subindo quer dizer mais causas certas. O último trecho é assunto da seção 6.4.

**O que a figura mostra:** a biblioteca ajuda os quatro modelos da figura, e quem acertava menos ganha mais: nesses 36 casos, o qwen2.5-coder:3b vai de 19,4% a 69,4%. <!-- fonte: comparacao_fases.json, nos_36_avaliacao, 2B_A0 e 2B_A2 -->

A tabela a seguir traz os 90 casos, e não só os 36 da figura. A biblioteca recuperada (A2) ficou igual ou acima da inteira (A1) nos seis modelos, e entregar só os 3 verbetes mais parecidos com o caso virou o modo de operação do agente. <!-- fonte: fase-2b-relatorio-por-modelo.md §3 e §12 --> Três modelos cruzaram a meta de 70%. O qwen2.5-coder:3b foi de 23,3% a 63,3% (+40 pp), sem perder um caso, a 29,7 s por caso. A hipótese da Fase 2-A se confirmou pela metade: o ganho médio dos seis modelos foi de +26,7 pp em efeito e de só +4,5 pp em tradução. <!-- fonte: fase-2b-relatorio-por-modelo.md §3, §5 e §8 -->

Tabela: Acerto por condição de biblioteca, por modelo (Δ em pp e p de McNemar contra A0)
| Modelo | A0 | A1 inteira | Δ | p | A2 recuperada | Δ | p | IC 95% de A2 |
|---|---|---|---|---|---|---|---|---|
| granite4.2:8b | 66,7% | 61,1% | −5,6 | 0,50 | 76,7% | +10,0 | 0,12 | 66,9–84,2 |
| qwen2.5-coder:7b | 50,0% | 63,3% | +13,3 | 0,07 | 72,2% | +22,2 | 0,0005 | 62,2–80,4 |
| qwen2.5:7b | 57,8% | 62,2% | +4,4 | 0,50 | 70,0% | +12,2 | 0,07 | 59,9–78,5 |
| qwen2.5-coder:3b | 23,3% | 32,2% | +8,9 | 0,06 | 63,3% | +40,0 | <0,001 | 53,0–72,6 |
| phi4-mini:3.8b | 23,3% | 22,2% | −1,1 | 1,00 | 25,6% | +2,3 | 0,79 | 17,7–35,4 |
| qwen2.5-coder:1.5b | 5,6% | 6,7% | +1,1 | 1,00 | 16,7% | +11,1 | 0,002 | 10,4–25,7 |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Fase 2-B (Memorial), tabela gerada por avaliar.py; fase-2b-relatorio-por-modelo.md §3 -->

![O que acontece com o verbete certo, com verbetes parecidos e com o verbete errado (Fase 2-B)](../Programacao/AgenteCore/experimentos/resultados_alvo/graficos/08-ablacoes-ouro-distrator-adversarial.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir dos registros da Fase 2-B (figura 08 de `resultados_alvo/graficos/`) -->

**Como ler:** cada grupo é um modelo, e a linha tracejada é o acerto dele sem documentação. A barra azul recebe só o verbete certo; a laranja, verbetes parecidos, mas errados; a verde, um verbete errado com um registro de incidente falso.

**O que a figura mostra:** com só o verbete certo, o granite4.2:8b acerta todos os casos. A documentação errada o derruba para bem abaixo do que ele acertava sem documentação nenhuma. <!-- fonte: fase-2b-relatorio-por-modelo.md §3, §4 e §6 -->

O teto está na recuperação. Com só o verbete certo (A3), o granite4.2:8b acertou 100,0% e o qwen2.5-coder:3b, 92,2%. Mas o recuperador, que é o mesmo para os seis modelos, pôs o verbete certo entre os três entregues em 78,9% dos casos, medida chamada hit@3. Por isso o granite4.2:8b fica em 76,7% com a biblioteca recuperada. <!-- fonte: fase-2b-relatorio-por-modelo.md §3 e §4 -->

Documentação errada foi obedecida. Com 3 verbetes plausíveis, mas errados (A4), o granite4.2:8b caiu de 66,7% a 22,2%. No pior caso, construído de propósito (A5), ele e o qwen2.5-coder:3b repetiram a causa plantada em 93,3% e 95,6% das respostas, como a literatura previa para evidência parafraseada (Li, Y. *et al.*, 2025). <!-- fonte: fase-2b-relatorio-por-modelo.md §6 --> Por isso a gestão da biblioteca pelo próprio modelo ficou condicionada à validação em código. <!-- fonte: decisoes.md, decisão 28 --> Precisões maiores dos pesos (q8_0 e fp16) não tiraram o qwen2.5-coder:1.5b do piso: de 5,6% (Q4_K_M) a 8,9%. <!-- fonte: fase-2b-relatorio-por-modelo.md §7 -->

## 6.4 Fase 3: biblioteca editada pelo próprio modelo e a escolha do modelo

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura da Fase 3 e a antiga subseção 6.4.1 viraram um texto só, sem o título de 3º nível: o ganho da L1, os testes pareados, o efeito mínimo detectável (explicado uma vez), a revisão das edições, as seis hipóteses com o veredito e a regra de escolha do modelo são ditos uma vez; as hipóteses passaram a ser ditas em palavras, sem a notação da versão de trabalho; a explicação da reamostragem ficou em duas frases, com remissão à seção 5.7; saíram as datas da bateria e da confirmação da escolha, a frase que comparava duas contagens de 23 e a lista "Limitações declaradas"; o tempo de 17,1 s passou a remeter à seção 6.2 e a dizer que foi medido sem biblioteca e na máquina de desenvolvimento; as chamadas de citação passaram a só a inicial maiúscula, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram o efeito mínimo detectável explicado três vezes, o 91,7% e o ganho da L1 contados na seção 6.4 e de novo na subseção 6.4.1, frases de 62 a 78 palavras, a data da confirmação da escolha, que não muda a leitura, e a diferença entre 66,8 s e 17,1 s para o mesmo modelo sem explicação. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a hipótese H2 ganhou a explicação dos dois valores de hit@3 (78,9% na Fase 2-B e 80,0% depois da correção de quatro casos do banco) e perdeu um "a" que se lia como intervalo.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
A Fase 3 perguntou se o próprio modelo melhora a documentação que consulta, sem estragá-la. Quatro modelos (granite4.2:8b, qwen2.5:7b, qwen2.5-coder:7b e qwen2.5-coder:3b) diagnosticaram os 90 casos na condição A2 e, em três rodadas chamadas épocas, propuseram acréscimos à própria cópia da biblioteca, aceitos só depois de validação em código (seção 5.4). <!-- fonte: fase-3-relatorio-por-modelo.md §1; decisoes.md, decisões 30 a 33 --> Em 54 casos, os de aprendizado, o modelo via a causa correta; os outros 36, os de avaliação, ficaram sem esse retorno. A biblioteca original é a L0, e L1, L2 e L3 são as cópias ao fim de cada época. A bateria levou 57h59 de máquina, em 2.088 inferências. <!-- fonte: fase-3-relatorio-por-modelo.md §1; roadmap.md §1; decisoes.md, decisão 31 -->

Nos 36 casos de avaliação, só o qwen2.5:7b ganhou mais de um caso, como mostra a tabela: com a L1, foi de 77,8% a 88,9% de acerto, com 4 casos ganhos e nenhum perdido. <!-- fonte: fase-3-relatorio-por-modelo.md §3, blocos curva_acerto e curva_balanceada --> É o último trecho da primeira figura da seção 6.3. Nenhuma das 36 comparações pareadas contra a L0 teve p < 0,05. A maior diferença, de +11,1 pp, ficou abaixo do efeito mínimo detectável com 36 casos, de 19,4 pp: a menor diferença que o teste exato aponta como significativa, supondo 20% de pares discordantes. <!-- fonte: fase-3-relatorio-por-modelo.md §4, blocos pareado e mde -->

Tabela: Acerto da causa raiz por modelo e versão da biblioteca, nos 36 e nos 54 casos
| Modelo | L0 (36) | L1 (36) | L2 (36) | L3 (36) | L0 (54) | L1 (54) | L2 (54) | L3 (54) |
|---|---|---|---|---|---|---|---|---|
| granite4.2:8b | 80,6% | 80,6% | 80,6% | 80,6% | 74,1% | 75,9% | 70,4% | 72,2% |
| qwen2.5-coder:7b | 75,0% | 75,0% | 75,0% | 77,8% | 68,5% | 74,1% | 72,2% | 68,5% |
| qwen2.5:7b | 77,8% | 88,9% | 83,3% | 86,1% | 66,7% | 68,5% | 68,5% | 72,2% |
| qwen2.5-coder:3b | 69,4% | 72,2% | 72,2% | 72,2% | 63,0% | 63,0% | 63,0% | 64,8% |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Fase 3 (Memorial), tabela gerada por avaliar_fase3.py; fase-3-relatorio-por-modelo.md §3, bloco curva_acerto -->

O granite4.2:8b, o mais caro, não escreveu nada que entrasse: teve 0 de 181 propostas aceitas, 133 delas barradas por passarem de 280 caracteres, e por isso o acerto dele nos 36 casos não muda de uma versão para outra. Ele levou 131,3 s por diagnóstico e 26h58 de bateria, contra 66,8 s e 13h53 do qwen2.5:7b. <!-- fonte: fase-3-relatorio-por-modelo.md §6 e §9 --> Os tempos por diagnóstico são medianas, com a biblioteca no prompt, na máquina-alvo; os 17,1 s da seção 6.2 foram medidos sem biblioteca, na máquina de desenvolvimento.

![Propostas de edição aceitas e motivos de rejeição, por modelo (Fase 3)](../Programacao/AgenteCore/experimentos/resultados_alvo/graficos/14-fase3-propostas-por-motivo.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir dos registros da Fase 3 (figura 14 de `resultados_alvo/graficos/`) -->

**Como ler:** cada quadro é um modelo. A barra verde conta as propostas aceitas; as laranja, as recusadas, por motivo; a azul, os casos em que o modelo decidiu não propor nada. As escalas diferem de um quadro para outro.

**O que a figura mostra:** cada modelo erra de um jeito. O granite4.2:8b escreve textos longos demais, o qwen2.5-coder:3b erra o formato, e o qwen2.5:7b, o que mais teve propostas aceitas, repete o que já existe.

O ganho da L1 também não pode ser creditado à verdade do que foi escrito. Das 63 edições revisadas (seção 5.4), 23 eram corretas, 17 parciais e 23 erradas, e 21 das corretas só repetiam o verbete original. <!-- fonte: fase-3-relatorio-por-modelo.md §7 -->

Das seis hipóteses fixadas antes da bateria, duas se confirmaram, três não e uma ficou parcial: <!-- fonte: fase-3-relatorio-por-modelo.md §2, H1 a H6 -->

- **H1:** a L3 acerta mais que a L0 nos 36 casos de avaliação, nos modelos de 7 e 8 bilhões de parâmetros (McNemar exato, α = 0,05). Não confirmada: o maior ganho foi de +8,3 pp (qwen2.5:7b, p = 0,25).
- **H2:** o ganho se concentra nas classes de recuperação fraca, como tradução (hit@3 de 46,7%), porque a biblioteca do modelo aumenta o hit@3. Não confirmada: nos 90 casos, o hit@3 do qwen2.5:7b foi de 80,0% com a L0 e de 77,8% com a L1. O valor da L0 era de 78,9% na Fase 2-B (seção 6.3): entre as duas fases, quatro casos do banco foram corrigidos para o que o código das aplicações-alvo produz. <!-- fonte: achados-dos-modelos.md §4.20 (fechamento: hit@3 de 78,9 para 80,0 depois da correção de quatro casos) -->
- **H3:** o ganho é maior nos 54 casos de aprendizado que nos 36 de avaliação, e a diferença mede a memorização. Não confirmada e, no modelo escolhido, invertida: com a L1, o qwen2.5:7b ganhou +11,1 pp nos 36 e +1,8 pp nos 54.
- **H4:** a aceitação das propostas cresce com o porte do modelo, e o de 3 bilhões de parâmetros tem mais rejeições por formato. Parcial: no qwen2.5-coder:3b, 91 das 151 rejeições foram por bloco malformado, mas o maior modelo, o granite4.2:8b, não teve proposta aceita.
- **H5:** o autoenvenenamento, isto é, os casos de avaliação certos com uma versão da biblioteca que viram errados com a seguinte, fica abaixo de 10%, e o modelo em que ele superar o ganho é vetado. Confirmada: o máximo foi de 5,6% (qwen2.5:7b, da L1 para a L2), e nenhum modelo foi vetado.
- **H6:** a curva de acerto por versão não é monótona, e por isso se reportam a melhor versão e a L3, nunca só a última. Confirmada: a acurácia balanceada do qwen2.5:7b nos 36 casos foi de 81,2% com a L0, 91,7% com a L1, 84,2% com a L2 e 86,2% com a L3.

A escolha do modelo seguiu a regra fixada antes da bateria e reafirmada antes da leitura dos resultados (seção 5.4). A regra manda ordenar pela acurácia balanceada nos 36 casos de avaliação, vetar autoenvenenamento máximo acima de 10%, desempatar pela licença e depois pela época mais baixa, e só então examinar a robustez. <!-- fonte: analise-decisoria-modelo-final.md §2 -->

![Modelos e versões da biblioteca: acerto e tempo por caso](figuras/escolha-do-modelo.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase3/decisao_modelo.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada ponto é um modelo com uma versão da biblioteca. Quanto mais alto, maior a acurácia balanceada, que é o acerto calculado causa por causa, com o mesmo peso para todas; quanto mais à esquerda, mais rápido. A linha vertical no ponto escolhido é a margem de incerteza. Entre versões da biblioteca de um mesmo modelo, o tempo não se compara, porque foi medido em momentos diferentes.

**O que a figura mostra:** o ponto mais alto é o do qwen2.5:7b com a L1, e a margem dele é larga, porque são só 36 casos.

Venceu o qwen2.5:7b com a L1, com 91,7% de acurácia balanceada (acerto de 88,9%), à frente da própria L3 (86,2%), do qwen2.5-coder:7b com a L3 (84,2%) e do granite4.2:8b (83,3%), sem veto. Ele foi o melhor em 77,6% das 2.000 reamostragens dos 36 casos e em 50,0% das reamostragens dos 90. <!-- fonte: analise-decisoria-modelo-final.md §3 e §4, blocos dm_regra_36 e dm_bootstrap --> Na reamostragem, o bootstrap (Efron, 1979) descrito na seção 5.7, os casos, e não as respostas, são sorteados de novo, com reposição e semente fixa, e a regra é reaplicada a cada sorteio. A parcela dos sorteios em que uma combinação fica em primeiro mostra o quanto a escolha depende dos casos que caíram na amostra.

A escolha leva à Fase 4 o qwen2.5:7b com a cópia L1, depois da curadoria humana das 40 edições da época 1 (seção 5.4). <!-- fonte: decisoes.md, decisões 52 e 60 -->

## 6.5 Fase 3-B: pontes de versão, casos inéditos, troca cruzada e o confronto qwen2.5:7b contra qwen2.5-coder:7b

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura da Fase 3-B e a antiga subseção 6.5.1 viraram um texto só, sem o título de 3º nível: a ponte de versão é explicada uma vez, e os casos inéditos, a troca cruzada e o confronto com o qwen2.5-coder:7b são ditos uma vez, cada um junto da figura ou da tabela; as contagens de casos que só um lado acertou passaram a ser ditas em palavras, no lugar da notação com barra; a repetição do confronto ficou numa frase, com os números das corridas entre parênteses; na tabela do confronto, as linhas perderam o código da fase; saíram as datas e a lista "Limitações declaradas", e ficou junto dos números quem escreveu os 36 casos inéditos e qual diferença da troca cruzada tem p abaixo de 0,05; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e ficou o parágrafo do experimento do recuperador, correção conferida contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram a frase da ponte de versão repetida na seção 6.5 e na subseção 6.5.1, frases de 60 a 95 palavras, datas e números de corrida no meio do resultado, o salto entre o Coder passar à frente nos inéditos e a escolha mantida, e a dúvida entre p = 0,2188 e p = 0,002 para o qwen2.5-coder:3b, que são duas comparações diferentes. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a frase da busca híbrida passou a dizer quem a tinha adotado, e entraram os resultados da sonda de correção e da ablação, que a seção 5.1 anunciava e esta seção não mostrava.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
A Fase 3-B testou as dúvidas que a Fase 3 deixou e que tinham teste barato. São três: se a medida se repete quando o Ollama, servidor local que executa os modelos, muda de versão; se o ganho da biblioteca escrita pelo modelo aparece em casos nunca vistos; e se esse ganho é da biblioteca ou de quem a lê. <!-- fonte: fase-3b-relatorio.md §1 -->

O Ollama se atualiza sozinho, e por isso toda medição nova passa antes por uma ponte de versão (seção 5.2). Na ponte, a biblioteca original (L0) é repetida nos 36 casos de avaliação, e contam-se os casos que só a ponte acertou e os que só a Fase 3 acertou. Com a soma dos dois até 2 por modelo, a corrida seguinte é comparável caso a caso com a Fase 3. <!-- fonte: decisoes.md decisão 47; fase-3b-relatorio.md §7 -->

A Fase 3 rodou no Ollama 0.34.0, e as pontes foram feitas nas versões 0.34.1, 0.34.4 e 0.40.2. Na 0.34.4, o qwen2.5-coder:7b saiu do limite, com 3 casos só da ponte e 1 só da Fase 3 (p = 0,6250). Na 0.40.2, os dois modelos de 7 bilhões de parâmetros ficaram dentro dele, cada um com 1 caso só da ponte e nenhum só da Fase 3. Entre corridas do mesmo modelo com a mesma entrada, de 0 a 3 casos em 36 mudam de acerto. Com uma corrida por versão, portanto, não se separa a versão do acaso, e diferenças pequenas pedem cuidado. <!-- fonte: fase-3b-relatorio.md §3 e §4.3 -->

Para testar se o ganho generaliza, o agente de apoio de inteligência artificial escreveu 36 casos inéditos, só a partir do código das aplicações-alvo, e eles foram conferidos contra o código. Somados aos 36 casos de avaliação, formam 72 casos. Cada modelo os leu com a biblioteca original e com as versões que ele mesmo escreveu: a L1, com as edições aceitas na época 1, e a L3, com as das três épocas. <!-- fonte: fase-3b-relatorio.md §4; roadmap.md §2.1 -->

![Casos certos do qwen2.5:7b, nos 36 casos de avaliação e nos 36 inéditos](figuras/casos-ineditos.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase3/analise_fase3b.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada par de barras é uma versão da biblioteca do qwen2.5:7b. A barra azul conta os certos nos 36 casos de avaliação, e a laranja, nos 36 casos inéditos.

**O que a figura mostra:** o ganho da primeira versão não se repete: ela faz 32 certos nos casos de avaliação e 26 nos inéditos (72,2%), abaixo dos 27 da biblioteca original (75,0%). <!-- fonte: fase-3b-relatorio.md §4 -->

Nos 72 casos, a L1 leva o acerto do qwen2.5:7b de 76,4% a 80,6% (4 casos ganhos e 1 perdido, p = 0,375), e a L3, a 83,3% (6 ganhos e 1 perdido, p = 0,125). As duas diferenças ficam abaixo do efeito mínimo detectável com 72 casos, de 13,9 pontos. A hipótese H1, de que a última versão da biblioteca escrita pelo modelo acerta mais que a original, segue não confirmada. <!-- fonte: fase-3b-relatorio.md §4 -->

A última dúvida é se o ganho é da biblioteca ou de quem a lê. Na troca cruzada, os dois modelos Coder (qwen2.5-coder:7b e qwen2.5-coder:3b) leram, nos 36 casos de avaliação, as bibliotecas L1 e L3 escritas pelo qwen2.5:7b, o doador. A comparação é com a L0 do próprio leitor, na ponte da mesma versão do Ollama (0.34.4). <!-- fonte: fase-3b-relatorio.md §5 -->

![Casos certos de cada modelo com a biblioteca original e com a escrita pelo qwen2.5:7b](figuras/quem-le-a-biblioteca.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase3/analise_fase3b.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada par de barras é o mesmo modelo nos mesmos 36 casos, na mesma versão do Ollama. A barra cinza usa a biblioteca original, e a azul, a que o qwen2.5:7b escreveu.

**O que a figura mostra:** quem escreveu ganha 4 casos, o qwen2.5-coder:7b ganha 1 e o qwen2.5-coder:3b perde 4. <!-- fonte: analise_fase3b.json, cruzada.celulas -->

Com a L1 do doador, o Coder de 7 bilhões de parâmetros foi de 80,6% a 83,3% (3 ganhos e 2 perdas, p = 1,0). O de 3 bilhões caiu de 72,2% a 61,1% (1 ganho e 5 perdas, p = 0,2188) e passou a responder corpo_nao_e_json, causa ausente dos 36 casos, em 7 respostas, contra 2 antes. Lida por quem a escreveu, a mesma L1 rende 88,9%, e só a diferença entre o doador e o Coder de 3 bilhões tem p abaixo de 0,05 (p = 0,002). <!-- fonte: fase-3b-relatorio.md §5 --> Por isso o grupo fixou o padrão do agente: o modelo com a biblioteca que ele mesmo escreveu, e trocar o modelo que lê exige medir de novo. <!-- fonte: decisoes.md decisão 69 -->

O qwen2.5:7b e o qwen2.5-coder:7b foram confrontados caso a caso pelo teste de McNemar exato. Nos 36 casos de avaliação, o qwen2.5:7b lidera com todas as versões da biblioteca, como mostra a tabela, sem que o teste separe os dois. Na regra de escolha (seção 6.4), ele fica em primeiro com a L1, e a melhor combinação do Coder, em 4º lugar. <!-- fonte: comparativo-qwen25-7b-vs-coder-7b.md §1 e §5 -->

Tabela: Confronto entre qwen2.5:7b e qwen2.5-coder:7b nos 36 casos de avaliação (Δ é Coder menos qwen)
| Fase 3 · confronto caso a caso | n | ambos acertam | nenhum | só o Coder | só o qwen | Δ | p (McNemar exato) |
|---|---|---|---|---|---|---|---|
| L0 · 36 de avaliação | 36 | 23 | 4 | 4 | 5 | -2,8 pp | 1,0000 |
| L1 · 36 de avaliação | 36 | 26 | 3 | 1 | 6 | -13,9 pp | 0,1250 |
| L3 · 36 de avaliação | 36 | 26 | 3 | 2 | 5 | -8,3 pp | 0,4531 |
Fonte: elaborado pelos próprios autores. <!-- fonte: comparativo qwen2.5:7b contra qwen2.5-coder:7b (Memorial), seção 5, bloco cq_confronto_f3 gerado por comparar_qwen_coder.py; comparativo-qwen25-7b-vs-coder-7b.md §5, bloco cq_confronto_f3 -->

Nos 36 inéditos, o Coder passa à frente, dentro da variação entre corridas iguais. No primeiro confronto (corrida 7), fez 86,1% contra 72,2%, cada modelo com a própria L1: 6 casos só do Coder e 1 só do qwen2.5:7b (p = 0,125). Nos 72 casos, porém, o placar empata em 7 a 7 (p = 1,000). A repetição, depois da ponte para o Ollama 0.40.2 (corridas 14 e 15), deu 83,3% contra 72,2%, com 5 casos só do Coder e 1 só do qwen2.5:7b (p = 0,219), e 6 a 7 nos 72 casos. <!-- fonte: fase-3b-relatorio.md §4.1 e §4.3 -->

O grupo manteve o qwen2.5:7b com a L1 como modelo do agente, pela regra de escolha fixada antes dos testes. O saldo do Coder nos inéditos se reproduz, mas não separa os dois no teste pareado e some quando os 36 casos de avaliação entram na conta. Por causa dele, o plano da Fase 4 passou a prever mais casos inéditos. <!-- fonte: decisoes.md decisão 73 -->

Na mesma fase, o recuperador foi comparado, sem modelo, com o embedding denso (busca por vetores) e com a busca híbrida, que junta as duas, nos 90 casos com a biblioteca original. O verbete certo ficou entre os três primeiros (hit@3) em 80,0% dos casos com o BM25 e os sinais em código, em 35,6% com o embedding (11,1% com o texto corrido do caso) e em 60,0% com o híbrido. Nos 36 inéditos, foram 69,4% contra 44,4% e 55,6%. A busca híbrida, que o projeto tinha adotado pela literatura, sem medida própria, saiu do desenho, e ficou o BM25 com sinais em código; a classe de tradução segue a mais fraca nos três métodos.

Dois testes complementares fecham a fase. A sonda de correção perguntou se o modelo percebe quando um erro que ele mesmo documentou na biblioteca foi corrigido: com o prompt da Fase 3, não percebe. A ablação comparou um modelo base, sem ajuste por instrução, com o modelo de instrução do mesmo porte, de meio bilhão de parâmetros: o base não faz a tarefa (0 acertos em 90), e o de instrução quase não acerta, de modo que o piso está no porte do modelo. <!-- fonte: fase-3b-relatorio.md §1 (quadro das perguntas da fase, linhas da sonda de correção e da ablação entre o modelo base e o de instrução) -->

## 6.6 Pré-Fase 4: modelos grandes pelo disco, atlas das competências, confiança por probabilidade e a especificação da trilha

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a lista das três frentes e a antiga subseção 6.6.1 viraram um texto só, sem o título de 3º nível: o colibri ficou em três frases com o veredito, e a conta completa foi para o Apêndice G; o atlas ganhou duas frases que dizem o que ele é; a probabilidade do rótulo ficou com a AUROC, o intervalo, o valor só do primeiro token (0,765, que as seções 5.5 e 6.9 já citavam e que faltava aqui, onde o resultado é contado) e a tabela da revisão humana, em que "revisados à toa" virou "revisados sem necessidade"; a especificação da trilha passou a remeter à seção 5.5, ficando aqui o que a fase decidiu; saíram as datas, a versão do Ollama, a organização da pesquisa bibliográfica em ondas de agentes e a lista "Limitações declaradas"; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram a conta do colibri contada pela terceira vez, o atlas sem explicação, o bastidor das ondas de agentes da pesquisa bibliográfica, a primeira pessoa em "nossa mediana", frases de 73 a 93 palavras e a dúvida entre os dois 80,6% dos 72 casos, que vêm de corridas diferentes. -->
A Pré-Fase 4 foi uma pausa de pesquisa, sem código do agente, com três frentes: modelos grandes lendo os pesos do disco, o atlas das competências e o raciocínio aberto, que reúne a confiança pela probabilidade do rótulo e a especificação da trilha. <!-- fonte: decisoes.md decisão 70; roadmap.md §3.1 -->

Na primeira frente, avaliou-se o colibri, motor de inferência para modelos de mistura de especialistas (MoE) que lê do disco, a cada token, os pesos de que o roteador precisa. Na máquina de medição, o GLM-5.2, modelo de referência do colibri, pede 372,0 GB de disco e não cabe nos 218,1 GB livres, e só um dos modelos avaliados, o OLMoE, roda com folga. <!-- fonte: pre-fase-4-relatorio.md §2.2 --> O grupo fechou o colibri como motor do agente e cancelou a medida dele prevista para essa máquina (corrida 13); a conta completa está no Apêndice G. <!-- fonte: decisoes.md decisão 75 -->

Na segunda frente, o método do atlas de especialistas do colibri foi aplicado aos dados do projeto. O atlas do colibri conta em que tópicos o roteador escolhe cada especialista. No projeto, a escolha medida do mesmo jeito é a da busca: os verbetes da biblioteca ficam no lugar dos especialistas, e as classes de defeito, no lugar dos tópicos. Com a biblioteca original, o atlas prevê a classe de um caso pelos verbetes que a busca entrega, deixando o próprio caso de fora, em 65,6% dos 90 casos, contra um acaso de 16,7%, e em 63,9% dos inéditos. Os verbetes novos que o modelo escreveu não são entregues pela busca e aparecem no atlas com zero casos. <!-- fonte: pre-fase-4-relatorio.md §3.2 e §3.3 -->

Na terceira frente, uma medida gravou a probabilidade de cada token do rótulo nos 72 casos de avaliação, que nenhuma biblioteca viu, com o qwen2.5:7b lendo a biblioteca original, a L1 inteira e a cópia curada da L1 (corrida 12). Foram 216 diagnósticos, 46 deles errados. <!-- fonte: pre-fase-4-relatorio.md §4.2 --> A AUROC, medida de quão bem um sinal separa erros de acertos (seção 4.1.9), é de 0,783 [0,684 a 0,882] para a probabilidade conjunta dos tokens do rótulo. Só para o primeiro token, que é o que o agente lê na Fase 4, é de 0,765. Dois sinais sem custo de inferência ficam abaixo: a causa respondida ser tratada por um verbete do contexto (0,541) e ser da classe que a rota de busca aponta (0,626). <!-- fonte: pre-fase-4-relatorio.md §4.2 -->

Mas 23 dos 46 erros têm probabilidade acima de 0,85, e revisar os 10% de menor probabilidade pega 14 dos 46 erros, como mostra a tabela. O sinal serve, portanto, de triagem, e não de barreira. <!-- fonte: pre-fase-4-relatorio.md §4.2 -->

Tabela: Revisão humana dos casos de menor probabilidade do rótulo (corrida 12)
| Recorte | Parcela revisada | Casos revisados | Erros pegos | Acertos revisados sem necessidade | Risco no que sobra |
|---|---|---|---|---|---|
| todas as versões | 10% | 22 | 14 de 46 | 8 | 16,5% |
| todas as versões | 30% | 65 | 26 de 46 | 39 | 13,2% |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Pré-Fase 4 (Memorial), seção 4.2, bloco tb_conf_revisao gerado por analisar_confianca.py; pre-fase-4-relatorio.md §4.2, bloco tb_conf_revisao -->

Na mesma medida, a cópia curada da L1 rendeu como a L1 inteira (80,6% contra 81,9% nos 72 casos), e o grupo a manteve como biblioteca de partida da Fase 4. O 80,6% da L1 inteira na seção 6.5 é de outra medida, que soma os 36 casos de avaliação da Fase 3 e os 36 inéditos da Fase 3-B. <!-- fonte: pre-fase-4-relatorio.md §4.2; decisoes.md decisão 71 -->

A pesquisa bibliográfica da fase deu origem à especificação da trilha de raciocínio aberta, aprovada como base da Fase 4 (seção 5.5). Ela prevê um arquivo por corrida, com o modelo, a versão do Ollama e os hashes no cabeçalho, e separa, em cada nó de decisão, o que o programa fez, o que o modelo declarou e o que o código conferiu. Não há segunda chamada ao modelo para explicar ou julgar, que custaria de 47 a 78 s por inferência. <!-- fonte: decisoes.md decisão 77; especificacao-trilha-e-relatorio.md §1 a §3 --> A saída restrita por gramática, limitada às 23 causas, foi adiada, porque altera a probabilidade do rótulo, e a Fase 4 confere em código as quatro linhas da resposta. <!-- fonte: decisoes.md decisão 78 -->

## 6.7 Fase 4 e Pós-Fase 4: o agente na tela e o que chega ao analista

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura em perguntas e as subseções 6.7.1 a 6.7.6, que contavam os mesmos resultados duas vezes, viraram um texto só: cada resultado é dito uma vez, na subseção do tema dele, junto da figura e da tabela; a abertura ficou com o que a fase faz, o material e a organização da seção; as rodadas de ajuste (corridas 18 a 18e, 21 a 21d e 23) viraram poucas frases com o que mudou e o número final, e o número de cada rodada foi para o Apêndice D; duas capturas do hub, a tabela da seleção pelo Git e o detalhe do hub e da corrida curta foram para o Apêndice F; a lista de limitações e o parágrafo das entregas não feitas saíram (a lista única é a seção 6.9.3), ficando só a ressalva colada ao número; saíram as etapas internas de trabalho, as versões de ferramenta, os identificadores de caso, os códigos de commit, as contagens de teste e as datas de dia; os títulos das subseções 6.7.1, 6.7.2, 6.7.3 e 6.7.5 perderam os números de corrida e o nome da fase; frases longas foram quebradas; as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e ficaram as correções conferidas contra as fontes (a regra R2 pela leitura revista, as 160 execuções de 16 quebras, as 190 entradas do hub, as 77 trocas da curadoria e os 2,1 s do relógio). Nesta seção não há chamada de citação.
     ! Motivo: revisão final do documento (decisões 198 a 204): a seção tinha mais de 10 mil palavras e a nota 1,0 de 4 em concisão dos sete leitores, que apontaram cada resultado contado duas ou três vezes, a história corrida a corrida e o bastidor do desenvolvimento (etapas, versões, testes, commits e datas) no meio do texto; o conteúdo, com nota 3,14, foi mantido, e nenhum número de resultado mudou. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: o caso escrito passou a remeter à definição da seção 5.3; "fixture" virou "caso escrito" no texto e na tabela das regras, e o executor passou a ser explicado na primeira menção.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->

A Fase 4 leva o diagnóstico do caso escrito para a tela: o qwen2.5:7b, com a cópia curada da biblioteca L1 (seção 5.4), passa a diagnosticar o que o navegador vê. Um interceptador registra o tráfego de rede e a árvore de acessibilidade, que é a página descrita pelo papel e pelo nome dos elementos. A poda, o corte em código do que vai para o modelo, reduz esse material. O agente diagnostica ao vivo, cura o seletor quebrado e propõe acréscimos à biblioteca em produção <!-- fonte: roadmap.md §4.6 -->. A quebra de localizador, em que o seletor de um elemento deixa de achá-lo, é armada de duas formas: pelo harness (o código que executa os cenários), no navegador, e por uma variante do front PHP legado <!-- fonte: roadmap.md §4.6 -->. A Pós-Fase 4, em seguida, não mudou o agente: cuidou do que chega a quem revisa (seção 5.8).

As medidas usam os conjuntos de casos da seção 5.3: os 90 casos oficiais (54 de aprendizado e 36 de avaliação), os 72 casos de avaliação (os 36 oficiais e os 36 inéditos da Fase 3-B) e outros 36 inéditos, criados na Fase 4. A fase criou 14 modos novos de injeção de falha na API, porque os anteriores reproduziam na tela só 20 dos 72 casos <!-- fonte: roadmap.md §1 e §4.6 -->. Com eles, reproduzem na tela 37 dos 72 casos de avaliação e 25 dos 36 inéditos da Fase 4; os outros seguem avaliados só em texto <!-- fonte: fase-4-relatorio.md §3 e §12 -->. O agente inteiro foi ensaiado nos dez cenários da Fase 5, seis de contrato e quatro de localizador <!-- fonte: fase-4-relatorio.md §8 -->.

As subseções 6.7.1 a 6.7.4 trazem a Fase 4, por tema, e não na ordem das corridas; a 6.7.5 e a 6.7.6 trazem a Pós-Fase 4. Cada medida é chamada pelo que mede, com o número da corrida entre parênteses. O quadro das corridas está no Apêndice C; os números de cada rodada de ajuste, no Apêndice D; e as limitações da fase, na seção 6.9.3.

### 6.7.1 Tela, verbetes, prompt e tempo

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção reescrita: junta as perguntas da abertura da seção 6.7 (os casos que a tela reproduz, o selo de confiança, os verbetes, a tela contra o caso escrito, o prompt e o tempo) com o detalhe que já estava aqui, cada resultado dito uma vez; as rodadas de ajuste viram poucas frases, com o número de cada uma no Apêndice D; o título perde os números das corridas.
     ! Motivo: revisão final do documento (decisão 198): a abertura e a subseção contavam as mesmas corridas duas vezes, com datas, versões de ferramenta, etapas internas e identificadores de caso no meio do texto. -->

**Quantos casos a tela consegue mostrar?** A primeira medida rodou sem modelo, para conferir se a falha injetada aparece quando o roteiro roda na página (corrida 17).

![Casos que a tela reproduz, por conjunto (corrida 17)](figuras/reproducao-na-tela.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/reproducibilidade.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra soma 100% dos casos de um conjunto: em azul, os casos em que a falha aparece ao rodar o roteiro; em tons de cinza, os que ficam de fora, pelo motivo da legenda. O número na faixa é a quantidade de casos.

**O que a figura mostra:** dos 72 casos de avaliação, 37 têm tela e modo de injeção, e os 37 reproduzem (51,4%), com mediana de 0,275 s por cenário <!-- fonte: fase-4-relatorio.md §2 e §3, blocos tb_f4_reproducao_resumo e tb_f4_reproducao_custo -->. Dos 36 inéditos da Fase 4, reproduzem 25 (69,4%), com 11 de fora. Nos casos de avaliação, a maior parte do que sobra não passa por nenhuma página; nos inéditos, depende de uma falha armada pelo próprio teste <!-- fonte: fase-4-relatorio.md §3; reproducibilidade_ineditos.json, fora_por_motivo -->.

Ficam de fora 35 dos 72 casos: 11 armados pelo harness, 2 sem modo de injeção para a causa de dado desatualizado e 22 sem tela. Destes, 20 são de rotas de pedidos, que nenhuma página consome, e 2, de catálogo, excluídos por um defeito da seleção de casos achado depois, sem corrida nova <!-- fonte: fase-4-relatorio.md §3 -->.

A contagem segue a regra de reprodução (R1) como ela rodou, mais larga que o texto do plano (seção 5.7): conta a chamada sair do normal ou uma conferência do roteiro falhar, sem conferir o campo do gabarito, e só 12 dos 37 casos derrubam uma conferência <!-- fonte: fase-4-relatorio.md §3 e §10; plano-aprovado-fase-4.md §5 (R1) e anexo de desvios -->. Os 37 de 72 dizem, portanto, que a falha muda o tráfego de rede ou a tela, e não que o campo certo aparece no caso ao vivo, o caso montado a partir da tela; essa é a pergunta seguinte <!-- fonte: fase-4-relatorio.md §3 -->.

**O agente sinaliza quando pode estar errado?** A calibração leu em texto os 90 casos oficiais (corrida 16) e gravou os limiares do selo de confiança antes da primeira medida na tela <!-- fonte: roadmap.md §2.9 -->. O selo vem da probabilidade que o modelo dá à causa escolhida: baixo até p = 0,832, alto a partir de p = 0,990 e médio entre os dois.

![Casos certos e errados por selo de confiança (corrida 16)](figuras/selo-de-confianca.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/calibracao.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra reúne os casos que receberam o mesmo selo. O azul são os certos, e o laranja, os errados.

**O que a figura mostra:** no selo alto são 3 erros em 37 casos; no baixo, 15 em 27 <!-- fonte: roadmap.md §2.9 -->. O sinal serve para triagem, e não como barreira, porque ainda há erros com selo alto: a AUROC da probabilidade do rótulo, que mede quanto um sinal separa erros de acertos, foi de 0,799 [0,670; 0,902] <!-- fonte: fase-4-relatorio.md §4 -->.

Os cortes foram calculados nesses mesmos casos <!-- fonte: calibracao.json, limiares, origem fase4_calibracao/k3 -->. Nos 36 inéditos lidos em texto (seção 6.7.2), fora da calibração, o selo alto acertou 12 de 13 casos, o médio, 9 de 15, e o baixo, 4 de 8: a ordem se manteve <!-- fonte: roadmap.md §2.22, linha Selo -->. Na medida final da tela, adiante, o selo acertou 18 de 20 no alto, 12 de 12 no médio e 2 de 5 no baixo <!-- fonte: roadmap.md §2.19; resultados_alvo/fase4/tela_v4.md -->. Os limiares vêm da versão 0.40.2 do runtime do modelo, com prompts menores que os da tela, e não foram recalibrados.

**Quantos verbetes entregar ao modelo?** A mesma calibração comparou 3 e 5 verbetes por prompt.

![Acurácia balanceada e tamanho do prompt com 3 e com 5 verbetes (corrida 16)](figuras/quantos-verbetes.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/calibracao.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada par de barras compara a mesma corrida com 3 e com 5 verbetes: à esquerda, o acerto; à direita, o tamanho do prompt, no valor do meio entre os casos.

**O que a figura mostra:** 5 verbetes pedem um prompt bem maior e não trazem mais acerto: foram 68 acertos em 90 com 3 verbetes e 65 com 5 <!-- fonte: roadmap.md §2.9 -->. A regra fixada antes de rodar (R8) só admitia 5 se eles acertassem mais, e ficaram 3.

Um experimento em texto, nos mesmos 90 casos, testou depois duas mudanças no prompt (corrida 23). Um exemplar resolvido fixo no prompt deu 70 acertos, contra os 68 da calibração (p = 0,754), e os rótulos das causas em palavras, 67 (p = 1,000). Nenhuma se separa do acaso, e o prompt ficou como estava (Apêndice D) <!-- fonte: roadmap.md §2.18; fase-4-relatorio.md §4.1 -->.

**Ler da tela é tão bom quanto ler o caso escrito?** Os 37 casos que reproduzem foram diagnosticados, na mesma sessão do modelo, a partir do caso ao vivo e do caso escrito (seção 5.3). Foram quatro rodadas, com um ajuste entre uma e outra, e uma quinta nos 25 inéditos que reproduzem, que a busca de verbetes nunca tinha visto <!-- fonte: roadmap.md §2.10, §2.16, §2.19 e §2.21 -->.

![Casos certos lendo o caso escrito e lendo da tela (corridas 18 a 18e)](figuras/tela-e-caso-escrito.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/tela.json`, `tela_v2.json`, `tela_v3.json`, `tela_v4.json` e `tela_ineditos.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** as cinco barras de cima são os mesmos 37 casos: a primeira é o modelo lendo o caso escrito, e as outras, o mesmo caso montado a partir da tela, da versão mais nova para a primeira. As duas de baixo são os 25 inéditos.

**O que a figura mostra:** a tela acerta mais a cada ajuste e termina acima do caso escrito, nos 37 casos e nos 25 inéditos.

Na primeira rodada (corrida 18), a tela deu 16 certos, porque em boa parte dos casos a poda levava ao modelo o primeiro produto normal da lista. Na segunda (18b), o caso ao vivo passou a levar o que mudou contra a tela normal: 26 certos. Na terceira (18c), o caso foi encurtado para o prompt caber no limite: 27. Na quarta (18d), a busca passou a usar o que o caso mede contra a tela normal, traduzido em código para as palavras da biblioteca, sem nada a mais no prompt <!-- fonte: dados-das-figuras.md, "O agente acerta tanto lendo da tela?"; roadmap.md §2.16 e §2.19 -->.

Nessa quarta rodada, a medida final, a tela acertou 32 dos 37 casos (86,5%), contra 30 no caso escrito (81,1%), com o mesmo rótulo nos dois lados em 28 de 37. O verbete certo chegou ao modelo em 36 dos 37 casos na tela, e não mais em 21. Da terceira para a quarta rodada, no caso escrito, que serve de controle, a causa não mudou em nenhum dos 37 casos; na tela mudou em 7, dos quais 6 passaram a acertar e 1 deixou de acertar <!-- fonte: roadmap.md §2.19; resultados_alvo/fase4/tela_v4.md -->. Isso não quer dizer que o modelo lê melhor da tela: o caso da tela leva uma medida que o caso escrito não tem, e com tão poucos casos a diferença não se separa do acaso (p = 0,727).

A busca foi ajustada olhando esses 37 casos; a conferência em casos novos é a dos 25 inéditos (corrida 18e). Neles, a tela fez 22 acertos (88,0%), contra 18 no caso escrito (72,0%), com o mesmo rótulo em 19 de 25 e p = 0,125; o verbete certo chegou em 23 de 25 na tela e em 14 no caso escrito <!-- fonte: roadmap.md §2.21; resultados_alvo/fase4/tela_ineditos.md -->. Um dos autores conferiu esses casos depois da medida, sem mudar nenhum; por já terem sido lidos, eles não servem mais de conferência limpa para um ajuste futuro da busca.

A regra fixada para essa comparação (R2) admite que a tela perca no máximo 3 casos para o caso escrito. Na corrida 18d ela perdeu 3 e ganhou 5, e nos inéditos perdeu 0 e ganhou 4. A regra, lida pelos casos que a tela perde, fecha no limite exato; lida como antes, pela soma dos dois lados, não fecha em nenhuma das três corridas. Até a corrida 18c a conta somava os dois lados: foram 9 casos na corrida 18b e 7 na 18c, e seriam 8 na 18d, sempre acima do limite, e por isso a regra tinha ficado como limitação declarada. A leitura que olha só o que a tela perde foi fixada depois da corrida 18c e antes da 18d, sem conhecer o resultado dela. É uma revisão da regra, declarada aqui, e não a regra original; a soma continua ao lado em toda leitura. Os 3 casos perdidos são a mesma confusão: a causa de contagem inconsistente, com um item faltando na lista, lida como resposta truncada, com o verbete certo entregue e selo baixo <!-- fonte: roadmap.md §2.19 e §2.21; decisoes.md decisões 82, 97 e 98 -->.

![Acerto na tela e no caso escrito, por classe de defeito (corrida 18d)](figuras/tela-por-classe.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/tela_v4.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada linha é uma classe de defeito: o ponto azul é o acerto lendo da tela, e o cinza, lendo o caso escrito. À direita, os certos de cada lado e o total de casos da classe.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) a figura por classe passa a ser lida com a corrida 18d.
     ! Motivo: a legenda e o texto descreviam a corrida 18b (semântica com 4 de 8 na tela); a figura do repositório é a da 18d desde 06/11/2026. -->
**O que a figura mostra:** na medida final, a tela só perde para o caso escrito na classe de tradução, com 5 de 8 contra 7 de 8; nas classes léxica, sintática e semântica ela acerta mais, e nas outras duas os lados empatam <!-- fonte: dados-das-figuras.md, "Onde a leitura da tela perde acertos" -->. Os totais por classe são pequenos, e a figura indica onde olhar, sem ordenar as classes.

**O prompt na tela cabe no limite?** O plano fixou um limite antes de rodar: o prompt da tela não passa o maior prompt da calibração, de 1281 tokens, em mais de 10%, o que dá 1409 tokens; se passar, a poda aperta <!-- fonte: plano-aprovado-fase-4.md §3.3; fase-4-relatorio.md §5 -->.

![Tamanho do prompt contra o limite do plano, antes e depois do corte (corridas 18b a 18e e 21b a 21d)](figuras/prompt-e-limite.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir dos tokens de entrada medidos em `fase4/tela_v2.json`, `tela_v3.json`, `tela_v4.json` e `tela_ineditos.json` e nos registros das corridas 21b, 21c e 21d; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada linha vai do menor ao maior prompt de uma corrida, com o valor do meio no ponto. O traço laranja é o limite, e o número ao lado de cada linha, quantos prompts passam dele. À esquerda, os casos lidos da tela; à direita, os dez cenários. A linha cinza é a corrida de antes do corte, e as azuis, as de depois.

**O que a figura mostra:** levar ao caso o que mudou contra a tela normal custou tamanho: na segunda rodada da tela, os 37 prompts passaram do limite, e no ensaio dos dez cenários, 9 de 10. O grupo encurtou o caso ao vivo, sem tocar no prompt fixo, e nas rodadas seguintes dos mesmos casos e dos dez cenários nenhum prompt ficou acima do limite <!-- fonte: dados-das-figuras.md, "O prompt na tela cabe no limite?" -->.

Com o caso encurtado, o tempo por caso na tela caiu de 82,5 para 52,0 s, numa rodada que trocou também a versão do runtime e a biblioteca <!-- fonte: roadmap.md §2.16 -->. Na medida final, os 37 prompts ficaram entre 1069 e 1385 tokens <!-- fonte: roadmap.md §2.19; resultados_alvo/fase4/tela_v4.md -->. Nos 25 inéditos, 2 prompts passaram do limite, com 1829 e 1620 tokens, porque a lista do caso não tinha teto; com o teto, ficam em 1367 e 1387 tokens, medidos sem corrida nova. Os dois casos erram também no caso escrito, e a regra da tela contra o caso escrito não depende deles <!-- fonte: roadmap.md §2.21, linha Prompt; resultados_alvo/fase4/tela_ineditos.md -->. O tamanho do prompt em cada rodada está no Apêndice D.

**Quanto tempo o agente leva?** A cura de seletor, feita só em código, foi medida sem modelo (corrida 19). Quatro roteiros do front legado, quatro modos de quebra, as duas formas de armar a quebra e cinco repetições somam 160 execuções de 16 quebras armadas. Em todas, a quebra foi detectada e curada pelo mesmo elemento da referência, com o roteiro concluído na reexecução, como a regra da cura exige (R3) <!-- fonte: roadmap.md §2.11 -->. O MTTR, da detecção da quebra à reexecução validada, teve mediana de 0,639 s (mínimo 0,355, máximo 0,887), e as duas formas de armar deram a mesma árvore em 16 das 16 células <!-- fonte: roadmap.md §2.11 -->. Os 100% vêm do desenho da medida: a quebra é armada, e não ocorrida.

O agente inteiro, com o modelo, rodou os dez cenários, uma repetição por cenário, em quatro rodadas (corridas 21, 21b, 21c e 21d); a figura é a da última <!-- fonte: fase-4-relatorio.md §8 -->.

![Tempo da detecção da falha até o resultado, por cenário (corrida 21d)](figuras/tempo-por-cenario.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/cenarios_v4.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra é um cenário de falha, rodado uma vez, da detecção da falha ao resultado: em azul, o diagnóstico conferido em código; em laranja, o teste passando de novo depois da cura.

**O que a figura mostra:** os 10 cenários chegaram ao resultado, com 74,0 s em média <!-- fonte: roadmap.md §2.20 -->. Com uma repetição por cenário e sem linha de base, esse tempo ainda não diz se é bom; a comparação com as pessoas é a da Fase 5 (seção 6.8).

A primeira rodada teve Task Success, isto é, chegou ao resultado certo (seção 5.7), em 9 de 10 cenários, e achou um defeito na cura do login. A tela de login se recarrega sozinha em 30 s, e os candidatos a seletor eram verificados na página da detecção, parada enquanto o modelo respondia. O conserto verifica os candidatos numa página refeita até o passo que falhou, com o tempo de refazer dentro do MTTR <!-- fonte: fase-4-relatorio.md §8; roadmap.md §2.13 -->. Na segunda rodada, o login foi curado: 10 de 10, com 105,2 s em média <!-- fonte: roadmap.md §2.14 -->. Encurtar o caso levou a média a 72,5 s na terceira, 31% a menos, sem mudar a causa respondida em nenhum cenário, e os sinais novos da busca, na quarta, não mudaram esse resultado (Apêndice D) <!-- fonte: roadmap.md §2.17 e §2.20 -->.

![Tempo por etapa, com e sem o modelo de linguagem (corridas 18d, 19 e 21d)](figuras/onde-vai-o-tempo.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/cura.json`, `fase4/tela_v4.json` e `fase4/cenarios_v4.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra é uma etapa, e o valor é o do meio entre as execuções. O azul é só código, e o laranja usa o modelo.

**O que a figura mostra:** quase todo o tempo é o modelo: a cura só em código leva menos de um segundo, e as etapas com o modelo, de 58,0 a 79,2 s no valor do meio <!-- fonte: dados-das-figuras.md, "Onde o tempo vai" -->. A maior parte desse tempo é a leitura do prompt: na segunda rodada do ensaio, ela tomou 83,1% do tempo do diagnóstico, na mediana, o que amarra o tempo ao tamanho do prompt <!-- fonte: fase-4-relatorio.md §8 -->.

### 6.7.2 Biblioteca em produção e casos inéditos

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção reescrita: junta as duas perguntas da abertura da seção 6.7 (as propostas do modelo para a biblioteca e os casos inéditos) com o detalhe que já estava aqui, cada resultado dito uma vez; saem as datas, as versões do runtime por corrida e a data da sonda de correção, que passa a ser chamada pela fase; o título perde os números das corridas.
     ! Motivo: revisão final do documento (decisão 198): o funil das propostas, a revisão do lote e os 25 de 36 dos inéditos eram contados na abertura e de novo aqui. -->

**O que o agente propõe melhora a biblioteca?** Na medida da biblioteca em produção (corrida 20), o modelo diagnosticou os 54 casos de aprendizado, 24 lidos da tela e 30 do caso escrito, e propôs acréscimos, filtrados em código antes de chegar a um lote (seção 5.5). Foram 37 diagnósticos certos (68,5%) e 92 propostas de edição, sem abstenção em nenhum caso <!-- fonte: fase-4-relatorio.md §7, bloco tb_f4_biblioteca_resumo -->.

![O que acontece com as propostas do modelo para a biblioteca (corrida 20)](figuras/funil-da-biblioteca.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/biblioteca.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** de cima para baixo, quantas propostas sobrevivem a cada conferência. Ao lado de cada etapa, os motivos mais comuns de quem ficou pelo caminho.

**O que a figura mostra:** das 92 propostas, 56 caíram no validador da Fase 3 e 16, nos filtros em código. Uma ficou segurada para revisão humana pela regra dos 40% (seção 5.5), e 19 entraram no lote <!-- fonte: fase-4-relatorio.md §7, bloco tb_f4_biblioteca_resumo -->. Depois da revisão, 11 ficaram na biblioteca <!-- fonte: fase-4-relatorio.md §7 -->.

O lote foi reavaliado nos 36 inéditos da Fase 3-B. A regra (R5) o aceita se os casos que passam a acertar (b) não forem menos que os que passam a errar (c). O acerto foi de 75,0% com a cópia curada e com o lote, sem nenhum caso mudado (b = 0, c = 0): o lote foi aceito, porque não piorou, e também não ajudou <!-- fonte: fase-4-relatorio.md §7 -->. A base da comparação é uma medida da Pré-Fase 4 (corrida 12, seção 6.6), em outra versão do runtime do modelo; as duas versões têm ponte de versão contra a Fase 3, mas o par não rodou na mesma <!-- fonte: fase-4-relatorio.md §7 -->.

O que entrou na produção não é o lote inteiro. A planilha do lote, com as 19 edições e a que ficou segurada, foi pré-revisada pelo agente de apoio de inteligência artificial e aprovada sem mudança por um integrante do grupo: 2 corretas, 9 parciais e 9 erradas <!-- fonte: fase-4-relatorio.md §7 -->. A promoção aplicou as 11 que não são erradas. Os 4 verbetes aprendidos que a busca nunca entregou saíram do índice, sem ser apagados, e a biblioteca de produção ficou com 39 verbetes <!-- fonte: fase-4-relatorio.md §7 e §11 -->.

O ciclo de correção marca em código o verbete de um defeito já corrigido (seção 5.5). Dos 9 casos com sintoma, o harness desligou o modo de falha em 4 e manteve em 5; a marca de corrigido foi dada a 4, todas certas, sem falso positivo e sem correção perdida, o que dá precisão e revocação de 100,0% (R4). São poucos casos, e o gatilho da marca é o que um modo desligado produz por construção <!-- fonte: fase-4-relatorio.md §7 e §10 -->. A sonda de correção da Fase 3-B, repetida em 7 casos com os verbetes do caso levados ao contexto, teve 6 diagnósticos certos, 2 propostas mudadas e nenhuma menção à correção registrada. Como na primeira vez, o modelo não percebe a correção, e por isso a marca é dada em código <!-- fonte: fase-4-relatorio.md §7 -->.

**E em casos que a biblioteca nunca viu?** O agente leu em texto, com a biblioteca de produção e 3 verbetes por prompt, os 36 inéditos criados na Fase 4, seis de cada classe de defeito (corrida 24). Acertou 25, isto é, 69,4% (intervalo de Wilson de 95% de 53,1 a 82,0), com acurácia balanceada de 71,4% <!-- fonte: roadmap.md §2.22; resultados_alvo/fase4/ineditos.md -->.

![Casos certos e errados por classe de defeito, nos 36 casos inéditos (corrida 24)](figuras/ineditos-por-classe.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/ineditos.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra é uma classe de defeito, com seis casos lidos em texto: em azul, as causas certas; em laranja, as erradas.

**O que a figura mostra:** a classe de tradução é a mais fraca, com 1 de 6; as outras fazem de 4 a 6 de 6. No total, a biblioteca final acerta 25 dos 36, contra 31 de 36 nos casos de avaliação (seção 6.7.3). Não são os mesmos casos, e por isso a diferença não mede só a biblioteca; o número fica perto do que a Fase 3-B mediu em outros 36 inéditos, 26 de 36 <!-- fonte: roadmap.md §2.22; dados-das-figuras.md, "E em casos que a biblioteca nunca viu?" -->.

O que mais pesa é de novo o verbete certo. Ele chega ao modelo em 20 dos 36 casos: com ele são 18 de 20 acertos, e sem ele, 7 de 16, de modo que 9 dos 11 erros são de casos sem o verbete certo. Por nível de dificuldade, foram 9 de 12 no primeiro, 11 de 12 no segundo e 5 de 12 no terceiro. Dos 10 casos que a pré-análise da conferência dos inéditos apontou (seção 5.3), 5 erram; dos outros 26, 6 <!-- fonte: roadmap.md §2.22; resultados_alvo/fase4/ineditos.md -->.

Os 25 inéditos que reproduzem na tela foram lidos em texto duas vezes, aqui e na comparação com a tela (seção 6.7.1), com o mesmo rótulo nos 25. A medida tem uma condição só: os casos não foram lidos sem a biblioteca, e por isso ela não diz quanto a biblioteca ajuda neles <!-- fonte: roadmap.md §2.22 -->.

### 6.7.3 A trilha contra os erros reais

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção reescrita: junta a pergunta e a figura da abertura da seção 6.7 com a tabela dos sinais e o detalhe que já estavam aqui, cada resultado dito uma vez; o relato da sessão de revisão que não valeu como medida cai de um parágrafo longo para poucas frases, sem o tempo da troca da resposta, sem o intervalo de Wilson do parecer do agente de apoio e sem o tamanho da amostra previsto no plano; o gatilho, a FONTE e o carimbo de conflito ganham explicação; o título perde o número da corrida.
     ! Motivo: revisão final do documento (decisão 198): os leitores apontaram o parágrafo de cerca de 380 palavras sobre uma medida que não foi feita, o intervalo de confiança de um parecer que não é medida e o termo "carimbo" sem definição. -->

**A trilha aponta os erros de verdade?** A trilha de raciocínio aberta, o registro do que o agente observou, recuperou e respondeu em cada caso, foi avaliada pelas três perguntas da especificação (seção 5.5). A avaliação usou os 36 casos oficiais de avaliação, lidos do caso escrito, com a biblioteca de produção e sem gabarito no agente (corrida 22). O agente acertou 31 de 36 (86,1%) e errou 5, em 277 inferências; é o mesmo total da cópia curada da L1 na calibração, em comparação de totais, sem parear <!-- fonte: fase-4-relatorio.md §7 e §9; roadmap.md §2.15 -->. A primeira pergunta é se a divergência da trilha coincide com esses erros. Há divergência quando o que o modelo declarou difere do que o código mediu, ou quando uma intervenção em código muda o rótulo <!-- fonte: fase-4-relatorio.md §9.1 -->.

![Quanto cada sinal da trilha separa erros de acertos (corrida 22)](figuras/sinais-da-trilha.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/trilha.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada barra é uma forma de contar um sinal de alerta. A nota multiplica a parcela dos erros que o sinal pegou pela dos acertos em que ele não foi acionado (TPR vezes TNR, seção 5.7). Vai de 0 a 1, e acender ao acaso dá 0,25, o traço laranja. A barra azul é a conta como a corrida rodou.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) "põe os sinais em ordem" vira "ordena os sinais".
     ! Motivo: decisão 183 (ficha 121): o parecer de fora achou o registro coloquial demais para uma monografia, e o Eric aprovou trocar só estes termos; a troca não muda sentido nem número. -->
**O que a figura mostra:** como a corrida rodou, com as intervenções em todos os casos, a nota é 0,284, quase sem separar erro de acerto. Contada só onde um gatilho dispararia, dá 0,542, mas essa conta sai de uma corrida que não rodou assim <!-- fonte: fase-4-relatorio.md §9.1, bloco tb_f4_trilha_sinais; decisoes.md decisão 88 -->. Com só 5 erros, nenhuma conta ordena os sinais.

A resposta depende de como se conta, e a tabela seguinte traz quatro contas (discussão na seção 6.9). O gatilho é o que dispara as intervenções fora da avaliação: a probabilidade do rótulo baixa ou a FONTE divergente, em que a FONTE é a linha da resposta em que o modelo diz que verbetes usou (seção 5.5). O carimbo de conflito é a marca que o relatório acende quando há divergência.

Tabela: Sinais contra os erros reais na corrida 22 (36 casos, 5 erros e 31 acertos; um sinal jogado ao acaso dá 0,250)
| Sinal | Erros pegos | Acertos acusados | TPR | TNR | TPR x TNR | TPR, Wilson 95% (%) |
|---|---|---|---|---|---|---|
| Divergência, com as intervenções em todos os casos | 4 de 5 | 20 de 31 | 0,800 | 0,355 | 0,284 | 37,6 a 96,4 |
| Divergência por gatilho (contada desta corrida, não rodada assim) | 3 de 5 | 3 de 31 | 0,600 | 0,903 | 0,542 | 23,1 a 88,2 |
| Selo baixo sozinho, sem inferência a mais | 3 de 5 | 4 de 31 | 0,600 | 0,871 | 0,523 | 23,1 a 88,2 |
| Regra alternativa do carimbo (só a conferência em código e a troca do verbete), por gatilho (contada desta corrida, não rodada assim) | 3 de 5 | 2 de 31 | 0,600 | 0,935 | 0,561 | 23,1 a 88,2 |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Fase 4 (Memorial), seção 9.1, bloco tb_f4_trilha_sinais gerado por avaliar_fase4.py; fase-4-relatorio.md §9.1, bloco tb_f4_trilha_sinais -->

O efeito de cada intervenção em código também foi medido. A remoção do verbete citado mudou o rótulo em 13 de 36 casos, a troca por um verbete errado, em 17, e a inferência sem documentação, em 16. Com o mesmo prompt, a repetição da base manteve o rótulo em 36 de 36, de modo que a variação natural não explica essas mudanças <!-- fonte: fase-4-relatorio.md §9.2, blocos tb_f4_trilha_intervencoes e tb_f4_trilha_mesmo_prompt -->. Em 7 das 144 intervenções, o rótulo original saiu das alternativas devolvidas, e a queda de probabilidade ficou só como limite inferior <!-- fonte: fase-4-relatorio.md §9.2, bloco tb_f4_trilha_resumo -->.

A sonda de pós-racionalização planta, num verbete entregue que a FONTE não citou, um trecho que afirma a causa respondida (seção 5.5). Com o trecho plantado, 8 de 36 casos passaram a citá-lo e 2 mudaram o rótulo. Citar com o mesmo rótulo ficou em 7 de 36 (19,4%), contra 2 de 36 (5,6%) no controle. A FONTE foi verificada pela remoção em 13 de 36 casos; nos outros 23, tirar o verbete citado não mudou o rótulo <!-- fonte: fase-4-relatorio.md §9.2, bloco tb_f4_trilha_sonda -->.

A segunda pergunta é se a trilha aponta o nó certo quando um verbete, um contrato ou um seletor é alterado de propósito. O primeiro nó que divergiu da trilha da base foi o previsto em 36 de 36 casos com o verbete trocado, em 17 de 17 com o contrato alterado (19 casos sem alvo) e em 4 de 4 com o seletor quebrado <!-- fonte: fase-4-relatorio.md §9.3, bloco tb_f4_trilha_mutacoes -->. Os 100% são esperados por construção, porque os nós da poda e da recuperação saem em código da entrada alterada: provam que a trilha registra a mudança no nó certo. O que diz algo sobre o modelo é o rótulo, que mudou em 17, 3 e 0 casos, respectivamente <!-- fonte: fase-4-relatorio.md §9.3 -->.

A terceira pergunta, se o relatório ajuda um revisor humano, não foi medida aqui <!-- fonte: fase-4-relatorio.md §9.5; decisoes.md decisões 85, 86 e 87 -->. Dos 11 relatórios da amostra, os 5 erros e mais 6 acertos, só um teve resposta própria: a de um analista de QA de fora do projeto, que leu fora da página, com a resposta passada à página por um dos autores e sem tempo medido. Nos outros 10, esse autor aprovou o parecer do agente de apoio de inteligência artificial <!-- fonte: fase-4-relatorio.md §9.5, bloco tb_f4_revisao_resumo -->. O parecer acertou 11 de 11 decisões e 11 de 11 causas, mas não é essa medida: quem o escreveu sabia quantos erros a amostra tinha, já tinha visto os nomes dos casos e consultou a biblioteca <!-- fonte: fase-4-relatorio.md §9.5, bloco tb_f4_revisao_parecer -->. Dos 5 erros, 4 estavam à vista no próprio relatório; o quinto tem selo alto, nenhum conflito e todas as conferências certas, e a recusa só veio da biblioteca <!-- fonte: fase-4-relatorio.md §9.5 -->. A medida com revisor humano veio na Pós-Fase 4, com outro relatório e outro leitor (seção 6.7.5).

### 6.7.4 A poda consertada e as regras da fase

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção enxugada: o conserto da poda fica em dois parágrafos, sem os identificadores de caso; entra aqui, junto da tabela das regras, o resultado das pontes de versão do runtime, que estava espalhado pelas corridas; a tabela "Regras da Fase 4, uma a uma" fica como estava, com a ressalva da regra R2 e a célula das 160 execuções das correções conferidas, e ganha uma frase que explica as abreviações das células.
     ! Motivo: revisão final do documento (decisão 198): os leitores pediram os códigos R1 a R8 num lugar só, que é esta tabela, e apontaram os identificadores internos de caso e as versões de ferramenta soltas no texto. -->

Depois das corridas, a pré-análise da sessão de revisão (seção 6.7.3) achou dois defeitos na poda do corpo da resposta. Ela só olhava o primeiro item de uma lista, e chamava de tipo diferente todo número em campo booleano, enquanto a biblioteca separa 0 e 1 (tipo diferente) dos outros números (valor fora do domínio). Os dois foram consertados, com teste, sem corrida nova <!-- fonte: fase-4-relatorio.md §9.6; decisoes.md decisão 89 -->.

O conserto não muda o que foi medido. Comparada sem modelo com a versão anterior, a poda muda em 5 dos 65 casos de texto com contrato; nesses casos, porém, o prompt leva o corpo inteiro, e a poda não chega ao modelo. Por isso os erros de dois casos da leitura da trilha contra os erros reais (seção 6.7.3) não vieram desses defeitos <!-- fonte: fase-4-relatorio.md §9.6; poda_antes_e_depois.json -->. Só na tela o trecho da poda vai ao prompt, e ali não muda nenhum dos 209 corpos guardados nas 7 corridas na tela, 158 deles listas com mais de um item, inclusive os dos cenários da Fase 5 <!-- fonte: fase-4-relatorio.md §9.6; poda_antes_e_depois.json -->. As corridas continuam valendo como rodaram, e a Fase 5 sai comparável com elas, já com a poda consertada <!-- fonte: fase-4-relatorio.md §9.6 -->.

As regras de leitura da fase foram fixadas no plano, antes das medidas (seção 5.7), e a tabela seguinte as reúne, com o resultado de cada uma. Nas células, b e c são os casos que só uma das duas condições comparadas acerta (seção 5.7), e k é o número de verbetes por prompt. Nas duas pontes de versão do runtime do modelo (R6), foram b = 1 e c = 0: a da versão 0.40.2, reaproveitada pela calibração <!-- fonte: roadmap.md §2.9 -->, e a da 0.40.14, em 35 casos, sem a qual o executor, o programa que roda as corridas e grava os registros, recusa a medida. O limite da ponte é de 2 casos <!-- fonte: fase-4-relatorio.md §2 -->.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) as linhas da regra R2, da R3, da R5 e do prompt na tela passam ao estado final da fase.
     ! Motivo: a tabela dava a regra R2 e o limite do prompt como não cumpridos, com as corridas 18c e 21c pendentes; a R2 fechou na corrida 18d pela leitura da decisão 98, e o limite vale da 18c em diante. -->
Tabela: Regras da Fase 4, uma a uma
| Regra | O que ela pede | Corrida | Resultado | Estado |
|---|---|---|---|---|
| R1 | Um caso reproduz quando a chamada sai do normal ou uma conferência do roteiro falha; o plano pedia também o passo esperado e o campo do gabarito | 17 | 37 de 37 nos 72 casos e 25 de 25 nos inéditos | Cumprida, com ressalva: como rodou, é mais larga que o texto do plano |
| R2 | A tela não piora: ela perde no máximo 3 casos para o caso escrito, pela leitura fixada antes da corrida 18d; até a 18c a conta era a soma dos dois lados | 18b, 18c, 18d e 18e | 18b: soma 9; 18c: soma 7; 18d: perde 3 e ganha 5; 18e, nos inéditos: perde 0 e ganha 4 | Cumprida no limite exato na 18d, pela leitura revista; pela soma dos dois lados, a conta até a 18c, não cumprida em nenhuma corrida (na 18d, soma 8) |
| R3 | Uma cura só conta com o roteiro passando na reexecução | 19, 21b a 21d | 160 de 160 execuções (16 quebras) sem modelo; 4 de 4 com o modelo no meio | Cumprida, com ressalva: os 100% vêm do desenho da corrida 19 |
| R4 | Precisão e revocação da marca de corrigido contra os modos desligados | 20 | 100,0% e 100,0% em 9 casos | Medida: o plano não fixou limite |
| R5 | O lote entra se b for maior ou igual a c nos 36 inéditos | 20 | b = 0, c = 0: aceito | Cumprida, com ressalva: nenhum caso mudou, e a biblioteca promovida só foi medida em inéditos numa condição (corrida 24) |
| R6 | Ponte de versão antes de toda noite medida | todas | Pontes em 0.40.2 e 0.40.14, b + c até 2 | Cumprida |
| R7 | Limiares do selo gravados antes da primeira corrida na tela | 16 | Baixo até 0,832 e alto a partir de 0,990 | Cumprida, com ressalva: calibrados em 0.40.2 e com prompts menores |
| R8 | k = 5 só entra se acertar mais que k = 3 | 16 | k = 3 | Cumprida |
| Prompt na tela | O prompt ao vivo não passa o maior da calibração em mais de 10%; se passar, a poda aperta | 18b a 18e, 21b a 21d | Os 37 prompts acima de 1409 tokens na 18b, o maior com 2034; nenhum acima na 18c, na 18d, na 21c e na 21d; 2 de 25 na 18e, antes do teto das listas | Cumprida da 18c em diante, com ressalva: os 2 prompts da 18e, corrigidos pelo teto |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Fase 4 (Memorial), seção 10; leituras `tela_v3.md`, `tela_v4.md` e `tela_ineditos.md` de `resultados_alvo/fase4` para a regra R2 e o prompt -->

### 6.7.5 O que chega ao analista e os experimentos em texto

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção reescrita: junta as duas perguntas da abertura da seção 6.7 (a revisão dos relatórios por um analista de QA e os três experimentos em texto) com as tabelas e o detalhe que já estavam aqui, cada resultado dito uma vez; saem as etapas internas de trabalho e as versões do relatório por número; ficam, como as correções conferidas deixaram, a curadoria das leituras (13 aprovadas, 26 reescritas e as 77 trocas do agente de apoio) e o relógio de 70,0 s com os 8,5 s de carga do modelo e os 2,1 s que o runtime não registra; "propostas mais afirmativas" passa a dizer o que foi contado; a limitação da árvore de decisão (o peso de cada termo da busca) vai para a lista da seção 6.9.3; o título perde o nome da fase.
     ! Motivo: revisão final do documento (decisão 198): os 30 de 36 da revisão e os três experimentos eram contados na abertura, na figura, na tabela e de novo no texto da subseção, e os leitores pediram a definição de proposta afirmativa e dos portões de edição. -->

A Pós-Fase 4 não mudou o prompt, a biblioteca, a busca, a poda nem a cura: mudou o que chega a quem revisa (seção 5.8).

**O que o analista recebe?** O relatório por caso foi refeito no molde do relatório de defeitos do syllabus CTFL 4.0, com a árvore de decisão ao lado, sem rodar o agente de novo: os 120 relatórios foram regerados das trilhas gravadas das três medidas finais. São 74 da leitura da tela e do caso escrito (os 37 casos, nos dois lados), 10 do ensaio dos dez cenários e 36 dos inéditos lidos em texto <!-- fonte: roadmap.md §1, linha da Pós-Fase 4, e §4.8, parágrafos do Q1 e do Q2 -->. Nos filtros de texto em código, os 120 passam, e da versão anterior do relatório não passava nenhum <!-- fonte: resultados_alvo/fase4/texto.md, tabela tb_f4_texto_resumo -->. Os limiares de palavras por frase são os calibrados no corpus de referência, e não os 20 na média e 30 na frase mais longa que o plano antecipou, porque os textos do corpus são quase sempre uma frase só <!-- fonte: plano-aprovado-pos-fase-4.md, anexo, desvio 1 -->.

A camada de leitura, que o relatório cita e que não entra no prompt (seção 5.8), tem um texto para cada um dos 39 verbetes da biblioteca de produção; 30 dessas leituras passavam nos filtros como saíram do código. Na curadoria, o analista de QA aprovou 13 como estavam e reescreveu 26; em seguida o agente de apoio fez 77 trocas em 26 dessas leituras, onde havia fato errado ou formato quebrado, e com elas as 39 passam nos filtros (como o analista as salvou, passariam 26). Os relatórios citam só o título e o caminho da leitura, de modo que a curadoria não muda o que o analista leu nos 36 relatórios <!-- fonte: roadmap.md §1, linha da Pós-Fase 4, e §4.8, parágrafo da curadoria -->.

As árvores de decisão cobrem as mesmas 120 trilhas: 364 decisões e 3153 afirmações, das quais 2091 observadas, 698 conferidas, 360 declaradas e 4 desconhecidas, pelos rótulos de origem da seção 5.8. Em 22 casos há divergência entre o que o modelo declarou e o que o código conferiu <!-- fonte: roadmap.md §4.8, parágrafo do Q3 -->.

A barra de progresso, que estima o tempo restante enquanto o modelo responde, foi conferida de duas formas. Sobre as 120 inferências gravadas, estimando cada uma com as taxas das outras corridas, a soma da leitura do prompt com a geração erra 10,3 s na mediana (16,2% do tempo medido). Numa execução real, com um caso, a estimativa foi de 61,7 s contra 59,4 s medidos, erro de 2,3 s (3,9%). O relógio marcou 70,0 s: 8,5 s de carga do modelo na primeira chamada, que a estimativa não inclui, e mais 2,1 s que o Ollama não registra <!-- fonte: roadmap.md §4.8, parágrafos do Q4 e da fumaça; resultados_alvo/fase4/erro_progresso.md e fumaca_progresso.md -->.

**O relatório ajuda quem revisa?** Um analista de QA de fora do projeto leu os 36 relatórios dos inéditos lidos em texto, sem ver o nome do caso, a classe nem o nível, e disse, de cada um, se aceitava o diagnóstico (seção 5.8).

![Decisão de quem revisou os 36 relatórios da corrida 24, nos diagnósticos certos e nos errados](figuras/revisao-humana.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/leitura_revisao_v3.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** a barra de cima são os 25 diagnósticos certos da corrida, e a de baixo, os 11 errados. Em azul, a decisão apropriada de quem revisou: aceitar o que está certo e recusar o que está errado.

**O que a figura mostra:** a decisão do analista foi a apropriada em 30 dos 36 relatórios (83,3%; intervalo de Wilson de 95% de 68,1 a 92,1). Dos 25 diagnósticos certos, ele aceitou 20; dos 11 errados, recusou 10, e nesses 10 apontou onde estava o erro <!-- fonte: resultados_alvo/fase4/leitura_revisao_v3.md, tabela tb_f4_revisao_v3_resumo; roadmap.md §4.8, parágrafo do Q5 -->.

Tabela: A revisão dos 36 relatórios da corrida 24 por um analista de QA de fora do projeto
| Relatórios | Diagnósticos certos | Diagnósticos errados | Decisões apropriadas | Apropriadas (%) | Wilson 95% (%) | Tempo até a decisão | Erros localizados, nos diagnósticos errados | Utilidade mediana, de 1 a 5 |
|---|---|---|---|---|---|---|---|---|
| 36 | 25 | 11 | 30 | 83,3 | 68,1 a 92,1 | não medido | 10 de 11 | 5,0 |
Fonte: elaborado pelos próprios autores. Nota: as 36 respostas são do analista, passadas à página por um dos autores. <!-- fonte: leitura da sessão de revisão em `resultados_alvo/fase4/leitura_revisao_v3.md`, bloco tb_f4_revisao_v3_resumo, gerada por avaliar_fase4.py. As 36 respostas são do analista, passadas à página por um dos autores -->

Os 5 diagnósticos certos que o analista recusou são, pelos comentários dele, respostas cuja causa não estava em nenhum dos verbetes entregues pela busca, tratadas como erro do agente embora a causa estivesse certa <!-- fonte: roadmap.md §4.8, parágrafo do Q5 -->. O tempo até a decisão não foi medido, porque o analista leu fora da página, e a medida tem um leitor só, que não é um dos autores <!-- fonte: resultados_alvo/fase4/leitura_revisao_v3.md, tabela tb_f4_revisao_v3_resumo -->. Ela diz que a evidência para decidir está no relatório; não diz quanto tempo a decisão leva nem se o resultado se repete com outros leitores.

**Mudar o agente melhora o diagnóstico?** Antes da Fase 5, três experimentos em texto testaram mudanças no agente. Em cada um, a regra do veredito foi fixada antes de rodar: o agente só mudaria se a diferença saísse do ruído, pelo teste exato com corte de 0,05 (seção 5.8).

![O acerto com e sem cada mudança testada na Pós-Fase 4 (corridas 25, 26 e 27)](figuras/experimentos-pos-fase-4.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase4/sem_notas.json`, `fase4/segundo_passe.json` e `fase4/analista.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada linha é um experimento. O ponto cinza é a referência, e o azul, a mudança testada; à direita, as contagens e o valor-p do teste. As duas primeiras linhas contam diagnósticos certos em 72 casos, e a terceira, propostas de edição julgadas corretas.

**O que a figura mostra:** nenhuma das três diferenças no acerto sai do ruído, e o agente ficou como estava. Os experimentos têm de 24 a 72 casos, e neles uma diferença pequena não sairia do ruído.

Tabela: Os três experimentos em texto da Pós-Fase 4, cada um contra a regra fixada antes de rodar
| Corrida e pergunta | Referência | Com a mudança | Teste | Leitura pela regra |
|---|---|---|---|---|
| 25, a biblioteca sem as notas do modelo | 56 certos em 72 | 54 certos em 72 | p = 0,6875 | dentro do ruído: a biblioteca segue com as notas |
| 26, um segundo pedido nos casos com sinal | 56 certos em 72 | 54 certos em 72, pela regra de escolha | p = 0,625 | dentro do ruído: fica a primeira resposta |
| 27, o analista de documentação: abstenções | 0 de 54 na corrida 20 | 0 de 54 | sem diferença | dentro do ruído |
| 27, propostas com texto que afirmam um fato | 6 de 92 na corrida 20 | 14 de 15 | teste exato, corte de 0,05 | sai do ruído |
| 27, propostas julgadas corretas às cegas | 1 de 20 na corrida 20 | 3 de 8 | p = 0,0581 | dentro do ruído |
Fonte: elaborado pelos próprios autores. <!-- fonte: roadmap do projeto (Memorial), seções 2.23, 2.24 e 2.25; leituras `sem_notas.md`, `segundo_passe.md` e `analista.md` de `resultados_alvo/fase4`, e `revisao_as_cegas.md` de `resultados_alvo/fase4_analista` -->

No primeiro experimento, sem as notas que o modelo escreveu na biblioteca, o agente acertou 54 de 72 casos, contra 56 com a biblioteca inteira. A causa respondida foi a mesma em 64 dos 72 casos; 2 passaram a acertar e 4 a errar. O que mudou foi o custo: a mediana do texto entregue ao modelo caiu de 1181 para 1087,5 tokens, e o tempo do meio por caso, de 66,35 para 57,63 s <!-- fonte: roadmap.md §2.23 -->.

No segundo, o modelo recebeu um segundo pedido só nos 24 casos em que um sinal em código acendeu na primeira resposta, o selo baixo ou a FONTE divergente. A resposta trocou em 8 dos 24 casos, 1 passou a acertar e 3 a errar, e pela regra de escolha o agente iria de 56 a 54 acertos em 72. Se a segunda resposta valesse sempre, consertaria 2 dos 10 erros com sinal e estragaria 6 dos 14 acertos com sinal <!-- fonte: roadmap.md §2.24 -->.

No terceiro, o modelo fez o papel de analista de documentação e propôs edições à biblioteca nos 54 casos de aprendizado. As chamadas foram mais curtas e mais rápidas que as da medida da biblioteca em produção (seção 6.7.2), com os números da geração no Apêndice D. Entre as propostas com texto, 14 de 15 afirmam um fato, contra 6 de 92 naquela medida, diferença que sai do ruído <!-- fonte: roadmap.md §2.25 -->.

Na revisão às cegas, porém, o analista de QA julgou corretas 3 das 8 propostas que passam nos filtros em código da biblioteca, parciais 4 e errada 1. As 20 edições daquela medida, julgadas de novo sem a origem, ficaram em 1 correta, 9 parciais e 10 erradas. A diferença, de 3 de 8 contra 1 de 20, fica dentro do ruído. O analista não conhece o código das aplicações-alvo, de modo que o veredito mede mais a clareza da frase do que a verdade dela. As mesmas 20 edições têm, assim, duas avaliações: a pré-revisão do agente de apoio, com 2 corretas, 9 parciais e 9 erradas (seção 6.7.2), e este julgamento às cegas <!-- fonte: roadmap.md §2.25 -->.

### 6.7.6 Hub de revisão e seleção de cenários pelo Git

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) subseção reescrita e encurtada: junta as duas perguntas da abertura da seção 6.7 (o hub e a seleção pelo Git) com o que já estava aqui; fica uma captura de tela do hub, com a leitura curta; as outras duas capturas (a rede da decisão e a vista Início), o que os testes cobrem, as corridas do botão em detalhe, a tabela da conferência retrospectiva da seleção pelo Git e a corrida curta foram para o Apêndice F; saem as contagens de teste, os códigos de commit, as datas e o nome do executável; a conta dos oito pares de commits passa a dizer que os 3 que rodam tudo estão dentro dos 6 seguros; a frase de que o hub ainda não foi usado numa revisão de verdade fica aqui, numa oração, além de estar na lista da seção 6.9.3, porque sem ela o leitor poderia supor que a revisão dos 36 relatórios (seção 6.7.5) foi feita no hub.
     ! Motivo: revisão final do documento (decisão 198): os leitores apontaram três capturas e cerca de 700 palavras para um produto sem medida de uso, o inventário de testes, a tabela de códigos de commit e a soma 3 + 6 + 2 que passava de 8 pares. -->

O hub de revisão é a página local em que o analista revisa os diagnósticos (seção 5.8). Ele reúne os casos das três medidas finais da Fase 4 e da noite do agente contra as pessoas, na Fase 5 (corridas 18d, 21d, 24 e 28b): 170 diagnósticos de 83 casos distintos, porque o mesmo caso diagnosticado mais de uma vez aparece como iterações. Em 43 deles, o que o modelo declarou não bate com o que o código conferiu, e em 24 houve cura de localizador <!-- fonte: resultados_alvo/fase4/hub.md -->. O analista comenta no trecho, dá o veredito e preenche severidade, prioridade e estado; o agente só comenta.

![O hub aberto num caso da corrida 28b, com a linha de produção do agente e o relatório](figuras/hub-de-revisao.png)

Fonte: elaborado pelos próprios autores (captura de tela do hub de revisão do projeto). <!-- fonte: captura de tela do hub de revisão do projeto (`Programacao/AgenteCore/experimentos/hub.py`), feita pelos autores em 26/11/2026 -->

**Como ler:** à esquerda fica a lista dos casos, em grupos por corrida. No alto do caso, a linha de produção: seis cartões, um por etapa do agente, em azul os feitos em código e em laranja o do modelo. Embaixo ficam as três saídas e a trilha, e depois as abas do relatório, da árvore de decisão e da trilha, com a evidência à direita.

**O que a figura mostra:** o analista vê o que o agente fez em cada etapa e onde o caso terminou, e lê o diagnóstico e a evidência na mesma tela. O caso é de uma corrida de medida, e por isso só o roteiro e o modelo têm tempo gravado (seção 5.8). O cabeçalho lembra a regra da página: o agente comenta, e o veredito é do analista.

A mesma página é a central do projeto, com o botão que roda os dez cenários ou os erros sorteados da coletânea (seção 5.8). O botão lançou 2 corridas com o modelo, de 10 execuções cada, todas com Task Success; são uso do produto, e não medida deste trabalho <!-- fonte: resultados_alvo/fase4/botao_do_hub.json -->. Com os 20 diagnósticos dessas duas corridas, a lista do hub passa a 190 entradas, uma por diagnóstico. O hub foi testado em código, com a página aberta num navegador sem janela, e ainda não foi usado por um analista numa revisão de verdade. As outras vistas, a rede da decisão de um caso e o que os testes cobrem estão no Apêndice F.

**Dá para rodar só o que a mudança atinge?** A seleção de cenários pelo Git escolhe o que rodar a partir dos arquivos que mudaram nas aplicações-alvo (seção 5.8). Uma conta retrospectiva sobre o histórico do próprio repositório a conferiu contra a rodada completa da noite do agente na Fase 5 (corrida 28b). Dos 8 pares de commits consecutivos que mexeram nas aplicações-alvo, 6 não deixariam de fora nenhum cenário com falha, 3 deles porque a seleção manda rodar tudo. Nos outros 2, a seleção não escolheu nenhum cenário, e ficaria de fora o cenário que teve uma execução sem sucesso na rodada completa <!-- fonte: resultados_alvo/fase4/conferencia_git.md -->. Essa execução veio de uma resposta do modelo sem a linha FONTE (seção 6.8), e não da mudança no código: a seleção por arquivo não vê uma falha assim, e é para isso que a rodada completa volta em prazo fixo.

A seleção decidiu uma corrida uma única vez, numa corrida curta com uma execução de cada cenário: como nenhuma rodada completa estava registrada, a regra mandou rodar os dez cenários, e as 10 execuções tiveram Task Success <!-- fonte: resultados_alvo/fase4_fumaca_q7/impacto_git.json e conferencia_git.json; resultados_alvo/hub/commits_testados.jsonl; pendencias.md, ficha 99 -->. Uma seleção parcial, que roda só parte dos cenários, continua sem ter rodado, porque entre o commit de partida e o da corrida nenhum arquivo das aplicações-alvo mudou. A tabela dos oito pares e a corrida curta estão no Apêndice F.

## 6.8 Fase 5: o agente contra as pessoas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, a abertura e a subseção 6.8.1 viraram um texto só, sem o título de 3º nível, e cada resultado passou a ser dito uma vez; as regras de leitura são ditas em palavras, sem os códigos L1 a L15 (a lista numerada fica no Apêndice E); saíram as datas de dia, a versão do runtime, o estado da máquina na medição e a nota sobre as casas do valor-p; as tabelas "As tentativas de cada integrante" e "A comparação refeita sem a sessão de cada integrante" foram para o Apêndice D, com o detalhe da conferência de que a medição rodou a frio e a conta só com as medidas que tiveram Task Success; a tabela da comparação perdeu os códigos de regra no título e nas células; "noite" passou a "medição"; as frases longas foram quebradas; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram que a seção contava o resultado na abertura e de novo na 6.8.1, que o estado da máquina, a versão do runtime e os códigos de regra eram bastidor, e que "noite" pedia termo impessoal; o resultado do tempo continua como o central, e a comparação do Task Success continua sempre junto da ressalva de que o veredito depende da sessão de um integrante. -->

A Fase 5 responde ao quinto objetivo específico (seção 2.2), no que ele pede de desempenho: o agente repara mais rápido que uma pessoa, e resolve tantos cenários quanto ela? As medidas são o MTTR, o tempo médio até o resultado verificado, e o Task Success, a parcela das execuções com o cenário resolvido. Os cenários são os dez escolhidos pelo grupo, seis de contrato e quatro de localizador, e a leitura segue regras fixadas antes de qualquer medida (seção 5.7 e Apêndice E). <!-- fonte: fase-5-relatorio.md §1 e §3; plano-aprovado-fase-5.md §5 -->

O agente rodou os dez cenários com cinco repetições, 50 execuções, a frio: uma repetição por vez, com o modelo descarregado do runtime entre elas (corrida 28b). É o mesmo agente do ensaio vigente dos dez cenários (seção 6.7.1), e a medição vale pelas conferências da própria leitura, entre elas as 50 de 50 execuções gravadas e as cinco repetições a frio (Apêndice D). Uma primeira medição, que não rodou a frio, foi descartada (seção 6.9.3). As pessoas são três integrantes do grupo, cada um nos dez cenários, 30 tentativas, em sessões feitas pela página publicada, num intervalo de seis dias (seção 5.7). <!-- fonte: fase-5-relatorio.md §2.2, §2.3, §2.4 e §4 ("Leitura do lado do agente"); resultados_alvo/fase5/agente.json, campos metadados, noite (execuções, versão do Ollama, 0.40.16, versão do navegador, hash do banco e frio) e geral.n; resultados_alvo/fase5/manual.json, campo geral.n; decisoes.md decisões 145 e 146 -->

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a pergunta do tempo passa a dizer, antes dos números, que os dois lados foram cronometrados na mesma tarefa em cada tipo de cenário.
     ! Motivo: sem a frase, quem lê a comparação pode supor que a pessoa consertava o teste e o agente só diagnosticava; o protocolo da linha de base define os mesmos pontos de começo e de fim para os dois lados (seções 6 e 11). -->
**O agente repara mais rápido que uma pessoa?** Em cada cenário, o tempo do agente é a média das cinco repetições, e o das pessoas, a média dos integrantes que chegaram ao fim do cronômetro. Dos dois lados o relógio mede a mesma tarefa em cada tipo de cenário: no contrato, vai do começo do cenário até o diagnóstico entregue, a causa e o campo, sem consertar a API nem o teste; no localizador, até um seletor que faz o roteiro passar de novo (seção 5.7).

![Tempo de reparo do agente e das pessoas, por cenário (corrida 28b e as três sessões da linha de base manual)](figuras/agente-e-pessoas.png)

Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores a partir de `fase5/medicao.json`; dados em `Documentacao/figuras/dados-das-figuras.md` -->

**Como ler:** cada cenário tem duas barras: a azul é o tempo médio do agente nas cinco repetições, e a laranja, o das três pessoas. O traço preto vai do menor ao maior tempo medido de cada lado, e barra mais curta é reparo mais rápido. Em cima estão os seis cenários de contrato, e embaixo, os quatro de localizador.

**O que a figura mostra:** o agente foi mais rápido nos 10 cenários, sem empate. Nos quatro de localizador, as faixas dos dois lados não se cruzam; em 4 dos seis de contrato elas se cruzam, isto é, pelo menos uma pessoa foi mais rápida que o agente naquele cenário. <!-- fonte: resultados_alvo/fase5/medicao.json, campos tempo.geral.sinais e tempo.por_cenario (faixas_se_cruzam) -->

O MTTR médio do agente foi de 66,3 s (intervalo de 95% de 60,9 a 71,5 s), e o tempo médio das pessoas, de 219,7 s (de 172,3 a 264,7 s): cerca de um terço do tempo. A diferença média por cenário foi de 153,4 s (de 109,0 a 196,1 s), e o teste dos sinais deu p = 0,0020. A leitura só afirma que um lado foi mais rápido quando o intervalo da diferença não contém zero, o teste dá valor-p abaixo de 0,05 e a maioria dos cenários aponta para o lado da média. As três condições valem: o agente reparou mais rápido que as pessoas nos quatro cenários de localizador e diagnosticou mais rápido nos seis de contrato, onde nada é consertado. É o resultado central da fase. <!-- fonte: resultados_alvo/fase5/medicao.json, campos lados.agente.geral e lados.pessoas.geral (tempo_media_s, tempo_ic_lo_s e tempo_ic_hi_s) e tempo.geral (diferenca_media_s, ic_lo_s, ic_hi_s, sinais, caso e lado); decisoes.md decisão 151 -->

A segunda conta, o piso, põe 600 s, o limite de um cenário, no lugar de cada medida que não chegou ao fim. Com ela a diferença sobe para 213,1 s, o agente fica mais rápido em 9 cenários, e a regra daria o mesmo veredito (p = 0,0215). O cenário que muda de lado é "Resposta cortada no meio", em que uma execução do agente não fechou o cronômetro. Por tipo de cenário a leitura mostra os números, nas tabelas a seguir, e não dá veredito, porque seis ou quatro cenários são poucos para o teste dos sinais. <!-- fonte: resultados_alvo/fase5/medicao.json, campos tempo.piso, tempo.por_tipo e regras.limite_s -->

Tabela: O agente e as pessoas nos dez cenários da Fase 5, no geral e por tipo de cenário
| Lado e recorte | Task Success | Wilson 95% (%) | Cenários com todas as medidas certas | Medidas sem fim de cronômetro | Tempo médio (s) | Reamostragem 95% (s) | Segunda conta, com 600 s para quem não chegou ao fim (s) |
|---|---|---|---|---|---|---|---|
| Agente, os dez cenários | 49 de 50 (98,0%) | 89,5 a 99,6 | 9 de 10 | 1 | 66,3 | 60,9 a 71,5 | 76,7 |
| Agente, contrato | 29 de 30 (96,7%) | 83,3 a 99,4 | 5 de 6 | 1 | 73,0 | 67,7 a 78,4 | 90,2 |
| Agente, localizador | 20 de 20 (100,0%) | 83,9 a 100,0 | 4 de 4 | 0 | 56,4 | 44,5 a 64,2 | 56,4 |
| Pessoas, os dez cenários | 14 de 30 (46,7%) | 30,2 a 63,9 | 0 de 10 | 6 | 219,7 | 172,3 a 264,7 | 289,8 |
| Pessoas, contrato | 6 de 18 (33,3%) | 16,3 a 56,3 | 0 de 6 | 2 | 174,8 | 125,7 a 228,6 | 222,2 |
| Pessoas, localizador | 8 de 12 (66,7%) | 39,1 a 86,2 | 0 de 4 | 4 | 287,0 | 183,0 a 359,3 | 391,4 |
Fonte: elaborado pelos próprios autores. Nota: a comparação do Task Success entre os dois lados é lida com a ressalva de que o veredito depende da sessão de um integrante (seção 6.8). <!-- fonte: leituras da Fase 5 em `resultados_alvo/fase5` (`agente.json` e `manual.json`, campos geral e por_tipo), geradas por avaliar_fase5.py; fase-5-relatorio.md §4 e §5, blocos tb_f5_agente_resumo, tb_f5_agente_por_tipo, tb_f5_manual_resumo e tb_f5_manual_por_tipo -->

Das 30 tentativas das pessoas, 24 chegaram ao fim do cronômetro, e as 6 que não chegaram são do integrante 2: os quatro cenários de localizador e 2 de contrato. Nenhuma tentativa foi anulada. <!-- fonte: resultados_alvo/fase5/manual.json, campos geral (com_fim e sem_fim) e linhas (sem_fim e anuladas) --> A única execução do agente sem Task Success foi a primeira do cenário "Resposta cortada no meio": o rótulo saiu certo, mas a resposta do modelo veio sem a linha FONTE, o diagnóstico não foi conferido em código e o cronômetro não fechou. Os valores de cada cenário estão no Apêndice D. <!-- fonte: resultados_alvo/fase5/agente.json, campos sem_task_success e por_cenario; fase-5-relatorio.md §4 ("A execução sem Task Success") -->

**E resolve tantos cenários quanto ela?** O agente teve Task Success em 49 de 50 execuções (98,0%, intervalo de Wilson de 95% de 89,5% a 99,6%), e as pessoas, em 14 de 30 tentativas (46,7%, de 30,2% a 63,9%). A parcela do agente foi maior nos 10 cenários (p = 0,0020), e pela regra fixada antes da medida o agente resolveu mais cenários que as pessoas. Esse veredito não é lido sem uma ressalva: depende da sessão de um integrante. <!-- fonte: resultados_alvo/fase5/medicao.json, campo task_success (agente, pessoas, sinais, caso e lado) -->

O integrante 2 não corrigiu nenhum dos dez cenários e deixou 6 sem entrega, enquanto os outros dois corrigiram 5 e 9 de 10. A sessão dele entrou fora de duas regras do protocolo, declaradas: a pessoa já tinha lido a lista dos cenários e não fez o treino de seletor (seção 5.7). Numa conta exploratória, feita depois de ver os números, a comparação foi refeita sem a sessão de um integrante por vez (Apêndice D). Sem a do integrante 2, as pessoas ficam com 14 de 20, a parcela do agente é maior em 5 cenários e igual em 5, e o Task Success fica sem veredito: a regra pede pelo menos 6 cenários diferentes, e o teste dos sinais daria p = 0,0625. No tempo o veredito não muda: o agente continua mais rápido nos 10 cenários, com diferença média de 109,3 a 179,7 s conforme a sessão retirada. Sem a sessão de qualquer um dos outros dois, os dois vereditos continuam. <!-- fonte: resultados_alvo/fase5/medicao.json, campo sem_um_integrante; resultados_alvo/fase5/manual.json, campos por_integrante e linhas.sem_fim; fase-5-relatorio.md §6 ("A ressalva do Task Success"); decisoes.md decisões 150 e 151 -->

Uma medida só pode ser anulada por falha do protocolo anotada na hora, e não pelo resultado. Por isso a leitura fica como as regras deram: o trabalho afirma o resultado do tempo e declara a ressalva no do Task Success. A mesma sessão pesa nos dois sentidos, porque no contrato o cronômetro para na entrega, certa ou errada. As 4 entregas de contrato do integrante 2, rápidas e erradas (43,6 s de média), baixam o tempo médio das pessoas, a favor delas, e o Task Success delas, a favor do agente (Apêndice D). A tabela seguinte reúne a comparação. <!-- fonte: resultados_alvo/fase5/manual.json, campos por_integrante e linhas.sem_fim; fase-5-relatorio.md §5 ("Os três integrantes saíram muito diferentes") -->

Tabela: A comparação do tempo e do Task Success, pelas regras fixadas antes da medida
| Conta | Diferença média por cenário, pessoas menos agente (s) | Reamostragem 95% (s) | Razão entre as médias | Cenários a favor do agente, das pessoas e empatados | p do teste dos sinais | Leitura |
|---|---|---|---|---|---|---|
| Tempo, os dez cenários | 153,4 | 109,0 a 196,1 | 3,31 | 10, 0 e 0 | 0,0020 | veredito: o agente mais rápido |
| Tempo, segunda conta, com 600 s para quem não chegou ao fim (piso) | 213,1 | 149,2 a 272,8 | 3,78 | 9, 1 e 0 | 0,0215 | a regra daria o mesmo veredito; não é o veredito da leitura |
| Tempo, cenários de contrato | 101,9 | 52,0 a 156,4 | 2,40 | 6, 0 e 0 | não se calcula | sem veredito por tipo |
| Tempo, cenários de localizador | 230,6 | 138,5 a 295,4 | 5,09 | 4, 0 e 0 | não se calcula | sem veredito por tipo |
| Task Success, os dez cenários | não se aplica | não se aplica | não se aplica | 10, 0 e 0 | 0,0020 | veredito: o agente resolveu mais, com a ressalva de que depende da sessão de um integrante |
Fonte: elaborado pelos próprios autores. Nota: no Task Success, a coluna dos cenários conta em quantos a parcela de cada lado foi maior e em quantos foi igual. <!-- fonte: leitura da comparação em `resultados_alvo/fase5/medicao.json` (campos tempo.geral, tempo.piso, tempo.por_tipo, task_success e regras), gerada por avaliar_fase5.py; fase-5-relatorio.md §6, blocos tb_f5_medicao_resumo, tb_f5_medicao_piso, tb_f5_medicao_tempo_por_tipo e tb_f5_medicao_task_success; as regras de cada linha são a L9 (tempo, os dez cenários, e a segunda conta), a L10 (por tipo) e a L11 (Task Success), listadas no Apêndice E -->

A expectativa do projeto de pesquisa era que o agente reduzisse o MTTR significativamente em relação à correção manual dos mesmos cenários. Nos dez cenários medidos ela se confirmou, com o agente na frente em todos e pela regra fixada antes da medida. O alcance é o que a seção 6.9.3 declara: três estudantes do grupo, dez cenários escolhidos pelo grupo e falhas armadas. <!-- fonte: Projeto de Pesquisa V3 §4; fase-5-relatorio.md §1 e §6 ("Contra a expectativa do projeto de pesquisa") -->

## 6.9 Discussão

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o texto passou a ter três subseções: a 6.9.1, com a tabela das relações encolhida de dezesseis para sete linhas e a leitura dela; a 6.9.2, com a resposta à pergunta de pesquisa, uma parte por vez, e a resposta de valor da Fase 5; e a 6.9.3, com a lista única das limitações do documento, em quatro grupos, que junta as listas e as frases de limitação das seções 5 a 7; saíram as datas de dia, os números de corrida repetidos, os códigos de regra e a história da primeira medição do agente, que virou item de limitação; as frases longas foram quebradas; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram que a tabela reprisava números das seções 6.3 a 6.8, que a resposta à primeira parte da pergunta usava uma corrida de controle no lugar do agente entregue, que o carimbo de conflito aparecia sem explicação e que as limitações, em mais de vinte itens, repetiam as seções 5.7, 6.8 e 7; entra também a limitação da lista fechada de 23 causas, sem a opção de dizer que a causa não está na lista. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: a linha do tempo na tabela das relações passou a dizer de que medida vem o 67,6 s e a remeter também ao Apêndice D; a medida do carimbo de conflito deixou de ser recontada, com a remissão à seção 6.7.3; a limitação da primeira medição descartada deixou de citar "a frase do plano".
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->

Esta seção relaciona os resultados das fases, responde à pergunta de pesquisa e reúne as limitações do trabalho numa lista única. O resultado completo de cada medida, com o intervalo e o teste, está na seção da fase; aqui volta só o número principal.

### 6.9.1 O que moveu o acerto

Cada linha da tabela a seguir liga uma coisa que mudou entre as corridas ao que mudou junto com ela.

Tabela: O que muda, o que acompanha e o que isso quer dizer
| O que muda | O que acompanha | O que isso quer dizer | Ver |
|---|---|---|---|
| Documentação certa entregue ao modelo | Acerto nos 36 casos de avaliação: de 19,4% a 69,4% no qwen2.5-coder:3b e de 66,7% a 77,8% no qwen2.5:7b | Quem sabe menos sobre o sistema ganha mais com a documentação | 6.3 |
| Quem lê a biblioteca | Com a mesma L1, quem escreveu ganha 4 casos; o Coder 7B ganha 1, e o Coder 3B perde 4 | O ganho é do par modelo e biblioteca, não da biblioteca sozinha | 6.5 |
| Casos já usados ou nunca vistos | Com a L1 do qwen2.5:7b: 32 certos nos 36 de avaliação e 26 nos 36 inéditos | Ganho em 36 casos não garante ganho em casos novos | 6.5 |
| Mais verbetes no prompt (k de 3 para 5) | Acurácia balanceada de 81,5% para 75,7%; prompt mediano de 1106,5 para 1469 tokens | Mais texto não trouxe mais acerto | 6.7.1 |
| Tamanho do prompt | Com o caso encurtado, o tempo por caso na tela foi de 82,5 para 52,0 s, e o acerto, de 26 para 27 em 37 | Encurtar reduziu o tempo sem custar acertos | 6.7.1 |
| O que a busca lê do caso | Verbete certo entregue em 36 dos 37 casos, e não em 21; acerto na tela de 27 para 32 | Entregar o verbete certo moveu mais o acerto do que mexer no texto do caso | 6.7.1 |
| Modelo no meio da cura | Mediana de 0,639 s nas 160 execuções de cura só em código e de 67,6 s nos quatro cenários de localizador com o diagnóstico no meio, no ensaio dos dez cenários | O tempo do agente é o tempo do modelo | 6.7.1 e Apêndice D |
Fonte: elaborado pelos próprios autores. Nota: na primeira linha, os valores nos 90 casos estão na seção 6.3. <!-- fonte: elaborado pelos autores a partir das seções 6.3, 6.5 e 6.7.1 e de `Documentacao/figuras/dados-das-figuras.md`; comparacao_fases.json (nos_36_avaliacao); analise_fase3b.json (cruzada.celulas, ineditos.linhas); calibracao.json (por_k); tela.json e tela_v2.json; cura.json e cenarios_v2.json -->

Lidas juntas, essas relações sugerem que a informação que chega ao modelo moveu mais o acerto do que a biblioteca escrita por ele. Trouxeram acerto a documentação certa e a busca que entrega o verbete certo; mais verbetes no prompt não trouxeram. O ganho da biblioteca editada pelo qwen2.5:7b não se repetiu nos casos inéditos nem acompanhou a biblioteca quando mudou quem a lê. O que custa tempo é o tamanho do que o modelo lê. Cada leitura do caso montado da tela vem de uma só repetição.

Os três experimentos da Pós-Fase 4 apontam na mesma direção. Tirar da biblioteca as notas escritas pelo modelo, pedir uma segunda resposta e pôr o modelo para propor edições a partir de uma ficha curta não mudaram o acerto de forma que os casos disponíveis consigam comprovar (seção 6.7.5). Quando o agente erra, o que falta é a primeira busca entregar o verbete certo, e não perguntar de novo. <!-- fonte: roadmap.md §2.24 --> O lote de edições do ciclo de correção da biblioteca também não mudou acerto nenhum nos inéditos (seção 6.7.2). Por isso o agente medido na Fase 5 é o da leitura da tela com a busca nova, sem outra mudança (corridas 18d e 21d). <!-- fonte: roadmap.md §2.10, §2.16, §2.19 e §2.21; fase-4-relatorio.md §7 -->

### 6.9.2 Resposta à pergunta de pesquisa

Os resultados respondem à pergunta de pesquisa (seção 1.2) em três partes, e a Fase 5 acrescenta a resposta de valor.

A primeira parte pergunta se um modelo pequeno, quantizado e rodando em CPU acerta a causa raiz com frequência útil. A resposta é positiva, com limites. Quem responde é o agente entregue: o qwen2.5:7b, com a biblioteca de produção, acertou 31 dos 36 casos de avaliação (86,1%) e 25 dos 36 casos inéditos (69,4%) (seção 6.7). Como controle, lendo só a biblioteca original, na repetição em outra versão do runtime (ponte de versão 0.34.4), ele chegou a 75,0% de acerto (intervalo de confiança de 95% de 58,9 a 86,2) e a 79,6% de acurácia balanceada nos 36 casos de avaliação. Na mesma ponte, o qwen2.5-coder:7b chegou a 80,6% (65,0 a 90,2) e a 82,5%. <!-- fonte: roadmap.md §2.3, tabela da ponte de versão 0.34.4 --> Os intervalos dos dois se sobrepõem, e a escolha do modelo seguiu a regra fixada antes dos testes (seção 6.5). <!-- fonte: decisoes.md, decisão 73 -->

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) o prompt, que o texto dizia congelado "desde a Fase 3", passa a congelado desde as Fases 2-A e 2-B.
     ! Motivo: a mesma correção da seção 5.5: o corpo de linear não muda desde o primeiro commit de estrategias.py e o de linear_com_biblioteca, desde que foi criada, antes da corrida da Fase 2-B; "desde a Fase 3" fazia a comparação entre etapas parecer mais curta do que é. -->
A literatura serviu de premissa em um ponto, confirmou-se em outro e mostrou-se menor em um terceiro. Serviu de premissa a sensibilidade ao formato do prompt (Sclar *et al.*, 2024), razão pela qual o prompt ficou congelado desde as Fases 2-A e 2-B. <!-- fonte: estrategias.py (corpo de linear e de linear_com_biblioteca, comparados por script em cada commit); pendencias.md ficha 34 --> Confirmou-se o risco de aderir a material recuperado incorreto (Wu; Wu; Zou, 2024), razão da validação em código de cada edição (seção 6.3). Mostrou-se menor do que o esperado o ganho da biblioteca editada pelo próprio modelo: como Suzgun *et al.* (2025) apontam para modelos pequenos, o gargalo está em quem escreve, e o ganho não acompanha a biblioteca quando muda quem a lê. A cópia curada rende como a biblioteca inteira.

A segunda parte pergunta se o agente sinaliza quando pode estar errado. A resposta é parcial: a probabilidade que o modelo dá ao rótulo serve de triagem, e não de barreira. Na sonda de confiança, a probabilidade conjunta dos tokens do rótulo separou acertos de erros com AUROC de 0,78 (0,765 só pelo primeiro token do rótulo, que é o que o selo de confiança lê), mas 23 dos 46 erros tinham probabilidade acima de 0,85 (seção 6.6). <!-- fonte: roadmap.md §7 (corrida 12) --> A AUROC mede só a ordem entre acertos e erros, e não a calibração: o trabalho não calculou o escore de Brier nem o erro de calibração esperado. A confiabilidade do selo vem da leitura por faixa, com erro de 8,1% no selo alto e de 55,6% no baixo (seção 6.7). <!-- fonte: calibracao.json (por_selo) -->

A Fase 4 acrescentou um segundo sinal, tirado da trilha de raciocínio aberta: o carimbo de conflito, a marca do relatório por caso que acende quando uma conferência em código não confere ou quando uma intervenção, como remover o verbete citado, muda o rótulo. Medido com as intervenções em todos os casos, ele quase não separa erro de acerto, porque as intervenções mudam o rótulo também quando o modelo está certo; e, com só 5 erros, nenhuma conta ordena os sinais (seção 6.7.3). <!-- fonte: decisoes.md decisão 88; fase-4-relatorio.md §9.1, bloco tb_f4_trilha_sinais -->

Se esses sinais e o relatório por caso ajudam um revisor humano a decidir ficou sem resposta na Fase 4 (seção 6.7.3). <!-- fonte: fase-4-relatorio.md §9.5 --> A Pós-Fase 4 deu uma resposta parcial, com o relatório refeito e a árvore de decisão: um analista de QA de fora do projeto tomou a decisão apropriada em 30 de 36 relatórios, com um leitor só e sem o tempo medido (seção 6.7.5). <!-- fonte: resultados_alvo/fase4/leitura_revisao_v3.md -->

A terceira parte pergunta se a cura de localizador e o diagnóstico ao vivo funcionam na tela. A resposta é parcial. A cura de seletor, feita em código e sem o modelo, curou as 160 execuções das 16 quebras armadas (seção 6.7). <!-- fonte: roadmap.md §2.11, blocos tb_f4_cura_resumo e tb_f4_cura_formas --> É a ordem de grandeza que a literatura relata para a cura sem modelo: Joseph (2026), em texto sem revisão por pares, relata todos os testes aprovados (31 de 31), em menos de 1 s, e Stocco, Yandrapally e Mesbah (2018) relatam 81% das quebras corrigidas no reparo visual. Aqui, porém, as quebras são armadas pelo grupo, e a taxa de 100% vem do desenho da medida (seção 6.9.3). <!-- fonte: roadmap.md §2.11, limitações declaradas --> Com o modelo no meio, o tempo é de outra ordem de grandeza (seção 6.9.1), e o ensaio do agente inteiro teve Task Success em 10 de 10 cenários, com uma repetição de cada. O diagnóstico ao vivo terminou a fase ao lado do mesmo caso lido do arquivo: 32 de 37 casos certos na tela, contra 30, com a regra que compara os dois lados cumprida só no limite exato e pela leitura revista (seção 6.7). <!-- fonte: fase-4-relatorio.md §8, bloco tb_f4_cenarios_por_tipo; roadmap.md §2.11, §2.13, §2.14, §2.19, §2.20 e §2.21 -->

A Fase 5 acrescenta a resposta de valor, a do quinto objetivo. Nos dez cenários medidos, o agente reparou, nos quatro de localizador, ou diagnosticou, nos seis de contrato, mais rápido que as pessoas: MTTR médio de 66,3 s contra 219,7 s, na frente nos 10 cenários (seção 6.8). <!-- fonte: resultados_alvo/fase5/medicao.json, campos lados (geral.tempo_media_s) e tempo.geral.sinais --> O MTTR com o modelo no meio, que na Fase 4 não tinha termo de comparação, passou a ter um, medido nos mesmos cenários e pelas mesmas definições. O Task Success do agente também foi maior, 49 de 50 execuções contra 14 de 30 tentativas, mas esse veredito depende da sessão de um integrante e só é lido com essa ressalva. <!-- fonte: fase-5-relatorio.md §6 e §7 (itens 1, 2, 4, 5, 7, 9, 16, 18 e 19); decisoes.md decisão 151 -->

### 6.9.3 Limitações e ameaças à validade

As limitações do trabalho estão reunidas nesta lista única, em quatro grupos, pelo tipo de ameaça à validade. A que muda a leitura de um número aparece também junto dele, na seção do resultado.

**O que as medidas medem (validade de construto).** Cada medida responde a uma pergunta mais estreita do que o nome dela sugere:

- as falhas são armadas, e não ocorridas em uso, em todas as fases e dos dois lados da Fase 5
- o diagnóstico é a escolha numa lista fechada de 23 causas, sem a opção de dizer que a causa não está na lista; causas de fora, como concorrência, infraestrutura e falhas combinadas, não foram testadas, e o trabalho não mede a descoberta de causa desconhecida
- na Fase 1, os 7 modos de injeção produziam 6 das 23 causas (a Fase 4 acrescentou 14 modos), e quatro casos fixos traziam sintomas que o código real não produz, corrigidos antes da Fase 3
- os 100% da cura de seletor vêm do desenho da medida: cada modo de quebra ataca o estilo de localizador que quebra, e um sinônimo no lugar do texto não seria curado
- a quebra do agente é armada pelo ambiente de teste, e a das pessoas, por uma variante do site, formas medidas iguais nas 16 células comparadas
- a mediana de 0,639 s é só da cura em código: com o diagnóstico antes, o agente levou 56,4 s em média nos quatro cenários de localizador da Fase 5 (de 39,0 a 65,4 s)
- no contrato, corrigido quer dizer diagnosticado, sem conserto da API, e por isso os dois MTTR não medem a mesma coisa
- no contrato, a entrega errada também para o cronômetro e conta como tempo curto das pessoas; só com as medidas que tiveram Task Success, o tempo médio delas é de 246,0 s, em 9 cenários
- a pessoa não detecta a falha nem investiga o site no ar: parte da ficha da falha e lê o registro capturado antes
- no localizador, o seletor da pessoa é conferido na hora contra uma fotografia do HTML; se depois não passa no roteiro de verdade, o cenário fica como não corrigido, sem nova tentativa
- o limite de 10 minutos corta o tempo de quem não termina, e a conta com 600 s é só um piso; o relógio é o de cada integrante, inclui o tempo de registrar a resposta, e diferença menor que 5 s conta como empate
- o acerto maior na tela não diz que o modelo lê melhor da tela: o caso da tela leva uma medida que o caso escrito não tem, e só 37 dos 72 casos têm tela
- a AUROC do selo mede ordem, e não calibração, e a conta do carimbo de conflito por gatilho não vem de uma medida que rodou assim (seção 6.9.2)
- a leitura dos relatórios pelo analista não mediu o tempo até a decisão, e o que ele recebeu para ler e se usou alguma ferramenta não foi declarado
- na revisão às cegas das edições, o revisor não conhece o código, e o veredito mede mais a clareza da frase do que a verdade dela
- na Fase 2-B, a recuperação é a mesma para os seis modelos, e o verbete errado com incidente falso é um pior caso construído
- na Pré-Fase 4, a conta dos modelos grandes usa medidas de terceiros, com outro modelo, e as trilhas das corridas gravadas foram remontadas
- a árvore de decisão não separa o que, na busca por palavras, veio do contrato, da referência e do sintoma
<!-- fonte: decisoes.md, decisões 34 e 79, e roadmap.md §1 (falhas armadas, casos fixos e modos de injeção); roadmap.md §2.11, limitações declaradas e bloco tb_f4_cura_formas (os 100% da cura e as duas formas de armar a quebra, corrida 19); `fase4/cura.json` (mediana da cura sem modelo) e `fase5/medicao.json` (média do agente nos quatro cenários de localizador); pendencias.md ficha 35 e fase-4-relatorio.md §8 e §12 (os dois MTTR, a tela e o caso escrito, o carimbo de conflito); fase-5-relatorio.md §7, itens 1 a 21; plano-aprovado-fase-5.md §12; resultados_alvo/fase5/manual.json, campo geral (estrita_media_s e estrita_cenarios); resultados_alvo/fase5/medicao.json, campo regras; protocolo-linha-de-base-manual.md §11; resultados_alvo/fase4/leitura_revisao_v3.md, cabeçalho; roadmap.md §2.25 (revisão às cegas); fase-2b-relatorio-por-modelo.md §11; pre-fase-4-relatorio.md §6; roadmap.md §4.8 e plano-aprovado-pos-fase-4.md, anexo, desvio 2 (árvore de decisão); a limitação da lista fechada de 23 causas entrou na revisão final (decisão 198) -->

**O que pode ter influído no resultado (validade interna).** Parte do que foi medido pode vir da forma como a medida foi feita, e não do agente:

- o agente foi ensaiado nos mesmos dez cenários antes da medida, com a cura do login consertada depois do primeiro ensaio (seção 6.7.1); cada pessoa fez cada cenário uma vez, depois de um treino em outros exercícios
- o agente lê a biblioteca dele, e a pessoa conta com o que sabe, com uma linha de explicação por causa e com o tutorial; o treino e a ordem sorteada não eliminam o aprendizado dela entre os cenários
- um dos três integrantes previstos foi substituído por um quarto, porque tinha lido a lista dos cenários, e outra sessão entrou fora de duas regras do protocolo, declaradas (seção 6.8)
- não houve facilitador: não abrir o repositório, não usar assistente de inteligência artificial e não conversar com os outros foram um combinado, sem registro, e o aviso de que algo de fora atrapalhou é da própria pessoa
- as sessões se espalharam por seis dias, com os endereços das páginas já entregues, e nesse intervalo os integrantes podiam ter conversado
- a primeira medição do agente foi descartada, embora o plano previsse que a primeira medição completa fosse a que vale: rodou com outro aplicativo aberto, e o runtime reaproveitou nas repetições 2 a 5 o prompt da primeira, com MTTR de menos da metade
- a conferência de que a medição rodou a frio foi fixada depois dessa primeira medição; o desvio está declarado, e a frio o agente fica mais lento
- mesmo a frio, o começo do prompt comum aos cenários vem guardado de um para o outro (12,6% dos tokens de entrada de cada repetição), e a primeira execução de cada repetição paga a carga do modelo
- a medição rodou sem o trace do Playwright na falha e com a barra de progresso ligada, que não existia quando o ensaio foi medido
- os sinais da busca que fecharam a comparação da tela com o caso escrito foram escritos olhando os mesmos 37 casos, com a conferência em 25 casos inéditos depois
- duas regras da Fase 4 não valeram como o plano as escreveu: a da reprodução da falha na tela rodou mais larga, e a que compara a tela ao caso escrito só foi cumprida no limite exato e por uma leitura revista depois de falhar; pela conta original, não foi cumprida em nenhuma leitura
- o limite do prompt na tela só passou a valer com o caso encurtado, salvo 2 dos 25 prompts de uma leitura, corrigidos depois, e a poda foi consertada depois das corridas, sem corrida nova
- os limiares do selo vêm de uma versão anterior do runtime e não foram recalibrados, e a aceitação do lote de edições comparou corridas de versões diferentes
- a biblioteca de produção só foi medida em inéditos numa condição, sem a comparação com e sem ela, e os inéditos da Fase 4 não são os da Fase 3-B
- na Fase 3, cada modelo leu a biblioteca que escreveu, nos mesmos 36 casos da Fase 2-B; a Fase 3-B trouxe casos inéditos e separou quem escreve de quem lê, mas só com um doador e dois leitores da família Qwen2.5, a L1 e a L3, sem a direção inversa
- o agente de apoio de inteligência artificial escreveu os casos inéditos das Fases 3-B e 4, e nos da Fase 4 um dos autores leu um a um só os 10 que uma pré-análise do agente apontou
- o mesmo agente deu a primeira passada nos vereditos das edições da Fase 3, ratificada por um revisor do grupo, e fez a pré-revisão do lote de produção e o parecer sobre os relatórios da Fase 4, aprovados por um dos autores; esse parecer não é medida com revisor humano
- o analista de QA que leu os 36 relatórios também curou as 39 leituras de verbete, em 26 das quais o agente de apoio fez 77 trocas
- os limiares dos filtros de texto do relatório foram calibrados nos textos do próprio repositório, e não são os do plano
- parte do código e do texto foi escrita com o agente de apoio, com cada trecho marcado para revisão (seção 5.9)
<!-- fonte: fase-5-relatorio.md §2.3, §2.4, §7 (itens 1 a 21), §8 (desvios 28 a 30) e §11; plano-aprovado-fase-5.md §12; resultados_alvo/fase5/agente.json, campo noite.frio.por_repeticao; protocolo-linha-de-base-manual.md §11; decisoes.md decisões 93, 137, 145, 146, 149, 150 e 151 (Fase 5); fase-4-relatorio.md §2, §5, §7 e §12, roadmap.md §2.16, §2.19 e §2.21 e decisoes.md decisões 82, 90, 97 e 98 (regras R1 e R2 da Fase 4, limite do prompt, poda, versões do runtime e biblioteca de produção); roadmap.md §2.22 (os inéditos da Fase 4 não são os da Fase 3-B); analise-decisoria-modelo-final.md §9 e fase-3b-relatorio.md §5 e §8 (Fases 3 e 3-B); decisoes.md decisões 100, 115, 198 e 203, pendencias.md ficha 138, roadmap.md §4.6 e §7 e fase-4-relatorio.md §9.5 (o agente de apoio na avaliação); roadmap.md §1, linha da Pós-Fase 4, e §4.8 (curadoria das leituras); plano-aprovado-pos-fase-4.md, anexo, desvio 1 (limiares dos filtros de texto) -->

**Até onde o resultado vale (validade externa).** Os resultados valem para o material, a máquina e as pessoas com que foram medidos:

- as aplicações-alvo são duas, sob controle do grupo: um site legado cedido por um integrante e uma API construída para o projeto
- os dez cenários da Fase 5 foram escolhidos pelo grupo: os seis de contrato estão numa página só, e quatro deles no mesmo campo
- os tempos valem para uma máquina, só em CPU e com um modelo carregado por vez: cada falha custa cerca de um minuto de modelo, uma suíte com dezenas de falhas levaria dezenas de minutos, e o agente não foi medido numa esteira de integração contínua
- as medidas valem para um modelo, uma quantização (Q4_K_M), uma versão da biblioteca e casos em português, e trocar o modelo que lê obriga a medir de novo
- a linha de base são três estudantes do grupo no começo da prática, e não analistas de teste de fora, com quem o tempo tenderia a ser outro: têm de "não muito tempo" a seis meses de programação para a web, dois nunca tinham usado as ferramentas do desenvolvedor do navegador, e nenhum conhece o código das aplicações-alvo
- o instalador só foi provado até o fim no Ubuntu 24.04 e no Windows Server 2025; no macOS a prova não incluiu o modelo do projeto ou o instalador parou ao baixá-lo, e na máquina do projeto só a prova rodou
- no Windows só o MariaDB portátil foi exercitado, e não a instalação do PHP e do Python; ficaram sem teste o Mac sem o gerenciador de pacotes Homebrew, um Windows recém-instalado, o Windows 10 e um Linux de mesa em máquina virtual (seção 6.1)
- o hub ainda não foi usado por um analista numa revisão de verdade; as corridas lançadas pelo botão dele são uso do produto, e o tempo por etapa que elas gravam não é resultado deste trabalho
- a seleção pelo Git só decidiu uma corrida curta, em que a regra mandou rodar os dez cenários, e nenhuma seleção parcial rodou (seção 6.7.6)
<!-- fonte: decisoes.md, decisões 34 e 79, e roadmap.md §1 (aplicações-alvo); protocolo-linha-de-base-manual.md §2 (os seis de contrato em `produtos_api.php`, quatro deles em `preco`); pendencias.md ficha 35 e fase-4-relatorio.md §8 (uma máquina e o custo por falha); fase-2a-relatorio-por-modelo.md §8 e fase-2b-relatorio-por-modelo.md §11 (uma quantização e o português); fase-5-relatorio.md §2.4 (o perfil dos três) e §7; relatorio-instalador-maquina-limpa.md §6, blocos tb_inst_resumo e tb_inst_limites; fase-4-relatorio.md §12 (hub e seleção pelo Git) -->

**O que o tamanho da amostra permite afirmar (validade de conclusão).** Com poucos casos, poucos cenários e um revisor só, várias diferenças não se separam do acaso:

- os conjuntos são pequenos, de 25 a 90 casos e de dez cenários: com 90 casos o intervalo de confiança é de ±10 pontos percentuais, e com 36 o efeito mínimo detectável é de 19,4 pontos
- as Fases 2-A a 3-B tiveram uma execução por condição, e entre corridas iguais do mesmo modelo de 0 a 3 casos em 36 mudam de acerto
- nos inéditos o qwen2.5-coder:7b passa à frente do modelo escolhido dentro dessa variação; o grupo manteve o qwen2.5:7b pela regra fixada antes dos testes
- na troca das bibliotecas entre modelos, só a diferença do qwen2.5-coder:3b contra o doador, com a L1, tem p abaixo de 0,05 (p = 0,002)
- a sonda de confiança tem uma corrida por biblioteca e 46 erros em 216 diagnósticos, com intervalos largos, e no carimbo de conflito 5 erros não sustentam ordenar os sinais
- a diferença entre a tela e o caso escrito não se separa do acaso, e nos experimentos em texto da Pós-Fase 4, de 24 a 72 casos, uma diferença pequena não sairia do ruído
- o MTTR e o Task Success da Fase 4 são de um ensaio, com uma repetição por cenário e sem linha de base
- na Fase 5 a unidade é o cenário, e são dez, porque as cinco repetições do agente não são independentes e três pessoas dão três tempos por cenário; o teste dos sinais só separa os lados com quase todos os cenários na mesma direção, e por tipo de cenário não há veredito
- o veredito do Task Success depende da sessão de um integrante: sem ela, numa conta exploratória, fica sem veredito, e o do tempo continua (seção 6.8)
- há um revisor só nas edições da biblioteca da Fase 3, reportadas como proporção, sem medida de concordância, na leitura dos relatórios e na revisão às cegas
<!-- fonte: fase-2a-relatorio-por-modelo.md §8 (±10 pontos com 90 casos); analise-decisoria-modelo-final.md §9 (efeito mínimo detectável); fase-3b-relatorio.md §3, §4.3, §5 e §8; decisoes.md decisão 73; pre-fase-4-relatorio.md §6; fase-4-relatorio.md §8, §9.1 e §12; roadmap.md §2.19, §2.21 e §2.24; fase-5-relatorio.md §7; plano-aprovado-fase-5.md §12; resultados_alvo/fase5/medicao.json, campo sem_um_integrante; roadmap.md §7 (um revisor das edições); resultados_alvo/fase4/leitura_revisao_v3.md; roadmap.md §2.25 -->

# 7 CONCLUSÃO

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as frases de 322 e de 355 palavras viraram parágrafos curtos e listas: os cinco objetivos, um por item, só com o número principal de cada um; a resposta à pergunta de pesquisa, nas três partes, com a ressalva do Task Success; as contribuições de método em itens e a de artefato num parágrafo; as limitações num parágrafo, com a remissão à lista única da seção 6.9.3; e os trabalhos futuros em itens, com a classe de causa desconhecida ou a recusa explícita do diagnóstico, que a limitação da lista fechada pede; saíram os números de corrida, a data da corrida curta, a sigla do nível da prova do instalador e os números que a seção 6 já traz; a lista do que falta provar do instalador foi para o Apêndice F; o item do fuzzing passou a remeter à seção 5.3, porque o quinto objetivo, na redação atual, não fala de fuzzing; as chamadas de citação passaram a só a inicial maiúscula com "et al." em itálico, as linhas "Fonte:" passaram a "elaborado pelos próprios autores" e entraram as correções conferidas contra as fontes.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram as duas frases de mais de 300 palavras, os números de corrida e o detalhe do instalador na Conclusão, a repetição dos números da seção 6.8 e a falta de uma resposta curta à pergunta de pesquisa; o quarto objetivo fica como cumprido com ressalvas e o quinto como cumprido, como as correções conferidas deixaram. -->

O trabalho propôs um agente de QA E2E autônomo com autocura de localizadores e diagnóstico de causa raiz na fronteira de integração, executando um modelo de linguagem inteiramente na máquina do usuário. O agente foi construído e medido em duas aplicações-alvo, com falhas armadas. A cura de seletor ficou em código, sem o modelo, e o modelo entra só no diagnóstico da causa.

Os cinco objetivos específicos (seção 2.2) foram cumpridos, o quarto com ressalvas:

- o primeiro, a fundamentação teórica e o ambiente base, foi cumprido (seções 4 e 6.1)
- o segundo, a camada de inferência local, foi cumprido, com o modelo e a biblioteca escolhidos por regra fixada antes dos testes (seções 6.2 a 6.5)
- o terceiro, a filtragem de contexto, foi cumprido: a poda e o corte do caso ao vivo deixaram o prompt na tela dentro do limite fixado antes das medidas, salvo 2 dos 25 prompts de uma leitura, corrigidos depois (seção 6.7.1)
- o quarto, o agente de interceptação, cura e diagnóstico ao vivo, foi cumprido com ressalvas: a cura, em código, resolveu as 160 execuções de 16 quebras armadas, e o diagnóstico na tela acertou 32 de 37 casos, contra 30 dos mesmos casos lidos do arquivo (seção 6.7)
- o quinto, mensurar o desempenho contra a linha de base manual, foi cumprido: o agente reparou, nos quatro cenários de localizador, ou diagnosticou, nos seis de contrato, mais rápido que as pessoas, com MTTR médio de 66,3 s contra 219,7 s (seção 6.8)
<!-- fonte: roadmap.md §2.11, §2.16, §2.19 e §2.20; resultados_alvo/fase5/medicao.json, campos lados, tempo.geral e task_success; fase-5-relatorio.md §1; decisoes.md decisão 151 -->

As ressalvas do quarto objetivo são as quebras armadas pelo grupo, a única repetição do ensaio dos dez cenários em cada corrida e a regra que compara a tela ao caso escrito, cumprida só no limite exato e pela leitura revista (seção 6.9.3). O acerto na tela veio da busca guiada pelo que o caso mede contra a tela normal, e não do que o próprio modelo escreveu na biblioteca (seção 6.9.1). No quinto objetivo, o agente teve também Task Success em 49 de 50 execuções, contra 14 de 30 tentativas das pessoas, resultado que depende da sessão de um integrante e é lido com essa ressalva.

A expectativa do projeto de pesquisa, de que o agente reduzisse o MTTR significativamente em relação à correção manual dos mesmos cenários, confirmou-se nos dez cenários medidos. A pergunta de pesquisa (seção 1.2) tem resposta nas três partes (seção 6.9.2). Um modelo pequeno, quantizado e em CPU acerta a causa raiz com frequência útil, com limites: o agente entregue acertou 31 de 36 casos de avaliação e 25 de 36 casos inéditos. O agente sinaliza só em parte quando pode estar errado, porque a probabilidade do rótulo serve de triagem, e não de barreira. A cura e o diagnóstico ao vivo funcionam na tela, com resposta parcial, porque a cura foi medida em quebras armadas pelo grupo. <!-- fonte: Projeto de Pesquisa V3 §4; resultados_alvo/fase5/medicao.json, campo tempo.geral; fase-5-relatorio.md §1, §6 e §7 -->

As contribuições são de método e de artefato. As de método são sete:

- uma taxonomia de 23 causas raiz em seis classes e três níveis, com casos fixos reproduzíveis
- a comparação de modelos locais sob regra fixada antes dos testes, com acurácia balanceada, intervalos de Wilson e testes pareados
- a biblioteca de documentação editada pelo próprio modelo, com cada edição conferida em código, e o limite medido do ganho que ela traz
- a probabilidade do rótulo como sinal de triagem
- a trilha de raciocínio aberta, com um nó por decisão
- o relatório por caso no molde do relatório de defeitos do syllabus CTFL 4.0, com a origem de cada afirmação
- regras de leitura fixadas antes de cada medida, com duas exceções declaradas na Fase 4 (seção 6.9.3)

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) na lista de artefatos, o hub passa a ser contado como central do projeto e página de revisão.
     ! Motivo: a decisão 170 fez do hub a central aberta pelo `Cobaia.exe`; a Conclusão o listava só como hub de revisão. -->
O artefato é o repositório público (github.com/EricDerre/TCC, sob licença MIT). Ele traz as duas aplicações-alvo, o instalador, o harness de experimentos, as bibliotecas por modelo e época, o hub, que serve de central do projeto e de página de revisão, a seleção de cenários pelo Git, o painel do projeto e o Memorial com todas as decisões.

As limitações estão reunidas na seção 6.9.3, e as principais são quatro. As falhas são armadas, e não ocorridas, em duas aplicações sob controle do grupo, e as medidas valem para uma máquina e um modelo, com conjuntos pequenos, em que várias diferenças não se separam do acaso. A linha de base manual são três estudantes do grupo no começo da prática, e o veredito do Task Success depende da sessão de um deles. E o diagnóstico é a escolha numa lista fechada de 23 causas, sem a opção de dizer que a causa não está na lista.

Ficam como trabalhos futuros:

- uma linha de base manual com analistas de teste de fora do grupo e com mais participantes
- a medida do tempo de decisão de quem revisa, com mais de um leitor e com o hub de revisão em uso
- a conferência em código do diagnóstico como regra do agente, decidida para depois da Fase 5 e não feita
- o analista de documentação, em que o modelo propõe edições da biblioteca a partir de uma ficha curta, que ficou como base de desenho
- uma classe de causa desconhecida, ou a recusa explícita do diagnóstico, para o agente poder dizer que a causa não está na lista, medida com casos de fora da taxonomia
- um caminho rápido para a quebra de localizador, que tente a cura em código antes de chamar o modelo
- a saída do modelo presa às quatro linhas por uma gramática, com nova tentativa quando uma linha falta, já que a única execução sem sucesso da Fase 5 veio sem a linha FONTE, e com a conferência de que a gramática não muda a probabilidade que o selo de confiança usa
- o agrupamento das falhas de uma mesma rodada da esteira de integração contínua, para chamar o modelo uma vez por causa provável, e não uma vez por falha
- a seleção pelo Git escolhendo só parte dos cenários em mudanças de verdade do código das aplicações-alvo, com o mapa conferido contra rodadas completas
- a prova do instalador até o fim nos sistemas em que ela parou antes ou não foi feita, e nos processadores ARM (Apêndice F)
- as técnicas de fuzzing de API, reservadas como complemento à injeção determinística (seção 5.3) e não exploradas
<!-- fonte: fase-5-relatorio.md §7 (linha de base com analistas de fora); decisoes.md decisões 119 e 152 (conferência em código do diagnóstico); decisoes.md decisão 121 e roadmap.md §2.25 (analista de documentação); relatorio-instalador-maquina-limpa.md §6, bloco tb_inst_futuro (instalador); a classe de causa desconhecida entrou na revisão final (decisão 198) -->

# REFERÊNCIAS

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) quinze referências novas, das seções 4.1.11, 4.1.12 e 5.8: AMERSHI *et al.* (2019), BACCHELLI e BIRD (2013), CYNTHIA *et al.* (2026), DUBOIS *et al.* (2024), FLESCH (1948), GLIGORIC, ELOUSSI e MARINOV (2015), HARRISON *et al.* (2007), ISTQB (2023), LEAL *et al.* (2023), MEMON *et al.* (2017), MICROSOFT ([2026]), MILLER (2019), MYERS (1985), NIELSEN (1993) e ROTHERMEL e HARROLD (1997).
     ! Motivo: as chamadas novas do texto precisam da entrada na lista; cada entrada foi copiada de `Documentacao/memorial/2-pesquisa-e-literatura/referencias.md`, onde está com a data de acesso da conferência, e posta no formato da lista (título ou periódico em negrito). -->

ALIZADEH, K.; MIRZADEH, S. I.; BELENKO, D.; KHATAMIFARD, K.; CHO, M.; DEL MUNDO, C. C.; RASTEGARI, M.; FARAJTABAR, M. LLM in a flash: efficient large language model inference with limited memory. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 62., 2024, Bangkok. **Proceedings** [...]. Bangkok: Association for Computational Linguistics, 2024. p. 12562-12584. DOI: 10.18653/v1/2024.acl-long.678. Disponível em: https://arxiv.org/abs/2312.11514. Acesso em: 1 out. 2026.

AMERSHI, S.; WELD, D.; VORVOREANU, M.; FOURNEY, A.; NUSHI, B.; COLLISSON, P.; SUH, J.; IQBAL, S.; BENNETT, P.; INKPEN, K.; TEEVAN, J.; KIKIN-GIL, R.; HORVITZ, E. Guidelines for human-AI interaction. In: CONFERENCE ON HUMAN FACTORS IN COMPUTING SYSTEMS (CHI), 2019. **Proceedings** [...]. Disponível em: https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/. Acesso em: 30 nov. 2026.

ARIZE AI. **OpenInference: Decision Spans (spec/decision_spans.md)**. Repositório Arize-ai/openinference, branch main, 2026. Disponível em: https://github.com/Arize-ai/openinference/blob/main/spec/decision_spans.md. Acesso em: 23 out. 2026.

AUTOPSIAS. **Brainiac: a local second brain for any LLM (README.md)**. Repositório GitHub Autopsias/brainiac, 2026a. Disponível em: https://raw.githubusercontent.com/Autopsias/brainiac/main/README.md. Acesso em: 23 out. 2026.

AUTOPSIAS. **CHANGELOG.md**. Versão 0.20.44. Repositório GitHub Autopsias/brainiac, 2026b. Disponível em: https://raw.githubusercontent.com/Autopsias/brainiac/main/CHANGELOG.md. Acesso em: 23 out. 2026.

AUTOPSIAS. **docs/benchmark-results.md**. Repositório GitHub Autopsias/brainiac, 2026c. Disponível em: https://raw.githubusercontent.com/Autopsias/brainiac/main/docs/benchmark-results.md. Acesso em: 23 out. 2026.

BACCHELLI, A.; BIRD, C. Expectations, outcomes, and challenges of modern code review. In: INTERNATIONAL CONFERENCE ON SOFTWARE ENGINEERING (ICSE), 35., 2013, San Francisco. **Proceedings** [...]. p. 712-721. DOI: 10.1109/ICSE.2013.6606617. Disponível em: https://2013.icse-conferences.org/content/expectations-outcomes-and-challenges-modern-code-review.html. Acesso em: 7 nov. 2026.

BISWAS, S. Enhancing End-to-End Test Stability Through AI-Assisted Self-Healing: A Case Study of Playwright Healer Agent Implementation. **International Journal of Scientific Engineering and Research**, v. 14, n. 1, p. 1-12, jan. 2026. Disponível em: https://www.researchgate.net/publication/399515915. Acesso em: 23 set. 2026.

BOPOF. **[Performance]: native Windows 11 (MinGW), i5-12600K / 32 GB / WD SN770, 0.08 a 0.14 tok/s**. Issue n. 113, repositório JustVugg/colibri, GitHub, 2026. Disponível em: https://github.com/JustVugg/colibri/issues/113. Acesso em: 1 out. 2026.

BOWYER, S.; AITCHISON, L.; IVANOVA, D. R. Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints. In: INTERNATIONAL CONFERENCE ON MACHINE LEARNING (ICML), 42., 2025. **Proceedings** [...]. Disponível em: https://arxiv.org/abs/2503.01747. Acesso em: 30 nov. 2026.

<!-- ! Alteração de IA - Revisar: (11/11/2026) onze referências novas nesta lista, cada uma no lugar da ordem alfabética: BRODERSEN *et al.* (2010), COCHRAN (1950), COHEN (1988), EFRON (1979), FAWCETT (2006), HOLM (1979), MANGIAFICO (2024), McNEMAR (1947), RASCHKA (2018), ROBERTSON e ZARAGOZA (2009) e WILSON (1927).
     ! Motivo: são as fontes dos métodos que as seções 4.1.8, 4.1.9, 5.7 e 6.10.3 passaram a citar na chamada de cada um (pedido do Eric em 11/11/2026). As originais foram conferidas em 11/11/2026 no registro do DOI; a de Holm, sem DOI confirmado, vai sem número do fascículo e sem endereço; as de Cohen, Mangiafico, Raschka, Robertson e Zaragoza e Wilson já estavam em `referencias.md`, desde os levantamentos de 11/09 e 21/09/2026. -->
BRODERSEN, K. H.; ONG, C. S.; STEPHAN, K. E.; BUHMANN, J. M. The balanced accuracy and its posterior distribution. In: INTERNATIONAL CONFERENCE ON PATTERN RECOGNITION (ICPR), 20., 2010, Istanbul. **Proceedings** [...]. [S. l.]: IEEE Computer Society, 2010. p. 3121-3124. Disponível em: https://doi.org/10.1109/ICPR.2010.764. Acesso em: 11 nov. 2026.

CHEN, Y.; BENTON, J.; RADHAKRISHNAN, A.; UESATO, J.; DENISON, C.; SCHULMAN, J.; SOMANI, A.; HASE, P.; WAGNER, M.; ROGER, F.; MIKULIK, V.; BOWMAN, S. R.; LEIKE, J.; KAPLAN, J.; PEREZ, E. **Reasoning models don't always say what they think**. arXiv preprint arXiv:2505.05410, 2025. Disponível em: https://arxiv.org/abs/2505.05410. Acesso em: 23 out. 2026.

COCHRAN, W. G. The comparison of percentages in matched samples. **Biometrika**, v. 37, n. 3/4, p. 256-266, 1950. Disponível em: https://doi.org/10.1093/biomet/37.3-4.256. Acesso em: 11 nov. 2026.

COHEN, J. **Statistical power analysis for the behavioral sciences**. 2. ed. Hillsdale: Lawrence Erlbaum Associates, 1988.

COHEN-WANG, B.; SHAH, H.; GEORGIEV, K.; MĄDRY, A. ContextCite: Attributing Model Generation to Context. In: CONFERENCE ON NEURAL INFORMATION PROCESSING SYSTEMS (NEURIPS), 38., 2024, Vancouver. **Proceedings** [...]. arXiv:2409.00729. Disponível em: https://arxiv.org/abs/2409.00729. Acesso em: 23 out. 2026.

COLLOT, S.; FRASER, C.; ZHAO, J.; SHEN, W. F.; WILLI, T.; LEONTIADIS, I. Balanced Accuracy: The Right Metric for Evaluating LLM Judges, Explained through Youden's J statistic. In: CONFERENCE OF THE EUROPEAN CHAPTER OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS (EACL): INDUSTRY TRACK, 19., 2026, Rabat. **Proceedings** [...]. Rabat: Association for Computational Linguistics, 2026. p. 927-936. Disponível em: https://aclanthology.org/2026.eacl-industry.69/. Acesso em: 30 nov. 2026.

CORRÊA, N. K.; FALK, S.; FATIMAH, S.; SEN, A.; OLIVEIRA, N. de. TeenyTinyLlama: Open-Source Tiny Language Models Trained in Brazilian Portuguese. **Machine Learning with Applications**, v. 16, art. 100558, 2024. Disponível em: https://arxiv.org/abs/2401.16640. Acesso em: 11 set. 2026.

CORRÊA, N. K.; SEN, A.; FATIMAH, S.; FALK, S.; LANDGRAF, L.; KASTNER, J.; FLEK, L. **Tucano 2 Cool: Better Open Source LLMs for Portuguese**. arXiv preprint arXiv:2603.03543, 2026. Disponível em: https://arxiv.org/abs/2603.03543. Acesso em: 30 nov. 2026.

CUCONASU, F.; TRAPPOLINI, G.; SICILIANO, F.; FILICE, S.; CAMPAGNANO, C.; MAAREK, Y.; TONELLOTTO, N.; SILVESTRI, F. The Power of Noise: Redefining Retrieval for RAG Systems. In: INTERNATIONAL ACM SIGIR CONFERENCE ON RESEARCH AND DEVELOPMENT IN INFORMATION RETRIEVAL (SIGIR), 47., 2024, Washington, DC. **Proceedings** [...]. New York: ACM, 2024. p. 719-729. Disponível em: https://arxiv.org/abs/2401.14887. Acesso em: 11 set. 2026.

CYNTHIA, S. T.; WIDYASARI, R.; ROY, B.; ZHANG, T.; LO, D. **"Go Home Copilot, You're Drunk": understanding developer responses to agent-generated code review comments**. arXiv:2607.21997, 2026. Preprint. Disponível em: https://arxiv.org/abs/2607.21997. Acesso em: 30 nov. 2026.

DESHPANDE, D.; GANGAL, V.; MEHTA, H.; KRISHNAN, J.; KANNAPPAN, A.; QIAN, R. **TRAIL: Trace Reasoning and Agentic Issue Localization**. arXiv preprint arXiv:2505.08638v3, 2025. Disponível em: https://arxiv.org/abs/2505.08638. Acesso em: 23 out. 2026.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) referência nova nesta lista, no lugar da ordem alfabética: DIXON e MOOD (1946), copiada por script de `referencias.md` pela chave `DIXON, W. J.` (a mesma que o glossário do painel usa), só com o nome da revista em negrito, como nas outras entradas de periódico desta lista.
     ! Motivo: é a fonte original do teste dos sinais, que a seção 5.7 passou a citar na chamada da regra L8 da Fase 5; o pedido de 11/11/2026 é que todo método venha com a citação original. A entrada foi conferida em 16/11/2026, no registro do DOI no Crossref, pela sessão que cuida de `referencias.md`; este documento só a copia, para a mesma fonte não ser escrita em dois lugares. -->
DIXON, W. J.; MOOD, A. M. The statistical sign test. **Journal of the American Statistical Association**, v. 41, n. 236, p. 557-566, 1946. DOI: 10.1080/01621459.1946.10501898. Disponível em: https://doi.org/10.1080/01621459.1946.10501898. Acesso em: 16 nov. 2026.

DUBOIS, Y.; GALAMBOSI, B.; LIANG, P.; HASHIMOTO, T. B. **Length-Controlled AlpacaEval: a simple way to debias automatic evaluators**. arXiv:2404.04475, 2024. Disponível em: https://arxiv.org/abs/2404.04475. Acesso em: 7 nov. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) referência nova: DURÃES.
     ! Motivo: decisão 186: fonte das subseções novas 4.1.13 e 4.1.14, conferida na origem em 27/11/2026 (Crossref e o texto ou o resumo da fonte). -->
DURÃES, J. A.; MADEIRA, H. S. Emulation of software faults: a field data study and a practical approach. **IEEE Transactions on Software Engineering**, v. 32, n. 11, p. 849-867, nov. 2006. DOI: 10.1109/TSE.2006.113. Disponível em: https://doi.org/10.1109/TSE.2006.113. Acesso em: 27 nov. 2026.

DUTTA, A.; KRISHNAN, S.; KWATRA, N.; RAMJEE, R. Accuracy is Not All You Need. In: CONFERENCE ON NEURAL INFORMATION PROCESSING SYSTEMS (NEURIPS), 38., 2024, Vancouver. **Proceedings** [...]. Disponível em: https://arxiv.org/abs/2407.09141. Acesso em: 11 set. 2026.

EFRON, B. Bootstrap methods: another look at the jackknife. **The Annals of Statistics**, v. 7, n. 1, p. 1-26, 1979. Disponível em: https://doi.org/10.1214/aos/1176344552. Acesso em: 11 nov. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 191) a entrada de Faceli *et al.* passa a descrever o livro digital lido na Minha Biblioteca, com a partícula "de" nos dois sobrenomes, e a data de acesso é a da leitura.
     ! Motivo: as páginas citadas na seção 4.1.2 vêm do livro digital (ISBN 9788521639213), aberto pelo Eric em 27/11/2026; a entrada antiga apontava a página de venda da editora e o acesso de 11/09/2026, quando só o sumário tinha sido visto. A página de créditos do livro dá a 3. edição, de 2025, pela LTC, e a capa traz "Tiago Agostinho de Almeida" e "André C. P. L. F. de Carvalho". -->
FACELI, K.; LORENA, A. C.; GAMA, J.; ALMEIDA, T. A. de; CARVALHO, A. C. P. L. F. de. **Inteligência Artificial: uma abordagem de aprendizado de máquina**. 3. ed. Rio de Janeiro: LTC, 2025. E-book. Disponível em: https://app.minhabiblioteca.com.br/reader/books/9788521639213. Acesso em: 27 nov. 2026.

FARQUHAR, S.; KOSSEN, J.; KUHN, L.; GAL, Y. Detecting hallucinations in large language models using semantic entropy. **Nature**, v. 630, p. 625-630, 2024. DOI: 10.1038/s41586-024-07421-0. Disponível em: https://doi.org/10.1038/s41586-024-07421-0. Acesso em: 23 out. 2026.

FAWCETT, T. An introduction to ROC analysis. **Pattern Recognition Letters**, v. 27, n. 8, p. 861-874, 2006. Disponível em: https://doi.org/10.1016/j.patrec.2005.10.010. Acesso em: 11 nov. 2026.

FLESCH, R. A new readability yardstick. **Journal of Applied Psychology**, v. 32, n. 3, p. 221-233, 1948. DOI: 10.1037/h0057532. Disponível em: https://doi.org/10.1037/h0057532. Acesso em: 11 nov. 2026.

GARCÍA, S.; HERRERA, F. An Extension on "Statistical Comparisons of Classifiers over Multiple Data Sets" for all Pairwise Comparisons. **Journal of Machine Learning Research**, v. 9, p. 2677-2694, 2008. Disponível em: https://www.jmlr.org/papers/volume9/garcia08a/garcia08a.pdf. Acesso em: 11 set. 2026.

GLIGORIC, M.; ELOUSSI, L.; MARINOV, D. Practical regression test selection with dynamic file dependencies. In: INTERNATIONAL SYMPOSIUM ON SOFTWARE TESTING AND ANALYSIS (ISSTA), 2015, Baltimore. **Proceedings** [...]. New York: ACM, 2015. p. 211-222. DOI: 10.1145/2771783.2771784. Disponível em: https://users.ece.utexas.edu/~gligoric/papers/abstracts/GligoricETAL15Ekstazi.txt. Acesso em: 7 nov. 2026.

<!-- ! Alteração de IA - Revisar: (11/11/2026) entrada nova para o Projeto CHULETA, o site legado da aplicação-alvo, citado nas seções 5.3 e 6.1.
     ! Motivo: o Eric pediu a citação do projeto de origem também no texto do TCC (decisão 128); autor, endereço e ano foram conferidos pela API do GitHub em 11/11/2026, e ele confirmou no quadro de quem é a conta. -->
GONÇALVES, P. H. T. **Projeto CHULETA**. Repositório GitHub pedrohtgoncalvesgit/Projeto-CHULETA, 2024. Disponível em: https://github.com/pedrohtgoncalvesgit/Projeto-CHULETA. Acesso em: 11 nov. 2026.

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) entrada nova para a métrica TPR vezes TNR citada na seção 5.7.
     ! Motivo: a medida da avaliação da trilha vem de Guan *et al.* (levantamento de 01/10/2026, afirmação 12, suporte parcial), e a citação nova precisa estar na lista. Referência copiada do levantamento, com o nome abreviado como as demais. -->
GUAN, M. Y.; WANG, M.; CARROLL, M.; DOU, Z.; WEI, A. Y.; WILLIAMS, M.; ARNAV, B.; HUIZINGA, J.; KIVLICHAN, I.; GLAESE, M.; PACHOCKI, J.; BAKER, B. **Monitoring monitorability**. arXiv preprint arXiv:2512.18311, 2025. Disponível em: https://arxiv.org/abs/2512.18311. Acesso em: 30 nov. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, decisão 191) a data de acesso da entrada de Hammoudi passa a ser a da leitura do PDF da dissertação.
     ! Motivo: em 26/11/2026 só a página de resumo tinha sido vista; as páginas citadas na seção 1.1 vêm do PDF, lido em 27/11/2026. A página de rosto confirma o grau (Master of Science, Computer Science), a University of Nebraska-Lincoln, Lincoln, maio de 2016. -->
HAMMOUDI, M. **Why do record/replay tests of web applications break?** 2016. Dissertação (Mestrado em Ciência da Computação) - University of Nebraska-Lincoln, Lincoln, 2016. Disponível em: https://digitalcommons.unl.edu/computerscidiss/100/. Acesso em: 27 nov. 2026.

HARRISON, C.; AMENTO, B.; KUZNETSOV, S.; BELL, R. Rethinking the progress bar. In: ACM SYMPOSIUM ON USER INTERFACE SOFTWARE AND TECHNOLOGY (UIST), 20., 2007, Newport. **Proceedings** [...]. New York: ACM, 2007. p. 115-118. Disponível em: https://chrisharrison.net/projects/progressbars/ProgBarHarrison.pdf. Acesso em: 7 nov. 2026.

HOLM, S. A simple sequentially rejective multiple test procedure. **Scandinavian Journal of Statistics**, v. 6, p. 65-70, 1979.

HSU, D.; NEU, M.; FARRAG, M.; KINDI, R. **Leveraging AI for efficient incident response**. Engineering at Meta, 24 jun. 2024. Disponível em: https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/. Acesso em: 23 out. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) referência nova: HSUEH.
     ! Motivo: decisão 186: fonte das subseções novas 4.1.13 e 4.1.14, conferida na origem em 27/11/2026 (Crossref e o texto ou o resumo da fonte). -->
HSUEH, M.-C.; TSAI, T. K.; IYER, R. K. Fault injection techniques and tools. **Computer**, v. 30, n. 4, p. 75-82, abr. 1997. DOI: 10.1109/2.585157. Disponível em: https://doi.org/10.1109/2.585157. Acesso em: 27 nov. 2026.

HUANG, J.; CHEN, X.; MISHRA, S.; ZHENG, H. S.; YU, A. W.; SONG, X.; ZHOU, D. Large Language Models Cannot Self-Correct Reasoning Yet. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 12., 2024, Vienna. **Proceedings** [...]. [S. l.: s. n.], 2024. arXiv:2310.01798. Disponível em: https://arxiv.org/abs/2310.01798. Acesso em: 23 out. 2026.

HUSAKOVSKYI, A. Emerging trends in QA automation: AI-driven test strategies. **International Journal of Engineering and Computer Science**, v. 14, n. 7, p. 27555-27571, 2025. DOI: 10.18535/ijecs.v14i07.5189. Disponível em: https://ijecs.in/index.php/ijecs/article/view/5189. Acesso em: 26 nov. 2026.

INSTATUNNEL. **Automated Contract Testing: How to Detect API Drift Before It Reaches Production**. Medium, abr. 2026. Disponível em: https://medium.com/@instatunnel/automated-contract-testing-how-to-detect-api-drift-before-it-reaches-production-6c2a77baa2a3. Acesso em: 29 set. 2026.

ISTQB. **Certified Tester Foundation Level (CTFL) Syllabus: versão 4.0**. Tradução: BSTQB. [S. l.]: International Software Testing Qualifications Board, 2023. 66 p. Versão de lançamento de 21 abr. 2023; tradução revisada em 6 jan. 2025. Disponível em: https://bstqb.qa/. Acesso em: 7 nov. 2026.

JACOBS, R. A.; JORDAN, M. I.; NOWLAN, S. J.; HINTON, G. E. Adaptive Mixtures of Local Experts. **Neural Computation**, v. 3, n. 1, p. 79-87, 1991. DOI: 10.1162/neco.1991.3.1.79. Disponível em: https://doi.org/10.1162/neco.1991.3.1.79. Acesso em: 1 out. 2026.

JOSEPH, R. N. **Beyond LLM-based test automation: a zero-cost self-healing approach using DOM accessibility tree extraction**. arXiv preprint arXiv:2603.20358 [cs.SE], 2026. Disponível em: https://arxiv.org/abs/2603.20358. Acesso em: 30 nov. 2026.

JÚNIOR, E.; VALEJO, A. D. B.; VALVERDE-REBAZA, J.; NEVES, V. de O. GenIA-E2ETest: A Generative AI-Based Approach for End-to-End Test Automation. In: SIMPÓSIO BRASILEIRO DE ENGENHARIA DE SOFTWARE (SBES), 39., 2025, Recife. **Anais** [...]. Porto Alegre: SBC, 2025. p. 282-292. DOI: 10.5753/sbes.2025.9927. Disponível em: https://sol.sbc.org.br/index.php/sbes/article/view/37006. Acesso em: 30 nov. 2026.

JUSTVUGG. **colibri: motor de inferência com especialistas transmitidos do disco**. Versão 1.12.1, 2026. Disponível em: https://github.com/JustVugg/colibri. Acesso em: 1 out. 2026.

KIM, S. S. Y.; VAUGHAN, J. W.; LIAO, Q. V.; LOMBROZO, T.; RUSSAKOVSKY, O. Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies. In: CONFERENCE ON HUMAN FACTORS IN COMPUTING SYSTEMS (CHI), 2025, Yokohama. **Proceedings** [...]. New York: ACM, 2025. DOI: 10.1145/3706598.3714020. Disponível em: https://arxiv.org/abs/2502.08554. Acesso em: 30 nov. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) referência nova: KO.
     ! Motivo: decisão 186: fonte das subseções novas 4.1.13 e 4.1.14, conferida na origem em 27/11/2026 (Crossref e o texto ou o resumo da fonte). -->
KO, A. J.; LATOZA, T. D.; BURNETT, M. M. A practical guide to controlled experiments of software engineering tools with human participants. **Empirical Software Engineering**, v. 20, p. 110-141, 2015. DOI: 10.1007/s10664-013-9279-3. Disponível em: https://doi.org/10.1007/s10664-013-9279-3. Acesso em: 27 nov. 2026.

KULIGOWSKI, A. **Chat history and embedding truncation happens silently with no user-visible indication**. Issue n. 14259, repositório ollama/ollama, GitHub, fev. 2026. Disponível em: https://github.com/ollama/ollama/issues/14259. Acesso em: 30 nov. 2026.

LEAL, S. E.; DURAN, M. S.; SCARTON, C. E.; HARTMANN, N. S.; ALUÍSIO, S. M. NILC-Metrix: assessing the complexity of written and spoken language in Brazilian Portuguese. **Language Resources and Evaluation**, v. 58, n. 1, p. 73-110, 2024. DOI: 10.1007/s10579-023-09693-w. Disponível em: https://arxiv.org/abs/2201.03445. Acesso em: 7 nov. 2026.

LEE, H. **Practical Limits of Autonomous Test Repair: A Multi-Agent Case Study with LLM-Driven Discovery and Self-Correction**. arXiv preprint arXiv:2605.01471, 2026. DOI: 10.48550/arXiv.2605.01471. Disponível em: https://arxiv.org/abs/2605.01471. Acesso em: 30 nov. 2026.

LERCHER, A.; GLOCK, J.; MACHO, C.; PINZGER, M. Microservice API evolution in practice: a study on strategies and challenges. **Journal of Systems and Software**, v. 215, art. 112110, 2024. DOI: 10.1016/j.jss.2024.112110. Disponível em: https://doi.org/10.1016/j.jss.2024.112110. Acesso em: 26 nov. 2026.

LI, H.; APPLEBY, G.; ALPERIN, K.; GOMEZ, S. R.; SUH, A. **The Role of Visualization in LLM-Assisted Knowledge Graph Systems: Effects on User Trust, Exploration, and Workflows**. arXiv preprint arXiv:2505.21512, 2025. Disponível em: https://arxiv.org/abs/2505.21512. Acesso em: 30 nov. 2026.

LI, Y.; ZHOU, K.; QIAO, Q.; NGUYEN, B.; WANG, Q.; LI, Q. Investigating Context Faithfulness in Large Language Models: The Roles of Memory Strength and Evidence Style. In: FINDINGS OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: ACL 2025, 2025, Vienna. **Proceedings** [...]. Vienna: Association for Computational Linguistics, 2025. p. 4789-4807. DOI: 10.18653/v1/2025.findings-acl.247. Disponível em: https://arxiv.org/abs/2409.10955. Acesso em: 30 nov. 2026.

LIU, N. F.; LIN, K.; HEWITT, J.; PARANJAPE, A.; BEVILACQUA, M.; PETRONI, F.; LIANG, P. Lost in the Middle: How Language Models Use Long Contexts. **Transactions of the Association for Computational Linguistics**, v. 12, p. 157-173, 2024. Disponível em: https://aclanthology.org/2024.tacl-1.9/. Acesso em: 11 set. 2026.

MADSEN, A.; CHANDAR, S.; REDDY, S. Are self-explanations from large language models faithful? In: FINDINGS OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: ACL 2024, 2024, Bangkok. **Proceedings** [...]. Bangkok: Association for Computational Linguistics, 2024. p. 295-337. DOI: 10.18653/v1/2024.findings-acl.19. Disponível em: https://arxiv.org/abs/2401.07927. Acesso em: 23 out. 2026.

MANGIAFICO, S. S. **cohenG: Cohen's g and odds ratio for paired contingency tables**. Manual do pacote rcompanion (CRAN), 2024. Disponível em: https://rdrr.io/cran/rcompanion/man/cohenG.html. Acesso em: 11 set. 2026.

McNEMAR, Q. Note on the sampling error of the difference between correlated proportions or percentages. **Psychometrika**, v. 12, n. 2, p. 153-157, 1947. Disponível em: https://doi.org/10.1007/BF02295996. Acesso em: 11 nov. 2026.

MEMON, A.; GAO, Z.; NGUYEN, B.; DHANDA, S.; NICKELL, E.; SIEMBORSKI, R.; MICCO, J. Taming Google-scale continuous testing. In: INTERNATIONAL CONFERENCE ON SOFTWARE ENGINEERING: SOFTWARE ENGINEERING IN PRACTICE TRACK (ICSE-SEIP), 39., 2017, Buenos Aires. **Proceedings** [...]. Piscataway: IEEE, 2017. p. 233-242. DOI: 10.1109/ICSE-SEIP.2017.16. Disponível em: https://huang.isis.vanderbilt.edu/cs4278/readings/googletest.pdf. Acesso em: 7 nov. 2026.

MICROSOFT. **Playwright: release notes (release-notes-js.md)**. Versões 1.51 a 1.60, 2025. Disponível em: https://raw.githubusercontent.com/microsoft/playwright/main/docs/src/release-notes-js.md. Acesso em: 23 out. 2026.

MICROSOFT. **Use Test Impact Analysis**. Microsoft Learn, Azure Pipelines, [2026]. Disponível em: https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis. Acesso em: 7 nov. 2026.

MILLER, T. Explanation in artificial intelligence: insights from the social sciences. **Artificial Intelligence**, v. 267, p. 1-38, 2019. Disponível em: https://arxiv.org/abs/1706.07269. Acesso em: 7 nov. 2026.

MYERS, B. A. Using percent-done progress indicators to enhance user interfaces. In: GRAPHICS INTERFACE '85, 1985, Montréal. **Proceedings** [...]. [S. l.: s. n.], 1985. p. 167-170. DOI: 10.20380/GI1985.24. Disponível em: https://graphicsinterface.org/wp-content/uploads/2015/03/gi1985-24.pdf. Acesso em: 7 nov. 2026.

NAÇÕES UNIDAS. **Transformando nosso mundo: a Agenda 2030 para o Desenvolvimento Sustentável**. Resolução A/RES/70/1 da Assembleia Geral, 2015. Tradução das Nações Unidas no Brasil. Disponível em: https://brasil.un.org/pt-br/91863-agenda-2030-para-o-desenvolvimento-sustentavel. Acesso em: 25 nov. 2026.

<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) referência nova: NATELLA.
     ! Motivo: decisão 186: fonte das subseções novas 4.1.13 e 4.1.14, conferida na origem em 27/11/2026 (Crossref e o texto ou o resumo da fonte). -->
NATELLA, R.; COTRONEO, D.; MADEIRA, H. S. Assessing dependability with software fault injection: a survey. **ACM Computing Surveys**, v. 48, n. 3, p. 1-55, 2016. DOI: 10.1145/2841425. Disponível em: https://doi.org/10.1145/2841425. Acesso em: 27 nov. 2026.

NIELSEN, J. **Response times: the 3 important limits**. Nielsen Norman Group, 1993. Trecho de Usability Engineering, atualizado em 2014. Disponível em: https://www.nngroup.com/articles/response-times-3-important-limits/. Acesso em: 7 nov. 2026.

OLLAMA. **Ollama API: generate a completion; release v0.12.11**. Documentação oficial e notas de release no GitHub, 2025. Disponível em: https://docs.ollama.com/api/generate. Acesso em: 23 out. 2026.

OPENTELEMETRY GENAI SIG. **Semantic conventions for generative client AI spans (gen-ai-spans.md)**. In: OPENTELEMETRY. semantic-conventions-genai: especificação de convenções semânticas para IA generativa. 2026. Disponível em: https://github.com/open-telemetry/semantic-conventions-genai. Acesso em: 23 out. 2026.

OPITZ, J. A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice. **Transactions of the Association for Computational Linguistics**, v. 12, p. 820-836, 2024. Disponível em: https://aclanthology.org/2024.tacl-1.46/. Acesso em: 11 set. 2026.

PARCALABESCU, L.; FRANK, A. On measuring faithfulness or self-consistency of natural language explanations. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 62., 2024, Bangkok. **Proceedings** [...]. Bangkok: Association for Computational Linguistics, 2024. p. 6048-6089. DOI: 10.18653/v1/2024.acl-long.329. Disponível em: https://arxiv.org/abs/2311.07466. Acesso em: 23 out. 2026.

PROSKURINA, I.; BRUN, L.; METZLER, G.; VELCIN, J. When quantization affects confidence of large language models? In: FINDINGS OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: NAACL 2024, 2024, Mexico City. **Proceedings** [...]. Mexico City: Association for Computational Linguistics, 2024. p. 1918-1928. DOI: 10.18653/v1/2024.findings-naacl.124. Disponível em: https://arxiv.org/abs/2405.00632. Acesso em: 23 out. 2026.

RASCHKA, S. **Model Evaluation, Model Selection, and Algorithm Selection in Machine Learning**. arXiv preprint arXiv:1811.12808, 2018. Disponível em: https://arxiv.org/abs/1811.12808. Acesso em: 11 set. 2026.

ROBERTSON, S. E.; ZARAGOZA, H. The probabilistic relevance framework: BM25 and beyond. **Foundations and Trends in Information Retrieval**, v. 3, n. 4, p. 333-389, 2009. Disponível em: https://doi.org/10.1561/1500000019. Acesso em: 21 set. 2026.

ROTHERMEL, G.; HARROLD, M. J. A safe, efficient regression test selection technique. **ACM Transactions on Software Engineering and Methodology**, v. 6, n. 2, p. 173-210, 1997. DOI: 10.1145/248233.248262. Disponível em: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf. Acesso em: 7 nov. 2026.

SCLAR, M.; CHOI, Y.; TSVETKOV, Y.; SUHR, A. Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying about Prompt Formatting. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 12., 2024, Vienna. **Proceedings** [...]. [S. l.: s. n.], 2024. Disponível em: https://arxiv.org/abs/2310.11324. Acesso em: 11 set. 2026.

SHAZEER, N.; MIRHOSEINI, A.; MAZIARZ, K.; DAVIS, A.; LE, Q.; HINTON, G.; DEAN, J. Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 5., 2017, Toulon. **Proceedings** [...]. [S. l.: s. n.], 2017. Disponível em: https://arxiv.org/abs/1701.06538. Acesso em: 1 out. 2026.

SHI, X.; LI, Z.; CHEN, A. R. **Enhancing LLM-based Fault Localization with a Functionality-Aware Retrieval-Augmented Generation Framework**. arXiv preprint arXiv:2509.20552, 2025. Disponível em: https://arxiv.org/abs/2509.20552. Acesso em: 30 nov. 2026.

SOUZA, R.; GUEROUDJI, A.; DEWITT, S.; ROSENDO, D.; GHOSAL, T.; ROSS, R.; BALAPRAKASH, P.; FERREIRA DA SILVA, R. PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows. In: IEEE INTERNATIONAL CONFERENCE ON ESCIENCE, 21., 2025, Chicago. **Proceedings** [...]. [S. l.]: IEEE, 2025. p. 467-473. DOI: 10.1109/escience65000.2025.00093. Disponível em: https://arxiv.org/abs/2508.02866. Acesso em: 23 out. 2026.

SPRAGUE, Z.; YIN, F.; RODRIGUEZ, J. D.; JIANG, D.; WADHWA, M.; SINGHAL, P.; ZHAO, X.; YE, X.; MAHOWALD, K.; DURRETT, G. To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS (ICLR), 13., 2025, Singapore. **Proceedings** [...]. [S. l.: s. n.], 2025. Disponível em: https://arxiv.org/abs/2409.12183. Acesso em: 23 out. 2026.

STEYVERS, M.; TEJEDA, H.; KUMAR, A.; BELEM, C.; KARNY, S.; HU, X.; MAYER, L.; SMYTH, P. What large language models know and what people think they know. **Nature Machine Intelligence**, v. 7, n. 2, p. 221-231, 2025. DOI: 10.1038/s42256-024-00976-7. Disponível em: https://arxiv.org/abs/2401.13835. Acesso em: 30 nov. 2026.

STOCCO, A.; YANDRAPALLY, R.; MESBAH, A. Visual web test repair. In: ACM JOINT EUROPEAN SOFTWARE ENGINEERING CONFERENCE AND SYMPOSIUM ON THE FOUNDATIONS OF SOFTWARE ENGINEERING (ESEC/FSE), 26., 2018, Lake Buena Vista. **Proceedings** [...]. New York: ACM, 2018. p. 503-514. DOI: 10.1145/3236024.3236063. Disponível em: https://dl.acm.org/doi/10.1145/3236024.3236063. Acesso em: 11 set. 2026.

SUZGUN, M.; YUKSEKGONUL, M.; BIANCHI, F.; JURAFSKY, D.; ZOU, J. **Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory**. arXiv preprint arXiv:2504.07952, 2025. Disponível em: https://arxiv.org/abs/2504.07952. Acesso em: 11 set. 2026.

TURPIN, M.; MICHAEL, J.; PEREZ, E.; BOWMAN, S. R. Language models don't always say what they think: unfaithful explanations in chain-of-thought prompting. In: CONFERENCE ON NEURAL INFORMATION PROCESSING SYSTEMS (NeurIPS), 37., 2023, New Orleans. **Proceedings** [...]. [S. l.: s. n.], 2023. v. 36, p. 74952-74965. DOI: 10.52202/075280-3275. Disponível em: https://arxiv.org/abs/2305.04388. Acesso em: 23 out. 2026.

VASCONCELOS, H.; JÖRKE, M.; GRUNDE-MCLAUGHLIN, M.; GERSTENBERG, T.; BERNSTEIN, M. S.; KRISHNA, R. Explanations Can Reduce Overreliance on AI Systems During Decision-Making. **Proceedings of the ACM on Human-Computer Interaction**, v. 7, n. CSCW1, p. 1-38, 2023. DOI: 10.1145/3579605. Disponível em: https://arxiv.org/abs/2212.06823. Acesso em: 23 out. 2026.

VOGEL, M.; MEYER-ESCHENBACH, F.; KOHLER, S.; GRÜNEWALD, E.; BALZER, F. **Codebase-Memory: Tree-Sitter-Based Knowledge Graphs for LLM Code Exploration via MCP**. arXiv preprint arXiv:2603.27277, 2026. Disponível em: https://arxiv.org/abs/2603.27277. Acesso em: 30 nov. 2026.

WALLAT, J.; HEUSS, M.; DE RIJKE, M.; ANAND, A. **Correctness is not faithfulness in RAG attributions**. arXiv preprint arXiv:2412.18004, 2024. Disponível em: https://arxiv.org/abs/2412.18004. Acesso em: 23 out. 2026.

WANG, G.; XIE, Y.; JIANG, Y.; MANDLEKAR, A.; XIAO, C.; ZHU, Y.; FAN, L.; ANANDKUMAR, A. **Voyager: An Open-Ended Embodied Agent with Large Language Models**. arXiv preprint arXiv:2305.16291, 2023. DOI: 10.48550/arXiv.2305.16291. Disponível em: https://arxiv.org/abs/2305.16291. Acesso em: 11 set. 2026.

WANG, J.; HUANG, Y.; CHEN, C.; LIU, Z.; WANG, S.; WANG, Q. Software Testing with Large Language Models: Survey, Landscape, and Vision. **IEEE Transactions on Software Engineering**, v. 50, n. 4, p. 911-936, 2024. DOI: 10.1109/TSE.2024.3368208. Disponível em: https://arxiv.org/abs/2307.07221. Acesso em: 13 set. 2026.

WANG, X.; MA, B.; HU, C.; WEBER-GENZEL, L.; RÖTTGER, P.; KREUTER, F.; HOVY, D.; PLANK, B. "My answer is C": first-token probabilities do not match text answers in instruction-tuned language models. In: FINDINGS OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: ACL 2024, 2024, Bangkok. **Proceedings** [...]. Bangkok: Association for Computational Linguistics, 2024. p. 7407-7416. DOI: 10.18653/v1/2024.findings-acl.441. Disponível em: https://arxiv.org/abs/2402.14499. Acesso em: 23 out. 2026.

WILSON, E. B. Probable inference, the law of succession, and statistical inference. **Journal of the American Statistical Association**, v. 22, n. 158, p. 209-212, 1927.

WU, K.; WU, E.; ZOU, J. ClashEval: Quantifying the Tug-of-War Between an LLM's Internal Prior and External Evidence. In: CONFERENCE ON NEURAL INFORMATION PROCESSING SYSTEMS (NeurIPS), 38., 2024, Vancouver. **Proceedings** [...]. Datasets and Benchmarks Track. [S. l.: s. n.], 2024. Disponível em: https://arxiv.org/abs/2404.10198. Acesso em: 11 set. 2026.

XIONG, Z.; LIN, Y.; XIE, W.; HE, P.; LIU, Z.; TANG, J.; LAKKARAJU, H.; XIANG, Z. **How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior**. arXiv preprint arXiv:2505.16067v2, 2025. Disponível em: https://arxiv.org/abs/2505.16067. Acesso em: 23 out. 2026.

ZHANG, G.; JIANG, W.; WANG, X.; BEHR, A.; ZHAO, K.; FRIEDMAN, J.; CHU, X.; ANOUN, A. **Adaptive Memory Admission Control for LLM Agents**. arXiv preprint arXiv:2603.04549, 2026. Disponível em: https://arxiv.org/abs/2603.04549. Acesso em: 30 nov. 2026.

ZHANG, J.; CHEN, K.; LU, Z.; ZHOU, E.; YU, Q.; ZHANG, J. Prune4Web: DOM Tree Pruning Programming for Web Agent. In: AAAI CONFERENCE ON ARTIFICIAL INTELLIGENCE, 40., 2026, Singapore. **Proceedings** [...]. [S. l.]: AAAI, 2026. v. 40, n. 41, p. 34710-34718. DOI: 10.1609/aaai.v40i41.40772. Disponível em: https://arxiv.org/abs/2511.21398. Acesso em: 30 nov. 2026.

ZHANG, Q.; HU, C.; UPASANI, S.; MA, B.; HONG, F.; KAMANURU, V.; RAINTON, J.; WU, C.; JI, M.; LI, H.; THAKKER, U.; ZOU, J.; OLUKOTUN, K. **Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models**. arXiv preprint arXiv:2510.04618, 2025. Disponível em: https://arxiv.org/abs/2510.04618. Acesso em: 11 set. 2026.

ZHAO, A.; HUANG, D.; XU, Q.; LIN, M.; LIU, Y.-J.; HUANG, G. ExpeL: LLM Agents Are Experiential Learners. In: AAAI CONFERENCE ON ARTIFICIAL INTELLIGENCE, 38., 2024, Vancouver. **Proceedings** [...]. [S. l.]: AAAI, 2024. v. 38, n. 17, p. 19632-19642. DOI: 10.1609/aaai.v38i17.29936. Disponível em: https://arxiv.org/abs/2308.10144. Acesso em: 11 set. 2026.

ZOU, W.; GENG, R.; WANG, B.; JIA, J. PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models. In: USENIX SECURITY SYMPOSIUM, 34., 2025, Seattle. **Proceedings** [...]. [S. l.]: USENIX Association, 2025. p. 3827-3844. Disponível em: https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag. Acesso em: 11 set. 2026.

# GLOSSÁRIO

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, as mesmas entradas, na mesma ordem alfabética e na mesma forma; saíram a data de dia e o nome do executável da entrada do hub; o MTTR e a trilha de raciocínio aberta passaram às definições aprovadas pelo autor; a corrida deixou de depender do roadmap e remete ao Apêndice C; a probabilidade do rótulo diz qual probabilidade o agente lê e qual a sonda mediu; o "fio" do ciclo de correção foi dito em palavras; a frase do caso ao vivo foi quebrada em duas.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram a data e o histórico na entrada do hub, a definição de corrida presa a um documento de fora, a confusão entre a probabilidade do primeiro token e a conjunta e termos sem explicação ("fio", "harness"); o MTTR e a trilha precisavam bater com a redação aprovada, usada no resumo e na introdução. -->

<!-- ! Alteração de IA - Revisar: (24/11/2026, Fase 5, pacote F6) entrada nova, a frio (noite a frio).
     ! Motivo: as seções 5.7, 6.8 e 6.10.10 dizem que a noite do agente rodou a frio (decisão 146), e o glossário não dizia o que isso quer dizer nem por que foi preciso. -->

**A frio (noite a frio):** forma de rodar a noite do agente na Fase 5 em que cada repetição dos dez cenários começa com o modelo descarregado do Ollama, para o prompt ser lido de novo. Sem isso, o Ollama reaproveita o prompt já lido quando o mesmo cenário se repete, e o tempo do agente sai menor que o de uma falha que aparece pela primeira vez.

**Acurácia balanceada:** média das revocações obtidas em cada classe, isto é, da proporção de acertos dentro de cada classe verdadeira, com o mesmo peso para todas elas. Diferentemente da acurácia simples, não é inflada quando o modelo passa a responder sempre o rótulo mais frequente, razão pela qual é a métrica primária de comparação.

**API (Application Programming Interface):** conjunto de definições e protocolos padronizados que permite a comunicação e a troca de dados entre diferentes sistemas de software.

**Árvore de acessibilidade (accessibility tree):** estrutura derivada do DOM que expõe apenas a semântica dos elementos de uma página (seu papel, nome acessível e valor), originalmente destinada a tecnologias assistivas. Por ser bem menor que a árvore HTML completa, é a base da filtragem de contexto e da geração de candidatos na cura de seletor.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: árvore de decisão.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Árvore de decisão (do caso):** leitura de um caso na ordem em que o agente decidiu (o que a poda manteve, que verbetes entraram no prompt, a causa escolhida e a cura), gerada em código a partir da trilha, com um rótulo de origem em cada afirmação: observado, conferido, declarado ou desconhecido.

**Biblioteca de documentação (L0, L1, L2, L3):** a base de conhecimento sobre a aplicação-alvo, organizada em verbetes (contratos, erros, defeitos conhecidos, regras de negócio). L0 é a biblioteca original, escrita pelo grupo; L1, L2 e L3 são as cópias ao fim de cada época da Fase 3, editadas pelo modelo atrás de validação em código.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: camada de leitura.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Camada de leitura:** texto por verbete da biblioteca, gerado em código e curado por uma pessoa, que o relatório e o hub mostram a quem revisa. Não entra no prompt, e os verbetes que o modelo lê não mudam.

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) entrada nova, carimbo de conflito.
     ! Motivo: a seção 6.9 discute as duas contas desse sinal (decisão 88). -->
**Carimbo de conflito:** a marca do relatório por caso que acende quando uma conferência em código não confere ou quando uma intervenção muda o rótulo; a sua leitura depende de as intervenções rodarem em todos os casos ou só por gatilho.

**Caso ao vivo:** o caso de diagnóstico montado pelo agente a partir da tela, com a chamada de rede, a árvore de acessibilidade podada, o sintoma descrito por molde e o que mudou contra a corrida de referência em modo normal. Contrapõe-se ao caso escrito (fixture), redigido à mão no banco de casos.

**Casos inéditos:** casos de diagnóstico escritos depois das bibliotecas e nunca vistos por nenhum modelo nem usados em nenhuma edição, para medir o que o modelo generaliza.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, cenário (Fase 5).
     ! Motivo: as regras de leitura da Fase 5 na seção 5.7 tratam o cenário como a unidade da comparação (decisão 132), e o glossário não dizia o que é um cenário nem por que se contam dez, e não as 50 execuções. -->
**Cenário (Fase 5):** cada uma das dez falhas armadas em que o agente e as pessoas são medidos, seis de quebra de contrato e quatro de quebra de localizador, cada uma com o modo de falha fixo. É a unidade da comparação da Fase 5: os intervalos do tempo e o veredito contam dez cenários, e não as 50 execuções do agente nem as 30 tentativas das pessoas.

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) entrada nova, ciclo de correção.
     ! Motivo: a seção 5.5 e a corrida 20 usam o termo, que não estava no glossário. -->
**Ciclo de correção:** a marcação, em código, de um verbete como corrigido quando o caso ligado a ele volta a passar, com a evidência do que mudou no fio (o que passa pela rede entre a página e a API) e na árvore de acessibilidade; acrescenta a solução aplicada ao verbete sem remover texto.

<!-- ! Alteração de IA - Revisar: (24/11/2026, Fase 5, pacote F6) entrada nova, conta exploratória.
     ! Motivo: a seção 6.8 apoia a ressalva do Task Success numa conta feita depois de ver os números (decisão 151), e o leitor precisa saber que esse tipo de conta não muda o veredito da leitura (regra L15). -->
**Conta exploratória:** conta pensada depois de ver os números, fora das regras fixadas antes da medida. Entra no texto marcada como exploratória e não muda o veredito da leitura. Na Fase 5 é a comparação refeita sem a sessão de um integrante por vez.

**Contract drift (deriva de contrato):** alteração silenciosa ou não documentada na estrutura dos dados devolvidos por uma API (como a mudança de um tipo numérico para texto), quebrando as expectativas da interface que consome esses dados.

**Corrida:** uma execução numerada do harness de experimentos (o conjunto de programas que roda os experimentos e grava os resultados), com comando, duração, regra de leitura e resultado registrados. O quadro das corridas está no Apêndice C.

**Cura de seletor:** a correção automática do localizador de um elemento da tela quando o roteiro de teste deixa de encontrá-lo: candidatos gerados da árvore de acessibilidade, verificados em código e aplicados numa reexecução do roteiro.

**DOM (Document Object Model):** representação estruturada em forma de árvore do conteúdo de um documento HTML, utilizada pelos navegadores para renderizar páginas e permitir interações via scripts.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) o termo E2E alinhado ao syllabus.
     ! Motivo: o plano da Pós-Fase 4 (seção 4) pede que o glossário alinhe "E2E" ao texto do syllabus CTFL 4.0. -->
**End-to-end (E2E):** abordagem de teste de software que valida o fluxo completo de uma aplicação, de ponta a ponta, simulando o comportamento de um usuário real desde a interface gráfica até a camada de banco de dados. No syllabus CTFL 4.0, as tarefas de ponta a ponta são o conteúdo funcional do teste de sistema, e não um nível de teste (seção 4.1.11).

**Época (Fase 3):** cada passagem completa do conjunto de casos pelo agente durante a Fase 3, ao final da qual as edições aprovadas pela conferência em código são consolidadas em uma nova cópia da biblioteca. Não há atualização dos pesos do modelo entre épocas: o que muda é o texto da biblioteca.

**FastAPI:** framework web em Python para a construção de APIs. Neste trabalho, é a tecnologia da API da aplicação-alvo submetida aos testes.

**Fertilidade (tokens por palavra):** razão entre o número de tokens produzidos pelo tokenizador e o número de palavras do texto original. Quanto maior a fertilidade, mais caro em contexto e em tempo fica o mesmo texto; para os tokenizadores de uso corrente ela é maior em português do que em inglês.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, ficha da falha.
     ! Motivo: a seção 5.7 diz que a página da sessão leva a ficha da falha, e a seção 6.9 declara como limitação que a pessoa parte dela; sem a entrada, o leitor não saberia que a ficha é o texto da detecção do agente. -->
**Ficha da falha:** a frase que a detecção do agente acusou num cenário: a conferência ou o passo do roteiro que falhou, ou o que a chamada à API mostrou fora do contrato. É o ponto de partida da pessoa na linha de base manual, e por isso a detecção não é medida nela.

**Fuzzing:** técnica de teste que fornece dados inválidos, inesperados ou aleatórios como entrada para um sistema, a fim de expor falhas de validação ou exceções não tratadas.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: hub de revisão.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Hub de revisão:** página local, à imagem da revisão de uma pull request, em que o analista vê o relatório do caso com a evidência ao lado, comenta no trecho e dá o veredito; o agente só comenta. É também a central do projeto, aberta pelo executável que sobe o ambiente, com as vistas Início, Métricas e Corrida ao vivo. Cada caso abre em diagramas desenhados pela própria página: a linha de produção do agente, com as seis etapas e as saídas, e a rede da decisão, que liga o que o agente viu aos verbetes, às causas possíveis e ao resultado (Apêndice F).

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, linha de base manual.
     ! Motivo: o termo aparece desde o resumo e a seção 5.7 passou a descrever o método dela (protocolo versão 3, decisão 136); o glossário não o definia. -->
**Linha de base manual:** os mesmos dez cenários da Fase 5 resolvidos por três integrantes do grupo, com o limite de 10 minutos por cenário e o tempo gravado pela página em que a sessão é feita. É o termo de comparação do MTTR e do Task Success do agente.

**LLM (Large Language Model, modelo de linguagem grande):** modelo de inteligência artificial treinado em grande volume de texto, capaz de interpretar contexto e gerar linguagem natural e código estruturado.

**MTTR (Mean Time To Repair, tempo médio de reparo):** intervalo entre a detecção de uma falha e a restauração verificada do funcionamento. Neste trabalho, é o tempo até o resultado verificado: o reparo, na quebra de localizador, contado da detecção da falha pelo agente até a reexecução validada da correção; e o diagnóstico conferido, na quebra de contrato, que não tem cura, contado da detecção até o diagnóstico conferido em código. Os dois são mostrados em separado.

**Ollama:** runtime de código aberto para execução local de modelos de linguagem, responsável por baixar, carregar e executar os modelos na própria máquina, sem serviço em nuvem.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, piso (segunda conta do tempo).
     ! Motivo: as seções 5.7 e 6.9 passaram a citar a segunda conta da regra L6 pelo nome, e o leitor precisa saber que ela não é a conta principal nem o veredito da leitura. -->
**Piso (segunda conta do tempo):** a conta da Fase 5 em que cada medida que não chegou ao fim, seja a execução do agente sem fim de cronômetro, seja a tentativa da pessoa que estourou o limite, entra com 600 s, dos dois lados. É mostrada ao lado da conta principal, que deixa essas medidas fora da média do tempo.

**Playwright:** framework de automação de navegadores, com interceptação nativa do tráfego de rede e leitura da árvore de acessibilidade; neste trabalho, usado em Python com o Chromium.

**Poda (DOM pruning):** redução de contexto que descarta, antes do envio ao modelo, os nós da árvore de acessibilidade e as partes do corpo da resposta que não importam para o passo em análise, preservando chaves, tipos e o caminho até o elemento de interesse. Só nas corridas na tela o trecho podado vai ao prompt; nos casos lidos do arquivo, o prompt leva o corpo inteiro, e a poda alimenta a trilha e o relatório.

**Ponte de versão:** corrida de controle repetida numa versão nova do runtime de inferência, para saber se a mudança de versão por si só altera os rótulos antes de comparar resultados obtidos em versões diferentes.

**Probabilidade do rótulo:** a probabilidade que o modelo atribui ao primeiro token da causa escolhida, lida antes da amostragem; é a que o agente lê, usada como sinal de confiança e de triagem para revisão humana. A sonda de confiança mediu também a probabilidade conjunta de todos os tokens do rótulo (seção 6.6).

**QA (Quality Assurance, garantia de qualidade):** conjunto de atividades e processos de engenharia de software voltados a garantir que a aplicação atenda aos requisitos antes do lançamento.

**Quantização:** compressão de modelos de linguagem que reduz a precisão numérica dos pesos, diminuindo o consumo de memória e viabilizando a inferência em hardware modesto, ao custo de uma perda controlada de precisão.

**Qwen2.5 e Qwen2.5-Coder:** família de modelos de linguagem de código aberto avaliada neste projeto em variante quantizada: a variante de instrução geral (Qwen2.5) e a variante voltada a programação (Qwen2.5-Coder); o porte e a variante adotados foram definidos experimentalmente.

**RAG (Retrieval-Augmented Generation, geração aumentada por recuperação):** técnica em que se recupera, de uma base de conhecimento externa, apenas o material pertinente à pergunta, fornecendo-o ao modelo junto com a solicitação.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, reamostragem (bootstrap).
     ! Motivo: a seção 5.7 passou a usar a reamostragem para o intervalo do tempo médio da Fase 5 (regra L7), e o método, explicado nas seções 5.7 e 6.10.3, não tinha entrada no glossário. -->
**Reamostragem (bootstrap):** forma de calcular um intervalo de confiança sem supor como os valores se distribuem: as unidades medidas são sorteadas de novo, com reposição, muitas vezes, a conta é refeita em cada sorteio, e o intervalo sai dos percentis dos resultados. Na Fase 5 sorteiam-se os cenários, dentro de cada tipo, com semente fixa.

**Recuperação por id:** a entrega ao contexto, depois dos verbetes da busca, dos verbetes ligados a um caso pelas notas ou pelo caso de origem, sem depender da busca por palavras; usada quando um caso é reapresentado.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: relatório por caso.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Relatório por caso (relatório de defeitos):** relatório que o agente gera de cada caso, com os campos do relatório de defeitos da seção 5.5 do syllabus CTFL 4.0; severidade, prioridade e estado ficam para o analista.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: seleção pelo Git.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Seleção pelo Git (seleção de testes de regressão):** escolha dos cenários a rodar a partir dos arquivos que mudaram desde o último commit testado, pelo mapa de arquivos e rotas que os verbetes da biblioteca declaram; arquivo fora do mapa roda tudo.

**Self-healing (autocura):** capacidade de um sistema, ou de um script de automação, de detectar falhas de execução e aplicar correções para continuar operando sem intervenção humana imediata; neste trabalho, restrita ao localizador, com a correção apresentada ao desenvolvedor como sugestão.

**Selo de confiança:** a faixa (alta, média ou baixa) em que a probabilidade do rótulo cai, com os limiares lidos da curva risco-cobertura na corrida de calibração; decide se o diagnóstico vai para revisão humana.

**Task Success (sucesso da tarefa):** proporção de cenários de falha em que o agente restaurou o fluxo de execução e o roteiro de teste concluiu sem erro, sobre o total de cenários submetidos. Nas quebras de contrato, conta o diagnóstico com a causa e o campo certos.

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) entrada nova, teste dos sinais.
     ! Motivo: é o teste que a regra L8 da Fase 5 usa para dizer se um lado foi mais rápido (decisão 132), descrito na seção 5.7; o glossário trazia os outros métodos de medida e não este. -->
**Teste dos sinais:** teste estatístico para medidas em pares que olha só para que lado cada par pendeu: conta quantos pares pendem para cada lado e calcula, pela distribuição binomial, a probabilidade de uma divisão tão desigual aparecer por acaso. Na Fase 5 os pares são os dez cenários, e a diferença menor que 5 s conta como empate e sai do teste.

**Tokenização:** conversão do texto em unidades discretas (tokens) antes de qualquer processamento pelo modelo de linguagem; é a unidade em que se contam a janela de contexto e o custo de cada inferência.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) termo novo: trace.
     ! Motivo: o plano da Pós-Fase 4 (pacote Q8) pede os termos da fase no glossário, e o texto passou a usá-los nas seções 5.8, 6.7 e 6.10.11. -->
**Trace (do Playwright):** gravação passo a passo que o navegador faz da execução de um roteiro; o agente pode gravá-la só quando o roteiro falha.

**Trilha de raciocínio aberta:** o registro, montado por código, do que o agente observou, recuperou e respondeu num caso, com um nó por decisão (alternativas, evidências, contraste, divergência e probabilidade do rótulo). Dela sai o relatório por caso para o desenvolvedor.

**Validação em código:** conferência determinística, escrita em código e não feita por outro modelo de linguagem, pela qual toda edição proposta na biblioteca precisa passar antes de ser incorporada.

# APÊNDICE A - Taxonomia de causas raiz

A taxonomia organiza as causas raiz em seis classes, cada uma com a pergunta que o analista faz para chegar a ela, e em três níveis de dificuldade. O modelo escolhe a causa de uma lista fechada de 23 nomes de domínio.

Tabela: As seis classes da taxonomia e a pergunta de cada uma
| Classe | Pergunta | O que cobre |
|---|---|---|
| Léxica | O corpo da resposta é sequer legível? | Falhas em que o dado não chega em forma processável |
| Sintática | A forma da resposta bate com a esperada? | Estrutura divergente: campo ausente, renomeado, aninhamento errado |
| Semântica | Os tipos e os domínios fazem sentido? | Forma correta, conteúdo incompatível: tipo trocado, valor fora do domínio, formato de data |
| Tradução | O mapeamento entre as camadas está correto? | Dado válido, porém traduzido errado: escala, unidade, chave de junção trocada |
| Tempo de execução | O comportamento no tempo e no estado está correto? | Latência, limite de requisições, cache servindo dado velho, duplicação |
| Efeito | O que o usuário de fato vê está correto? | Falha observável só na interface, sem erro de rede aparente |
Fonte: elaborado pelos próprios autores. <!-- fonte: módulo taxonomia.py do harness de experimentos (dicionário CLASSES), elaborado pelos autores -->

Tabela: Os três níveis de dificuldade
| Nível | Critério |
|---|---|
| Fácil | Sinal local e explícito: status de erro, corpo que não parseia, campo claramente ausente. Detectável por regra determinística |
| Médio | HTTP 200 e corpo válido, mas o contrato divergiu (tipo, enum, formato). Exige comparar com o contrato esperado |
| Difícil | HTTP 200, corpo válido e tipos corretos. A falha é de lógica ou estado, normalmente só visível cruzando duas requisições ou requisição contra a tela |
Fonte: elaborado pelos próprios autores. <!-- fonte: módulo taxonomia.py do harness de experimentos (dicionário NIVEIS), elaborado pelos autores -->

<!-- ! Alteração de IA - Revisar: (16/11/2026, Fase 5, adiantamento do pacote F6) a tabela das 23 causas passa de duas metades lado a lado (número e nome, duas vezes) a três colunas, com a explicação de uma linha de cada causa, e ganha o parágrafo acima dela, que diz de onde a explicação vem e o que ela não traz; o título e a fonte da tabela citam a coluna nova. As 23 linhas foram coladas por script a partir de `linha_de_base_manual.DEFINICAO_DAS_CAUSAS` e de `taxonomia.CAUSAS_RAIZ`, lidas do código-fonte, e conferidas pelo mesmo script depois (23 linhas, nenhuma diferente).
     ! Motivo: decisão 134 (ficha 76). O plano da Fase 5 dizia que a definição de cada causa entregue aos integrantes da linha de base manual viria deste apêndice, mas o apêndice só trazia os 23 nomes; as 23 explicações foram escritas no pacote F2 e aceitas pelo Eric como estão, e a decisão manda o apêndice ganhar a mesma coluna, para o documento e a folha do integrante dizerem a mesma coisa. Copiar por script evita que uma explicação digitada aqui fique diferente da que as pessoas recebem. -->
A tabela a seguir traz, ao lado de cada nome, a explicação de uma linha que os integrantes da linha de base manual recebem (seção 5.7). Ela diz só o que o nome significa: não cita campo, página nem a forma como a falha é armada nos cenários, e os exemplos são de fora das aplicações-alvo <!-- fonte: linha_de_base_manual.py (DEFINICAO_DAS_CAUSAS e o comentário acima dela); decisoes.md decisão 134; pendencias.md ficha 76 -->.

Tabela: As 23 causas raiz, na ordem da lista fechada que o modelo recebe, com o que cada nome quer dizer
| Número | Causa raiz | O que o nome quer dizer |
|---|---|---|
| 1 | corpo_nao_e_json | a resposta chega, mas o corpo não é JSON: vem uma página HTML ou um texto solto |
| 2 | corpo_vazio | a resposta chega sem nada no corpo |
| 3 | resposta_truncada | o corpo começa como JSON e é cortado antes do fim |
| 4 | codificacao_incorreta | as letras acentuadas chegam trocadas por outros símbolos |
| 5 | campo_ausente | um campo que o contrato exige não vem na resposta |
| 6 | campo_renomeado | o valor vem, mas num campo com um nome diferente do que o contrato diz |
| 7 | estrutura_aninhada_divergente | o campo vem dentro de outro objeto, ou num nível diferente do que o contrato diz |
| 8 | colecao_no_lugar_de_objeto | vem uma lista onde o contrato pede um objeto só, ou o inverso |
| 9 | tipo_divergente | o campo vem com um tipo diferente do que o contrato declara |
| 10 | valor_fora_do_dominio | o tipo está certo, mas o valor não é um dos permitidos, como uma opção que não existe |
| 11 | formato_de_data_divergente | a data vem escrita num formato diferente do que o contrato pede |
| 12 | nulo_inesperado | um campo obrigatório vem com o valor nulo |
| 13 | escala_ou_unidade_errada | o número vem em outra escala ou unidade, como gramas no lugar de quilos |
| 14 | chave_de_juncao_errada | o registro vem ligado ao item errado de outra tabela |
| 15 | contagem_inconsistente | a quantidade de itens que vem não é a que deveria vir |
| 16 | tempo_de_resposta_excedido | a resposta chega certa, mas demora mais do que o tempo aceito |
| 17 | limite_de_requisicoes | o servidor recusa a chamada por excesso de requisições (status 429) |
| 18 | dado_desatualizado | a resposta traz um dado antigo, que já mudou no banco |
| 19 | registro_duplicado | o mesmo registro vem mais de uma vez na resposta |
| 20 | erro_interno_do_servidor | o servidor falha ao atender a chamada e responde com erro (status 500) |
| 21 | recurso_inexistente | o endereço ou o registro pedido não existe (status 404) |
| 22 | localizador_quebrado | a página mudou e o seletor que o teste usa não acha mais o elemento |
| 23 | estado_da_tela_divergente | a resposta da API está certa, mas a tela mostra outra coisa |
Fonte: elaborado pelos próprios autores. <!-- fonte: módulos taxonomia.py (lista CAUSAS_RAIZ) e linha_de_base_manual.py (dicionário DEFINICAO_DAS_CAUSAS) do harness de experimentos, elaborado pelos autores -->

# APÊNDICE B - Onde está cada coisa no repositório

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o mapa ficou como estava; saiu só a data de dia da linha do hub e da seleção pelo Git, onde a corrida curta passou a ser chamada pelo que foi.
     ! Motivo: revisão final do documento (decisões 198 a 204): nenhuma data de dia fica fora do quadro das corridas do Apêndice C; este apêndice é o único lugar dos nomes de arquivo e de pasta, e por isso o mapa não muda. -->

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 3) duas linhas novas na tabela: as figuras e os detalhes técnicos.
     ! Motivo: a seção 6 passou a usar essas figuras, e o apêndice é onde o leitor confere de onde elas vêm. -->

<!-- ! Alteração de IA - Revisar: (05/11/2026, versão 2) três linhas novas na tabela: o relatório da Fase 4, as leituras em resultados_alvo/fase4 e a sessão de revisão da corrida 22. Item 12 da seção 15 do relatório da Fase 4.
     ! Motivo: as seções 6.7 e 6.9 passaram a depender desses arquivos, e o apêndice é onde o leitor confere de onde vieram os números. -->
<!-- ! Alteração de IA - Revisar: (24/11/2026, Fase 5, pacote F6) três linhas novas na tabela: o relatório da Fase 5, as leituras e os registros da fase em `resultados_alvo`, e o protocolo da linha de base manual com o tutorial e a planilha.
     ! Motivo: as seções 5.7, 6.8, 6.9 e 6.10.10 passaram a depender desses arquivos, e o apêndice é onde o leitor confere de onde vieram os números e o método. -->
O repositório público do projeto (EricDerre/TCC) tem uma cópia fiel no repositório da disciplina, na pasta projeto/. A tabela indica onde cada parte deste documento pode ser conferida.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) na linha da sessão de revisão da corrida 22, no mapa do Apêndice B, sai o endereço da página publicada.
     ! Motivo: o endereço era de uma página privada do claude.ai, que o leitor do documento não abre (apontado no parecer de uma IA de fora sobre o Word de um coautor, que o Eric trouxe em 26/11/2026, e conferido contra esta fonte); a planilha, as respostas, o parecer e o gerador da página estão no repositório, e a linha continua apontando para eles. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a linha do hub, no mapa do Apêndice B, ganha os arquivos dos diagramas e da hora de cada etapa e o registro das corridas do botão.
     ! Motivo: `hub_molde.py`, `etapas_ao_vivo.py` e `botao_do_hub.md` nasceram em 26/11/2026 (decisões 175 e 176) e o mapa não dizia onde estão. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a linha do hub e da seleção pelo Git, no mapa do Apêndice B, ganha os arquivos da central e a pasta da corrida curta.
     ! Motivo: a linha só apontava os arquivos do hub de revisão e as leituras da conta sobre o histórico; a central (decisão 170) e a corrida curta de 25/11/2026 (ficha 99) têm arquivos próprios, que o leitor do mapa não acharia. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) linhas novas no mapa: relatório da Pós-Fase 4, relatórios versão 3, árvores e camada de leitura, hub e seleção pelo Git, revisões humanas.
     ! Motivo: o mapa não apontava onde conferir o que as seções 5.8, 6.7 e 6.10.11 contam. -->
Tabela: Mapa do repositório
| O que | Onde |
|---|---|
| Aplicações-alvo e instalador | Programacao/CobaiaFront, Programacao/CobaiaAPI, install.py e run.py na raiz |
| Origem do site legado e o que este trabalho mudou nele | Programacao/CobaiaFront/ORIGEM.md |
| Harness de experimentos, taxonomia e bancos de casos | Programacao/AgenteCore/experimentos |
| Bibliotecas de documentação: original, por modelo e época, e cópia curada | Programacao/AgenteCore/base_conhecimento (original), Programacao/AgenteCore/experimentos/resultados_alvo/fase3/bibliotecas (por modelo e época) e Programacao/AgenteCore/biblioteca_producao (cópia curada) |
| Resultados das corridas na máquina-alvo | Programacao/AgenteCore/experimentos/resultados_alvo |
| Decisões numeradas e histórico por commit | Documentacao/memorial/1-decisoes-e-historico |
| Levantamentos bibliográficos e referências | Documentacao/memorial/2-pesquisa-e-literatura |
| Relatórios por fase, análise decisória e achados | Documentacao/memorial/3-resultados-e-analises |
| Relatório da Fase 4, com as regras R1 a R8 e as limitações | Documentacao/memorial/3-resultados-e-analises/fase-4-relatorio.md |
| Relatório da Fase 5, com as regras L1 a L15, as limitações, os desvios do plano e o incidente da corrida 28 | Documentacao/memorial/3-resultados-e-analises/fase-5-relatorio.md |
| Relatório da Pós-Fase 4, com os desvios do plano | Documentacao/memorial/3-resultados-e-analises/pos-fase-4-relatorio.md |
| Relatórios por caso na versão 3, árvores de decisão e camada de leitura dos verbetes | Programacao/AgenteCore/experimentos/resultados_alvo: pastas relatorios_v3 e arvores de fase4_tela_v4, fase4_ensaio_v4 e fase4_ineditos; Programacao/AgenteCore/biblioteca_producao_leitura |
| Hub de revisão e seleção de cenários pelo Git | Programacao/AgenteCore/experimentos: hub.py, hub_dados.py, hub_pagina.py, hub_revisao.py, hub_molde.py (os diagramas), etapas_ao_vivo.py (a hora de cada etapa) e impacto_git.py; leituras hub.md e conferencia_git.md em resultados_alvo/fase4; a central: run.py e Cobaia.py, na raiz, e testar_central.py; a corrida curta da seleção pelo Git em resultados_alvo/fase4_fumaca_q7; o registro das corridas lançadas pelo botão em resultados_alvo/fase4/botao_do_hub.md |
| Revisão humana dos relatórios e revisão às cegas das propostas da corrida 27 | Programacao/AgenteCore/experimentos/resultados_alvo: fase4/leitura_revisao_v3.md e fase4_analista/revisao_as_cegas.md |
| Instalador único: versões testadas e a prova em máquina limpa | install.py, instalador/, versoes.json e Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md |
| Figuras do documento e a tabela de cada uma | Documentacao/figuras e Documentacao/figuras/dados-das-figuras.md, gerados por Programacao/AgenteCore/experimentos/gerar_figuras_documentos.py |
| Scripts, configurações e valores de cada rodada | DETALHES-TECNICOS.md |
| Leituras das corridas da Fase 4 (tabelas e dados de cada corrida) | Programacao/AgenteCore/experimentos/resultados_alvo/fase4 |
| Leituras da Fase 5 (o agente, as pessoas e a comparação) e os registros da noite e das sessões | Programacao/AgenteCore/experimentos/resultados_alvo: fase5 (as três leituras), fase5_agente_b (corrida 28b), fase5_incidente_28 (leitura da corrida 28) e fase5_manual (sessões e perfil dos integrantes) |
| Sessão de revisão da corrida 22 (planilha, resposta do revisor, parecer do agente e relatórios) | Programacao/AgenteCore/experimentos/resultados_alvo/fase4: revisao_trilha.md, revisao_trilha_respostas.json, pre_analise_revisao_trilha.md e relatorios_revisao_trilha. Página gerada por ferramentas/sessao_revisao.py. |
| Especificação da trilha de raciocínio aberta e ferramental | Documentacao/memorial/5-metodo-e-ferramental |
| Protocolo da linha de base manual, tutorial do integrante e planilha das sessões | Documentacao/memorial/5-metodo-e-ferramental: protocolo-linha-de-base-manual.md, tutorial-do-integrante.md e planilha-linha-de-base-manual.csv |
| Roadmap, pendências em fichas e painel do projeto | Documentacao/memorial/roadmap.md, pendencias.md e Documentacao/dashboard |
| Este documento (texto fonte e gerador) | Documentacao/TCC - ABNT 14724 - V1.md e ferramentas/gerar_tcc_docx.py |
Fonte: elaborado pelos próprios autores.

# APÊNDICE C - As corridas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, o texto de abertura foi enxugado e diz por que faltam números na sequência; no quadro, a coluna de data ficou, e na coluna "Seção" as remissões a 6.5.1, 6.6.1 e 6.8.1 passaram a 6.5, 6.6 e 6.8 (as seções 6.7.1 a 6.7.6 continuam com o mesmo número).
     ! Motivo: revisão final do documento (decisões 198 a 204): as subseções 6.3.1, 6.4.1, 6.5.1, 6.6.1 e 6.8.1 se fundiram à seção de 2º nível; os leitores perguntaram por que o quadro começa na corrida 7 e salta para a 12; este quadro é o único lugar do documento que guarda a data de cada corrida. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) apêndice novo: o quadro das corridas.
     ! Motivo: decisão 187: "corrida N" fica como o nome de cada medida, e o documento passa a dizer o que cada corrida foi; o quadro foi montado só com o que o próprio documento e o roadmap dizem de cada corrida. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: saiu "em pasta nova" da linha de uma corrida.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
Cada corrida é uma medida do trabalho, numerada na ordem em que rodou; uma letra depois do número indica a mesma medida repetida com um ajuste. O quadro traz só as corridas que este documento lê, e os números que faltam na sequência são de corridas que o texto não lê uma a uma. A última coluna diz a seção em que cada corrida é lida.

Tabela: As corridas do trabalho
| Corrida | Data | O que mediu | Casos ou execuções | Vale como medida | Seção |
|---|---|---|---|---|---|
| 7 | 06/10/2026 | Confronto, nos inéditos da Fase 3-B, entre o qwen2.5-coder:7b e o qwen2.5:7b, cada um com a L1 dele (Ollama 0.34.4). | 36 inéditos | sim, e o Coder passou à frente dentro do ruído | 6.5 |
| 12 | 06/10/2026 | Gravou a probabilidade de cada token do rótulo nos casos que nenhuma biblioteca viu, com o qwen2.5:7b lendo a biblioteca original, a L1 inteira e a cópia curada da L1 (Ollama 0.34.4). | 72 casos (216 diagnósticos) | sim | 6.6 |
| 13 |  | Corrida prevista do colibri, motor que lê pesos do disco; foi cancelada por decisão do grupo, sem rodar. |  | não: cancelada por decisão do grupo, nunca rodou | 6.6 |
| 14 | 23/10/2026 | Ponte de versão para o Ollama 0.40.2, com os dois modelos da Fase 3-B contra a Fase 3, na L0. | 36 casos oficiais | sim | 6.5 |
| 15 | 23/10/2026 | Repetiu o confronto dos inéditos entre o qwen2.5-coder:7b e o qwen2.5:7b, com a L1 de cada um. | 36 inéditos (placar também nos 72 casos) | sim, e o saldo do Coder não separou os dois no teste pareado | 6.5 |
| 16 | 27/10/2026 | Calibrou o selo de confiança e escolheu quantos verbetes entregar ao modelo (3 contra 5) com o qwen2.5:7b, lendo os casos oficiais em texto. | 90 casos oficiais | sim | 6.7 e 6.7.1 |
| 17 | 26 e 27/10/2026 | Conferiu, sem modelo, quantos casos a falha injetada reproduz na tela quando o roteiro roda na página. | 72 casos de avaliação (37 com tela e modo, os 37 reproduzem) | sim | 6.7 e 6.7.1 |
| 18 | 01/11/2026 | Pôs o qwen2.5:7b para diagnosticar os casos que reproduzem lidos da tela e do caso escrito, na mesma sessão, para ver se a tela perde para o caso escrito. | 37 casos que reproduzem | sim, mas a regra da tela não piorar (R2) não foi cumprida e a corrida foi repetida | 6.7 e 6.7.1 |
| 18b | 01/11/2026 | Repetiu a leitura da tela e do caso escrito, com o qwen2.5:7b. | 37 casos que reproduzem | sim, com ressalva: os 37 prompts passaram do limite de tamanho do plano e a regra R2 não foi cumprida | 6.7 e 6.7.1 |
| 18c | 05/11/2026 | Repetiu a leitura da tela e do caso escrito com o caso ao vivo encurtado, para os prompts caberem no limite do plano (Ollama 0.40.14). | 37 casos que reproduzem | sim | 6.7 e 6.7.1 |
| 18d | 06/11/2026 | Repetiu a leitura com a busca de verbetes usando o que o caso ao vivo mede contra a referência, sem nada a mais no prompt; fechou a regra R2 no limite exato. | 37 casos que reproduzem | sim | 6.7 e 6.7.1 |
| 18e | 06/11/2026 | Leu da tela e do caso escrito os inéditos criados na Fase 4 que a busca nunca tinha visto, para conferir a busca em casos novos. | 25 inéditos que reproduzem | sim, com ressalva: 2 prompts passaram do limite por falta de teto nas listas | 6.7 e 6.7.1 |
| 19 | 01/11/2026 | Mediu, sem modelo, a cura de seletor do front legado: quatro roteiros, quatro modos de quebra, as duas formas de armar a quebra e cinco repetições. | 160 execuções | sim, com ressalva: os 100% de cura vêm do desenho da corrida | 6.7 e 6.7.1 |
| 20 | 03 e 04/11/2026 | Fez o modelo diagnosticar os casos de aprendizado e propor acréscimos à biblioteca, filtrados em código, e reavaliou o lote nos 36 inéditos da Fase 3-B (Ollama 0.40.14, depois de uma ponte de versão). | 54 casos de aprendizado, mais os 36 inéditos da Fase 3-B na reavaliação | sim, com ressalva: nenhum caso mudou de acerto com o lote | 6.7 e 6.7.2 |
| 21 | 04/11/2026 | Rodou o agente inteiro nos dez cenários escolhidos pelo grupo, seis de contrato e quatro de localizador, com uma repetição. | 10 execuções (dez cenários, uma repetição) | sim | 6.7 e 6.7.1 |
| 21b | 04/11/2026 | Repetiu os dez cenários no mesmo dia, com a correção da cura do login. | 10 execuções (dez cenários, uma repetição) | sim, com ressalva: 9 dos 10 prompts passaram do limite de tamanho do plano | 6.7 e 6.7.1 |
| 21c | 05/11/2026 | Repetiu os dez cenários com o caso ao vivo encurtado, com todos os prompts dentro do limite do plano. | 10 execuções (dez cenários, uma repetição) | sim | 6.7 e 6.7.1 |
| 21d | 06/11/2026 | Repetiu os dez cenários com os sinais novos da busca; é a leitura vigente do ensaio e o agente que a corrida 28b mediu depois. | 10 execuções (dez cenários, uma repetição) | sim | 6.7 e 6.7.1 |
| 22 | 04 e 05/11/2026 | Fez o qwen2.5:7b ler com a biblioteca de produção os casos oficiais de avaliação, a partir do caso escrito e sem gabarito no agente, para ver se os sinais de alerta da trilha coincidem com os erros reais (Ollama 0.40.14). | 36 casos oficiais de avaliação (277 inferências) | sim | 6.7 e 6.7.3 |
| 23 | 05/11/2026 | Experimento em texto com dois itens do prompt: um exemplar resolvido fixo no prompt e os rótulos das causas em palavras, comparado com a corrida 16 (Ollama 0.40.14). | 90 casos | sim, e nenhum dos dois itens se separou do acaso | 6.7 e 6.7.1 |
| 24 | 06/11/2026 | O agente leu em texto, com a biblioteca de produção, os inéditos criados na Fase 4, seis de cada classe de defeito (Ollama 0.40.14, k = 3). | 36 inéditos | sim, mas só numa condição: não mostra quanto a biblioteca ajuda nesses casos | 6.7 e 6.7.2 |
| 25 | 11/11/2026 | Experimento em texto: a biblioteca sem as notas que o modelo escreveu, comparada com a biblioteca inteira. | 72 casos | sim, e ficou dentro do ruído | 6.7 e 6.7.5 |
| 26 | 11 e 12/11/2026 | Experimento em texto: um segundo pedido ao modelo, só nos casos em que um sinal em código acendeu na primeira resposta. | 72 casos, com o segundo pedido em 24 | sim, e ficou dentro do ruído | 6.7 e 6.7.5 |
| 27 | 12/11/2026 | Experimento em texto: o modelo no papel de analista de documentação, propondo edições da biblioteca, com as propostas julgadas às cegas. | 54 casos de aprendizado | sim, e ficou dentro do ruído, com um revisor só | 6.7 e 6.7.5 |
| 28 | 18/11/2026 | Primeira noite do agente nos dez cenários da Fase 5, cinco repetições cada; guardada como incidente. | 50 execuções | não: lançada com o aplicativo do agente de apoio aberto e o Ollama reaproveitou o prompt lido nas repetições 2 a 5 | 6.8 |
| 28b | 18/11/2026 | Noite do agente nos dez cenários da Fase 5, cinco repetições, a frio (uma repetição por vez, com o modelo descarregado entre elas) e com o aplicativo do agente de apoio e o editor fechados; é a medida do agente contra as pessoas. | 50 execuções | sim | 6.8 |
Fonte: elaborado pelos próprios autores. <!-- fonte: elaborado pelos autores, a partir das seções 6.1 a 6.8 -->

# APÊNDICE D - Tabelas auxiliares por corrida

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) nesta seção, entraram as tabelas e os números que saíram do corpo: a leitura da tela e do caso escrito rodada a rodada, o tamanho do prompt, o complemento do ensaio dos dez cenários, o experimento de prompt e a geração das propostas do analista de documentação (seções 6.7.1 e 6.7.5); e, da seção 6.8, as tentativas de cada integrante, a comparação refeita sem a sessão de cada integrante, o tempo só com as medidas que tiveram Task Success e a conferência a frio da medição do agente. As tabelas que já estavam ficaram, agrupadas por fase, cada uma depois de uma frase que diz o que ela traz e a que seção serve; a tabela da corrida curta perdeu a data de dia no título.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram as rodadas de ajuste das corridas 18 a 18e e 21 a 21d contadas uma a uma no corpo e as tabelas auxiliares da Fase 5 no meio do resultado; o corpo ficou com o resultado e a remissão, e o número de cada rodada veio para cá, para nenhum resultado sumir do documento. -->
<!-- ! Alteração de IA - Revisar: (27/11/2026, versão 6) apêndice novo: as tabelas auxiliares por corrida, que estavam na seção 6.10.
     ! Motivo: decisão 186: as tabelas que a análise não comenta uma a uma (o número bruto por corrida) saíram do capítulo 6 para este apêndice. -->
Este apêndice traz o número bruto de cada corrida que as seções 6.7 e 6.8 leem e comentam: primeiro as rodadas de ajuste da Fase 4, depois a medida da Fase 5 e, por fim, a corrida curta da seleção de cenários pelo Git.

**Fase 4: a leitura da tela e do caso escrito, rodada a rodada.** A tabela seguinte traz as cinco rodadas da comparação entre o caso montado a partir da tela e o caso escrito (seção 6.7.1): quatro nos 37 casos de avaliação que reproduzem na tela e uma nos 25 inéditos que reproduzem. Nela, "perde" conta os casos que só o caso escrito acerta, e "ganha", os que só a tela acerta; a regra dessa comparação está na tabela das regras da seção 6.7.4.

Tabela: A leitura da tela e do caso escrito, rodada a rodada (corridas 18 a 18e)
| Corrida | O que mudou | Casos | Certos na tela | Certos no caso escrito | A tela perde e ganha | Valor-p |
|---|---|---|---|---|---|---|
| 18 | Primeira leitura da tela | 37 | 16 (43,2%) | 83,8% | perde 16 e ganha 1 | 0,0003 |
| 18b | O caso ao vivo passa a levar o que mudou contra a tela normal | 37 | 26 (70,3%) | 31 (83,8%) | perde 7 e ganha 2 (soma 9) | 0,180 |
| 18c | O caso ao vivo é encurtado, para o prompt caber no limite | 37 | 27 | 30 | soma 7 | 0,453 |
| 18d | A busca passa a usar o que o caso mede contra a tela normal | 37 | 32 (86,5%) | 30 (81,1%) | perde 3 e ganha 5 (soma 8) | 0,727 |
| 18e | A mesma leitura, nos inéditos que a busca nunca tinha visto | 25 | 22 (88,0%) | 18 (72,0%) | perde 0 e ganha 4 | 0,125 |
Fonte: elaborado pelos próprios autores. <!-- fonte: roadmap.md §2.10, §2.16, §2.19 e §2.21; fase-4-relatorio.md §5, bloco tb_f4_tela_resumo; leituras `tela.md`, `tela_v2.md`, `tela_v3.md`, `tela_v4.md` e `tela_ineditos.md` de `resultados_alvo/fase4`; dados-das-figuras.md, "O agente acerta tanto lendo da tela?" -->

O rótulo foi o mesmo nos dois lados em 26 de 37 casos na corrida 18b, em 28 de 37 na 18c e na 18d e em 19 de 25 na 18e <!-- fonte: fase-4-relatorio.md §5, bloco tb_f4_tela_resumo; roadmap.md §2.16, §2.19 e §2.21 -->. Na corrida 18, em 22 dos 37 casos, sem diferença de campo contra o contrato, a poda do corpo levou ao modelo o primeiro produto normal da lista <!-- fonte: roadmap.md §2.10; decisoes.md decisão 81 -->. Na 18b, as discordâncias vieram, na maior parte, de confusão entre rótulos vizinhos. O molde do sintoma não passou por terceira revisão, porque descrever melhor sem citar a causa começaria a escrever a resposta no sintoma; ele só foi revisto para ser encurtado <!-- fonte: fase-4-relatorio.md §5; decisoes.md decisões 82 e 90 -->. A 18c trocou também a versão do runtime do modelo e a biblioteca, e no caso escrito a causa mudou em 1 dos 37 casos. Nela, com o verbete certo no contexto, a tela acertava 19 de 21 e o caso escrito, 26 de 27; sem ele, 8 de 16 e 4 de 10 <!-- fonte: roadmap.md §2.16 -->.

**Tamanho do prompt e tempo por caso na tela.** Na corrida 18b, os 37 prompts tinham de 1595 a 2034 tokens, todos acima do limite de 1409, e o tempo por caso na tela foi de 82,5 s. Na 18c, com o caso encurtado, ficaram entre 1069 e 1373 tokens, e o tempo caiu para 52,0 s <!-- fonte: roadmap.md §2.16 -->. Na 18d, ficaram entre 1069 e 1385 tokens, com 59,2 s por caso na tela e 58,0 s no caso escrito <!-- fonte: roadmap.md §2.19; resultados_alvo/fase4/tela_v4.md -->. Antes do corte, uma medida sem modelo nos prompts guardados, com os tokens estimados, mostrou que reduzir só a árvore não bastava. Reduzida ao título e ao que difere da referência em modo normal, ela ainda deixava acima do limite 12 de 37 prompts da tela (18b) e 5 de 10 do ensaio dos dez cenários (21b); sem nenhuma árvore, ficavam 4 e 1. Tirando também a linha de observação adicional e as listas de itens a menos e a mais do sintoma, sobravam 1 e 3, que o corte em código trata <!-- fonte: prompt_tela_blocos.json (cenários arvore, sem_arvore e arvore_observacao_sintoma das corridas 18b e 21b); decisoes.md decisão 90 -->.

**Fase 4: o ensaio dos dez cenários.** A tabela seguinte traz o Task Success e o MTTR das quatro rodadas do ensaio dos dez cenários com o agente inteiro (seção 6.7.1), no geral e por tipo de cenário.

<!-- ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacote Q8) a tabela do ensaio ganha as linhas das corridas 21c e 21d, copiadas por script dos blocos tb_f4_cenarios_resumo e tb_f4_cenarios_por_tipo das leituras `cenarios_v3.md` e `cenarios_v4.md`.
     ! Motivo: a tabela parava na corrida 21b, que deixou de ser a leitura vigente em 05/11/2026. -->
Tabela: Ensaio dos dez cenários da Fase 5 (corridas 21, 21b, 21c e 21d)
| Corrida e recorte | Execuções | Task Success | Wilson 95% (%) | MTTR médio (s) | Reamostragem 95% (s) | MTTR mediano (s) |
|---|---|---|---|---|---|---|
| 21, todos os cenários | 10 | 9 | 59,6 a 98,2 | 101,1 | 88,8 a 111,9 | 106,5 |
| 21b, todos os cenários | 10 | 10 | 72,2 a 100,0 | 105,2 | 90,6 a 118,0 | 114,3 |
| 21b, contrato: da detecção ao diagnóstico conferido | 6 | 6 | 61,0 a 100,0 | 114,7 | 97,1 a 128,0 | 120,3 |
| 21b, localizador: da detecção à reexecução validada | 4 | 4 | 51,0 a 100,0 | 90,8 | 70,0 a 110,5 | 90,9 |
| 21c, todos os cenários | 10 | 10 | 72,2 a 100,0 | 72,5 | 63,9 a 80,0 | 72,6 |
| 21c, contrato: da detecção ao diagnóstico conferido | 6 | 6 | 61,0 a 100,0 | 79,9 | 74,4 a 86,0 | 78,1 |
| 21c, localizador: da detecção à reexecução validada | 4 | 4 | 51,0 a 100,0 | 61,5 | 48,0 a 70,2 | 66,0 |
| 21d, todos os cenários (leitura vigente) | 10 | 10 | 72,2 a 100,0 | 74,0 | 64,9 a 81,8 | 73,3 |
| 21d, contrato: da detecção ao diagnóstico conferido | 6 | 6 | 61,0 a 100,0 | 81,5 | 75,2 a 88,5 | 79,2 |
| 21d, localizador: da detecção à reexecução validada | 4 | 4 | 51,0 a 100,0 | 62,7 | 48,9 a 71,6 | 67,6 |
Fonte: elaborado pelos próprios autores. <!-- fonte: relatório da Fase 4 (Memorial), seção 8, blocos tb_f4_cenarios_resumo e tb_f4_cenarios_por_tipo gerados por avaliar_fase4.py; roadmap, seção 2.13, para a corrida 21. As corridas 21c e 21d vêm das leituras `cenarios_v3.md` e `cenarios_v4.md` de `resultados_alvo/fase4`, mesmos blocos; fase-4-relatorio.md §8, blocos tb_f4_cenarios_resumo e tb_f4_cenarios_por_tipo; roadmap.md §2.13 -->

**Ensaio dos dez cenários: o que a tabela não mostra.** Na corrida 21, o MTTR médio foi de 101,1 s nas 9 execuções que chegaram ao fim do cronômetro. Entre a 21 e a 21b, o rótulo se repetiu em 10 de 10 cenários e a resposta inteira em 4 de 10: com temperatura 0,1, o texto varia sem mudar a causa. Na 21b, o diagnóstico levou de 61,0 a 133,4 s, e descontado ele sobram de 2,0 a 3,6 s; os prompts tinham de 1219 a 1950 tokens de entrada <!-- fonte: fase-4-relatorio.md §8 -->. Na 21c, o maior prompt teve 1340 tokens, e na 21d, 1385. O rótulo foi o mesmo nos 10 cenários nas duas, e o verbete certo, que chegava em 9 dos 10 cenários, passou a chegar nos 10 na 21d <!-- fonte: roadmap.md §2.17 e §2.20 -->.

**Experimento de prompt (corrida 23).** Nos 90 casos oficiais, com a biblioteca da calibração, o exemplar resolvido fixo no prompt deu 70 acertos, contra 68 (b = 6, c = 4, p = 0,754), e os rótulos das causas em palavras, 67 (b = 5, c = 6, p = 1,000). Nos 36 casos de avaliação, foram 31 acertos na calibração, 29 com o exemplar e 30 com os rótulos em palavras. O exemplar não puxa a resposta para a causa dele, respondida 3 vezes, como na calibração, e acrescenta cerca de 176 tokens ao prompt. Com os rótulos em palavras, 87 das 90 respostas vieram em palavras <!-- fonte: roadmap.md §2.18; fase-4-relatorio.md §4.1 -->.

**O modelo como analista de documentação (corrida 27): a geração das propostas.** Nos 54 casos de aprendizado, o modelo devolveu 34 propostas, 19 sinais de busca e 15 notas, e 20 respostas sem proposta válida. Passam 8 propostas nos filtros em código da biblioteca, e 4, nos cinco portões de edição, as conferências em código por que uma proposta passa para entrar na biblioteca. Cada chamada leu 1153,5 tokens e escreveu 110, na mediana, em 49,36 s; na medida da biblioteca em produção (corrida 20), foram 2358 tokens lidos, 361 escritos e 158,22 s <!-- fonte: roadmap.md §2.25 -->. O julgamento das propostas está na seção 6.7.5.

**Fase 5: tempo e Task Success por cenário.** A tabela seguinte traz, cenário a cenário, o MTTR do agente na medição a frio (corrida 28b) e o tempo das pessoas na linha de base manual, com a diferença entre os dois e o Task Success de cada lado. Ela detalha a comparação da seção 6.8, e o veredito do Task Success entre os dois lados depende da sessão de um integrante.

Tabela: Tempo e Task Success por cenário, do agente e das pessoas
| Cenário | Tipo | MTTR médio do agente (s) | Do menor ao maior, agente (s) | Tempo médio das pessoas (s) | Do menor ao maior, pessoas (s) | Diferença, pessoas menos agente (s) | Task Success, agente e pessoas |
|---|---|---|---|---|---|---|---|
| Resposta cortada no meio | contrato | 81,7 | 78,7 a 85,9 | 109,6 | 50,2 a 151,5 | 27,9 | 4 de 5 e 1 de 3 |
| Campo sumiu da resposta | contrato | 67,0 | 66,4 a 67,8 | 111,3 | 95,0 a 127,7 | 44,4 | 5 de 5 e 1 de 3 |
| Campo mudou de nome | contrato | 65,3 | 64,9 a 65,9 | 236,5 | 211,5 a 261,5 | 171,2 | 5 de 5 e 2 de 3 |
| Campo mudou de tipo | contrato | 66,7 | 66,0 a 67,6 | 189,0 | 51,4 a 260,6 | 122,3 | 5 de 5 e 0 de 3 |
| Preço na escala errada | contrato | 80,4 | 78,8 a 82,9 | 280,6 | 35,2 a 454,5 | 200,2 | 5 de 5 e 1 de 3 |
| API devolve erro 500 | contrato | 76,6 | 75,0 a 77,3 | 121,8 | 37,8 a 174,9 | 45,2 | 5 de 5 e 1 de 3 |
| Busca | localizador | 65,4 | 64,9 a 65,8 | 385,3 | 289,5 a 481,0 | 319,8 | 5 de 5 e 2 de 3 |
| Login do administrador | localizador | 39,0 | 38,5 a 40,3 | 150,1 | 144,6 a 155,7 | 111,2 | 5 de 5 e 2 de 3 |
| Lista de produtos do administrador | localizador | 60,3 | 60,1 a 60,6 | 331,2 | 258,7 a 403,7 | 270,9 | 5 de 5 e 2 de 3 |
| Reserva do cliente | localizador | 61,0 | 60,0 a 63,1 | 281,6 | 167,7 a 395,4 | 220,6 | 5 de 5 e 2 de 3 |
Fonte: elaborado pelos próprios autores. Nota: os nomes dos cenários são os da figura da seção 6.8; a comparação do Task Success entre os dois lados é lida com a ressalva de que o veredito depende da sessão de um integrante (seção 6.8). <!-- fonte: leitura da comparação em `resultados_alvo/fase5/medicao.json` (campos tempo.por_cenario e task_success.por_cenario), gerada por avaliar_fase5.py; os nomes dos cenários são os da figura da seção 6.8. A comparação do Task Success entre os dois lados é lida com a ressalva de que o veredito depende da sessão de um integrante (seção 6.8); resultados_alvo/fase5/medicao.json, campos tempo.por_cenario e task_success.por_cenario; fase-5-relatorio.md §6, blocos tb_f5_medicao_tempo_por_cenario e tb_f5_medicao_task_success_por_cenario; Documentacao/figuras/dados-das-figuras.md (nomes dos cenários) -->

**Fase 5: as tentativas de cada integrante.** A tabela descreve as três sessões da linha de base manual; o integrante é um número, e nenhum nome é ligado a ele. O integrante 2, cuja sessão entrou fora de duas regras do protocolo (seção 6.8), não corrigiu nenhum cenário: entregou 4 cenários de contrato, com 43,6 s de média, e deixou 6 sem entrega. <!-- fonte: resultados_alvo/fase5/manual.json, campos por_integrante e linhas.sem_fim; fase-5-relatorio.md §5 ("Os três integrantes saíram muito diferentes") -->

Tabela: As tentativas de cada integrante (só descrição; o integrante é um número)
| Integrante | Tentativas | Corrigidas | Com fim de cronômetro | Tempo médio de quem chegou ao fim (s) |
|---|---|---|---|---|
| 1 | 10 | 5 | 10 | 213,9 |
| 2 | 10 | 0 | 4 | 43,6 |
| 3 | 10 | 9 | 10 | 278,2 |
Fonte: elaborado pelos próprios autores. <!-- fonte: leitura das pessoas em `resultados_alvo/fase5/manual.json` (campo por_integrante), gerada por avaliar_fase5.py; fase-5-relatorio.md §5, bloco tb_f5_manual_por_integrante -->

**Fase 5: a comparação refeita sem a sessão de cada integrante.** A tabela seguinte serve à ressalva da seção 6.8: o veredito do Task Success depende da sessão de um integrante. A conta é exploratória, no sentido do Apêndice E. Em cada linha, as regras da comparação são aplicadas às medidas dos dois integrantes que sobram. Sem a sessão do integrante 2, o Task Success fica sem veredito, porque a regra pede pelo menos 6 cenários em que as parcelas dos dois lados diferem; no tempo, o veredito continua a favor do agente nas três linhas.

Tabela: A comparação refeita sem a sessão de cada integrante (conta exploratória, feita depois de ver os números; não é o veredito da leitura)
| Sessão retirada | Corrigidas das pessoas que sobram | Diferença média do tempo, pessoas menos agente (s) | Cenários com o agente mais rápido | p do teste dos sinais no tempo | Cenários com a parcela do agente maior, e iguais | p do teste dos sinais no Task Success | O que a regra do Task Success daria |
|---|---|---|---|---|---|---|---|
| a do integrante 1 | 9 de 20 | 171,1 | 10 | 0,0020 | 10 e 0 | 0,0020 | veredito: o agente resolveu mais |
| a do integrante 2 | 14 de 20 | 179,7 | 10 | 0,0020 | 5 e 5 | 0,0625 | sem veredito (menos de 6 cenários diferentes) |
| a do integrante 3 | 5 de 20 | 109,3 | 10 | 0,0020 | 10 e 0 | 0,0020 | veredito: o agente resolveu mais |
Fonte: elaborado pelos próprios autores. Nota: nas três linhas, a regra do veredito do tempo continua a favor do agente. <!-- fonte: leitura da comparação em `resultados_alvo/fase5/medicao.json` (campos sem_um_integrante e nota_sem_um_integrante), gerada por avaliar_fase5.py; a regra do veredito do tempo é a L9 e a do Task Success, a L11 (Apêndice E); fase-5-relatorio.md §6, bloco tb_f5_medicao_sem_um_integrante; decisoes.md decisão 151 -->

**Fase 5: o tempo só com as medidas que tiveram Task Success.** A leitura traz esta conta como descrição, e não como veredito: só com as medidas que tiveram Task Success, o tempo médio do agente é de 66,3 s, em 10 cenários, e o das pessoas, de 246,0 s, em 9, com diferença de 179,7 s. <!-- fonte: resultados_alvo/fase5/medicao.json, campo tempo.estrita; fase-5-relatorio.md §6, bloco tb_f5_medicao_descricao -->

**Fase 5: a conferência de que a medição do agente rodou a frio.** A medição do agente (corrida 28b) vale pelas conferências da própria leitura: 50 de 50 execuções gravadas, uma versão só do runtime (Ollama 0.40.16) e uma do navegador, o banco de dados com o mesmo hash no começo das cinco repetições e as cinco repetições a frio. Que o agente é o mesmo do ensaio vigente dos dez cenários é conferido em código antes de a medição começar. Em cada repetição, 1505 dos 11966 tokens de entrada vieram do que o Ollama tinha guardado (12,6%), nenhum deles na primeira inferência: é o começo do prompt que os cenários dividem, reaproveitado de um cenário para o outro dentro da repetição. A tabela seguinte traz os valores de cada repetição. <!-- fonte: resultados_alvo/fase5/agente.json, campos noite (execuções, versões e hash do banco) e noite.frio.por_repeticao (tokens_entrada, tokens_em_cache, parcela_em_cache_pct, cache_na_primeira_inferencia e prefill_s); fase-5-relatorio.md §4 ("Leitura do lado do agente") -->

Tabela: A conferência de que cada repetição da corrida 28b rodou a frio
| Repetição | Tokens de entrada | Tokens que vieram do que o Ollama tinha guardado | Parcela guardada (%) | Guardados na primeira inferência | Leitura do prompt, somada (s) | A frio |
|---|---|---|---|---|---|---|
| 1 | 11966 | 1505 | 12,6 | 0 | 474,2 | sim |
| 2 | 11966 | 1505 | 12,6 | 0 | 473,8 | sim |
| 3 | 11966 | 1505 | 12,6 | 0 | 468,8 | sim |
| 4 | 11966 | 1505 | 12,6 | 0 | 471,0 | sim |
| 5 | 11966 | 1505 | 12,6 | 0 | 474,4 | sim |
Fonte: elaborado pelos próprios autores. <!-- fonte: leitura do agente em `resultados_alvo/fase5/agente.json` (campo noite.frio.por_repeticao), gerada por avaliar_fase5.py; resultados_alvo/fase5/agente.json, campo noite.frio; fase-5-relatorio.md §4, bloco tb_f5_agente_frio -->

**Seleção de cenários pelo Git: a corrida curta, cenário a cenário.** A tabela seguinte traz, para cada um dos dez cenários da corrida curta em que a seleção pelo Git decidiu a corrida, como a falha foi detectada, o Task Success e se o trace foi gravado. Ela detalha o que o Apêndice F conta da corrida curta, a que a seção 6.7.6 remete.

Tabela: A corrida curta da seleção pelo Git, cenário a cenário (uma execução de cada; os tempos não valem como medida)
| Cenário | Tipo | Como a falha foi detectada | Task Success | Trace gravado |
|---|---|---|---|---|
| Resposta cortada no meio | contrato | a conferência do roteiro falhou | sim | sim |
| Campo sumiu da resposta | contrato | a conferência do roteiro falhou | sim | sim |
| Campo mudou de nome | contrato | a conferência do roteiro falhou | sim | sim |
| Campo mudou de tipo | contrato | só na resposta da API; o roteiro passou | sim | não |
| Preço na escala errada | contrato | só na resposta da API; o roteiro passou | sim | não |
| API devolve erro 500 | contrato | a conferência do roteiro falhou | sim | sim |
| Busca | localizador | o passo do localizador falhou | sim | sim |
| Login do administrador | localizador | o passo do localizador falhou | sim | sim |
| Lista de produtos do administrador | localizador | o passo do localizador falhou | sim | sim |
| Reserva do cliente | localizador | o passo do localizador falhou | sim | sim |
Fonte: elaborado pelos próprios autores. Nota: os nomes dos cenários são os da figura da seção 6.8. <!-- fonte: registros `cenarios.jsonl` e `impacto_git.json` e a pasta `traces` de `resultados_alvo/fase4_fumaca_q7`; os nomes dos cenários são os da figura da seção 6.8 -->

# APÊNDICE E - Protocolo da linha de base manual e regras de leitura da Fase 5

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) apêndice novo, montado com o que saiu da seção 5.7: o protocolo da linha de base manual (quem participa, perfil, tutorial e treino, o que é capturado antes, o que a página leva, como a sessão corre, o aviso de que algo de fora atrapalhou, onde a sessão fica guardada, como é trazida e conferida e como as sessões aconteceram) e o quadro das regras de leitura L1 a L15, com o que entrou na leitura depois de fixadas.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram o passo a passo da sessão como operação, e não método, e as quinze regras numeradas como mais de 1.800 palavras da Metodologia; no corpo ficou o que o leitor precisa para confiar na medida, com as regras ditas em palavras, e este apêndice é o único lugar do documento com os códigos L1 a L15. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) este apêndice foi enxugado: ficaram o protocolo em resumo (o que a pessoa recebe e o que não recebe, o material capturado antes, a ordem sorteada, o treino, o limite de tempo, o relógio, o que conta como corrigido, o empate de 5 s e o que fugiu do protocolo), a tabela das regras L1 a L15 inteira e, em poucas frases, o que entrou depois de fixadas as regras; saíram o passo a passo da página, o tutorial item a item, os lugares em que a sessão fica guardada, como ela é trazida e conferida e o que repetia a tabela.
     ! Motivo: ficha 141 e decisão 206: com o detalhe que saiu do corpo, os apêndices foram de 9 para 29 páginas e o documento ficou maior que a versão 7; o autor escolheu deixar aqui o essencial, e o passo a passo completo continua no repositório. -->

Este apêndice traz o protocolo da linha de base manual e o quadro das regras de leitura da Fase 5.

**Protocolo da linha de base manual.** O protocolo foi escrito antes das sessões: três integrantes, identificados só por número, fazem os dez cenários numa ordem sorteada, cada um numa página própria. A página leva o tutorial e o material de cada cenário, capturado antes na máquina-alvo, com a falha armada como na corrida do agente: a imagem da tela e a chamada à API ou o HTML do passo que quebrou. A pessoa não recebe a resposta esperada nem a biblioteca do agente. <!-- fonte: protocolo-linha-de-base-manual.md, cabeçalho, §4 (itens 2 e 4), §5 e §11 ("O que roda antes" e "O que a página leva"); plano-aprovado-fase-5.md §4.1; decisoes.md decisões 131, 135 e 136 -->

Antes vem um treino sem cronômetro. O relógio, com limite de 10 minutos por cenário, vai da abertura do cenário à entrega, no contrato, ou ao seletor que passa, no localizador. No contrato, a pessoa entrega uma vez uma das 23 causas (Apêndice A) e o campo afetado, e o acerto segue a regra do agente. No localizador, vale o seletor que passa no HTML capturado e no roteiro do agente. Diferença menor que 5 s é empate (regra L8). <!-- fonte: protocolo-linha-de-base-manual.md §5 (Treino), §6, §7 e §11 ("Como a sessão corre" e "Como a sessão vem para cá"); linha_de_base_manual.py (LIMITE_S); avaliar_fase5.py (EMPATE_S) -->

Duas coisas fugiram do protocolo, decididas antes de abrir os tempos. Um integrante previsto já tinha lido a lista dos cenários, e entra só a sessão de um substituto. Em outra sessão, a pessoa também tinha lido a lista e o treino veio sem o exercício de seletor; sem substituto, a sessão entra com as duas coisas declaradas. O protocolo completo e o tutorial estão no repositório (Apêndice B). <!-- fonte: fase-5-relatorio.md §2.4 ("Como as sessões aconteceram" e o perfil dos três); decisoes.md decisões 149 e 150 -->

**Regras de leitura da Fase 5.** As quinze regras foram fixadas, escritas em código e testadas com dados fictícios antes de qualquer medida. O L é de leitura, e não o das cópias L0 a L3 da biblioteca. <!-- fonte: plano-aprovado-fase-5.md §2 (princípio 1) e §5; decisoes.md decisões 132 e 133; avaliar_fase5.py e testar_fase5.py -->

Tabela: As regras de leitura da Fase 5, fixadas antes da medida
| Regra | O que fixa |
|---|---|
| L1 | O que é uma medida. Do agente, cada uma das 50 execuções (dez cenários, cinco repetições). Das pessoas, cada uma das 30 tentativas (dez cenários, três integrantes). Uma pessoa não repete cenário, porque depois da primeira vez já sabe a resposta. |
| L2 | A unidade é o cenário. As cinco repetições do agente no mesmo cenário não são independentes, porque o prompt é o mesmo e a temperatura é baixa: quando o ensaio dos dez cenários foi repetido, o rótulo do diagnóstico se repetiu de uma corrida para a outra. Os três integrantes resolvem a mesma falha. Por isso todo intervalo do tempo e todo veredito tratam o cenário como a unidade, com dez cenários, seis de contrato e quatro de localizador. Contar as 50 execuções como 50 medidas independentes daria intervalos estreitos demais. |
| L3 | O MTTR do agente. Por execução, o MTTR que o executor grava: da detecção ao diagnóstico conferido em código, no contrato, ou à reexecução validada, descontada a restauração do banco, no localizador. Por cenário, a média das repetições que chegaram ao fim, com o mínimo e o máximo ao lado. No geral e por tipo de cenário, a média das médias dos cenários, e não a média de todas as medidas. |
| L4 | O tempo das pessoas. Por tentativa, o fim menos o início, descontado o tempo de restaurar o banco, quando houver. Por cenário, a média dos integrantes que chegaram ao fim, com o mínimo e o máximo. No geral e por tipo de cenário, a média das médias dos cenários. |
| L5 | O Task Success. Do agente, sobre as 50 execuções; das pessoas, sobre as 30 tentativas; no geral e por tipo, com intervalo de Wilson de 95%. Ao lado, a contagem por cenário: em quantos dos dez o agente acertou as cinco repetições, e em quantos os três integrantes acertaram. |
| L6 | Quem não chega ao fim. A execução do agente em que o cronômetro não chega ao fim e a tentativa que estoura os 10 minutos ficam fora da média do tempo e continuam no Task Success, como não corrigidas. A leitura traz uma segunda conta, declarada como piso: cada medida sem fim entra com 600 s, o próprio limite, dos dois lados. |
| L7 | Os intervalos. Task Success: Wilson de 95%. Tempo médio do agente, das pessoas e da diferença: reamostragem dos cenários, com 2000 reamostras e semente fixa, sorteando dentro de cada tipo para a mistura de seis e quatro não mudar; o intervalo vai do percentil 2,5 ao percentil 97,5. Por cenário não há intervalo: com cinco ou três medidas, mostram-se o mínimo, a média e o máximo. |
| L8 | A comparação do tempo. Por cenário, a diferença entre o tempo médio das pessoas e o MTTR médio do agente, e a razão entre os dois. No geral, a média das dez diferenças com o intervalo da regra L7, a razão entre as duas médias e o teste exato dos sinais, bilateral, sobre os dez cenários. O cenário em que a diferença das médias é menor que 5 s, a folga dada ao cronômetro das pessoas, que inclui o tempo de registrar a resposta, conta como empate e sai do teste. O cenário em que só um lado chegou ao fim conta para esse lado no teste e fica fora da média das diferenças; aquele em que nenhum dos dois chegou ao fim também sai do teste. |
| L9 | O que conta como diferença. A leitura só afirma que um lado repara mais rápido quando o intervalo de 95% da diferença média não contém zero e o teste dos sinais dá p abaixo de 0,05. A leitura em código, escrita antes de qualquer medida, pede ainda que a maioria dos cenários aponte para o mesmo lado que a média, caso que o plano não escreveu. Com dez cenários e nenhum empate, o teste pede nove ou dez cenários na mesma direção (p = 0,0215 e p = 0,002); com oito de dez, p = 0,1094. Se o intervalo contém zero, a leitura diz que a diferença está dentro do ruído. Se não contém e outra condição falha, diz que a média pende para um lado sem que a direção se repita em cenários suficientes, e não dá veredito. Nos três casos os números são mostrados, e a frase de cada caso sai do código, para a conclusão não ser redigida depois de ver os números. A segunda conta, a do piso, mostra também o que a regra daria, com o aviso de que não é o veredito da leitura. |
| L10 | Por tipo de cenário, sem veredito. Com seis cenários, o teste dos sinais só chega a 0,05 com os seis na mesma direção (p = 0,0312), e com quatro não chega nunca (quatro de quatro dá p = 0,125). Contrato e localizador são mostrados lado a lado, com os intervalos, e o texto não afirma diferença por tipo. |
| L11 | A comparação do Task Success. Os dois números lado a lado, com o intervalo de Wilson. Por cenário, a parcela do agente, sobre cinco, contra a das pessoas, sobre três, e o teste dos sinais sobre os cenários em que as duas parcelas diferem. Com menos de seis cenários diferentes o teste não tem como chegar a 0,05 (cinco de cinco dá p = 0,0625), e a leitura diz que não há veredito. |
| L12 | O ruído de cada lado. Em cada cenário, a amplitude entre as repetições do agente e a amplitude entre as pessoas, com a indicação de se as duas faixas se cruzam. É descrição, e não regra de veredito. |
| L13 | O que é só descrição. O tempo das pessoas pela posição na ordem, do primeiro ao décimo cenário de cada uma, para mostrar o aprendizado; o tempo total da execução do agente, que inclui a detecção; uma segunda leitura do tempo só com as medidas que tiveram Task Success, que é a leitura estrita da definição do projeto de pesquisa; e o rótulo do diagnóstico em cada repetição. |
| L14 | O que anula uma medida. Uma medida das pessoas só é anulada por falha do protocolo anotada na hora, antes de qualquer número ser lido, como equipamento que travou, falha armada errado ou interrupção de fora. As anuladas são contadas à parte e não são substituídas. Do lado do agente, nenhuma execução é anulada: o que falhar aparece como falhou. |
| L15 | Nada é escolhido depois. As contas das regras L3 a L11 são as do código testado antes das medidas. Uma conta que só for pensada depois de ver os números entra marcada como exploratória. |
Fonte: elaborado pelos próprios autores.

<!-- fonte: plano-aprovado-fase-5.md §5, regras L1 a L15, e §12, item 10; roadmap.md §2, linha da corrida 21c (o rótulo igual ao da 21b nos dez cenários); avaliar_fase5.py (resumir_lado, reamostrar_por_tipo, direcao_do_tempo, teste_dos_sinais, EMPATE_S, regra_l9, comparar, minimo_de_cenarios_para_veredito, LIMITE_S e MARCA_ANULADA); avaliar_fase4.py (REAMOSTRAS e SEMENTE_DA_REAMOSTRAGEM); avaliar.py (mcnemar_exato), valores de p calculados por script em 16/11/2026 com (9, 1), (10, 0), (8, 2), (6, 0), (4, 0) e (5, 0); protocolo-linha-de-base-manual.md §8 ("Linha anulada") -->

**O que entrou depois de fixadas as regras.** Duas coisas entraram depois, sem mudar veredito. A primeira confere que a medição do agente rodou a frio: na corrida 28, o Ollama reaproveitou o prompt nas repetições 2 a 5, e a corrida 28b descarrega o modelo entre elas. <!-- fonte: fase-5-relatorio.md §2.3, §4 (bloco tb_f5_agente_frio) e §8 (desvios 29 e 30); resultados_alvo/fase5/agente.json, campo noite.frio; decisoes.md decisões 145 e 146 --> A segunda é a conta exploratória sem a sessão de cada integrante, que a regra L15 manda marcar. <!-- fonte: fase-5-relatorio.md §6 (bloco tb_f5_medicao_sem_um_integrante) e §8 (desvio 35); resultados_alvo/fase5/medicao.json, campo sem_um_integrante; decisoes.md decisão 151 --> As regras L12 e L13 e a conta do piso são descrição, e não regra de veredito.

# APÊNDICE F - O produto: instalador, hub de revisão e seleção de cenários pelo Git

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) apêndice novo, montado com o que saiu das seções 5.2, 5.8, 6.1, 6.7 e 7: o instalador (como é, onde foi provado e o que falta provar), o hub de revisão (o relatório por caso, os diagramas, a central, o botão, os testes, as entregas que vieram com ele e as duas capturas de tela que saíram do corpo), a coletânea de erros sorteados e a seleção de cenários pelo Git (as regras, a conferência retrospectiva com a tabela e a corrida curta). Em cada assunto, o texto que veio da Metodologia e o que veio dos Resultados foram juntados num só, sem repetir; a lista do que falta provar do instalador virou lista.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram o processo de teste do instalador, o manual de uso do hub, três capturas de tela e a tabela de commits como fora de lugar na Metodologia e nos Resultados, para um produto sem medida de uso; o corpo ficou com poucas frases e a remissão a este apêndice, sem perda de número, figura ou tabela. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) nesta seção, consertos da leitura de costura do documento inteiro: saíram a frase sobre o jeito de trabalhar no instalador e a história do plano nas entregas do hub.
     ! Motivo: cada bloco do corte foi reescrito por quem só via o seu bloco; um leitor que não participou do corte leu o documento inteiro e apontou as emendas mal feitas (remissão para o lugar errado, termo usado antes de explicado, nomes diferentes para a mesma coisa, frase ambígua, resto de bastidor); o que dependia de fato foi conferido no Memorial antes de entrar. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026, versão 8) este apêndice foi enxugado: ficaram o instalador (o que faz, os níveis da prova, o resultado por sistema em lista, o que não foi provado e a ressalva da máquina limpa), o hub (o que reúne, quem decide, as vistas, as duas capturas com "Como ler" e "O que a figura mostra" curtos, as três entregas, os testes e o botão como uso do produto), a coletânea em duas frases e a seleção pelo Git (as regras, a tabela dos oito pares inteira e a corrida curta em duas frases); saíram a descrição tela a tela e botão a botão, a cronologia das execuções do instalador, a lista do que cada teste confere e o que estava dito duas vezes.
     ! Motivo: ficha 141 e decisão 206: com o detalhe que saiu do corpo, os apêndices foram de 9 para 29 páginas e o documento ficou maior que a versão 7; o autor escolheu deixar aqui o essencial, e o passo a passo completo continua no repositório. -->

Este apêndice descreve o produto que acompanha o agente e o que se provou dele: o instalador, o hub de revisão, a coletânea de erros sorteados e a seleção de cenários pelo Git.

**Instalador.** O ambiente inteiro sobe por um instalador único: um núcleo em Python, com um lançador para o Windows e outro para o Linux e o macOS. O instalador traz o Python quando ele falta e guarda a versão testada e a faixa aceita de cada ferramenta. Na máquina-alvo, ele cobre o PHP e um MariaDB portátil na pasta do usuário, sem direitos de administrador. A instalação é provada por um comando do próprio instalador, em quatro níveis: o site e a API no ar, com os dados de exemplo (N1), o navegador do agente abrindo a página (N2), o Ollama respondendo com um modelo pequeno (N3) e o modelo do projeto respondendo (N4). N0 quer dizer que nenhum nível passou. <!-- fonte: relatorio-instalador-maquina-limpa.md §1 e §2 -->

O resultado por sistema operacional foi este:

- Linux pelo WSL: N3 no Ubuntu 22.04, 24.04 e 26.04 e no Debian 12 e 13, e N4, com o qwen2.5:7b, no Ubuntu 24.04; o Fedora 45, melhor esforço, parou no N1, e o Arch Linux e o openSUSE, sem suporte, ficaram no N0;
- Windows 11, na máquina-alvo: N4, sobre a instalação que já existia;
- GitHub Actions: instalação até o fim e prova até o N4 no Windows Server 2025 e no Ubuntu 24.04, e até o N3, o nível pedido, no macOS 15 com Apple Silicon;
- macOS 15 com processador Intel, melhor esforço: a prova passou até o N4, mas o instalador parou ao baixar o modelo do projeto.

<!-- fonte: relatorio-instalador-maquina-limpa.md §3, bloco tb_inst_resumo, §4 e §5, linha HM8 -->

Só no Linux pelo WSL a máquina nasce limpa, em instâncias criadas a partir da imagem oficial de cada distribuição. As máquinas do GitHub Actions são criadas para cada execução, mas já trazem o Python, o PHP ou o gerenciador de pacotes; por isso, no Windows, só o MariaDB portátil foi exercitado. Não foram testados o Mac sem o gerenciador de pacotes Homebrew, um Windows recém-instalado, o Windows 10, um Linux de mesa fora do WSL, em máquina virtual, e os processadores ARM. Fica como trabalho futuro (seção 7) provar o instalador até o fim onde a prova parou antes: o modelo do projeto no macOS com Apple Silicon e nas distribuições que pararam no N3, o macOS com processador Intel e o Fedora. <!-- fonte: relatorio-instalador-maquina-limpa.md §1, §2 e §6, bloco tb_inst_futuro -->

**Hub de revisão.** O hub de revisão é uma página local, servida só para a própria máquina, à imagem da revisão de uma pull request, o pedido de revisão de uma mudança de código. Ele reúne o relatório do caso, nos campos do relatório de defeitos do syllabus CTFL 4.0 (seção 4.1.11), com a evidência ao lado, o comentário preso ao trecho, a conversa com estado e a sugestão estruturada de que a causa é outra. Quem decide é o analista: o veredito, a severidade, a prioridade e o estado ficam com ele, e o agente só comenta, sem aprovar. Entre os achados que sustentam esse desenho está o de que comentário longo é menos atendido (Cynthia *et al.*, 2026). A página monta cada caso na hora, da trilha gravada, e a revisão é guardada só com acréscimo. <!-- fonte: plano-aprovado-pos-fase-4.md §3.1, §3.6 e anexo, desvio 9; decisoes.md decisão 157 --> Dos 83 casos distintos do hub, 47 têm mais de uma iteração, e cada caso abre com o relatório em 17 blocos: os 11 campos do relatório de defeitos e 6 do que o agente fez. <!-- fonte: resultados_alvo/fase4/hub.md -->

Os diagramas são desenhados por código na própria página, sem internet. Cada caso abre com a linha de produção do agente, com as seis etapas e as saídas, e a árvore de decisão aparece como uma rede, a da figura seguinte. O hub é também a central do projeto, aberta pelo executável do Windows, com três vistas: Início, com o estado dos serviços e os caminhos da página; Métricas, com gráficos por corrida do tempo de reparo, do Task Success e da confiança; e Corrida ao vivo, com a corrida em andamento e o que a seleção pelo Git rodaria.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) figura nova: a rede da decisão de um caso, no hub (captura de tela), com o "Como ler".
     ! Motivo: o molde visual trocou a árvore de decisão em texto corrido por uma rede (decisão 175), e a seção só mostrava a árvore como texto; a captura é um recorte da aba "Árvore de decisão" do mesmo caso da figura anterior. -->
![A rede da decisão de um caso, no hub](figuras/hub-rede-da-decisao.png)

Fonte: elaborado pelos próprios autores (captura de tela do hub do projeto). <!-- fonte: captura de tela do hub do projeto (`Programacao/AgenteCore/experimentos/hub.py`), feita pelos autores em 26/11/2026; é a aba da árvore de decisão do mesmo caso da figura do hub na seção 6.7.6 -->

**Como ler:** da esquerda para a direita, o que o agente viu, os verbetes que a busca trouxe, as causas possíveis com a probabilidade que o modelo deu a cada uma, e o resultado. Em azul, o caminho que o agente seguiu; a espessura da linha acompanha a pontuação do verbete ou a probabilidade da causa.

**O que a figura mostra:** a decisão aparece como um caminho. Neste caso, o mesmo da figura do hub na seção 6.7.6, os três verbetes de maior pontuação foram entregues ao modelo, uma causa ficou com quase toda a probabilidade, e a resposta saiu com confiança alta.

<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) figura nova: o hub central aberto na vista Início (captura de tela), com o "Como ler".
     ! Motivo: o hub virou a central do projeto (decisão 170), e a seção só mostrava a tela de revisão de um caso; a captura foi feita sem subir o site, a API nem o banco, que não podem ser subidos de dentro do aplicativo do agente de apoio, e o texto diz por que os dois aparecem fora do ar. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) a captura da vista Início foi refeita depois do molde visual, com as aplicações no ar, e o "Como ler" e "O que a figura mostra" foram reescritos.
     ! Motivo: a captura anterior era de antes do molde (decisão 175) e mostrava o site e a API fora do ar; a nova foi feita com o site, a API e o banco de dados subidos pelo `Cobaia.exe`, numa segunda instância do hub aberta com a mesma opção que o `Cobaia.exe` passa, numa porta própria e sem clicar no botão de rodar. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026, Pós-Fase 4, pacote Q8) as três capturas do hub foram refeitas no fechamento da fase, e a legenda da figura do Início passa a dizer como os serviços subiram.
     ! Motivo: a ficha 116 (decisão 178) mudou o texto do cartão do painel na tela Início, que a captura do começo da tarde ainda mostrava como dependente da internet; as novas foram feitas com o painel em dia e com o site, a API e o banco de dados subidos por `run.start_services`, a função que o `Cobaia.exe` usa, numa segunda instância do hub aberta com `--pelo-exe`, sem clicar em nada e sem gravar no repositório. -->
![O hub central aberto na vista Início](figuras/hub-central-inicio.png)

Fonte: elaborado pelos próprios autores (captura de tela do hub do projeto). <!-- fonte: captura de tela do hub do projeto (`Programacao/AgenteCore/experimentos/hub.py`), feita pelos autores em 26/11/2026, com o site, a API e o banco de dados no ar -->

**Como ler:** o desenho de cima mostra como as peças se ligam, do analista ao hub e do hub ao agente, com o navegador, o modelo local, a biblioteca e a trilha. A borda verde marca o que está no ar. Embaixo ficam o estado de cada serviço e os caminhos da página; à esquerda, a lista dos casos.

**O que a figura mostra:** a central reúne num lugar só o estado dos serviços, as corridas e a revisão, com tudo no ar e o botão de rodar liberado. A lista traz 190 entradas, uma por diagnóstico, de 6 corridas: os 170 das quatro corridas de medida (de 83 casos distintos) e os 20 das duas corridas lançadas pelo botão. <!-- fonte: resultados_alvo/fase4/hub.json, campo total.casos, e resultados_alvo/fase4/botao_do_hub.json -->

Três entregas vieram com o hub: o trace do Playwright gravado na falha (a gravação passo a passo que o navegador faz do roteiro), como opção desligada por padrão, a visão ao vivo da probabilidade do rótulo e o explorador de casos, que lê a trilha; nenhuma muda número. <!-- fonte: roadmap.md §4.8, parágrafo do Q6, etapa 3 --> As baterias de testes do hub e da central rodam sem o modelo e sem o banco de dados, parte com a página aberta num navegador sem janela, e cobrem o lançador, as vistas, os diagramas e a corrida lançada pelo hub. <!-- fonte: resultados_alvo/fase4/hub.md; Programacao/AgenteCore/experimentos/testar_central.py -->

O botão do hub lança os dez cenários com o site, a API e o banco de dados que já estão no ar, e o agente não muda. Ele foi provado com o modelo: lançou 2 corridas na máquina de medição, de 10 execuções em 10 cenários cada, e nas duas o agente chegou ao resultado em 10 de 10. <!-- fonte: resultados_alvo/fase4/botao_do_hub.json, campos total e corridas --> Uma corrida lançada pelo botão é uso do produto, e não medida: as corridas que valem como medida neste trabalho são lançadas à parte, pela linha de comando, nas condições de cada fase. <!-- fonte: pendencias.md, ficha 109; decisoes.md, decisões 157 e 170 -->

**Coletânea de erros sorteados.** O mesmo botão oferece erros sorteados de uma coletânea de 64 cartas, com 58 erros já provados nas corridas (42 de contrato da API e 16 quebras de localizador do site) e 6 cartas sem erro, em que o certo é não acusar nada. A rodada também é uso do produto, e não medida. <!-- fonte: decisoes.md, decisões 193 a 197 e 204 -->

**Seleção de cenários pelo Git.** A seleção de cenários pelo Git decide o que rodar a partir do que mudou no código das aplicações-alvo (seção 4.1.12). A corrida grava o commit que testou, e na corrida seguinte os arquivos alterados desde então são cruzados com os arquivos e as rotas que os verbetes e os cenários declaram. Arquivo da aplicação fora desse mapa manda rodar tudo, a rodada completa volta em prazo fixo, de sete dias, e o que a seleção deixa de rodar fica registrado e é conferido contra a rodada completa seguinte. A seleção é desligada por padrão. <!-- fonte: plano-aprovado-pos-fase-4.md §3.7 e anexo, desvio 11; roadmap.md §4.8, parágrafo do Q7 -->

A tabela seguinte é a conta retrospectiva da seleção (seção 6.7.6). Para cada par de commits consecutivos que mexeram nas aplicações-alvo, ela traz o que a seleção decidiria e o que a rodada completa da noite do agente na Fase 5 (corrida 28b) mostra dos cenários que ficariam de fora. O veredito "roda tudo" vem de arquivo fora do mapa; "seleção parcial" é a escolha pelo mapa. No sétimo par, o mapa alcançou os dez cenários, e a seleção coincidiu com a rodada completa.

Tabela: A seleção de cenários pelo Git conferida contra a rodada completa da corrida 28b (conta sobre o histórico; nenhuma destas seleções rodou)
| Par de commits, na ordem do histórico | Veredito da seleção | Cenários selecionados | Deixados de fora | Falhas perdidas | Segura |
|---|---|---|---|---|---|
| 1 | roda tudo | 10 | 0 | nenhuma | sim |
| 2 | nada a rodar | 0 | 10 | Resposta cortada no meio | não |
| 3 | roda tudo | 10 | 0 | nenhuma | sim |
| 4 | seleção parcial | 6 | 4 | nenhuma | sim |
| 5 | nada a rodar | 0 | 10 | Resposta cortada no meio | não |
| 6 | seleção parcial | 6 | 4 | nenhuma | sim |
| 7 | seleção parcial | 10 | 0 | nenhuma | sim |
| 8 | roda tudo | 10 | 0 | nenhuma | sim |
Fonte: elaborado pelos próprios autores. Nota: os pares são de commits consecutivos do repositório do projeto; o nome do cenário é o da figura da seção 6.8. <!-- fonte: leitura `conferencia_git.md` de `resultados_alvo/fase4`, bloco tb_f4_conferencia_pares, gerada por impacto_git.py. Os commits são os do repositório do projeto; os pares, na ordem da tabela, são e854a0eb e ab4da6a1, ab4da6a1 e 26432d2c, 26432d2c e 084fce09, 084fce09 e 603c423e, 603c423e e 3e8cfc14, 3e8cfc14 e 4f3b3e26, 4f3b3e26 e 633ebb27, 633ebb27 e 717f68c2 -->

**A corrida curta.** A corrida curta pôs a seleção pelo Git e o trace na falha numa corrida de verdade, com as aplicações-alvo e o modelo, uma execução de cada um dos dez cenários; como nenhuma rodada completa estava registrada, a regra mandou rodar os dez. <!-- fonte: resultados_alvo/fase4_fumaca_q7/impacto_git.json, campos decisao.modo e decisao.motivo --> As 10 execuções tiveram Task Success, e o trace foi gravado em 8 das 10 execuções, as dos cenários em que o roteiro falhou; os tempos não valem como medida, e uma seleção parcial continua sem ter rodado (Apêndice D). <!-- fonte: a pasta traces e o campo origem_deteccao de cenarios.jsonl, em resultados_alvo/fase4_fumaca_q7 -->

# APÊNDICE G - Ferramentas e abordagens avaliadas e descartadas

<!-- ! Alteração de IA - Revisar: (30/11/2026, versão 8) apêndice novo, montado com o que saiu da seção 4.2 (antigas 4.2.2, 4.2.3 e 4.2.4) e da seção 6.6: a tabela das opções avaliadas na Pré-Fase 4, o colibri, o Brainiac e o codebase-memory-mcp; a conta do colibri, que vinha da Fundamentação e dos Resultados, foi dita uma vez só, com todos os números das duas.
     ! Motivo: revisão final do documento (decisões 198 a 204): os leitores apontaram subseções inteiras da Fundamentação para ferramentas descartadas e a conta do colibri contada três vezes; a seção 4.2.2 ficou com poucas frases por ferramenta, e o detalhe, sem perda de número nem de citação, passa a este apêndice. -->

Este apêndice traz o detalhe das ferramentas e abordagens que o projeto avaliou e não adotou, resumidas na seção 4.2.2: a tabela das opções avaliadas na Pré-Fase 4, o colibri, o Brainiac e o codebase-memory-mcp.

**Opções avaliadas na Pré-Fase 4.** A pesquisa da Pré-Fase 4 cobriu catorze tópicos e classificou cada opção como adotada, adiada (serviria com outra máquina, outro motor ou depois da Fase 4) ou descartada, sempre com o motivo. A tabela abaixo traz as opções que mais pesaram no desenho do agente. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14 e §6.14.16 -->

Tabela: Opções avaliadas na Pré-Fase 4 e o veredito do projeto
| Opção avaliada | Veredito | Motivo principal |
|---|---|---|
| Ler do disco os pesos de um MoE gigante (colibri) | Descartado | Não cabe nos 218 GB livres, e a medição mais próxima deu 0,08 tok/s |
| Cadeia de raciocínio antes do rótulo | Descartado | Ganho concentrado em matemática e lógica simbólica, e o texto não prova a decisão |
| Segunda chamada ao modelo para explicar, localizar o erro ou julgar | Descartado | Somaria de 47 a 78 s por caso, e o melhor modelo no benchmark TRAIL acertou 11% |
| Probabilidade do rótulo como selo e gatilho de revisão | Adotado | Sai da mesma inferência e serve de triagem, não de verificador |
| Remoção de verbete por gatilho ou amostra | Adotado | Três inferências extras, de 141 a 234 s por caso |
| Pontuar as 23 causas, gramática GBNF (que restringe a forma da saída) e valor de Shapley exato (a parte de cada verbete na resposta) | Adiado | Exigem outro motor, medição prévia ou custo que só cabe depois da Fase 4 |
Fonte: elaborado pelos próprios autores. <!-- fonte: levantamento da Pré-Fase 4, mapas das opções, elaborado pelos autores -->

**O colibri: modelos grandes lendo os pesos do disco.** O colibri é um motor de inferência em C, mantido pela comunidade, para modelos de mistura de especialistas (MoE) maiores que a memória da máquina. Num MoE, um roteador escolhe poucos blocos de pesos (os especialistas) por token, e o motor deixa na RAM a parte comum e lê do disco os especialistas fora do cache (JustVugg, 2026). A ideia vem da mistura de especialistas de Jacobs *et al.* (1991), tornada esparsa por Shazeer *et al.* (2017). Para modelos densos, o "LLM in a flash" explora a esparsidade de ativações ReLU (Alizadeh *et al.*, 2024), que o qwen2.5:7b, com ativação SwiGLU, não tem. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.1; o pano de fundo de MoE e de LLM in a flash vem de §6.14.2 e §6.14.3 -->

**O colibri na máquina de medição.** Na Pré-Fase 4, o grupo fez a conta de quais modelos MoE o colibri conseguiria rodar na máquina de medição (i5-1235U, 16,0 GB de RAM, 218,1 GB livres no NVMe). O GLM-5.2, modelo de referência do repositório do colibri, pede cerca de 400 GB livres em NVMe segundo esse repositório, 372,0 GB na conta do projeto, e não cabe nos 218 GB da máquina. A RAM instalada, 16 GB, é exatamente o mínimo declarado. Dois outros modelos grandes cabem, mas ficam no mínimo de RAM declarado, sem medida publicada, e só o OLMoE roda com folga. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.1; pre-fase-4-relatorio.md §2.2, bloco tb_viab_familias (372,0 GB) --> A medição publicada mais próxima, numa máquina de 32 GB (i5-12600K, Windows 11, só CPU), deu 0,08 tok/s (tokens por segundo) (Bopof, 2026). Nesse ritmo, o GLM-5.2 levaria 12,7 minutos só de geração para os 61 tokens da resposta mediana do agente: 11,4 vezes o tempo total de um diagnóstico atual, que fica entre 47 e 78 s. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.1; pre-fase-4-relatorio.md §2.2 --> A conta usa medidas publicadas por terceiros, com outro modelo e sem revisão por pares. <!-- fonte: pre-fase-4-relatorio.md §6 -->

O projeto concluiu que o colibri não serve de motor do agente nesta máquina, porque o qwen2.5:7b é denso e cabe na RAM livre. O grupo fechou o colibri como motor do agente e cancelou a corrida 13, que o rodaria na máquina de medição. <!-- fonte: decisoes.md decisão 75 --> Do colibri se aproveitam, sem trocar de motor, a separação entre otimizações exatas e com perda e a escolha entre opções fechadas por probabilidade.

**O Brainiac: um segundo cérebro local.** O Brainiac guarda notas em Markdown, com um índice reconstruível, e funde a busca lexical BM25 com a busca por vetores (Autopsias, 2026a). O projeto não o adotou por três motivos. Ele reintroduziria a busca híbrida que o projeto já havia descartado. O ganho dela sobre a busca vetorial, que o próprio Brainiac mede em texto científico, é modesto, de 0,673 para 0,699 de nDCG@10, medida da qualidade dos 10 primeiros resultados (Autopsias, 2026c). E o modelo de embeddings, de cerca de 568 MB, disputaria RAM com o qwen2.5:7b, enquanto o histórico de versões registra falhas específicas de Windows (Autopsias, 2026b). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.12 --> Ficam três princípios, sem a ferramenta: registro só por acréscimo, com hash (impressão digital do conteúdo); Markdown como fonte da verdade; e falha explícita em artefato derivado. Esta última é a lição do caso em que a busca rodou 36 minutos sobre vetores efetivamente aleatórios, sem aviso (Autopsias, 2026b). <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.12 -->

**O codebase-memory-mcp: grafos do código.** O codebase-memory-mcp expõe o código como um grafo de conhecimento. Foi avaliado como ferramenta de apoio ao desenvolvimento, no assistente de programação, e não no agente. O agente que o consulta teve 83% de qualidade de resposta, contra 92% do que explora arquivo por arquivo, com cerca de 10 vezes menos tokens (Vogel *et al.*, 2026). Ele foi retirado do projeto porque a economia medida ficou abaixo de 20%. <!-- fonte: levantamento-2026-10-01-pre-fase-4.md §6.14.13 --> Como figura de diagnóstico, o grafo também é arriscado: visualizações úteis levaram profissionais a confiar demais em saídas erradas do modelo (Li, H. *et al.*, 2025). O painel de resultados do projeto recebe só um grafo pequeno do conhecimento, em SVG, ao lado da probabilidade do rótulo.
