<!-- ! Alteração de IA - Revisar: arquivo reorganizado em 28/09/2026 — cada pendência aberta virou uma ficha com campos fixos (Estado, Quem decide, Aberta em, O que é, Por que importa, Opções, Recomendação, Decisão), escrita em linguagem direta; as fechadas e as antigas foram para o bloco "Histórico", com o texto original preservado; o painel do projeto (ferramentas/gerar_dashboard.py, via ferramentas/painel_textos.py) lê as fichas e mostra uma por cartão.
     ! Motivo: o Eric disse que ler as pendências no Markdown "é bem ruim" e pediu um relatório visual por pergunta, sem jargão — o formato de ficha é o que permite ao gerador do painel montar um cartão por pergunta sem ninguém digitar nada duas vezes, e a linguagem direta segue a mesma regra dos comentários de código (o quê + motivo, amarrado ao processo real: arquivos, comandos e telas de verdade). Nenhuma pendência foi apagada: as fechadas continuam abaixo com o texto de quando foram abertas. -->
# Pendências e questões em aberto

Parte do [Memorial de Desenvolvimento](../Memorial%20de%20Desenvolvimento.md) — sumário e demais tópicos lá. O estado por fase e as corridas que faltam estão em [roadmap.md](roadmap.md); as decisões numeradas em [decisoes.md](1-decisoes-e-historico/decisoes.md).

**Como ler este arquivo.** Cada pendência aberta é uma ficha com os mesmos campos: *O que é* (o fato, com os arquivos e comandos reais), *Por que importa*, *Opções*, *Recomendação* e *Decisão*. Termos técnicos vêm explicados na primeira vez em que aparecem. O painel do projeto ([`dashboard/painel-do-projeto.html`](../dashboard/painel-do-projeto.html), gerado por `ferramentas/gerar_dashboard.py`) lê estas fichas e mostra uma por cartão — por isso o formato dos campos não muda (regra em `.claude/rules/documentacao.md`). Pendência fechada não é apagada: o *Estado* vira `fechada em <data>` e a *Decisão* registra o que foi feito.

## Abertas em 23/09/2026 (fechamento das pontas soltas antes do novo plano)

**Decidido pelo Eric em 29/09/2026:** todas as fichas responderam (1 a 11, 14 e 15): opção (a) em todas as que tinham opções; na 10, itens 3 a 8 aprovados (6 com ressalva), 9 a 11 pré-aprovados como versão beta e 1 e 2 à espera do comparativo qwen × coder; na 11, "faça tudo agora". O que foi feito está na Decisão de cada ficha.

**Decidido pelo Eric em 23/09/2026:** os testes complementares da Fase 3-B são os recomendados — troca cruzada e casos inéditos (decisão 56); os 63 vereditos da revisão das edições, dados pela IA, valem como estão; a cópia L1 "está ok"; o trabalho de 22/09 foi commitado (`f86e65d`).

**Fechado pela sessão de 23/09/2026:** o instalador (`install.py`) passou a baixar o `qwen2.5:7b`; a licença do `qwen2.5-coder:3b` foi corrigida para Qwen Research License nos arquivos da decisão (decisão 57); o script das corridas da 3-B (`rodar_fase3b.ps1`) passou a aceitar listas separadas por vírgula; os 36 casos inéditos foram escritos por um agente que só leu o código do sistema-cobaia; a análise decisória ganhou o veredito por modelo (§8.1); o projeto de pesquisa ABNT foi revisado ponto a ponto (`4-projeto-de-pesquisa-abnt/correcoes-aplicadas.md` §5.1); as cinco referências sem endereço foram localizadas; o servidor de memória do código foi diagnosticado (ficha 5).

### 1. Regravar o resumo oficial da Fase 3 com a revisão das edições
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 22/09/2026
- **O que é:** O arquivo `resumo_fase3.json` (em `Programacao/AgenteCore/experimentos/resultados_alvo/fase3/`) é o resumo oficial da bateria da Fase 3: todas as tabelas do Memorial saem dele. Ele foi gravado antes de existir a revisão das 63 edições que os modelos fizeram na biblioteca, então o bloco `revisao_humana` dentro dele está vazio; por enquanto o script da decisão (`decidir_modelo.py`) lê a revisão direto das três planilhas `revisao_edicoes__*.md`. Regravar o resumo é rodar `python avaliar_fase3.py --saida fase3` (com a variável `RESULTADOS_DIR=resultados_alvo`). O ensaio feito em 23/09 numa cópia mostrou que só esse arquivo muda — e nele só a data de geração e o bloco da revisão; o arquivo caso a caso (`avaliacao_fase3.json`) sai idêntico.
- **Por que importa:** A pasta `resultados_alvo/fase3/` é o registro oficial da bateria, e a regra do projeto é não regravar nada nela sem o seu "pode gravar". Enquanto isso não acontece, quem abrir o resumo acha que não houve revisão.
- **Opções:**
  - (a) Autorizar: o Claude roda o comando e o `git diff` mostra só essa mudança.
  - (b) Deixar como está e registrar que a revisão vive nas planilhas.
- **Recomendação:** (a).
- **Decisão:** (a) — feito em 29/09/2026: `avaliar_fase3.py --saida fase3` regravou `resumo_fase3.json` (só `metadados.gerado_em` e o bloco `revisao_humana`; 82 linhas no `git diff`); `decisao_modelo.json/.md`, `tabelas_relatorio.md` e os blocos colados no relatório da Fase 3, na comparação entre fases e na análise decisória foram regerados (a fonte da revisão passou a ser o resumo); todos os `--check` limpos.

### 2. O que fazer com a cópia L1 do qwen2.5:7b antes da Fase 4
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 22/09/2026
- **O que é:** "L1" é a biblioteca de conhecimento depois da primeira rodada de edições feitas pelo próprio modelo — a versão escolhida para produção (decisão 52). Nessa rodada o `qwen2.5:7b` fez 40 edições; a revisão leu 10 delas (amostra) e achou 3 erradas; somando as outras épocas, 12 edições do modelo estão marcadas como erradas, e as 30 restantes da época 1 nunca foram lidas. Em 23/09 você disse que a cópia L1 "está ok". Falta saber o que isso significa: usar a pasta `epoca-1` exatamente como está (com as edições erradas dentro), ou o Claude ler as 30 restantes, retirar as reprovadas numa **cópia** (por exemplo `Programacao/AgenteCore/biblioteca_producao/`) e registrar o código de verificação (hash) dessa cópia. A pasta oficial `resultados_alvo/fase3/bibliotecas/qwen2.5_7b/epoca-1/` não muda em nenhum dos casos. **Atualização de 28/09 (23:15):** nos 36 casos inéditos a L1 não repetiu o ganho (perdeu 1 caso contra L0 e não ganhou nenhum) e a L3 ficou 2 casos acima de L0 — tudo dentro do ruído de 36 casos (`roadmap.md` §2.1). Qual versão levar para a Fase 4 (L1 curada ou L3) volta a ser pergunta e será recalculada na integração da 3-B, depois da troca cruzada; a curadoria continua valendo para a versão que for escolhida.
- **Por que importa:** A análise decisória (§8) mostrou que o ganho da L1 veio da forma das notas, não da verdade do que elas dizem. Levar notas erradas para a Fase 4 é levar documentação que o agente vai seguir em produção.
- **Opções:**
  - (a) O Claude faz a primeira passada das 30 edições restantes e grava a cópia curada, com o hash registrado; você confere o que quiser.
  - (b) Usar a `epoca-1` como está.
- **Recomendação:** (a), antes de a Fase 4 começar.
- **Decisão:** (a) — feita em 29/09/2026. `curar_biblioteca.py --listar` gerou a planilha `resultados_alvo/fase3/curadoria_L1__qwen2.5_7b.md` (as 40 edições da época 1: 10 vereditos vindos da planilha oficial e 30 dados pela IA contra o código, com o mesmo critério). `--curar` conferiu que reaplicar as 40 edições a partir da época 0 reproduz o hash oficial (3394d203cab9) e gravou a cópia de produção em `Programacao/AgenteCore/biblioteca_producao/` (hash 1fca10f1a6f6; 40 verbetes; 23 edições mantidas, 17 removidas — todas as marcadas *Errada*, 3 da planilha oficial e 14 da curadoria; as parciais ficaram), com `curadoria.json` listando o que saiu e por quê. Você confere o que quiser na planilha; se mudar um veredito, apague a pasta e rode `--curar` de novo. A pesquisa de literatura sobre os filtros é a rodada 4 do levantamento (`2-pesquisa-e-literatura/levantamento-2026-09-29-documentacao-autogerida.md`, §6.13). Qual versão vai para a Fase 4 (L1 curada ou L3) continua a ser recalculada na integração da 3-B — e o teste `teste_curar_reaplicar_todas_reproduz_hash_oficial` fixa a reconstrução fiel.

### 3. Apagar do Ollama os modelos que não voltam
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** O `ollama list` de 23/09 mostra 24,8 GB de modelos no disco. Os que não têm mais uso no projeto: `granite4.2:8b` (5,3 GB), `phi4-mini:3.8b` (2,5), `qwen2.5-coder:1.5b` (1,0), `qwen2.5-coder:1.5b-instruct-fp16` (3,1) e `qwen2.5-coder:1.5b-instruct-q8_0` (1,6) — 13,5 GB. Os dois Coder (`qwen2.5-coder:7b` e `qwen2.5-coder:3b`, 6,6 GB) ainda servem de leitores nas corridas da 3-B (troca cruzada e casos inéditos) e podem sair depois delas. `ollama rm <modelo>` apaga o arquivo; voltar atrás é baixar de novo.
- **Por que importa:** Disco e clareza: fica só o modelo escolhido. O registro do que cada modelo fez continua na documentação e no painel.
- **Opções:**
  - (a) Apagar os cinco agora e os dois Coder depois das corridas da 3-B.
  - (b) Manter tudo até o fim do TCC.
- **Recomendação:** (a). O Claude só roda o `ollama rm` com a sua confirmação por escrito, modelo a modelo.
- **Decisão:** (a) — feito em 29/09/2026: `ollama rm` de `granite4.2:8b`, `phi4-mini:3.8b`, `qwen2.5-coder:1.5b`, `qwen2.5-coder:1.5b-instruct-fp16` e `qwen2.5-coder:1.5b-instruct-q8_0` (13,5 GB liberados). Ficam `qwen2.5:7b`, `qwen2.5-coder:7b` e `qwen2.5-coder:3b` (os dois Coder saem depois da troca cruzada). Entraram para os experimentos da ficha 11: `qwen2.5:0.5b-base` e `qwen2.5:0.5b-instruct` (0,8 GB, ablação) e `embeddinggemma:300m` (0,6 GB, recuperador) — podem sair quando os experimentos fecharem.

### 4. Quem lança a troca cruzada, e quando
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** A troca cruzada faz os dois Coder lerem a biblioteca escrita pelo `qwen2.5:7b` (versões L1 e L3) nos 36 casos de avaliação; responde se o ganho medido é da biblioteca ou de quem a escreveu. São 144 diagnósticos, cerca de 2,5 h. O script espera até 6,5 GB de RAM livre para carregar o Coder 7B; com a sessão do VS Code aberta há cerca de 5 GB, então de dia ele tende a pular esse modelo (e retoma de onde parou quando é relançado). Comando, na pasta `Programacao/AgenteCore/experimentos`: `powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo cruzada -Saida fase3b_cruzada_qwen -Doador qwen2.5:7b -Versoes 1,3 -Modelos qwen2.5-coder:7b,qwen2.5-coder:3b`.
- **Por que importa:** É uma das duas corridas que fecham o plano complementar de 21/09; sem ela, a limitação 7 da análise decisória (escritor e leitor confundidos) fica em aberto no relatório.
- **Opções:**
  - (a) Você lança à noite, com a máquina livre (tempos medidos limpos).
  - (b) O Claude lança de dia, em segundo plano, e relança quando a RAM liberar.
- **Recomendação:** (a). Os casos inéditos (ficha 12) rodaram em 28/09 das 20:13 às 23:15, com o 3B primeiro e o 7B na sequência, sem pulo; a cruzada pode ir na próxima noite com a máquina livre.
- **Decisão:** (a) — o Eric lança a troca cruzada à noite com o comando do roadmap (corrida 1). A análise comparativa `qwen2.5:7b` × `qwen2.5-coder:7b` foi feita em 29/09/2026: `comparar_qwen_coder.py` (tabelas, confronto caso a caso e a lista de toda célula em que o Coder fica à frente) e o documento `3-resultados-e-analises/comparativo-qwen25-7b-vs-coder-7b.md`. Em resumo: o Coder fica à frente em 26 células, todas pequenas, concentradas nos 54 casos de aprendizado da Fase 3 e nas classes léxica, runtime e efeito; nos 36 casos nunca vistos o qwen vence em todas as versões da biblioteca; como escritor da biblioteca o Coder é mais contido e um pouco mais certo; a decisão 52 se mantém. O que fecharia a pergunta: a troca cruzada e, opcionalmente, o Coder 7B nos 36 inéditos (corrida 7 do roadmap).

### 5. Servidor de memória do código (codebase-memory-mcp) e o plugin pyright-lsp
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 22/09/2026
- **O que é:** Em 21/09 foi instalado o `codebase-memory-mcp`, um servidor que indexa o código para o Claude consultar a estrutura do projeto sem ler arquivo por arquivo (economia de tokens). Ele está registrado no arquivo `.mcp.json` do projeto, mas o Claude Code não o liga sem a sua aprovação: `claude mcp list` mostra "Pending approval" e a configuração do projeto está com a lista de servidores permitidos vazia. A regra de permanência (decisão 49) diz que ele só fica se cortar 20% ou mais dos tokens em três tarefas fixas — medição que ainda não pôde ser feita. Também ficou faltando o plugin `pyright-lsp` (o verificador de tipos do Python; ajuda o Claude a achar erros sem rodar o código), que não instalou sozinho.
- **Por que importa:** Enquanto o servidor está "pendente", ele não ajuda nem sai; a leitura preliminar pela linha de comando apontou que ele tende a sair (`ferramental-do-claude-code.md` §7.2).
- **Opções:**
  - (a) Aprovar o servidor (`/mcp` numa sessão sua) ou pôr `"enableAllProjectMcpServers": true` em `.claude/settings.json`; o Claude faz a medição e aplica a regra de permanência.
  - (b) Desistir já: `npm uninstall -g codebase-memory-mcp`, apagar `.mcp.json` e `.cbmignore` e registrar no ferramental §7.2.
  - (c) Para o pyright, em qualquer caso: `/plugin install pyright-lsp@claude-plugins-official` numa sessão sua.
- **Recomendação:** (b) para o servidor e (c) para o pyright.
- **Decisão:** (a) — feito pelo Claude em 29/09/2026: `"enableAllProjectMcpServers": true` em `.claude/settings.json` (backup em `.superpowers/sdd/fase3b-e-fechamento/backups-p4/`) e o servidor registrado como aprovado no `~/.claude.json` deste projeto (`enabledMcpjsonServers: ["codebase-memory"]`; backup `.claude.json.bak-2026-09-29`); o `pyright-lsp@claude-plugins-official` foi instalado pela linha de comando (escopo usuário). **Tarde:** o servidor continuava "Pending approval"; o seu `claude` no PowerShell respondeu "não é reconhecido" porque o comando não está no PATH desta máquina (só existe o programa dentro da extensão do VS Code), e o que faltava era a confiança na pasta, que o Claude não pode ligar — você ligou pelo PowerShell. **Noite:** o servidor subiu e a regra de permanência foi medida com as três tarefas fixas, cada uma feita duas vezes só com busca de texto (grep) e duas só com o servidor, e as respostas conferidas contra um gabarito tirado do código. O servidor gastou 8,6% a mais de tokens no total e 4,3% a menos nos tokens novos, longe dos 20% exigidos, com acerto praticamente igual. Por isso ele **saiu**, como a regra manda: `.mcp.json` e `.cbmignore` apagados, a chave que aprovava servidores de projeto retirada do `.claude/settings.json`, pacote desinstalado (`npm uninstall -g codebase-memory-mcp`) e cache do índice apagado; o PATH ficou igual ao de antes da instalação e o Defender não acusou nada. O `pyright-lsp` fica. Números e método no ferramental §7.2; decisão 62.

### 6. Remover o atalho quebrado do Claude instalado pelo npm
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 22/09/2026
- **O que é:** Existe um atalho antigo, instalado pelo npm (`%AppData%\npm\claude.ps1`, do pacote `@anthropic-ai/claude-code` 2.1.245), que aponta para um programa que não existe mais. A extensão do VS Code usa o próprio binário (2.1.278) e não depende dele. Remover: `npm uninstall -g @anthropic-ai/claude-code`.
- **Por que importa:** Quem digitar `claude` num terminal recebe erro, e ficam duas instalações confundindo o diagnóstico.
- **Opções:**
  - (a) Remover.
  - (b) Deixar.
- **Recomendação:** (a).
- **Decisão:** (a) — feito em 29/09/2026: `npm uninstall -g @anthropic-ai/claude-code` removeu o atalho (não há mais `claude*` em `%AppData%\npm`); o `codebase-memory-mcp` instalado pelo npm continua lá.

### 7. Guardar no git os registros corridos das baterias (os logs)
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 21/09/2026
- **O que é:** Os arquivos `fase3.log` (bateria da Fase 3) e `fase2b.log` (Fase 2-B) são o único registro linha a linha das execuções (horários, projeções de tempo, relances, abortos). A regra `*.log` do `.gitignore` os deixa fora do commit; `git add -f` inclui os dois uma vez, sem mudar a regra. Você decidiu versioná-los em 21/09; falta rodar o comando: `git add -f Programacao/AgenteCore/experimentos/resultados_alvo/fase3/fase3.log Programacao/AgenteCore/experimentos/resultados_alvo/fase2b.log`. Os logs das corridas da 3-B (`fase3b.log` em cada pasta de saída) entram do mesmo jeito.
- **Por que importa:** Sem eles, o repositório não tem como mostrar quando cada corrida começou e terminou nem quantas vezes foi retomada.
- **Opções:**
  - (a) Rodar o comando junto do próximo commit.
  - (b) Tirar `*.log` do `.gitignore` só para `experimentos/resultados_alvo/`.
- **Recomendação:** (a).
- **Decisão:** (a) e depois (b) — em 29/09/2026 você colocou os seis logs no índice com `git add -f` e, na mesma noite, pediu para não precisar mais disso: o `.gitignore` ganhou uma exceção ao `*.log` para `Programacao/AgenteCore/experimentos/resultados_alvo/**/*.log`. Conferido com `git check-ignore`: os logs das próximas corridas (como o `fase3b_cruzada_qwen/fase3b.log` desta noite) entram no `git add` normal; o log do piloto continua fora, porque a pasta `fase3_piloto/` inteira é ignorada, e logs fora de `resultados_alvo/` também. Decisão 63.

### 8. Corrigir a gravação do log no script da Fase 2-B
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 12/09/2026
- **O que é:** `rodar_fase2b.ps1` grava o log com `Tee-Object`, que no Windows PowerShell 5.1, quando o script é chamado por `-File`, escreve em UTF-16 — o `fase2b.log` já gravado tem trechos com bytes nulos. O mesmo defeito foi corrigido em `rodar_fase3.ps1` no piloto de 12/09 (trocado por `ForEach-Object` + `Add-Content -Encoding utf8`). A Fase 2-B está fechada e seus resultados não mudam: o patch só vale para corridas futuras.
- **Por que importa:** Só a legibilidade do log; os JSON gravados pelos scripts Python estão certos.
- **Opções:**
  - (a) Aplicar o mesmo patch, com tag e motivo.
  - (b) Só registrar.
- **Recomendação:** (a).
- **Decisão:** (a) — feito em 29/09/2026: em `rodar_fase2b.ps1` os três pipes com `Tee-Object` passaram a `ForEach-Object` + `Add-Content -Encoding utf8` e o console passou a decodificar a saída dos processos em UTF-8 (`[Console]::OutputEncoding`), com tag e motivo; BOM e CRLF preservados; `conferir_docs.py` limpo. Os resultados da 2-B não mudam.

### 9. Padronizar os três scripts PowerShell da raiz (BOM e travessão)
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 22/09/2026
- **O que é:** `build_exe.ps1`, `install.ps1` e `run.ps1` são anteriores à regra do CLAUDE.md: não têm a marca de UTF-8 no início do arquivo (o BOM) e usam travessão em comentários. O `conferir_docs.py` avisa disso a cada conferência. Conferido em 21/09: como os travessões estão em comentários e não dentro de textos, os scripts rodam normalmente.
- **Por que importa:** Só consistência e silêncio do aviso; nenhum defeito em execução.
- **Opções:**
  - (a) Padronizar (gravar com BOM e trocar o travessão por `-`), com tag e motivo.
  - (b) Manter e conviver com o aviso.
- **Recomendação:** (a).
- **Decisão:** (a) — feito em 29/09/2026: `build_exe.ps1`, `install.ps1` e `run.ps1` gravados em UTF-8 com BOM, travessões dos comentários trocados por hífen, tag e motivo acrescentados (o `build_exe.ps1` ganhou a linha de motivo que faltava); a lista de exceções de `ferramentas/conferir_docs.py` esvaziou — daqui em diante qualquer `.ps1` sem BOM ou com travessão é falha, não aviso.

### 10. Aprovar as 11 modificações propostas para o projeto de pesquisa (ABNT)
- **Estado:** fechada em 30/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** A revisão ponto a ponto de 23/09 (`4-projeto-de-pesquisa-abnt/correcoes-aplicadas.md` §5.1) propôs 11 mudanças no documento ABNT: (1) o modelo é o Qwen2.5, não o Qwen2.5-Coder; (2) a escolha do modelo pela regra da decisão 36 no lugar de "o menor modelo que atenda"; (3) uma linha para a Fase 3 no cronograma; (4) a sequência das fases como aconteceu; (5) como declarar a revisão feita por IA; (6) "fuzzing" trocado por injeção determinística de falhas; (7) a reprodutibilidade da Fase 3; (8) os endereços das 5 referências que estavam sem URL, com a autoria de MACIAK a confirmar (o artigo é assinado "InstaTunnel"); (9) Faceli conferido no exemplar; (10) o referencial do TCC final; (11) retirar as marcações de IA e regerar o PDF na entrega.
- **Por que importa:** O projeto de pesquisa ainda descreve o plano de antes da Fase 3; sem as mudanças, ele contradiz o Memorial.
- **Opções:** Aprovar item a item; o Claude aplica os aprovados, com tag e motivo, e deixa os demais registrados como não aplicados.
- **Recomendação:** Aprovar 1 a 8 agora; 9, 10 e 11 ficam para a entrega.
- **Decisão:** Registrada em 29/09/2026 e aplicada no documento com marcação: itens 3 (linha "Mês 2 (continuação)" no cronograma), 4 (parágrafo de abertura da §3 ligando as fases aos objetivos), 5 (revisão em primeira passada por IA, ratificada por um revisor), 7 (frase sobre a reprodutibilidade da Fase 3) e 8 (endereços em BISWAS, JÚNIOR, SHI e ZHANG, J.; a entrada MACIAK virou INSTATUNNEL, porque a página é assinada "InstaTunnel" e não mostra nenhum Maciak — se você tiver a origem do nome, a entrada volta); item 6 aplicado com a sua ressalva (injeção determinística dominante; Fuzzing reservado a fases de teste posteriores, também na linha do Mês 5). Pré-aprovados como versão beta: 11 gerou `Projeto de Pesquisa - ABNT 15287_2025 - V4-beta.pdf` (`ferramentas/gerar_pdf_abnt.py`, pelo Edge; as marcações saem só da cópia, o `.md` continua com elas); 9 depende do exemplar do Faceli; 10 não muda o projeto (as fontes das rodadas 2, 3 e 4 entram no TCC final). **Itens 1 e 2 aguardam você:** o comparativo qwen × coder (ficha 4) manteve a decisão 52, e os textos propostos em 23/09 (modelo da família Qwen2.5 com a variante definida experimentalmente; critério da decisão 36 no lugar de "o menor modelo que atenda") continuam válidos — aplico com o seu ok. **30/09/2026:** os itens 1 e 2 foram liberados por você ("ok, pode seguir") e aplicados com marcação: (1) o modelo passou a ser "um modelo da família Qwen2.5 em variante quantizada, com porte e variante (instrução geral ou código) definidos experimentalmente" no objetivo específico 2, na §3.2, no Mês 2 do cronograma e no glossário (entrada "Qwen2.5 / Qwen2.5-Coder"); (2) o critério "o menor modelo que atenda à tarefa" virou a regra fixada antes dos testes (acurácia balanceada nos casos de avaliação nunca vistos, veto por autoenvenenamento, desempate por licença), com latência e memória na análise de robustez. O item 9 fechou: você confirmou no exemplar a 3. ed. de 2025. O PDF beta foi regerado. O item 10 (referencial do TCC final) fica no roadmap §6, para a entrega. Registro item a item em `4-projeto-de-pesquisa-abnt/correcoes-aplicadas.md` §5.2. Ficha fechada.

### 11. Pendências antigas que continuam de pé
- **Estado:** fechada em 30/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** Sete itens antigos (do bloco "Histórico" abaixo) nunca receberam uma decisão: (a) o fichamento formal das 7 referências do projeto de pesquisa — o recorte de cada uma já está nas seções 2.2 a 2.6, mas não há documento separado; (b) a validação do instalador em Linux — testado só em Windows; (c) os critérios de aceitação quantitativos (MTTR, Task Success, linha de base manual) — já estão na §3.4 desde 12/09; (d) a ablação base × instruct (`qwen2.5:0.5b-base` × `qwen2.5:0.5b-instruct`) como piso metodológico, se a banca pedir um modelo sem instrução; (e) conferir os capítulos citados do Faceli 3. ed. (2025) no exemplar — o sumário foi conferido na ficha da editora, o conteúdo não; (f) melhorar o recuperador da biblioteca (k = 5, sinais para a classe de tradução, embedding denso) — o levantamento das LLMs locais (decisão 55) já adotou a recuperação híbrida para a Fase 4; (g) regerar o PDF e retirar as 20 marcações de IA — só na entrega.
- **Por que importa:** Pendência sem decisão reaparece em toda conferência; cada uma precisa de "faz agora", "fica para o TCC final", "limitação declarada" ou "descartada, com motivo".
- **Opções:** Para cada letra: fazer agora, deixar para o TCC final, manter como limitação declarada, ou descartar.
- **Recomendação:** (a) TCC final; (b) limitação declarada; (c) fechar como feita; (d) manter "só se a banca pedir"; (e) você diz se o exemplar está em mãos; (f) entra na Fase 4; (g) entrega.
- **Decisão:** "Faça tudo agora" (29/09/2026), feito o que era possível: (a) fichamento formal das 7 referências originais em `2-pesquisa-e-literatura/fichamento-referencias-projeto.md` (fontes lidas pela web; BISWAS só por busca, o ResearchGate bloqueia); (b) validação em Linux: esta máquina não tem WSL nem Docker — continua como limitação declarada; (c) fechada: os critérios quantitativos estão na §3.4 desde 12/09; (d) ablação base × instruct feita (29/09, 11:38–13:55; `qwen2.5:0.5b-base` × `qwen2.5:0.5b-instruct`, A0 e A2 nos 90; `resultados_alvo/ablacao_base_instruct/`): o modelo base acerta 0 de 90 nas duas condições e inventa o rótulo em 87,8% dos casos quando recebe a biblioteca; o instruct de 0,5B fica em 4,4% e 1,1% — o piso está medido, leitura no roadmap §2.2 e achado 4.41; (e) Faceli no exemplar: só você; (f) experimento offline do recuperador (`experimento_recuperador.py`, `resultados_alvo/recuperador/`): o BM25 com sinais em código da Fase 3 continua muito à frente do embedding denso (`embeddinggemma:300m`) e do híbrido por fusão de posições — a recuperação híbrida da decisão 55 não se sustenta com este modelo de embedding (números no roadmap §2.2); (g) PDF beta gerado (ficha 10). Fica aberta só pelo item (e). **30/09/2026:** (e) fechado — você confirmou a 3. ed. (2025) no exemplar e colocou os notebooks de apoio do livro em `Documentacao/notebooks/` (14 capítulos, 16 notebooks; chegaram a ser versionados de manhã e saíram do git à noite, decisão 68: material de terceiros sem licença, 330 MB sem uso pelos scripts; o README desse material diz "2ª edição", sinal de que o repositório do livro não foi atualizado — a referência segue o exemplar). Ficha fechada.

### 12. Casos inéditos — conferir 6 antes da corrida, ou rodar
- **Estado:** fechada em 28/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** Os 36 casos inéditos (`banco_casos_ineditos.py`) foram escritos por um agente que só leu o código do sistema-cobaia, nunca os resultados dos modelos. O gate mecânico passou em 23/09 (36 casos, 2 por célula classe × nível, ids 16–21, validação de formato, nenhum repetido dos 90, nenhuma sobreposição de texto com as bibliotecas dos modelos) e um teste de fumaça do modo `ineditos` também. O que faltava era você conferir 6 casos, um por classe, os de fato mais forte: `lex-16` (corpo real do modo `malformed_json`), `sin-20` (item sem `id` vira `data-id="undefined"`, 422 e modal "Erro"), `semt-18` (modo `type_drift`, `"True"` com maiúscula), `tra-19` (Balde de Cerveja a R$ 4,50 contra 45,00 no `seed.sql`), `run-20` (painel PHP grava na mesma tabela que a API lê, sem cache) e `efe-20` (lista vazia sai antes de limpar a grade).
- **Por que importa:** Um caso errado nos inéditos mede o modelo contra um sintoma que a tela não produz — o mesmo defeito dos achados 4.20 e 4.36.
- **Opções:**
  - (a) Conferir os 6 e depois rodar.
  - (b) Rodar já e conferir depois; se um caso mudar, os registros dele são refeitos.
- **Recomendação:** (a).
- **Decisão:** (b) — em 28/09 você mandou rodar ("já pode começar a rodá-los"). Corrida lançada às 20:13 de 28/09, em segundo plano, com o `qwen2.5-coder:3b` primeiro (cabe nos 5 GB de RAM livres) e o `qwen2.5:7b` na sequência; saída em `resultados_alvo/fase3b_ineditos/` (log `fase3b.log`). Se o 7B for pulado por falta de RAM (o script espera 6,5 GB livres), o Claude relança o mesmo comando quando a memória liberar — o executor retoma do ponto em que parou. A conferência dos 6 casos continua valendo, depois: se algum for corrigido, os registros desse caso são apagados da saída e a corrida relançada, e o executor refaz só o que falta. **Terminou às 23:15 de 28/09** (03h02; 216 diagnósticos; nenhum modelo com falha; a RAM liberou e o 7B rodou na sequência, sem pulo); `avaliar_fase3b.py` gravou `avaliacao_fase3.json` e `resumo_fase3.json` na pasta. Primeira leitura em `roadmap.md` §2.1.

### 13. Dois casos do banco descreviam sintomas que a tela não produz (efe-3 e efe-10)
- **Estado:** fechada em 28/09/2026
- **Quem decide:** Eric
- **Aberta em:** 23/09/2026
- **O que é:** Ao escrever os inéditos, o agente apontou que `efe-3` dizia "ícone de imagem quebrada" quando, sem o campo `imagem`, o cartão simplesmente não desenha imagem nenhuma; e que `efe-10` dizia "R$ 0,00" quando a função de formatação de preço nunca produz isso a partir de um número válido. Mesmo defeito dos quatro casos do achado 4.20, mas descoberto depois da bateria.
- **Por que importa:** A Fase 3 e a 2-B rodaram com esses textos; corrigi-los muda o banco para as corridas futuras (o `efe-3` está nos 36 de avaliação, então 1 caso deixa de ser comparável um a um com a Fase 3).
- **Opções:**
  - (a) Corrigir agora (achado 4.36) e usar a correção como primeira medição do ciclo de correção (ficha 14).
  - (b) Deixar como limitação declarada.
- **Recomendação:** (a).
- **Decisão:** (a) — corrigidos em 28/09 (decisão 58; achado 4.36); os registros oficiais da Fase 3 não mudam; a sonda de detecção de correção rodou sobre os dois (`sonda_correcao.py`, saída em `resultados_alvo/fase3b_correcao/`; leitura em `roadmap.md` §3).

### 14. Ciclo de correção da biblioteca — o que a sonda mostrou e o que entra na Fase 4
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 28/09/2026
- **O que é:** Você definiu o requisito em 28/09: quando um erro que o agente documentou na biblioteca é corrigido no sistema — com a sugestão dele ou não —, o agente deve perceber e registrar que foi corrigido, sem apagar o histórico (erro + solução sugerida + solução aplicada). A sonda de 28/09 apresentou os dois casos corrigidos ao `qwen2.5:7b` lendo a própria biblioteca L1 e mostrou que, com o prompt congelado da Fase 3, ele **não percebe**: repete as edições antigas, só os limites do validador impedem o texto de entrar de novo, e diagnostica o `efe-10` corrigido com a causa errada. O desenho do que falta (uma operação de edição "correção", um estado por verbete, recuperação das notas pelo id do caso e validação em código) está em `roadmap.md` §4.2.
- **Por que importa:** É parte da função do agente; sem isso a biblioteca acumula erros já corrigidos e o agente segue documentação velha.
- **Opções:**
  - (a) Encaixar o desenho do §4.2 no plano da Fase 4 e guardar a saída da sonda (`resultados_alvo/fase3b_correcao/`) no commit como primeira medição.
  - (b) Encaixar na Fase 4 sem versionar a sonda.
- **Recomendação:** (a).
- **Decisão:** (a) — o desenho do §4.2 do roadmap entra no plano da Fase 4 e a saída da sonda (`resultados_alvo/fase3b_correcao/`) entra no commit (você adiciona). A rodada 4 do levantamento (§6.13, tópico "manutenção e atualização de documentação por LLM") traz a literatura que fundamenta o ciclo de correção.

### 15. O registro das condições da 3-B guarda só o último modelo quando o script roda vários
- **Estado:** fechada em 29/09/2026
- **Quem decide:** Eric
- **Aberta em:** 28/09/2026
- **O que é:** `rodar_fase3b.ps1` chama `executar_fase3b.py` uma vez por modelo, e cada chamada regrava `condicoes_3b.json` na pasta de saída com a própria lista de modelos — ao fim fica só o último. Em `resultados_alvo/fase3b_ineditos/condicoes_3b.json` consta `"modelos": ["qwen2.5:7b"]`, embora o `qwen2.5-coder:3b` também tenha rodado (achado ao fechar a corrida, 28/09 23:15). Os resultados não são afetados: `resumo_fase3.json` (`metadados.modelos`) e os JSONL por modelo estão completos; a ponte de 21/09 tem o mesmo comportamento.
- **Por que importa:** É o arquivo que diz sob que condições a corrida rodou (modo, versões, Ollama, modelos); quem ler só ele acha que a corrida teve um modelo.
- **Opções:**
  - (a) Corrigir `executar_fase3b.py` para juntar a lista de modelos já gravada à nova ao regravar o arquivo (com teste em `testar_fase3b.py`), e regravar o arquivo de `fase3b_ineditos/` e o de `fase3b_ponte/` pela mesma função, com a lista completa.
  - (b) Só registrar aqui.
- **Recomendação:** (a) — a correção é pequena e vale para a troca cruzada, que também roda dois modelos.
- **Decisão:** (a) — feito em 29/09/2026: `_gravar_condicoes` (`executar_fase3b.py`) passou a juntar a lista de modelos de chamadas sucessivas na mesma pasta, mantendo o `criado_em` da primeira, e a recusar um modo diferente na mesma saída; a opção `--completar-condicoes` refez os arquivos de `fase3b_ineditos` (`['qwen2.5:7b', 'qwen2.5-coder:3b']`) e `fase3b_ponte` (`['qwen2.5-coder:7b', 'qwen2.5-coder:3b', 'qwen2.5:7b']`) a partir dos JSONL de diagnóstico; dois testes novos em `testar_fase3b.py` (21 ok).

### 16. Quais filtros da documentação autogerida entram no plano da Fase 4
- **Estado:** fechada em 30/09/2026
- **Quem decide:** Eric
- **Aberta em:** 29/09/2026
- **O que é:** A rodada 4 do levantamento (`2-pesquisa-e-literatura/levantamento-2026-09-29-documentacao-autogerida.md`, §6.13: 8 tópicos, 121 afirmações verificadas — 100 confirmadas e 21 parciais — por 8 pesquisadores e 8 verificadores céticos, 3 rejeitadas) terminou num mapa de 26 filtros (§6.13.10): 14 adotados, 6 adiados, 6 descartados, com o motivo e a fonte de cada um. Os adotados, em resumo: (1) reordenar os campos do bloco de edição para a evidência (TRECHO e id do caso) vir antes do texto; (2) proposta decomposta em alegações curtas, cada uma amarrada a um trecho; (3) retificação só com TRECHO e id do caso preenchidos e cruzados; (5) uma segunda chamada ao modelo com a opção explícita de "nenhuma edição" (custa uma inferência a mais por proposta); (6) abstenção premiada — "NENHUMA" válida e pontuada; (8) checagem em código de nome de arquivo, endpoint e mensagem citados contra o sistema, antes dos 30 motivos; (10) dois tipos de saída para o mesmo trecho — "sinalizar" e "retificar"; (11) peso por tipo de edição na admissão (retificação exige mais); (12) redundância por n-gramas contra o próprio verbete, em código; (13) proveniência por edição (id do caso, data, solução sugerida e aplicada) — é o ciclo de correção da ficha 14; (14) auditoria separada de admissão e de atualização; (15) resolução determinística de conflito entre edições no mesmo trecho; (22) métricas de qualidade calculadas a cada rodada sem humano; (23) revisão humana amostral como porta final. Adiados (dependem de medir custo ou de mais dados): decodificação restrita por gramática (9), verificador de fidelidade pequeno (16), verificação por execução (17), consolidação periódica (18), juiz pequeno especializado (20), classificador de vacuidade (25). Descartados: confiança verbalizada como corte (4), segunda passada de autocrítica do próprio modelo (7 e 19), juiz genérico por LLM (21), detector por estado interno (24), grafo de propagação entre verbetes (26).
- **Por que importa:** É a resposta da literatura à sua pergunta de 29/09 (filtros na geração e na gestão da documentação, mantendo a revisão humana); o que você aprovar vira requisito do plano da Fase 4, junto com o ciclo de correção (ficha 14) e a cópia curada (ficha 2).
- **Opções:**
  - (a) Aprovar os 14 adotados como requisitos do plano, marcando o 5 (segunda chamada) como "medir o custo no i5 antes".
  - (b) Aprovar só os que rodam em código puro (1, 2, 3, 6, 8, 10, 11, 12, 13, 14, 15, 22, 23) e deixar o 5 para depois da medição.
  - (c) Rever linha a linha na hora de arquitetar o plano.
- **Recomendação:** (b) — tudo o que roda em código entra já; a segunda chamada (5) só depois de medida, porque cada inferência do 7B custa de 47 a 78 segundos nesta máquina.
- **Decisão:** (b), em 30/09/2026 ("seguir com a opção recomendada"): os filtros adotados que rodam em código entram no plano da Fase 4 já (mapa em §6.13.10 do levantamento; roadmap §4.4); a segunda chamada ao modelo (filtro 5) só depois de medido o custo, porque cada inferência do 7B leva de 47 a 78 segundos nesta máquina. Decisão 65.

<!-- ! Alteração de IA - Revisar: bloco novo (01/10/2026) com as fichas 17 e 18, abertas no encerramento das Fases 3 e 3-B.
     ! Motivo: o Eric pediu a verificação de que os tópicos das duas fases podem ser dados por concluídos antes do planejamento da Fase 4; a verificação achou duas decisões que só ele pode tomar (o que fazer com as corridas opcionais e com as conferências que ficaram para depois, e se a cópia curada é medida antes de a Fase 4 usá-la). -->
## Abertas em 01/10/2026 (encerramento das Fases 3 e 3-B)

<!-- ! Alteração de IA - Revisar: fichas 17 a 20 fechadas em 06/10/2026 com as respostas do Eric (17 b, 18 a, 19 a, 20 a); o texto das fichas não muda, só o Estado e a Decisão.
     ! Motivo: o Eric respondeu as quatro no chat de 06/10, e a regra é fechar a ficha trocando o Estado e preenchendo a Decisão, nunca apagando; as corridas das fichas 18 e 19 viraram um comando só (sonda com -Versoes 0,1 -Curada), e a sequência de comandos da noite está no roadmap §2 (corrida 12). -->

Com a troca cruzada rodada, todas as corridas previstas da Fase 3-B estão feitas e analisadas (`3-resultados-e-analises/fase-3b-relatorio.md`, com a lista de fechamento no §9). Sobram duas decisões, e nenhuma impede o planejamento da Fase 4.

### 17. Encerrar a Fase 3-B: corridas opcionais e conferências que ficaram para depois
- **Estado:** fechada em 06/10/2026
- **Quem decide:** Eric
- **Aberta em:** 01/10/2026
- **O que é:** Todas as corridas previstas da Fase 3-B rodaram e estão analisadas. Ficaram de fora duas corridas marcadas como opcionais desde o início: a corrida 5 (o modelo recebe documentação errada de propósito, para ver se a biblioteca que ele mesmo escreveu muda a obediência cega; 72 inferências, cerca de 1h20) e a corrida 7 (o Coder 7B nos 36 casos inéditos; 108 inferências, cerca de 2 h). E duas conferências suas que tinham ficado para depois: os 6 casos inéditos de amostra (`lex-16`, `sin-20`, `semt-18`, `tra-19`, `run-20` e `efe-20`, em `banco_casos_ineditos.py`) e a planilha da curadoria da L1 (`resultados_alvo/fase3/curadoria_L1__qwen2.5_7b.md`, 40 linhas; também na aba Curadoria da L1 do painel).
- **Por que importa:** Sem a sua palavra a fase fica quase fechada. As duas corridas não mudam a decisão do modelo, mas a 7 é a única medida que falta no comparativo qwen × Coder. As duas conferências são as únicas partes da 3-B em que nenhuma pessoa olhou o que a IA escreveu (os casos novos) e julgou (30 das 40 avaliações da curadoria). E enquanto alguma corrida puder precisar deles, os dois Coder continuam ocupando 6,6 GB no Ollama.
- **Opções:**
  - (a) Encerrar agora: as opcionais não rodam, as duas conferências ficam como ressalva declarada no relatório da 3-B (limitação 5), e os dois Coder saem do Ollama (`ollama rm qwen2.5-coder:7b qwen2.5-coder:3b`).
  - (b) Encerrar depois de você conferir os 6 casos e a planilha (cerca de uma hora de leitura; basta dizer "ok como está" ou o número das linhas que mudam); as opcionais não rodam.
  - (c) Antes de encerrar, rodar a corrida 7 numa noite (o comando está no roadmap), com ou sem as conferências.
- **Recomendação:** (b). A leitura não bloqueia o planejamento da Fase 4, tira duas ressalvas do relatório, e a planilha decide o que fica na biblioteca que a Fase 4 vai usar. As opcionais não mudam a decisão: o Coder 7B não alcançou o qwen na troca cruzada, e a obediência cega já tem medida na Fase 2-B.
- **Decisão:** (b), em 06/10/2026: o Eric conferiu os 6 casos inéditos de amostra e as 40 linhas da planilha da curadoria ("verifiquei cada um, estão OK"); nenhuma linha muda, e as duas ressalvas saem do relatório da 3-B (§8, limitação 6; §9, linhas 6 e 13). As corridas opcionais 5 e 7 não rodam. Como nenhuma corrida restante usa os dois Coder, eles podem sair do Ollama (`ollama rm qwen2.5-coder:7b qwen2.5-coder:3b`); o comando fica por último na sequência da noite, e é o Eric quem o roda. Em 06/10 à tarde o Eric rodou as duas opcionais mesmo assim (corridas 5 e 7, feitas e analisadas: relatório da 3-B §4.1 e §4.2); o resultado da 7 abriu a ficha 21.

### 18. Medir a cópia curada da L1 antes de a Fase 4 usá-la
- **Estado:** fechada em 06/10/2026
- **Quem decide:** Eric
- **Aberta em:** 01/10/2026
- **O que é:** A biblioteca que a Fase 4 vai usar (`Programacao/AgenteCore/biblioteca_producao/`) é a L1 do `qwen2.5:7b` sem as 17 edições que a curadoria reprovou: ficam 23 das 40. Essa cópia nunca foi medida. O que se mediu foi a L1 inteira: 88,9% de acerto nos 36 casos oficiais e 72,2% nos 36 inéditos, contra 77,8% e 75,0% com a biblioteca original.
- **Por que importa:** A revisão das edições mostrou que o ganho da Fase 3 não pode ser creditado à verdade das notas (achado 4.35), e de onde ele vem não foi isolado; por isso não dá para prever se tirar 17 notas mexe no resultado. E a troca cruzada mostrou que uma nota num verbete muito recuperado muda respostas (achado 4.42). Sem essa medida a Fase 4 começa sem saber quanto a própria biblioteca rende na versão atual do Ollama.
- **Opções:**
  - (a) Rodar agora, numa noite: `qwen2.5:7b` lendo a cópia curada nos 36 casos oficiais e nos 36 inéditos, mais a biblioteca original nos inéditos na versão atual do Ollama (108 inferências, cerca de 2h15). Pede um modo novo no executor da 3-B para ler a pasta da cópia curada, que o Claude escreve e testa antes. A comparação com a L1 inteira, medida na Fase 3, vale porque a ponte de 30/09 deixou o `qwen2.5:7b` dentro do limite (1 caso de diferença em 36).
  - (b) Pôr essa medição como a primeira corrida do plano da Fase 4 (mesma conta, mesmo modo novo).
  - (c) Não medir: a L1 curada entra na Fase 4 como ponto de partida sem número próprio.
- **Recomendação:** (a). É uma noite de máquina, e o resultado pode mudar o que o plano da Fase 4 assume sobre a biblioteca de partida; o planejamento segue enquanto a corrida roda.
- **Decisão:** (a), em 06/10/2026: a cópia curada roda na mesma noite da sonda de confiança (ficha 19), como a versão reservada L100 ("L1 curada" nas análises) de `sonda_confianca.py --curada`, nos 36 casos oficiais e nos 36 inéditos, já com as probabilidades por token; a biblioteca original nos inéditos na versão atual do Ollama sai da mesma corrida (L0 nos 72). Comando único, em `Programacao/AgenteCore/experimentos`: `powershell -ExecutionPolicy Bypass -File rodar_sonda_confianca.ps1 -Versoes 0,1 -Curada` (216 inferências, cerca de 4 h). O modo foi escrito e testado antes (`testar_pre_fase4.py`, 47 testes). Rodou em 06/10/2026 (14:46 a 18:47, 04h01, sem falhas): a cópia curada rende como a L1 inteira (80,6% contra 81,9% nos 72 casos; b/c 1/2) e custa menos (61,1 contra 70,5 s por diagnóstico); relatório da Pré-Fase 4 §4.2, achado 4.50, decisão 71.

## Abertas em 01/10/2026 (Pré-Fase 4)

<!-- ! Alteração de IA - Revisar: bloco novo (01/10/2026) com as duas decisões que a Pré-Fase 4 deixou com o Eric: a noite da sonda de confiança e o custo da parte B da pesquisa bibliográfica.
     ! Motivo: as duas perguntas foram feitas no chat, e a regra do projeto é que toda pendência nova vire ficha aqui, para aparecer no painel na lista do que depende do Eric. Sem as fichas, a corrida 12 e a parte B ficariam paradas sem registro do porquê. -->

### 19. Combinar a noite da sonda de confiança (corrida 12)
- **Estado:** fechada em 06/10/2026
- **Quem decide:** Eric
- **Aberta em:** 01/10/2026
- **O que é:** A corrida 12 mede se a probabilidade que o modelo dá ao rótulo da causa separa acerto de erro. O `qwen2.5:7b` lê a biblioteca L1 dele nos 36 casos oficiais de avaliação e nos 36 inéditos, com o mesmo executor e o mesmo prompt da Fase 3, e o Ollama grava a probabilidade de cada token num arquivo ao lado do registro (`logprobs__L1.jsonl`). O script está pronto e testado (`sonda_confianca.py` e `rodar_sonda_confianca.ps1`). A máquina precisa estar livre: o modelo pede 6,5 GB de RAM livres, e com o VS Code e a sessão do Claude abertos sobram cerca de 5.
- **Por que importa:** É a medição que diz se o agente da Fase 4 pode usar a probabilidade do rótulo para pedir revisão humana. Nos 72 casos o modelo erra cerca de 14 (pelas corridas já feitas com a L1); com tão poucos erros a medida sai com intervalo largo, e por isso a opção de rodar também com a biblioteca original (L0).
- **Opções:**
  - (a) Uma noite com L0 e L1: em `Programacao/AgenteCore/experimentos`, `powershell -ExecutionPolicy Bypass -File rodar_sonda_confianca.ps1 -Versoes 0,1` (144 inferências, cerca de 2h40).
  - (b) Só a L1: o mesmo comando sem `-Versoes` (72 inferências, cerca de 1h15).
  - (c) Não rodar: a Fase 4 fica com os dois sinais que não custam inferência (a causa respondida ser tratada por um verbete do contexto, e a causa respondida ser de uma classe que a rota de busca aponta; relatório da Pré-Fase 4, seções 3.3 e 4.1).
- **Recomendação:** (a). Dobra o número de erros na amostra pelo custo de uma hora e meia a mais na mesma noite. Se a ficha 18 sair como (a), a cópia curada pode entrar na mesma noite.
- **Decisão:** (a), em 06/10/2026: L0 e L1 na mesma noite, junto com a cópia curada da ficha 18. Comando único: `powershell -ExecutionPolicy Bypass -File rodar_sonda_confianca.ps1 -Versoes 0,1 -Curada`. A máquina precisa estar sem o VS Code e sem a sessão do Claude (o script espera 6,5 GB livres); a análise (`analisar_confianca.py`) roda sozinha no fim e o resultado entra no relatório da Pré-Fase 4 e no painel na sessão seguinte. Rodou em 06/10/2026 (216 inferências, 04h01, sem falhas): AUROC 0,783 para a probabilidade conjunta do rótulo, contra 0,541 e 0,626 dos dois sinais grátis; metade dos erros sai confiante, e o sinal vale como triagem, não como barreira; relatório §4.2, achado 4.49.

### 20. Parte B da pesquisa bibliográfica (raciocínio aberto): com que custo
- **Estado:** fechada em 06/10/2026
- **Quem decide:** Eric
- **Aberta em:** 01/10/2026
- **O que é:** A rodada 5 da pesquisa tem duas partes. A parte A (o repositório colibri, as pesquisas que ele cita, inferência com os pesos fora da RAM, modelos MoE pequenos e atlas) rodou e está integrada ao levantamento (§6.14.1 a §6.14.5): 31 agentes e cerca de 1,13 milhão de tokens. A estimativa que dei para as duas partes juntas era de cerca de 1,5 milhão; a parte A sozinha gastou três quartos disso. A parte B são seis tópicos sobre o raciocínio aberto: se o raciocínio escrito é o que decidiu a resposta, formatos de trilha e exigências de registro, relatório para quem desenvolve, atribuição ao contexto, confiança por probabilidade e uso das trilhas para melhorar o sistema.
- **Por que importa:** A especificação da trilha e do relatório para a Fase 4 e a leitura da sonda de confiança se apoiam nessa literatura. O plano aprovado já autoriza a rodada; o que mudou foi o custo, e a regra de economia de tokens é sua.
- **Opções:**
  - (a) Mesmo rigor da parte A: até 16 afirmações verificadas por tópico, cerca de 37 agentes, estimativa de 1,3 milhão de tokens.
  - (b) Até 12 afirmações verificadas por tópico: estimativa de 1,1 milhão de tokens; as que passarem do teto ficam registradas como não verificadas.
  - (c) Só os três tópicos de que a especificação mais depende (formatos de trilha, confiança por probabilidade e uso das trilhas): cerca de metade do custo; os outros três ficam para depois.
- **Recomendação:** (a). A diferença para (b) é de cerca de 15%, e as afirmações além do teto são justamente as que ficariam sem verificação. Se a prioridade for economia, (c) cobre o que a especificação precisa.
- **Decisão:** (a), em 06/10/2026: mesmo rigor da parte A (até 16 afirmações verificadas por tópico, cerca de 37 agentes, estimativa de 1,3 milhão de tokens). O Workflow roda na sessão seguinte à noite de corridas, porque as corridas pedem a máquina sem a sessão do Claude aberta.

<!-- ! Alteração de IA - Revisar: bloco novo (06/10/2026) com a ficha 21, aberta pelo resultado da corrida 7 (o Coder 7B nos 36 inéditos), que o Eric rodou na tarde de 06/10.
     ! Motivo: o comparativo qwen × Coder (§9) tinha deixado escrita a condição que reabriria a decisão 52: "o Coder vencer o qwen nos casos inéditos". Ela se cumpriu em parte, dentro do ruído; o que fazer com isso é decisão do Eric, e a regra do projeto é que toda decisão dele vire ficha. -->
## Abertas em 06/10/2026 (depois das corridas 5 e 7)

<!-- ! Alteração de IA - Revisar: parágrafo novo (22/10/2026) com a resposta do Eric à ficha 21 e, na ficha, a linha Decisão com a escolha dele e o caminho até a corrida; a ficha continua aberta.
     ! Motivo: o Eric escolheu a opção (b), repetir a corrida antes de decidir, na primeira sessão do Claude Code no aplicativo; a ficha só fecha com a leitura dessa corrida, e o painel lê o estado e a decisão daqui. Como o Ollama passou de 0.34.4 (corridas de 06/10) para 0.40.2, a repetição pede uma ponte de versão antes (decisão 47). -->
**Decidido pelo Eric em 22/10/2026:** ficha 21, opção (b): repetir o `qwen2.5-coder:7b` e o `qwen2.5:7b` com a L1 de cada um nos 36 inéditos, numa corrida só, antes de decidir sobre a decisão 52. Como o Ollama já está em 0.40.2 (as corridas de 06/10 rodaram em 0.34.4), entra antes uma ponte de versão com os dois modelos. Os comandos são as corridas 14 e 15 do [roadmap](roadmap.md) §2; a ficha fica aberta até a leitura dessa corrida.

### 21. O Coder 7B ficou à frente nos 36 inéditos: rever a decisão 52?
- **Estado:** fechada em 23/10/2026
- **Quem decide:** Eric
- **Aberta em:** 06/10/2026
- **O que é:** A corrida 7 (`resultados_alvo/fase3b_ineditos_coder7b/`, Ollama 0.34.4) pôs o `qwen2.5-coder:7b` nos mesmos 36 casos inéditos que o `qwen2.5:7b` rodou em 28/09, com a biblioteca original e com as versões que cada um escreveu. Com a biblioteca original, o Coder acerta 83,3% contra 75,0% (b/c 4/1, p = 0,375); com a L1 de cada um, 86,1% contra 72,2% (b/c 6/1, p = 0,125); com a L3, 75,0% contra 80,6% (b/c 1/3). Somando os 36 oficiais da Fase 3 e os 36 inéditos, com a L1 de cada um, o placar é 7/7 (p = 1,00): o que o Coder ganha nos inéditos é o que perde nos oficiais. Por classe com a L1 (6 casos cada), o Coder ganha em lexica, semantica, efeito e empata nas outras. Relatório da 3-B §4.1; comparativo §9; achado 4.52.
- **Por que importa:** O comparativo qwen × Coder (§9, item 4) tinha escrito antes da corrida o que mudaria a decisão 52: "o Coder vencer o qwen nos casos inéditos, ou ler a biblioteca do qwen melhor do que o próprio qwen". A segunda condição não se cumpriu (troca cruzada, 01/10). A primeira se cumpriu em parte: o Coder vence com L0 e L1, por 3 e 5 casos de saldo, e perde com L3; nenhuma diferença passa do efeito mínimo detectável (19,4 pontos nos 36) nem do ruído de uma corrida por condição (de 0 a 3 casos em 36). A decisão 52 saiu da regra pré-registrada nos 36 oficiais, em que o qwen fica à frente em todas as versões; os dois modelos custam o mesmo (cerca de 70 s por diagnóstico) e têm a mesma licença (Apache-2.0). Trocar o modelo agora invalidaria a L1 curada já medida (decisão 71) e a comparação com as fases anteriores.
- **Opções:**
  - (a) Manter a decisão 52 e registrar o resultado como limitação declarada: a regra pré-registrada vale nos 36 oficiais, o resultado nos inéditos fica dentro do ruído, e o plano da Fase 4 ganha o item "mais casos inéditos antes de qualquer troca de modelo" (o Coder 7B entra como candidato declarado para uma reavaliação com mais casos).
  - (b) Antes de decidir, repetir o Coder 7B e o `qwen2.5:7b` com a L1 de cada um nos 36 inéditos, numa corrida só (72 inferências, cerca de 1h30), para saber se o saldo de 5 casos se mantém fora da variação entre corridas.
  - (c) Rever a decisão 52 agora e adotar o Coder 7B com a L1 que ele escreveu: exigiria repetir a curadoria da biblioteca dele, a medição da cópia curada e a sonda de confiança (cerca de duas noites), e deixaria a Fase 4 com um modelo que perde nos 36 oficiais e empata nos 72.
- **Recomendação:** (a). A regra foi fixada antes da bateria para não ser mudada por um resultado dentro do ruído, e é isso que este é; a (b) custa uma noite e, com b/c 6/1, ainda ficaria abaixo do efeito mínimo detectável. O registro honesto (comparativo §9 e achado 4.52) basta para a banca, e a Fase 4 pode reabrir a pergunta com mais casos.
- **Decisão:** (b) em 22/10/2026 e, com a repetição lida, (a) em 23/10/2026 (decisão 73): a decisão 52 fica. As corridas 14 e 15 rodaram em 23/10 (Ollama 0.40.2): na ponte os dois modelos ficaram pareáveis com a Fase 3 (b/c 1/0 nos dois); na repetição dos 36 inéditos com a L1 de cada um, o Coder 7B acertou 83,3% e o qwen2.5:7b 72,2%, b/c 5/1 (p = 0,219), saldo +4 contra +5 na corrida 7, um caso acima da maior variação entre corridas iguais (3 casos); nos 72 casos nunca vistos, 6/7 (empate, como os 7/7 da corrida 7). O saldo se reproduz, mas não separa os dois no teste pareado e some quando os 36 oficiais entram na conta; a regra pré-registrada (decisão 36) decide pelos 36 oficiais, onde o qwen está à frente. Fica como limitação declarada no comparativo (§9.1) e no relatório da 3-B (§4.3), e o plano da Fase 4 ganha o item "mais casos inéditos". Números em `analise_fase3b.json` (blocos `tb_pontes`, `tb_repeticao`, `tb_repeticao_modelos`) e `comparativo_qwen_coder.json`; achado 4.53.

## Abertas em 22/10/2026 (cópia no repositório do orientador)

<!-- ! Alteração de IA - Revisar: bloco novo com a ficha 22, aberta ao preparar a cópia do TCC para o repositório da disciplina (decisão 72).
     ! Motivo: o script de sincronização precisou deixar a `.venv` da CobaiaAPI fora da cópia e, ao fazê-lo, mostrou que ela está rastreada no principal apesar do `.gitignore`; tirá-la do rastreio é comando do Eric (regra do CLAUDE.md), então vira ficha. -->

### 22. A `.venv` da CobaiaAPI está versionada apesar de o `.gitignore` mandar não versionar
- **Estado:** fechada em 23/10/2026
- **Quem decide:** Eric
- **Aberta em:** 22/10/2026
- **O que é:** `Programacao/CobaiaAPI/.venv/` tem 2.113 arquivos rastreados pelo git (`git ls-files Programacao/CobaiaAPI/.venv | wc -l`), embora o `.gitignore` tenha a regra `.venv/` com o aviso de que a pasta grava caminhos absolutos desta máquina (`pyvenv.cfg` com `C:\Python314`) e só tem binários de Windows. A pasta entrou no primeiro commit do repositório (`ab4da6a1`, 31/08/2026), antes da regra, e o `.gitignore` não tira do rastreio o que já estava rastreado. Quem clona recebe a pasta inteira, com um `ruff.exe` de 25 MB, e o `install.py` a recria de qualquer forma. O script `ferramentas/sincronizar_orientador.py` já a deixa fora da cópia do orientador.
- **Por que importa:** dos 4.671 arquivos rastreados, 2.113 são essa venv, que não funciona em outra máquina e confunde quem lê o repositório; e o README, na seção "O que é versionado e por quê", diz que a `.venv` não é versionada.
- **Opções:**
  - (a) Tirar do rastreio sem apagar do disco: `git rm -r --cached Programacao/CobaiaAPI/.venv` e commitar; a pasta continua na máquina e a regra do `.gitignore` passa a valer. O histórico antigo guarda os arquivos (o repositório não encolhe sem reescrever o histórico).
  - (b) Deixar como está e registrar a exceção no `.gitignore` e no README.
- **Recomendação:** (a): é o que o `.gitignore` e o README já dizem; comando único, reversível, e o instalador recria a venv em segundos.
- **Decisão:** (a), pelo Eric em 23/10/2026 (decisão 74): a `.venv` sai do rastreio sem sair do disco. O comando é do Eric, antes do commit: `git rm -r --cached Programacao/CobaiaAPI/.venv` (o Claude não mexe no índice, regra do CLAUDE.md; em 23/10 a tentativa dele foi barrada pelo próprio modo automático). Depois do commit a regra `.venv/` do `.gitignore` passa a valer, o README já descreve a pasta como não versionada e o script de sincronização continua a deixá-la fora da cópia do orientador.

<!-- ! Alteração de IA - Revisar: fichas 23 e 24 abertas em 23/10/2026, depois da parte B da pesquisa da Pré-Fase 4 (nove tópicos em duas ondas), e fechadas no mesmo dia pelo Eric (decisões 77 e 78).
     ! Motivo: a onda 1 virou a especificação da trilha de raciocínio aberta (versão 1), que a Fase 4 implementa e que precisa do aval do Eric; a onda 2 marcou como adiada a saída restrita por gramática que o roadmap §4.1 previa, porque ela muda a probabilidade do rótulo que a trilha usa como sinal, e isso é decisão dele. -->
### 23. Especificação da trilha de raciocínio aberta: aprovar a versão 1 como base da Fase 4
- **Estado:** fechada em 23/10/2026
- **Quem decide:** Eric
- **Aberta em:** 23/10/2026
- **O que é:** A especificação `Documentacao/memorial/5-metodo-e-ferramental/especificacao-trilha-e-relatorio.md` (versão 1, 23/10/2026) diz o que a Fase 4 registra em cada passo do agente: um arquivo JSONL por corrida (esquema versão 2, compatível com o protótipo `trilha.py`, com cabeçalho de corrida e texto grande gravado uma vez por hash); um nó de decisão por decisão (alternativas consideradas, evidência, resultado, contraste "por que esta causa e não a segunda", divergência obrigatória entre o que o modelo declarou e o que o código mediu, probabilidade do rótulo e justificativa em linguagem humana gerada por molde em código); as conferências em código; os testes de intervenção (remover, trocar ou tirar o verbete citado e refazer a inferência) só por gatilho ou numa amostra, porque cada inferência extra custa de 47 a 78 s; a taxonomia de falhas com a origem do defeito (programa, modelo, cura, biblioteca, harness); a regressão por trilha de referência; o aprendizado só por acréscimo validado; o trace do Playwright como evidência do nó que falhou; o relatório por caso em ordem fixa; e a avaliação da própria trilha nos 36 casos de avaliação. Cada escolha vem do mapa de arquitetura da onda 1 da parte B da pesquisa (levantamento §6.14.16: 18 adotadas, 2 adiadas, 10 descartadas) ou do que o projeto já mediu; o que a literatura descartou (segunda chamada ao modelo para explicar, raciocínio antes da resposta, localizar o erro por LLM, OpenTelemetry como formato nativo) está lá com o motivo.
- **Por que importa:** É o desenho que a Fase 4 implementa para abrir o raciocínio do agente, pedido do Eric em 23/10/2026 (tracking de cada decisão e ação com a justificativa em linguagem humana, formando uma árvore navegável, para avaliar o modelo durante o projeto e para o desenvolvedor achar o ponto do erro). Sem o aval, a Fase 4 começaria sem saber o que gravar em cada passo, e cada opção descartada poderia voltar sem o motivo registrado.
- **Opções:**
  - (a) Aprovar a versão 1 como base da Fase 4, com os limiares do selo de probabilidade (alto, médio, baixo) a fixar pela curva risco-cobertura nos 90 casos antes da primeira corrida (seção 14 da especificação).
  - (b) Aprovar com mudanças: dizer quais seções mudam (por exemplo, os gatilhos de intervenção da seção 6.1 ou a ordem do relatório da seção 11) e o que trocar.
  - (c) Devolver para uma versão 2 depois de uma prova de conceito sobre as corridas já gravadas (o `trilha.py` já remonta 3 trilhas e 108 relatórios de caso, 36 por trilha, sem rodar modelo; o número foi corrigido em 26/10/2026, a ficha dizia 111, que é a contagem com os três índices).
- **Recomendação:** (a): a versão 1 só adota o que a literatura verificada e as medições do projeto sustentam, e o que ela deixa em aberto (limiares, tamanho da trilha e do trace) só se mede na Fase 4.
- **Decisão:** (a), pelo Eric em 23/10/2026 (decisão 77): a versão 1 da especificação é a base da Fase 4; os limiares do selo de probabilidade (alto, médio, baixo) saem da curva risco-cobertura nos 90 casos antes da primeira corrida da Fase 4 (seção 14 da especificação).

### 24. Saída restrita por gramática na Fase 4: manter o que o roadmap previa ou adiar, como diz o mapa da onda 2
- **Estado:** fechada em 23/10/2026
- **Quem decide:** Eric
- **Aberta em:** 23/10/2026
- **O que é:** O roadmap (§4.1) prevê, no diagnóstico da Fase 4, saída restrita por gramática (a lista fechada das 23 causas imposta ao modelo por GBNF ou JSON schema do Ollama), herdada do mapa das LLMs locais (decisão 55). O mapa de viabilidade da onda 2 da parte B da pesquisa (levantamento §6.14.16, "Parte B, onda 2") marca essa opção como adiada: nos estudos verificados, a restrição degrada modelos ajustados por instrução e os empurra para alternativas de menor confiança, e a probabilidade do rótulo medida sob gramática não é a mesma que a trilha vai usar como sinal de confiança (§6.14.10). Hoje as quatro linhas da resposta são conferidas em código, sem gramática (conferência `quatro_linhas_presentes` do `trilha.py`).
- **Por que importa:** A probabilidade do rótulo é um campo da trilha (especificação, seções 6.3 e 14) e é o sinal que separa acerto de erro na corrida 12 (AUROC 0,78, relatório da Pré-Fase 4). Se a gramática entrar, o limiar de abstenção e a comparação com as Fases 2-A a 3-B precisam ser refeitos com e sem ela (risco 4 do mapa da onda 2). Se não entrar, a Fase 4 continua dependendo da conferência em código das quatro linhas, que já existe.
- **Opções:**
  - (a) Adiar a gramática: Fase 4 sem decodificação restrita, com a conferência das quatro linhas em código e a probabilidade lida no token do rótulo, como a especificação já prevê; a gramática só volta se o formato inválido passar a custar casos, medido na trilha.
  - (b) Manter a gramática prevista: rodar os 90 casos com e sem ela antes da Fase 4 (cerca de 1h40 por corrida, pela resposta mediana de 66,7 s), comparar acerto e AUROC e recalibrar o limiar.
- **Recomendação:** (a): o formato já é conferido em código, e a gramática mexeria no único sinal interno barato que o projeto tem, sem ganho medido.
- **Decisão:** (a), pelo Eric em 23/10/2026 (decisão 78): a Fase 4 roda sem decodificação restrita; as quatro linhas continuam conferidas em código e a probabilidade é lida no token do rótulo; a gramática só volta se o formato inválido passar a custar casos, medido na trilha. O roadmap §4.1 foi atualizado.

<!-- ! Alteração de IA - Revisar: ficha 25 aberta em 26/10/2026, no fechamento da Pré-Fase 4 (P7).
     ! Motivo: o handoff de 22/10 previa, no fechamento da fase, uma ficha sobre o texto da Pré-Fase 4 para o projeto ABNT, que só se aplica com o sim do Eric; o item 10 do projeto (referencial do TCC final) é o único ainda aberto na entrega, e as sínteses do colibri citam documentos do repositório com letras e títulos inconsistentes, o que precisa ser unificado antes de entrar no texto formal. -->
<!-- ! Alteração de IA - Revisar: ficha 25 fechada em 03/11/2026 pela opção (b), com a mudança de alvo que o Eric pediu (documento do TCC no molde do orientador em vez de versão 5 do projeto de pesquisa); só o Estado e a Decisão mudaram.
     ! Motivo: o Eric respondeu a ficha nesta sessão ("pode seguir a opção B, para termos um novo documento provisório") e pediu o molde do orientador e a norma do próprio documento; sem a Decisão preenchida o painel seguiria mostrando a ficha aberta. -->
### 25. Levar os achados da Pré-Fase 4 ao texto do projeto ABNT: o quê e quando
- **Estado:** fechada em 03/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A Pré-Fase 4 produziu três coisas que cabem no texto formal: fundamentação (o levantamento §6.14, 14 tópicos com 617 referências no arquivo, sobre modelos grandes pelo disco, atlas, raciocínio aberto, confiança por probabilidade, memória e visualização), método (a especificação da trilha de raciocínio aberta, versão 1, decisão 77) e resultados (o veredito do colibri, o atlas dos dados do projeto e a sonda de confiança, corrida 12). O projeto de pesquisa ABNT está na versão 4-beta (30/09/2026) e só o item 10 (referencial do TCC final) ficou para a entrega. As sínteses do colibri citam os documentos do repositório `JustVugg/colibri` com letras (2026a, 2026b) e títulos que não batem entre si; para o texto formal, as citações precisam ser unificadas numa entrada ABNT por documento.
- **Por que importa:** Sem decidir o que entra e quando, o material fica só no Memorial, e o texto formal do TCC (a próxima versão do projeto e o TCC final) não cita a literatura verificada nem o desenho da trilha; decidir tarde significa reescrever na entrega.
- **Opções:**
  - (a) Na entrega final do TCC, junto com o item 10: uma seção de fundamentação (raciocínio aberto e confiança por probabilidade), uma de método (a trilha, resumida da especificação) e o veredito do colibri como trabalho relacionado; as citações do repositório unificadas nessa hora. Até lá, nada muda no projeto v4-beta.
  - (b) Agora, numa versão 5 do projeto de pesquisa: as mesmas três partes, com revisão ABNT das citações antes da próxima reunião com o orientador.
  - (c) Só o raciocínio aberto e a confiança entram no texto formal; o colibri e o atlas ficam no Memorial como trabalho avaliado e descartado.
- **Recomendação:** (a): o projeto v4-beta já foi entregue com os itens 1 a 9, e o texto final é quando o referencial se consolida; o Memorial já guarda tudo com as fontes, então nada se perde esperando.
- **Decisão:** (b), pelo Eric em 03/11/2026 (decisão 83), com um acréscimo: o documento provisório sai já no molde do orientador (`Template_TCC_ABNT.docx` e a estrutura de `TCC/README.md` do repositório da disciplina) e na norma do TCC (NBR 14724), não como versão 5 do projeto de pesquisa. A versão 1 é gerada por `ferramentas/gerar_tcc_docx.py` a partir de `Documentacao/TCC - ABNT 14724 - V1.md` (texto com as três partes da ficha e tudo o que as Fases 1 a 4 já mediram, números copiados do Memorial com a origem em comentário), gravada em `Documentacao/TCC_v1_20261103.docx` e copiada para a pasta `TCC/` do clone. A revisão ABNT das citações do colibri e a leitura do grupo ficam para a versão 2, antes da próxima reunião com o orientador.

## Abertas em 26/10/2026 (plano da Fase 4)

<!-- ! Alteração de IA - Revisar: bloco novo com as fichas 26 a 36, abertas ao escrever o plano da Fase 4 (`claude-memoria/plano-aprovado-fase-4.md`, seção 4), uma por decisão que só o Eric pode tomar antes de o código do agente começar.
     ! Motivo: o plano assume a recomendação de cada ficha até a resposta; sem as fichas, as escolhas (sinais de revisão, conjunto de avaliação, modos de injeção, quebra de localizador, k, limiares, verbetes novos, tamanho da trilha, prompt, cobertura da cura, cenários da Fase 5) ficariam só no plano, que o Eric não lê pelo painel. Os números citados vêm dos blocos indicados (`confianca.md`, `experimento_recuperador.md`, relatório da Pré-Fase 4) e de uma contagem por script sobre os bancos de casos em 26/10/2026. -->

<!-- ! Alteração de IA - Revisar: fichas 26 a 36 fechadas em 26/10/2026 com as respostas que o Eric deu uma a uma no quadro da sessão do Claude, no mesmo dia em que aprovou o plano como está: dez pela recomendação (decisão 79) e a 29 pela opção (c), as duas formas de quebra de localizador (decisão 80). Só o Estado e a Decisão de cada ficha mudaram; o caminho do plano no comentário do bloco passou a `claude-memoria/plano-aprovado-fase-4.md`.
     ! Motivo: o Eric pediu as perguntas no quadro em vez do painel; sem a Decisão preenchida, o painel continuaria mostrando as 11 fichas abertas e o plano aprovado apontaria para decisões ainda não registradas. -->
### 26. Sinais de revisão humana: qual manda e o que os outros dois fazem
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A corrida 12 (06/10) mediu três sinais que o agente calcula sem gabarito para dizer "este diagnóstico merece um humano": a probabilidade que o modelo dá ao rótulo (lida nos tokens da resposta; separa acerto de erro com AUROC 0,783 nos 216 diagnósticos, bloco `tb_conf_resumo` de `resultados_alvo/pre_fase4/confianca.md`), "a causa respondida é tratada por um verbete do contexto" (AUROC 0,541) e "a causa respondida é de uma classe que a rota de busca aponta" (0,626). AUROC é a chance de um erro receber nota pior que um acerto; 0,5 é o mesmo que sortear. Nenhum dos três é barreira: metade dos erros sai confiante. O plano da Fase 4 (seção 4) precisa saber como os três entram na trilha, no relatório e no gatilho de intervenção.
- **Por que importa:** É o que define a ordem da fila de revisão humana e o gatilho de intervenção, que custa de 141 a 234 s por caso disparado; sinal demais manda caso certo para revisão à toa, sinal de menos deixa erro passar.
- **Opções:**
  - (a) A probabilidade manda; os dois sinais grátis só desempatam casos de probabilidade igual e viram aviso no relatório ("a causa respondida não é tratada por nenhum verbete entregue").
  - (b) Só a probabilidade; os outros dois ficam como campo da trilha, sem uso.
  - (c) Os três somados numa nota única, com pesos ajustados nos 90 casos da calibração (corrida 16 do plano).
- **Recomendação:** (a): é o sinal mais forte e o mais barato; os outros dois custam zero e ajudam quem lê o relatório, mas combiná-los numa nota única exigiria ajustar pesos em 90 casos com poucos erros.
- **Decisão:** (a), pelo Eric em 26/10/2026, perguntada no quadro da sessão (decisão 79): a probabilidade do rótulo manda na fila de revisão humana e no gatilho de intervenção; os dois sinais grátis só desempatam probabilidade igual e viram aviso no relatório ("a causa respondida não é tratada por nenhum verbete entregue"). Entra no diagnóstico ao vivo do plano aprovado (seção 3.5, pacote P3).

### 27. Conjunto de avaliação da Fase 4: os 72 casos e quantos inéditos a mais
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A decisão 73 pede "mais casos inéditos" antes de qualquer troca de modelo, e o roadmap (§7) põe os 72 casos (36 oficiais de avaliação e 36 inéditos) como conjunto de avaliação. Os 72 continuam como estão, lidos do texto. A pergunta é quantos inéditos a mais, escritos por quem e quando. Os 36 inéditos de 23/09 foram escritos por um agente que leu só o código das cobaias; o Eric conferiu 6 (ficha 12) e depois a planilha inteira (ficha 17), sem mudar nenhum. Com os modos novos da ficha 28, casos novos podem nascer já reproduzíveis na tela.
- **Por que importa:** Com 36 casos o efeito mínimo detectável é de 19,4 pontos (resumo oficial da Fase 3, campo `efeito_minimo_detectavel`) e a variação entre corridas iguais é de 0 a 3 casos; sem mais casos, nenhuma diferença pequena da Fase 4 (tela contra texto, k, lotes da biblioteca) se separa do ruído. Escrever casos custa uma sessão de agente e a conferência do Eric.
- **Opções:**
  - (a) Mais 36 inéditos (6 por classe, 2 por nível), escritos por um agente que lê só o código das cobaias e os modos da ficha 28, conferidos pelo Eric antes da primeira corrida medida (corrida 16 do plano); o conjunto de avaliação passa a 108 casos.
  - (b) Só os 72.
  - (c) Mais 18 (3 por classe), conferidos pelo Eric.
- **Recomendação:** (a): o custo é uma sessão de agente e uma conferência; o ganho é um conjunto de 108 casos em que uma diferença de 4 ou 5 casos deixa de ser ruído, e parte dos casos novos nasce reproduzível na tela.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): mais 36 inéditos (6 por classe, 2 por nível), escritos por um agente que lê só o código das cobaias e os modos novos da ficha 28, conferidos pelo Eric antes da corrida 16; o conjunto de avaliação passa a 108 casos (pacotes P2 e P3 do plano aprovado).

### 28. Modos de injeção novos na CobaiaAPI: a tela só reproduz 20 dos 72 casos
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A CobaiaAPI tem sete modos de injeção de falha (`Programacao/CobaiaAPI/app/fault_injection.py`: `normal`, `error_500`, `latency`, `type_drift`, `field_missing`, `field_renamed`, `malformed_json`), ligados por `POST /api/admin/fault-mode`. Contagem por script em 26/10/2026 sobre os bancos de casos e a partição oficial: esses modos produzem 6 das 23 causas da taxonomia; têm uma dessas causas 11 dos 36 oficiais de avaliação, 9 dos 36 inéditos (20 dos 72) e 15 dos 54 de aprendizado; nenhum caso das classes tradução (`escala_ou_unidade_errada`, `chave_de_juncao_errada`, `contagem_inconsistente`) e efeito (`localizador_quebrado`, `estado_da_tela_divergente`) sai de um modo atual. Os outros 52 dos 72 só existem como texto. A CobaiaAPI é do grupo e pode ganhar modos; o front legado não muda.
- **Por que importa:** A Fase 4 é "o agente na tela": com os modos atuais, só 20 dos 72 casos chegam à tela e o resto continua em texto; e a Fase 5 ("cenários cobrindo os modos injetados e a quebra de localizador") ficaria com seis cenários de contrato, todos na mesma página (`produtos_api.php`).
- **Opções:**
  - (a) Um modo novo por causa que a tela consegue mostrar, começando pelas classes sem nenhum modo: `escala_ou_unidade_errada` (preço em centavos), `formato_de_data_divergente` (data do pedido em outro formato), `chave_de_juncao_errada` (tipo de outro produto), `contagem_inconsistente` (lista com um item a menos), `nulo_inesperado`, `valor_fora_do_dominio`, `corpo_vazio`, `corpo_nao_e_json` (HTML com 200), `codificacao_incorreta`, `limite_de_requisicoes` (429), `recurso_inexistente` (404 em id válido), `registro_duplicado`, `estrutura_aninhada_divergente` e `colecao_no_lugar_de_objeto`, cada um com teste em `tests/test_fault_injection.py`; `localizador_quebrado` e `estado_da_tela_divergente` são armados pelo harness no navegador (ficha 29).
  - (b) Manter os sete modos; o resto dos casos fica em texto, declarado como limitação.
  - (c) Só os modos das classes tradução e efeito (as que não têm nenhum).
- **Recomendação:** (a): cada modo é uma função de poucas linhas no mesmo arquivo, com teste; é o que faz a avaliação na tela cobrir as seis classes e dá à Fase 5 cenários fora de uma página só. Ordem de implementação: tradução e efeito primeiro.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): a CobaiaAPI ganha um modo novo por causa que a tela consegue mostrar, cada um com teste em `tests/test_fault_injection.py`, começando pelas classes tradução e efeito; `localizador_quebrado` e `estado_da_tela_divergente` ficam com o harness no navegador e com a variante do PHP (ficha 29). Pacote P2 do plano aprovado.

### 29. Quebra de localizador: armada pelo harness no navegador ou variante no PHP
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A cura de seletor precisa de localizadores quebrados de propósito (o botão "Saiba mais" muda de texto, o grid muda de id, o cartão ganha um contêiner novo). O front PHP legado foi cedido por um integrante e é mantido intocado; ele não tem `data-testid` nem variantes de tela. Duas formas de quebrar: o harness injeta no navegador, antes de a página carregar (`add_init_script` do Playwright), uma mutação determinística do DOM (renomear id, trocar classe, mudar texto, envolver o elemento, reordenar irmãos), uma por cenário; ou o PHP ganha um modo de quebra por parâmetro de URL ou cookie.
- **Por que importa:** Define o realismo dos cenários de "quebra de localizador" da Fase 5 e se o front legado continua intocado.
- **Opções:**
  - (a) Pelo harness, no navegador, com modos determinísticos documentados em `cenarios_fase4.py` e registrados na trilha como evento do programa.
  - (b) Variante no PHP, com o front alterado.
  - (c) Os dois, e o relatório da fase compara.
- **Recomendação:** (a): não toca o legado, é determinístico, vale para as duas cobaias e fica na trilha; a limitação (quebra armada, não ocorrida) fica declarada.
- **Decisão:** (c), pelo Eric em 26/10/2026, diferente da recomendação (decisão 80): as duas formas. O harness arma a quebra no navegador (mutações determinísticas por cenário em `cenarios_fase4.py`, registradas na trilha como evento do programa) e o front PHP legado ganha uma variante de quebra ligada só por parâmetro de URL ou cookie (sem ele, o front se comporta como hoje), documentada; o relatório da fase compara as duas. A regra "front intocado" do plano passa a "front só com a variante de quebra, desligada por padrão"; a cura (seção 3.6, pacote P4), os cenários (pacote P6) e a corrida 19 cobrem as duas formas.

### 30. k da recuperação: 3 (como medido) ou 5
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** k é quantos verbetes a busca entrega ao prompt. Toda medição até hoje usou k = 3. O experimento do recuperador (corrida 9, `resultados_alvo/recuperador/experimento_recuperador.md`, decisão 61) mediu que o verbete certo está entre os 3 primeiros em 80,0% dos 90 casos e entre os 5 primeiros em 91,1% (nos inéditos, 69,4% nos dois). Com k = 5 o prompt cresce (mais dois verbetes de até 550 caracteres) e o tempo de prefill também; a L1 curada custa 61,1 s por diagnóstico com k = 3 (bloco `tb_conf_acerto`).
- **Por que importa:** Muda o custo por caso e pode mudar o acerto; mas trocar k rompe a comparação com as fases anteriores, então precisa de medida própria.
- **Opções:**
  - (a) Medir os dois na calibração (corrida 16 do plano: L1 curada nos 90 com k = 3 e com k = 5, cerca de 1h50 a mais de máquina) e decidir pela regra pré-registrada R8 do plano: k = 5 só se acertar mais por acurácia balanceada com b + c acima de 3; empate fica com k = 3.
  - (b) Fixar k = 5 sem medir.
  - (c) Manter k = 3.
- **Recomendação:** (a): é a única forma de saber se os 11 pontos de hit@5 viram acerto; custa parte de uma noite.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): a calibração (corrida 16) roda a L1 curada nos 90 casos com k = 3 e com k = 5; k = 5 só entra pela regra pré-registrada R8 do plano (acurácia balanceada maior, com b + c acima de 3; empate fica com k = 3). Pacotes P0 e P3.

### 31. Limiares do selo de confiança e do gatilho: que parcela vai para revisão humana
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A especificação da trilha (seções 6.3 e 14, decisão 77) deixa para a Fase 4 fixar os limiares do selo (alto, médio, baixo) e do gatilho de intervenção e de revisão humana pela curva risco-cobertura nos 90 casos: para cada parcela dos casos de menor probabilidade mandada para revisão, quantos erros ela pega e quantos acertos revisa à toa. Na corrida 12, com a L1 curada nos 72 casos (bloco `tb_conf_revisao` de `confianca.md`): revisar 10% (7 casos) pega 4 dos 14 erros e revisa 3 acertos à toa; 20% (14 casos) pega 4 e revisa 10 à toa; 30% (22 casos) pega 7 e revisa 15 à toa, com 14,0% de risco no que sobra. A curva será refeita nos 90 na corrida 16 e os números exatos gravados em `limiares.json`; a decisão aqui é a parcela.
- **Por que importa:** A parcela é o custo de revisão humana aceito por corrida, e a intervenção custa de 141 a 234 s por caso disparado.
- **Opções:**
  - (a) 30%: baixo = os 30% de menor probabilidade (gatilho de intervenção e de revisão), alto = acima da mediana dos acertos, médio = entre os dois.
  - (b) 20%.
  - (c) 10%.
- **Recomendação:** (a): metade dos erros sai confiante (relatório da Pré-Fase 4 §4.2), então uma parcela pequena pega poucos erros; 30% ainda cabe no custo de intervenção (22 casos em 72, cerca de 1 hora de máquina).
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): 30%. Baixo = os 30% de menor probabilidade (gatilho de intervenção e de revisão humana), alto = acima da mediana dos acertos, médio = entre os dois; os números exatos saem da curva risco-cobertura nos 90 casos na corrida 16 e ficam em `limiares.json` antes da primeira corrida na tela (regra R7). Pacote P3.

### 32. O lugar dos verbetes novos escritos pelo modelo, que a busca nunca entregou
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A L1 curada (`Programacao/AgenteCore/biblioteca_producao/`) tem 40 verbetes: os 36 originais e 4 escritos pelo modelo na época 1 (pasta `aprendidos/`). O atlas (relatório da Pré-Fase 4 §3.3, tabela `tb_atlas_verbetes`) mostrou que a busca nunca entregou nenhum deles em caso nenhum, em nenhuma corrida: eles só aumentam a biblioteca. O ganho medido da L1 veio das notas acrescentadas a verbetes que já existiam.
- **Por que importa:** Um verbete que nunca é recuperado não ajuda e ainda concorre na busca; apagar é perder o que o modelo escreveu e contraria a regra de só acrescentar.
- **Opções:**
  - (a) Ficam; ganham recuperação pelo id do caso de origem (as notas já carregam `[E1 · caso · …]`) e sinais de busca calculados em código a partir do frontmatter (endpoint, entidade, status); a calibração (corrida 16) mede se passam a ser recuperados; se continuarem em zero, vão para uma pasta de espera (`aprendidos_em_espera/`), fora do índice, sem apagar.
  - (b) Pasta de espera já, sem medir.
  - (c) Removidos da cópia de produção (a época 1 oficial em `resultados_alvo/fase3/` continua intocada).
- **Recomendação:** (a): a recuperação por id é exigida pelo ciclo de correção de qualquer forma, e a medida diz se o problema é o texto do verbete ou a busca; a pasta de espera é o fim previsto se nada mudar.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): os 4 verbetes ficam; ganham recuperação pelo id do caso de origem e sinais de busca calculados em código a partir do frontmatter (endpoint, entidade, status); a corrida 16 mede se passam a ser recuperados e, se continuarem em zero, vão para `aprendidos_em_espera/`, fora do índice, sem apagar. Pacote P5.

### 33. Tamanho da trilha e do trace: limites, quando gravar o trace e por quanto tempo guardar
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** A especificação (seção 3.1) manda declarar no cabeçalho de cada corrida os limites da trilha: o tamanho máximo de texto gravado na própria linha (acima disso o texto vai para um arquivo ao lado, citado pelo hash), o número máximo de nós por diagnóstico e por cura, e se o trace do Playwright (a gravação do DOM, da rede e do localizador de cada passo, que o Trace Viewer abre) é gravado sempre ou só quando um passo falha. O tamanho de um trace não tem número oficial (levantamento §6.14.7); as trilhas remontadas das corridas de 36 casos estão em `resultados_alvo/pre_fase4/trilhas/`.
- **Por que importa:** São 218 GB livres no NVMe e nenhum servidor: trace sempre ligado pesa e deixa a corrida mais lenta; trace nunca gravado tira a evidência do nó que falhou.
- **Opções:**
  - (a) Trace só na falha (retain-on-failure), 64 KB por texto na linha, até 40 nós por diagnóstico e 20 por cura, retenção de seis meses das corridas medidas, tudo medido na corrida 17 e gravado no fim de cada corrida.
  - (b) Trace sempre ligado nas corridas de cura e de cenários (evidência completa; custo a medir).
  - (c) Sem trace; só a árvore podada como evidência.
- **Recomendação:** (a): é o que a especificação e o mapa da onda 1 (linha 26) sustentam; os limites são revistos com a medida da corrida 17.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): trace só na falha (retain-on-failure), 64 KB por texto na linha (acima disso, arquivo ao lado citado pelo hash), até 40 nós por diagnóstico e 20 por cura, retenção de seis meses das corridas medidas; limites declarados no cabeçalho de cada corrida, medidos na corrida 17 e gravados no fim de cada corrida. Pacotes P1 e P3.

### 34. O prompt do diagnóstico na Fase 4: congelado byte a byte ou versão 2 com os itens da decisão 55
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** O prompt do diagnóstico (`estrategias.linear_com_biblioteca`) está congelado byte a byte desde a Fase 2-A, e o projeto ABNT (§3.4) só compara etapas com prompts idênticos. A decisão 55 adotou dois itens que mudam o prompt (um exemplar resolvido fixo no bloco estável, o "few-shot", e a forma dos rótulos, com o teste do espaço inicial do token) e adiou um terceiro (a ordem do prompt, que conflita com o cache de prefixo). Nenhum foi implementado. A Fase 4 pode manter o prompt congelado ou abrir uma versão 2.
- **Por que importa:** Com o prompt congelado, a Fase 4 compara direto com as Fases 2-A a 3-B e a trilha de referência vale; com a versão 2, toda calibração (limiares, k, lotes da biblioteca) teria de ser refeita e as fases anteriores viram "lado a lado", não diferença testada.
- **Opções:**
  - (a) Congelado na Fase 4 inteira; os itens da decisão 55 viram um experimento em texto nos 90 casos (uma noite a mais, cerca de 1h30), reportado, sem entrar no agente desta fase.
  - (b) Versão 2 medida antes da calibração (os 90 com e sem, cerca de 3h) e adotada se ganhar além de 3 casos.
  - (c) Congelado, e os itens da decisão 55 arquivados como descartados por conflito com a comparabilidade.
- **Recomendação:** (a): preserva a comparabilidade que a banca vai cobrar e ainda mede o que a literatura promete, com um número para a decisão na Fase 5.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): o prompt de `estrategias.linear_com_biblioteca` fica congelado byte a byte na Fase 4 inteira; os itens da decisão 55 (exemplar resolvido fixo e forma dos rótulos) viram um experimento em texto nos 90 casos, cerca de 1h30 a mais de máquina, reportado com número para a decisão na Fase 5 e sem entrar no agente desta fase. Pacotes P0 e P3.

### 35. O que a cura cobre nas quebras de contrato: só o diagnóstico ou também a conferência do roteiro
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** O projeto ABNT (§2.1 e §3.4) define Task Success como "fluxo restaurado e roteiro concluído sem erro" e o MTTR como o tempo da detecção até a correção validada na reexecução. Na quebra de localizador isso é direto: o agente acha outro localizador e o roteiro passa. Na quebra de contrato (campo renomeado, tipo trocado, erro 500) o agente não corrige a API (sem patch no código-alvo, escopo decidido): ele diagnostica. Falta dizer o que conta como "correção" nesses cenários.
- **Por que importa:** Define metade dos cenários da Fase 5 e o que o MTTR mede neles; sem a definição, o Task Success dos cenários de contrato seria sempre zero ou sempre ambíguo.
- **Opções:**
  - (a) Só o localizador tem cura; nas quebras de contrato o resultado é o diagnóstico conferido em código (quatro linhas válidas, causa dentro das 23, campo existente no caso), o MTTR mede da detecção até esse diagnóstico e o Task Success nesses cenários é diagnóstico com a causa e o campo certos, declarado assim no texto da Fase 5.
  - (b) O agente também adapta a conferência do roteiro (aceitar `preco_v2` como `preco`, aceitar número em texto) e a reexecução valida: cura de contrato do lado do teste, apresentada como sugestão.
  - (c) As duas medidas lado a lado.
- **Recomendação:** (a): é o escopo decidido (diagnóstico e cura de localizador) e mantém o MTTR comparável entre cenários; a adaptação da conferência (b) esconderia a quebra de contrato que o agente existe para apontar.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): só o localizador tem cura; nas quebras de contrato o resultado é o diagnóstico conferido em código (quatro linhas válidas, causa dentro das 23, campo existente no caso), o MTTR mede da detecção até esse diagnóstico e o Task Success nesses cenários é diagnóstico com a causa e o campo certos, declarado assim no texto da Fase 5. Pacotes P4 e P6.

### 36. Os cerca de dez cenários da Fase 5 e a linha de base manual
- **Estado:** fechada em 26/10/2026
- **Quem decide:** Eric
- **Aberta em:** 26/10/2026
- **O que é:** O protocolo (ABNT §3.4) pede cerca de dez cenários com cinco repetições, nas duas cobaias, cobrindo os modos injetados e a quebra de localizador, com o banco restaurado entre execuções, e a linha de base manual: os mesmos cenários resolvidos por integrantes do grupo, cronometrados da apresentação da falha à correção do teste. Nada disso existe ainda (nem a lista de cenários, nem a planilha, nem o script de restauração do banco). A Fase 4 deixa tudo pronto (plano, seção 3.9); a escolha dos cenários e da linha de base é do Eric e do grupo.
- **Por que importa:** É o que a Fase 5 mede; os cenários precisam existir antes do pacote P6 para o ensaio (corrida 21) rodar, e a sessão cronometrada precisa de agenda com os integrantes.
- **Opções:**
  - (a) 10 cenários: 6 de contrato em `produtos_api.php` (um por modo: `error_500`, `latency`, `type_drift` em `preco`, `field_missing` em `preco`, `field_renamed` em `preco`, `malformed_json`) e 4 de localizador no front legado (busca, login do administrador, lista de produtos do administrador, reserva do cliente); linha de base por três integrantes, cada um nos dez cenários, numa sessão agendada com o protocolo escrito.
  - (b) 12 cenários (um por classe de defeito em cada cobaia), usando os modos novos da ficha 28.
  - (c) Decidir depois do ensaio da corrida 21.
- **Recomendação:** (a) como mínimo, trocando cenários de contrato pelos modos novos da ficha 28 que cobrirem mais classes; três integrantes dão três tempos por cenário para a linha de base.
- **Decisão:** (a), pelo Eric em 26/10/2026 (decisão 79): 10 cenários (6 de contrato em `produtos_api.php`, um por modo, e 4 de localizador no front legado: busca, login do administrador, lista de produtos do administrador, reserva do cliente), trocando cenários de contrato pelos modos novos da ficha 28 que cobrirem mais classes; linha de base manual por três integrantes, cada um nos dez cenários, numa sessão agendada com o protocolo escrito. Pacote P6; ensaio na corrida 21.

<!-- ! Alteração de IA - Revisar: bloco novo (01/11/2026) com a ficha 37, aberta pela leitura da corrida 18 (roadmap §2.10).
     ! Motivo: a regra R2 do plano aprovado não foi cumprida e o plano manda rever o molde do sintoma e a poda antes da próxima noite com modelo; a forma da revisão e a repetição da corrida são decisão do Eric, e ele decide pelo painel, que lê esta ficha. Números dos blocos `tb_f4_tela_*` de `resultados_alvo/fase4/tela.json`. -->
## Aberta pela corrida 18 (01/11/2026)

### 37. O caso ao vivo nas falhas de lista: o que levar ao modelo antes de repetir a corrida 18
- **Estado:** fechada em 01/11/2026
- **Quem decide:** Eric
- **Aberta em:** 01/11/2026
- **O que é:** Na corrida 18 (roadmap §2.10) o agente deu o mesmo rótulo ao caso lido da tela e ao caso escrito em só 16 dos 37 casos que reproduzem: acerto de 43,2% na tela contra 83,8% no fixture, b + c = 17 contra o limite 3 da regra R2 (bloco `tb_f4_tela_resumo` de `resultados_alvo/fase4/tela.json`). O mecanismo está no bloco `tb_f4_tela_corpo`: em 22 casos a poda do corpo (`poda.py`, regra `diff_contra_contrato`) não achou diferença de campo contra o contrato do OpenAPI e o CORPO do caso ao vivo levou ao modelo o primeiro produto da lista, normal (`{"id": 1, "nome": "Picanha ao Alho", ...}`); 11 desses viraram `colecao_no_lugar_de_objeto`. Nas falhas de lista (contagem, duplicado, codificação, escala, latência, chave de junção) a diferença não é de campo: é um item a menos ou a mais, um nome com acento estragado, um preço em centavos, uma chamada de 28 segundos. O harness já mede isso na regra R1 (`executar_fase4.py`, modo `reproducao`: "corpo diferente da referência em modo normal", "esperava 14 elementos; viu 13", tempo do cenário), mas `caso_ao_vivo.sintoma_por_molde` e a poda do corpo só olham o contrato e a conferência do roteiro, e em 5 casos o sintoma saiu "Nenhuma diferença medida contra a referência" (`run-2`, `run-9`, `run-19`, `tra-17`, `tra-20`). O caso escrito diz isso em uma linha ("13 itens retornados; falta o id 13"; "sem resposta apos 30s").
- **Por que importa:** O plano aprovado (regra R2) manda rever o molde do sintoma e a poda antes da próxima noite com modelo. Sem a revisão, a Fase 4 mede um agente que lê a tela pior do que lê texto por um defeito do caso de entrada, não do modelo, e o P4 (cura de seletor) e a noite C (biblioteca em produção) herdam o defeito. Repetir a corrida 18 custa 01h24 de máquina.
- **Opções:**
  - (a) Caso ao vivo com o diff contra a referência em modo normal: quando a poda não acha diferença de campo contra o contrato, o CORPO passa a dizer a forma e a contagem da lista contra a referência ("lista com 13 itens; a referência tem 14; falta o id 13", "15 itens; o id 5 aparece duas vezes"), o diff de valores item a item contra o corpo da referência (nome com acento estragado, preço 8990 em vez de 89.9, tipo com id trocado) e o tempo da chamada contra o da referência ("a chamada levou 28,0 s; na referência, 0,02 s"); o sintoma por molde recebe as mesmas frases e, sem diferença medida, continua dizendo que não mediu. Reaproveita a referência de cada cenário que `executar_fase4.py` já guarda. Depois, repetir a corrida 18 em pasta nova (`-Saida fase4_tela_v2`), sem apagar a primeira, e reler a regra R2.
  - (b) Só avisar a forma: acrescentar ao caso ao vivo a linha "FORMA DA RESPOSTA: lista com N itens (a rota devolve uma lista)" e manter o resto; repetir a corrida 18.
  - (c) Aceitar o resultado como limitação declarada e seguir para o P4 sem repetir a corrida 18.
- **Recomendação:** (a): é o que o caso escrito já faz e o que o harness já mede; (b) tira o rótulo de coleção mas deixa o modelo sem o sinal das falhas de lista e de latência; (c) deixaria a Fase 4 medindo o harness, não o agente. Com (a), os limiares do selo ficam os da corrida 16 (o prompt da tela continua maior que o da calibração, e isso fica registrado na leitura).
- **Decisão:** (a), pelo Eric em 01/11/2026, no quadro da sessão. Feito na mesma tarde: `caso_ao_vivo.diff_referencia` compara o corpo com o da referência em modo normal (itens a menos e a mais pelo `id`, repetidos, valores item a item, tempo da chamada contra o orçamento da regra R1); `frases_da_referencia` entra no SINTOMA (sem repetir campo que o diff do contrato já descreveu); `corpo_do_caso` troca o CORPO quando não há diferença de campo contra o contrato (forma, contagem, o que falta, sobra ou se repete, campos diferentes e até dois itens de exemplo; sem diferença, "lista com N itens, igual à referência em modo normal; primeiro item: ..."); `linhas_diff_da_referencia` grava um sinal por diferença no evento de poda do corpo (regra `diff_contra_referencia`), que a justificativa do nó de decisão lê; `executar_fase4.Tela.rodar_caso` passa o corpo e o tempo da referência; `avaliar_fase4.py --tela` aceita `--nome` (a repetição grava `tela_v2.{json,md}` sem regravar a leitura da corrida original). Teste novo em `testar_fase4.py` (37 testes ok) e fumaça sem modelo nos 9 primeiros casos (modo `reproducao`, 41 s): `tra-4` passou a dizer "lista com 13 itens (referência em modo normal: 14); falta o id 14 ("Abacaxi na Brasa")", `run-2` "A chamada levou 28,0 s; na referência em modo normal, 54 ms", `lex-4` "nome diferente em 3 itens" com o item de acento estragado como exemplo, `tra-1` "preco diferente em 14 itens" com o preço 8990.0; os casos com diferença de campo (`sin-5`, `semt-1`) ficaram como estavam. A repetição da corrida 18 (`rodar_fase4.ps1 -Modo tela -Saida fase4_tela_v2 -Nome tela_v2`, cerca de 01h24) espera o sim do Eric; a corrida original fica em `resultados_alvo/fase4_tela/`.

<!-- ! Alteração de IA - Revisar: ficha 38 (01/11/2026, fim da tarde), aberta pela leitura da repetição da corrida 18 (corrida 18b, roadmap §2.10).
     ! Motivo: a regra R2 continua fora do limite de 3 depois da revisão do caso ao vivo, mas por outro motivo; aceitar a corrida, revisar o molde de novo ou rever o limite é decisão do Eric, e ele decide pelo painel. Números dos blocos `tb_f4_tela_*` de `resultados_alvo/fase4/tela_v2.json`. -->
### 38. Regra R2 depois da repetição: aceitar a corrida 18b ou revisar o molde de novo
- **Estado:** fechada em 01/11/2026
- **Quem decide:** Eric
- **Aberta em:** 01/11/2026
- **O que é:** Na repetição da corrida 18 com o caso ao vivo revisado (corrida 18b, roadmap §2.10) o agente dá o mesmo rótulo na tela e no fixture em 26 dos 37 casos (70,3%; eram 16) e acerta 26 na tela (eram 16; o fixture acerta 31); só a tela acerta em 2 e só o fixture em 7 (b + c = 9; p = 0,180; blocos `tb_f4_tela_resumo` e `tb_f4_tela_casos` de `resultados_alvo/fase4/tela_v2.json`). O limite da regra R2 é 3, então ela continua fora do limite, mas o defeito do caso de entrada acabou: nos 22 casos sem diferença de campo contra o contrato, 16 dão o mesmo rótulo (eram 5) e `colecao_no_lugar_de_objeto` cai de 12 para 2 na tela (bloco `tb_f4_tela_corpo`). Os 11 erros que sobram na tela são confusões entre rótulos vizinhos: `tipo_divergente` no lugar de estrutura aninhada (`sin-11`, `sin-21`), de valor fora do domínio (`semt-9`, `semt-20`) e de chave de junção (`tra-17`, `tra-20`); `campo_ausente` para nulo (`semt-17`); `formato_de_data_divergente` para codificação (`lex-8`, `lex-18`); `campo_renomeado` para valor fora do domínio (`semt-21`); `colecao_no_lugar_de_objeto` na latência do detalhe (`run-19`). Em `semt-9` e `tra-17` o fixture erra igual.
- **Por que importa:** O plano aprovado manda rever o molde do sintoma e a poda enquanto a regra R2 estiver fora do limite, antes da noite C. Mas o molde não pode citar a causa (ficha 34, prompt congelado) e as confusões que sobram são de leitura da taxonomia pelo modelo (objeto aninhado lido como tipo errado, nulo lido como campo ausente, acento estragado lido como formato de data), que também aparecem no fixture. Outra repetição custa cerca de 01h30 de máquina, e o P4 e a noite C esperam a decisão.
- **Opções:**
  - (a) Aceitar a corrida 18b como a corrida 18 válida da Fase 4: registrar a regra R2 como não cumprida no limite de 3 (b + c = 9, p = 0,180), com o saldo de +10 acertos na tela contra a corrida original, e seguir para o P4; as confusões restantes ficam como limitação declarada e insumo do P5 (a biblioteca em produção pode ganhar verbetes que separem estrutura aninhada de tipo e nulo de ausente).
  - (b) Terceira revisão do molde, só na forma de descrever, sem citar causa: objeto aninhado ("veio um objeto com as chaves valor e moeda no lugar do número"), nulo ("veio nulo; o campo existe"), valor fora do domínio ("preço negativo", "nome vazio") e chave de junção ("o tipo do item 1 é o do item 3"); repetir a corrida (18c, cerca de 01h30) e reler a regra R2.
  - (c) Rever o limite da regra R2: a variação entre corridas iguais com modelo (3 casos na Fase 3-B) mais os casos em que o fixture também erra.
- **Recomendação:** (a). A regra R2 existe para pegar defeito do caso de entrada; esse defeito foi corrigido e medido. O que sobra é o modelo lendo a taxonomia, e descrever melhor sem citar a causa (b) começa a escrever a resposta no sintoma; (c) muda a regra depois de ver o resultado.
- **Decisão:** (a), pelo Eric em 01/11/2026, no quadro da sessão (decisão 82): a corrida 18b vale como a corrida 18 da Fase 4; a regra R2 fica registrada como não cumprida no limite de 3 (b + c = 9, p = 0,180), com o saldo de +10 acertos na tela contra a corrida original, como limitação declarada da fase; as confusões restantes entre rótulos vizinhos (estrutura aninhada e tipo, nulo e ausente, codificação e formato de data, chave de junção e tipo) são insumo do P5 (biblioteca em produção). Próximo pacote: P4 (cura de seletor e a variante de quebra no front PHP, ficha 29 c). O limite de 3 da regra R2 não muda.

<!-- ! Alteração de IA - Revisar: bloco novo (05/11/2026) com a ficha 39, aberta pela leitura da corrida 22 (roadmap §2.15). Números de `resultados_alvo/fase4/trilha.json`, escritos por script.
     ! Motivo: a divergência que o relatório mostra como carimbo de conflito quase não separou erro de acerto com as intervenções em todos os casos, e mudar o que ela conta muda a especificação (seções 4.2 e 11): é decisão do Eric, e depende da sessão de revisão. -->
## Aberta pela corrida 22 (05/11/2026)

### 39. O carimbo de conflito do relatório: o que ele deve contar depois da corrida 22
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** O relatório de cada caso mostra o carimbo **CONFLITO** quando a divergência do nó de diagnóstico está ligada: uma conferência em código não conferiu, ou uma intervenção mudou o rótulo. Na corrida 22, com as quatro intervenções em todos os 36 casos, ele acendeu em 24: pegou 4 dos 5 erros e acusou 20 dos 31 acertos (TPR x TNR de 0,284, contra 0,250 do acaso). Ele acende tanto porque a documentação pesa na resposta, o que é o esperado: sem documentação nenhuma, o rótulo mudou em 16 de 36 casos. Contado como o agente roda fora da avaliação, com intervenção só quando a probabilidade está baixa ou a FONTE diverge, o carimbo daria 0,542; o selo baixo sozinho, sem nenhuma inferência a mais, dá 0,523. Leitura no roadmap, §2.15.
- **Por que importa:** O carimbo é a primeira coisa que o desenvolvedor lê no relatório (especificação, seção 11). Se ele aparece na maioria dos casos certos, ensina a ignorá-lo. Mas a medida é fraca: são só 5 erros, com o TPR entre 37,6 a 96,4%, e a conta por gatilho é feita sobre uma corrida que não rodou desse jeito.
- **Opções:**
  - (a) Manter a regra como está: fora da avaliação, as intervenções só rodam por gatilho, e o carimbo acende em 6 de 36, com 3 erros e 3 alarmes falsos (TPR x TNR de 0,542). A especificação e o molde não mudam, e o TCC reporta as duas contas. Continua contando como conflito o caso em que só a inferência sem documentação mudou a resposta.
  - (b) Mudar a regra da divergência: o carimbo passa a contar só a conferência em código e a remoção ou a troca do verbete; a inferência sem documentação vira informação na seção da FONTE. Nesta corrida, remoção ou troca dá 0,465, com 13 alarmes falsos. Muda a especificação (seção 4.2) e o molde do relatório.
  - (c) Deixar a divergência como registro na trilha e tirar o carimbo do topo do relatório: a primeira linha passa a avisar pelo selo baixo, e o conflito fica na seção da FONTE. Custa zero inferência. Muda a especificação (seção 11).
- **Depois da sessão (05/11/2026):** a sessão não mediu o carimbo com um leitor humano (decisões 85 e 86). Pelo gabarito, na amostra ele acendeu em 4 dos 5 errados e em 3 dos 6 certos. A opção (b) manteria os 4 errados e deixaria 1 dos 3 alarmes falsos. Na única resposta humana, o Eric aceitou um diagnóstico certo com o carimbo aceso.
- **Conta por gatilho (05/11/2026):** com as intervenções em todos os casos, a regra atual acende em 24 de 36, com 4 erros e 20 alarmes falsos (TPR x TNR de 0,284), e a opção (b), em 18 de 36, com 4 erros e 14 alarmes falsos (TPR x TNR de 0,439). Por gatilho, que é como o agente roda fora da avaliação, a regra atual acende em 6 de 36, com 3 erros e 3 alarmes falsos (TPR x TNR de 0,542); a opção (b), em 5 de 36, com 3 erros e 2 alarmes falsos (TPR x TNR de 0,561); e o selo baixo da opção (c), em 7 de 36, com 3 erros e 4 alarmes falsos (TPR x TNR de 0,523). Bloco `tb_f4_trilha_sinais` de `trilha.md`.
- **Recomendação:** (a). Por gatilho, o carimbo já acende pouco, e a opção (b) só tiraria mais 1 alarme falso, ao custo de mudar a especificação e o molde. Com 5 erros, nenhuma conta separa as opções. Esta recomendação substitui a anterior, de ir para (b), feita antes desta conta. Nada disso impede o P8.
- **Decisão:** (a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 88): a regra fica como está, a especificação e o molde não mudam, e o TCC reporta as duas contas, dizendo que a contagem por gatilho sai de uma corrida que não rodou assim.

<!-- ! Alteração de IA - Revisar: bloco novo (05/11/2026) com as fichas 40 e 41, abertas pelo fechamento da sessão de revisão da corrida 22. Números de `resultados_alvo/fase4/leitura_revisao_trilha.json`, escritos por script.
     ! Motivo: a medida com revisor humano não ficou feita (decisões 85 e 86) e a pré-análise achou dois defeitos da poda; fazer a medida com um colega e mexer na poda antes da Fase 5 são decisões do Eric. -->
## Abertas pelo fechamento da sessão de revisão (05/11/2026)

<!-- ! Alteração de IA - Revisar: ficha 40 reaberta em 05/11/2026 (decisão 95): título, Estado, O que é, Por que importa, Opções, Recomendação e Decisão. O texto da decisão anterior é: "(a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 87): a medida com revisor humano fica como limitação declarada, sem nova sessão".
     ! Motivo: o Eric pediu para deixar em aberto, porque usou a pré-análise por agora e a revisão será feita depois de as respostas serem normalizadas; a ficha fechada diria que não haveria nova sessão. -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, tarde) a Decisão da ficha 40 foi reescrita: quem leu quase todos os relatórios foi um analista, não o Eric (decisão 114). O texto anterior, escrito pelo Claude na manhã do mesmo dia, é: "(b), pelo Eric em 08/11/2026, no quadro da sessão principal (decisão 113): ele mesmo faz a sessão, com os relatórios v3 e as árvores de decisão da corrida 24 inteira (36 relatórios, a amostra que ele escolheu entre 12, 22 e 36), na página da sessão com cronômetro (`ferramentas/sessao_revisao.py --perfil v3`, a mesma página de 05/11 com outros textos), com o nome do caso, a classe e o nível escondidos. Feita em 09 e 10/11/2026: os 36 respondidos na página, passados à planilha `resultados_alvo/fase4/revisao_v3.md` por `sessao_revisao.py --gravar --perfil v3` e lidos por `avaliar_fase4.py --revisao_v3` (`leitura_revisao_v3.{json,md}`; aba "Revisão humana" do painel). Limitação declarada na leitura: um revisor só, o autor do trabalho, que conhece o agente e a biblioteca e conferiu os 36 casos em 06/11/2026; a medida com um revisor de fora fica para o encontro da linha de base manual, se o grupo quiser."
     ! Motivo: o Claude tinha registrado a sessão como feita pelo Eric sem perguntar; o Eric declarou no quadro que passou os relatórios a um analista e colou as respostas dele, e a ficha precisa dizer o que foi medido, o que não foi e o que falta declarar. -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, Pós-Fase 4, pacote Q5) ficha 40 fechada pela opção (b): Estado e Decisão.
     ! Motivo: o Eric escolheu, no quadro da sessão principal em 08/11/2026, fazer ele mesmo a sessão com revisor humano, com os relatórios v3 e as árvores da corrida 24 inteira, e a fez em 09 e 10/11/2026 na página da sessão; a ficha registra a decisão, onde está a leitura e a limitação declarada. -->
### 40. A medida com revisor humano: em aberto até as respostas serem normalizadas na Pós-Fase 4
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** A especificação da trilha (seção 12 c) pede, com um revisor humano, a localização do erro, o tempo até a decisão e a adesão apropriada. Na sessão de 05/11, só 1 dos 11 relatórios teve resposta sua, dada antes de ler a pré-análise; os outros 10 são o parecer do Claude, que você aprovou (decisões 85 e 86). O parecer acertou 11 de 11 decisões e 11 de 11 causas. Isso mede um leitor que sabia quantos erros a amostra tem e consultou a biblioteca, não o que o relatório vale para quem lê. A ficha fechou em 05/11 pela opção de declarar como limitação (decisão 87), e você a reabriu no mesmo dia (decisão 95): usou a pré-análise por agora, a revisão será feita, e primeiro as respostas são normalizadas e melhoradas na Pós-Fase 4.
- **Por que importa:** É a única parte do P7 que responde se o relatório ajuda uma pessoa a decidir. Medir agora mediria um formato de resposta que vai mudar. Você já não serve como revisor às cegas dos relatórios 2 a 11 da sessão de 05/11, porque leu o parecer.
- **Opções:**
  - (a) Um colega do grupo faz a sessão às cegas, com os relatórios já no formato da Pós-Fase 4, na mesma página, no encontro da linha de base manual: cerca de 1 hora dele. A página precisa de uma coleção de respostas por revisor e do compartilhamento. Ele recebe só o link da página: a planilha, os arquivos da trilha, a pré-análise e a aba do painel trazem o resultado.
  - (b) Você faz a sessão, com relatórios de casos que ainda não leu e no formato novo, por exemplo uma amostra dos 36 inéditos da corrida 24. É mais simples de marcar, mas você conhece o agente e a biblioteca, e isso entra na leitura.
- **Recomendação:** (a), quando a Pós-Fase 4 fechar o formato. Um leitor que não construiu o agente é o que a medida pede, e o encontro da linha de base manual já vai acontecer.
- **Decisão:** em 08/11/2026 o Eric escolheu a opção (b), fazer ele mesmo a sessão, com os relatórios v3 e as árvores de decisão da corrida 24 inteira, na página com cronômetro (decisão 113). Em 10/11/2026 ele declarou que passou os relatórios a um analista e colou na página o que ele respondeu (decisão 114, que revê a 113), e que as 36 respostas são do analista, um analista de QA da empresa que não participou do projeto nem conhecia o agente (decisão 117, que fecha a ficha 62). Ficou medido, com um leitor que não é o autor do trabalho: a adesão apropriada (30 de 36), a localização do erro (10 de 11 nos diagnósticos errados) e a utilidade (`resultados_alvo/fase4/leitura_revisao_v3.{json,md}`; aba "Revisão humana" do painel). Não ficou medido: o tempo até a decisão, porque a página mediu a troca entre os dois. Ficam sem declaração o que o analista recebeu para ler e se usou alguma ferramenta para ler ou redigir, e a medida fica com um leitor só.

### 41. Dois defeitos da poda: corrigir antes da Fase 5 ou deixar como estão
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** A pré-análise achou dois defeitos, conferidos no código e no gabarito. Primeiro: `poda.diff_contrato` só olha o primeiro item de uma lista, então em `sin-5`, onde o segundo item não tem `resumo`, a poda disse "sem diferença" e o agente errou a causa. Segundo: ela chama um número em campo booleano de tipo diferente, enquanto a biblioteca separa `destaque 1` (`tipo_divergente`) de `destaque 2` (`valor_fora_do_dominio`); em `semt-9`, o sinal da poda aponta para o rótulo errado, com selo alto e sem nenhum alarme.
- **O tamanho da mudança:** uma contagem sem modelo, em 05/11/2026, mostra que a poda mudaria em 5 dos 72 casos do banco: 4 pelo primeiro item da lista e 1 pelo booleano. Na corrida 22, 2 dos 5 erros estão nesses casos (`semt-9`, `sin-5`).
- **Por que importa:** O relatório não ajuda a ver esses dois erros. Mas a poda entra no prompt dos casos na tela: corrigir agora faz as corridas seguintes deixarem de ser comparáveis às da Fase 4, embora as já feitas não mudem.
- **Opções:**
  - (a) Corrigir antes da Fase 5, com teste: a poda passa a olhar todos os itens da lista e a seguir a regra da biblioteca para booleano. A Fase 5 registra a mudança, e uma corrida curta só nos casos afetados mede o efeito.
  - (b) Não mexer e declarar como limitação: preserva a comparação com a Fase 4, e os dois defeitos seguem presentes na Fase 5.
- **Recomendação:** (a). São defeitos de código com conserto pequeno e que afetam poucos casos, então o custo em comparabilidade é baixo e fica medido.
- **Decisão:** (a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 89): os dois defeitos foram consertados, com teste, em `poda.diff_contrato`.
- **Correção (05/11/2026):** esta ficha dizia que o conserto mudava o que o modelo recebe, e isso estava errado para os casos de texto. Nos casos de texto, o prompt leva o corpo inteiro e o resultado da poda não chega ao modelo: ela só alimenta a trilha, a tabela do contrato e a justificativa do relatório. Por isso os erros de `sin-5` e `semt-9` na corrida 22 não vieram dos defeitos da poda. Só nos casos na tela o trecho da poda vai ao prompt, e ali nenhum corpo guardado muda. A corrida curta prevista na opção (a) não é necessária. Comparada com a versão anterior, sem modelo, a poda muda em 5 dos 65 casos de texto com contrato (`sin-5`, `semt-9`, `semt-14`, `sin-20`, `semt-17`) e em nenhum dos 209 corpos guardados nas 7 corridas na tela, 158 deles listas com mais de um item, inclusive os cenários da Fase 5 (`resultados_alvo/fase4/poda_antes_e_depois.json`).

<!-- ! Alteração de IA - Revisar: bloco novo (05/11/2026, pacote P8) com as fichas 42 a 45, abertas no fechamento da Fase 4.
     ! Motivo: ao conferir o plano aprovado contra o que rodou, quatro pontos ficaram sem entrega e sem decisão: a regra do tamanho do prompt, o experimento da ficha 34, os 36 inéditos da ficha 27 e o trace, o "Cérebro ao vivo" e o explorador. A decisão é do Eric, e a regra das pendências manda abrir ficha; nenhuma impede a Fase 5. Números de `tela_v2.json`, dos registros das corridas 18b e 21b e de `biblioteca_producao/fechamento.json`, lidos por script. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026, pacote P8) 6 trecho(s) corrigido(s) por script no fechamento da Fase 4, depois da revisão deste documento por um revisor; a lista com o trecho antigo, o novo e o motivo de cada um está em `Documentacao/memorial/5-metodo-e-ferramental/dados/revisao-fase-4-2026-11-05.json`.
     ! Motivo: o plano aprovado (P8) prevê um revisor por documento de texto; as correções entram declaradas, para o texto continuar rastreável. -->
<!-- ! Alteração de IA - Revisar: (05/11/2026) fichas 42 a 45 fechadas com as respostas do Eric no quadro da sessão (decisões 90 a 93); o resto de cada ficha ficou como foi aberta. Os números da ficha 42 vêm de `resultados_alvo/fase4/prompt_tela_blocos.json`, lidos por script.
     ! Motivo: o Eric respondeu uma a uma, e fechar é trocar o Estado e preencher a Decisão; a ficha 42 ganhou a medida porque a opção (b) falava só da poda da árvore, e a árvore sozinha não cabe no limite. -->
## Abertas pelo fechamento da Fase 4 (05/11/2026)

### 42. O prompt na tela passou do limite do plano: declarar como limitação ou apertar a poda antes da Fase 5
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** O plano aprovado (seção 3.3) fixou antes de rodar que o prompt montado da tela não pode passar o maior prompt da calibração em mais de 10%, e que, se passar, a poda aperta antes da próxima corrida. O limite dá 1409 tokens. Na corrida 18b os 37 prompts passaram do limite, o maior com 2034 tokens, e nos dez cenários da corrida 21b 9 de 10 passam do limite. A poda não apertou, e nenhuma decisão tratou disso: a decisão 82 fala só da regra R2.
- **Por que importa:** O MTTR da Fase 5 (tempo da detecção da falha até a correção validada na reexecução) é quase todo o tempo do diagnóstico, e 83,1% desse tempo (mediana da corrida 21b) é o modelo lendo o prompt. Prompt maior é MTTR maior. Além disso, os limiares do selo de confiança foram calibrados com prompts de até 1281 tokens.
- **Opções:**
  - (a) Declarar como limitação e ir para a Fase 5 com o prompt como está.
  - (b) Apertar a poda da árvore antes da Fase 5 e repetir as corridas 18 e 21, cerca de 1h47 de máquina. Isso muda o caso ao vivo pela terceira vez.
  - (c) Mudar o limite da regra, com o motivo escrito.
- **Recomendação:** (a). Os dez cenários acertaram com esse tamanho de prompt, e apertar a poda agora abriria outra revisão do caso ao vivo logo antes da Fase 5. O custo é um MTTR maior, que fica declarado junto com a regra descumprida.
- **Decisão:** (b), pelo Eric em 05/11/2026, no quadro da sessão (decisão 90); a recomendação era (a). O caso ao vivo encurta antes da Fase 5, sem tocar no prompt fixo, e as corridas 18 e 21 são repetidas em pasta nova (18c e 21c, roadmap §2). A medida sem modelo nos prompts guardados (`medir_prompt_tela.py`, `resultados_alvo/fase4/prompt_tela_blocos.json`) mostra que só a árvore não basta: reduzida ao título e ao que difere da referência em modo normal, ela ainda deixa 12 de 37 prompts da corrida 18b e 5 de 10 da 21b acima de 1409 tokens, e sem nenhuma árvore ficam 4 e 1. Tirando também a linha OBSERVAÇÃO ADICIONAL e as listas `faltam` e `sobram` do SINTOMA, sobram 1 e 3, por causa de linhas repetidas e de linhas que a referência podada não tem, que o corte em código trata. Por isso o corte alcança esses dois blocos do caso ao vivo, e isso revê a decisão 82 só no ponto em que ela dizia que o molde do sintoma não passaria por terceira revisão: o molde perde texto e não ganha descrição.

### 43. O experimento da ficha 34 não rodou: rodar antes da Fase 5 ou registrar como não feito
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** A ficha 34, opção (a), manteve o prompt congelado e mandou medir em texto, nos 90 casos, os itens da decisão 55 (exemplar resolvido fixo e forma dos rótulos), cerca de 1h30 de máquina, com número para decidir na Fase 5. O experimento não entrou na tabela de corridas do plano (seção 6), o código não foi escrito e nenhuma corrida o mediu.
- **Por que importa:** A decisão 79 diz que ele seria reportado, e sem ele o TCC não tem número para esses dois itens. O agente não muda em nenhuma das duas opções, porque o prompt continua congelado.
- **Opções:**
  - (a) Escrever e rodar antes da Fase 5: uma sessão de código e cerca de 1h30 de máquina.
  - (b) Registrar como não feito, com o prompt congelado também na Fase 5. Os dois itens ficam como trabalho futuro no TCC.
- **Recomendação:** (b). Mudar o prompt na Fase 5 quebraria a comparação entre as etapas (projeto ABNT §3.4) e pediria nova calibração, então o número ficaria como trabalho futuro, e não como a decisão para a Fase 5 que a ficha 34 previa.
- **Decisão:** (a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 91); a recomendação era (b). O experimento é escrito e roda antes da Fase 5, em texto, nos 90 casos (corrida 23, roadmap §2), em código novo e com o prompt do agente congelado: o número vai para o TCC e não muda o agente, nem na Fase 5. A estimativa de cerca de 1h30 da ficha 34 é de uma condição; medir os dois itens separados são duas condições, cerca de 3 h de máquina.

### 44. Os 36 inéditos da ficha 27: conferir e diagnosticar, ou ficar só na reprodução
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** A ficha 27, opção (a), criou 36 casos inéditos para o conjunto de avaliação chegar a 108 casos, com conferência do Eric antes da corrida 16. Os casos existem (`banco_casos_ineditos_fase4.py`), foram conferidos por script e a corrida 17 os rodou: 25 dos 36 reproduzem na tela. Mas a conferência do Eric não está registrada, e nenhuma corrida com modelo os leu: as corridas 16, 18, 20 e 22 leram outros conjuntos, e os inéditos da regra R5 são os 36 da Fase 3-B.
- **Por que importa:** A biblioteca de produção de agora (`95af35290860`) nunca foi medida em casos inéditos: a regra R5 mediu o lote inteiro (`9f3154eee72d`) nos 36 inéditos da Fase 3-B, antes de a revisão tirar as edições marcadas como erradas, e a corrida 22 leu a produção nos 36 casos de avaliação, que a Fase 3 já tinha usado. Esses 36 são a medida que falta. Sem eles, o TCC fala em 72 casos, não em 108.
- **Opções:**
  - (a) O Eric confere os 36, e uma corrida em texto os diagnostica com a biblioteca de produção: cerca de 40 minutos de máquina, mais uma sessão curta de código, porque hoje só o modo `reproducao` aceita `--banco`.
  - (b) Ficam só na reprodução. O TCC declara os 72 casos e que a biblioteca final não foi medida em casos inéditos.
- **Recomendação:** (a). É a corrida mais barata que sobra e dá a única medida da biblioteca final em casos inéditos.
- **Decisão:** (a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 92): o Eric confere os 36 e, depois da conferência, uma corrida em texto os diagnostica com a biblioteca de produção (corrida 24, roadmap §2), cerca de 40 minutos de máquina, mais uma sessão curta de código. Com ela, o conjunto de avaliação chega aos 108 casos da ficha 27 e sai a medida da biblioteca final em casos inéditos.

### 45. O que o plano previa para a evidência e para o painel e não foi feito: trace na falha, "Cérebro ao vivo" e explorador com a trilha v2
- **Estado:** fechada em 05/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** Três entregas do plano não saíram. O trace do Playwright gravado só na falha (ficha 33 e plano, seção 3.2): as corridas guardam a árvore, o corpo e os eventos na trilha, mas nenhuma grava trace, e `navegador.py` só traz o comentário que o anuncia. A aba "Cérebro ao vivo" (plano, seções 3.2 e 3.8), com a probabilidade do rótulo, as alternativas e os verbetes regravados num HTML local a cada diagnóstico. E o explorador de casos lendo trilhas v2 (plano, seção 3.8): ele continua lendo só as trilhas da Pré-Fase 4. O Eric tinha dito que detalha a interface para o analista ao fim desta fase (roadmap §7), e é lá que as três cabem.
- **Por que importa:** Nenhuma das três muda número nenhum, e a trilha já guarda o que a árvore de decisão do caso precisa. Mas a ficha 33 decidiu pelo trace, e o TCC não pode dizer que ele existe.
- **Opções:**
  - (a) Juntar as três à interface para o analista, que o Eric especifica agora, para depois da Fase 5, registrando que não foram feitas na Fase 4.
  - (b) Fazer o trace na falha antes da Fase 5, em uma sessão, e o resto como em (a).
  - (c) Descartar as três, com o motivo registrado.
- **Recomendação:** (a). Nada disso muda a medida da Fase 5, e a interface para o analista é o lugar das três.
- **Decisão:** (a), pelo Eric em 05/11/2026, no quadro da sessão (decisão 93): o trace na falha, o "Cérebro ao vivo" e o explorador com a trilha v2 entram na interface para o analista, que o Eric especifica, para depois da Fase 5 (roadmap §7), e ficam registrados como não feitos na Fase 4. A Fase 5 roda sem trace, e o TCC não pode dizer que ele existe: as corridas guardam a árvore, o corpo e os eventos na trilha.

<!-- ! Alteração de IA - Revisar: (06/11/2026) a ficha passa a dizer que a corrida 18e já leu 25 destes casos e a pedir que a conferência olhe o caso, não o resultado.
     ! Motivo: a frase de antes dizia que nenhuma corrida lia esse texto com o modelo, e isso deixou de ser verdade; olhar o resultado antes de mudar um caso contaminaria a corrida 24. -->
<!-- ! Alteração de IA - Revisar: ficha nova em 05/11/2026: a conferência dos 36 inéditos pedida pela decisão 92, com o documento gerado por `gerar_conferencia_ineditos.py` e a pré-análise do Claude.
     ! Motivo: a corrida 24 só roda depois da conferência, e a pergunta precisa estar no painel, onde o Eric decide; os números e os ids vêm de `resultados_alvo/fase4/conferencia_ineditos.json`. -->
<!-- ! Alteração de IA - Revisar: ficha fechada em 06/11/2026 com as respostas do Eric, no quadro da sessão (decisão 100).
     ! Motivo: a resposta libera a corrida 24, e o registro dela é o que a ficha 44 pedia; as respostas ficam em `resultados_alvo/fase4/conferencia_ineditos_respostas.json`. -->
### 46. Os 36 inéditos da ficha 27: a sua conferência antes da corrida 24
- **Estado:** fechada em 06/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** A decisão 92 manda você conferir os 36 casos antes de a corrida 24 medi-los. O documento está em `resultados_alvo/fase4/conferencia_ineditos.md` (`gerar_conferencia_ineditos.py`) e na aba "Conferência dos inéditos" do painel: cada caso com a requisição, o corpo, o sintoma, o gabarito, o que a corrida 17 viu e a pré-análise. A pré-análise é de um agente do Claude que só leu o código: em 26 casos ela não tem nada a apontar, e aponta estes 10: `lex-27` (`codificacao_incorreta`); `sin-24` (`estrutura_aninhada_divergente`); `semt-26` (`nulo_inesperado`); `semt-27` (`valor_fora_do_dominio`); `tra-27` (`escala_ou_unidade_errada`); `run-26` (`dado_desatualizado`); `run-27` (`registro_duplicado`); `efe-24` (`localizador_quebrado`); `efe-26` (`estado_da_tela_divergente`); `efe-27` (`estado_da_tela_divergente`). Quase todos são casos em que outra causa da lista também caberia; o `run-26` é diferente: a CobaiaAPI não tem cache e grava antes de responder, então ela nunca produz esse corpo (é um cenário descrito, sem modo); e o `semt-26` tem o gabarito `nulo_inesperado` com um contrato que aceita nulo em `resumo`.
- **Por que importa:** Um caso errado mede o modelo contra algo que o sistema não produz, ou contra uma resposta com mais de uma leitura honesta. A corrida 24 é a única medida da biblioteca final em casos inéditos, e o número vai para o TCC. Nenhuma pessoa conferiu esses casos até agora: a ficha 27 previa isso antes da corrida 16, e a conferência não foi registrada (ficha 44). Mudar o texto de um caso não mexe nas corridas 17, 18c, 18d, 21c, 21d e 23, porque nenhuma delas lê esse texto com o modelo. A corrida 18e leu, no caso escrito, os 25 que reproduzem na tela: o caso que mudar roda de novo. Os resultados caso a caso da 18e estão na aba da tela do painel; para a conferência, leia o caso, não o resultado, porque mudar um caso por ter visto que o agente errou nele contaminaria a corrida 24.
- **Opções:**
  - (a) Você lê os 10 apontados com atenção e passa os olhos nos outros 26. Basta dizer "ok como está" ou o id dos que mudam, e o que muda; o que for trocado eu refaço e confiro de novo por script. Pela pré-análise, os pontos que mais pedem a sua palavra são o `run-26` e o `semt-26`.
  - (b) Você lê os 36 com a mesma atenção, como fez com a planilha da curadoria (ficha 17).
  - (c) A pré-análise vale como a conferência: a corrida 24 roda como está, e o TCC declara que os casos foram conferidos por IA, não por uma pessoa.
- **Recomendação:** (a). A pré-análise concentra a sua leitura onde há dúvida, e continua sendo uma pessoa dizendo que os casos estão certos, que é o que a decisão 92 pede. A corrida 24 espera por esta ficha; as corridas 18c, 18d, 18e, 21c, 21d e 23 não dependiam dela e já rodaram.
- **Decisão:** (a), pelo Eric em 06/11/2026, no quadro da sessão (decisão 100): "Ler os 10 apontados", com "Fica como está" em cada um dos 10 e "Ficam como estão" nos outros 26. Nenhum caso mudou, então nenhuma corrida se repete, e a corrida 24 fica liberada. As recomendações que ele viu foram escritas pelo Claude, que já tinha visto os resultados da corrida 18e, e ele as seguiu em todos os casos; a decisão 100 registra isso e as três tensões aceitas, em `semt-26`, `run-26` e `tra-27`.

<!-- ! Alteração de IA - Revisar: ficha nova em 05/11/2026, aberta pela leitura da corrida 18c: a busca na tela recupera o verbete certo menos vezes que no caso escrito.
     ! Motivo: é a única regra da fase ainda não cumprida, e a causa apareceu nesta leitura; a pergunta precisa estar no painel, onde o Eric decide. Os números vêm de `resultados_alvo/fase4/tela_v3.json`, bloco `verbete_certo`. -->
### 47. A busca na tela acha o verbete certo menos vezes: mexer antes da Fase 5 ou deixar como limitação
- **Estado:** fechada em 06/11/2026
- **Quem decide:** Eric
- **Aberta em:** 05/11/2026
- **O que é:** Na corrida 18c, com o prompt dentro do limite, a regra R2 (a que compara a tela com o caso escrito) ainda ficou fora: em 7 casos só um lado acerta, e o limite é 3. A leitura achou a causa principal. Quando o verbete da causa certa está entre os três entregues ao modelo, ele acerta 19 de 21 na tela e 26 de 27 no caso escrito; quando não está, 8 de 16 e 4 de 10. O verbete certo chega em 21 casos na tela e em 27 no caso escrito, porque o sintoma por molde não cita a causa e tem menos termos para a busca que o texto escrito à mão.
- **Por que importa:** É a única regra da fase ainda não cumprida (decisão 82). Mexer pode aproximar os dois lados, mas a busca seria ajustada olhando os mesmos 37 casos que a regra mede, e o número deixaria de ser limpo. Nos dez cenários da Fase 5, a causa saiu certa em todos, então a medida da Fase 5 não depende disso.
- **Opções:**
  - (a) Deixar como está: a regra R2 fica como limitação declarada, com esta explicação no relatório e no TCC.
  - (b) Acrescentar à busca do caso ao vivo sinais em código tirados do que ele já mede contra a referência (por exemplo, acento quebrado ou item faltando na lista), sem escrever nada a mais no prompt. A conferência sem modelo (`conferir_corte_tela.py`, cerca de 2,5 minutos) diz em quantos casos o verbete passa a chegar. Se valer, repetem as corridas 18 e 21 (cerca de 1h30) e os 25 inéditos que reproduzem na tela servem de conferência limpa (cerca de 50 minutos), mais uma sessão de código.
- **Recomendação:** (a). A explicação já é um resultado para o TCC, a Fase 5 não depende disso e o ajuste contaminaria a medida. Se você preferir tentar cumprir a regra, (b) é o caminho, desde que os inéditos façam a conferência.
- **Decisão:** (b), pelo Eric em 06/11/2026, contra a recomendação (decisão 97): "Vamos mexer na busca para tentar ajustar e seguir a regra, se não der, voltamos ao 'ponto seguro' do backup dessa parte". A conferência sem modelo deu o verbete certo em 36 dos 37 casos e em 10 dos 10 cenários. Resultado, em 06/11/2026: na corrida 18d o verbete certo chegou em 36 de 37 casos e o acerto na tela foi de 27 para 32, contra 30 no caso escrito; nos 25 inéditos (corrida 18e), 22 na tela e 18 no caso escrito; os dez cenários não mudaram (corrida 21d). O agente fica com os sinais novos.

<!-- ! Alteração de IA - Revisar: ficha nova em 06/11/2026: como ler a regra R2 se a tela passar a acertar mais que o caso escrito; precisa de resposta antes da corrida 18d.
     ! Motivo: com o verbete certo em 36 dos 37 casos na tela, contra 27 no caso escrito, é provável que a tela passe a acertar casos que o caso escrito erra, e a conta de hoje (b + c) penaliza isso. Decidir depois de ver o resultado seria mudar a regra para caber nele. -->
<!-- ! Alteração de IA - Revisar: (06/11/2026) as fichas 47 e 48 ganham o resultado das corridas 18d, 21d e 18e, lido de `tela_v4.json`, `tela_ineditos.json` e `cenarios_v4.json`.
     ! Motivo: as duas ficaram abertas à espera dessa medida, e quem lê a ficha precisa ver no que deu. -->
<!-- ! Alteração de IA - Revisar: ficha fechada em 06/11/2026 com a resposta do Eric (decisão 98).
     ! Motivo: a resposta veio antes da corrida 18d, que é o que a ficha pedia; sem fechar aqui, o painel continuaria mostrando a pergunta como aberta. -->
### 48. Regra R2: o que conta se a tela passar a acertar mais que o caso escrito
- **Estado:** fechada em 06/11/2026
- **Quem decide:** Eric
- **Aberta em:** 06/11/2026
- **O que é:** A regra R2 se chama "a tela não piora", e a conta usada desde a corrida 18 é b + c até 3: b são os casos que só a tela acerta, e c, os que só o caso escrito acerta. O texto do plano diz que os rótulos "diferem em no máximo 3 casos", sem dizer para que lado. Hoje, na 18c, b = 2 e c = 5. Com os sinais novos, o verbete certo chega em 36 casos na tela e em 27 no caso escrito, e o caso escrito erra 7 dos 37 por conta própria. Se a tela passar a acertar parte deles, b sobe, mesmo com a tela melhor, e a regra pode continuar fora do limite pelo lado bom.
- **Por que importa:** É preciso decidir antes da corrida 18d. Decidir depois de ver o resultado seria mudar a regra para caber nele, e isso não se sustenta no TCC.
- **Opções:**
  - (a) Ler a regra pelo que ela protege: a tela não pode perder mais de 3 casos para o caso escrito (c até 3). O relatório mostra b ao lado e declara que esta leitura foi fixada em 06/11/2026, antes da corrida. Nas corridas antigas nada muda, porque c era 16, 7 e 5.
  - (b) Manter a conta de hoje (b + c até 3). Se a tela passar à frente do caso escrito, a regra fica não cumprida, com a explicação de que foi pelo lado bom.
- **Recomendação:** (a). A regra existe para a tela não piorar: acima do limite, ela manda rever o molde e a poda, e isso não faz sentido quando a tela acerta mais. Os dois números saem sempre juntos, e quem ler o TCC vê as duas contas.
- **Decisão:** (a), pelo Eric em 06/11/2026, no quadro da sessão (decisão 98): "Sim, ler assim (a)". A leitura foi fixada antes da corrida 18d, sem conhecer o resultado dela: a regra conta os casos que a tela perde para o caso escrito (c até 3), e `avaliar_fase4.py --tela` grava as duas contas, `dentro_do_limite_r2` e `dentro_pela_soma`. Nas corridas 18, 18b e 18c o estado é o mesmo: c foi 16, 7 e 5, e a regra fica fora nas duas contas. Resultado, em 06/11/2026: na corrida 18d, c = 3 e b = 5, e na 18e, c = 0 e b = 4; a regra fecha pela leitura fixada, no limite exato, e pela soma dos dois lados (8 e 4) ficaria fora.

## Abertas pela especificação da Pós-Fase 4 (07/11/2026)
<!-- ! Alteração de IA - Revisar: bloco novo (07/11/2026) com as fichas 49 a 54, abertas quando o Eric especificou a Pós-Fase 4 em três partes; todas respondidas por ele no quadro da sessão no mesmo dia (decisões 101 a 106), as seis fechadas.
     ! Motivo: a decisão 94 deixou a fase "a especificar pelo Eric"; a especificação chegou nesta data e trouxe quatro pontos que conflitavam com decisões anteriores (a 93 sobre a interface, a arquitetura local, a 69 e a 95 sobre o que o modelo lê, e o relatório de defeitos da seção 5.5 do syllabus), que precisavam de decisão dele antes de qualquer plano. O plano em rascunho está em `claude-memoria/plano-pos-fase-4.md`, e a pesquisa, no levantamento §6.15. -->

**Decidido pelo Eric em 07/11/2026, no quadro da sessão:** fichas 49 a 54, todas pela opção (a), a recomendada (decisões 101 a 106); o plano da Pós-Fase 4 foi aprovado como está (`claude-memoria/plano-aprovado-pos-fase-4.md`).

### 49. Pós-Fase 4: o hub central é a interface que a decisão 93 deixou para depois da Fase 5. Em que ordem entra cada parte?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** A parte 1 da especificação pede um hub central à imagem de uma pull request (GitHub e Azure DevOps): a região em revisão à vista, comentários no trecho e na revisão, ativar e rodar os testes, ler respostas e relatórios; e pede a integração com o Git, para o agente ler o que mudou e preparar os testes pelos contratos. A decisão 93 (ficha 45) tinha deixado a interface para o analista (trace na falha, "Cérebro ao vivo", explorador com a trilha v2) para depois da Fase 5. O mesmo pedido traz coisas que mudam o que o analista lê hoje, sem precisar do hub: a barra de progresso, a árvore de decisão, os filtros e a normalização das respostas e a revisão dos verbetes.
- **Por que importa:** A Fase 5 é a medida de valor do TCC e depende de três integrantes; o hub é a maior peça de código do pedido (cerca de quatro sessões). Fazer tudo antes da Fase 5 empurra a medida; fazer tudo depois deixa a medida com revisor humano (decisão 95) à espera de um formato que o hub não precisa para existir.
- **Opções:**
  - (a) Dividir: antes da Fase 5 entram a barra de progresso, a árvore de decisão gerada da trilha, os filtros e a normalização das respostas e a camada de leitura dos verbetes, com a revisão humana da decisão 95; o hub e a integração com o Git são desenhados, pesquisados e têm a viabilidade provada agora, e são construídos depois da Fase 5, como a decisão 93 previa.
  - (b) Tudo antes da Fase 5.
  - (c) Tudo depois da Fase 5, inclusive a normalização das respostas.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 101): "Dividir". No plano (`claude-memoria/plano-aprovado-pos-fase-4.md`, aprovado pela decisão 105; seção 7), os pacotes Q1 a Q5 vêm antes da Fase 5 e Q6 a Q8 depois.

### 50. VM ou servidor para rodar o agente, como o orientador sugeriu, ou tudo local na máquina do dev de QA?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** O orientador sugeriu rodar o agente numa VM ou num servidor; o Eric acha o custo alto e pediu o contraponto, "tudo roda localmente na máquina do dev de QA", com a ressalva de que "vale a pesquisa e os testes". A pesquisa (levantamento §6.15.5, base E) diz: WSL 2 e Docker Desktop exigem administrador na primeira habilitação; o Hyper-V só existe nas edições Pro e Enterprise; o WSL 2 fica por padrão com metade da RAM (8 GB numa máquina de 16) e retém o cache do modelo até ser desligado; a sobrecarga de CPU medida por terceiros fica entre 5% e 15%. A máquina-alvo é um Windows 11 corporativo sem administrador, com 16 GB e sem GPU, e o Ollama nativo não pede administrador.
- **Por que importa:** A decisão de arquitetura do TCC é o agente na máquina do dev. Uma VM nesta máquina não tem como ser habilitada e tomaria metade da RAM que o modelo usa; num servidor a sugestão é viável, mas muda a arquitetura e o custo de quem adota o agente.
- **Opções:**
  - (a) Fica local: a VM é registrada como "viável só num servidor", com as fontes, e o TCC responde ao orientador com a pesquisa, sem teste de VM nesta máquina.
  - (b) Pedir administrador à empresa e medir o WSL 2 nesta máquina.
  - (c) Mover o agente para um servidor.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 102): "Fica local". Registrado no plano (seção 3.8) e no levantamento §6.15.5.

### 51. Normalizar os verbetes muda o que o modelo lê: mexer na biblioteca de produção ou numa camada de leitura?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** O Eric disse que os verbetes estão confusos, e a parte 1 pede normalizar e formatar as respostas junto da revisão dos verbetes. Os 40 verbetes de `biblioteca_producao/` (hash `95af35290860`) são o que a busca entrega ao modelo; a decisão 69 diz que trocar o que o modelo lê obriga a medir de novo, e a 95 deixou a revisão humana para depois da normalização. Reescrever os verbetes mudaria o prompt que as corridas 18d, 21d e 24 mediram.
- **Por que importa:** As leituras vigentes (`tela_v4`, `cenarios_v4`, `ineditos`) e os limiares do selo valem para a biblioteca de hoje; uma reescrita obrigaria a repetir as corridas da Fase 4 antes da Fase 5.
- **Opções:**
  - (a) Camada de leitura fora da biblioteca: um arquivo por verbete, gerado por código do frontmatter e das seções e curado à mão, na linguagem da regra do Eric; é o que o relatório, o hub e a revisão humana mostram. A biblioteca e o hash ficam intactos e nenhuma corrida repete.
  - (b) Reescrever os verbetes da biblioteca e repetir as corridas 18d, 21d e 24.
  - (c) Deixar os verbetes como estão e normalizar só o relatório.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 103): "Camada de leitura". Pacote Q1 do plano (seção 3.2); um teste garante que nenhuma leitura entra no prompt.

### 52. O syllabus CTFL 4.0 pede o relatório de defeitos da seção 5.5: adotar como esqueleto do relatório por caso?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** A parte 2 pede validar o projeto contra o syllabus do ISTQB (tradução do BSTQB, PDF que o professor subiu em 06/11/2026 ao repositório da disciplina) e trazer o que faltar. A leitura (levantamento §6.15.6) mostra que o projeto cabe como teste funcional, caixa-preta e automatizado, de regressão e de confirmação, nos níveis de sistema e de integração de sistema, sobre "tarefas de ponta a ponta" (seção 2.2.1, p. 26). O que o projeto não tinha é o relatório de defeitos da seção 5.5 (p. 50): identificador, título, data, organização e autor, objeto e ambiente de teste, contexto, descrição para reproduzir, esperado e real, severidade, prioridade, estado e referências. O relatório v2 por caso tem seis seções fixas (veredito, evidência, contraste, FONTE, linha de ação, árvore) e não tem metade desses campos.
- **Por que importa:** É a referência de mercado que o professor subiu; adotar o molde dá ao relatório um formato que qualquer analista reconhece e dá ao TCC a citação. Mas o agente não sabe severidade, prioridade nem estado, e pedi-los ao modelo abriria o prompt congelado (decisões 79 e 91).
- **Opções:**
  - (a) Adotar a 5.5 como esqueleto do relatório v3: o código preenche o que sabe (identificador, título, data e autor, objeto e ambiente, contexto, passos para reproduzir, esperado contra real, referências), e severidade, prioridade e estado ficam para o analista, no hub.
  - (b) Manter as seis seções do v2 e só citar a 5.5 no TCC.
  - (c) Pedir ao modelo os campos que faltam.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 104): "Adotar a 5.5". Pacote Q1 do plano (seção 3.1); o v2 continua para as corridas gravadas e o v3 é regerado das trilhas, sem corrida nova.

### 53. Dos oito repositórios, algum vale uma sessão de teste com o Claude Code?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** Os oito repositórios da parte 3 foram lidos (levantamento §6.15.7 a §6.15.14) e nenhum entra como componente do agente. Dois ficaram como "opcional" para o Claude Code: o Understand-Anything (plugin que monta um grafo do código com Tree-sitter e um modelo de linguagem; `/understand-diff` dá o impacto das mudanças não commitadas; exige Node e uma chave de modelo na nuvem, e o README traz um comentário dirigido a agentes de IA, tratado como dado), uma vez nas cobaias, só para comparar com o mapa por frontmatter do pacote Q7; e o agenttrail (observador local de agentes de programação; só passivo, com Node 20 portátil, sem `init`), para ver a trilha das sessões do Claude Code. O GEPA fica como candidato futuro para o prompt de cura, nunca para o prompt congelado; o mcptoon, como trabalho futuro se os servidores MCP crescerem; eagle-4, rag-anything, dimensional-drawing e claude-obsidian são descartados (o lint de notas órfãs do claude-obsidian vira script).
- **Por que importa:** Cada teste custa uma sessão curta e instala Node e dependências fora da venv; o que fica dele é um parágrafo no TCC ("provado em código" em vez de "lido"). Sem o teste, o veredito de cada um fica como leitura, com as fontes.
- **Opções:**
  - (a) Nenhum: os vereditos ficam como leitura, e o esforço vai para os pacotes Q1 a Q5.
  - (b) Understand-Anything uma vez nas cobaias (uma sessão curta, com chave de modelo na nuvem).
  - (c) agenttrail passivo numa sessão de trabalho (meia sessão).
  - (d) Os dois.
- **Recomendação:** (a). O mapa por frontmatter faz em Python, sem modelo, o que o Understand-Anything faria com um modelo na nuvem, e o TCC já tem o que precisa dos oito: o que são, por que não entram e o que fica de ideia.
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 106): "Nenhum". Os vereditos dos oito ficam como leitura, com as fontes (levantamento §6.15.7 a §6.15.14 e o mapa §6.15.15), nenhuma sessão de teste é marcada, e o esforço vai para os pacotes Q1 a Q5.

### 54. Aprovar o plano da Pós-Fase 4 como está
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** O rascunho em `claude-memoria/plano-pos-fase-4.md`: as três partes do pedido, os pacotes Q0 a Q8 (Q1 a Q5 antes da Fase 5: relatório v3 no molde da 5.5 e camada de leitura dos verbetes, filtros determinísticos de prolixidade e objetividade, árvore de decisão, barra de progresso, sessão com revisor humano; Q6 a Q8 depois: hub central, integração com o Git, documentação e TCC), as decisões 101 a 104 incorporadas, cerca de 14 sessões de trabalho, máquina só por minutos, nenhuma corrida repetida, prompt e biblioteca intactos.
- **Por que importa:** Pelo acordo do projeto, nenhum código da fase começa antes do plano aprovado, como nas Fases 3 e 4; a Fase 5 fica depois do pacote Q5.
- **Opções:**
  - (a) Aprovar como está: o arquivo vira `plano-aprovado-pos-fase-4.md` e o Q1 começa na próxima sessão.
  - (b) Aprovar com mudanças (dizer quais).
  - (c) Não aprovar: a Pós-Fase 4 fica só com o registro e a pesquisa (Q0), e a Fase 5 vem antes.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 07/11/2026, no quadro da sessão (decisão 105): "Aprovar como está". O arquivo passou a `claude-memoria/plano-aprovado-pos-fase-4.md`, sem mudança de texto; o pacote Q1 (relatório v3 no molde da seção 5.5 e camada de leitura dos verbetes) começa na próxima sessão, com os testes antes do código.

## Aberta pela bateria do pacote Q1 (07/11/2026)
<!-- ! Alteração de IA - Revisar: ficha nova (07/11/2026) sobre o MariaDB portátil em duas cópias do AppData e o erro 1932 que parou o testar_fase4.py no teste da restauração do banco.
     ! Motivo: a sessão do Q1 relatou o erro como fora do pacote; a investigação achou a causa (o app é um pacote MSIX e o servidor iniciado de dentro dele mistura as duas camadas do AppData) e, ao reproduzir, apagou os arquivos das tabelas da cópia real do Eric. A decisão sobre onde a pasta de dados fica é dele, porque muda o ambiente das duas janelas. -->

### 55. O MariaDB iniciado de dentro do app mistura as duas cópias do AppData: onde a pasta de dados deve ficar?
- **Estado:** fechada em 07/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** O aplicativo Claude é um pacote MSIX: o que um processo do app grava em `AppData\Local` vai para a pasta privada do pacote (`AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Local`), e o que ele lê é a mistura das duas camadas, a privada por cima da real. Desde a cópia de 03/11/2026 existem duas cópias do MariaDB portátil (`%LOCALAPPDATA%\MariaDB`): a real, usada pelas corridas lançadas da janela do Eric, e a privada, usada pelo que roda dentro do app. Quando nenhum servidor está de pé e o código de dentro do app sobe o seu (`_env_common.ensure_mariadb_running`), ele monta a pasta de dados misturada: o dicionário do InnoDB (`ibdata1`, redo e undo) vem da camada privada, cuja história parou em 03/11 às 20:55 e não tem nenhuma tabela de `ti93phpdb01`; os arquivos das tabelas (`ti93phpdb01\*.frm` e `*.ibd`) vêm da cópia real, gravados pelas corridas de 05 e 06/11. Resultado: `ERROR 1932 (42S02): Table 'ti93phpdb01.tbprodutos' doesn't exist in engine` em todas as quatro tabelas, e `information_schema.INNODB_SYS_TABLES` sem nenhuma entrada do banco. Foi isso que parou `testar_fase4.py` no 15º teste (`teste_restaurar_banco_deixa_o_seed_a_partir_de_um_banco_sujo`) na bateria do Q1, às 16:33. Enquanto o servidor da janela do Eric está de pé, as sessões só se conectam a ele e nada disso aparece. Na reprodução de 07/11 às 17:13, feita de dentro do app só com leituras, o InnoDB registrou `Expected tablespace id 1033 but found 0 in the file ./ti93phpdb01/tbtipos.ibd` (e o mesmo para as outras três) e, depois dessa partida, os quatro `.ibd` sumiram da cópia real, conferido na janela do Eric: só os seis `.frm` ficaram. O banco é o seed da cobaia e volta inteiro com `python restaurar_banco.py` (4 tipos, 14 produtos, 2 usuários, 0 reservas).
- **Por que importa:** As fumaças com as cobaias, o teste da restauração, a Fase 5 e a integração com o Git (pacote Q7) precisam do banco. Hoje, subir o servidor de dentro do app estraga a cópia real, e a cópia privada não tem o banco. Sem decisão, cada sessão que rodar a bateria com o servidor desligado repete o estrago.
- **Opções:**
  - (a) Uma pasta de dados só, fora do `AppData\Local`, que as duas janelas enxergam igual (por exemplo `C:\Users\Eric.Derre\MariaDB\data`): o Eric move a pasta `data` da cópia real para lá com o servidor desligado e acerta a linha `datadir=` do `my.ini`; `_env_common.find_mariadb_datadir_config` passa a procurar primeiro `%USERPROFILE%\MariaDB\data\my.ini` (o caminho antigo continua valendo em outra máquina), `install.py` e a documentação dizem onde a pasta fica; depois, `python restaurar_banco.py` da janela do Eric recria o banco no lugar novo. Os binários ficam onde estão (são iguais nas duas camadas). Resolve a causa: um dicionário, um conjunto de arquivos, qualquer janela.
  - (b) Refazer a cópia privada a partir do seed e seguir com duas cópias separadas, como desde 03/11: rápido, mas o servidor de dentro do app continua lendo da cópia real todo arquivo que a privada não tiver, e o mesmo cruzamento pode voltar.
  - (c) O código recusa subir o servidor quando roda dentro do pacote do app (detecta a pasta privada) e as sessões só usam o servidor que o Eric sobe na janela dele; o teste da restauração passa a ser pulado dentro do app.
- **Recomendação:** (a). É a única que tira a virtualização do caminho; o custo é uma mudança de pasta feita uma vez e uma função que ganha um caminho a mais.
- **Decisão:** (a), na forma pedida pelo Eric em 07/11/2026, no quadro da sessão (decisão 107): "Verifique se não dá para deixar na pasta do projeto. Se não der, verifique como aplicar isso sem mexer no quesito hit and run". Deu: a pasta de dados passou a ser `.mariadb\data` na raiz do repositório (fora do git; a pasta `Documents` não é virtualizada pelo pacote, como o próprio repositório prova), criada por `mariadb-install-db.exe --datadir=<projeto>\.mariadb\data --port=3306` e enchida por `restaurar_banco.py` (4 tipos, 14 produtos, 2 usuários, 0 reservas); `_env_common.find_mariadb_datadir_config` procura o `my.ini` dela antes dos caminhos antigos, `install.caminhos_mariadb_portatil` cria a pasta lá (`DATADIR_DO_PROJETO`), `.gitignore` ignora `.mariadb/`, `DETALHES-TECNICOS.md` explica; `testar_instalador.py` com 7 testes verdes e o teste da restauração (`testar_fase4.py`, 15º) passa de dentro do app. O "hit and run" fica como era: quem clona roda `install.py` e a pasta nasce sozinha dentro do clone; o `Cobaia.exe` foi recompilado no mesmo dia pelo `build_exe.ps1` (PyInstaller, Python 3.14.7; o executável não foi rodado), o que já estava pendente desde as mudanças de 26/10. As duas cópias antigas em `%LOCALAPPDATA%\MariaDB\data` (a real, sem os `.ibd`, e a privada do pacote) ficam sem uso e podem ser apagadas pelo Eric; os binários continuam em `%LOCALAPPDATA%\MariaDB`.

## Aberta pelo pacote Q2 (07/11/2026)

<!-- ! Alteração de IA - Revisar: ficha 56 (07/11/2026, sessão do pacote Q2): o limiar de palavras por frase calibrado no corpus não morde nos relatórios, e o Eric decide se fica assim. Os números vêm de `resultados_alvo/fase4/limiares_texto.json` (`limiares.palavras_por_frase_media`, `limiares.palavras_por_frase_max`, `metadados.corpus`) e de `texto.json` (`resumo.relatorios`, `grupos[].depois.medias`, campo `provisorios_do_plano`), lidos por script.
     ! Motivo: pendência nova vira ficha, e esta é uma decisão de limiar que entra no documento do TCC como regra declarada dos filtros; o plano (seção 3.3) antecipou 20 e 30 e mandou calibrar no corpus, e as duas coisas não batem. -->
### 56. O limiar de palavras por frase calibrado no corpus é alto: fica assim, ou entra uma conta mais apertada?
- **Estado:** fechada em 08/11/2026
- **Quem decide:** Eric
- **Aberta em:** 07/11/2026
- **O que é:** Os filtros de texto (`experimentos/filtros_de_texto.py`, pacote Q2) medem palavras por frase e fixam o limiar no percentil 95 do corpus de referência, que são os textos "! Motivo:" dos comentários de IA deste repositório e o exemplo canônico do resumo técnico do Eric. O plano aprovado (seção 3.3) antecipou "média até 20, máximo 30 por frase". Medido, o corpus deu 77,0 palavras na média e 78,9 na frase mais longa (`limiares_texto.json`), porque 997 dos 1674 textos são uma frase só, encadeada por ponto e vírgula e dois-pontos (mediana de 34 palavras por frase). Com esse limiar, nenhum relatório reprova por frase comprida: a frase mais longa dos relatórios v3 tem cerca de 50 palavras, na média das corridas (`texto.json`). Com os valores antecipados, todos os 120 relatórios v3 passariam na média (até 20) e nenhum na frase mais longa (até 30), e os v2 também não. O Flesch, que também depende do comprimento da frase, fica como alarme (acende abaixo de 50) e não aprova nem reprova.
- **Por que importa:** O limiar entra no documento do TCC como regra declarada dos filtros e vale para a revisão humana (pacote Q5) e para o hub (pacote Q6). Um limiar que nunca morde não protege o analista de frases compridas; um limiar que reprova o próprio corpus de referência reprovaria a regra de escrita do Eric.
- **Opções:**
  - (a) Ficam os calibrados (77,0 na média e 78,9 na frase mais longa), declarados como calibração, com a conta dos valores antecipados (20 e 30) registrada ao lado em `texto.json` e no painel, como está hoje. Nada muda no código.
  - (b) Ponto e vírgula passa a contar como fim de frase na medida, e o percentil 95 é recalibrado: as frases do corpus ficam bem mais curtas, porque a maior parte dos textos é uma frase só cortada por ponto e vírgula; o Flesch acompanha, porque a fórmula usa a mesma contagem de frases.
  - (c) Adotar os valores antecipados do plano (20 e 30) como limiar de fonte do projeto e encurtar o molde v3 até passar, mesmo reprovando o corpus de referência.
- **Recomendação:** (a). É o que o plano manda (princípio 5: limiar calibrado é declarado como calibração), e a conta com os valores antecipados já fica registrada; (b) é defensável, mas muda a definição de frase que a fórmula do Flesch usa; (c) reprova a própria regra de escrita que o corpus representa.
- **Decisão:** (a), pelo Eric em 08/11/2026, no quadro da sessão (decisão 108): "Sim, fica (a)". Ficam os limiares calibrados no corpus de referência (77,0 palavras na média e 78,9 na frase mais longa, percentil 95 em `resultados_alvo/fase4/limiares_texto.json`), declarados como calibração; a conta com os valores antecipados pelo plano (20 e 30) continua registrada ao lado, em `texto.json` (campo `provisorios_do_plano`) e na aba "O que chega ao analista" do painel. Nada mudou no código, em `limiares_texto.json` nem em `texto.json`, que ficam os de 07/11/2026. O registro foi para a decisão 108, o anexo do plano (desvio 1), o roadmap (§1 e §4.8) e a aba do painel.

<!-- ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q3) fichas 57 e 58: se a árvore de decisão substitui o bloco "Árvore completa" do relatório v3, e como escrever a confiança em palavras na árvore. Os números vêm dos `arvores/INDICE.json` das três corridas vigentes e de `resultados_alvo/fase4/calibracao.json` (campo `por_selo`), lidos por script. Fechadas no mesmo dia pelo Eric no quadro da sessão, opção (a) nas duas (decisões 109 e 110); o texto das fichas ficou, só o Estado e a Decisão mudaram.
     ! Motivo: o plano aprovado manda que toda escolha do Eric vire ficha e vá ao quadro com a recomendação primeiro; as duas são dele, porque mudam o que o analista lê e, na 57, se a leitura do pacote Q2 (`texto.json`) é regravada. -->
### 57. A árvore de decisão substitui o bloco "Árvore completa" do relatório v3, ou fica como arquivo próprio ao lado dele?
- **Estado:** fechada em 08/11/2026
- **Quem decide:** Eric
- **Aberta em:** 08/11/2026
- **O que é:** O pacote Q3 gerou uma árvore de decisão por trilha (`arvores/<caso>.md` e `.json` nas pastas `fase4_tela_v4`, `fase4_ensaio_v4` e `fase4_ineditos`; 120 ao todo, por `arvore_de_decisao.py --saida <corrida>`), com as quatro decisões do agente e a origem de cada afirmação. O relatório v3 (`relatorios_v3/`, pacote Q1) tem o bloco 17, "Árvore completa", que é outra coisa: a tabela de todos os eventos da trilha, na ordem, mais a lista dos nós de decisão. O bloco é o registro evento a evento; a árvore é a leitura por decisão, com as alternativas e o motivo. Hoje a árvore cita o relatório v3 no rastro e o índice das árvores liga os dois, mas o relatório v3 não cita a árvore, porque qualquer mudança no molde do v3 regera os 120 relatórios e muda `resultados_alvo/fase4/texto.json`, a leitura dos filtros do pacote Q2 que o roadmap, a ficha 56 e a decisão 108 citam como a de 07/11/2026.
- **Por que importa:** Decide o que o analista abre primeiro e o que o hub (pacote Q6) mostra lado a lado; e decide se a leitura do pacote Q2 precisa ser regravada agora.
- **Opções:**
  - (a) A árvore fica como arquivo próprio ao lado do relatório v3, ligados pelo índice das árvores e pelo rastro da árvore; o bloco "Árvore completa" do v3 fica como está, como o registro evento a evento; `relatorios_v3/` e `texto.json` não mudam; o hub mostra os dois.
  - (b) O relatório v3 ganha, no bloco "Referências", uma linha apontando a árvore do caso; os 120 relatórios são regerados e `texto.json` é regravado (a leitura muda pouco, mas muda, e deixa de ser a citada em 07/11/2026).
  - (c) O bloco "Árvore completa" do v3 passa a ser a árvore de decisão, e a tabela de eventos sai do relatório (fica só na trilha); regerar os 120 relatórios e `texto.json`, e rever o teste do v3, que exige as seis seções mantidas do v2.
- **Recomendação:** (a). Os dois servem a leituras diferentes (conferir um evento contra abrir uma decisão), o rastro e o índice já ligam um ao outro, e nada do que o Q1 e o Q2 gravaram e mediram muda; a ligação no sentido contrário (do relatório para a árvore) pode entrar no hub, que é onde o analista vai ler os dois.
- **Decisão:** (a), pelo Eric em 08/11/2026, no quadro da sessão do pacote Q3 (decisão 109). A árvore fica como arquivo próprio em `arvores/` ao lado do relatório v3, ligados pelo índice das árvores e pelo rastro da árvore; o bloco "Árvore completa" do relatório v3 continua a tabela de eventos; `relatorios_v3/` e `texto.json` não mudam (ficam os de 07/11/2026); o hub do pacote Q6 mostra os dois, e a ligação do relatório para a árvore entra nele.

### 58. Como escrever a confiança em palavras na árvore: com a taxa de acerto da faixa em percentual, só a contagem, ou só a palavra?
- **Estado:** fechada em 08/11/2026
- **Quem decide:** Eric
- **Aberta em:** 08/11/2026
- **O que é:** Na decisão 3 de cada árvore, a confiança sai em duas frases. A primeira diz a palavra e o corte: "Confiança alta: a probabilidade lida na causa respondida foi 0,999, e a faixa alta começa em 0,990 (cortes fixados na calibração)" (rótulo observado). A segunda diz a taxa de acerto histórica da faixa: "Na corrida de calibração (`fase4_calibracao`), dos 37 casos que caíram na faixa alta, o agente acertou a causa em 34 de 37: 91,9%" (rótulo observado; números de `resultados_alvo/fase4/calibracao.json`, campo `por_selo`: alta 34 de 37, média 22 de 26, baixa 12 de 27). Sem a leitura da calibração, ou quando os cortes da corrida não são os da calibração, a segunda frase diz que a taxa é desconhecida, sem número, e o teste recusa qualquer afirmação desconhecida com percentual. Nas 120 árvores vigentes a confiança ficou alta em 56 casos, média em 43 e baixa em 21 (`arvores/INDICE.json`, campo `resumo.por_confianca`). O plano (seção 3.4) pede "a confiança em palavras, com a taxa de acerto histórica dessa faixa na calibração, em frase comum, sem k, logprob nem hit@3".
- **Por que importa:** É a frase que o analista lê para decidir se confere antes de agir, e é a que a revisão humana (pacote Q5) e a Fase 5 vão ler. Um percentual sobre 26 casos pode parecer mais preciso do que é; só a palavra esconde que a faixa baixa acerta menos da metade.
- **Opções:**
  - (a) Palavra, contagem e percentual, como está: "alta ... acertou a causa em 34 de 37: 91,9%".
  - (b) Palavra e contagem, sem o percentual: "alta ... acertou a causa em 34 de 37 casos"; o percentual fica só no JSON da árvore.
  - (c) Só a palavra, com os cortes; a contagem e o percentual ficam só no JSON e no painel.
- **Recomendação:** (a). A contagem diz o tamanho da amostra (37, 26 e 27 casos) e o percentual deixa comparar as três faixas de relance; o rótulo observado diz que foi medido na calibração, não estimado; e a frase já está no limite do que os filtros do pacote Q2 aceitam sem jargão. A opção (b) é a alternativa se o percentual parecer preciso demais para amostras desse tamanho.
- **Decisão:** (a), pelo Eric em 08/11/2026, no quadro da sessão do pacote Q3 (decisão 110). A confiança sai em palavras com a contagem e o percentual da faixa na corrida de calibração, como `arvore_de_decisao.confianca_em_palavras` já escreve; sem a leitura da calibração, ou com cortes diferentes, a frase diz que a taxa é desconhecida, sem número. Nada mudou no código nem nas árvores gravadas.

## Abertas pelo pacote Q4 (08/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 59 e 60 (08/11/2026, sessão do pacote Q4): a chamada ao modelo em fluxo para a barra corrigir a geração token a token, e a fumaça real da barra com o modelo. Os números vêm de `resultados_alvo/fase4/erro_progresso.json` (campo `por_modelo.qwen2.5:7b.fora_da_corrida`) e de `taxas_progresso.json` (`por_modelo.qwen2.5:7b`), escritos por script.
     ! Motivo: pendência nova vira ficha; o plano (seção 3.5) previa a correção pelo fluxo token a token e a fumaça real de um caso, e as duas dependem do Eric: a primeira muda a chamada ao modelo que as corridas mediram, a segunda usa a máquina com o modelo. -->
### 59. A chamada ao modelo passa a fluxo (stream) para a barra corrigir a geração token a token, ou fica como está, com a estimativa pela taxa e pela mediana?
- **Estado:** fechada em 08/11/2026
- **Quem decide:** Eric
- **Aberta em:** 08/11/2026
- **O que é:** A barra de progresso (`experimentos/progresso.py`) estima o tempo de cada inferência em duas fases: a leitura do prompt (prefill) e a escrita da resposta (geração). O plano (seção 3.5) dizia que a geração seria "corrigida pelo fluxo token a token", ou seja, contando os tokens conforme chegam. A chamada ao modelo em `cliente_ollama.gerar` não é em fluxo (`stream: false`): a resposta chega inteira no fim, com as contagens e os tempos, e durante a espera não há nada para contar. Por isso a barra estima a geração pela mediana de tokens gerados nas corridas gravadas (63 tokens, de 45 a 88, com o teto de 600 como máximo) dividida pela taxa de geração (4,28 tokens por segundo), e a fase que ela mostra é inferida pelo relógio. Medido sobre os 120 registros das corridas vigentes, o erro dessa fase é de 1,1 s na mediana (7,8% do tempo medido), contra 9,9 s (18,7%) do prefill, que o fluxo não corrigiria, porque o Ollama só manda o primeiro token depois de ler o prompt inteiro.
- **Por que importa:** Passar a chamada a fluxo muda a chamada que as corridas 16 a 24 mediram (princípio 1 do plano: nada muda o que o agente mede): a resposta passaria a ser remontada de pedaços, as probabilidades por token chegariam por pedaço, e provar que o registro continua o mesmo pediria uma ponte nova (36 inferências, cerca de uma hora de máquina). O ganho seria pequeno, porque a geração é a fase previsível.
- **Opções:**
  - (a) Fica como está: a chamada continua sem fluxo, a barra estima a geração pela taxa e pela mediana, com o teto como máximo, e o desvio fica registrado no anexo do plano (desvio 3).
  - (b) A chamada passa a fluxo só dentro de `cliente_ollama.gerar`, remontando a resposta e as probabilidades por token antes de devolver, e a barra conta os tokens que chegam; antes de valer numa corrida medida, uma ponte de 36 casos confere que o registro não mudou.
  - (c) O fluxo entra só no hub do pacote Q6, numa chamada própria para o analista acompanhar, e as corridas medidas continuam sem fluxo.
- **Recomendação:** (a). A fase que erra é o prefill, e nenhum fluxo a corrige; a geração erra pouco mais de um segundo. A opção (c) é a alternativa se o hub quiser mostrar a resposta aparecendo palavra a palavra.
- **Decisão:** (a), pelo Eric em 08/11/2026, no quadro da sessão do pacote Q4 (decisão 111). A chamada continua sem fluxo; a barra estima a geração pela taxa e pela mediana de tokens gerados, com o teto como máximo, e a fase mostrada é inferida pelo relógio; o desvio do texto do plano fica no anexo (desvio 3). Nada mudou no código.

### 60. A fumaça real da barra de progresso roda agora, com uma inferência do modelo?
- **Estado:** fechada em 08/11/2026
- **Quem decide:** Eric
- **Aberta em:** 08/11/2026
- **O que é:** O plano (seção 7, Q4) pede, além do teste com o Ollama de mentira, "uma fumaça real de um caso, para medir o erro da estimativa". Tudo o que não precisa do modelo já foi feito: a barra foi testada com um Ollama de mentira e o erro da estimativa foi medido sobre os 120 registros gravados das corridas 18d, 21d e 24 (`resultados_alvo/fase4/erro_progresso.json`: 10,3 s na mediana para o prefill mais a geração). A fumaça real mede o erro de ponta a ponta numa inferência de verdade, com a barra ligada ao executor como vai estar nas corridas: uma inferência do modo `ineditos` (um caso em texto, sem navegador nem cobaias), lançada pelo `rodar_fase4.ps1` de dentro de `Programacao\AgenteCore\experimentos`:
  `powershell -ExecutionPolicy Bypass -File rodar_fase4.ps1 -Modo ineditos -Saida fase4_fumaca_progresso -Casos 1`
  e depois `RESULTADOS_DIR=resultados_alvo python progresso.py --fumaca resultados_alvo/fase4_fumaca_progresso`, que grava `fumaca_progresso.{json,md}` com o estimado contra o medido por fase (o painel e o roadmap leem esse arquivo). Leva uns minutos (os testes do `.ps1`, a carga do modelo e cerca de um minuto de inferência) e exige a máquina livre: `ollama ps` vazio e a RAM livre que o `.ps1` pede; nunca durante uma corrida.
- **Por que importa:** É a única medida da barra com o modelo de verdade, de ponta a ponta (fio da chamada, redesenho, arquivo de estado, marcos no log); sem ela, o erro declarado no TCC fica só o medido sobre os registros gravados, que não passa pelo caminho vivo.
- **Opções:**
  - (a) Rodar agora, no fim desta sessão, com o sim do Eric e a máquina livre; a leitura entra no roadmap e no painel na mesma sessão.
  - (b) Rodar depois, antes da Fase 5, no mesmo comando, e registrar a leitura quando sair.
  - (c) Não rodar: o erro medido sobre os registros gravados basta, e a primeira corrida da Fase 5 serve de fumaça.
- **Recomendação:** (a). O custo é de minutos e fecha o pacote como o plano escreveu; a opção (b) é a alternativa se a máquina não estiver livre agora.
- **Decisão:** (a), pelo Eric em 08/11/2026, no quadro da sessão do pacote Q4 (decisão 112). A fumaça lançada de dentro do aplicativo Claude às 12:59 parou na checagem de RAM do `rodar_fase4.ps1` (3,9 a 4,6 GB livres contra 6,5 GB) e foi encerrada, com a pasta parcial apagada; o Eric fecha o aplicativo e roda na janela dele o lançador `rodar_fumaca_progresso.ps1` (em `Programacao\AgenteCore\experimentos`), que chama o `rodar_fase4.ps1` no modo `ineditos` com um caso, resume as medidas da barra em `resultados_alvo/fase4/fumaca_progresso.{json,md}` e regera o painel. Rodou no mesmo dia, das 13:13 às 13:15, na janela do Eric: uma inferência (`lex-22`, 55 tokens gerados; tokens do prompt estimados em 1224 contra 1204 reais): prefill estimado em 47,0 s contra 47,1 s medidos (erro de -0,04 s), resposta 14,7 s contra 12,4 s (2,3 s), prefill mais geração 61,7 s contra 59,4 s (erro de 2,3 s, 3,9%); o relógio marcou 70,0 s porque a carga do modelo (8,5 s, primeira chamada depois de subir) não entra na estimativa (-8,3 s, 11,9%); o prompt não tinha nada em cache (0 tokens reaproveitados), por isso o prefill saiu na taxa mediana. Leitura em `resultados_alvo/fase4/fumaca_progresso.{json,md}`, no roadmap (§2, linha Q4, e §4.8) e na aba "Barra e Git".

## Abertas pela curadoria das leituras e pelo parecer do analista (10/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 61, 62 e 63 (10/11/2026, sessão principal): a curadoria das leituras como foi salva na página, o que falta declarar de quem leu os relatórios e curou as leituras, e o parecer do analista. Os números vêm de `resultados_alvo/fase4/curadoria_leituras/` (`respostas.json`, `consertos.json`), `texto.json`, `leitura_revisao_v3.json`, `ineditos.json` e da biblioteca de produção, lidos por script.
     ! Motivo: pendência nova vira ficha. A curadoria chegou com frases erradas sobre o projeto e o Eric escolheu no quadro como aplicá-la (61); o TCC precisa descrever quem leu os relatórios, e isso só o Eric sabe (62); e o parecer recomenda mudanças no agente que conflitam com decisões tomadas, o que é decisão dele (63). -->
### 61. A curadoria das leituras, como foi salva na página, entra inteira, com consertos ou só em parte?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** Na página da curadoria (`ferramentas/curadoria_leituras.py --gerar`) foram respondidas as 39 leituras dos verbetes: 13 aprovadas como estavam e 26 reescritas. Pela declaração do Eric, quem leu e escreveu foi um analista, e o Eric colou as respostas. Antes da curadoria, 30 das 39 leituras passavam nos filtros de texto do pacote Q2; como foram salvas, passariam 26. O motivo: as notas do analista diziam que as notas do modelo tinham saído "para proteger a busca vetorial" e que as épocas eram "treinamento" (a camada de leitura não é buscada nem lida pelo modelo, a busca deste projeto é por palavras e o modelo nunca é treinado); uma linha vinha colada na seguinte; uma mensagem literal da API ("token inválido") tinha ganhado uma explicação dentro das aspas; e os termos que ele dizia ter explicado continuavam reprovando.
- **Por que importa:** A leitura com `curado: sim` é o que o analista de QA vai ler no relatório, na árvore e no hub, e o gerador nunca mais a regrava. Uma frase errada sobre o projeto, carimbada como curada, fica.
- **Opções:**
  - (a) Aplicar as 39, com consertos do Claude nas reescritas só no que é fato errado ou formato quebrado, e cada troca registrada com o motivo, o antes e o depois.
  - (b) Aplicar as 39 exatamente como foram salvas.
  - (c) Aplicar só as 13 aprovadas como estavam e deixar as 26 reescritas em aberto, para refazer na página.
- **Recomendação:** (a). Mantém o trabalho do analista (as descrições reescritas, a retirada das notas do modelo das leituras) e tira o que não é verdade neste projeto; a lista das trocas deixa o Eric conferir cada uma.
- **Decisão:** (a), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 115): "Aplicar com consertos (Recomendado)". Foram 77 trocas em 26 leituras (`resultados_alvo/fase4/curadoria_leituras/consertos.md`); as 39 leituras ficaram com `curado: sim` e 39 de 39 passam nos filtros (`texto.json`). Cada leitura que perdeu notas do modelo diz que elas continuam no verbete que o modelo lê.

### 62. Quem é o analista que leu os relatórios e curou as leituras, e em que condições ele leu?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** Na sessão de revisão de 09 e 10/11/2026, 35 dos 36 relatórios foram respondidos por um analista a quem o Eric passou o relatório, e o Eric colou a resposta na página (decisão 114). O mesmo vale para as 26 leituras reescritas na curadoria e para o parecer. O Eric declarou que o analista é uma pessoa. Falta registrar: (1) quem é, pelo nome ou pelo papel, e a relação dele com o projeto; (2) o que ele conhecia do agente, da biblioteca e dos casos antes de ler; (3) o que ele recebeu para ler (o texto de cada relatório copiado da página, os arquivos, o painel); (4) se usou alguma ferramenta para ler ou redigir: os comentários têm 611 caracteres na mediana e chegaram prontos, com 59 s na mediana entre um relatório e o seguinte; (5) se a resposta do relatório 2, digitada na página, é do Eric, e se a do relatório 1, trocada depois pelo texto do analista, mudou de decisão.
- **Por que importa:** A especificação da trilha (seção 12 c) pede a medida "com um revisor humano", e o TCC precisa dizer quem foi esse revisor: o que ele sabia e como leu é o que diz quanto a medida vale. Hoje a leitura diz "um analista, não identificado", e o tempo até a decisão não foi medido.
- **Opções:**
  - (a) O Eric informa os cinco pontos; a leitura, a ficha 40 e o TCC passam a descrever o revisor, e a medida fica com a limitação do tempo não medido.
  - (b) Fica como está: um analista não identificado, declarado como limitação no TCC.
  - (c) Refazer a sessão com um revisor do grupo lendo na própria página, no encontro da linha de base manual: o tempo passa a ser medido e o revisor fica descrito; a sessão de 09 e 10/11 fica como registro.
- **Recomendação:** (a), que custa poucos minutos e é o mínimo para o método. A opção (c) é a que entrega a medida inteira, com o tempo, e cabe no encontro que já vai acontecer.
- **Decisão:** (a), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 117). O analista é um analista de QA da empresa em que o Eric trabalha, que atua com teste de software e não participou do projeto nem conhecia o agente ("Analista de QA da empresa"). Se usou ferramenta de IA para ler ou redigir não foi declarado ("Não sei": o Eric não perguntou a ele). As respostas dos relatórios 1 e 2 também são dele ("As duas são dele"): as 36 respostas são do analista, e o tempo não foi medido em nenhum relatório. O que ele recebeu para ler não foi perguntado e fica sem declaração. A declaração está em `sessao_revisao_v3/quem_leu.json`; a leitura (`leitura_revisao_v3.{json,md}`), a aba "Revisão humana" do painel e a ficha 40 passaram a descrever o revisor.

<!-- ! Alteração de IA - Revisar: (16/11/2026) o campo Decisão da ficha 63 ganhou no fim o resultado da corrida 25, com os números lidos por script do JSON da leitura.
     ! Motivo: a ficha dizia que a corrida estava por preparar ou à espera de rodar; ela rodou na noite de 11 para 12/11/2026, e quem lê a ficha no painel precisa saber no que deu. A ficha continua fechada na mesma data, porque a decisão do Eric não mudou. -->
### 63. O parecer do analista: algum ponto entra no projeto antes da Fase 5?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** O analista escreveu um parecer com recomendações para o agente; a leitura ponto a ponto está em [parecer-do-analista-2026-11-10.md](3-resultados-e-analises/parecer-do-analista-2026-11-10.md). O parecer supõe três coisas que não são deste projeto (o modelo seria o Qwen2.5-Coder, a busca seria vetorial e as épocas seriam treinamento) e não cita nenhuma corrida. Das recomendações, a maior parte já foi medida: o raciocínio em passos empatou com o prompt linear na Fase 2-A; a reavaliação pelo próprio modelo separa erro de acerto pouco acima do acaso na corrida 22; a comparação com e sem a biblioteca existe desde a Fase 2-B. Uma observação está certa e não foi isolada: a biblioteca que o modelo lê tem 26 notas do modelo em 20 verbetes, 25 delas escritas como instrução ("Adicionar", "Corrigir"), e 2 dos 3 verbetes aprendidos têm o resumo em forma de instrução.
- **Por que importa:** Mexer no que o modelo lê ou no prompt muda o que as corridas 16 a 24 mediram, e o plano diz que a Fase 5 roda com o agente como está nas corridas 18d e 21d. Por outro lado, a nota escrita como instrução é ruído real no prompt, e hoje não há número para dizer quanto ela pesa.
- **Opções:**
  - (a) Nenhum ponto muda o agente antes da Fase 5. O parecer fica registrado, e três pontos entram no TCC: as notas em forma de instrução e a classe de tradução (1 de 6 na corrida 24) como limitações e trabalho futuro, e a comparação com e sem a biblioteca em destaque.
  - (b) Um experimento em texto antes da Fase 5, sem mudar o agente: a biblioteca de produção sem as notas do modelo e sem os verbetes aprendidos, nos 36 casos de avaliação e nos 36 inéditos, contra as corridas 16 e 24 (como a corrida 12 fez com a cópia curada). São 72 inferências, cerca de 82 minutos de máquina pela mediana de 68,4 s por caso da corrida 24, lançadas da janela do Eric. O agente só muda se a diferença sair do ruído, e aí seria outra decisão.
  - (c) Aplicar agora no agente o que o parecer pede (a busca nas leituras curadas, o raciocínio em passos, o ciclo de reavaliação): muda o prompt e a biblioteca, desfaz a calibração do selo e as leituras vigentes, e pede repetir as corridas 16, 18, 21 e 24 antes da Fase 5.
- **Recomendação:** (a). O que o parecer pede de novo já foi medido ou conflita com decisões tomadas, e o que ele acerta cabe no TCC como limitação. A opção (b) é a alternativa se você quiser um número para as notas em forma de instrução: custa uma corrida curta e não toca no agente.
- **Decisão:** (b), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 116): "Experimento em texto". A corrida 25 ficou pronta no mesmo dia (`experimento_sem_notas.py`, modo `sem_notas`, lançador `rodar_experimento_sem_notas.ps1`) e espera o Eric rodar na janela dele. Dois ajustes ao que a opção dizia, registrados na decisão: os casos oficiais são pareados com a corrida 22, que leu a biblioteca de hoje, e a corrida 16 entra como segunda comparação; e o Ollama está na versão 0.40.15, sem ponte, de modo que o lançador roda a ponte antes (cerca de 40 minutos a mais, além dos cerca de 80 das 72 inferências). A prévia sem modelo está em `resultados_alvo/fase4/sem_notas_previa.md` e na aba "Notas do modelo" do painel: o contexto entregue ao modelo muda em 72 dos 72 casos (59 só perdem as notas, 4 mudam de ordem e 9 trocam um verbete), nenhum contexto de referência trazia verbete aprendido (0 de 72) e o verbete da causa certa continua entre os entregues nos mesmos 50 casos. Resultado, registrado em 16/11/2026: a corrida 25 rodou em 11/11/2026 e ficou dentro do ruído. Sem as notas, 54 de 72 acertos, contra 56 com a biblioteca inteira (2 casos passaram a acertar e 4 a errar; p = 0,6875). Pela regra fixada antes da corrida, o agente não muda e a biblioteca de produção segue com as notas; a leitura está no roadmap, §2.23.

## Aberta pelas ideias do Eric sobre o fluxo do agente (10/11/2026)

<!-- ! Alteração de IA - Revisar: ficha 64 (10/11/2026, sessão principal): as três ideias que o Eric trouxe ao ler o parecer do analista, com o que o repositório já mediu sobre cada uma. Os números vêm de `trilha.json` (corrida 22), `ineditos.json` (corrida 24), `biblioteca.json` e `revisao_do_lote.md` (corrida 20), `sem_notas_previa.json` e da contagem por script sobre a curadoria das leituras.
     ! Motivo: pendência nova vira ficha. O Eric disse que os pontos pedem pesquisa aprofundada antes de qualquer mudança; quando pesquisar e quando decidir a implementação mexe no plano da Fase 5, e isso é decisão dele. -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, sessão da pesquisa) o campo Decisão da ficha 64 ganhou o trecho "Pesquisa feita em 10/11/2026", com o ponteiro para o levantamento §6.16, a proposta de desenho e as fichas 65 a 67; a ficha continua fechada pela decisão 118.
     ! Motivo: a ficha dizia que o resultado da pesquisa entraria no Memorial e voltaria como fichas novas; sem o ponteiro, quem a lê pelo painel não acha onde ele ficou. -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, conferência da entrega da pesquisa) no campo "O que é" da ficha 64, "o analista" passou a "o analista de QA", e a contagem dos 19 verbetes ganhou os arquivos de origem.
     ! Motivo: o revisor da sessão de pesquisa apontou que, numa ficha que também fala do analista de documentação, "o analista" ficava ambíguo, e que o número não dizia de onde vinha. -->
### 64. Raciocínio em passos com lista de conferência, ciclo de reavaliação e um segundo momento do modelo só para a documentação: pesquisar agora, e quando decidir se entram no agente?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** Lendo o parecer do analista, o Eric propôs olhar três mudanças no fluxo do agente (a figura "Como o agente trabalha", do README). (1) Um roteiro de raciocínio em passos para o diagnóstico, com uma lista de conferência. (2) Um ciclo de reavaliação, em que o agente revê a própria resposta em alguns casos, com cuidado para não induzir resposta inventada nem entrar em laço. (3) Ideia dele: separar dois momentos em que o modelo é chamado. No primeiro, o módulo de análise faz o que o agente faz hoje (roteiro, detecção, poda, busca, diagnóstico e selo) e não propõe mudança nenhuma na biblioteca. No segundo, um analista de documentação recebe o relatório pronto, com contexto próprio, e só ele propõe criar, corrigir ou limpar verbetes, guiado pelos filtros em código que já existem e por filtros novos, como num time com desenvolvimento, teste e documentação. O Eric disse que os dois primeiros pontos "cabem uma pesquisa aprofundada" e que o terceiro "requer análises profundas e pesquisas para embasar". O que o repositório já mediu sobre cada um: (1) na Fase 2-A o prompt em etapas empatou com o prompt direto; o selo de confiança lê a probabilidade no primeiro token da causa, e um raciocínio escrito antes da causa muda essa leitura; e a lista de conferência já existe em código, nas verificações da resposta e na árvore de decisão. (2) Na corrida 22, a divergência que o próprio agente sinaliza separou erro de acerto pouco acima do acaso (0,284 contra 0,250), e na corrida 20 o modelo não percebeu a correção (2 de 2 mudaram a proposta, 0 mencionam a correção); o que separa erro de acerto é a probabilidade da resposta. Na corrida 24, 9 dos 11 erros não tinham o verbete da causa certa entre os entregues: reler o mesmo contexto não traz o verbete que falta. (3) Hoje a proposta de edição já é uma chamada separada do diagnóstico, mas com o contexto do caso e só por acréscimo: na corrida 20, das 20 propostas revisadas, 2 estavam corretas, 9 parciais e 9 erradas; a biblioteca tem 26 notas do modelo, 25 em forma de instrução, e na curadoria das leituras o analista de QA tirou o texto delas de 19 dos 20 verbetes que as tinham (contagem por script em 10/11/2026 sobre `resultados_alvo/fase4/curadoria_leituras/respostas.json` e `biblioteca_producao_leitura/`).
- **Por que importa:** As três mudam o que o modelo lê ou quantas vezes ele é chamado. Qualquer uma, aplicada ao agente, desfaz a calibração do selo e pede repetir as corridas 16, 18, 21 e 24, e o plano diz que a Fase 5 roda com o agente como está nas corridas 18d e 21d. Cada chamada a mais custa cerca de um minuto nesta máquina e entra no tempo até o resultado. Por outro lado, a terceira ideia ataca o ponto que os dados de hoje mostram como o mais fraco: o que o modelo escreve na biblioteca.
- **Opções:**
  - (a) Pesquisar as três agora, em sessão própria e sem máquina: uma rodada de literatura como as anteriores, mais o que os dados do repositório já dizem, e uma proposta de desenho para a terceira. Nada muda no agente antes da Fase 5; a decisão de implementar vem depois, com a pesquisa e o resultado da corrida 25 na mão.
  - (b) Pesquisar e já implementar a separação em dois momentos antes da Fase 5, como uma fase intermediária: a Fase 5 passa a medir o agente novo, e as corridas de calibração, de tela e dos cenários se repetem.
  - (c) Deixar as três para depois da Fase 5, junto do hub (pacote Q6), como trabalho futuro do TCC.
- **Recomendação:** (a). A pesquisa não gasta máquina e não atrasa a Fase 5. O resultado da corrida 25 diz quanto pesa o que o modelo escreve hoje, e é o dado que falta para dimensionar a terceira ideia. As duas primeiras já têm medida neste projeto, e a pesquisa serve para dizer se há uma forma delas que escape do que essas medidas mostraram: por exemplo, a lista de conferência feita em código e entregue ao modelo como fato, e a reavaliação disparada pelo selo baixo e alimentada por outra busca, e não pela releitura do mesmo contexto.
- **Decisão:** (a), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 118): "Pesquisar agora". Ele iniciou no mesmo dia a sessão de pesquisa, que roda à parte, sem máquina e sem mudar o agente. O que ela achar entra no Memorial como levantamento, com uma proposta de desenho para a terceira ideia, e as decisões de implementar voltam como fichas novas. **Pesquisa feita em 10/11/2026:** o [levantamento §6.16](2-pesquisa-e-literatura/levantamento-2026-11-10-fluxo-do-agente.md) (7 tópicos, 82 fontes, cada afirmação conferida por uma segunda leitura; o veredito por ideia está no §6.16.10) e a [proposta de desenho do analista de documentação](5-metodo-e-ferramental/proposta-analista-de-documentacao.md). Nada mudou no agente. As decisões de implementar são as fichas 65 (ideia 1), 66 (ideia 2) e 67 (ideia 3).

## Abertas pela pesquisa das três ideias para o fluxo do agente (10/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 65 a 67 (10/11/2026, sessão da pesquisa da ficha 64): uma por ideia do Eric, com o que a pesquisa achou e o que fica para ele decidir. Os números vêm de `5-metodo-e-ferramental/dados/pesquisa-fluxo-do-agente/medidas_do_repositorio.json`, gerado por `ferramentas/medidas_fluxo_do_agente.py` dos JSON das corridas 16, 20, 22 e 24: campos `ideia_1.conferencia_depois_da_resposta`, `ideia_1.conferencias_em_codigo`, `ideia_1.experimento_em_texto`, `maquina.segundos_de_um_raciocinio_em_passos`, `ideia_2.corrida_22.divergencia`, `ideia_2.os_72_casos`, `ideia_2.corrida_16_numero_de_verbetes.par`, `ideia_2.corrida_24` (`segundos_mediana`, `lista_de_erros`), `ideia_3.corrida_20`, `ideia_3.revisao_do_lote`, `ideia_3.forma_de_instrucao`, `ideia_3.portao_da_busca_no_lote`, `ideia_3.cenarios_do_analista` e `ideia_3.custo_dos_portoes`.
     ! Motivo: a decisão 118 mandou pesquisar e disse que as decisões de implementar voltariam como fichas novas; cada ficha traz o veredito da pesquisa em linguagem direta, as opções com o custo nesta máquina e a recomendação, e nenhuma muda o agente sem a resposta do Eric. -->
<!-- ! Alteração de IA - Revisar: (10/11/2026, depois da revisão da entrega) as três fichas ganharam a explicação dos termos na primeira menção (selo de confiança, gabarito, gatilho de revisão, anexo do plano, primeira busca, ponte da versão do Ollama, p, filtros em código, regra do lote, portão, hub) e a ficha 66 passou a descrever os dois sinais como o agente os calcula, com a FONTE divergente separada pela falha gravada na trilha (campo `ideia_2.os_72_casos.fonte_divergente_por_falha` do arquivo de medidas).
     ! Motivo: um revisor leu as fichas como quem não acompanhou a pesquisa e apontou os termos sem explicação; e a ficha 66 descrevia o segundo sinal só por uma das duas conferências que o gatilho junta, sem dizer que nas duas corridas todas as vezes foram dela. -->
### 65. A conferência em código que desmente a causa respondida vira regra do agente, e quando?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** É o que sobrou da primeira ideia (o roteiro de raciocínio em passos com lista de conferência). A pesquisa (levantamento §6.16.1 a §6.16.3) concluiu que o roteiro escrito pelo modelo não entra: em escolha numa lista fechada, com modelo deste porte, não há ganho medido; ele custaria cerca de 56 s a mais por caso; e, escrito antes da causa, infla a probabilidade que vira o selo de confiança (a etiqueta baixo, médio ou alto que o agente põe em cada diagnóstico, calculada pela probabilidade da causa respondida) e tira dela o poder de apontar o erro. A lista de conferência cabe, mas calculada em código. A forma que não mexe no prompt é uma conferência depois da resposta: o código mede um fato no próprio caso e marca quando ele desmente a causa respondida. Dois exemplos: o modelo responde "coleção no lugar de objeto" e o corpo veio na forma que a rota devolve; responde "tipo divergente" e todos os campos têm o tipo do contrato. Uma prévia sem modelo, com 5 conferências de exemplo escritas fora do agente (`ferramentas/medidas_fluxo_do_agente.py`), marcou 8 dos 11 erros da corrida 24, 2 dos 5 da corrida 22 e 8 dos 22 da corrida 16, sem marcar nenhum acerto; nos 54 casos de aprendizado da corrida 16, que não foram olhados ao escrever as conferências, marcou 6 dos 17 erros. Para comparar: o agente tem hoje 6 regras de conferência, e a divergência que ele sinaliza pega 4 dos 5 erros da corrida 22, mas acende em 20 dos 31 acertos.
- **Por que importa:** É o único ponto das três ideias que melhora o aviso de erro sem mudar o que o modelo lê: o prompt, a biblioteca, o selo e as corridas da tela e dos cenários (18d e 21d), que são as medidas vigentes do agente, ficam como estão. Muda o que o relatório e a árvore de decisão marcam para a pessoa conferir. Por outro lado, a prévia foi escrita olhando os erros das corridas 22 e 24, e uma conferência nova é código novo no agente antes da Fase 5.
- **Opções:**
  - (a) Escrever as conferências como regra do agente depois da Fase 5: uma por causa em que o fato é medível, cada uma com teste contra o gabarito, que é a causa certa conhecida de cada caso (a conferência nunca pode desmentir a causa certa), medidas nos registros gravados e em casos novos antes de entrar. A Fase 5 roda com o agente como está.
  - (b) Escrever antes da Fase 5, só como marca no relatório e na árvore de decisão, sem virar gatilho de revisão (o sinal que manda o caso para uma pessoa conferir): uma sessão, sem máquina, com os testes antes do código; as corridas vigentes são relidas por script, sem rodar o modelo, e o desvio entra no anexo do plano da Pós-Fase 4, que é a lista do que foi feito fora do texto aprovado.
  - (c) Não fazer: fica no TCC como trabalho futuro, com os números da prévia.
- **Recomendação:** (a). A prévia é boa, mas foi feita olhando os erros; a regra pede conferências escritas antes de olhar e medidas em casos novos, e isso cabe melhor depois da Fase 5. A (b) é a alternativa se você quiser a marca já nos relatórios da Fase 5: não muda nenhum número das corridas, só o que a pessoa lê.
- **Decisão:** (a), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 119): "Depois da Fase 5 (Recomendado)". As conferências entram como regra do agente depois da Fase 5, escritas antes de olhar os casos e medidas em casos novos; a Fase 5 roda com o agente como está, e o roteiro de raciocínio escrito pelo modelo não entra.

<!-- ! Alteração de IA - Revisar: (16/11/2026) o campo Decisão da ficha 66 ganhou no fim o resultado da corrida 26, com os números lidos por script do JSON da leitura.
     ! Motivo: a ficha dizia que a corrida estava por preparar ou à espera de rodar; ela rodou na noite de 11 para 12/11/2026, e quem lê a ficha no painel precisa saber no que deu. A ficha continua fechada na mesma data, porque a decisão do Eric não mudou. -->
### 66. O segundo passe do diagnóstico, só quando um sinal acende e com outra busca: mede agora ou fica como limitação?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** É o que sobrou da segunda ideia (o ciclo de reavaliação). A pesquisa (levantamento §6.16.4 e §6.16.5) concluiu que pedir ao modelo que reveja a própria resposta com o mesmo contexto não entra: em modelos deste porte, a revisão troca mais resposta certa por errada do que o contrário. A forma que a literatura apoia é outra: um segundo passe só quando um sinal em código acende, uma única vez, com os verbetes seguintes da mesma busca, num pedido de diagnóstico novo, e com a escolha entre as duas respostas feita por regra em código. Os sinais são dois, e o agente já os calcula: o selo baixo (a etiqueta de confiança baixa que o agente dá ao diagnóstico, pela probabilidade da causa respondida) e a FONTE divergente, que acende quando o modelo cita um verbete fora dos três entregues ou quando nenhum dos três trata da causa respondida. Nas corridas 22 e 24 a FONTE divergente acendeu 12 vezes, as 12 pelo segundo motivo. A conta sem modelo nos 72 casos das duas corridas: os dois sinais acenderiam em 24 casos (33%), pegariam 10 dos 16 erros e acenderiam também em 14 acertos; o verbete da causa certa estaria ao alcance de um segundo passe com 5 verbetes em 3 erros, e com 10 verbetes em 5. No melhor cenário, com esses erros todos consertados e nenhum acerto perdido, o teste que compara as duas corridas caso a caso dá p de 0,25 e de 0,06 (p é a chance de uma diferença desse tamanho aparecer só por acaso), e o projeto só trata como fora do ruído o que fica abaixo de 0,05. A corrida 16 já tinha medido que entregar 5 verbetes no lugar de 3 a todos os casos ganha 5 casos e perde 8.
- **Por que importa:** Cada segundo passe é uma inferência a mais, de cerca de 68 s, no tempo até o resultado de um em cada três casos, e os 72 casos não conseguem mostrar o ganho fora do ruído. O que os dados apontam como gargalo é a primeira busca, a que escolhe os três verbetes entregues ao modelo: 12 dos 16 erros não tinham o verbete da causa certa entre os três.
- **Opções:**
  - (a) Não implementar nem medir agora: fica no TCC como limitação declarada e trabalho futuro, com a conta do teto. O caso em que um sinal acende continua indo à pessoa, como hoje.
  - (b) Rodar o experimento em texto: as 24 inferências do segundo passe, cerca de 27 minutos de máquina mais a ponte da versão do Ollama (a medida que confirma que a versão nova do Ollama não mudou os resultados), com a regra de escolha fixada antes e código novo fora do agente, como na corrida 25. O resultado não tem como sair do ruído, mas mostraria quantas respostas certas o segundo passe estraga.
  - (c) No lugar do segundo passe, melhorar a primeira busca depois da Fase 5: sinais em código para as causas de tradução, em que o verbete certo ficou entre a 7ª e a 16ª posição nos quatro erros sem ele na corrida 24. Muda o que o modelo lê em parte dos casos e pede medir de novo.
- **Recomendação:** (a), com a (c) declarada como o trabalho futuro: ela melhora todos os casos sem chamada a mais.
- **Decisão:** (b), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 120): "Experimento em texto". A recomendação era a (a). O experimento do segundo passe é a corrida 26: as inferências dos casos em que um sinal acende, com a regra de escolha fixada antes e código novo fora do agente; falta prepará-la (código, testes e lançador) antes de o Eric rodar. A melhora da primeira busca, opção (c), continua como trabalho futuro. Resultado, registrado em 16/11/2026: a corrida 26 rodou na noite de 11 para 12/11/2026 e ficou dentro do ruído, contra o segundo passe. Nos 24 casos com sinal, a segunda resposta consertaria 2 dos 10 erros e estragaria 6 dos 14 acertos; pela regra de escolha, o agente iria de 56 a 54 acertos em 72 (p = 0,625). Pela regra fixada antes da corrida, o agente não muda; a leitura está no roadmap, §2.24.

<!-- ! Alteração de IA - Revisar: (16/11/2026) o campo Decisão da ficha 67 ganhou no fim o resultado da corrida 27, com os números lidos por script do JSON da leitura.
     ! Motivo: a ficha dizia que a corrida estava por preparar ou à espera de rodar; ela rodou na noite de 11 para 12/11/2026, e quem lê a ficha no painel precisa saber no que deu. A ficha continua fechada na mesma data, porque a decisão do Eric não mudou. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, tarde) o resultado da ficha 67 passou a trazer a terceira leitura, a parcela correta, com os números lidos por script de `analista.json`.
     ! Motivo: o texto dizia que a parcela correta esperava a revisão às cegas; a revisão foi gravada em 16/11/2026 (decisão 129). -->
### 67. O analista de documentação: a proposta de desenho vale como base, e quando ela entra?
- **Estado:** fechada em 10/11/2026
- **Quem decide:** Eric
- **Aberta em:** 10/11/2026
- **O que é:** A terceira ideia (separar o módulo de análise, que só diagnostica, de um analista de documentação, que recebe o caso já decidido por uma pessoa e só então propõe mudanças nos verbetes) ganhou uma [proposta de desenho](5-metodo-e-ferramental/proposta-analista-de-documentacao.md). O que a pesquisa sustenta (levantamento §6.16.6 e §6.16.7): escrever na biblioteca depois da tarefa, em segundo plano e em lote; receber o rótulo de certo ou errado (sem o rótulo verdadeiro, um dos sistemas medidos cai); juntar as edições em código; medir antes de aceitar; e deixar a aprovação com uma pessoa. O que ela não sustenta: que o mesmo modelo, sem treino, escreva melhor só por ser chamado em separado. Os dados da corrida 20 que a proposta usa: de 92 propostas, 20 passaram nos filtros em código (as regras que recusam uma proposta sem chamar o modelo: por exemplo, a que repete o que o verbete já diz, ou a que cita uma fonte que não confere com o código das cobaias), e a revisão humana julgou 2 corretas, 9 parciais e 9 erradas; 76 das 92 começam por verbo de instrução ("Adicionar...", "Corrigir..."), 18 das 20 que passaram também, e nenhum filtro de hoje olha a forma; a regra do lote (R5: o lote só entra se, nos 36 casos inéditos, os casos que passam a acertar não forem menos que os que passam a errar) aceitou com 0 casos ganhos e 0 perdidos. A proposta: chamar o analista só quando uma pessoa já decidiu sobre o relatório e há lacuna na documentação (a pessoa informou outra causa, ou nenhum verbete entregue tratava da causa respondida); trocar o relatório inteiro por uma ficha curta do caso (cerca de 1,6 minuto por chamada, contra 2,6 hoje e 4,6 com o relatório inteiro); uma proposta por caso; dois filtros novos (o que recusa texto escrito como instrução, e os filtros de texto do pacote Q2, que medem se a frase ficou longa ou rebuscada demais); dois portões por edição, que são testes que a edição tem de passar antes de entrar: o da busca, sem modelo, que refaz a busca dos casos com gabarito (a causa certa conhecida) com a edição aplicada e recusa a que tira o verbete da causa certa de algum caso, e o do diagnóstico, que refaz o diagnóstico dos casos que leriam a edição; a espera para o que não tem efeito medido; e a limpeza por sinais em código e decisão de pessoa. O portão da busca, aplicado sem modelo às 20 edições do lote da corrida 20 em 126 casos com gabarito, mostrou o verbete da causa certa saindo dos três entregues 7 vezes e entrando 4.
- **Por que importa:** Criar, corrigir ou limpar verbetes muda o que o modelo lê: conflita com a decisão 103 (os verbetes da biblioteca de produção não mudam; o que a pessoa lê sai de uma camada de leitura à parte) e pede medir de novo pela decisão 69 (o padrão do agente é o modelo com a biblioteca que ele mesmo escreveu, medidos como um par). Implementar antes da Fase 5 sai do plano aprovado (decisão 105) e repete as corridas de calibração, de tela e dos cenários. E a decisão da pessoa, de que o desenho depende, vem do hub (a tela em que uma pessoa revisa os relatórios, pacote Q6 do plano), que é de depois da Fase 5. O resultado da corrida 25 diz quanto pesam as notas que já estão na biblioteca.
- **Opções:**
  - (a) Aprovar a proposta como base de desenho para depois da Fase 5, junto do hub. Antes disso, só a medida M1: os filtros e o portão novos aplicados às 92 propostas da corrida 20, sem modelo e sem mudar o agente.
  - (b) Além da (a), rodar antes da Fase 5 o experimento em texto M2: o analista com a ficha curta nos 54 casos de aprendizado da corrida 20, com o gabarito no lugar da decisão da pessoa. São 54 inferências, cerca de 86 minutos de máquina, mais a revisão humana das propostas. Código novo fora do agente; o agente não muda.
  - (c) Implementar os dois momentos antes da Fase 5, como fase intermediária: a Fase 5 mede o agente novo, e as corridas de calibração, de tela e dos cenários se repetem.
  - (d) Não seguir com a ideia: fica no TCC como trabalho futuro, com a pesquisa.
- **Recomendação:** (a). O desenho depende da decisão de uma pessoa sobre o relatório, que só existe com o hub, e a medida M1 já diz, sem máquina, quanto os portões novos barrariam. A (b) vale se você quiser saber antes da Fase 5 se a entrada própria muda a qualidade do que o modelo escreve. Se a corrida 25 mostrar que as notas de hoje atrapalham o diagnóstico, a limpeza delas vira uma ficha à parte.
- **Decisão:** (b), pelo Eric em 10/11/2026, no quadro da sessão principal (decisão 121): "Base mais experimento". A recomendação era a (a). A proposta vale como base de desenho para depois da Fase 5, junto do hub; antes da Fase 5 rodam a medida M1, sem modelo, e o experimento em texto M2, a corrida 27, com 54 inferências e a revisão humana das propostas; falta prepará-los antes de o Eric rodar. O agente não muda. Resultado, registrado em 16/11/2026: a corrida 27 rodou em 12/11/2026 e deu 34 propostas em 54 casos, com 0 abstenções. A forma do texto sai do ruído (14 de 15 propostas com texto afirmam um fato, contra 6 de 92 na corrida 20), e 8 propostas passam nos filtros de hoje (na corrida 20, 20 de 92). A parcela correta, pela revisão às cegas da ficha 69, feita em 16/11/2026 por um analista de QA (decisão 129): 3 de 8 propostas julgadas corretas, contra 1 de 20 na corrida 20 pelo mesmo revisor (p = 0,0581), dentro do ruído. O agente não muda; a leitura está no roadmap, §2.25.

## Abertas pela preparação da corrida 27 (11/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 68 e 69 (11/11/2026, sessão que preparou as corridas 26 e 27 e a medida M1): o prompt do analista de documentação, que o Eric aprova antes de a corrida 27 rodar, e quem faz a revisão humana às cegas das propostas. Os números vêm de `resultados_alvo/fase4/analista_previa.json`, gerado por `experimento_analista.py --previa`: campos `prompt.hash_das_instrucoes`, `prompt.instrucoes` (o tamanho em caracteres), `prompt.instrucoes_tokens`, `resumo.ficha_tokens_mediana`, `resumo.ficha_tokens_maximo`, `resumo.orcamento_da_ficha`, `resumo.prompt_tokens_mediana`, `resumo.prompt_tokens_da_proposta_de_hoje`, `resumo.casos`, `resumo.seriam_chamados`, `resumo.sem_lacuna`, `resumo.inferencias`, `resumo.minutos_estimados`, `resumo.biblioteca`, `corrida_20.propostas`, `corrida_20.passaram_nos_filtros` e `corrida_20.por_veredito`.
     ! Motivo: a tarefa da corrida 27 pede que o prompt novo seja mostrado ao Eric numa ficha antes de a corrida ser dada por pronta, e diz que quem revisa as propostas é pergunta para ele: nenhum nome ou papel entra no registro sem a resposta dele. -->
<!-- ! Alteração de IA - Revisar: (11/11/2026) a ficha 68 passou a fechada, com a resposta do Eric no campo Decisão (decisão 122).
     ! Motivo: ele respondeu no quadro da sessão que o prompt roda como está; a ficha aberta diria ao painel que a corrida 27 ainda espera a aprovação. -->
### 68. O prompt do analista de documentação (corrida 27): roda como está, ou muda antes?
- **Estado:** fechada em 11/11/2026
- **Quem decide:** Eric
- **Aberta em:** 11/11/2026
- **O que é:** A corrida 27 (a medida M2 da ficha 67) chama o modelo num papel novo, o de analista de documentação, e para isso tem um prompt próprio, escrito a partir das seções 4.3 e 4.4 da [proposta de desenho](5-metodo-e-ferramental/proposta-analista-de-documentacao.md). O prompt do diagnóstico não foi tocado. A parte fixa (as instruções) tem 1898 caracteres, cerca de 608 tokens, e está congelada com o hash `cbc4505b3c2052f1`, gravado em cada registro da corrida. O texto inteiro, com o prompt completo de um caso, está em `resultados_alvo/fase4/analista_previa.md` e na aba "Analista de documentação" do painel (bloco recolhido "M2: as instruções do analista"). O que ele pede: uma saída só, entre sinal de busca (palavras-chave ou sintomas novos para a busca achar o verbete), nota (uma frase que afirma um fato sobre o sistema), retificação (um trecho errado do verbete e a frase certa) e "nenhuma"; o texto escrito como vai ficar no verbete, nunca como pedido ("Adicionar", "Corrigir"); e o motivo, dizendo que dado da ficha mostrou a lacuna. Depois das instruções vêm o verbete da causa certa e a ficha curta do caso, montada por código a partir da trilha da corrida 20: a requisição, o status, o sintoma, a diferença medida contra o contrato, o que a busca entregou e em que posição ficou o verbete da causa certa, a resposta do agente, as conferências que não conferiram e, no lugar da decisão da pessoa, o gabarito (a causa certa conhecida do caso). A ficha tem 289,5 tokens na mediana e 388 na maior, dentro do orçamento de 400; o pedido inteiro tem 1146,5 na mediana, contra 2358 da proposta de edição de hoje. Cinco pontos que a proposta não fixava e que foram fechados no prompt e na corrida: (1) o modelo é chamado nos 54 casos, e não só nos 18 em que o desenho o chamaria, porque a medida pede a abstenção, e ela só se mede onde não há o que acrescentar (são 34 casos sem lacuna); (2) as instruções trazem uma frase de exemplo da forma pedida, de outro sistema ("O serviço de e-mail responde 202 antes de entregar a mensagem."), e a leitura conta quantas respostas a copiam; (3) a edição entra sempre no verbete da causa certa, sem verbete novo, como a proposta manda; (4) a biblioteca lida é a de antes do lote da corrida 20 (`1fca10f1a6f6`), a mesma que a corrida 20 leu, e os verbetes dela já trazem notas em forma de instrução que o modelo escreveu na Fase 3; (5) a linha da decisão de quem revisou leva só "aceito" ou "recusado" e a causa certa, sem comentário, porque o gabarito não comenta.
- **Por que importa:** O prompt é o que a corrida mede. Depois de rodar, mudar uma palavra dele muda o hash e pede as 54 inferências de novo, cerca de 83 minutos. A comparação com a corrida 20 só vale para este texto: se a frase de exemplo ou a lista de verbos proibidos induzirem a forma, a leitura da forma do texto mede o prompt. É isso que a M2 pergunta (se a entrada própria muda o que o modelo escreve), mas convém você ler o texto antes.
- **Opções:**
  - (a) Rodar com o prompt como está.
  - (b) Tirar a frase de exemplo das instruções antes de rodar: o modelo fica só com a regra em palavras ("escrita como afirmação sobre o sistema"). O hash muda e a prévia é regerada, sem máquina.
  - (c) Mudar outro ponto do texto que você indicar (as saídas, os limites de tamanho, o que entra na ficha). O ajuste é feito, a prévia é regerada, e a corrida só roda depois.
- **Recomendação:** (a). O exemplo é de outro sistema, de modo que copiá-lo não ajuda a passar nos filtros, e a leitura conta as cópias. Sem o exemplo, o único modelo de forma que ele vê são as notas dos verbetes, que estão em forma de instrução.
- **Decisão:** (a), pelo Eric em 11/11/2026, no quadro da sessão que preparou as corridas 26 e 27 (decisão 122): "Sim, como está". A corrida 27 roda com as instruções como estão (hash `cbc4505b3c2052f1`); a prévia e os testes não mudam, e a corrida está pronta para ele lançar, sozinha ou pela fila `rodar_fila_pre_fase5.ps1`. Quem revisa as propostas às cegas continua em aberto (ficha 69).

<!-- ! Alteração de IA - Revisar: (11/11/2026) a ficha 69 passou a fechada, com a resposta do Eric no campo Decisão (decisão 123).
     ! Motivo: ele respondeu no quadro da sessão que ele mesmo revisa as propostas; a ficha aberta diria ao painel que ainda falta dizer quem revisa. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, tarde) o campo Decisão da ficha 69 ganhou no fim quem de fato revisou e o resultado, com os números lidos por script de `analista.json`.
     ! Motivo: a ficha dizia que o Eric revisaria; ele declarou no quadro que quem respondeu foi o analista de QA (decisão 129, que revê a 123). A ficha continua fechada: a pergunta dela está respondida, só que pela opção (b). -->
### 69. Quem revisa as propostas da corrida 27 às cegas?
- **Estado:** fechada em 11/11/2026
- **Quem decide:** Eric
- **Aberta em:** 11/11/2026
- **O que é:** A medida M2 pede "a mesma revisão humana, às cegas": depois da corrida 27, as propostas que passarem nos filtros de hoje (o validador da Fase 3 e os filtros da Fase 4, os mesmos que escolheram o que foi revisado na corrida 20) recebem de uma pessoa o veredito Correta, Parcial ou Errada, sem ela saber de qual corrida veio cada uma. Revisão às cegas só existe com as duas origens juntas: por isso a ferramenta mistura as propostas da corrida 27 com as 20 edições da corrida 20 que já foram revisadas, em ordem embaralhada com semente fixa, e a mesma pessoa julga as duas. A origem de cada item fica num arquivo à parte (`revisao_as_cegas_chave.json`), que quem revisa não abre. A ferramenta é `ferramentas/revisao_propostas.py`: `--gerar` monta a página (uma proposta por vez, com o verbete de destino, a ficha do caso, os três vereditos e um comentário opcional, no molde da sessão de revisão e da curadoria das leituras) e a planilha em Markdown, para quem preferir; `--gravar` passa as respostas para a pasta da corrida e não tem nome padrão: só grava com `--quem`, e esse campo só é preenchido com o que você disser. A revisão do lote da corrida 20 (2 corretas, 9 parciais e 9 erradas) foi a pré-revisão do Claude, aprovada por você sem mudança em 04/11/2026 (`revisao_do_lote.md` e relatório da Fase 4, seção 7). A cegueira tem um limite, que a leitura declara: o tipo "verbete novo" só existe na corrida 20, e o jeito de escrever pode denunciar a origem.
- **Por que importa:** O critério de Correta é "verdade sobre o sistema", e conferir isso pede conhecer o código das cobaias. Quem revisa também define o que o TCC pode afirmar: a leitura da parcela correta compara os vereditos de uma mesma pessoa nas duas corridas, e o nome ou o papel dela entra no registro (`revisao_as_cegas.json`, campo `quem`) e no texto. Entram na revisão as propostas da corrida 27 que passarem nos filtros (no máximo 54; na corrida 20 foram 20 de 92) mais as 20 da corrida 20.
- **Opções:**
  - (a) Você revisa, na página ou na planilha. Conhece as cobaias e julga as duas corridas sem saber a origem.
  - (b) O analista de QA da empresa revisa, como na sessão de revisão dos relatórios, e você repassa as respostas. É um leitor de fora do projeto, mas não conhece o código das cobaias: o veredito dele mede mais a clareza e a plausibilidade da frase do que a verdade dela.
  - (c) O método da revisão do lote: uma sessão nova do Claude adianta os vereditos lendo só a planilha às cegas e o código das cobaias, instruída a não abrir o arquivo da origem (não há trava técnica, e isso fica declarado), e você aprova ou muda. É o mais barato para você e o mais parecido com o que foi feito na corrida 20, mas o registro tem de dizer que não é a revisão de uma pessoa lendo sozinha.
  - (d) Outra pessoa que você indicar.
- **Recomendação:** (a). O critério pede conhecer o que o código faz, e a ordem embaralhada protege a comparação. Se o tempo não der, a (c), com a limitação declarada como na Fase 4 (decisão 87). Se preferir julgar só as propostas novas, `--gerar --sem-a-corrida-20` tira as 20 da corrida 20; aí a comparação usa a revisão do lote e deixa de ser às cegas.
- **Decisão:** (a), pelo Eric em 11/11/2026, no quadro da sessão que preparou as corridas 26 e 27 (decisão 123): "Eu reviso". Depois da corrida 27, `revisao_propostas.py --gerar` monta a página e a planilha com as propostas dela e as 20 edições da corrida 20 misturadas, sem a origem; ele julga as duas, e `--gravar --quem` registra na pasta da corrida quem de fato respondeu. A leitura da parcela correta sai depois disso, por `avaliar_fase4.py --analista`. Em 16/11/2026 a revisão foi feita pelo analista de QA da empresa, e não pelo Eric: valeu a opção (b), com o limite que ela descreve, e ele julgou só pelo que a página mostra (decisão 129, pela declaração do Eric no quadro). Resultado: 3 de 8 propostas da corrida 27 julgadas corretas, contra 1 de 20 na corrida 20 pelo mesmo revisor (p = 0,0581), dentro do ruído.

## Abertas pelas duas ferramentas para o trabalho com o Claude (11/11/2026)

<!-- ! Alteração de IA - Revisar: bloco novo (11/11/2026) com as fichas 70 e 71, uma para cada repositório que o Eric trouxe para o trabalho com o Claude: o `visual-explainer` e o `billion-context`.
     ! Motivo: o Eric pediu, em 11/11/2026, para aplicar os dois no uso do Claude e para estudar o primeiro para os relatórios do hub. Toda ferramenta que entra no fluxo de trabalho passa por decisão registrada (regra de permanência, decisão 49), e o que é avaliado e descartado fica com o motivo. O que está descrito em cada ficha foi lido no README de cada repositório e na API do GitHub em 11/11/2026; nada foi instalado nem configurado. -->

<!-- ! Alteração de IA - Revisar: fichas 70 e 71 fechadas em 11/11/2026, com a resposta que o Eric deu no quadro (decisões 126 e 127): o Estado e a Decisão de cada uma.
     ! Motivo: ele respondeu as duas no mesmo dia em que foram abertas; o resto do texto das fichas fica como estava, porque é o que ele leu ao decidir. -->

### 70. O visual-explainer entra no trabalho com o Claude, e vira estudo para os relatórios do hub?
- **Estado:** fechada em 11/11/2026
- **Quem decide:** Eric
- **Aberta em:** 11/11/2026
- **O que é:** O `visual-explainer` (https://github.com/nicobailon/visual-explainer, licença MIT) é um plugin do Claude Code: instruções e moldes com que o Claude monta uma página HTML para explicar o que no terminal ficaria ilegível, como um plano, a revisão de um conjunto de mudanças, a comparação de duas opções ou um diagrama. Ele acrescenta comandos como `/visual-explainer:generate-web-diagram`, `/visual-explainer:diff-review`, `/visual-explainer:plan-review` e `/visual-explainer:project-recap`, e grava as páginas em `~/.agent/diagrams/`, fora do repositório. O README dele não cita gancho nenhum: a página só é feita quando alguém pede. O Eric pediu duas coisas: usá-lo no trabalho com o Claude e estudar se ele serve para os relatórios do hub.
- **Por que importa:** São dois usos diferentes. Para explicar algo ao grupo durante uma sessão, o plugin ajuda sem tocar no projeto. Para os relatórios do agente e para o hub, quem escreve não pode ser ele: o relatório por caso, a árvore de decisão e o painel saem de código, a partir dos registros gravados, porque nenhum número do projeto é digitado à mão, e uma página que o modelo escreve a cada pedido não sai igual duas vezes nem tem teste. O que pode servir ao hub são os moldes e as ideias de apresentação, e isso é estudo, não instalação. A instalação é do grupo: plugin se instala num terminal `claude` interativo, e o Claude não instala código de terceiros por conta própria.
- **Opções:**
  - (a) Instalar agora e registrar o estudo. O grupo roda, num terminal `claude` interativo, `/plugin marketplace add nicobailon/visual-explainer` e depois `/plugin install visual-explainer@visual-explainer-marketplace`. O Claude passa a usar o plugin só para explicar coisas na sessão (planos, mudanças, comparações), nunca para um entregável do projeto, e o estudo de viabilidade para o hub entra no pacote Q6 da Pós-Fase 4. Vale a regra de permanência da decisão 49: se depois de algumas sessões não tiver sido usado, sai.
  - (b) Só o estudo. Nada é instalado agora; o pacote Q6 lê os moldes do repositório e diz o que aproveitar na tela de revisão do hub.
  - (c) Não entra: nem instalação, nem estudo.
- **Recomendação:** (a). O plugin não muda nada no projeto e não roda sozinho, e o estudo sai barato porque o Q6 já vai desenhar a tela de revisão. O limite fica escrito: relatório e painel continuam saindo de código.
- **Decisão:** (a), pelo Eric em 11/11/2026, no quadro (decisão 126): "Instalar e estudar". O plugin entra no trabalho com o Claude só para explicar coisas na sessão (planos, mudanças, comparações), nunca para um entregável do projeto; o estudo de viabilidade para os relatórios do hub entra no pacote Q6; e vale a regra de permanência da decisão 49. A instalação é do Eric. Nesta máquina o comando `claude` não está no caminho de execução: os dois comandos saem pelo executável da extensão do VS Code (`%USERPROFILE%\.vscode\extensions\anthropic.claude-code-<versão>-win32-x64\resources\native-binary\claude.exe`), como `claude.exe plugin marketplace add nicobailon/visual-explainer` e depois `claude.exe plugin install visual-explainer@visual-explainer-marketplace`. Na hora do registro o plugin ainda não estava instalado.

### 71. O billion-context entra no trabalho com o Claude?
- **Estado:** fechada em 11/11/2026
- **Quem decide:** Eric
- **Aberta em:** 11/11/2026
- **O que é:** O `billion-context` (https://github.com/ranxianglei/billion-context) é um programa que fica entre o Claude Code e a API do modelo: todo pedido passa por ele, que comprime o histórico da conversa para uma sessão durar semanas sem estourar a janela de contexto (o quanto de texto o modelo lê de uma vez). Pelo README dele, lido em 11/11/2026: instala-se com `npm install -g billion-context` e `bili plugin install claude`; nesse modo ele grava um bloco de configuração no Claude Code, com um gancho de início de sessão, outro de início de subagente e a compactação automática desligada (`DISABLE_AUTO_COMPACT=1`); ouve na porta 8787 da própria máquina; confere se há versão nova no npm ao iniciar e a cada três minutos, e a instala; guarda o estado das sessões em `~/.local/share/billion-context/`; pede Node 22 ou mais novo; tem licença MIT com uma cláusula a mais, de atribuição; e se descreve como "Early", com "rough edges". O repositório tinha 1047 issues abertas nessa data (API do GitHub).
- **Por que importa:** Três pontos pesam neste projeto. Primeiro, o trabalho é feito no aplicativo de desktop do Claude, e o README declara, como limitação conhecida (issue 2290), que as sessões do aplicativo não passam pelo programa; o bloco de configuração que desliga a compactação automática continua valendo, então a sessão ficaria sem a compactação do aplicativo e sem a do programa. Segundo, o README diz que o Controle Remoto some da lista de comandos enquanto o programa roteia o tráfego, e o Eric acompanha as sessões pelo Controle Remoto. Terceiro, é um programa de terceiros no caminho de tudo o que a sessão envia e recebe, e que se atualiza sozinho a cada poucos minutos: o que roda hoje não é o que foi lido ontem. Por esse terceiro ponto o Claude não instala nem configura essa ferramenta: mudar o endereço para onde a sessão manda os dados é decisão e ato do grupo.
- **Opções:**
  - (a) Não entra. Fica registrado como avaliado e descartado, com os motivos acima. A economia de contexto continua pelas regras que o projeto já tem: busca e contagem em script local, `/clear` entre pacotes e subagentes no trabalho mecânico.
  - (b) Teste isolado, feito pelo grupo: num terminal `claude` fora do aplicativo, numa pasta que não seja este repositório, com a atualização automática desligada (`ACP_AUTO_UPDATE=0`), medindo antes e depois com `python ferramentas/medir_tokens.py`. Só depois disso se decide.
  - (c) Adiar: olhar de novo quando o projeto tiver versão estável e a limitação do aplicativo de desktop estiver resolvida.
- **Recomendação:** (a). No aplicativo de desktop a ferramenta não age e ainda deixaria a sessão sem compactação, e pôr um programa que se atualiza sozinho no caminho de todas as conversas não compensa para o que falta do TCC.
- **Decisão:** (a), pelo Eric em 11/11/2026, no quadro (decisão 127): "Não entra". O `billion-context` fica registrado como avaliado e descartado, pelos três motivos desta ficha; nada foi instalado nem configurado. A economia de contexto continua pelas regras que o projeto já tem.

## Abertas pelo plano da Fase 5 (16/11/2026)

<!-- ! Alteração de IA - Revisar: bloco novo (16/11/2026) com as fichas 72 a 75, as quatro escolhas que o plano da Fase 5 (`claude-memoria/plano-fase-5.md`) deixa para o Eric: quem faz a linha de base manual, a versão 2 do protocolo da sessão, a regra da comparação e a aprovação do plano.
     ! Motivo: o Eric pediu em 16/11/2026 para começar a Fase 5, e o rito das fases pede o plano aprovado antes de qualquer código ou corrida; ele decide pelo painel e pelo quadro de perguntas, que leem estas fichas. Os números citados vêm da leitura da corrida 21d (`resultados_alvo/fase4/cenarios_v4.json`) e da linha FIM do `fase4.log` dela, lidos por script; os valores de p vêm de `avaliar.mcnemar_exato`. Nenhum código da fase foi escrito e nenhuma corrida rodou. -->
<!-- ! Alteração de IA - Revisar: fichas 72 a 75 fechadas em 16/11/2026, com a resposta que o Eric deu no quadro (decisões 130 a 133): o Estado e a Decisão de cada uma.
     ! Motivo: ele respondeu as quatro no mesmo dia em que foram abertas, todas pela opção (a); o resto do texto das fichas fica como estava, porque é o que ele leu ao decidir. Por isso a ficha 75 ainda cita o rascunho pelo nome antigo, `plano-fase-5.md`: o arquivo passou a `claude-memoria/plano-aprovado-fase-5.md`, como a Decisão dela diz. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, à noite) a Decisão da ficha 72 passou a dizer quem são os três integrantes da linha de base manual (os nomes saíram deste arquivo em 25/11/2026, decisão 154).
     ! Motivo: o Eric disse os três na sessão do plano, depois de aprovar; a Decisão dizia que os nomes ficavam por dizer. As datas das sessões continuam em aberto, e um dos três é o autor do site legado, o que o plano manda registrar no perfil dele. -->

### 72. Quem faz a linha de base manual da Fase 5, onde e até quando?
- **Estado:** fechada em 16/11/2026
- **Quem decide:** Eric
- **Aberta em:** 16/11/2026
- **O que é:** A Fase 5 compara o agente com pessoas: os mesmos dez cenários de falha resolvidos à mão, com o tempo medido. É a linha de base manual. A decisão 79 (ficha 36) fixou três integrantes do grupo, cada um nos dez cenários. O protocolo (`Documentacao/memorial/5-metodo-e-ferramental/protocolo-linha-de-base-manual.md`) diz que quem conhece a lista dos cenários e as respostas conduz a sessão e não resolve, e esse é o seu caso. Cada sessão leva cerca de duas horas, com uma pessoa por vez: os dez cenários têm limite de 10 minutos cada, e a ferramenta da sessão (`linha_de_base_manual.py`) liga a falha nas cobaias e abre o mesmo navegador que o agente usa. Falta dizer quem são os três, onde fazem e até que dia.
- **Por que importa:** É a única parte da fase que depende de pessoas, e as reuniões com o orientador vão até 02/12/2026. Para a leitura sair em 25/11, as três sessões precisam acontecer até 24/11. Quem já leu a lista dos dez cenários (ela está no painel, no README e no protocolo) sabe a resposta antes de começar, e o tempo dessa pessoa não serve de comparação. O autor do site legado conhece o HTML das quatro páginas dos cenários de localizador (o endereço que o teste usa para achar um elemento da página).
- **Opções:**
  - (a) Três integrantes do grupo que ainda não leram a lista dos cenários, um por vez, na máquina-alvo, com você de facilitador, entre 19 e 24/11/2026. Presencial, ou a pessoa controlando a máquina-alvo por compartilhamento de tela, com você ao lado da máquina.
  - (b) Cada integrante na própria máquina, com o ambiente instalado pelo `install.py`, e você conduzindo por chamada. Não depende de juntar ninguém, mas cada máquina precisa subir as cobaias e o mesmo navegador, e a ferramenta que grava o tempo roda fora do seu controle.
  - (c) Dois integrantes do grupo e uma pessoa de fora, por exemplo o analista de QA que revisou os relatórios, se não houver três integrantes disponíveis. Sai do que o projeto ABNT diz ("integrantes do grupo") e entra declarado como desvio.
- **Recomendação:** (a). A falha é armada pelo mesmo código e no mesmo navegador do agente, e a ferramenta que mede o tempo fica na máquina que você controla. Na resposta, diga quem são os três e as datas; se um deles for o autor do site legado, o perfil dele registra isso.
- **Decisão:** (a), pelo Eric em 16/11/2026, no quadro (decisão 130): "Três do grupo, máquina-alvo". Três integrantes do grupo que ainda não leram a lista dos cenários, um por vez, na máquina-alvo, com o Eric de facilitador, entre 19 e 24/11/2026. A resposta no quadro não trouxe os nomes nem as datas. No mesmo dia, depois da aprovação do plano, ele disse quem são os três. Um deles é o autor do site legado e conhece o HTML das quatro páginas dos cenários de localizador: participa, e o perfil dele registra isso, como o plano prevê (seção 4.1). Qual dos três é o integrante 1, o 2 e o 3 da planilha não fica gravado com o nome. As datas das sessões ficam por dizer antes do pacote F4, e na hora de cada sessão o perfil do integrante é gravado, com a pergunta sobre o que ele já leu da lista dos cenários.

### 73. O protocolo da sessão com as pessoas ganha uma versão 2 antes de as sessões serem marcadas?
- **Estado:** fechada em 16/11/2026
- **Quem decide:** Eric
- **Aberta em:** 16/11/2026
- **O que é:** O protocolo da linha de base manual é a versão 1, de 04/11/2026. Relendo o protocolo e o código em 16/11/2026, três pontos ficaram de fora. Primeiro, é o facilitador quem copia para a planilha a hora de início e de fim de cada cenário: 60 horários digitados à mão, enquanto o tempo do agente sai do relógio da máquina. Segundo, a pessoa entra no primeiro cenário medido sem nunca ter visto o material nem a forma da resposta. Terceiro, nos cenários de contrato (a resposta da API fora do combinado) ela recebe só os nomes das 23 causas, sem a explicação de cada uma, e ninguém pergunta antes o que ela já sabe ou já leu. O próprio protocolo diz que ele pode mudar antes de a sessão ser marcada; depois, vale igual para os três.
- **Por que importa:** O que a sessão mede é o tempo de uma pessoa para achar a causa ou o localizador. Com os três pontos como estão, entram no tempo o erro de cópia do facilitador, a surpresa do primeiro cenário e a pessoa adivinhando o que um nome como `chave_de_juncao_divergente` quer dizer. E sem as perguntas de antes não dá para dizer no TCC quem eram os integrantes.
- **Opções:**
  - (a) Versão 2 com as três mudanças. A ferramenta grava a hora de cada evento num registro da sessão e preenche a planilha (comandos novos `entregar` e `planilha` em `linha_de_base_manual.py`), com um cronômetro de celular e uma folha de papel de reserva. Antes dos dez cenários, um treino sem cronômetro: um cenário de contrato fora dos dez (`latency`, o que saiu da lista pela troca da ficha 36) e um exercício de localizador numa página que não está nos cenários medidos. A pessoa recebe a explicação de uma linha de cada causa (a do Apêndice A do documento do TCC) e responde três perguntas de perfil. O limite continua em 10 minutos por cenário. Custa uma sessão de código com testes, sem modelo.
  - (b) Só a primeira mudança: o tempo gravado pela ferramenta. Sem treino e sem a explicação das causas.
  - (c) Fica a versão 1: tempo anotado à mão, sem treino, só os nomes das causas.
- **Recomendação:** (a). As três mudanças tiram do tempo da pessoa o que não é reparo, e a ferramenta gravando o tempo cumpre a regra do projeto de nenhum número digitado à mão.
- **Decisão:** (a), pelo Eric em 16/11/2026, no quadro (decisão 131): "Versão 2 completa". O protocolo passa à versão 2 com as três mudanças, no pacote F2 do plano da Fase 5, com os testes escritos antes; o limite continua em 10 minutos por cenário. Até o pacote F2 sair, o arquivo do protocolo continua sendo a versão 1.

### 74. Que regra diz se o agente foi mais rápido que as pessoas?
- **Estado:** fechada em 16/11/2026
- **Quem decide:** Eric
- **Aberta em:** 16/11/2026
- **O que é:** A Fase 5 termina numa comparação: o tempo do agente contra o tempo das pessoas, nos mesmos dez cenários. O agente roda cada cenário cinco vezes (50 execuções) e três pessoas resolvem cada cenário uma vez (30 tentativas). Antes de medir, é preciso fixar a conta que diz se a diferença é real ou se cabe na variação normal das medidas. O ponto delicado: as cinco repetições do agente no mesmo cenário saem quase iguais, porque o pedido ao modelo é o mesmo (na corrida 21b a causa respondida se repetiu nos dez cenários), então elas não valem como cinco medidas separadas.
- **Por que importa:** É o resultado central do TCC (projeto ABNT, seção 3.4). Uma conta que trata as 50 execuções como 50 medidas independentes dá uma margem de erro estreita demais e pode afirmar uma diferença que não se sustenta. E a regra tem de estar escrita antes da primeira medida, para ficar claro que não foi escolhida depois de ver os números.
- **Opções:**
  - (a) O cenário é a unidade. Cada cenário vira um par: o tempo médio do agente e o tempo médio das pessoas. A leitura só afirma que um lado é mais rápido quando duas coisas acontecem juntas: a margem de erro da diferença média (calculada sorteando de novo os dez cenários, 2000 vezes) não inclui o zero, e o teste dos sinais dá p abaixo de 0,05. O teste dos sinais conta em quantos cenários cada lado ganhou; é a mesma conta do teste de McNemar que o projeto já usa. Com dez cenários, isso pede nove ou dez na mesma direção. Separado por tipo (seis cenários de contrato, quatro de localizador) não há veredito, só os números lado a lado, porque seis e quatro cenários são poucos para o teste.
  - (b) Cada execução é a unidade, como a leitura do ensaio faz hoje: 50 medidas do agente contra 30 das pessoas. A margem fica mais estreita e o veredito sai mais fácil, mas conta como independentes as repetições do mesmo cenário.
  - (c) Sem veredito: só os números dos dois lados, com as margens, e o texto do TCC descreve sem afirmar que um lado é mais rápido.
- **Recomendação:** (a). É a conta mais difícil de contestar, usa só métodos que o projeto já usa e cita, e ainda dá veredito se a diferença for grande. A conta da opção (b) continua na tabela completa, como na leitura do ensaio, sem valer como veredito.
- **Decisão:** (a), pelo Eric em 16/11/2026, no quadro (decisão 132): "O cenário como unidade". Valem as regras L1 a L15 da seção 5 do plano aprovado (`claude-memoria/plano-aprovado-fase-5.md`), escritas em código e testadas no pacote F1, antes da noite do agente e da primeira sessão com pessoa.

### 75. O plano da Fase 5 está aprovado?
- **Estado:** fechada em 16/11/2026
- **Quem decide:** Eric
- **Aberta em:** 16/11/2026
- **O que é:** O plano está em `claude-memoria/plano-fase-5.md`. Em resumo: (1) a noite do agente, a corrida 28: os dez cenários com cinco repetições, entre 1,07 h e 1,12 h de máquina pela corrida 21d, e até cerca de duas horas se o Ollama tiver mudado de versão, porque aí roda antes a ponte (uma corrida curta que confere se a versão nova responde como a anterior); você lança com um comando só, `rodar_fase5.ps1`, que ainda vai ser escrito; (2) as três sessões da linha de base manual, com você de facilitador; (3) a leitura dos dois lados por script (`avaliar_fase5.py`, a escrever com os testes antes), com as regras fixadas antes de qualquer medida; (4) a aba nova no grupo "Fase 5" do painel, o relatório da fase e as seções do documento do TCC que recebem os números; (5) sete pacotes, de F0 a F6, com a leitura em 25/11/2026 e folga até a última reunião, em 02/12. O agente não muda: prompt, biblioteca e busca ficam como na corrida 21d, e o lançador confere isso antes de rodar.
- **Por que importa:** Pelo rito das fases, nenhum código e nenhuma corrida da fase começam antes do plano aprovado, e o texto aprovado fica congelado: o que mudar depois entra num anexo de desvios.
- **Opções:**
  - (a) Aprovo como está, com as respostas das fichas 72 a 74.
  - (b) Aprovo com mudanças: diga quais, e o plano é ajustado antes de ser congelado.
  - (c) Ainda não: quer discutir algum ponto antes.
- **Recomendação:** (a). O plano só usa o que a Fase 4 já deixou pronto e testado, e o calendário tem folga para uma sessão que atrase.
- **Decisão:** (a), pelo Eric em 16/11/2026, no quadro (decisão 133): "Aprovo como está". O texto foi congelado em `claude-memoria/plano-aprovado-fase-5.md` (o rascunho `plano-fase-5.md` passou a esse nome, sem mudança no texto do plano), com as respostas das fichas 72 a 74 no cabeçalho. A Fase 5 está aberta; os próximos pacotes são o F1 (a leitura e o lançador) e o F2 (o protocolo versão 2).

<!-- ! Alteração de IA - Revisar: ficha nova (16/11/2026, pacote F2 da Fase 5) sobre o texto das 23 explicações de uma linha que a folha do integrante traz na sessão da linha de base manual.
     ! Motivo: o plano aprovado da Fase 5 (seção 4.2) e a ficha 73 dizem que a explicação de cada causa é "a do Apêndice A do documento do TCC", mas o Apêndice A só tem os 23 nomes e a descrição das seis classes. As 23 linhas tiveram de ser escritas no pacote F2, e o que a pessoa lê durante o cenário pode deixá-la mais rápida ou mais lenta: o texto é escolha do Eric, e tem de estar fechado antes da primeira sessão. -->
<!-- ! Alteração de IA - Revisar: (16/11/2026, à noite) a ficha 76 foi fechada: o Estado e a Decisão passaram a dizer a resposta do Eric (opção a, decisão 134).
     ! Motivo: ele respondeu na sessão do pacote F2, pela recomendação; o painel mostra a ficha como aberta enquanto o Estado disser `aberta`, e o texto da folha precisa constar como fechado antes da primeira sessão com integrante. -->
### 76. As 23 explicações de uma linha que o integrante recebe ficam como foram escritas?
- **Estado:** fechada em 16/11/2026
- **Quem decide:** Eric
- **Aberta em:** 16/11/2026
- **O que é:** Na versão 2 do protocolo da linha de base manual, o integrante recebe uma folha com as 23 causas, cada uma com uma linha de explicação (ficha 73, decisão 131). O plano dizia que essa linha viria do Apêndice A do documento do TCC, mas o Apêndice A só traz os 23 nomes e a descrição das seis classes: a explicação causa a causa não existia fora da biblioteca do agente, que não pode ser entregue. As 23 linhas foram escritas no pacote F2, em `linha_de_base_manual.DEFINICAO_DAS_CAUSAS`. Para ler: `python linha_de_base_manual.py folha`, ou a seção 5 do protocolo (`Documentacao/memorial/5-metodo-e-ferramental/protocolo-linha-de-base-manual.md`). Cada linha diz só o que o nome da causa significa, sem citar campo, página ou a forma como a falha é armada nos cenários, e os exemplos são de fora das cobaias. Duas delas: `campo_renomeado` é "o valor vem, mas num campo com um nome diferente do que o contrato diz"; `escala_ou_unidade_errada` é "o número vem em outra escala ou unidade, como gramas no lugar de quilos".
- **Por que importa:** É o texto que as três pessoas leem durante os cenários de contrato (aqueles em que a resposta da API sai do combinado). Uma explicação que entregue a resposta deixa a pessoa mais rápida do que ela seria; uma explicação vaga faz o tempo medir a pessoa adivinhando. Depois da primeira sessão o texto não muda mais, porque os três têm de receber a mesma folha.
- **Opções:**
  - (a) Ficam as 23 linhas como estão, depois de você ler a folha. O Apêndice A do documento do TCC ganha a mesma coluna no pacote F6, para o texto do TCC e a folha dizerem a mesma coisa.
  - (b) Você pede a troca de linhas específicas antes da primeira sessão: o Claude troca no código, e a folha e o protocolo são regerados pelo comando.
  - (c) A folha leva só o que o Apêndice A tem hoje, os 23 nomes e a descrição das seis classes, sem a linha por causa. Volta parte do problema que a ficha 73 quis tirar.
- **Recomendação:** (a), depois de ler a folha. As linhas seguem o nome de cada causa e não dão dica do cenário: um teste (`testar_linha_de_base.py`) confere que nenhuma cita o nome de um cenário, de um modo de falha ou o campo usado nos cenários.
- **Decisão:** (a), pelo Eric em 16/11/2026, na caixa de resposta da sessão do pacote F2 (decisão 134): "Sim, opção (a)". Ficam as 23 linhas como estão em `linha_de_base_manual.DEFINICAO_DAS_CAUSAS`, e o Apêndice A do documento do TCC ganha a mesma coluna no pacote F6. O texto da folha fica fechado: depois da primeira sessão, trocar uma linha é desvio do protocolo.

<!-- ! Alteração de IA - Revisar: ficha nova (17/11/2026) sobre como o integrante avisa, na sessão pela página publicada, de uma falha do protocolo (equipamento que travou, interrupção de fora), e quem marca a linha como anulada.
     ! Motivo: a regra L14 do plano da Fase 5 só anula a medida de um cenário por falha do protocolo anotada na hora, e quem anotava era o facilitador (seção 8 do protocolo, marca `ANULADA`). Com a decisão 136 não há ninguém ao lado, e a seção 11 do protocolo, o tutorial e a página não dizem como a pessoa avisa. Sem a regra escrita antes das sessões, um cenário em que o computador travou entra como demora da pessoa, ou é tirado depois de o tempo ter sido visto. A sessão que adianta o texto do TCC achou a lacuna em 16/11 e avisou em 17/11; a escolha é do Eric. -->
<!-- ! Alteração de IA - Revisar: (17/11/2026) a ficha 77 foi fechada: o Estado e a Decisão passaram a dizer a resposta do Eric (opção a, decisão 137) e o que foi feito.
     ! Motivo: ele respondeu no quadro de perguntas no mesmo dia em que a ficha foi aberta; o painel mostra a ficha como aberta enquanto o Estado disser `aberta`, e a pergunta tinha de estar fechada antes da primeira sessão. O resto do texto fica como ele leu ao decidir. -->
### 77. Na sessão pela página, como o integrante avisa que o equipamento travou ou que foi interrompido?
- **Estado:** fechada em 17/11/2026
- **Quem decide:** Eric
- **Aberta em:** 17/11/2026
- **O que é:** O plano da Fase 5 (regra L14) diz que só uma falha do protocolo anotada na hora anula a medida de um cenário: máquina que travou, falha armada errado, interrupção de fora. Na forma presencial quem anota é o facilitador, que começa as observações da linha da planilha com `ANULADA` (seção 8 do protocolo, `avaliar_fase5.MARCA_ANULADA`). Desde a decisão 136 as sessões são feitas pela página publicada, sem ninguém ao lado, e a seção 11 do protocolo (`Documentacao/memorial/5-metodo-e-ferramental/protocolo-linha-de-base-manual.md`), o tutorial (`tutorial-do-integrante.md`) e a página (`sessao_pelo_artefato.py`) não dizem como a pessoa avisa de uma falha dessas, nem até quando: a página não tem campo para isso, e o registro da sessão só guarda as respostas e os horários. A falha armada errado deixou de acontecer na hora, porque o material foi capturado antes e é o mesmo para os três; sobram o equipamento que travou e a interrupção de fora, que só a própria pessoa vê. A seção 5.7 do documento do TCC já declara a lacuna numa frase, a acertar depois desta decisão. Em 17/11/2026 a ferramenta que lê o banco das páginas informou que as três estão compartilhadas com quem tem o link, e o banco de cada uma não tinha sessão gravada. Isso não prova que ninguém começou: pelo que a plataforma documenta (seção 11 do protocolo), quem entra só pelo link não grava no banco, e a sessão fica no navegador da pessoa até ela mandar o código do fim.
- **Por que importa:** Sem um caminho combinado, o cenário em que o computador travou entra na conta como se a pessoa tivesse demorado, ou é tirado depois, quando o tempo já foi visto, o que a regra L14 proíbe. São três pessoas e dez cenários por pessoa: uma linha contada errado pesa na média do cenário, que é a unidade da comparação (decisão 132). E o caminho tem de ser o mesmo para os três, então precisa estar fechado antes da primeira sessão.
- **Opções:**
  - (a) A página ganha uma pergunta no fim de cada cenário, depois que o tempo parou e antes de o próximo abrir: "Alguma coisa de fora atrapalhou este cenário?", com um campo de texto que pode ficar vazio. O aviso é gravado com a hora no registro da sessão, vem junto na importação (`python linha_de_base_manual.py importar`) e vai para as observações da linha da planilha. Quem anula é você, pelo motivo escrito e antes de ler os tempos: se for falha do protocolo, você começa as observações com `ANULADA`, como na forma presencial. O tutorial ganha um parágrafo com o que conta (o computador ou o navegador travou, a página não carregou, alguém interrompeu) e o que não conta (cenário difícil, tempo curto). As três páginas são regeradas e republicadas no mesmo endereço, com o teste escrito antes. Só serve se nenhum integrante tiver começado: os três têm de usar a mesma página.
  - (b) Só o combinado, sem campo: o tutorial e a seção 11 do protocolo passam a pedir que a pessoa anote a posição do cenário e o que aconteceu e avise você por mensagem assim que a sessão acabar, antes de ela ser importada; você escreve `ANULADA` na planilha. As páginas também são republicadas, porque o tutorial faz parte delas; se alguém já tiver começado, o mesmo pedido pode ser mandado por mensagem aos três.
  - (c) Fica como limitação declarada: na sessão pela página nenhuma linha é anulada, todo cenário aberto conta como foi medido, e a leitura da Fase 5 e a seção 5.7 do documento do TCC dizem isso. Nada é republicado.
- **Recomendação:** (a), se nenhum integrante abriu a página ainda; se algum já começou, (b), com o pedido mandado por mensagem aos três. No campo da página o aviso fica escrito pela própria pessoa, na hora, no mesmo registro da sessão, e não depende de ela lembrar depois. Nas duas, a decisão de anular continua sendo sua, pelo motivo e sem olhar o tempo, que é o que a regra L14 pede. O que nenhuma opção resolve, e a leitura declara: sem facilitador, ninguém confere se a interrupção aconteceu.
- **Decisão:** (a), pelo Eric em 17/11/2026, no quadro de perguntas da sessão do pacote F2 (decisão 137): "(a) Pergunta na página (Recomendado)". Sobre os endereços, que já tinham sido mandados: "Receberam, ninguém começou". Feito no mesmo dia, com o teste escrito antes do código: a tela do cenário fechado ganhou a pergunta "Alguma coisa de fora atrapalhou este cenário?"; o aviso é gravado com a hora no registro da sessão; o comando `importar` mostra cada aviso (a posição e o texto, sem tempo nenhum) e só grava a sessão com `--anular` e as posições que têm a linha anulada, ou `--anular nenhum`; o comando `planilha` copia o aviso para as observações, com `ANULADA` no começo quando a linha foi anulada. A decisão de anular ficou na importação, e não na planilha como a opção dizia, para ser gravada antes de qualquer tempo aparecer. O tutorial e a seção 11 do protocolo dizem a regra, e as três páginas foram republicadas nos mesmos endereços.

## Abertas pelo teste dos instaladores em máquina limpa (18/11/2026)

<!-- ! Alteração de IA - Revisar: bloco novo (18/11/2026) com as fichas 78 a 82, as cinco escolhas que o teste dos instaladores em máquina limpa deixa para o Eric: o caminho do macOS, a política de versão do Ollama e das outras ferramentas, a forma do instalador único, a matriz de sistemas (Windows 11 e Linux) e a entrada do Windows 10.
     ! Motivo: o Eric pediu em 18/11/2026 ("vamos testar os instaladores hit and run para o windows, linux e o mac", com e sem o Defender, em máquina recém-criada, com as versões das ferramentas conferidas e um instalador só); é trabalho de desenho antes de código, e ele decide pelo quadro de perguntas, que lê estas fichas. Os fatos de fora do repositório vêm das três pesquisas guardadas em `5-metodo-e-ferramental/dados/instalador/` (cada fato com a URL e a data de acesso); as medidas da máquina vêm de `medidas-da-maquina-2026-11-18.txt`, na mesma pasta, gravado por comando. O que as fichas dizem sobre falhas do instalador atual vem da leitura do código e ainda não foi testado. Nenhum código foi escrito e nada foi instalado. -->
<!-- ! Alteração de IA - Revisar: fichas 78 a 82 fechadas em 18/11/2026, com a resposta que o Eric deu no quadro (decisões 138 a 142): o Estado e a Decisão de cada uma.
     ! Motivo: ele respondeu as cinco no mesmo dia em que foram abertas, as quatro primeiras pela opção (a); o resto do texto das fichas fica como estava, porque é o que ele leu ao decidir. Na ficha 82 a escolha não era nenhuma das três opções escritas: ele apontou que a ISO oficial do Windows 10 continua disponível, pediu a verificação do uso sem licença (guardada em `5-metodo-e-ferramental/dados/instalador/verificacao-licenca-windows-10.md`) e escolheu o teste em máquina usada de um integrante e mais o Windows Server 2022 de avaliação. -->

### 78. Como testar o instalador em macOS, se ninguém aqui tem um Mac?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** O `install.sh` e o `install.py` têm um caminho para o macOS, pelo Homebrew (o gerenciador de pacotes do Mac): `brew install php`, `brew install mariadb` e `brew install --cask ollama`. Esse caminho nunca rodou em Mac nenhum; o cabeçalho do `_env_common.py` já dizia isso. Você pediu para simular o Mac dentro do Windows. A licença do macOS não deixa: o contrato do macOS Tahoe 26 só permite máquina virtual de macOS em computador da Apple que já roda o macOS (cláusula 2.B(iii)) e proíbe instalar ou rodar o sistema em computador que não seja da Apple (cláusula 2.J). Máquina virtual de macOS neste PC e "Hackintosh" ficam fora por isso. Os caminhos legítimos: (1) os executores de macOS do GitHub Actions, que são máquinas da Apple que o GitHub empresta para rodar um roteiro a cada envio de código. O repositório `EricDerre/TCC` é público (conferido em 18/11/2026), e para repositório público os executores padrão são gratuitos. O padrão (`macos-15`, `macos-26`) é Apple Silicon com 7 GB de memória e 14 GB de disco; o `macos-15-intel` tem 14 GB de memória; cada tarefa pode durar até 6 horas. (2) O Mac de um integrante do grupo, com um roteiro e um arquivo de evidência que ele devolve. (3) Um Mac alugado na nuvem: o Scaleway cobra cerca de 0,22 euro por hora com mínimo de 24 horas (preço de fonte indireta), e a AWS também exige 24 horas mínimas. As fontes estão em [`pesquisa-macos.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-macos.md).
- **Por que importa:** Sem um Mac de verdade, o caminho do macOS continua sendo código que nunca rodou, e o README promete os três sistemas. Cada caminho prova uma coisa diferente. O executor do GitHub já vem com o Homebrew e o Python instalados, então não prova a instalação do Homebrew do zero; tem pouca memória para o `qwen2.5:7b` (os pesos têm 4.683.073.952 bytes, contra 7 GB de memória no executor padrão); e cada tentativa depende de um commit e de um push seus. O Mac de um integrante prova o uso real, mas não é máquina limpa e depende da agenda dele.
- **Opções:**
  - (a) GitHub Actions. Um arquivo novo, `.github/workflows/instalador.yml`, roda o instalador no `macos-15` (com um modelo pequeno, só para provar que o Ollama instala e responde) e no `macos-15-intel` (com o `qwen2.5:7b`, em CPU). O mesmo arquivo roda também em Windows e em Ubuntu, como conferência a cada push e uma vez por semana. Custa zero. Você commita e dá o push; eu leio o resultado.
  - (b) A opção (a) e mais o Mac de um integrante, se algum tiver: ele roda o instalador com o roteiro e devolve o arquivo de evidência. Cobre o que o executor não cobre: o Mac sem o Homebrew e o uso pela janela.
  - (c) Um Mac alugado na nuvem por 24 horas, com conta e cartão seus: macOS limpo, com administrador. Eu preparo o roteiro; você cria a conta e paga.
  - (d) O macOS fica como limitação declarada: o caminho continua no instalador, e o README e o relatório dizem que ele não foi testado.
- **Recomendação:** (a); se algum integrante tiver um Mac, (b). O executor do GitHub é o único caminho sem custo e sem depender da agenda de outra pessoa, e o que ele não prova fica escrito no relatório. O aluguel custa dinheiro para provar pouco a mais que o executor.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro de perguntas da sessão do teste dos instaladores (decisão 138): "GitHub Actions (Recomendado)". O macOS é testado pelos executores do GitHub Actions, com o arquivo `.github/workflows/instalador.yml`, que entra no plano do instalador único; o commit e o push são dele. Ele escolheu só o executor: o Mac de um integrante não entra na matriz. O que o executor não prova (o Mac sem o Homebrew, o uso pela janela) fica declarado no relatório.

### 79. Fixar uma versão do Ollama e das outras ferramentas, ou usar sempre a mais recente?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** O Ollama (o programa que roda o modelo de linguagem na máquina) lançou 17 versões estáveis entre 25/09 e 09/11/2026, da 0.40.0 à 0.40.16. No Windows e no macOS o aplicativo dele, que fica na bandeja, baixa a versão nova sozinho, e não há configuração oficial documentada para desligar isso; no Linux ele não se atualiza sozinho. O projeto já pagou por isso: toda corrida grava a versão e para se ela mudar (decisão 44), e cada versão nova pediu uma corrida de ponte, que confere se a versão nova responde como a anterior (pastas `fase3b_ponte_0402`, `fase3b_ponte_04014`, `fase3b_ponte_04015` e `fase3b_ponte_04016` em `resultados_alvo/`). Os instaladores das versões antigas continuam disponíveis (a 0.40.2 e a 0.40.15 foram conferidas), e dá para instalar uma versão exata nos três sistemas. Hoje o `install.py` só escolhe a versão de duas coisas: o Playwright (`playwright==1.64.1`, a ferramenta que abre o navegador) e a série do MariaDB no Windows (11.8). O resto vem como o sistema entregar: o Ollama mais novo; o PHP 8.2 no Windows, mas 8.1 no Ubuntu 22.04, 8.3 no 24.04, 8.5 no 26.04, 8.2 no Debian 12, 8.4 no Debian 13 e 8.5 no Homebrew; o MariaDB entre 10.6 e 13.0 conforme o sistema. As fontes estão em [`pesquisa-versoes-linux.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-versoes-linux.md).
- **Por que importa:** Quem instalar daqui a três meses (a banca, um integrante, alguém que clonou o repositório) recebe uma combinação de versões que ninguém testou, e uma versão nova do Ollama pode mudar a resposta do modelo ou quebrar o instalador no dia da apresentação. Do outro lado, prender tudo numa versão exata briga com a atualização automática do Ollama, envelhece (o Homebrew marca o `php@8.2` como obsoleto em 31/12/2026) e nem sempre é possível: o Homebrew não instala versão antiga do Ollama, e cada distribuição de Linux só traz a versão de PHP dela.
- **Opções:**
  - (a) Versão conferida e faixa aceita, com dois modos. Um arquivo novo na raiz, `versoes.json`, diz para cada ferramenta a versão que o projeto testou e a faixa que ele aceita. Quando a ferramenta falta e dá para escolher (o Ollama nos três sistemas, o PHP e o MariaDB no Windows, o Playwright, o Python), o instalador instala a versão testada. Quando ela já existe numa versão dentro da faixa, ele usa a que está e avisa a diferença; fora da faixa, para e explica. O modo `--reproduzir`, para quem quer repetir as medidas do TCC, exige a versão exata do Ollama, do Playwright e do modelo, e para se for outra. Uma conferência semanal no GitHub Actions instala com as versões mais novas e avisa quando alguma quebra.
  - (b) Uma versão fixa para todos: o instalador instala a versão exata de cada ferramenta e recusa qualquer outra. É o estado mais previsível, mas o Ollama da bandeja se atualiza sozinho em seguida, o instalador teria de trocar o Ollama de quem já tem um, e no Linux o PHP exato pediria repositórios de terceiros.
  - (c) Sempre a mais recente: é o que o instalador faz hoje. Não há nada para manter, e ninguém testou a combinação que a pessoa recebe.
- **Recomendação:** (a). Separa quem só quer usar o agente, que não precisa de versão exata e não deve ter o Ollama dele trocado, de quem quer repetir as medidas, que precisa da versão exata e já tem a regra da ponte. A conferência semanal é o que avisa cedo quando uma versão nova quebra a instalação.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 139): "Conferida e faixa (Recomendado)". O arquivo `versoes.json`, o modo `--reproduzir` e a conferência semanal entram no plano do instalador único. A versão do Ollama que o arquivo traz como testada é copiada do registro da última corrida medida, nunca digitada.

### 80. Que forma tem o "instalador único"?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** Você pediu um instalador só, que reconheça o sistema e faça os ajustes. Não existe um arquivo que abra com dois cliques no Windows, no Linux e no macOS: cada sistema tem o seu interpretador de comandos. O projeto já tem um núcleo só, o `install.py`, que reconhece o sistema e instala tudo, e dois lançadores finos que só conseguem o Python e chamam o núcleo: o `install.cmd` (que chama o `install.ps1`) no Windows e o `install.sh` no Linux e no macOS; no Windows há ainda o `Cobaia.exe`. O ponto fraco, pela leitura do código e ainda sem teste, é justamente conseguir o Python numa máquina limpa. No Windows, o `install.ps1` depende do `winget` (o instalador de programas da Microsoft), que não existe no Windows Sandbox e só aparece no Windows novo depois do primeiro login e da atualização da Store; e ele aceita como Python o atalho da Microsoft Store que vem no Windows novo (`WindowsApps\python.exe`), que não roda nada. No Linux, o `install.sh` só conhece o `apt-get`, não instala o `python3-venv` (a peça que cria o ambiente isolado) quando o `python3` já existe, está no git sem permissão de execução, e o Python da distribuição pode ser mais velho que o que o agente pede (3.10 no Ubuntu 22.04 e 3.11 no Debian 12; cinco arquivos dos experimentos parecem pedir o 3.12). No macOS, ele pede o Homebrew já instalado. As fontes estão em [`pesquisa-windows.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-windows.md) e em [`pesquisa-versoes-linux.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-versoes-linux.md).
- **Por que importa:** É a forma que decide o que uma máquina recém-instalada precisa ter antes do primeiro comando, e quantos caminhos diferentes existem para testar e manter.
- **Opções:**
  - (a) Um núcleo e dois lançadores, com o Python trazido pelo `uv`. Fica a estrutura de hoje (um `install.py`; `install.cmd` para o Windows; `install.sh` para o Linux e o macOS), mas o lançador para de depender do `winget`, do `apt` e do `brew` para o Python. Se não achar um Python 3.12 ou mais novo que funcione, ele baixa o `uv` (um executável só, da Astral, com licença MIT ou Apache 2.0, que instala o Python 3.14 na pasta do usuário, do mesmo jeito nos três sistemas), confere o SHA-256 e segue. A máquina limpa precisa só de internet e do que já vem nela: o PowerShell 5.1 no Windows; `sh` e `curl` ou `wget` no Linux e no macOS. O `Cobaia.exe` passa a usar o mesmo passo.
  - (b) Um núcleo e dois lançadores, com o Python do próprio sistema: o `winget` ou o instalador de python.org no Windows; `apt`, `dnf` e os outros no Linux; o `brew` no macOS. Não traz ferramenta nova, mas são cinco ou seis caminhos diferentes para testar, o Python muda de versão conforme o sistema e, onde ele é velho, o agente não roda.
  - (c) Um arquivo só, válido no `cmd` e no shell ao mesmo tempo (`instalar.cmd`: dois cliques no Windows e `sh instalar.cmd` nos outros). É um arquivo, mas é frágil: o `cmd` e o shell pedem fim de linha diferente, o projeto já pagou por acento em `.cmd`, ele não abre com dois cliques fora do Windows e continua precisando conseguir o Python.
  - (d) Só o Python: o instalador é `python install.py`, e o README manda instalar o Python antes. É de fato um arquivo, mas deixa de ser "hit and run": máquina limpa não tem Python.
- **Recomendação:** (a). O instalador já é um só onde importa, no núcleo que reconhece o sistema; o que falta é o primeiro passo funcionar em máquina limpa. Com o `uv`, esse passo é o mesmo nos três sistemas, não pede administrador pelo que a documentação indica (o teste confirma) e entrega o mesmo Python 3.14 em todo lugar. Quem já tem um Python que serve não baixa nada.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 140): "Núcleo, 2 lançadores, uv (Recomendado)". A estrutura de hoje fica (`install.py`, `install.cmd`, `install.sh` e o `Cobaia.exe`), e o passo de conseguir o Python passa a ser o mesmo nos três sistemas, pelo `uv`, com o SHA-256 conferido. O que a ficha diz sobre as falhas do instalador atual em máquina limpa é leitura de código; a matriz de testes confirma ou derruba cada uma antes de o conserto ser escrito.

### 81. Que sistemas entram na matriz de testes de Windows 11 e de Linux, e como?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** A máquina é um i5-1235U com 15,7 GB de memória (4,2 GB livres com o aplicativo Claude aberto) e 218,8 GB livres no disco. O WSL 2 (o Linux dentro do Windows) está ativo, sem nenhuma distribuição instalada; o Windows Sandbox e o Hyper-V estão desativados, e ligar cada um pede administrador e um reinício (você respondeu no quadro que o Windows só pede a confirmação). Uma instalação completa ocupa cerca de 10 GB, medidos aqui: Ollama 3.200 MB, pesos do `qwen2.5:7b` 4.466 MB, navegador do Playwright 718 MB, MariaDB 295 MB, as duas venvs 337 MB. **Windows 11.** O Windows Sandbox é um Windows 11 descartável, sempre da mesma versão do Windows desta máquina, sem a Store e sem o `winget`; não está documentado se o Defender roda lá dentro. A máquina virtual no Hyper-V usa a imagem de avaliação do Windows 11 Enterprise (90 dias; a Microsoft pede uma conta para baixar) e pede 4 GB de memória e um disco de até 64 GB que cresce conforme o uso; com pontos de restauração ela volta ao estado limpo, e é nela que dá para testar com o Defender ligado e desligado. **Linux.** O WSL importa a imagem oficial de cada distribuição como instância nova e a apaga depois; a lista oficial tem Ubuntu 22.04, 24.04 e 26.04, Debian, Fedora 44 e 45, Arch e openSUSE. O Playwright só dá suporte oficial a Debian 12 e 13 e a Ubuntu 22.04, 24.04 e 26.04, e o comando dele que instala as bibliotecas do navegador só conhece o `apt-get`. Entre desenvolvedores (Stack Overflow, 2024), Ubuntu tem 27,7%, Debian 9,8% e Arch 8,0%. O WSL não prova três coisas de um Linux instalado de verdade: o serviço que sobe no boot, o navegador com janela numa área de trabalho real e o kernel da própria distribuição. **O que conta como instalação provada, em cada célula:** N1, o site e a API no ar com os 14 produtos do seed; N2, o navegador do Playwright abre o site; N3, o Ollama responde com um modelo pequeno; N4, o `qwen2.5:7b` baixa e responde, só onde a memória der. As medidas estão em [`medidas-da-maquina-2026-11-18.txt`](5-metodo-e-ferramental/dados/instalador/medidas-da-maquina-2026-11-18.txt) e as fontes em [`pesquisa-windows.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-windows.md) e [`pesquisa-versoes-linux.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-versoes-linux.md).
- **Por que importa:** Cada célula custa download, disco, memória e tempo seu, porque os testes rodam pela sua janela do PowerShell, fora do aplicativo. E cada sistema declarado como suportado é um caminho que o projeto passa a manter.
- **Opções:**
  - (a) Matriz recomendada. Windows 11: o Sandbox para o ciclo rápido de consertar e repetir, e uma máquina virtual no Hyper-V para a prova final, com o Defender ligado e desligado. Linux pelo WSL: Ubuntu 22.04, 24.04 e 26.04 e Debian 12 e 13 como sistemas suportados; Fedora 45 como melhor esforço (site e API garantidos; o navegador do agente, se as bibliotecas instalarem); Arch e openSUSE recebem uma mensagem clara de "não suportado", com a lista do que instalar à mão. Uma máquina virtual de Ubuntu 24.04 no Hyper-V confirma o que o WSL não prova. N4 na máquina virtual de Windows 11, no Ubuntu 24.04 e onde mais couber.
  - (b) Matriz enxuta. Windows 11 só na máquina virtual, com o Defender ligado e desligado; Linux só com Ubuntu 24.04 e Debian 13 no WSL; sem Fedora e sem máquina virtual de Linux. Cerca de metade das células, e o que ficou de fora é declarado.
  - (c) Matriz ampla. A (a), com Fedora, Arch e openSUSE como suportados de verdade: o instalador aprende o `dnf`, o `pacman` e o `zypper` e as bibliotecas do navegador em cada um. São três famílias a mais para manter num projeto que termina em dezembro.
- **Recomendação:** (a). Cobre os sistemas que o Playwright suporta e que a maioria usa, prova o Windows 11 nas duas condições do Defender e diz com clareza o que não é suportado. O Sandbox não substitui a máquina virtual (não tem a Store, e talvez não tenha o Defender), mas reinicia limpo em segundos, o que encurta cada rodada de conserto.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 141): "Recomendada". No mesmo quadro ele respondeu sobre a agenda, "Leve de dia, pesado depois (Recomendado)": os testes leves (Linux pelo WSL, sem reiniciar) rodam de dia, com o ok dele a cada vez e sem corrida rodando; o reinício e as máquinas virtuais de Windows ficam para depois de a corrida 28 terminar e ser lida. E sobre o administrador, "Só pede confirmação": o Windows Sandbox e o Hyper-V são ligados por ele, nesta máquina. A máquina virtual do Windows Server 2022 da ficha 82 soma uma célula a esta matriz.

### 82. O Windows 10 entra na matriz de máquina limpa?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** Você pediu Windows 10 e Windows 11 recém-criados. Três fatos pesam contra o Windows 10 hoje. O suporte da Microsoft a ele acabou em 14/10/2025. A imagem de avaliação do Windows 10 Enterprise saiu do Centro de Avaliação da Microsoft (o endereço redireciona para um texto sobre o fim do suporte), e a página comum de download diz que é preciso ter uma licença para instalar. E o Playwright, que o agente usa para abrir o navegador, deixou de listar o Windows 10 entre os sistemas suportados: lista o Windows 11 e o Windows Server 2019 em diante. O Windows Sandbox não ajuda, porque é sempre a versão do Windows desta máquina. O Ollama e o Python 3.14 ainda aceitam o Windows 10. As fontes estão em [`pesquisa-windows.md`](5-metodo-e-ferramental/dados/instalador/pesquisa-windows.md).
- **Por que importa:** Sem a imagem de avaliação, uma máquina virtual de Windows 10 só é legítima com uma licença sua, da empresa, da faculdade ou comprada. E, mesmo instalada, ela testaria um sistema que a Microsoft e o Playwright já não atendem. Do outro lado, ainda há Windows 10 em uso, e algum integrante do grupo pode ter um.
- **Opções:**
  - (a) Fica fora da matriz de máquina limpa, declarado no README e no relatório com os três motivos. Se algum integrante tiver um PC com Windows 10, ele roda o instalador com o roteiro e devolve o arquivo de evidência, como teste em máquina usada.
  - (b) Entra, numa máquina virtual do Hyper-V, com uma licença do Windows 10 que você tenha: você baixa a imagem na página da Microsoft e informa a chave na instalação; eu preparo o roteiro. Testa com o Defender ligado e desligado, como no Windows 11.
  - (c) Fica fora e sem teste nenhum, só declarado.
- **Recomendação:** (a). O teste em máquina usada de um integrante dá uma resposta honesta sobre o Windows 10 sem depender de licença, e o relatório diz que não é máquina limpa. Se você tiver uma licença, a (b) é a única que prova de fato o que você pediu.
- **Decisão:** nenhuma das três como estavam escritas; a escolha saiu no quadro, pelo Eric, em 18/11/2026 (decisão 142), em três respostas. Na primeira ele colou um texto, que disse depois ser de pesquisa ou de outra IA, afirmando que a ISO oficial do Windows 10 continua disponível pela ferramenta de criação de mídia e que haveria uma versão de avaliação. O Claude conferiu na página da Microsoft: a ISO oficial existe, e esta ficha devia ter dito isso com todas as letras; a página pede uma licença para instalar; e a versão de avaliação do Windows 10 não existe mais. Na segunda ele pediu: "Verifique se é possivel realizar sem a licensa, em modo de teste ou de avaliação (como os casos de "ativar o windows")". A verificação está em [`verificacao-licenca-windows-10.md`](5-metodo-e-ferramental/dados/instalador/verificacao-licenca-windows-10.md): o sistema roda sem ativar, mas os termos de licença só autorizam o uso com licença e ativação (seção 5) e pedem uma licença para cada máquina virtual (seção 2). Na terceira, entre os caminhos legítimos, ele escolheu "Integrante e Server 2022": um integrante que já tem o Windows 10 licenciado roda o instalador com o roteiro e devolve a evidência, como teste em máquina usada; e uma máquina virtual do Windows Server 2022 de avaliação (oficial, 180 dias) entra na matriz como o sistema limpo mais próximo do Windows 10 que a Microsoft ainda deixa avaliar. Nenhuma máquina virtual de Windows 10 sem ativação é usada. O relatório declara que nenhum dos dois testes é um Windows 10 de mesa limpo. Falta ele dizer qual integrante tem o Windows 10.

<!-- ! Alteração de IA - Revisar: ficha nova (18/11/2026) com a aprovação do plano do instalador único e do teste em máquina limpa (`claude-memoria/plano-instalador-unico.md`).
     ! Motivo: o rito do projeto pede o plano aprovado e congelado antes de qualquer código; este plano junta as respostas das fichas 78 a 82 e fixa a ordem dos pacotes e a regra de não mexer em `_env_common.py`, `install.py` e `run.py` antes de a corrida 28 terminar, porque o lançador das corridas importa esses três arquivos. -->
<!-- ! Alteração de IA - Revisar: ficha 83 fechada em 18/11/2026, com a resposta do Eric no quadro (decisão 143): o Estado e a Decisão.
     ! Motivo: ele aprovou o plano como está no mesmo dia; o resto do texto fica como estava, porque é o que ele leu ao decidir, e por isso a ficha ainda cita o rascunho pelo nome antigo, `plano-instalador-unico.md`. -->

### 83. O plano do instalador único e do teste em máquina limpa está aprovado?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** O plano está em `claude-memoria/plano-instalador-unico.md`. Em resumo: (1) cada célula limpa roda primeiro o instalador como está, para gravar a falha de verdade, e só então o conserto é escrito, com o teste antes do código; são 20 suspeitas tiradas da leitura do código, 6 de Windows, 10 de Linux e 4 de macOS, e nenhuma foi testada ainda. (2) As peças novas: `versoes.json` (versão testada e faixa aceita), uma pasta `instalador/` com o código novo, os lançadores `install.ps1` e `install.sh` trazendo o Python pelo `uv` quando ele falta, e o comando `--conferir`, que prova a instalação em quatro níveis (N1, o site e a API no ar com o seed; N2, o navegador do agente abre o site; N3, o Ollama responde com um modelo pequeno; N4, o `qwen2.5:7b` baixa e responde) e grava um arquivo de evidência. (3) A matriz: seis distribuições de Linux pelo WSL e duas só para conferir o aviso de "não suportado"; Windows 11 no Sandbox e em máquina virtual, com o Defender ligado e desligado; Windows Server 2022 de avaliação; uma máquina virtual de Ubuntu; macOS pelo GitHub Actions; Windows 10 no PC de um integrante. (4) A ordem, em sete pacotes: I1, as peças sem rede; I2, Linux pelo WSL, de dia e com o seu ok a cada célula; I3, a entrada dos consertos em `_env_common.py`, `install.py` e `run.py`, só depois de você dizer que a corrida 28 terminou e foi lida, porque o lançador das corridas importa esses três arquivos; I4, o Windows limpo, com um reinício só para ligar o Sandbox e o Hyper-V; I5, o GitHub Actions, que depende de commit e push seus; I6, o Windows 10 do integrante; I7, o relatório, o README, o `DETALHES-TECNICOS.md` e o painel. (5) O que fica com você: ligar o Sandbox e o Hyper-V, criar as máquinas virtuais pelo roteiro, baixar as imagens de avaliação, desligar e religar o Defender dentro da máquina virtual, rodar cada célula na sua janela do PowerShell, recompilar o `Cobaia.exe`, e o commit e o push.
- **Por que importa:** Pelo rito do projeto, nenhum código começa antes do plano aprovado, e o texto aprovado fica congelado: o que mudar depois entra num anexo de desvios. Este trabalho divide a máquina com a Fase 5, que tem a prioridade.
- **Opções:**
  - (a) Aprovo como está, com as respostas das fichas 78 a 82.
  - (b) Aprovo com mudanças: diga quais, e o plano é ajustado antes de ser congelado.
  - (c) Ainda não: quer discutir algum ponto antes.
- **Recomendação:** (a). O plano não toca em nada que a corrida 28 usa antes de ela terminar, começa pelo que é leve e não pede reinício, e cada conserto nasce de uma falha gravada, não de suposição.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 143): "Aprovo como está (Recomendado)". O texto foi congelado em `claude-memoria/plano-aprovado-instalador-unico.md` (o rascunho `plano-instalador-unico.md` passou a esse nome, sem mudança no texto do plano), com as respostas das fichas 78 a 82 no cabeçalho. Sobre a corrida 28, no mesmo quadro: "Roda hoje à noite". Por isso, em 18/11 só entra o trabalho sem máquina (pacote I1), e os pacotes que mexem em `_env_common.py`, `install.py` e `run.py` ou que pedem reinício ficam para depois de ele avisar que a corrida terminou e foi lida.

<!-- ! Alteração de IA - Revisar: bloco novo (18/11/2026, leitura da corrida 28) com a ficha 84: qual tempo do agente entra na comparação com as pessoas, depois que a corrida mostrou o Ollama reaproveitando, nas repetições 2 a 5, o prompt que tinha lido na repetição 1.
     ! Motivo: a regra L2 do plano da Fase 5 faz a média das cinco repetições de cada cenário, e na corrida 28 só a primeira leu o prompt inteiro (`medido.prefill_s` e `medido.tokens_em_cache` em `resultados_alvo/fase5_agente/progresso_medidas.jsonl`). O tempo que sai da regra é menos da metade do tempo de uma falha vista pela primeira vez, e a escolha precisa ser do Eric antes de os tempos das pessoas serem lidos. Os números vêm de `resultados_alvo/fase5/agente.json`, de `fase5_agente/fase4.log` e de `progresso_medidas.jsonl`, lidos por script. -->
<!-- ! Alteração de IA - Revisar: (18/11/2026, mesma sessão) a ficha 84 foi fechada, e o bloco ganhou as fichas 85 (a corrida 28 rodou com o aplicativo Claude aberto: a noite vale?) e 86 (a noite refeita roda igual à 28 ou a frio?), abertas e fechadas no quadro no mesmo dia; o título do bloco passou ao plural.
     ! Motivo: perguntado no quadro, o Eric disse que lançou a corrida 28 com o aplicativo Claude aberto e parado, o que foge da regra da medição do plano (seção 1.2); ele decidiu refazer a noite com tudo fechado, contra a recomendação, e que a noite nova roda uma repetição por vez com o modelo descarregado entre elas. Sem as fichas, as decisões 144 a 146 não teriam as opções que ele viu nem a recomendação que recusou. -->
## Abertas pela leitura da corrida 28 (18/11/2026)

### 84. O Ollama reaproveitou o prompt nas repetições 2 a 5 da corrida 28: qual tempo do agente entra na comparação com as pessoas?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** A corrida 28 rodou os dez cenários cinco vezes cada. Na primeira repetição o Ollama leu o prompt inteiro de cada cenário, como numa falha que aparece pela primeira vez. Nas outras quatro ele não leu de novo: tinha guardado o prompt já lido e só gerou a resposta. O registro da barra de progresso mostra isso (`resultados_alvo/fase5_agente/progresso_medidas.jsonl`): em `contrato-field_missing`, a leitura do prompt (`medido.prefill_s`) levou 47,446 s na repetição 1 e 0,23 s na repetição 2, com 1123 dos 1124 tokens vindos do que estava guardado (`medido.tokens_em_cache`). Somando as dez inferências, a leitura do prompt levou 462,4 s na repetição 1 e de 43,8 a 45,3 s em cada uma das outras quatro. Por isso a noite durou 31 minutos, e não os 68 estimados. O efeito no número: na repetição 1, o MTTR ficou entre 38,5 e 80,1 s nos nove cenários que chegaram ao fim do cronômetro, com média de 64,4 s (linhas `[2/50]` a `[10/50]` de `fase5_agente/fase4.log`), perto do que a corrida 21d tinha dado com uma repetição só (74,0 s); nas repetições 2 a 5 ficou entre 16,3 e 39,6 s. A regra L2 do plano faz a média das cinco repetições de cada cenário e dá 30,5 s (`resultados_alvo/fase5/agente.json`, campo `geral.tempo_media_s`). No Task Success a diferença é pequena: 9 de 10 execuções na repetição 1 e 49 de 50 nas cinco. O plano não previu esse reaproveitamento: a corrida 21d rodou cada cenário uma vez e não tinha como mostrá-lo, e o executor não limpa o que o Ollama guarda entre uma execução e outra. A média de 64,4 s e as faixas são contas desta leitura, feitas depois de ver os números do agente e fora das regras L1 a L15 do plano.
- **Por que importa:** O tempo do agente é metade da comparação da Fase 5. Uma falha de verdade aparece uma vez, e cada integrante também vê cada cenário uma vez só. Com a média das cinco repetições, o agente entra na comparação com menos da metade do tempo que leva numa falha vista pela primeira vez, e o número que iria para o TCC seria otimista. As regras de leitura foram fixadas antes das medidas para a comparação não ser escolhida depois de ver os números; por isso a mudança não pode ser feita em silêncio, e o melhor momento para decidir é agora: nenhuma sessão das pessoas foi trazida para o repositório, e ninguém viu os tempos delas.
- **Opções:**
  - (a) As duas leituras lado a lado, e o veredito só vale se as duas concordarem. A regra do plano fica como está e continua sendo calculada. `avaliar_fase5.py` ganha uma segunda leitura do agente, só com a primeira repetição de cada cenário, com o teste escrito antes e marcada no relatório como acrescentada em 18/11/2026, depois de ver os números do agente e antes de ver os das pessoas. No texto do TCC, o tempo do agente apresentado é o da primeira repetição, e a média das cinco aparece ao lado, com a explicação. Não pede máquina. O que ela não dá: na primeira repetição há uma medida só por cenário, sem mínimo e máximo, e `contrato-malformed_json` fica sem tempo, porque a execução dele na repetição 1 não fechou o cronômetro.
  - (b) Só a regra do plano. A comparação usa a média das cinco repetições, e o reaproveitamento do prompt entra como limitação declarada no relatório da fase e no TCC. Nada muda no código. O tempo do agente fica otimista.
  - (c) Refazer a noite sem o reaproveitamento (corrida 28b) e usar a 28b na comparação. O lançador passa a rodar uma repetição por vez e a descarregar o modelo do Ollama entre elas, para o prompt ser lido de novo; a corrida 28 fica registrada como está, na pasta dela. Dá cinco medidas a frio por cenário. Custa uma sessão de código com o teste antes, uma sondagem curta pela sua janela para confirmar que descarregar o modelo apaga o que ele guardou, e mais uma noite sua, de cerca de uma hora pela repetição 1 desta corrida (11 minutos e 38 segundos), fora a ponte se o Ollama tiver mudado de versão. Contraria a frase do plano "a primeira noite completa é a que vale", como desvio declarado: a noite nova só pode piorar o número do agente, não melhorar.
- **Recomendação:** (a). Ela não esconde o efeito, não reescreve a regra depois de ver os números e não pede outra noite. O veredito fica protegido, porque só vale se sair igual nas duas leituras. Se depois das sessões você quiser as cinco medidas a frio, a opção (c) continua possível, e a folga do calendário (de 28/11 a 01/12/2026) comporta a noite.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 144): "As duas, lado a lado (Recomendado)". Deixou de ter efeito no mesmo dia, antes de qualquer código: pelas fichas 85 e 86, a corrida 28 saiu da comparação (decisão 145) e a noite nova, a corrida 28b, roda a frio (decisão 146), de modo que a regra do plano dá o tempo do agente direto e a segunda leitura não é escrita.

### 85. A corrida 28 rodou com o aplicativo Claude aberto: a noite vale como medida?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** O plano da Fase 5 pede que a corrida com o modelo seja lançada da janela do Eric com o aplicativo Claude e o VS Code fechados (seção 1.2, linha da medição; seção 3.4; cabeçalho de `Programacao/AgenteCore/experimentos/rodar_fase5.ps1`), para a memória e o processador ficarem com o modelo. Perguntado no quadro em 18/11/2026, ele disse que na corrida 28 algo ficou aberto: o aplicativo Claude, sem sessão trabalhando. O que os registros mostram: 8,9 GB de RAM livre no começo (`resultados_alvo/fase5_agente/fase4.log`; o lançador pede 7,0 GB), e o MTTR da repetição 1, a que leu o prompt inteiro, com média de 64,4 s nos nove cenários que fecharam o cronômetro, contra 74,0 s na corrida 21d. Os registros não dizem quanto do processador o aplicativo usou durante a corrida.
- **Por que importa:** O tempo do agente só vale nesta máquina e com ela livre: foi assim nas corridas anteriores, e é o que o texto do TCC diz sobre como a medida é feita. Se o aplicativo disputou o processador, o agente saiu mais lento, e não mais rápido; mesmo assim, a medida deixa de ter sido feita nas condições que o plano fixou antes de ela acontecer.
- **Opções:**
  - (a) Vale, com a limitação declarada. A corrida 28 fica como a medida do agente, e o relatório da fase e o TCC dizem o que ficou aberto.
  - (b) Refazer com tudo fechado. A noite é refeita em pasta nova, com o aplicativo Claude e o VS Code fechados, e a corrida 28 fica registrada como incidente. Pede mais uma noite sua e reabre a escolha da ficha 84 sobre as repetições a frio.
- **Recomendação:** (a). A memória livre estava acima do mínimo, a repetição 1 não saiu mais lenta que a corrida 21d, e o efeito possível é contra o agente, não a favor.
- **Decisão:** (b), pelo Eric em 18/11/2026, no quadro (decisão 145), contra a recomendação: "Refazer com tudo fechado". Antes, sobre como a corrida foi lançada: "Algo ficou aberto"; e sobre o quê: "Aplicativo Claude, parado". A corrida 28 fica registrada como incidente, com os números no roadmap (§2.26) e no relatório da fase, e não entra na comparação com as pessoas. A noite nova é a corrida 28b.

### 86. A noite refeita (corrida 28b) roda igual à corrida 28 ou a frio?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** Com a decisão 145, a noite do agente vai ser refeita. Rodada pelo mesmo lançador, ela repetiria o que a corrida 28 mostrou (ficha 84): o Ollama lê o prompt inteiro só na primeira repetição de cada cenário e reaproveita o que guardou nas outras quatro. A alternativa é rodar uma repetição por vez e descarregar o modelo do Ollama entre elas (`ollama stop`), para o prompt ser lido de novo em cada repetição.
- **Por que importa:** Uma falha de verdade aparece uma vez, e o agente lê o prompt inteiro. Se quatro das cinco medidas de cada cenário saem com o prompt reaproveitado, a média das cinco repetições, que é a regra do plano, não mede isso, e a comparação precisaria de uma segunda leitura feita depois de ver os números (ficha 84). A frio, as cinco repetições medem a mesma coisa e a regra do plano basta.
- **Opções:**
  - (a) A frio, uma repetição por vez. O lançador roda uma repetição por vez e descarrega o modelo entre elas: cinco medidas a frio por cenário, e a regra do plano dá o tempo direto. Pede código no lançador com o teste antes, uma sondagem de uns 3 minutos pela sua janela, para confirmar que descarregar o modelo apaga o prompt guardado, e uma noite de cerca de uma hora.
  - (b) Igual à corrida 28, com as duas leituras. O mesmo lançador, só com a pasta nova: noite de cerca de 31 minutos, de novo com o prompt reaproveitado nas repetições 2 a 5. O tempo do agente continua com as duas leituras lado a lado, como na ficha 84.
- **Recomendação:** (a). Já que a noite vai ser refeita, ela pode medir o que o plano queria medir: a estimativa do plano, de 1,07 h a 1,12 h, já supunha cinco repetições com o custo da corrida 21d, que leu o prompt inteiro em todas as execuções.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro (decisão 146): "A frio, uma repetição por vez (Recomendado)". É desvio declarado da frase do plano "a primeira noite completa é a que vale": a noite nova não foi pedida para melhorar o número, e a frio o agente fica mais lento. Falta o código do lançador, com o teste antes, a sondagem e a noite, lançada pelo Eric.

## Aberta pela evidência do primeiro teste do instalador em Linux (18/11/2026)

<!-- ! Alteração de IA - Revisar: bloco novo (18/11/2026) com a ficha 87, sobre a tag de IA nos arquivos de saída capturada de um teste do instalador; a ficha já entra fechada, com a resposta que o Eric deu no quadro (decisão 147).
     ! Motivo: a primeira célula do WSL do pacote I2 gravou 23 arquivos `.txt` de evidência, e `ferramentas/conferir_docs.py` passou a terminar em `RESULTADO: 23 problema(s)` para todas as sessões do projeto, inclusive as da Fase 5, que não mexeram neles. A saída mudava uma regra do `.claude/CLAUDE.md`, então a escolha era do Eric; ele respondeu no mesmo dia, e o registro fica aqui para o painel e para quem for conferir a regra depois. -->

### 87. Os arquivos de saída capturada de um teste do instalador levam a tag de IA?
- **Estado:** fechada em 18/11/2026
- **Quem decide:** Eric
- **Aberta em:** 18/11/2026
- **O que é:** A regra do projeto pede a tag `! Alteração de IA - Revisar`, com o motivo, em todo arquivo criado por IA, e o `ferramentas/conferir_docs.py` cobra isso de todo arquivo tocado no git que tenha extensão `.md`, `.py`, `.ps1`, `.json` ou `.txt`, entre outras. O primeiro teste do instalador em Linux limpo (a célula L-U2404, rodada `20261118-193340`, do pacote I2 do instalador único) gravou a evidência em `Documentacao/memorial/5-metodo-e-ferramental/dados/instalador/celulas/L-U2404/20261118-193340/`. Além do `celula.json` e do `registro.json`, que são gerados com a tag, há ali 23 arquivos `.txt` com a saída do que rodou dentro da instância: `os-release.txt`, `python3.txt`, `sudo.txt`, `systemd.txt`, os dois `wsl-conf-*.txt`, seis `saida_*.txt` com o código de saída de cada passo e `suspeitas/HL1.txt` a `HL11.txt`. Com eles, o `conferir_docs.py` passou a terminar em `RESULTADO: 23 problema(s)`, todos `sem tag de IA`, para qualquer sessão do projeto. As exceções da regra, no `.claude/CLAUDE.md`, eram três: arquivo vazio de propósito, binário e arquivo regenerado por ferramenta. O conferidor já deixava de fora os resultados de corrida em `resultados_alvo/`.
- **Por que importa:** As sessões da Fase 5 rodam essa conferência antes de entregar e esbarravam em arquivos em que não mexeram. E a saída capturada não é texto escrito por IA: é o que o sistema respondeu, e duas linhas a mais no topo fariam o arquivo deixar de ser a saída exata do que rodou.
- **Opções:**
  - (a) A evidência capturada não leva tag: o conferidor pula os arquivos de uma pasta de rodada (`dados/instalador/celulas/<id>/<data-hora>/`) que tenha um `celula.json` com a tag, como já pula `resultados_alvo/`, e o `.claude/CLAUDE.md` ganha essa exceção na lista. O `celula.json` e o `registro.json` continuam cobrados.
  - (b) Sem exceção nova: a saída capturada passa a ser gravada com a extensão `.log`, que o conferidor não confere. Os 23 arquivos são renomeados, e o roteiro, as sondas e o leitor do pacote I2 passam a usar os nomes novos.
  - (c) A tag entra dentro de cada arquivo de evidência.
- **Recomendação:** (a). É a causa de verdade: a regra não tinha lugar para o que uma execução devolve, e o conferidor já tratava assim os resultados das corridas. A (b) só funciona porque o conferidor não olha `.log`, mexe em arquivos de um pacote parado e renomeia evidência já citada no livro-razão. A (c) altera a evidência.
- **Decisão:** (a), pelo Eric em 18/11/2026, no quadro da sessão do plano do instalador (decisão 147): "Evidência sem tag (Recomendado)". Feito no mesmo dia, com o teste escrito antes do código: `ferramentas/testar_conferir_docs.py`, com 4 testes, e a função `evidencia_de_celula` em `ferramentas/conferir_docs.py`. Pasta de rodada sem `celula.json`, ou com um sem a tag, não dispensa nada. A exceção entrou na lista do `.claude/CLAUDE.md`, e o `conferir_docs.py` voltou a `RESULTADO: tudo ok`. A cópia `claude-memoria/CLAUDE.md` só muda quando ele rodar o `claude-memoria/exportar.ps1`. Quem achou a falha foi a sessão principal, ao rodar a conferência.

<!-- ! Alteração de IA - Revisar: ficha 88 acrescentada em 19/11/2026, já fechada (sem `curl` nem `wget`, o lançador novo do Linux instala o `curl` pelo `apt`).
     ! Motivo: a rodada do instalador como estava no Debian 13 (célula L-D13, `20261119-083308`) mostrou que a imagem do WSL vem sem `python3`, e a listagem do arquivo da imagem mostrou que ela também não traz `curl` nem `wget`; pelo texto da seção 3.4 do plano aprovado o lançador novo pararia ali, onde o antigo instalava o Python sozinho. A escolha é do Eric, que respondeu no quadro da sessão do pacote I2. -->
### 88. Sem `curl` nem `wget`, o lançador novo do Linux para ou instala o `curl` sozinho?
- **Estado:** fechada em 19/11/2026
- **Quem decide:** Eric
- **Aberta em:** 19/11/2026
- **O que é:** O lançador novo do instalador no Linux (`install.sh`, pacote I2 do instalador único) procura um Python 3.12 ou mais novo e, quando não acha, baixa o `uv` e o Python, com o `curl` ou com o `wget`. A seção 3.4 do plano aprovado diz que, sem nenhum dos dois, o lançador para e diz qual pacote instalar. A rodada do instalador como estava no Debian 13 (célula L-D13, rodada `20261119-083308`) mostrou que a imagem oficial do Debian 13 para o WSL vem sem `python3` (`python3: command not found`), e a listagem do arquivo da imagem (`Debian_WSL_AMD64_v1.26.0.0.wsl`, lida em 19/11/2026) mostrou que ela também não traz `curl` nem `wget`. O lançador antigo, nesse Debian, instalava o Python sozinho pelo `apt` (`[install.sh] Python 3 não encontrado -- instalando...`); o novo pararia pedindo o `curl`.
- **Por que importa:** O pedido é um instalador que a pessoa roda uma vez e funciona. No Debian 13 do WSL toda instalação passaria por um passo manual que o instalador antigo não tinha.
- **Opções:**
  - (a) Numa distribuição de `apt`, sem `curl` nem `wget`, o lançador roda `sudo apt-get update` e `sudo apt-get install -y curl ca-certificates` e segue. O instalador já usa o `sudo apt-get` logo em seguida, para o PHP e o MariaDB.
  - (b) Fica como o plano diz: o lançador para com a frase que manda instalar o `curl`, e a pessoa roda de novo.
- **Recomendação:** (a). Mantém o Debian 13 funcionando sem passo manual e não pede permissão nova: o mesmo `sudo apt-get` é usado pelo instalador um passo depois.
- **Decisão:** (a), pelo Eric em 19/11/2026, no quadro da sessão do pacote I2 do instalador (decisão 148): "Instalar o curl sozinho (Recomendado)". Muda o que a seção 3.4 do plano aprovado dizia e entra no anexo de desvios dele. O conserto vai para o `install.sh` com o teste antes do código, e a prova é a célula L-D13 em modo `novo`.

<!-- ! Alteração de IA - Revisar: bloco novo (24/11/2026, chegada das sessões da linha de base manual da Fase 5) com as fichas 89, 90 e 91, perguntadas ao Eric no quadro e gravadas já fechadas: qual das duas sessões da página 1 entra, se a sessão da página 2 entra, e como a leitura trata o veredito do Task Success, que depende dessa sessão.
     ! Motivo: vieram quatro códigos para três páginas, dois perfis respondem que a pessoa já tinha lido a lista dos cenários e uma sessão veio sem o treino de seletor; o protocolo deixa essas escolhas com o Eric, e as duas primeiras foram feitas antes de qualquer tempo ser aberto. A terceira nasceu da leitura: os números vêm de `resultados_alvo/fase5/medicao.json` e `manual.json`, lidos por script, e a conta sem a sessão de um integrante é de rascunho, feita depois de ver os números. No quadro as três apareceram como fichas 88, 89 e 91; o número 88 já tinha sido usado por outra sessão em 19/11/2026. Nenhum nome de integrante é escrito aqui: nada liga nome a número. -->
## Abertas pelas sessões da linha de base manual (24/11/2026)

### 89. Na página 1 vieram duas sessões, de duas pessoas: qual entra na leitura?
- **Estado:** fechada em 24/11/2026
- **Quem decide:** Eric
- **Aberta em:** 24/11/2026
- **O que é:** As sessões da linha de base manual chegaram por código em 24/11/2026: quatro códigos para três páginas, guardados como vieram em `Programacao/AgenteCore/experimentos/resultados_alvo/fase5_manual/recebido/`. Na página 1 vieram dois, de duas pessoas, os dois de 23/11/2026. Quem fez a primeira sessão respondeu no perfil que já tinha lido a lista dos cenários; quem fez a segunda, um quarto integrante do grupo, respondeu que não. Perguntado no quadro, o Eric disse que a segunda pessoa entrou como substituta da primeira, e que ela não viu a sessão da primeira nem conversou com ela sobre os cenários. O protocolo (`Documentacao/memorial/5-metodo-e-ferramental/protocolo-linha-de-base-manual.md`, seção 4) diz: quem responde que já leu a lista dos cenários não serve de integrante; se não houver substituto, participa, e isso fica declarado na leitura. A planilha, o sorteio da ordem e a leitura (`avaliar_fase5.py --manual`) são para três integrantes.
- **Por que importa:** São três pessoas e dez cenários por pessoa, e a unidade da comparação é o cenário (decisão 132): cada sessão pesa em todos os dez. A escolha tem de ser feita antes de qualquer tempo ou acerto das duas sessões ser aberto, para não ser a escolha da sessão que dá o resultado melhor.
- **Opções:**
  - (a) Entra só a segunda sessão, a do substituto. É o que o protocolo diz para quem já leu a lista quando há substituto. A primeira fica guardada como recebida, sem ser importada, e os tempos dela não são abertos.
  - (b) Entra só a primeira sessão, de quem estava combinado, com a leitura declarando que a pessoa já tinha lido a lista. A segunda fica guardada sem ser importada.
  - (c) Entram as duas, e a linha de base passa a ter quatro pessoas, duas na mesma ordem de cenários. Pede mudar a planilha e a leitura, que hoje são para três, com o teste antes.
- **Recomendação:** (a). É a regra que o protocolo já tinha antes das sessões, e não pede código nem escolha pelo resultado.
- **Decisão:** (a), pelo Eric em 24/11/2026, no quadro (decisão 149): "A do substituto (Recomendado)". Antes, sobre a segunda pessoa, ele respondeu que é outro integrante do grupo, que ela substitui a primeira e que "não viu nem conversou"; os nomes não ficam gravados com a página. A primeira sessão ficou em `recebido/codigo-2-pagina-1.txt`, sem ser importada e sem os tempos abertos. Ela trazia um aviso num cenário ("duvida sobre a resposta"), que não precisou de decisão de anulação, porque a sessão não entrou. A linha de base deixa de ser feita pelos três nomes da decisão 130: um deles foi substituído por um quarto integrante do grupo.

### 90. Quem fez a sessão da página 2 já tinha lido a lista dos cenários, e a sessão veio sem o treino de seletor: ela entra na leitura?
- **Estado:** fechada em 24/11/2026
- **Quem decide:** Eric
- **Aberta em:** 24/11/2026
- **O que é:** No código da página 2 (`recebido/codigo-4-pagina-2.txt`, sessão de 18/11/2026), o perfil responde que a pessoa já tinha lido a lista dos cenários ou as causas esperadas, e o treino sem cronômetro traz só a parte de contrato: o exercício de seletor não foi feito. A página avisa quem responde que leu a lista para falar com o facilitador antes de seguir; a sessão seguiu. Não havia substituto para essa página.
- **Por que importa:** Quem leu a lista conhece as causas que os cenários esperam, o que pode ajudar no acerto; quem não fez o treino de seletor chega aos quatro cenários de localizador sem ter visto como a página confere um seletor, o que pode atrapalhar. Sem essa sessão a linha de base fica com duas pessoas.
- **Opções:**
  - (a) A sessão entra, e a leitura declara as duas coisas: a pessoa já tinha lido a lista e não fez o treino de seletor. A linha de base fica com três pessoas.
  - (b) A sessão não entra, e a leitura fecha com duas pessoas, declarado como desvio do plano.
  - (c) Outra pessoa do grupo, que não leu a lista, faz a página 2 até 27/11/2026, usando a folga do calendário; a leitura das pessoas espera.
- **Recomendação:** (a). É o que o protocolo diz para quem leu a lista quando não há substituto, e a escolha é feita sem ver os tempos nem os acertos da sessão.
- **Decisão:** (a), pelo Eric em 24/11/2026, no quadro (decisão 150): "Entra, declarada (Recomendado)". A sessão foi importada como o integrante 2, e o comando `importar` avisou as duas coisas.

### 91. O veredito do Task Success depende da sessão de um integrante só: como a leitura trata isso?
- **Estado:** fechada em 24/11/2026
- **Quem decide:** Eric
- **Aberta em:** 24/11/2026
- **O que é:** Pelas regras do plano, a leitura deu o agente mais rápido nos dez cenários (teste dos sinais, p = 0,0020) e com mais Task Success: 49 de 50 execuções contra 14 de 30 tentativas das pessoas, com a parcela do agente maior nos dez cenários (p = 0,0020; `resultados_alvo/fase5/medicao.json`). A sessão do integrante 2 teve 0 de 10 cenários corrigidos e 6 sem fim de cronômetro (`manual.json`, campo `por_integrante`); é a sessão da ficha 90, de quem já tinha lido a lista e não fez o treino de seletor. Numa conta de rascunho, feita depois de ver os números e fora das regras L1 a L15, sem essa sessão as pessoas ficam com 14 de 20, a parcela do agente é maior em 5 cenários e igual em 5, e o teste dos sinais dá p = 0,0625: o Task Success fica sem veredito. No tempo nada muda: sem ela o agente continua mais rápido nos dez cenários. Sem a sessão do integrante 1 ou sem a do integrante 3, os dois vereditos continuam.
- **Por que importa:** O resultado do Task Success que iria para o TCC ("o agente resolveu mais cenários que as pessoas") se apoia numa sessão em que a pessoa entregou pouco. Quem lê precisa saber disso, e a regra L14 do plano só deixa anular uma medida por falha do protocolo anotada na hora, não pelo resultado.
- **Opções:**
  - (a) A leitura fica como as regras deram, e o relatório, o painel e o TCC dizem ao lado que o veredito do Task Success depende de uma sessão só, com a conta sem ela marcada como feita depois de ver os números. O resultado central da fase passa a ser o do tempo.
  - (b) A sessão do integrante 2 sai da leitura agora, depois de vista, contra a regra L14 e a decisão 150; fica como desvio declarado. O Task Success fica sem veredito e a linha de base, com duas pessoas.
  - (c) Outra pessoa do grupo, que não leu a lista, faz a página 2 até 27/11/2026, e a leitura é refeita com ela; a sessão de hoje fica registrada à parte. Também é escolha feita depois de ver os números, e adia o fechamento.
- **Recomendação:** (a). As regras foram fixadas antes das medidas para o resultado não ser escolhido depois; o que cabe agora é dizer com clareza do que o veredito depende.
- **Decisão:** (a), pelo Eric em 24/11/2026, no quadro (decisão 151): "Fica como está, declarado (Recomendado)". A conta sem cada integrante entra na leitura como tabela gerada por script, marcada como exploratória, em pacote próprio; até lá os números dela citados aqui são os da conta de rascunho.

<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026, revisão geral antes de fechar o projeto) com as fichas 92 a 95, perguntadas ao Eric no quadro e fechadas no mesmo dia (decisões 152 a 155): se o hub central e a integração com o Git entram antes da entrega, até onde provar o instalador único, se os nomes dos integrantes da linha de base continuam nos textos públicos e o que fazer com a senha de e-mail que está no código do site legado.
     ! Motivo: o Eric pediu em 25/11/2026 uma revisão geral antes de fechar ("verificar se falta algo no geral do projeto"). A revisão comparou os planos aprovados, o documento do TCC, o README e as decisões adiadas com o que está feito, e estas quatro coisas são escolha dele, não acerto de texto; sem as fichas, o roadmap e o README continuariam prometendo o hub e o macOS sem ninguém ter decidido. Pela decisão 154, a Decisão da ficha 72 e o comentário dela deixaram de citar os nomes dos três integrantes da linha de base manual, que ficavam públicos ao lado do resultado de cada integrante. -->
## Abertas em 25/11/2026 (revisão geral antes de fechar o projeto)

### 92. O hub central e a integração com o Git entram antes da entrega de 02/12/2026?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O plano da Pós-Fase 4 (`claude-memoria/plano-aprovado-pos-fase-4.md`) deixou dois pacotes para depois da Fase 5: o Q6, o hub central (uma página que junta, para cada caso, o relatório, a árvore de decisão e a trilha, à imagem de uma pull request), e o Q7, que liga a escolha dos cenários pela mudança do Git ao executor e ao hub. A Fase 5 foi lida em 24/11/2026 e nenhum dos dois começou: do Q7 só existe o protótipo `Programacao/AgenteCore/experimentos/impacto_git.py`, feito no Q4. Esperam pelo hub o trace do Playwright na falha, a aba "Cérebro ao vivo" e o explorador da trilha (decisão 93) e o estudo do `visual-explainer` (decisão 126). Também ficaram para depois da Fase 5 a conferência em código que desmente a causa respondida (decisão 119) e o analista de documentação (decisão 121).
- **Por que importa:** A última reunião com o orientador é 02/12/2026, e o documento do TCC ainda pede o pacote Q8: o texto final e o Word. O que não for feito precisa aparecer no texto como trabalho futuro, com o motivo; hoje o roadmap e o README ainda tratam o hub como o próximo passo.
- **Opções:**
  - (a) Os cinco viram trabalho futuro declarado no documento do TCC, no roadmap e no README, sem código novo. A Pós-Fase 4 fecha com os pacotes Q0 a Q5 e o Q8.
  - (b) Sai só um hub mínimo: uma página parada por caso, com o relatório, a árvore e a trilha que já existem, sem Git e sem acompanhar a corrida ao vivo. O resto vira trabalho futuro.
  - (c) O Q6 e o Q7 são feitos inteiros antes do Q8, com o risco de o texto final ficar para os últimos dias.
- **Recomendação:** (a). Nada do que a Fase 5 mediu depende do hub, e a semana que resta é do texto final.
- **Decisão:** (c), pelo Eric em 25/11/2026, no quadro (decisão 152): "Fazer Q6 e Q7 inteiros". Foi contra a recomendação. O Q6 e o Q7 passam a ser feitos antes do Q8, e o risco de o texto final ficar para os últimos dias fica registrado. A conferência em código (decisão 119) e o analista de documentação (decisão 121) continuam sem data; se não forem feitos, o Q8 os declara como trabalho futuro.

### 93. Até onde provar o instalador único antes da entrega, e o que o README promete?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O `README.md` (seção "Instalar e rodar") diz "Precisa de Windows 10/11, Linux ou macOS". O que tem prova gravada em `Documentacao/memorial/5-metodo-e-ferramental/dados/instalador/celulas/`: o Windows da máquina-alvo como ela está (célula ALVO, 19/11/2026, até o nível N4, o mais alto) e o Linux pelo WSL (Ubuntu 24.04 até o N4; as outras distribuições até o N3 ou o N1). Não há prova em Windows recém-instalado (pacote I4, pelo Sandbox e por máquina virtual), em macOS (pacote I5, pelas máquinas do GitHub Actions; a pasta `.github/workflows/` não existe) nem em Windows 10 (pacote I6, no computador de um integrante). O pacote I7 (relatório, README e `DETALHES-TECNICOS.md`) também não foi feito, e a seção "Instalação em detalhe" do DETALHES ainda descreve o instalador antigo.
- **Por que importa:** Quem clona o repositório lê uma promessa que só tem prova em dois ambientes, e instalar em máquina nova é o que o instalador único se propôs a garantir (pedido do Eric de 18/11/2026).
- **Opções:**
  - (a) I5 e I7. Um fluxo do GitHub Actions instala e roda a prova em Windows, Ubuntu e macOS recém-criados, nas máquinas do GitHub; começa com um commit e um push do Eric. O README e o DETALHES passam a dizer o que foi provado em cada sistema. O I4 e o I6 ficam declarados como não testados.
  - (b) Tudo: I4, I5, I6 e I7. Pede um reinício da máquina do Eric para ligar o Sandbox e o Hyper-V, as células rodadas pela janela dele e o computador de um integrante com Windows 10.
  - (c) Só o I7. Nada novo é testado; o README passa a dizer que há prova no Windows da máquina-alvo e no Linux pelo WSL, e que macOS e Windows recém-instalado não foram testados.
- **Recomendação:** (a). É a prova mais barata em máquina nova nos três sistemas, e não ocupa a máquina do Eric na semana do texto final.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 153): "Actions e texto (Recomendado)". O I4 e o I6 ficam declarados como não testados no README, no DETALHES e no relatório do instalador.

### 94. Os nomes dos três integrantes da linha de base manual continuam nos textos públicos?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** A decisão 130 registrou quem faria a linha de base manual, e os três nomes aparecem juntos em `roadmap.md`, neste arquivo, em `1-decisoes-e-historico/decisoes.md` e no painel (`Documentacao/dashboard/painel-do-projeto.html`). Nenhum arquivo liga nome a número de integrante ou de página, e a decisão 149 diz que um dos três foi substituído por um quarto, sem dizer qual. Mas também são públicos o resultado de cada integrante pelo número (`resultados_alvo/fase5/manual.json`, campo `por_integrante`), o perfil que cada um respondeu (`resultados_alvo/fase5_manual/participantes.json`), a frase de que um integrante não corrigiu nenhum cenário e o registro de que um dos três conhece o código do site. Quem conhece o grupo consegue juntar as peças e reduzir os candidatos.
- **Por que importa:** O plano da Fase 5 prometeu que a leitura não leva nome, porque o repositório é público. Os nomes entraram no histórico do Git com o commit de 25/11/2026 (`8f7b279e`), já enviado; tirá-los dos arquivos de hoje não os tira do histórico.
- **Opções:**
  - (a) Trocar os nomes por "três integrantes do grupo" nos arquivos de hoje (roadmap, pendências, decisões, painel e os testes que os citarem), com a tag dizendo o que mudou. O histórico do Git continua com eles, e isso fica dito.
  - (b) Deixar como está e registrar que o grupo aceita aparecer.
  - (c) Além de (a), reescrever o commit de 25/11/2026 para tirar os nomes do histórico. Pede `git push --force`, que é comando destrutivo e só o Eric roda.
- **Recomendação:** (a). Custa pouco e tira os nomes da versão que as pessoas leem; (c) reescreve histórico público por um ganho pequeno.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 154): "Tirar dos textos (Recomendado)". Os nomes saíram do roadmap, deste arquivo e das decisões no mesmo dia, e o painel foi regerado. Os dois testes que citam os nomes ficam como estão, porque é com eles que a bateria acusa um nome que apareça na página da sessão ou no painel. O histórico do Git continua com os nomes.

### 95. A senha de e-mail que está no código do site legado ainda vale?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** `Programacao/CobaiaFront/rodape_contato_envia.php` (linhas 13 e 14) traz o usuário e a senha de uma conta de e-mail, usada pelo formulário de contato do site legado, e `rodape.php` (linha 25) traz outro endereço. O arquivo está no repositório público pelo menos desde 31/08/2026. O `SECURITY.md` (linha 9) cita "credencial SMTP no código-fonte" como fraqueza conhecida do site, que é mantido como veio. O endereço aparece também em relatórios e trilhas gravados pelas corridas, em `Programacao/AgenteCore/experimentos/resultados_alvo/`.
- **Por que importa:** Se a senha ainda vale, qualquer pessoa que abra o arquivo entra na conta. Apagar o valor do arquivo não resolve, porque ele continua no histórico do Git; o que resolve é o dono da conta trocar a senha.
- **Opções:**
  - (a) O dono da conta troca a senha, ou confirma que ela já não vale, e o `SECURITY.md` passa a dizer que a credencial do código não dá acesso a nada. O arquivo do site fica como veio.
  - (b) Além de (a), o valor no arquivo vira um de mentira, com a tag explicando; o formulário de contato do site deixa de mandar e-mail, e o site deixa de estar exatamente como veio.
  - (c) Deixar como está.
- **Recomendação:** (a). Resolve o risco de verdade sem mexer no site que serve de cobaia.
- **Decisão:** (c), pelo Eric em 25/11/2026, no quadro (decisão 155): "Deixar como está". Foi contra a recomendação. Não foi conferido se a senha ainda vale.

<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026) com a ficha 96, do fechamento da Fase 5, perguntada ao Eric no quadro e gravada já fechada.
     ! Motivo: o rito das fases pede a decisão do Eric para fechar uma fase; ele pediu antes uma revisão geral do projeto, feita pela sessão principal em 25/11/2026, e depois respondeu a ficha. Sem ela, o estado "Concluída" do roadmap e do README e o anexo dos desvios no plano aprovado não teriam de onde sair. -->
## Aberta pelo fechamento da Fase 5 (25/11/2026)

### 96. A Fase 5 pode ser fechada?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** Os pacotes F0 a F6 do plano da Fase 5 (`claude-memoria/plano-aprovado-fase-5.md`) estão feitos: o agente foi medido na corrida 28b, as três sessões das pessoas foram lidas, a comparação saiu pelas regras fixadas antes, e o resultado está no relatório da fase, no painel, no README e no documento do TCC. Perguntado em 25/11/2026 se a fase fechava antes ou depois da reunião com o orientador, o Eric pediu primeiro uma revisão geral do projeto, que a sessão principal fez no mesmo dia. Fechar a fase é gravar no plano aprovado o anexo com os desvios 1 a 38, sem reescrever o texto, rodar a verificação da seção 14 do plano, com as baterias que usam o banco, limpar os textos antigos que tratavam a medida como futura e passar o estado a "Concluída" no roadmap e no README.
- **Por que importa:** Enquanto a fase aparece "Em andamento", o painel e o README dizem que a medida central do TCC ainda está sendo feita. E três coisas do documento do TCC não são da fase e precisam ficar declaradas como pendentes em outro lugar, para não se perderem: o Word, o corte do resumo, que está acima das 500 palavras, e as frases da Fase 4 que ainda dão corridas como pendentes.
- **Opções:**
  - (a) Fechar agora: a fase passa a "Concluída em 25/11/2026", com o anexo dos desvios, e o Word, o corte do resumo e as frases da Fase 4 ficam declarados como trabalho do pacote Q8 da Pós-Fase 4.
  - (b) Ainda não: a fase continua "Em andamento"; só os textos antigos são limpos e as baterias rodam, sem mudar o estado.
- **Recomendação:** (a). O que o plano da fase pedia está feito e conferido, e o que falta no documento do TCC é do pacote Q8, que tem o Word como entrega.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 156): "Sim, fechar (Recomendado)". O anexo dos desvios foi gravado no plano aprovado no mesmo dia, copiado por script do livro-razão da fase, e o roadmap, o README e `DETALHES-TECNICOS.md` passaram a dar a fase como concluída.

<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026, Pós-Fase 4, pacote Q6) com a ficha 97, o desenho de construção do hub central, perguntada ao Eric no quadro e gravada já fechada.
     ! Motivo: o plano aprovado (seção 3.6) diz o que o hub tem, mas não em que arquivos, em quantas etapas, como se testa nem o que sai primeiro se o prazo apertar; a decisão 152 pôs o hub antes do texto final, com a última reunião em 02/12/2026, e sem a ficha a ordem de corte ficaria só no quadro da sessão. -->
## Aberta pelo pacote Q6 da Pós-Fase 4 (25/11/2026)

### 97. O hub central (pacote Q6) pode ser construído pelo desenho apresentado?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O plano da Pós-Fase 4 (`claude-memoria/plano-aprovado-pos-fase-4.md`, seção 3.6) descreve o hub central: uma página local, à imagem da revisão de uma pull request (o pedido de revisão de uma mudança, no GitHub e no Azure DevOps), onde o analista lê o relatório de cada caso, comenta e dá o veredito. O desenho de construção apresentado no quadro tem cinco partes. (1) A página, servida pelo `http.server` do Python só em `127.0.0.1`, lista os casos com diagnóstico gravado nas trilhas das corridas 18d (`fase4_tela_v4`), 21d (`fase4_ensaio_v4`), 24 (`fase4_ineditos`) e 28b (`fase5_agente_b`) e mostra, por caso, o relatório v3 em blocos com a evidência ao lado (a resposta da API, a árvore da tela, o contrato e os verbetes pela camada de leitura), a árvore de decisão e a trilha; cada caso é montado na hora, da trilha gravada, pelas funções dos pacotes Q1 e Q3, e nada é escrito nas pastas das corridas. (2) A revisão: comentário preso a um trecho, comentário geral, conversas com estado (ativa, resolvida, não será tratada), rascunho enviado junto com o veredito de cinco valores, o agente só comenta, a sugestão "a causa é outra", os campos severidade, prioridade e estado da seção 5.5 do syllabus, e as iterações do mesmo caso com "o que mudou" e marca de lido que cai quando chega iteração nova; tudo gravado em um arquivo por caso, só com acréscimo, em `Programacao/AgenteCore/experimentos/resultados_alvo/hub/revisoes/`. (3) Os três itens da decisão 93: a gravação do Playwright (o trace) só quando o roteiro falha, como opção nova no `navegador.py` e no `executar_fase4.py`, desligada por padrão; a aba "Cérebro ao vivo", que lê `progresso.json` e o último diagnóstico da trilha da corrida em andamento; e o explorador da trilha v2. (4) Os botões: abrir a árvore, ver a barra de progresso e rodar os cenários; o de rodar só dispara o `rodar_fase4.ps1` quando o hub é aberto com `--permitir-execucao`, e sem isso mostra o comando para copiar. (5) O estudo do `visual-explainer` (decisão 126): leitura dos moldes do plugin e nota no Memorial com o que se aproveita na página. Arquivos novos em `Programacao/AgenteCore/experimentos/`: `hub_dados.py`, `hub_revisao.py`, `hub_pagina.py`, `hub.py` e `testar_hub.py`. Testes escritos antes, sem modelo e sem banco: Python puro para os dados e a revisão, e o Chromium do Playwright, sem janela, abrindo a página de verdade. Quatro etapas: dados e revisão; servidor e página; os três itens da decisão 93 e os botões; estudo, documentação e painel.
- **Por que importa:** A decisão 152 pôs o hub e a integração com o Git antes do texto final, e a última reunião com o orientador é 02/12/2026. Se o desenho não disser o que sai primeiro quando o prazo apertar, o corte é decidido na pressa, e o texto do TCC pode descrever uma parte que não ficou pronta.
- **Opções:**
  - (a) Construir como está, nas quatro etapas, com a meta de fechar o Q6 em 27/11/2026 e o Q7 em 28/11/2026. Se o prazo apertar, o corte segue esta ordem, com aviso por ficha: o botão que dispara a corrida (fica o comando para copiar), a atualização automática do "Cérebro ao vivo" (fica a leitura do estado ao abrir a aba), o "o que mudou" entre iterações (fica a lista das iterações) e os rótulos de comentário.
  - (b) Só o núcleo: começar já sem esses quatro itens, que viram trabalho futuro declarado, com mais folga para o Q7 e para o Q8.
- **Recomendação:** (a). As quatro partes da lista de corte são pequenas e ficam por último na ordem de construção; se faltar tempo, sai o que ainda não foi feito, sem refazer nada.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 157): "Construir como está (Recomendado)".

<!-- ! Alteração de IA - Revisar: ficha 98 acrescentada em 25/11/2026 (qual ODS da ONU o projeto declara nos slides e no banner da apresentação).
     ! Motivo: o orientador pediu que cada equipe informe o ODS considerado no projeto, e o Eric pediu a pesquisa em 25/11/2026; a pesquisa (`2-pesquisa-e-literatura/ods-do-projeto.md`) achou três metas que se sustentam e descartou as que pedem medida que o projeto não fez, e a escolha entre elas é dele. -->
### 98. Qual ODS da ONU o projeto declara nos slides e no banner?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O orientador pediu que cada equipe informe qual Objetivo de Desenvolvimento Sustentável (ODS) da ONU foi considerado no projeto, nos slides e no banner da apresentação. A pesquisa está em `2-pesquisa-e-literatura/ods-do-projeto.md`: cruzou o texto oficial das metas, na página das Nações Unidas no Brasil, com o que o repositório mostra que o projeto fez e mediu. O encaixe mais forte é o ODS 9 (Indústria, Inovação e Infraestrutura), meta 9.5, que fala de fortalecer a pesquisa científica e as capacidades tecnológicas e de incentivar a inovação. Depois vêm o ODS 8 (Trabalho Decente e Crescimento Econômico), meta 8.2, de produtividade por modernização tecnológica e inovação, onde cai o tempo de reparo medido na Fase 5, e o ODS 17 (Parcerias e Meios de Implementação), meta 17.6, de acesso compartilhado à ciência e à tecnologia, pelo código aberto. Os ODS 4, 10, 12 e 13 foram descartados, com o motivo: o projeto não mediu energia, clima, inclusão nem formação de pessoas.
- **Por que importa:** A banca pode perguntar por que aquele ODS. Nenhum deles tem indicador medido pelo projeto: o vínculo é por afinidade, e declarar um ODS que pede uma medida que o projeto não fez, como a de energia, abre uma pergunta sem resposta.
- **Opções:**
  - (a) ODS 9, meta 9.5, como o ODS do projeto, e ODS 8, meta 8.2, como apoio. O slide e o banner levam o 9 em destaque e o 8 numa linha.
  - (b) Só o ODS 9, meta 9.5.
  - (c) Os três: ODS 9 (9.5) em destaque, com ODS 8 (8.2) e ODS 17 (17.6) como apoio.
- **Recomendação:** (a). A meta 9.5 descreve o que o trabalho é, e a 8.2 recebe o número central da Fase 5. A 17.6 é a mais fraca das três, porque fala de cooperação entre países, que o projeto não fez.
- **Decisão:** (c), pelo Eric em 25/11/2026, na sessão principal (decisão 159): "Os 3, enfatizando na questão de código fonte aberto e documentado, facilitando o acesso". Os três ODS entraram no último parágrafo da Justificativa do documento do TCC e numa seção do README, com o destaque no código aberto e documentado; os textos prontos para o slide e para o banner estão no levantamento.

<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026, Pós-Fase 4, pacotes Q6 e Q7) com a ficha 99: a corrida curta, com o modelo, que prova a seleção pelo Git e o trace na falha numa execução de verdade. Os números vêm de `resultados_alvo/fase4/conferencia_git.json` e do cabeçalho de `resultados_alvo/fase5_agente_b/trilha_cenarios.jsonl`, lidos por script.
     ! Motivo: os dois pacotes foram provados sem o modelo e sem as cobaias, e a corrida com o modelo só o Eric lança, da janela dele, com o aplicativo fechado (decisão 112); sem a ficha, o que falta provar ficaria só no relato da sessão. -->
## Aberta pelos pacotes Q6 e Q7 da Pós-Fase 4 (25/11/2026)

<!-- ! Alteração de IA - Revisar: (25/11/2026) a ficha 99 foi fechada com a leitura da corrida curta; os números vêm de `resultados_alvo/fase4_fumaca_q7/` (`fase4.log`, `impacto_git.json`, `cenarios.jsonl`, `conferencia_git.json`, `traces/`) e de `resultados_alvo/hub/commits_testados.jsonl`, lidos por script.
     ! Motivo: a corrida rodou inteira e a leitura não acusou problema; a ficha previa fechar quando a corrida fosse lida. -->
<!-- ! Alteração de IA - Revisar: (25/11/2026, noite) a ficha 99 ganhou a resposta do Eric, pela opção (a), decisão 163; o Estado continua `aberta`.
     ! Motivo: a própria ficha diz que ela fecha depois de a corrida ser lida; o que falta agora é a corrida, que o Eric lança da janela dele. -->
### 99. A corrida curta que prova a seleção pelo Git e o trace na falha roda agora?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O hub central (pacote Q6) e a seleção de cenários pelo Git (pacote Q7) foram feitos e testados sem o modelo e sem as cobaias. Duas coisas só uma corrida de verdade prova. A primeira é o trace do Playwright (a gravação que o navegador faz de cada passo do roteiro) gravado só quando o roteiro falha: ele foi provado numa página local que falha de propósito e nos pontos em que o `executar_fase4.py` o chama, mas nenhuma corrida com as cobaias o gravou. A segunda é a seleção decidindo a corrida: os testes usam um repositório temporário, e a conta sobre o histórico (`resultados_alvo/fase4/conferencia_git.json`) é retrospectiva, porque nenhuma seleção rodou. O lançador `Programacao/AgenteCore/experimentos/rodar_fumaca_q7.ps1` faz a prova em quatro passos: roda os dez cenários do ensaio, uma repetição de cada, com `-Selecao git -Desde 717f68c2 -TraceNaFalha` (como nenhuma rodada completa está registrada, a regra 2 manda rodar os dez); mostra o que a seleção decidiria em seguida, com o commit da corrida já registrado (o esperado é "nada a rodar"); confere a corrida contra a rodada completa da corrida 28b (`impacto_git.py --conferir`); e lista os traces gravados. A corrida 28b levou 64 minutos para 50 execuções, então dez execuções ficam perto de um quarto de hora, mais a bateria `testar_fase4.py`, que o `rodar_fase4.ps1` roda antes. Com o trace ligado os tempos não valem como medida, e a leitura vai para a pasta da própria corrida (`fase4_fumaca_q7`), nunca para `resultados_alvo/fase4`.
- **Por que importa:** Sem a corrida, o texto do TCC tem de dizer que o trace e a ligação da seleção ao executor foram provados em teste, e não numa execução do agente. O plano da Pós-Fase 4 previa "máquina por minutos" para o pacote Q7. A última reunião com o orientador é 02/12/2026, e o pacote Q8, o texto final, ainda está por fazer.
- **Opções:**
  - (a) Rodar agora: o Eric fecha o aplicativo Claude e o VS Code e roda, numa janela do PowerShell, `powershell -ExecutionPolicy Bypass -File "C:\Users\Eric.Derre\Documents\TCC\Programacao\AgenteCore\experimentos\rodar_fumaca_q7.ps1"`. Na sessão seguinte o Claude lê `fase4_fumaca_q7/impacto_git.json`, a conferência e a pasta `traces/`, registra o resultado e fecha a ficha.
  - (b) Rodar depois do texto final, se sobrar tempo antes de 02/12/2026; até lá o roadmap e o TCC dizem "provado em teste".
  - (c) Não rodar: o trace com as cobaias e a seleção numa corrida de verdade ficam declarados como não exercitados, com o motivo.
- **Recomendação:** (a). São minutos de máquina, o lançador faz tudo num comando, e é a única prova dos dois pacotes que não depende de mim.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro da sessão principal (decisão 163): "Rodar agora (Recomendado)". A corrida rodou em 25/11/2026, das 22:27 às 22:42 (14 minutos pelo `.ps1`, com a bateria `testar_fase4.py`; 824 s medidos pelo executor), lançada pelo Eric com o `rodar_fumaca_q7.ps1`; o log registra o Ollama 0.40.16 e 7,8 GB de RAM livre na checagem. O que ela provou: (1) a seleção decidiu a corrida: como nenhuma rodada completa estava registrada, a regra 2 mandou rodar os 10 cenários (`impacto_git.json`, modo `completa`; do commit `717f68c2` ao `35617a47`, 1034 arquivos alterados, 0 nas pastas das cobaias); (2) o commit testado entrou no registro (`resultados_alvo/hub/commits_testados.jsonl`), e a decisão seguinte, com ele registrado, é "nada a rodar"; (3) o trace do Playwright foi gravado só onde o roteiro falhou: 8 arquivos em `traces/` (39,6 MB ao todo), um para cada cenário em que a conferência do roteiro ou o passo do localizador falhou, e nenhum nos 2 cenários detectados só pela resposta da API (`contrato-escala_ou_unidade_errada` e `contrato-type_drift`), em que o roteiro passa; (4) a conferência contra a corrida 28b não tem cenário deixado de fora, e tem um resultado diferente: `contrato-malformed_json` teve Task Success aqui e 4 de 5 na 28b. Task Success em 10 de 10 execuções; os tempos não valem como medida, porque o trace estava ligado e a corrida é parcial. O hub abre a corrida com `python hub.py --corridas fase4_fumaca_q7` e entrega os traces. Continua sem prova uma seleção parcial rodando de verdade (desvio 11 do plano).

## Abertas pela primeira execução do instalador no GitHub Actions (25/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 100 e 101 acrescentadas em 25/11/2026, já fechadas, com as respostas do Eric no quadro da sessão do instalador único.
     ! Motivo: a primeira execução do fluxo `.github/workflows/instalador.yml` (execução 45650086543 do GitHub Actions, commit `9badcba8`) falhou nas quatro máquinas, e a fórmula do Homebrew mostrou o MariaDB 13.1.2, fora da faixa que o `versoes.json` aceita; as duas escolhas mudam o instalador e ficam registradas com as opções que foram oferecidas. -->

### 100. A primeira execução do instalador no GitHub falhou nas quatro máquinas: o que consertar antes da entrega?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O fluxo `.github/workflows/instalador.yml` rodou pela primeira vez em 25/11/2026 (execução 45650086543 do GitHub Actions, commit `9badcba8`), e as quatro células falharam, com a evidência gravada. No Ubuntu (`CI-UBU`) o instalador parou de propósito: a máquina do GitHub já traz o MySQL 8.0, e o instalador não deixa o `apt-get` remover o banco de ninguém ("Packages need to be removed but remove is disabled"). No Windows (`CI-WIN`) o instalador aceitou o `mysql.EXE` do MySQL 8.4 da máquina como se fosse o cliente do MariaDB, não instalou o MariaDB e parou em "Não foi possível subir o MariaDB"; o `install.cmd` ainda saiu com código 0. No macOS (`M-15` e `M-15I`) o Homebrew instalou e ligou o MariaDB, mas o root do banco só entra pelo usuário root do sistema; o instalador leu essa recusa como banco desligado e parou na mesma mensagem.
- **Por que importa:** Pela decisão 153, o GitHub Actions é a única prova do instalador em máquina nova antes da entrega de 02/12/2026. Cada rodada de conserto pede um commit e um push do Eric.
- **Opções:**
  - (a) Os três. Ubuntu: a célula tira o MySQL da máquina do GitHub antes do instalador, declarado no relatório. macOS: o instalador passa a tratar o root do banco como já faz no Linux. Windows: ele só aceita um cliente que seja MariaDB e, se só houver MySQL, usa o MariaDB portátil. Pode pedir duas ou três rodadas de push.
  - (b) Só Ubuntu e macOS. O Windows fica com a falha gravada e explicada no relatório, porque o caminho do Windows era do pacote I4, que saiu de antes da entrega.
  - (c) Nenhum, só relatar. A evidência entra como está, e o relatório, o README e o `DETALHES-TECNICOS.md` passam a dizer que o instalador não funcionou no macOS nem no Windows do GitHub, com a causa de cada um.
- **Recomendação:** (a). Os dois defeitos são do instalador e apareceriam na máquina de qualquer pessoa que já tivesse um MySQL no Windows ou que usasse um Mac; o do Ubuntu é da célula, e o comportamento do instalador ali está certo.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 160): "Os três (Recomendado)". O conserto do macOS leva o sistema para o mesmo fluxo por família de pacotes que o Linux usa, como a seção 3 do plano aprovado do instalador já previa (`claude-memoria/plano-aprovado-instalador-unico.md`).

### 101. Qual MariaDB o instalador instala no macOS?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** No macOS o instalador pede o MariaDB ao Homebrew (o gerenciador de pacotes do Mac). A fórmula comum, `mariadb`, acompanha a versão mais nova e em 25/11/2026 estava na 13.1.2 (arquivo `Formula/m/mariadb.rb` do repositório público do Homebrew). O `versoes.json` do projeto aceita o MariaDB da série 10.6 até a 13.0, e o projeto foi testado na 11.8.9. Num Mac atualizado o instalador faria tudo e, no fim, pararia com "a versão de mariadb impede seguir". O Homebrew também tem a fórmula `mariadb@11.8`, da série testada.
- **Por que importa:** O instalador do macOS quebraria a cada série nova do MariaDB no Homebrew, sem que nada no projeto tivesse mudado.
- **Opções:**
  - (a) O 11.8 do Homebrew. O instalador instala a fórmula `mariadb@11.8`, a mesma série testada no projeto e a mesma do zip do Windows, e deixa de depender da versão do dia. Custa um pouco mais de código, porque essa fórmula não entra sozinha no PATH. Se o Mac já tiver um MariaDB, ele fica como está e a faixa de versão é conferida.
  - (b) O do dia, e medir. Instala o `mariadb` comum; se a máquina do GitHub trouxer o 13.1, a célula grava até onde o site funciona, o instalador para no fim por causa da versão, e depois a faixa aceita é alargada com essa evidência. Pode custar uma rodada a mais de push.
  - (c) Acima da faixa só avisa. Para PHP, MariaDB e Python, que não afetam as medidas, versão mais nova que a faixa vira aviso e não interrompe a instalação. Muda a regra da decisão 139 nos três sistemas.
- **Recomendação:** (a). É a série em que o projeto foi testado, e a escolha não muda a regra das versões (decisão 139).
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 161): "O 11.8 do Homebrew (Recomendado)".

<!-- ! Alteração de IA - Revisar: ficha 102 acrescentada em 25/11/2026, já fechada, com a resposta do Eric no quadro da sessão do instalador único.
     ! Motivo: ao conferir as fórmulas do Homebrew para o conserto do macOS (decisão 161), o bloco `bottle` de `php`, `mariadb` e `mariadb@11.8` só trazia pacote pronto para Apple Silicon e Linux; o que o projeto promete para o Mac com processador Intel muda o README e o relatório, e a escolha fica registrada com as opções oferecidas. -->

### 102. O que o projeto diz sobre o Mac com processador Intel?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** No macOS o instalador pede o PHP e o MariaDB ao Homebrew (o gerenciador de pacotes do Mac). Em 25/11/2026 as fórmulas `php`, `mariadb` e `mariadb@11.8` do repositório público do Homebrew (`Formula/p/php.rb`, `Formula/m/mariadb.rb`, `Formula/m/mariadb@11.8.rb`) só traziam pacote pronto para Mac com Apple Silicon e para Linux; nenhum para Mac com processador Intel. Num Mac Intel com o Homebrew atualizado, o `brew install` compila os dois programas do código-fonte, o que pode levar mais de uma hora. A célula de teste do Mac Intel (`M-15I`, máquina `macos-15-intel` do GitHub Actions) roda numa imagem antiga, de 24/08/2026, que na primeira execução ainda trouxe o MariaDB 12.3.3 pronto.
- **Por que importa:** O README dizia macOS sem distinguir o processador. Quem tem um Mac Intel pode esperar mais de uma hora de compilação, ou ver a instalação falhar, sem nada no texto avisar; e a célula `M-15I` pode passar dos 60 minutos que o instalador tem dentro dela.
- **Opções:**
  - (a) Melhor esforço, e a célula fica. A `M-15I` continua no fluxo e o relatório grava o que acontecer. O README e o `DETALHES-TECNICOS.md` passam a dizer que o Mac Intel é melhor esforço, como o Fedora: o instalador roda, mas depende de o Homebrew compilar o PHP e o MariaDB.
  - (b) Tirar a célula Intel. A `M-15I` sai do fluxo e o Mac Intel fica declarado como não testado; sobra só o Mac com Apple Silicon (`M-15`), que prova até o nível N3 com o modelo pequeno, e nenhum Mac roda o `qwen2.5:7b` na prova.
  - (c) Deixar como suportado. Nada muda no texto; se o Homebrew compilar do código e passar dos 60 minutos, a célula falha e o assunto volta depois da segunda execução.
- **Recomendação:** (a). O texto passa a dizer o que o Homebrew entrega hoje, e a célula continua medindo o que acontece de verdade na máquina Intel do GitHub.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 162): "Melhor esforço, célula fica (Recomendado)".

## Abertas pelo pacote Q8, o texto final e a entrega (25/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 103 a 107 abertas em 25/11/2026 pela sessão do pacote Q8 da Pós-Fase 4, uma por decisão que só o Eric pode tomar antes de o Word e o PDF do TCC serem gerados.
     ! Motivo: a decisão 158 manda gerar o Word e o PDF uma vez só; a leitura do que é "marcação de IA", o texto dos agradecimentos, quem respondeu o relatório 1 da sessão de 05/11/2026, a banca da folha de aprovação e a hora de gerar mudam o arquivo entregue e não podem ser supostos. -->
<!-- ! Alteração de IA - Revisar: fichas 103 a 107 fechadas em 25/11/2026 com as respostas que o Eric deu uma a uma no quadro da mesma sessão (decisões 164 a 168); só o Estado e a Decisão de cada ficha mudaram.
     ! Motivo: sem a Decisão preenchida, o painel mostraria as cinco fichas abertas e o texto do TCC citaria respostas ainda não registradas. -->

### 103. O que sai dos arquivos entregues do TCC, e o que continua no texto?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** A decisão 158 manda entregar o TCC em PDF e em Word "sem nenhuma marcação de IA (inclusive as ocultas)". As marcações deste repositório são as tags `! Alteração de IA - Revisar` e as linhas `! Motivo:`, que no documento do TCC ficam em comentários do Markdown (`Documentacao/TCC - ABNT 14724 - V1.md`); o gerador (`ferramentas/gerar_tcc_docx.py`) nunca as leva para o Word. Em 25/11/2026 o gerador passou a gravar também as propriedades do arquivo (autor e último a salvar: os sete autores; título; sem empresa, gerente nem modelo de documento herdados do molde do orientador), e a conferência nova, `ferramentas/conferir_entrega_tcc.py`, acusa no `.docx` e no PDF qualquer tag, comentário do Word, texto oculto, alteração controlada ou propriedade que cite ferramenta de IA. Uma coisa não é marcação e continua no texto: o TCC declara, na seção 5.9 (Rastreabilidade e Apoio de Inteligência Artificial) e nas limitações (seção 6.9 e Conclusão), que um agente de apoio de inteligência artificial (Claude Code) ajudou a escrever código, documentação e as rodadas de pesquisa.
- **Por que importa:** É a única geração do Word e do PDF. Se a leitura estiver errada, o arquivo sai com algo que você não quer, ou sem a declaração que a banca espera encontrar sobre como o trabalho foi feito.
- **Opções:**
  - (a) Saem as tags, os comentários, o texto oculto e as propriedades herdadas do molde; o autor do arquivo passa a ser os sete autores; a declaração do apoio de inteligência artificial continua no texto (seções 5.9, 6.9 e 7).
  - (b) Igual à (a), mas as propriedades do arquivo ficam como o Word gravar: autor e último a salvar com o seu usuário do Windows.
- **Recomendação:** (a). As tags são instrumento de revisão do repositório e não interessam a quem lê o PDF; a declaração no texto é o que deixa o trabalho honesto com a banca sobre como foi feito, e tirá-la não é o que a decisão 158 pede.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro: "Tags e ocultos saem (Recomendado)" (decisão 164). Saem as tags, os comentários, o texto oculto e as propriedades herdadas; o autor do arquivo são os sete autores; a declaração do apoio de inteligência artificial continua no texto. A conferência `ferramentas/conferir_entrega_tcc.py` roda sobre o Word e o PDF antes da entrega.

### 104. Agradecimentos: o que o grupo quer?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** A seção AGRADECIMENTOS do documento do TCC traz só a frase "[Opcional. Versão provisória: o grupo decide se mantém a seção e o que escrever.]", desde a versão 1. É elemento opcional da NBR 14724, e do jeito que está ela sairia assim no Word final.
- **Por que importa:** A frase provisória não pode ir para a entrega, e o texto dos agradecimentos é do grupo, não de quem monta o documento.
- **Opções:**
  - (a) Usar o texto curto proposto, que você pode editar: "Ao Prof. Me. Rafael Oliveira Cotrin, pela orientação e pelas reuniões de acompanhamento ao longo do semestre. À Universidade Cidade de São Paulo e aos professores do Curso de Ciência da Computação. Ao analista de QA que leu e avaliou os relatórios do agente e as propostas de edição da biblioteca, sem ter participado do projeto. Às nossas famílias e aos colegas, pelo apoio durante o curso."
  - (b) Tirar a seção do documento.
  - (c) O grupo escreve, e você me passa o texto.
- **Recomendação:** (a). É sóbrio e cita quem de fato ajudou; a (c) se o grupo quiser algo pessoal.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro: "Texto proposto (Recomendado)" (decisão 165). O texto entrou na seção AGRADECIMENTOS de `Documentacao/TCC - ABNT 14724 - V1.md` no mesmo dia; o grupo pode editá-lo antes da geração.

### 105. Quem respondeu o relatório 1 da sessão de revisão de 05/11/2026?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O texto do TCC (seções 6.9 e 6.10.8) diz que, na sessão de revisão da corrida 22, em 05/11/2026, "o revisor, um integrante do grupo, respondeu o relatório 1", com 307 s de tempo medido, e aprovou o parecer do agente de apoio nos outros 10 relatórios (decisões 85 e 86). O registro da época (`Programacao/AgenteCore/experimentos/resultados_alvo/fase4/revisao_trilha_respostas.json`) diz que foi você. Nas duas revisões seguintes, a dos 36 relatórios (09 e 10/11/2026) e a das propostas da corrida 27 (16/11/2026), quem respondeu foi um analista de QA, e isso só ficou registrado certo depois de perguntado (decisões 114, 117 e 129). Para esta primeira ninguém perguntou.
- **Por que importa:** O documento afirma quem leu. Se não foi um integrante do grupo, a frase está errada num texto que vai para a banca.
- **Opções:**
  - (a) Fui eu: o texto fica como está.
  - (b) Foi outra pessoa: você diz quem, pelo papel, e o texto e o registro mudam.
- **Recomendação:** Não há: é um fato que só você sabe. A pergunta existe porque nas duas revisões seguintes a resposta foi outra.
- **Decisão:** (b), pelo Eric em 25/11/2026, no quadro: "Foi outra pessoa"; "O analista de QA"; "Leu fora, eu colei" (decisão 166). O relatório 1 foi respondido pelo analista de QA, que leu fora da página; os 307 s medem a troca entre os dois, e o tempo entra como não medido. O texto do TCC (seções 6.9 e 6.10.8) e a seção 9.5 do relatório da Fase 4 foram corrigidos; a declaração está em `Programacao/AgenteCore/experimentos/resultados_alvo/fase4/quem_leu_revisao_trilha.json`; o registro cru e a leitura gravada da sessão ficam como estão. Atualização do mesmo dia, feita depois: a leitura gravada (`leitura_revisao_trilha.json` e `.md`) deixou de ficar como estava e foi regerada por `avaliar_fase4.py --revisao`, que passou a aplicar a declaração; o registro cru e a planilha continuam como foram gravados.

<!-- ! Alteração de IA - Revisar: (25/11/2026) a Decisão da ficha 105 ganhou a atualização sobre a leitura gravada, regerada com a declaração de quem leu.
     ! Motivo: a ficha dizia que a leitura gravada ficava como estava, e ela dava o relatório 1 como respondido pelo revisor, com tempo medido. -->

### 106. A banca na folha de aprovação
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** A folha de aprovação (decisão 158) é montada pelo gerador com os autores, o título, a natureza do trabalho, a linha "Aprovado em" e três blocos de assinatura. O primeiro bloco é o orientador, Prof. Me. Rafael Oliveira Cotrin, da UNICID. Os outros dois saem como "Examinador(a)", com a linha em branco, a menos que o bloco Dados do documento ganhe a chave `Banca` com o nome, a titulação e a instituição de cada um.
- **Por que importa:** Nome de examinador errado na folha de aprovação obriga a gerar o arquivo de novo.
- **Opções:**
  - (a) Deixar os dois examinadores em branco: a folha é preenchida quando a banca for conhecida.
  - (b) Informar os nomes agora: você me passa nome, titulação e instituição dos dois.
- **Recomendação:** (a). A UNICID não pediu a folha, e a banca não foi informada ao projeto.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro: "Em branco (Recomendado)" (decisão 167). O bloco Dados do documento fica sem a chave `Banca`.

### 107. Quando gerar o Word e o PDF?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O texto final está escrito e conferido por script. Dois trechos esperam fatos que dependem de você. O primeiro é a corrida curta do pacote Q7 (ficha 99, decisão 163), que roda na sua janela com o aplicativo Claude e o VS Code fechados; sem ela, o texto diz que o trace na falha e a seleção pelo Git foram provados em teste e numa conta sobre o histórico. O segundo é a segunda execução do instalador no GitHub Actions, que começa com o seu commit e push, depois de recompilar o `Cobaia.exe`; sem ela, o texto diz que a primeira execução falhou nas quatro máquinas e que os três defeitos foram consertados com teste (decisões 160 a 162). No documento os dois trechos estão marcados com `A_PREENCHER`, em comentário. A versão do arquivo passa a 4, com a data do dia em que for gerado.
- **Por que importa:** O Word e o PDF saem uma vez só. Gerar antes das duas provas deixa o texto mais fraco nesses dois pontos; esperar demais empurra a entrega para a véspera da última reunião, em 02/12/2026.
- **Opções:**
  - (a) Esperar as duas provas e gerar em seguida, com prazo: quinta, 26/11/2026, à noite. O que não tiver chegado até lá entra com o estado declarado.
  - (b) Gerar agora, com o estado de 25/11/2026 declarado nos dois trechos.
  - (c) Esperar as duas provas, sem prazo.
- **Recomendação:** (a). As duas provas custam minutos da sua máquina e um push, e a reunião de sexta, 27/11/2026, já teria o documento.
- **Decisão:** (c), pelo Eric em 25/11/2026, no quadro: "Esperar sem prazo", contra a recomendação (decisão 168). O Word e o PDF só são gerados depois de lidas a corrida curta do pacote Q7 (ficha 99) e a segunda execução do instalador no GitHub Actions.

## Aberta pela conferência do commit da evidência do instalador (25/11/2026)

<!-- ! Alteração de IA - Revisar: ficha 108 acrescentada em 25/11/2026, já fechada, com a resposta do Eric no quadro da sessão do instalador único.
     ! Motivo: ao conferir o commit `f305dee1`, os arquivos `.log` das pastas de rodada das células não estavam nele: o `.gitignore` ignora todo `*.log`, e os links do relatório do instalador para o `instalacao.log` de cada falha não abriam no GitHub. A escolha muda o que entra no repositório público. -->

### 108. Os arquivos `.log` das células de teste do instalador entram no git?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** Cada rodada de uma célula de teste do instalador grava uma pasta em `Documentacao/memorial/5-metodo-e-ferramental/dados/instalador/celulas/<id>/<data-hora>/`. Os arquivos `.json` e `.txt` dessas pastas estão no git; os `.log` (o `instalacao.log` e o `conferir.log`, com a saída completa do instalador e da prova, e o erro literal de cada falha) nunca entraram, porque o `.gitignore` tem a regra `*.log`. Em 25/11/2026 eram 88 arquivos, 4,1 MB no total. O relatório do instalador (`relatorio-instalador-maquina-limpa.md`) tem 9 links para esses arquivos, que abrem na máquina do projeto e não abrem no GitHub.
- **Por que importa:** O plano do instalador pede a falha gravada antes do conserto, com a evidência em arquivo. No repositório público, a parte mais importante dessa evidência (o log) estava faltando, e o `conferir_docs.py` não acusava, porque confere os links contra o disco.
- **Opções:**
  - (a) Versionar os logs. Uma exceção no `.gitignore` para a pasta das células, igual à que já existe para os logs das corridas em `resultados_alvo/`. Os 88 arquivos passam a aparecer no próximo `git add`. Dois deles citam o caminho da pasta de usuário do Eric, como 17 arquivos de evidência que já estão no repositório.
  - (b) Só os que o relatório cita. Entram só os logs para os quais o relatório tem link (cerca de 9 arquivos), com `git add -f`; os outros continuam só na máquina do projeto.
  - (c) Deixar fora e tirar os links. Os logs continuam fora do repositório; o relatório perde os links e fica só com a linha do erro citada no texto.
- **Recomendação:** (a). São 4,1 MB, o log é a evidência do erro literal, e a regra fica igual à dos logs das corridas. Nenhum dos 88 arquivos tem senha, chave ou e-mail de pessoa (conferido por busca em 25/11/2026).
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 169): "Versionar os logs (Recomendado)".

<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026) com a ficha 109: o hub como central aberta pelo `Cobaia.exe`, pedida pelo Eric depois da corrida curta dos pacotes Q6 e Q7, perguntada no quadro e gravada já fechada.
     ! Motivo: o pedido muda o que o `.exe` faz ao rodar, libera o botão de rodar os cenários quando o hub é aberto por ele (o que a decisão 157 só permitia com uma opção) e acrescenta uma opção ao executor; sem a ficha, o desenho e o que ficou de fora ficariam só no quadro da sessão. -->
## Aberta pelo pedido do hub como central (25/11/2026)

### 109. Como o hub vira a central aberta pelo `Cobaia.exe`?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** O Eric pediu, depois da corrida curta dos pacotes Q6 e Q7: "ele é a 'central' de tudo, então deve ser aberta quando rodar o .exe tbm (e de lá poderemos rodar testes, ver metricas, etc)". Hoje o `Cobaia.exe` (fonte `Cobaia.py`) instala, sobe o site (porta 8080) e a API (porta 8000) e abre as duas no navegador; o hub (porta 8765) só abre por `python hub.py`, e o botão de rodar os cenários só lança a corrida com `--permitir-execucao` (decisão 157). O executor de hoje sobe e derruba o site, a API e o banco por conta própria, e o `.exe` já os deixa no ar. O desenho apresentado: o `Cobaia.py` passa a subir também o hub, com o Python da venv do AgenteCore (o `.exe` só orquestra processos, não carrega o hub dentro dele), e abre uma aba só, no hub; se o hub não subir, abre o site e a API como hoje e avisa. O hub ganha a tela "Início" (o estado do site, da API e do Ollama, e os atalhos para o site, a API e o painel publicado), a vista "Métricas" (por corrida, execuções, Task Success e tempo de reparo, lidos dos registros gravados, e no alto o resultado da Fase 5, lido de `resultados_alvo/fase5/medicao.json`) e o botão dos dez cenários liberado quando é aberto pelo `.exe`. A corrida lançada por ele chama o `executar_fase4.py` com a opção nova `--cobaias-no-ar`, desligada por padrão, que usa o site e a API já no ar e não desliga o banco no fim; ela restaura o banco de demonstração, leva cerca de um minuto por cenário e aparece na lista de casos ao acabar.
- **Por que importa:** O hub é o que a banca vai ver, e a decisão 157 tinha deixado o botão de rodar só com uma opção de linha de comando, que quem dá dois cliques no `.exe` não tem como passar. A corrida lançada da página é uso do produto na máquina de quem clicou; a corrida que vira medida do TCC continua sendo só pelo `rodar_fase4.ps1`, na janela do Eric, com o aplicativo Claude fechado. O `.exe` é binário, e quem recompila é o Eric (`build_exe.ps1`).
- **Opções:**
  - (a) Central completa: o `.exe` sobe o hub e abre nele; a tela "Início", a vista "Métricas" e o botão de rodar liberado, com a corrida usando o site e a API que o `.exe` já subiu. A prova do botão com o modelo fica para um clique do Eric, depois de recompilar.
  - (b) Só abrir pelo `.exe`: a tela "Início" e a vista "Métricas" entram, o botão de rodar continua mostrando o comando para copiar e o executor não muda.
- **Recomendação:** (a). É o que o pedido descreve, e a mudança no executor entra desligada por padrão; o que não dá para provar de dentro do aplicativo fica dito.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro (decisão 170): "Central completa (Recomendado)". Ficam de fora os testes de campo para a banca, que ele traz depois, senha e acesso de outra máquina. `python hub.py` sozinho continua só mostrando o comando.

<!-- ! Alteração de IA - Revisar: (26/11/2026) a ficha 110 foi fechada pela opção (a), com a resposta do Eric de 25/11/2026 e os caminhos que entram e que ficam fora do git.
     ! Motivo: a resposta veio pelo quadro da sessão principal; sem o fechamento, a ficha continuaria aberta no painel e a regra nova do `.gitignore` não teria a decisão ao lado. -->
<!-- ! Alteração de IA - Revisar: bloco novo (25/11/2026) com a ficha 110: o que da corrida curta dos pacotes Q6 e Q7 e das corridas lançadas pelo botão do hub entra no git.
     ! Motivo: a pasta da corrida curta e o registro dos commits testados ainda estão fora do git, e o hub como central (decisão 170) passa a criar uma pasta por corrida lançada da página; quem commita é o Eric, e sem a ficha a escolha ficaria para a hora do `git add`, com cerca de 40 MB de traces no meio. -->
## Aberta pelo fechamento dos pacotes Q6 e Q7 (25/11/2026)

### 110. A corrida curta e as corridas lançadas pelo hub entram no git?
- **Estado:** fechada em 25/11/2026
- **Quem decide:** Eric
- **Aberta em:** 25/11/2026
- **O que é:** A pasta da corrida curta dos pacotes Q6 e Q7 (`Programacao/AgenteCore/experimentos/resultados_alvo/fase4_fumaca_q7/`) ainda não está no git. Quase todo o tamanho dela, cerca de 40 MB, são os traces do Playwright das falhas (`traces/*.zip`, o maior com cerca de 16 MB); o resto é a trilha, os relatórios e os registros que a ficha 99, o roadmap e o painel citam. O registro dos commits testados (`resultados_alvo/hub/commits_testados.jsonl`) também está fora. E, desde a decisão 170, cada corrida lançada pelo botão do hub cria uma pasta `resultados_alvo/hub_<data>_<hora>/` e um log em `resultados_alvo/hub/execucoes/`, que aparecem como arquivos novos no `git status`.
- **Por que importa:** Sem a pasta da corrida curta no git, o que a ficha 99 e o painel dizem dela não tem registro no repositório, e numa cópia nova a aba "Hub e Git" do painel volta a dizer que a prova falta. Os traces são a única parte grande: com eles no git, qualquer cópia abre pelo hub o trace da falha de um caso; sem eles, só a máquina do Eric abre. As corridas do botão são uso do produto, não medida do TCC; se entrarem, cada clique vira arquivo novo para commitar.
- **Opções:**
  - (a) A corrida curta entra inteira, com os traces, e o registro dos commits testados também; as pastas `hub_...` e os logs das corridas do botão ficam fora, por uma regra no `.gitignore`.
  - (b) A corrida curta entra sem os traces (a regra do `.gitignore` deixa `traces/` de fora); o resto como em (a). Nas cópias sem a pasta, o painel diz que o trace foi gravado, sem a contagem.
  - (c) Entra tudo, inclusive as corridas lançadas pelo botão.
- **Recomendação:** (a). É um custo de cerca de 40 MB uma vez só, com nenhum arquivo perto do limite do GitHub, e é a prova dos pacotes Q6 e Q7; as corridas do botão não são registro do TCC.
- **Decisão:** (a), pelo Eric em 25/11/2026, no quadro da sessão principal (decisão 171): "Inteira, com traces (Recomendado)". A regra do `.gitignore` foi escrita em 26/11/2026: ficam fora as pastas `Programacao/AgenteCore/experimentos/resultados_alvo/hub_*/` e a pasta `resultados_alvo/hub/execucoes/`. Entram a pasta `resultados_alvo/fase4_fumaca_q7/` inteira e o arquivo `resultados_alvo/hub/commits_testados.jsonl`. O `git add` e o commit são do Eric.

<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com a ficha 111: se o Word e o PDF do TCC saem agora ou esperam a terceira execução do instalador no GitHub Actions e a prova do botão do hub.
     ! Motivo: a decisão 168 prendia a geração à corrida curta da ficha 99 e à segunda execução do instalador, e as duas estão lidas; mas a segunda execução deixou o Windows de máquina nova sem passar, e o hub como central (decisão 170) abriu uma prova que só um clique do Eric fecha. A geração é uma só (decisão 158), e a sessão principal pediu que a escolha fosse dele, no quadro. -->
## Aberta pelo pacote Q8 antes de gerar o Word e o PDF (26/11/2026)

### 111. O Word e o PDF do TCC saem agora, ou esperam a terceira execução do instalador e a prova do botão do hub?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** A decisão 168 mandou gerar o Word e o PDF do TCC só depois de lidas a corrida curta da ficha 99 e a segunda execução do instalador no GitHub Actions. As duas estão lidas, e o texto do documento (`Documentacao/TCC - ABNT 14724 - V1.md`) já conta as duas: a corrida curta nas seções 6.7 e 6.10.12, e a segunda execução na seção 6.1, em que a prova passou no Ubuntu 24.04 e no macOS 15 e não passou no Windows Server 2025, onde a instalação parou ao criar a pasta de dados do MariaDB e o conserto foi escrito sem ter sido visto rodando. Desde então abriram-se duas provas que só a máquina do Eric fecha. A primeira é a terceira execução do instalador, que sai do commit e do push dele (o `Cobaia.exe` já foi recompilado, em 26/11/2026 às 07:33). A segunda é o botão de rodar os cenários pelo hub, com o modelo, num clique no `.exe` recompilado (ficha 109). O texto diz as duas como não vistas rodando, e cinco trechos têm um lembrete em comentário (`RECONFERIR NA GERAÇÃO`) para trocar a frase se a prova chegar antes. A geração é uma só (decisão 158): `ferramentas/gerar_tcc_docx.py`, `ferramentas/tcc_docx_para_pdf.py` e `ferramentas/conferir_entrega_tcc.py`, que confere que os dois arquivos saem sem nenhuma marcação de IA, nem as ocultas (decisão 164).
- **Por que importa:** A última reunião com o orientador é em 02/12/2026. Gerar agora entrega um documento que diz, com verdade para a data, que o instalador não passou no Windows de máquina nova e que o botão do hub não foi provado; se as provas chegarem depois, o documento entregue fica atrás do repositório, ou a geração única vira duas. Esperar custa o commit, o push e o clique do Eric, mais uma leitura; se a terceira execução falhar de novo, a espera se estende.
- **Opções:**
  - (a) Esperar as duas provas, com data limite. O Word e o PDF saem assim que a terceira execução do instalador e o clique no botão do hub estiverem lidos; se até 30/11/2026 faltar alguma, saem nesse dia com o que estiver lido, e o texto dizendo o que não foi visto rodando.
  - (b) Gerar agora, com a segunda execução do instalador no texto e o botão do hub declarado como não provado.
  - (c) Esperar as duas provas sem data limite, como na decisão 168.
- **Recomendação:** (a). O commit e o push já são o próximo passo do Eric por causa do hub como central, a terceira execução sai deles sem trabalho a mais, e as duas frases mais fracas do documento podem virar prova na geração única. A data limite deixa dois dias antes da reunião de 02/12/2026.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 172): "Esperar até 30/11 (Recomendado)". O Word e o PDF saem assim que a terceira execução do instalador no GitHub Actions e o clique no botão do hub estiverem lidos; se em 30/11/2026 faltar alguma das duas, saem nesse dia com o que estiver lido, e o texto dizendo o que não foi visto rodando.

<!-- ! Alteração de IA - Revisar: ficha 112 acrescentada em 26/11/2026: o número da versão do Word e do PDF finais do TCC.
     ! Motivo: o gerador nomeia a saída pela versão do bloco de dados do documento, e o plano era a versão 4; em 26/11/2026 entrou no repositório, por pull request de um coautor, um `TCC_v4_20261105.docx` que não é a versão oficial (decisão 173). Sem a escolha, a pasta e a cópia do orientador ficariam com dois arquivos "v4" de conteúdo diferente. -->
### 112. Que número de versão levam o Word e o PDF finais do TCC, agora que existe um `TCC_v4_20261105.docx` do coautor?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O gerador (`ferramentas/gerar_tcc_docx.py`) nomeia a saída pela versão e pela data do bloco de dados do documento: `Documentacao/TCC_v<versão>_<data>.docx`. O plano era a versão 4 (decisões 158, 168 e 172; roadmap §1 e §6). Em 26/11/2026 entrou no repositório, por pull request de um coautor (commit `761c777f`), o arquivo `Documentacao/TCC_v4_20261105.docx`: é a versão 3, de 05/11/2026, com a seção 1.1 reescrita e três referências novas, sem a Fase 5, a Pós-Fase 4, o instalador nem o hub. O texto dele já foi juntado à fonte em Markdown (decisão 173). Se o gerador sair com a versão 4, a pasta `Documentacao/` e a pasta `TCC/` do clone do orientador ficam com dois arquivos "v4" de conteúdo muito diferente: o do coautor e o oficial, distinguidos só pela data no nome.
- **Por que importa:** O orientador e os sete autores abrem o arquivo pelo nome, e dois "v4" convidam a ler ou a entregar o errado. Renomear ou tirar o arquivo do coautor mexe num arquivo já commitado, o que é do Eric.
- **Opções:**
  - (a) O oficial sai como versão 5 (`TCC_v5_<data>.docx` e `.pdf`). O arquivo do coautor fica como está, e o roadmap passa a dizer que a versão 4 é a do coautor, feita sobre a versão 3, e que o conteúdo dela está na versão 5.
  - (b) O oficial sai como versão 4, e o Eric renomeia antes o arquivo do coautor (por exemplo, para `TCC_v3_20261105_secao-1-1-do-coautor.docx`), com `git mv`.
  - (c) O oficial sai como versão 4 e os dois arquivos convivem, distinguidos só pela data no nome.
- **Recomendação:** (a). Não mexe em arquivo commitado, não deixa dois arquivos com o mesmo número, e a ordem das versões continua contando a história: a 4 trouxe a seção 1.1, e a 5 junta tudo.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 174): "Versão 5 (Recomendado)". O Word e o PDF finais saem como `TCC_v5_<data>.docx` e `.pdf`; o `TCC_v4_20261105.docx` do coautor fica como está, e o roadmap diz que o conteúdo dele está na versão 5.

<!-- ! Alteração de IA - Revisar: (26/11/2026) o campo Decisão da ficha 114 passou a trazer as duas respostas do Eric, uma em cada quadro.
     ! Motivo: a ficha foi perguntada em duas sessões; numa ele escolheu a opção (a) e na outra disse que não tinha preferência. O campo dizia só a primeira. -->
<!-- ! Alteração de IA - Revisar: (26/11/2026) a ficha 114 foi fechada pela opção (a), com a resposta do Eric e o nome da opção do executor.
     ! Motivo: sem o fechamento, a ficha continuaria aberta no painel e a opção nova do executor não teria a decisão ao lado. -->
<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com as fichas 113 e 114: o molde visual do hub, pedido pelo Eric depois de testar a página (gravada já fechada), e a pergunta que o molde deixou aberta, se o agente passa a gravar a hora de cada etapa.
     ! Motivo: o pedido muda a página inteira do hub e cria um arquivo novo (`hub_molde.py`); e o diagrama mostrou que quatro das seis etapas não têm tempo gravado, o que só o Eric decide como resolver, porque gravar mexe no caminho do agente medido. -->
## Abertas pelo molde visual do hub (26/11/2026)

### 113. O molde visual do hub: diagramas no lugar do texto
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O Eric testou o hub em 26/11/2026 e pediu um molde visual novo. Nas palavras dele: "tem muita informação na tela e não está facil o entendimento do que aparece ali (como os campos da esquerda que não têm uma explicação do que são e uma barra de rolagem quase infinita)"; a árvore de decisão "ser apenas um texto corrido cansa a leitura rapidamente"; "acho interessante criarmos um diagrama interativo que mostra justamente o processo rodando dentro dele, incluindo o tempo que passou em cada um e os resultados (para ver os resultados, fazer a mesma ideia do 'zoom' no card, mostrando as especificações e dados especificos daquela parte, mas também de uma maneira 'simplificada' para um entendimento visual)"; "devemos mostrar gráficos e árvores visuais / 'rede de neuronios' sempre de maneira visual, pois por escrito é muito denso"; "isso tudo deve ser gerado por código dentro da máquina e o diagrama tem que ser em tempo real". Ele mandou seis imagens: cinco de terceiros, só como referência da ideia, e a figura do próprio projeto (`Documentacao/figuras/como-o-agente-trabalha.png`), sobre a qual quis o diagrama.
- **Por que importa:** O hub é o que a banca vai ver. A página listava todos os diagnósticos numa coluna só, sem dizer o que era cada campo, e a árvore de decisão era texto corrido.
- **Opções:**
  - (a) Construir o molde com o que a corrida já grava, sem mudar o agente, e mostrar para ele validar e melhorar.
  - (b) Desenhar o molde em rodadas de aprovação antes de construir.
- **Recomendação:** (a), que é o que ele pediu.
- **Decisão:** (a), pelo Eric em 26/11/2026, pela sessão principal (decisão 175): "Vamos fazer esse molde com o que eu passei e depois vou validando e melhorando". Feito no mesmo dia, com os testes escritos antes: a linha de produção de cada caso (as seis etapas da figura, as três saídas e a trilha, com o estado e o tempo gravado de cada uma, e o cartão que amplia ao clicar), no alto do caso e na vista "Corrida ao vivo", onde a etapa do modelo aparece acesa durante a inferência; a rede que liga o que o agente viu, os verbetes, as causas possíveis e o resultado, no lugar da árvore em texto, que fica recolhida; o desenho de como as peças se ligam, na tela "Início", com o que está no ar aceso; gráficos de barras na vista "Métricas", com a tabela recolhida; e a lista de casos em grupos por corrida, com quinze casos por vez e a legenda de cada campo. Tudo em SVG gerado pelo programa da página, sem biblioteca de fora e sem internet (`hub_molde.py`). O agente não mudou. O `Cobaia.exe` não precisa ser recompilado. As capturas `hub-de-revisao.png` e `hub-central-inicio.png`, usadas no documento do TCC, são de antes do molde.

### 114. O agente passa a gravar a hora de cada etapa, para o diagrama mostrar o tempo das seis e acender a etapa em andamento?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O diagrama da linha de produção mostra o tempo de cada etapa com o que a corrida já grava. Têm tempo os passos do roteiro, a inferência do modelo (com a leitura do caso e a escrita da resposta) e a cura do localizador. A detecção da falha, a poda, a busca na biblioteca e a conferência aparecem como "sem tempo gravado": a trilha marca a hora do bloco em que os eventos foram gravados, e não a de cada etapa. Ao vivo, a única etapa que o diagrama acende é a do modelo, porque a corrida só regrava o arquivo de estado durante a inferência; fora dela, o diagrama diz que não sabe em que etapa a corrida está. Para ter o tempo das seis e a etapa acesa em tempo real, o executor (`executar_fase4.py`) e o diagnóstico (`diagnostico_ao_vivo.py`) teriam de gravar a hora no começo e no fim de cada etapa.
- **Por que importa:** O pedido do molde fala em "o tempo que passou em cada um" e em "tempo real". Gravar a hora de cada etapa mexe no caminho do agente medido nas corridas 18d, 21d e 28b, e pela regra do projeto isso só entra desligado por padrão. As quatro etapas sem tempo são feitas em código, sem chamar o modelo.
- **Opções:**
  - (a) Gravar, por uma opção nova desligada por padrão, usada só nas corridas lançadas pelo botão do hub, que não são medida. As corridas de medida continuam como estão, e as corridas antigas continuam mostrando "sem tempo gravado".
  - (b) Não gravar: o diagrama fica como está, com o tempo do roteiro, do modelo e da cura.
  - (c) Gravar em todas as corridas daqui para a frente. Muda o caminho do agente medido, e uma medida nova só seria comparável às anteriores depois de conferida.
- **Recomendação:** (a). Dá ao diagrama o tempo das seis etapas e a etapa acesa em tempo real nas corridas que a banca vai ver, sem tocar no que foi medido.
- **Decisão:** (a), em 26/11/2026 (decisão 176). A ficha foi perguntada ao Eric em dois quadros, com as mesmas três opções: no da sessão do hub, pelo botão da pergunta, ele respondeu "Sim, só no botão (a)"; no da sessão principal, às 09:25, respondeu "[No preference]", sem preferência, e a opção recomendada foi seguida. As duas respostas dão a opção (a); se ele quiser outra depois, a decisão é revista. A opção do executor é `--etapas-ao-vivo`, desligada por padrão; o botão do hub a passa. As marcas ficam em `etapas_ao_vivo.jsonl`, na pasta da corrida.

<!-- ! Alteração de IA - Revisar: (26/11/2026) a ficha 116 foi fechada pela opção (a), com as duas respostas do Eric, o que foi baixado e onde ficou o registro.
     ! Motivo: sem o fechamento, a ficha continuaria aberta no painel, e o arquivo de terceiros que entrou em `ferramentas/terceiros/` não teria a decisão ao lado. -->
<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com as fichas 115 e 116: o painel local aberto pelo hub, pedido pelo Eric ao aprovar o molde (gravada já fechada), e a pergunta que ficou, se os gráficos do painel devem funcionar sem internet.
     ! Motivo: o pedido troca o endereço de um botão do hub e mexe no gerador do painel; e o teste sem internet mostrou que o painel dependia de uma biblioteca baixada na hora, o que só o Eric decide como resolver, porque a saída é trazer um arquivo de fora para o repositório. -->
## Abertas pelo painel local no hub (26/11/2026)

### 115. O botão do hub abre o painel desta máquina, e não o do claude.ai
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** Ao validar o molde visual do hub, o Eric disse: "Está perfeito, não tenho oq mudar sobre esse ponto". E pediu uma coisa só: "o 'Abrir o Painel do Projeto', faz abrir o .html local, não o do claude (esse local tem que estar atualizado certinho tambem)". O botão levava ao painel publicado no claude.ai, que precisa de internet e de acesso à página.
- **Por que importa:** O hub abre pelo `Cobaia.exe` e é o que a banca vai ver. Um botão que leva para fora da máquina falha sem internet e mostra uma cópia que pode não ser a do repositório.
- **Opções:**
  - (a) O hub serve o arquivo `Documentacao/dashboard/painel-do-projeto.html` desta máquina, no endereço `/painel`, e avisa quando ele está atrás das fontes.
  - (b) O hub manda o sistema abrir o arquivo do disco, fora do navegador em que o hub está.
- **Recomendação:** (a). Abre no mesmo navegador, em outra aba, e o painel fica isolado do hub.
- **Decisão:** (a), pelo Eric em 26/11/2026, pela sessão principal (decisão 177); ele pediu o HTML local, e o modo de abrir foi escolha da implementação. O hub serve o painel em `/painel`, lido do disco a cada pedido, com regras próprias e isolado: o que roda dentro do painel não lê nem grava o que o hub serve. A tela "Início" avisa quando o painel foi gerado antes da última mudança em `pendencias.md`, `roadmap.md` ou `decisoes.md`, com o comando para regerar. O painel deixou de quebrar sem a biblioteca de gráficos: sem internet as abas trocam, e no lugar de cada gráfico fica um aviso. O `Cobaia.exe` não precisa ser recompilado.

### 116. Os gráficos do painel local devem funcionar sem internet?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O painel do projeto desenha os gráficos com uma biblioteca de terceiros, a Chart.js, que a página baixa da internet toda vez que abre (de `cdn.jsdelivr.net`, versão 4.4.1). Sem internet, o painel abria e parava no primeiro erro: as abas nem trocavam. Isso foi consertado: agora, sem internet, o texto, as tabelas e as figuras aparecem, as abas trocam, e no lugar de cada gráfico fica um aviso. Os gráficos continuam dependendo da internet. As fontes das letras também vêm de fora, mas sem elas o navegador usa as da máquina.
- **Por que importa:** Se a apresentação à banca for num lugar sem internet, ou com a rede bloqueando esse endereço, o painel aberto pelo hub aparece sem os gráficos. O hub não tem esse problema: os diagramas dele são desenhados por código próprio.
- **Opções:**
  - (a) Trazer a biblioteca para dentro do repositório: baixar uma vez o arquivo `chart.umd.js` da versão 4.4.1 (cerca de 200 KB, licença MIT), conferir o código de integridade e embutir no HTML que o gerador grava. O painel passa a funcionar inteiro sem internet, aqui e no claude.ai. É baixar um arquivo de fora, e só acontece com o sim do Eric.
  - (b) Deixar como está: sem internet o painel abre sem os gráficos, com o aviso, e isso fica dito.
  - (c) Redesenhar os gráficos do painel em código próprio, como os do hub. É o maior dos três trabalhos, e mexe em todas as abas do painel.
- **Recomendação:** (a). É um arquivo só, de uma biblioteca aberta e de versão fixa, e tira a única dependência de internet do que a banca vai ver.
- **Decisão:** (a), pelo Eric em 26/11/2026 (decisão 178): no quadro da sessão principal, às 10:40, "Trazer a biblioteca (Recomendado)"; e, no quadro da sessão do hub, à pergunta de confirmação do download, "Sim, baixar (Recomendado)". A autorização vale para um arquivo só: `chart.umd.js`, da versão 4.4.1, de `cdn.jsdelivr.net`. `ferramentas/trazer_chart_js.py` baixou o arquivo, conferiu o que veio contra o código de integridade que o jsDelivr publica para o pacote e contra o que o cdnjs publica, e gravou a cópia em `ferramentas/terceiros/chart.umd.js` (205.125 bytes) e a ficha dela em `ferramentas/terceiros/terceiros.json`: origem, versão, licença MIT, tamanho e códigos de integridade. O gerador do painel embute a cópia no HTML e para se ela não bater com a ficha. Conferido com a internet barrada: no painel aberto pelo hub, a biblioteca carrega e os gráficos são desenhados (`testar_central.py`). O HTML do painel cresceu o tamanho da biblioteca, cerca de 200 KB, e continua longe do limite da publicação. A cópia não leva a tag de IA dentro, porque a tag mudaria o arquivo; fica coberta pela ficha em `terceiros.json`, e `conferir_docs.py` só a aceita por isso. O `Cobaia.exe` não precisa ser recompilado.

<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com a ficha 117: o fechamento da Pós-Fase 4 e a hora em que saem o Word e o PDF finais do TCC.
     ! Motivo: o Eric perguntou pela sessão principal se a fase já pode ser fechada, para encerrar o projeto e ficar só com a documentação que surgir; o plano não prende o fechamento ao Word, mas a decisão 158 pôs a geração no pacote Q8 e a decisão 172 lhe deu data. Fechar a fase é decisão dele, como foi na Fase 5 (ficha 96). -->
## Aberta pelo fechamento da Pós-Fase 4 (26/11/2026)

### 117. A Pós-Fase 4 fecha agora, e quando saem o Word e o PDF finais do TCC?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O Eric perguntou, pela sessão principal: "Podemos fechar a Pós-Fase 4 então? Assim como lançar a última versão para o repositorio do orientador?. Finalizando assim o projeto, ficando apenas com as questões da documentação que forem surgindo?". Pelo plano aprovado (`claude-memoria/plano-aprovado-pos-fase-4.md`, seção 7), os pacotes Q0 a Q7 estão feitos, e o que o Q8 pede (o relatório da fase, a parte 2 no documento do TCC, as figuras, o painel e a memória) também; o anexo do plano tem os desvios 1 a 22, e nenhuma ficha está aberta. O que o plano não lista, e que a decisão 158 pôs no pacote Q8, são o Word e o PDF finais (versão 5, decisão 174). Pela decisão 172 eles saem quando a terceira execução do instalador no GitHub Actions e a prova do botão do hub estiverem lidas, ou em 30/11/2026. A prova do botão está feita e no texto (`resultados_alvo/fase4/botao_do_hub.json`). A terceira execução foi disparada pelos pushes de 26/11/2026 e está sendo lida pela sessão do instalador. A geração leva minutos: um ensaio de 26/11/2026, em pasta de rascunho, deu 135 páginas e conferência sem marcação de IA. Antes de a fase ser dada por fechada, as baterias completas de todas as fases rodam, inclusive as que sobem o banco.
- **Por que importa:** Fechar a fase encerra o trabalho de código e de medida; o que vier depois é documentação. Se o Word e o PDF ficarem para 30/11/2026, o projeto fica fechado com a entrega principal ainda por gerar; se a fase esperar o Word, o fechamento passa a depender da leitura do instalador. O que o grupo ainda vai devolver (a leitura dos sete autores, a página de Hammoudi, a revisão das referências, o que a UNICID pedir das duas folhas) pode pedir uma versão nova depois, em qualquer das opções.
- **Opções:**
  - (a) A fase fecha agora, e o Word e o PDF saem hoje, em seguida. Espero só a leitura da terceira execução do instalador; se ela não sair hoje, gero com a segunda execução no texto, e a frase do Windows fica como está.
  - (b) A fase fecha agora, e o Word e o PDF ficam declarados como o que resta da documentação, pela decisão 172: saem com a terceira execução lida, ou em 30/11/2026.
  - (c) O Word e o PDF saem antes: a fase só é dada por fechada com os dois arquivos gerados e conferidos.
- **Recomendação:** (a). O plano não prende o fechamento ao Word, e não há ficha aberta; gerar hoje deixa o encerramento sem ponta solta até 30/11/2026. Se o grupo devolver mudança de texto, sai uma versão nova, como já sairia.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 179): "Fechar e gerar hoje (Recomendado)". A fase foi dada por fechada no mesmo dia, depois da verificação: as baterias de todas as fases rodaram verdes em 26/11/2026, de dentro da sessão do pacote Q8 e sem o modelo: 30 arquivos de teste, entre eles `testar_fase4.py` com 166 testes, rodado com o banco e com o site e a API no ar (0 pulados com aviso), `testar_pos_fase4.py` com 83, `testar_hub.py` com 44, `testar_central.py` com 23, `testar_fase5.py` com 39 e `testar_instalador.py` com 193; `conferir_docs.py` sem falha e nenhuma ficha aberta. O Word e o PDF finais (versão 5) saem em seguida: a terceira execução do instalador já foi lida pela sessão do instalador no resumo da página do GitHub Actions, e a geração espera só a evidência dela entrar no repositório, de onde o texto copia os níveis; se isso não acontecer no dia, a geração sai com a segunda execução no texto.

<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com a ficha 118, já fechada: como o projeto declara os sistemas em que o instalador não foi provado até o fim.
     ! Motivo: o Eric decidiu, pela sessão principal, que esses sistemas ficam declarados como limitação e como trabalho futuro. Não houve quadro com opções: a ficha registra as palavras dele, o que mudou em relação ao que estava escrito e onde a lista exata fica, para a decisão não existir só numa conversa. -->
## Aberta pelo fechamento da frente do instalador (26/11/2026)

### 118. Como o projeto declara os sistemas em que o instalador não foi provado até o fim?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** Depois de quatro execuções do fluxo do GitHub Actions e das células do WSL, o instalador foi provado até o fim em poucos sistemas. "Até o fim" quer dizer a instalação concluída e a prova até o nível mais alto (o N4, com o modelo do projeto respondendo), numa máquina em que o instalador rodou. Nos outros sistemas aconteceu uma de quatro coisas: a prova chegou ao nível pedido naquela célula, que não era o mais alto (é o caso do Mac com Apple Silicon e de várias distribuições do Linux pelo WSL); a prova passou, mas o instalador não foi até o fim (o Mac com processador Intel); a prova ficou abaixo do pedido ou o sistema não tem suporte de propósito (Fedora, Arch Linux e openSUSE); ou a célula nem rodou (o Windows recém-instalado pelo Sandbox e por máquina virtual e o Windows 10 de um integrante, pela decisão 153). O relatório do instalador, o README e o `DETALHES-TECNICOS.md` diziam só o que não tinha sido testado. A lista exata, com até onde cada sistema chegou, não é digitada: sai das pastas de rodada, por `ferramentas/instalador_matriz/relatorio.py`, e está nas tabelas da seção 6 do relatório do instalador (`Documentacao/memorial/5-metodo-e-ferramental/relatorio-instalador-maquina-limpa.md`).
- **Por que importa:** Quem lê a tabela do resumo vê uma célula que alcançou o nível pedido e pode entender que o instalador está provado naquele sistema, quando o modelo do projeto nunca respondeu ali. O texto do TCC e o README precisam dizer a mesma coisa, com as mesmas palavras.
- **Opções:**
  - (a) Declarar com duas palavras: limitação, para o que o projeto entrega hoje em cada sistema (até onde a prova chegou), e trabalho futuro, para o que falta provar, no relatório do instalador, no README, no `DETALHES-TECNICOS.md`, no roadmap e na Conclusão do TCC.
  - (b) Deixar como estava: só a lista do que não foi testado, pela decisão 153.
- **Recomendação:** não houve quadro com opções: o Eric decidiu direto, pela sessão principal. As duas opções acima só registram o que mudou em relação ao que estava escrito.
- **Decisão:** (a), pelo Eric em 26/11/2026, pela sessão principal (decisão 180), nas palavras dele: "Vamos colocar como Limitação e 'pendências futuras' a funcionalidade nos SOs que não conseguimos testar ate o fim". A sessão principal passou uma primeira lista, e a conferência na matriz corrigiu um ponto dela: no Mac com Apple Silicon a prova não parou no meio; ela chegou ao nível que aquela célula pedia, que não é o mais alto.

<!-- ! Alteração de IA - Revisar: bloco novo (26/11/2026) com as fichas 119 a 123: as escolhas que o parecer de uma IA de fora sobre o Word de um coautor deixou para o Eric ou para o grupo, e a hora em que sai a versão 5 do documento do TCC.
     ! Motivo: o Eric mandou o `TCC_v4_20261105.docx` a uma IA de fora, "apenas para ter uma segunda opinião", e trouxe o parecer (guardado fora do git, em `.superpowers/sdd/pos-fase-4/parecer-ia-sobre-o-v4.md`). O parecer leu o texto de 05/11/2026, e parte do que aponta já não vale; o que era defeito pelas regras do projeto foi consertado direto na fonte, e o que é escolha vem para cá, uma ficha por escolha. -->
## Abertas pelo parecer de fora sobre o documento do TCC (26/11/2026)

### 119. O título e a palavra "autônomo" ficam como estão?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O parecer aponta que o título promete um "agente de QA E2E autônomo com capacidades de self-healing, focado na fronteira de integração", e que o trabalho entrega duas coisas diferentes: na quebra de localizador há cura, feita em código, sem o modelo, e a correção fica como sugestão ao desenvolvedor; na quebra de contrato não há cura, há diagnóstico. A Justificativa (seção 3) chama o agente de "copiloto de depuração", e o objetivo geral (seção 2.1) diz que o modelo é usado "para realizar o self-healing dos localizadores", quando a cura medida não usa o modelo (seção 6.7). A seção 1.1 já separa as duas famílias de falha, e a Conclusão já diz, objetivo a objetivo, que a cura foi medida sem o modelo. O título e o objetivo geral vêm do projeto de pesquisa aprovado.
- **Por que importa:** É a primeira pergunta que o parecer simula para a banca. Mudar o título ou o objetivo mexe no que o projeto de pesquisa aprovou e pede o de acordo do grupo e do orientador; não mudar pede que o texto diga, logo no começo, em que sentido o agente é autônomo.
- **Opções:**
  - (a) Manter o título e o objetivo geral, e acrescentar à seção 1.1 e à seção 3 a frase que diz em que sentido o agente é autônomo (roda sozinho da detecção ao resultado conferido, sem ninguém no meio da execução) e em que sentido é copiloto (a decisão sobre o código continua com o desenvolvedor).
  - (b) Além de (a), reescrever o objetivo geral para dizer que o modelo local produz o diagnóstico e que a cura do localizador é feita em código, com o registro de que a redação mudou depois da medida.
  - (c) Mudar também o título, o que pede o de acordo do grupo e do orientador.
  - (d) Deixar tudo como está.
- **Recomendação:** (a). Não mexe no que o projeto de pesquisa aprovou, e falta só a frase que tira a aparência de contradição entre "autônomo" e "copiloto".
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 181): "Manter e explicar (Recomendado)". O título e o objetivo geral ficam como estão, e as seções 1.1 e 3 ganham a frase que diz em que sentido o agente é autônomo e em que sentido é copiloto.

### 120. A seção 5 ganha um diagrama de arquitetura?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O parecer diz que a seção 5 só tem o fluxograma "Como o agente trabalha" e pede um diagrama de componentes e um de sequência, com o roteiro, o interceptador, a poda, a busca, o modelo e a trilha. O parecer leu o texto de 05/11/2026; desde 26/11/2026 o documento tem, na seção 6.7, a captura da tela Início do hub, com o desenho de como as peças se ligam. Um diagrama novo sairia de `gerar_figuras_documentos.py`, por código, com o "Como ler", como as outras figuras do documento.
- **Por que importa:** Quem avalia a engenharia do trabalho procura na metodologia as peças do sistema, o que cada uma guarda e por onde os dados passam. O fluxograma mostra a ordem dos passos, e não as peças.
- **Opções:**
  - (a) Só o diagrama de arquitetura (as peças, o que cada uma guarda e por onde os dados passam), na seção 5.2. A sequência dos passos já está no fluxograma "Como o agente trabalha".
  - (b) O diagrama de arquitetura na seção 5.2 e um diagrama de sequência de um caso, do roteiro à trilha, na seção 5.5.
  - (c) Nenhum: o fluxograma e a captura do hub ficam como a visão do sistema.
- **Recomendação:** (a). É a peça que falta, e o diagrama de sequência repetiria o fluxograma que abre a seção 5.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 182): "Só arquitetura (Recomendado)". A seção 5.2 ganha um diagrama de arquitetura, gerado por `gerar_figuras_documentos.py`; o diagrama de sequência não entra, porque o fluxograma que abre a seção 5 já mostra a ordem dos passos.

### 121. Os termos coloquiais que o parecer aponta são trocados?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O parecer acha o registro coloquial demais para uma monografia e cita "cobaias", "chutar dá 0,25", "deixa em paz", "saiu do lugar" e "põe os sinais em ordem". No texto de hoje, "chutar" não aparece mais; "cobaias" aparece 3 vezes (duas na tabela das fases e uma na seção 6.10.6, onde vem explicada), "deixa em paz" 2 vezes (na definição do TNR), "saiu do lugar" 1 e "põe os sinais em ordem" 1. A regra do Eric para a documentação principal é linguagem direta, sem jargão, e as explicações "Como ler" e "O que a figura mostra" foram escritas assim de propósito; o parecer elogia essa parte.
- **Por que importa:** São sete ocorrências. Trocar não muda sentido nem número; não trocar mantém o texto como o grupo o leu até aqui.
- **Opções:**
  - (a) Trocar só esses termos por equivalentes diretos ("cobaias" por "aplicações-alvo", "deixa em paz" por "não aciona", "saiu do lugar" por "mudou", "põe os sinais em ordem" por "ordena os sinais"), sem mexer na linguagem direta do resto. Os nomes CobaiaFront e CobaiaAPI ficam.
  - (b) Deixar como está.
  - (c) Deixar para a leitura do grupo decidir o registro do texto inteiro.
- **Recomendação:** (a). É pouco, não muda o que o texto diz e tira uma objeção de forma.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 183): "Trocar só esses (Recomendado)". "cobaias" vira "aplicações-alvo", "deixa em paz" vira "não aciona", "saiu do lugar" vira "mudou" e "põe os sinais em ordem" vira "ordena os sinais"; o resto do texto fica.

### 122. O documento ganha um quadro com a divisão de papéis entre os sete autores?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** O parecer diz que um TCC com sete autores pede evidência da divisão do trabalho e do que foi delegado ao agente de apoio, e sugere um quadro na seção que trata do apoio de inteligência artificial (hoje a 5.9). Essa seção já diz o que o agente de apoio fez e, desde 26/11/2026, os três pontos em que ele tomou parte na avaliação. O que cada autor fez não está em nenhum arquivo do repositório: só o grupo pode preencher. O quadro não pode dizer quem participou da linha de base manual (decisão 154).
- **Por que importa:** É a pergunta de arguição mais provável para um grupo de sete, e a resposta escrita não pode ser inventada por quem não é do grupo.
- **Opções:**
  - (a) Sim, numa versão seguinte: o grupo preenche o quadro (autor e frentes em que trabalhou) e ele entra na seção 5.9; a versão 5 sai sem ele, com a pendência declarada.
  - (b) Sim, e a versão 5 espera o quadro do grupo.
  - (c) Não: a seção 5.9 fica como está, e a divisão de papéis é respondida na defesa.
- **Recomendação:** (a). O quadro responde à pergunta, mas depende de sete pessoas e não deve segurar a versão 5.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 184): "Sim, na versão seguinte (Recomendado)". O grupo preenche o quadro (autor e frentes em que trabalhou) e ele entra na seção 5.9 numa versão seguinte; a versão 5 sai sem ele, com a pendência declarada no roadmap.

### 123. A versão 5 (Word e PDF) sai depois dos acertos do parecer, ou hoje como está?
- **Estado:** fechada em 26/11/2026
- **Quem decide:** Eric
- **Aberta em:** 26/11/2026
- **O que é:** A decisão 179 manda gerar o Word e o PDF finais no dia do fechamento da Pós-Fase 4. A fonte está pronta para isso: a evidência do instalador entrou, a limitação e o trabalho futuro dos sistemas não provados até o fim estão no texto (decisão 180), e os defeitos que o parecer apontou e que valiam foram consertados (notas de conferência à vista, o endereço de uma página privada, a frase sobre o que o cronômetro das pessoas mediu). Ficam as escolhas das fichas 119 a 122. A geração é uma só (decisão 158), e leva minutos.
- **Por que importa:** Gerar antes de aplicar o que as fichas 119 a 122 decidirem gasta a única geração num texto que ainda vai mudar; esperar o quadro dos sete autores, se for o caso, não tem data.
- **Opções:**
  - (a) Depois dos acertos: aplico o que as fichas 119 a 121 decidirem e gero em seguida, sem esperar o que depende do grupo (ficha 122).
  - (b) Hoje, como está: gero agora, e o que as fichas mudarem entra numa versão seguinte.
- **Recomendação:** (a). São acertos de texto que cabem na mesma sessão, e a versão que vai para o orientador já sai com eles.
- **Decisão:** (a), pelo Eric em 26/11/2026, no quadro (decisão 185): "Depois dos acertos (Recomendado)". A frase sobre autônomo e copiloto, o diagrama de arquitetura e a troca dos termos entram na fonte na mesma sessão, e o Word e o PDF saem em seguida, sem esperar o quadro dos papéis.

<!-- ! Alteração de IA - Revisar: bloco novo (27/11/2026) com as fichas 124 e 125: a versão 6 do documento do TCC, pedida pelo Eric depois de uma segunda revisão de fora sobre a versão 5, e a pergunta que ela deixou sobre os números das corridas no texto.
     ! Motivo: o Eric respondeu no quadro da sessão principal o que a versão 6 faz (ficha 124, gravada já fechada, com as palavras dele); ao planejar a retirada dos termos internos, apareceu uma escolha que muda o tamanho do trabalho: os números das corridas, que o documento usa 174 vezes como nome de cada medida. -->
## Abertas pela versão 6 do documento do TCC (27/11/2026)

### 124. O que a versão 6 do documento do TCC muda?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** O Eric mandou o PDF da versão 5 a uma segunda IA de fora (o parecer está fora do git, em `.superpowers/sdd/pos-fase-4/parecer-gemini-sobre-o-v5.md`). A sessão principal conferiu por script que os defeitos de renderização e de digitação que o parecer aponta não existem no PDF, e levou a ele, no quadro, três perguntas: se sai uma versão 6, o que fazer com "decisão N" no texto, e se a Fundamentação ganha duas subseções.
- **Por que importa:** O capítulo 6 tem 60 páginas, e a seção 6.10 repete por corrida o que as seções 6.1 a 6.8 contam por fase; o texto cita 185 vezes "decisão N", que só o repositório explica.
- **Opções:** as que a sessão principal ofereceu no quadro.
- **Recomendação:** as três marcadas como recomendadas.
- **Decisão:** pelo Eric em 27/11/2026, no quadro da sessão principal (decisão 186). Versão 6: "Acertos e reorganizar o cap. 6" (nas limitações e nos trabalhos futuros, o caminho rápido da cura de localizador sem o modelo, a gramática só nas chaves com nova tentativa e o agrupamento de falhas na esteira de integração contínua; a Conclusão dizendo que o ganho na tela veio da busca guiada pelos sinais de diferença, e não da escrita do modelo na biblioteca; o número da figura do hub apresentado antes dela; e a seção 6.10 fundida nas seções 6.1 a 6.8, cada tabela junto da sua análise, com as tabelas auxiliares e o número bruto por corrida num apêndice). Sobre "decisão N": "Pode cortar o uso da nomenclatura 'decisão N', mas sim explicar, na primeira vez, o que significa / qual foi a decisão de fato, levando em consideração de que quem estiver lendo o documento não terá lido nada além dele, ou seja, o documento deve ser explicativo e não deve ficar se embasando em explicações e tópicos que não estão nele mesmo". Fundamentação: "Sim, duas subseções curtas (Recomendado)", uma sobre injeção de falhas e outra sobre experimentos controlados com pessoas em engenharia de software, com poucas fontes primárias conferidas na origem.

### 125. O que acontece com "corrida N" no texto da versão 6?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** Pela decisão 186, a versão 6 tira do texto os números de decisão, de ficha e de pacote e diz em palavras o que foi decidido. O texto usa também "corrida N" 174 vezes, em 35 números diferentes (16 a 28b), como o nome de cada medida: as tabelas, as figuras e as remissões entre seções dependem desses nomes. Hoje nenhuma parte do documento lista as corridas, e quem lê só o documento encontra "corrida 18d" sem saber o que ela foi.
- **Por que importa:** Tirar os números das corridas obriga a reescrever quase todo o capítulo 6, as tabelas e as legendas, e o leitor perde o jeito de ligar uma tabela à outra; mantê-los sem explicação contraria a regra que o Eric deu para a versão 6.
- **Opções:**
  - (a) Manter "corrida N" como nome de cada medida, com um quadro novo no apêndice (cada corrida: a data, o que mediu, em quantos casos e a seção em que é lida), e, na primeira vez que uma corrida aparece em cada seção, dizer em palavras o que ela foi.
  - (b) Tirar os números das corridas do texto corrido e deixá-los só nas tabelas e no apêndice.
  - (c) Tirar os números das corridas de tudo, inclusive das tabelas.
- **Recomendação:** (a). O número da corrida é o nome da medida, como "Experimento 2" num artigo; o que faltava era o documento dizer o que cada uma é, e o quadro e a primeira menção resolvem isso sem reescrever o capítulo inteiro.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro da sessão do pacote Q8 (decisão 187): "Manter com quadro (Recomendado)". "Corrida N" fica como nome de cada medida; entra no apêndice o quadro das corridas, e o texto diz em palavras o que cada corrida foi na primeira vez que ela aparece em cada seção.

<!-- ! Alteração de IA - Revisar: ficha 126 acrescentada em 27/11/2026: depois da fusão da seção 6.10, o capítulo 6 ainda repete; segunda passada de corte, ou gerar a versão 6 como está.
     ! Motivo: a reorganização pedida (decisão 186) foi feita, mas um ensaio mostrou o capítulo 6 com 58 páginas, contra 60 na versão 5, e o revisor de leitura achou histórias contadas duas ou três vezes; cortar mais muda o texto que o Eric e o grupo já leram, e é escolha dele. -->
### 126. Depois da fusão, o capítulo 6 ainda repete: faz uma segunda passada de corte antes de gerar a versão 6?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** A seção 6.10 foi fundida nas seções das fases (6.3.1 a 6.8.1), quatro tabelas auxiliares foram para o Apêndice D, as citações a decisões saíram do texto, as corridas ganharam o quadro do Apêndice C e as duas subseções da Fundamentação entraram. Num ensaio da geração, o documento ficou com 144 páginas, e o capítulo 6 vai da página 59 à 117, 58 páginas, contra 60 na versão 5: o revisor que planejou a fusão só achou um parágrafo que repetia por inteiro o que a fase já dizia, porque quase todo parágrafo das antigas subseções da 6.10 traz algum número a mais. O revisor que leu o documento como quem só o tem achou 13 histórias contadas duas ou três vezes (por exemplo, a cura de 160 de 160 com 0,639 s em seis lugares; a regra R2 em cinco; o integrante 2 em cinco; o hub em quatro) e 7 números que aparecem de dois jeitos (como 67,6 s na tabela da Discussão contra 74,0 s no texto).
- **Por que importa:** A repetição do capítulo 6 era a principal crítica de forma da segunda revisão de fora, e continua quase do mesmo tamanho. Uma segunda passada mexe no texto que o grupo já leu e pede outra conferência dos números e outro revisor.
- **Opções:**
  - (a) Segunda passada de corte: em cada subseção nova (6.3.1 a 6.8.1), sai a frase cujo número já está no texto da fase, e fica só o que é número a mais, com a tabela; as histórias repetidas ficam contadas uma vez, na seção da fase, e a Discussão e a Conclusão remetem a ela; os 7 números de dois jeitos ganham a frase que diz que são contas diferentes. Depois, a conferência por script e um revisor, e então a geração.
  - (b) Só os 7 números de dois jeitos, e gerar a versão 6 com a repetição como está.
  - (c) Gerar como está.
- **Recomendação:** (a). É o ponto que a revisão de fora mais pesou, a geração é uma só, e a passada cabe antes da reunião de 02/12/2026.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 188): "Segunda passada (Recomendado)".

<!-- ! Alteração de IA - Revisar: fichas 127 e 128 acrescentadas em 27/11/2026: a geração do Word e do PDF da versão 6 do documento do TCC, e o roteiro de arguição que a segunda revisão de fora sugeriu.
     ! Motivo: a sessão principal pediu que a geração fosse perguntada ao Eric antes, e deixou o roteiro como escolha dele; as duas são decisões dele. -->
### 127. O Word e o PDF da versão 6 do TCC saem agora?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** A fonte do documento tem tudo o que as decisões 186 a 188 pediram: a seção 6.10 fundida nas seções das fases (6.3.1 a 6.8.1), quatro tabelas auxiliares no Apêndice D, o quadro das corridas no Apêndice C, as citações a decisões, fichas e etapas internas tiradas do texto (269 trocas, com a decisão dita em palavras onde a citação era a única explicação), a primeira menção de cada corrida explicada em cada seção, as duas subseções novas da Fundamentação (4.1.13 e 4.1.14, com quatro fontes conferidas na origem), os acertos de conteúdo (o caminho rápido da cura, a gramática nas quatro linhas, o agrupamento de falhas na esteira, de onde veio o acerto na tela e o 190 antes das capturas do hub), o rótulo da figura por classe e a segunda passada de corte (1.566 palavras a menos, sem nenhum número perdido). Um ensaio em rascunho deu 143 páginas, contra 138 da versão 5, com conferência sem marcação de IA limpa. O capítulo 6 tem 57 páginas: o corte encurtou o texto, mas o tamanho vem das 26 figuras, 14 delas na seção 6.7.
- **Por que importa:** A geração é uma só por versão. A última reunião com o orientador é em 02/12/2026.
- **Opções:**
  - (a) Gerar agora: o Word e o PDF da versão 6, com a conferência sem marcação de IA, os links do README e do `DETALHES-TECNICOS.md` trocados e a cópia na pasta `TCC/` do clone do orientador.
  - (b) Esperar: o Eric ou o grupo leem a fonte antes, e a geração sai depois.
- **Recomendação:** (a). O que foi pedido está feito e conferido por script; o que o grupo devolver depois da leitura pode sair numa versão seguinte.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 189): "Gerar agora (Recomendado)". O Word e o PDF da versão 6 saem no mesmo dia, com a conferência sem marcação de IA, os links do README e do `DETALHES-TECNICOS.md` e a cópia na pasta `TCC/` do clone do orientador.

### 128. Sai, ao lado do relatório da fase, um roteiro curto de arguição para a banca?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** A segunda revisão de fora lista perguntas prováveis da banca, com respostas (sobre o tempo da cura com o modelo no meio, a biblioteca escrita pelo modelo, a linha de base com integrantes do grupo, as aplicações-alvo controladas, a esteira de integração contínua e a gramática contra a probabilidade do rótulo). Um roteiro curto, só com respostas que o documento sustenta e a seção de cada uma, ajudaria o grupo a se preparar. Não entra no documento do TCC.
- **Por que importa:** É material de preparação para a defesa; não muda o documento. Custa uma passada de leitura.
- **Opções:**
  - (a) Sim: um arquivo `roteiro-de-arguicao.md` ao lado do relatório da Pós-Fase 4, com cada pergunta, a resposta curta e a seção do documento que a sustenta.
  - (b) Não.
- **Recomendação:** (a). As seis perguntas são as que um parecer de fora já fez, e a resposta de cada uma já está no documento; juntar num lugar só poupa o grupo.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 190): "Sim (Recomendado)". Sai `roteiro-de-arguicao.md` ao lado do relatório da Pós-Fase 4, com as seis perguntas, a resposta curta que o documento sustenta e a seção de cada uma; não entra no documento do TCC.

<!-- ! Alteração de IA - Revisar: fichas 129 a 132 acrescentadas em 27/11/2026 (a coletânea de erros sorteados para a banca, cartão #99 do Kanban do orientador), já fechadas com as respostas do Eric no quadro da sessão da coletânea.
     ! Motivo: o botão do hub roda sempre os mesmos dez cenários, e o Eric pediu erros sorteados para a banca não dizer que as rodadas são casos fixos; as quatro perguntas do desenho e as respostas precisam ficar registradas antes do código, com as contas que as sustentam. -->
### 129. Quantos erros entram na coletânea para a banca, e de onde eles vêm?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** O Eric pediu uma coletânea de cerca de 50 erros que apareçam sorteados nas rodadas do hub, para a banca não dizer que os casos são fixos. Hoje o botão "Ativar o agente e rodar os cenários" roda sempre os mesmos dez cenários da medida da Fase 5, na mesma ordem. Contando por script os registros versionados, já existem 58 erros distintos provados em corrida: 42 de contrato da API (41 combinações de página, modo de injeção e campo que a tela reproduziu na corrida 17, mais o `field_renamed` em `preco` da corrida 28b) e 16 quebras de localizador do front (4 roteiros vezes 4 modos), curadas na corrida 19. O gabarito de cada um (a causa certa e o campo certo) sai do próprio modo de injeção.
- **Por que importa:** Erro novo de verdade pede um modo de injeção novo, um gabarito e uma prova de que a tela mostra a falha; os 58 já têm os três. O tamanho sozinho não impede a banca de ver o mesmo erro duas vezes: isso depende do jeito de sortear (ficha 130).
- **Opções:**
  - (a) Os 58 provados, inclusive os 4 que o agente errou na medida; nenhum modo novo.
  - (b) 50 exatos, cortando 8 dos 58 por algum critério.
  - (c) Os 58 mais combinações de página, modo e campo que nunca rodaram, aprovadas por uma conferência sem o modelo, na janela do Eric.
- **Recomendação:** (a). Cortar 8 é escolher quem fica de fora, e qualquer critério vira pergunta da banca; os 4 que o agente errou mostram que a rodada não é ensaiada. Com (c), o acerto nos erros novos nunca foi medido.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 193): "Os 58 provados (Recomendado)".

### 130. Como o sorteio dos erros funciona?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** Com os 58 erros, sortear de novo a cada rodada dá 37% de chance de repetir algum erro em duas rodadas de 5 e 87% em duas de 10 (conta por script). Embaralhando a coletânea uma vez e tirando da pilha, nada se repete até a pilha acabar. A semente é o número que decide o embaralhamento: com o mesmo número, qualquer pessoa refaz o sorteio por um comando e chega à mesma lista.
- **Por que importa:** É o que responde "esses casos foram preparados": se um membro da banca diz o número, ninguém do grupo escolheu a ordem.
- **Opções:**
  - (a) Pilha com o número dito pela banca (sem número, a hora do clique); o número, a lista e a posição na pilha gravados antes de o primeiro erro ser ligado; um comando refaz a lista.
  - (b) Sorteio novo a cada rodada, pela hora.
  - (c) Sem sorteio: a banca escolhe os erros numa grade na tela.
- **Recomendação:** (a). Não repete erro até a pilha acabar (64 cartas, cerca de 86 minutos a 81 s por caso) e deixa a prova gravada.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 194): "Pilha com número da banca (Recomendado)".

### 131. Entram na pilha rodadas sem erro nenhum?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** Hoje toda rodada tem um erro ligado, e alguém pode dizer que o sistema "sabe" que sempre há erro. A ideia é pôr na pilha, junto com os 58 erros, 6 cartas sem falha, uma por página (catálogo, detalhe, busca, login, lista do administrador e reserva). Nelas o certo é a detecção não acusar nada e o modelo nem ser chamado. As 6 páginas já rodam sem erro em toda corrida, como referência.
- **Por que importa:** Mostra que a detecção não é combinada e que o agente não inventa erro.
- **Opções:**
  - (a) Sim, 6 cartas sem erro; a pilha fica com 64 cartas.
  - (b) Não, só os 58 erros.
- **Recomendação:** (a). Risco declarado: com a máquina lenta, a regra do tempo de resposta pode acusar uma falha que não existe, e isso aparece na tela.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 195): "Sim, 6 sem erro (Recomendado)".

### 132. O que a banca vê no hub, e quando?
- **Estado:** fechada em 27/11/2026
- **Quem decide:** Eric
- **Aberta em:** 27/11/2026
- **O que é:** Nos dois jeitos, a tela mostra o número, a posição na pilha e uma grade com as 64 cartas por classe, e ao fim da rodada a lista inteira e o comando que refaz o sorteio. O agente nunca vê o gabarito; a diferença é só o que a banca sabe antes.
- **Por que importa:** É o momento em que a banca compara a resposta do agente com o erro que foi ligado.
- **Opções:**
  - (a) O erro sorteado fica escondido até o agente responder; depois, um cartão lado a lado com o que foi ligado (modo, campo, página e a causa certa) e o que o agente disse, com acertou ou errou.
  - (b) A lista sorteada aparece antes de rodar.
- **Recomendação:** (a). A banca compara na hora, sem saber antes o que vinha.
- **Decisão:** (a), pelo Eric em 27/11/2026, no quadro (decisão 196): "Revela após a resposta (Recomendado)". O desenho inteiro foi aprovado em seguida (decisão 197) e está em `claude-memoria/plano-aprovado-coletanea-da-banca.md`.

## Abertas pela revisão final do documento do TCC (30/11/2026)

<!-- ! Alteração de IA - Revisar: fichas 133 a 140 abertas em 30/11/2026, com as escolhas que a revisão final do documento do TCC (versão 7) deixou para o Eric: o tamanho do corte, as datas, o ajuste da pergunta e dos objetivos, as edições novas das normas, os nomes de dois termos, a declaração do uso de IA, a coletânea da banca no documento e o roteiro de arguição.
     ! Motivo: o Eric pediu (30/11/2026) uma revisão final com métricas, capítulo por capítulo, com modelos diferentes com e sem contexto do projeto, e a conferência das datas; a revisão achou consertos de norma e de contradição, que são feitos direto, e oito pontos que são escolha, cada um numa ficha. Os números vêm do registro das medidas (`ferramentas/revisao_final_tcc.py`) e das avaliações dos sete leitores, juntadas por script; nenhum foi digitado de cabeça. -->

<!-- ! Alteração de IA - Revisar: fichas 133 a 140 fechadas em 30/11/2026, com a resposta do Eric a cada uma no quadro da sessão principal (decisões 198 a 205).
     ! Motivo: as oito fichas estavam abertas e o Eric respondeu todas no mesmo dia; fechar é trocar o Estado e preencher a Decisão, com as palavras dele, sem apagar o texto da ficha. -->

### 133. Quanto do texto do TCC é cortado na revisão final?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** A revisão final mediu a versão 7 por script (`ferramentas/revisao_final_tcc.py`) e passou o texto por sete leitores, cada um um modelo de linguagem: três sem nenhum contexto do projeto (Haiku, Opus e Fable) e quatro com contexto (Haiku, Sonnet, Opus e Fable), todos com a mesma rubrica de seis critérios e notas de 1 a 4. O que saiu: nas seções 1 a 7 a frase tem em média 35,1 palavras, 357 das 1.012 frases têm 40 palavras ou mais, e a Conclusão tem uma frase de 322 palavras; em concisão, a seção 6.7 teve nota 1,0 e a Metodologia 1,29, enquanto conteúdo e evidência ficou entre 3,14 e 3,29 nas seções de resultado; 127 trechos foram apontados por dois leitores ou mais; os cortes que cada leitor marcou somam, na mediana, 6.990 palavras. Os sete põem entre as prioridades tirar do corpo o bastidor (as etapas internas P0 a P8 e Q0 a Q8, as regras de leitura numeradas, os códigos de commit, os nomes de arquivo e de script, as contagens de teste, o histórico do hub) e contar cada resultado uma vez só. O parecer do ChatGPT sobre a versão 7 e o do Gemini sobre a versão 5 dizem o mesmo.
- **Por que importa:** O resultado do trabalho é sólido, mas hoje fica difícil de achar no meio do texto. A versão final é a que a banca lê, e a apresentação é em 04/12/2026.
- **Opções:**
  - (a) Corte firme. Sai do corpo o bastidor listado acima; na seção 6, a abertura de cada fase e a subseção de detalhe viram um texto só, com cada resultado dito uma vez, e a tabela de resumo da Discussão encolhe; as limitações, hoje espalhadas, viram uma lista só; o instalador, o hub, a seleção pelo Git, o colibri e o Brainiac ficam em poucas frases, com o detalhe nos apêndices; as frases de mais de 60 palavras são quebradas. É a opção que mais mexe: cerca de metade dos parágrafos das seções 5 e 6. O trabalho é feito bloco a bloco, com um script que confere que nenhum número de resultado sumiu, e a versão 7 continua guardada.
  - (b) Corte médio. Só os 127 trechos apontados por dois leitores ou mais, as frases de mais de 60 palavras, as limitações numa lista só e o bastidor mais evidente (códigos de commit, nomes de arquivo, contagens de teste). A estrutura da seção 6 fica como está.
  - (c) Sem corte. Entram só os consertos de norma, de contradição e de data das outras fichas.
- **Recomendação:** (a). Os sete leitores, o Gemini e o ChatGPT apontam o mesmo problema, e as notas de concisão das seções 5 e 6.7 são as mais baixas do documento. O risco é mexer muito a dois dias da reunião com o orientador; ele é contido pela conferência por script e por o Eric ver, bloco a bloco, quantas palavras saíram, antes de o Word ser gerado.
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 198): "Corte firme (Recomendado)".

### 134. O que acontece com as datas que aparecem no documento?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** O Eric considera que as datas, a maioria em tabelas, não são informação útil ao documento, e pediu que fossem conferidas e, se necessárias, mostradas de outro jeito. O script achou 198 datas e horas na versão 7. Delas, 97 estão nas referências (93 em "Acesso em:", que a NBR 6023 exige) e 1 nos dados da capa. Sobram 100: 39 em tabelas (25 no quadro das corridas do Apêndice C, 13 na tabela das fases da seção 5.1 e 1 no Apêndice B), 53 em parágrafos (3 delas são durações de máquina, como 57h59) e 8 em títulos de tabela, fontes de figura, listas e glossário. Os sete leitores deram veredito por tipo de data. Consideraram dispensáveis as do histórico do hub e das capturas de tela, as das tabelas do corpo, as de fechamento de fase e as de cada corrida no texto. Cinco pediram que o período das sessões com as pessoas vire um intervalo em dias, porque é o que pesa como limite da medida. Sobre a coluna de data do quadro das corridas eles se dividiram entre manter só ali, tirar e reduzir ao mês.
- **Por que importa:** Data de dia no texto conta a história do desenvolvimento, e não o método nem o resultado. O que quem lê precisa saber é em que período cada medida foi feita e em que ordem.
- **Opções:**
  - (a) O texto e as tabelas do corpo ficam sem data de dia. O período de cada fase, em mês e ano, entra uma vez só, na tabela das fases da seção 5.1, no lugar da coluna "Estado", que hoje diz "Concluída" em todas as linhas. As sessões com as pessoas passam a dizer o intervalo entre a primeira e a última. As durações de máquina ficam, em horas. O quadro das corridas do Apêndice C mantém a data, porque é ela que liga cada corrida ao registro no repositório.
  - (b) Igual à (a), mas o quadro das corridas também perde a coluna de data: nenhuma data de dia no documento, fora as referências.
  - (c) Deixar como está.
- **Recomendação:** (a). Tira as datas de onde elas são ruído e guarda, num lugar só e fora do corpo, a que serve para achar o registro de cada corrida.
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 199): "Só no Apêndice C (Recomendado)".

### 135. A pergunta de pesquisa e os objetivos são ajustados ao que foi feito?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** Cinco dos sete leitores deram nota 2 ao alinhamento entre objetivos, método e resultados, e dois deram 3. Os pontos: a comparação com as pessoas, que o resumo chama de resultado central, não está na pergunta de pesquisa nem nos objetivos, e a Conclusão liga essa comparação ao quinto objetivo, que não fala em pessoas; o quinto objetivo ainda cita o fuzzing (mutação aleatória das respostas da API) "reservado a fases posteriores", que não foi feito; e o objetivo geral diz que a autocura usa o modelo de linguagem, quando ela é feita em código, o que o Eric já decidiu manter e explicar no texto (decisão 181).
- **Por que importa:** É a primeira coisa que uma banca confere: se cada objetivo tem método, resultado e conclusão, e se o resultado principal responde a um objetivo.
- **Opções:**
  - (a) Manter a pergunta e os objetivos como estão e só explicar: a frase que explica as três partes da pergunta (seção 1.2) passa a dizer que o tempo de reparo é comparado com o de pessoas, e a seção 5.6 passa a dizer que a cura é feita em código.
  - (b) Além da (a), ajustar a redação do quinto objetivo específico: ele passa a dizer que o desempenho é medido contra uma linha de base manual, que o projeto de pesquisa já previa no método, e perde a menção ao fuzzing. O título, o objetivo geral e os outros quatro objetivos ficam.
  - (c) Reescrever a pergunta, a hipótese e os objetivos.
- **Recomendação:** (b). Resolve o que os leitores apontam com a menor mudança: o resultado central passa a responder a um objetivo, e sai do objetivo o que não foi feito.
- **Decisão:** (b), pelo Eric em 30/11/2026, no quadro (decisão 200): "Ajustar o 5º objetivo (Recomendado)".

### 136. O documento passa a seguir as edições novas das normas da ABNT?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** A conferência na origem, em 30/11/2026, mostrou três edições mais novas do que as que o documento segue: a NBR 14724 (trabalhos acadêmicos), de dezembro de 2024; a NBR 6023 (referências), de maio de 2025; e a NBR 10520 (citações), de julho de 2023. Não foi achado manual de normalização da UNICID aberto na web. O que o script e os revisores acharam fora da norma em vigor: as 74 chamadas de citação entre parênteses estão em caixa alta, e a norma de 2023 pede só a inicial maiúscula, como em (Lopes, 2020); as 51 ocorrências de "et al." estão sem itálico; 48 das 51 linhas "Fonte:" de figura e de tabela apontam para seções do Memorial, scripts ou pastas, e a norma pede uma citação ou a frase "elaborado pelos próprios autores"; 57 das 98 referências têm algo a acertar, quase sempre a forma dos trabalhos de evento e dos textos ainda sem revisão por pares, e algumas têm erro de fato conferido na origem, como um prenome, uma editora, um veículo e um ano; o número da página está a 1,22 cm do topo, e a norma pede 2 cm; o glossário tem dois pares fora da ordem alfabética, e quatro seções abrem direto num subtítulo, sem texto; a capa e a folha de rosto usam título em corpo 16 e 14, como no molde do orientador, e a norma diz corpo 12 em todo o texto, inclusive na capa.
- **Por que importa:** A banca pode conferir a forma pelo que está em vigor, e a caixa das citações aparece em quase todas as páginas.
- **Opções:**
  - (a) Aplicar tudo, inclusive o corpo 12 na capa e na folha de rosto.
  - (b) Aplicar tudo, menos a capa e a folha de rosto, que ficam como no molde do orientador.
  - (c) Aplicar só as referências, as fontes de figura e de tabela e o glossário, sem trocar a caixa das citações.
- **Recomendação:** (b). As mudanças são feitas por script e conferidas por contagem; a capa é a do molde que o orientador entregou.
- **Decisão:** (b), pelo Eric em 30/11/2026, no quadro (decisão 201): "Tudo, menos a capa (Recomendado)".

### 137. Os nomes "MTTR" e "trilha de raciocínio aberta" ficam, com definição mais clara, ou mudam?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** O parecer do ChatGPT sobre a versão 7, conferido ponto a ponto contra o documento, levanta três nomes. O MTTR (tempo médio de reparo) soma duas coisas: na quebra de localizador o relógio para quando o fluxo volta a passar, e na quebra de contrato para quando o diagnóstico é conferido, sem reparo. "Trilha de raciocínio aberta" pode ser lida como o raciocínio interno do modelo, e é um registro montado por código. E "sabe quando não sabe" promete mais do que foi medido: a confiança separa em parte os acertos dos erros, e o documento já diz que ela serve de triagem, e não de barreira, mas ela não foi calibrada. A conferência mostrou que o documento já separa os dois tempos e já diz o que a trilha é; falta dizer isso na primeira vez em que cada nome aparece.
- **Por que importa:** São os nomes que a banca vai ouvir na apresentação, e os três convidam a mesma pergunta: o nome diz mais do que a medida?
- **Opções:**
  - (a) Manter os dois nomes e definir na primeira menção: o MTTR como o tempo até o resultado verificado, com o tempo de reparo e o tempo de diagnóstico mostrados em separado; a trilha como o registro, montado por código, do que o agente observou, recuperou e respondeu. "Sabe quando não sabe" vira "sinaliza quando pode estar errado" na explicação da pergunta e na Discussão.
  - (b) Renomear: o MTTR agregado vira "tempo até o resultado verificado" (38 ocorrências, uma figura e as regras escritas antes da medida) e a trilha vira "trilha de auditoria" (10 ocorrências).
- **Recomendação:** (a). Os nomes vêm do projeto de pesquisa e das regras escritas antes de medir; trocar depois do resultado pareceria ajuste posterior, e a definição resolve a ambiguidade.
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 202): "Manter e definir (Recomendado)".

### 138. A declaração do uso de inteligência artificial (seção 5.9) é completada?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** A seção 5.9 declara que o desenvolvimento contou com um agente de apoio de IA e lista três pontos em que ele tomou parte na avaliação. A conferência contra as decisões do Memorial achou outros que o documento não declara nesse lugar: a primeira passada dos vereditos das edições da Fase 3, dita só na seção 5.4; a curadoria das leituras dos verbetes da biblioteca, em que a IA fez 77 trocas em 26 leituras (decisão 115), que não está dita em lugar nenhum do documento; e a pré-análise dos 36 casos inéditos da Fase 4, que apontou os 10 que um autor leu um a um (decisão 100). Além disso, esta revisão final usou sete modelos como leitores, e o grupo pediu parecer a dois assistentes de fora: o Gemini, sobre a versão 5, e o ChatGPT, sobre a versão 7.
- **Por que importa:** A declaração é o que protege o trabalho de uma leitura de má-fé: tudo o que a IA fez em algo que foi medido tem de estar dito num lugar só.
- **Opções:**
  - (a) Completar a seção 5.9: as participações da IA na avaliação passam de três para as que a conferência achou, uma frase cada, e entra uma frase sobre a revisão final do texto por modelos de linguagem, com as correções conferidas contra as fontes.
  - (b) Deixar como está.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 203): "Completar (Recomendado)".

### 139. A coletânea de erros sorteados para a banca entra no documento?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** A coletânea (64 cartas: 58 erros já provados nas corridas e 6 sem erro, sorteadas por uma pilha que o número dito pela banca embaralha) foi feita em 27/11/2026, depois da versão 7, e o documento não fala dela. Um leitor com contexto apontou a falta.
- **Por que importa:** É o que a banca vai ver rodando em 04/12/2026; se o documento não disser o que é, ela parece coisa de fora do trabalho.
- **Opções:**
  - (a) Uma frase na seção do hub (5.8), como uso do produto e sem número de medida, porque a rodada com o modelo não é medida do trabalho.
  - (b) Fica fora do documento e só aparece na apresentação.
- **Recomendação:** (a).
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 204): "Uma frase no hub (Recomendado)".

### 140. O roteiro de arguição ganha as perguntas do parecer do ChatGPT?
- **Estado:** fechada em 30/11/2026
- **Quem decide:** Eric
- **Aberta em:** 30/11/2026
- **O que é:** O roteiro de arguição (`Documentacao/memorial/3-resultados-e-analises/roteiro-de-arguicao.md`) tem seis perguntas prováveis da banca. O parecer do ChatGPT traz vinte, e a conferência achou cinco temas que o roteiro não cobre: por que não usar ferramentas de teste de contrato (Pact, OpenAPI); o que acontece quando a causa não está entre as 23 da taxonomia; por que a busca é por palavras (BM25) e não por embedding; confiança contra calibração; e a proteção de dados ao rodar o modelo na máquina.
- **Por que importa:** São perguntas que um avaliador de fora fez só com o PDF na mão.
- **Opções:**
  - (a) Acrescentar os cinco temas, cada um com a resposta curta que o documento sustenta e a seção.
  - (b) Deixar o roteiro como está.
- **Recomendação:** (a). Não muda o documento do TCC.
- **Decisão:** (a), pelo Eric em 30/11/2026, no quadro (decisão 205): "Ampliar (Recomendado)".

<!-- ! Alteração de IA - Revisar: fichas 141 e 142 abertas e fechadas em 01/12/2026 (decisões 206 e 207), depois de o corte da decisão 198 ser aplicado na fonte do documento do TCC e de a prévia em PDF ser medida.
     ! Motivo: o corte tirou 15 páginas do texto das seções 1 a 7, mas o detalhe que foi para os apêndices fez o total de páginas subir, o que é uma escolha do Eric; e a conferência das alegações deixou uma pergunta de fato sobre a origem de uma meta citada na seção 6.2. -->

### 141. Os apêndices novos ficam com todo o detalhe ou são enxugados antes de a versão 8 ser gerada?
- **Estado:** fechada em 01/12/2026
- **Quem decide:** Eric
- **Aberta em:** 01/12/2026
- **O que é:** O corte da ficha 133 está aplicado na fonte do documento. Nas seções 1 a 7 o texto caiu de 35.528 para 28.611 palavras, a frase média foi de 35,1 para 25,0 palavras, e não sobrou frase de 60 palavras ou mais (`medidas-v7.json` e `medidas-v8-fonte.json`, de `ferramentas/revisao_final_tcc.py`). Na prévia em PDF, essas seções foram de 102 para 87 páginas. O detalhe que saiu do corpo foi para três apêndices novos: o E (protocolo da linha de base manual e regras de leitura da Fase 5), o F (instalador, hub de revisão e seleção de cenários pelo Git) e o G (ferramentas avaliadas e descartadas); o Apêndice D também recebeu tabelas. Com isso os apêndices foram de 9 para 29 páginas, e o total, de 142 para 149.
- **Por que importa:** O pedido da revisão era um documento menos prolixo. O texto que a banca lê está mais curto, mas o arquivo ficou sete páginas maior que a versão 7.
- **Opções:**
  - (a) Enxugar os apêndices E e F antes de gerar. O E fica com o quadro das regras de leitura e um resumo do protocolo; o F, com o essencial do instalador, as duas capturas de tela do hub e a tabela da seleção pelo Git. O passo a passo completo continua no repositório (`protocolo-linha-de-base-manual.md`, `tutorial-do-integrante.md`, `relatorio-instalador-maquina-limpa.md`), que o Apêndice B indica. Estimativa: cerca de 140 páginas.
  - (b) Gerar como está, com 149 páginas: o texto mais curto e os apêndices com todo o detalhe, como a opção (a) da ficha 133 dizia.
  - (c) Ainda não gerar: o Eric lê a prévia em PDF e diz o que ajustar.
- **Recomendação:** (a). É a que atende ao pedido de um documento mais enxuto sem tirar nada do repositório; os apêndices E e F guardam hoje o passo a passo que só interessa a quem vai repetir a sessão ou instalar o produto.
- **Decisão:** (a), pelo Eric em 01/12/2026, no quadro (decisão 206): "Enxugar E e F e gerar (Recomendado)".

### 142. De onde veio a meta de 70 a 80% de acerto citada na seção 6.2?
- **Estado:** fechada em 01/12/2026
- **Quem decide:** Eric
- **Aberta em:** 01/12/2026
- **O que é:** A seção 6.2 diz que, no prompt linear, só o granite4.2:8b chegou perto "da meta de 70–80% de acerto". A conferência das alegações não achou a origem dessa meta: ela aparece no plano da Fase 2-B (`claude-memoria/plano-aprovado-fase-2b.md`) e em nenhum registro anterior. Na dúvida, o texto da versão 8 passou a dizer que é uma meta "que o grupo se pôs para o diagnóstico (um alvo do projeto)".
- **Por que importa:** Uma meta sem origem pode ser lida como tirada da literatura. Se ela veio do projeto de pesquisa ou do orientador, o texto deve dizer isso.
- **Opções:**
  - (a) É um alvo que o próprio grupo se pôs: o texto fica como está na versão 8.
  - (b) Veio do projeto de pesquisa aprovado: o texto passa a dizer isso.
  - (c) Foi combinada com o orientador: o texto passa a dizer isso.
- **Recomendação:** (a), se for o caso; só o Eric sabe a origem.
- **Decisão:** (a), pelo Eric em 01/12/2026, no quadro (decisão 207): primeiro "Do projeto de pesquisa"; depois de saber que a meta não aparece nas versões do projeto de pesquisa do repositório, "Deixar 'alvo do grupo' (Recomendado)".

## Histórico — pendências fechadas ou consolidadas (texto original preservado)

<!-- ! Alteração de IA - Revisar: bloco criado em 28/09/2026 com o texto ORIGINAL das pendências anteriores (lista da seção 8 do Memorial e blocos de 11/09, 21/09 e 22/09), movido sem reescrita; as que continuam de pé apontam para a ficha que as consolidou ("→ ficha N"); os comentários de alteração antigos deste arquivo vêm logo abaixo, também sem mudança.
     ! Motivo: o Eric pediu as pendências em linguagem direta, mas não a perda do registro — cada bullet abaixo é o que se sabia quando a pendência foi aberta ou fechada, e é o que a documentação do TCC vai citar. -->
<!-- ! Alteração de IA - Revisar: arquivo criado ao separar o Memorial de Desenvolvimento
     por tópicos (Documentacao/memorial/).
     ! Motivo: o memorial único passou de 400 linhas misturando decisões, achados, pesquisa e
     referências; separado por tema, cada assunto é revisável sozinho e o índice mostra onde
     está cada coisa. Conteúdo MOVIDO sem reescrita; a numeração das seções é a do memorial
     original porque o próprio texto se refere a ela ("ver 4.12", "decisão 19"). -->
<!-- ! Alteração de IA - Revisar: em 11/09/2026 foram fechadas as pendências dos fixtures do
     achado 4.20 e da escolha do padrão de produção, e acrescentadas as que a Fase 3 abre
     (rodar a bateria, preencher os relatórios, revisar as edições, rodada complementar da
     pesquisa, conferir o Faceli 3. ed., o log fora do git).
     ! Motivo: as duas primeiras já tinham sido resolvidas — os 4 fixtures foram corrigidos
     (decisão 34) e a escolha do modelo passou a ser o resultado da Fase 3 (decisão 36) —, e
     pendência resolvida que continua na lista faz o Eric reabrir uma investigação encerrada.
     As novas ficam registradas antes de a bateria rodar porque uma delas (quando ocupar a
     máquina por ~60 h) é decisão dele, não do harness. -->
<!-- ! Alteração de IA - Revisar: o link do cabeçalho para o índice virou
     ../Memorial%20de%20Desenvolvimento.md (era ../../).
     ! Motivo: este arquivo fica em Documentacao/memorial/, um nível acima dos demais tópicos,
     que ficam em memorial/1-.../ e por isso usam ../../. Com dois níveis, o caminho saía de
     Documentacao/ e apontava para a raiz do repositório, onde não existe
     "Memorial de Desenvolvimento.md" - o link do topo não abria. -->
<!-- ! Alteração de IA - Revisar: em 12/09/2026 (revisão final da Fase 3): a pendência do PDF
     passou a dizer quantos comentários de marcação há para remover (20); a da bateria registra
     o piloto de 10 casos e a projeção do executor; a da rodada complementar da pesquisa passou
     a dizer o que ela é (as lacunas das oito seções "Lacunas" do levantamento, uma por tópico)
     e por que continua adiada; e entraram quatro pendências novas do Eric — Ollama 0.34.0 (não
     reverter), `Tee-Object` em `rodar_fase2b.ps1`/`fase2b.log`, cinco referências ABNT sem
     URL/DOI e o cronograma do ABNT sem linha para a Fase 3.
     ! Motivo: cada uma tem origem verificada e nenhuma estava aqui — a contagem de 20 é
     `grep -c "<!--"` no documento ABNT em 12/09/2026, já com as duas marcações da revisão
     final do mesmo dia (§2.4 e §3.4); o piloto e a projeção vêm dos
     relatórios da T12 e da T7; "8 lacunas" não dizia que lacunas eram; o Ollama atualizou
     sozinho antes da bateria e a decisão de não reverter precisa ficar visível para o Eric;
     o defeito do `Tee-Object` foi achado no piloto (`fase3.log` com bytes UTF-16) e existe
     igual no `.ps1` da 2-B, que é fase fechada — mexer nele é decisão do Eric; as cinco
     referências e o cronograma vieram da revisão do documento ABNT (T15). -->
<!-- ! Alteração de IA - Revisar: segunda passada de 12/09/2026 — no bullet do `Tee-Object`,
     "limitação conhecida, sem correção" dos acentos no `fase3.log` passou a registrar que a
     correção existe e já está no `rodar_fase3.ps1`; no bullet do cronograma do ABNT, a tabela
     passou a ser descrita como é (Mês 1 a Mês 7, sem linha para a biblioteca gerida pelo modelo).
     ! Motivo: a revisão da T12 (12/09) concluiu que `[Console]::OutputEncoding` em UTF-8 resolve
     os acentos e que o relatório da T12 errava ao dizer "sem correção"; a onda final de correções
     pôs `[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)` no
     `rodar_fase3.ps1`, antes de chamar o Python (arquivo gravado às 19:26 de 12/09; o
     `fase3.log` do piloto, das 10:46, é anterior e continua com `├º`). Pendência que diz "sem
     correção" quando há uma manda o Eric conviver com um defeito já resolvido. O cronograma do
     ABNT (§5) tem sete linhas, Mês 1 a Mês 7 — "vai de Mês 2 a Mês 3" descrevia uma tabela de
     duas linhas. -->

### Lista original (seção 8 do Memorial)

- **Regerar o PDF** do projeto de pesquisa a partir do Markdown corrigido, e remover os **20 comentários de marcação** (`<!-- ! Alteração de IA … -->`, contados em 12/09/2026, depois da revisão final) antes da entrega final. → ficha 11(g).
- **Fichamento formal** das 7 referências: o recorte de cada uma já está embutido nas seções 2.2 a 2.6 do projeto de pesquisa, mas não existe documento de fichamento separado. → ficha 11(a).
- **Fechada em 11/09/2026 — padrão de produção do modelo**: deixou de ser uma escolha a fazer sobre os números da 2-B e passou a ser o resultado da Fase 3, pela acurácia balanceada nos 36 casos de avaliação, com veto por autoenvenenamento (decisão 36). A restrição de licença continua valendo como critério de desempate — `qwen2.5-coder:3b` tem licença de pesquisa; `qwen2.5:7b` e `granite4.2:8b` são Apache 2.0 — e o `install.py` segue apontando para o 3b até a decisão sair. **Atualização de 23/09/2026:** a decisão saiu (`qwen2.5:7b` com L1, decisão 52) e o `install.py` passou a baixar `qwen2.5:7b`.
- **Validação em Linux**: o instalador foi testado apenas em Windows. Os caminhos de `apt` e `brew` seguem convenções estabelecidas, mas não foram executados. → ficha 11(b).
- **Critérios de aceitação quantitativos**: definidos no planejamento (fórmula de MTTR, Task Success, linha de base manual, volume), mas ainda não incorporados ao corpo do projeto de pesquisa além da §3.4. → ficha 11(c).
- **Fase 2-B concluída na máquina-alvo** (07–09/09/2026; relatório em `3-resultados-e-analises/fase-2b-relatorio-por-modelo.md`). Decisões que ela deixou para o Eric:
  - **Modelo padrão de produção** entre `qwen2.5-coder:3b` + A2 (63%, 30 s, 2,3 GB, licença de pesquisa), `qwen2.5:7b` + A2 (70%, 61 s, 5,2 GB, Apache 2.0) e `granite4.2:8b` + A2 (77%, 124 s, 6,6 GB, Apache 2.0). O `install.py` ainda aponta para o 3b. **Passou a ser decidida pela Fase 3** (ver acima) — decidida em 22/09/2026: `qwen2.5:7b` com a biblioteca L1 (decisão 52); `install.py` trocado em 23/09.
  - **Modo de operação do agente = biblioteca recuperada (A2)**; biblioteca inteira no prompt descartada. — Adotado na Fase 3 (condição A2, k = 3) e na decisão 52.
  - **Melhorar o recuperador antes de trocar de modelo**: hit@3 de 79% limita o Granite a 77% (com o verbete certo, 100%). Experimentos baratos e offline: k = 5 (hit@5 já é 90%), sinais em código para a classe de tradução (verbete certo no top-3 em só 47%), embedding denso `embeddinggemma:300m` via `validar_banco.py --embedding`. — **Em aberto em 23/09/2026**: é candidata ao novo plano (Fase 4); o levantamento das LLMs locais (§6.12, decisão 55) já adotou a recuperação híbrida BM25 + embedding pequeno com reordenação. → ficha 11(f).
  - **Validação por código como porta obrigatória da biblioteca** na Fase 3 (achado 4.24: verbete errado é seguido em 93–96% dos casos). — Feita: 30 códigos de rejeição em `evolucao_biblioteca.py`, 658 rejeições na bateria.
- **O `fase2b.log` da máquina-alvo não foi versionado** (`*.log` no `.gitignore`); ele contém a Verificação 0 do i5. Versionar com `git add -f` ou tirar `*.log` da regra para `experimentos/resultados_alvo/`. **O mesmo vale para o `fase3.log`**, que a bateria da Fase 3 grava em `resultados_alvo/fase3/`: sai do commit pela mesma regra, e é o único registro corrido da execução (projeções de tempo, época a época, abortos). Se interessar guardar, é `git add -f`. — **Ainda fora do git em 23/09/2026** (`git ls-files` não lista nenhum dos dois). → ficha 7.
- **Fechada em 11/09/2026 — corrigir os fixtures que contradizem o código** (4.20): os quatro (`sin-1`, `sin-2`, `semt-13`, `efe-13`) foram corrigidos antes de a Fase 3 rodar (decisão 34), com o efeito na recuperação e no pareamento entre fases registrado no fechamento do achado 4.20. **Não é pendência** a imprecisão equivalente dentro da biblioteca original — o verbete `negocio/pagina-produtos-api.md` lista nos `sintomas` a mesma descrição que o código não produz: ela foi mantida de propósito (é a versão L0 de todos os modelos e é a mesma com que a 2-B rodou) e vira alvo de observação na Fase 3.
- **Ablação base × instruct** (`qwen2.5:0.5b-base` × `0.5b-instruct`) como piso metodológico, se a banca pedir um "modelo sem instrução" no lugar do GPT-2. → ficha 11(d).

### Abertas pela Fase 3 (11/09/2026)

<!-- ! Alteração de IA - Revisar: pendência fechada em 21/09/2026 (a bateria rodou em 13–15/09) e bloco novo "Abertas pelo plano complementar (21/09/2026)" ao fim do arquivo.
     ! Motivo: o texto ainda dizia "o Eric decide quando a máquina pode ficar ocupada"; os marcos vêm de `resultados_alvo/fase3/fase3.log` e de `maquina.json` (Ollama 0.34.0; 3 relances = 1 por modelo). -->
- **Fechada em 15/09/2026 — Rodar a bateria da Fase 3** (rodou de 13/09 08:45 a 15/09 18:44: `FIM da Fase 3 - duracao total 58h59 - modelos com falha: nenhum`, 57h59 entre o primeiro e o último marco; 2.088 inferências; Ollama 0.34.0; resultados no commit b9f9ad9). Texto original da pendência: 4 modelos × 3 épocas, 522 inferências por modelo, **~60 h de CPU** na máquina-alvo. O Eric decide quando a máquina pode ficar ocupada; o piloto mede a projeção real antes. A bateria é resumível (época fechada é pulada, época aberta é reconstruída do JSONL), então pode ser partida em pedaços. O piloto de 10 casos do orquestrador rodou em 12/09/2026 (`rodar_fase3.ps1 -Piloto`: `qwen2.5-coder:3b`, 1 época, 00h13, 0 de 6 propostas aceitas; a retomada reconstruiu a `epoca-1` com o mesmo hash); a projeção do executor (`--so-projecao`) para os 4 modelos × 3 épocas é de **67,18 h**, contra ~60 h do plano.
<!-- ! Alteração de IA - Revisar: duas pendências fechadas em 22/09/2026 (relatórios preenchidos; revisão das edições em primeira passada pela IA, a pedido do Eric). ! Motivo: os textos abaixo são os originais; o que restou de cada uma (revisão dos vereditos pelo Eric, regeneração combinada do resumo) está no bloco de 22/09 ao fim do arquivo. -->
- **Fechada em 22/09/2026 — Preencher os relatórios da Fase 3** (§2–§9 e §12 do relatório, §3–§6 da comparação, vereditos no 4.29 e achados 4.30–4.35, mais [`analise-decisoria-modelo-final.md`](3-resultados-e-analises/analise-decisoria-modelo-final.md); tabelas por `gerar_tabelas_relatorio_fase3.py --check`). Texto original: `3-resultados-e-analises/fase-3-relatorio-por-modelo.md` e `comparacao-entre-fases.md` estão pré-registrados com os lugares dos números marcados; cada número sai de `resumo_fase3.json`, `avaliacao_fase3.json` e `comparacao_fases.md`, nenhum digitado à mão. Os vereditos das hipóteses H1–H6 entram no achado 4.29.
- **Fechada em 22/09/2026 (primeira passada pela IA; o Eric revisa) — Revisão humana das edições**. Texto original: o Eric preenche `Correta` / `Parcial` / `Errada` nos arquivos `resultados_alvo/fase3/revisao_edicoes__<modelo>.md` (até 30 edições por modelo) e `avaliar_fase3.py` reapura. A validação em código diz se a edição podia entrar; só a leitura humana diz se ela está certa sobre o sistema.
<!-- ! Alteração de IA - Revisar: pendência fechada em 21/09/2026 (rodada 2 integrada em §6.9.9–6.9.17 e mapa em §6.10). ! Motivo: o Workflow pesquisa-r2 fechou as oito lacunas (146 aprovadas, 6 rejeitadas, 1 além do teto em 153 verificações; 104 referências novas) e a integração foi feita por ferramentas/integrar_pesquisa.py; o texto abaixo é o original da pendência. -->
- **Fechada em 21/09/2026 — Rodada complementar da pesquisa bibliográfica**: as lacunas das oito seções "Lacunas" do levantamento de 11/09/2026 (uma por tópico) não chegaram a ser pesquisadas, por limite de sessão, e continuam adiadas até a onda final da Fase 3 terminar — em 12/09 dois workflows simultâneos derrubaram agentes por limite de sessão, e nada no repositório depende dessa rodada para o Eric commitar. Ficam listadas em [`2-pesquisa-e-literatura/levantamento-2026-09-11-fase-3.md`](2-pesquisa-e-literatura/levantamento-2026-09-11-fase-3.md), para não se perderem.
- **Conferir os capítulos do Faceli 3. ed. (2025) com o exemplar**: a edição e o sumário foram verificados na ficha da editora, mas o conteúdo dos capítulos citados (Cap. 10, avaliação de modelos preditivos, entre outros) não foi lido no livro. Citação com número de página exige o exemplar em mãos (decisão 37). → ficha 11(e).
- **Ollama 0.34.0 — não reverter**: o runtime atualizou sozinho de 0.33.3 (bateria da 2-B) para 0.34.0 em 12/09/2026, antes da bateria da Fase 3 (a máquina é corporativa e a atualização é automática). Decidido não reverter: a Fase 3 roda em 0.34.0, `maquina.json` grava a versão e a decisão 44 a põe em todo registro; o relatório da Fase 3 (§11) e a comparação entre fases declaram a diferença de versão como fator não controlado no pareamento 2-B A2 × F3 L0. Registrado para o Eric saber que a bateria não roda na versão da 2-B. — **Fechada em 23/09/2026**: o Ollama passou a 0.34.1 depois da bateria e a ponte de versão de 21/09 mostrou os três Qwen pareáveis (decisão 47; relatório §11).
- **`Tee-Object` em `rodar_fase2b.ps1` grava o log em UTF-16** (o `fase2b.log` já gravado tem trechos assim, com bytes nulos): é o mesmo defeito encontrado e corrigido em `rodar_fase3.ps1` no piloto de 12/09/2026 (trocado por `ForEach-Object` + `Add-Content -Encoding utf8`). A 2-B está fechada e seus arquivos em `resultados_alvo/` não mudam; aplicar o mesmo patch em `rodar_fase2b.ps1` (só corridas futuras) é decisão do Eric. Os acentos trocados no `fase3.log` do piloto (`recupera├º├úo`) eram outro defeito — o PowerShell decodificava a saída do Python pela codepage do console — e têm correção: a revisão da T12 (12/09) concluiu que `[Console]::OutputEncoding` em UTF-8 resolve, e a onda final de correções pôs `[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)` no `rodar_fase3.ps1`, antes de chamar o Python; conferido no piloto v2 de 13/09/2026 (`fase3.log` novo: 0 bytes nulos e 0 acentos trocados). <!-- ! Alteração de IA - Revisar: em 13/09/2026 "conferir no próximo lançamento" virou o resultado da conferência. ! Motivo: o piloto foi repetido com o .ps1 corrigido e o log saiu legível; deixar a frase antiga mandaria o Eric conferir o que já está conferido. --> Afeta só a legibilidade do log; os JSONL/JSON gravados pelos scripts Python estão em UTF-8 correto. → ficha 8.
- **Cinco referências do projeto ABNT sem URL/DOI** — BISWAS, JÚNIOR, MACIAK, SHI e ZHANG, J.: o endereço não existe em nenhum arquivo do repositório; completar exige localizar a fonte (Eric). — **Localizadas em 23/09/2026** (busca na web; endereços em `4-projeto-de-pesquisa-abnt/correcoes-aplicadas.md` §5.1, item 8); falta conferir a autoria de MACIAK (o artigo é assinado "InstaTunnel") e o Eric aplicar no documento. → ficha 10, item 8.
- **Cronograma (§5) do projeto ABNT sem linha para a Fase 3**: a tabela (Mês 1 a Mês 7) passa de "Mês 2 — configuração do ambiente e da camada de inferência, incluindo a comparação entre portes de modelo" a "Mês 3 — Módulo de Filtragem de Contexto e extração da Accessibility Tree" sem nenhuma linha para a biblioteca gerida pelo modelo, que a §3.2 já descreve (Eric). Sugestão de linha (21/09/2026), para o Eric colar na tabela do §5 entre o Mês 2 e o Mês 3: `| Mês 2 (continuação) | Comparação experimental dos modelos em três fases: prompts sem documentação (2-A), biblioteca de documentação recuperada (2-B) e biblioteca editada pelo próprio modelo em épocas atrás de validação em código (3), com análise decisória do modelo final. |` — Proposta completa (Mês 2 e linha nova) em `correcoes-aplicadas.md` §5.1, itens 1 e 3. → ficha 10, item 3.

### Abertas pelo plano complementar (21/09/2026)

<!-- ! Alteração de IA - Revisar: bloco novo com o que o plano complementar de 21/09/2026 abriu ou deixou para o Eric.
     ! Motivo: o plano vive fora do repositório (`~/.claude/plans/`) e o handoff em `claude-memoria/contexto/`; a lista de pendências precisa dizer sozinha o que falta e quem faz. -->
- **Fechada em 22/09/2026 (primeira passada pela IA) — Revisão humana das 63 edições** (`resultados_alvo/fase3/revisao_edicoes__qwen2.5-coder_3b.md` 10 linhas, `…__qwen2.5-coder_7b.md` 24, `…__qwen2.5_7b.md` 29): o Claude escreveu `Correta` / `Parcial` / `Errada` e um comentário por linha, conferindo contra o código do cobaia (decisão 53). Resultado: 23 / 17 / 23; no `qwen2.5:7b`, 9 / 8 / 12.
- **Versionar os logs das baterias**: `git add -f Programacao/AgenteCore/experimentos/resultados_alvo/fase3/fase3.log Programacao/AgenteCore/experimentos/resultados_alvo/fase2b.log` (decisão do Eric em 21/09; a regra `*.log` do `.gitignore` continua). — Eric. → ficha 7.
- **Fechada em 22/09/2026 — Atualizar o Claude Code**: o Eric atualizou pela própria instalação; o atalho antigo do npm (`%AppData%\npm\claude.ps1`) ficou apontando para um `claude.exe` inexistente — conferir `claude --version` num terminal novo e remover o atalho se ainda estiver no PATH (detalhe no handoff de 22/09). Conferido em 23/09: a extensão roda o binário nativo 2.1.278; o atalho do npm continua quebrado (→ ficha 6). Texto original: (2.1.245 → atual): `claude update` falhou nesta máquina sem acesso ao npm; a estatística de cache do `/usage` só existe a partir da 2.1.251.
- **Fechada em 21/09/2026 à noite, sem o Granite — Ponte de versão do Ollama** (0.34.0 na bateria → 0.34.1): `qwen2.5-coder:3b`, `qwen2.5:7b` e `qwen2.5-coder:7b` nos 36 (b/c 0/0, 0/0 e 1/1; `decisao_modelo.md` §6; relatório §11); o `granite4.2:8b` foi pulado nas duas tentativas (7,8 GB livres contra 8 GB) e o Eric decidiu não insistir (decisão 52): fica sem ponte e fora da 3-B. Texto original: 144 diagnósticos com a biblioteca original nos 36 casos de avaliação, 4 modelos, ~2,5 h, antes de qualquer teste da Fase 3-B; relançar com `powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo ponte -Saida fase3b_ponte` — o script retoma de onde parou.
- **Fechada em 23/09/2026 — Fase 3-B (testes complementares)**: o Eric escolheu o recomendado (decisão 56): (b) troca cruzada e depois (a) casos inéditos; os comandos corrigidos, com as listas separadas por vírgula, estão no README ("Fase 3-B") e na análise decisória §10 — o comando abaixo, com espaços, falhava na vinculação de parâmetros do PowerShell, e `rodar_fase3b.ps1` passou a dividir as listas. Texto original: menu com custo e recomendação em [`analise-decisoria-modelo-final.md`](3-resultados-e-analises/analise-decisoria-modelo-final.md) §10 — (b) troca cruzada primeiro (L1 e L3 do `qwen2.5:7b` lidas pelo Coder 7B e pelo 3B, 144 inferências, ~2,5 h, uma noite: `powershell -ExecutionPolicy Bypass -File rodar_fase3b.ps1 -Modo cruzada -Saida fase3b_cruzada_qwen -Doador qwen2.5:7b -Versoes 1 3 -Modelos qwen2.5-coder:7b qwen2.5-coder:3b`), depois (a) casos inéditos (autoria por agente + 6 casos conferidos pelo Eric, ~3 h de máquina); (c) A5 por último; (d) Granite inviável. — Eric escolhe.
- **Fechada em 23/09/2026 — `install.py` e README apontam para o `qwen2.5-coder:3b` como modelo padrão**: `install.py` passou a baixar `qwen2.5:7b` (a variável `COBAIA_MODELO_LLM` continua mandando); a biblioteca de produção segue na ficha 2 (curadoria). Texto original: a decisão saiu em 22/09/2026 (decisão 52: `qwen2.5:7b` com a biblioteca L1); trocar o padrão de `install.py` para `qwen2.5:7b` e apontar a biblioteca de produção para a cópia L1 curada (item abaixo). — Eric.

### Abertas pela análise decisória (22/09/2026)

<!-- ! Alteração de IA - Revisar: bloco novo com o que a análise decisória e a revisão das edições deixaram para o Eric.
     ! Motivo: a decisão do modelo saiu com dois "depois" que só o Eric fecha — revisar os vereditos que a IA deu e curar a cópia L1 — e o resumo oficial da bateria não é regravado sem combinar. -->
- **Fechada em 23/09/2026 — o Eric aceitou os vereditos como estão.** Texto original: **Revisar os 63 vereditos dados pela IA** nas três planilhas `revisao_edicoes__*.md` (coluna Avaliação e Comentário preenchidos; critério na tag do arquivo e no relatório §7). Trocar o que discordar; a apuração é automática (`decidir_modelo.py` lê as planilhas). — Eric.
- **Regeneração combinada de `resumo_fase3.json` e `relatorio_fase3.html`** com a revisão apurada: `python avaliar_fase3.py --saida fase3` (com `RESULTADOS_DIR=resultados_alvo`, na venv ou no Python do sistema) — só `revisao_humana` e `gerado_em` mudam; conferir com `git diff` antes de commitar. Até lá `decidir_modelo.py` lê as planilhas direto (campo `fonte`). — Eric autoriza; Claude roda. Ensaio feito em 23/09/2026 numa cópia: só `resumo_fase3.json` muda. → ficha 1.
- **Curadoria da cópia L1 do `qwen2.5:7b`** antes da Fase 4: revisar as 30 edições da época 1 que ficaram fora da amostra (a planilha cobre 10 das 40), remover as reprovadas numa **cópia** de `resultados_alvo/fase3/bibliotecas/qwen2.5_7b/epoca-1/` (o snapshot oficial não muda) e registrar o hash da cópia curada; as 3 já reprovadas estão em `analise-decisoria-modelo-final.md` §8. — Eric (a IA pode fazer a primeira passada, como nas 63). Em 23/09 o Eric disse que a cópia L1 "está ok"; falta dizer se fica como está ou se a IA faz a primeira passada. → ficha 2.
- **Commit do working tree de 22/09** (relatórios, análise decisória, achados 4.30–4.35, mapa, decisões 52–54, planilhas, `gerar_tabelas_relatorio_fase3.py`, `tabelas_relatorio.md`, `decidir_modelo.py`, `testar_fase3b.py`, `cache_respostas.py` e teste, `integrar_pesquisa_llms.py`, levantamento das LLMs locais, `resultados_alvo/fase3b_ponte/`; e, se ficarem, `.mcp.json` e `.cbmignore`). — Eric. **Fechada em 22/09/2026**: commit `f86e65d`.
- **codebase-memory-mcp — regra de permanência** (decisão 49): o servidor está instalado (npm, 0.11.0) e registrado em `.mcp.json` (escopo de projeto); na próxima abertura do Claude Code ele pede confirmação. Na primeira sessão com o servidor ativo: indexar o repositório (`.cbmignore` já exclui venvs, `resultados*`, `base_conhecimento`, `.superpowers`, PHPMailer, `Documentacao/`), repetir as três tarefas fixas pelas ferramentas MCP (usos de `TETO_TOKENS_CONTEXTO`; rastro `validar_proposta → aplicar_edicao`; quem lê `fechamento.json`) e comparar com `medir_tokens.py`; fica só com ≥ 20% de economia sem incidente, senão `npm uninstall -g codebase-memory-mcp`, remover `.mcp.json`/`.cbmignore` e registrar em `ferramental-do-claude-code.md` §7.2 (leitura preliminar pela CLI: tendência a sair). — Claude na próxima sessão; Eric decide. **23/09/2026**: o servidor não subiu — `claude mcp list` mostra "Pending approval" e o projeto tem `enabledMcpjsonServers: []`; depende de o Eric aprovar (`/mcp`) ou de `enableAllProjectMcpServers: true` (ferramental §7.2). → ficha 5.
- **Confirmar a instalação do `pyright-lsp`** na próxima abertura (ligado em `.claude/settings.json`); se o marketplace não instalar sozinho, `/plugin` → instalar `pyright-lsp@claude-plugins-official`. — Eric/Claude. **23/09/2026**: não instalou sozinho (não consta em `installed_plugins.json`); precisa do `/plugin install` pelo Eric. → ficha 5.
- **Três scripts da raiz sem BOM e com travessão em comentário** (`build_exe.ps1`, `install.ps1`, `run.ps1`, anteriores à regra do CLAUDE.md): `ferramentas/conferir_docs.py` os reporta como aviso; o parse no Windows PowerShell 5.1 foi conferido em 21/09/2026 (os travessões estão em comentários, não em strings). Decidir se padroniza com BOM ou mantém. — Eric. → ficha 9.
