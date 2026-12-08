<!-- ! Alteração de IA - Revisar: arquivo novo (02/12/2026): texto-fonte do banner da apresentação final do TCC (squad 24), lido por `ferramentas/gerar_banner_tcc.py`, que preenche o modelo A0 do orientador (`Modelo_Banner_TCC_A0.pptx`).
     ! Motivo: a issue do banner, no repositório da disciplina, pede o .pptx editável e o PDF em A0 até 04/12/2026; com o texto num arquivo só, cada número do banner é conferido por script contra o texto da versão 8 do TCC, e o banner pode ser refeito sem editar o PowerPoint à mão. -->

# Texto do banner do TCC

O título, o subtítulo, os autores, o orientador, as palavras-chave e as referências não ficam aqui: o gerador lê do bloco Dados e da lista de referências do documento do TCC (`Documentacao/TCC - ABNT 14724 - V1.md`), para o banner e o documento não divergirem. O gráfico da seção Resultados é desenhado dos dados da Fase 5 (`fase5/medicao.json`, pelo `coletar()` de `gerar_figuras_documentos.py`). Marcação: `**negrito**` e `*itálico*`; linha começando por `- ` é item de lista; numa linha de fluxo, os campos vão separados por ` | `.

## curso

CURSO DE CIÊNCIA DA COMPUTAÇÃO

## resumo

Testes de ponta a ponta (E2E) quebram quando a interface ou o formato dos dados da API mudam. Este trabalho desenvolveu um agente autônomo de garantia de qualidade (QA), com um modelo de linguagem local em CPU, que lê a tela e o tráfego de rede, cura em código o localizador quebrado e diagnostica a causa da falha de contrato. Em dez cenários com falhas armadas, o agente chegou ao resultado em 66,3 s, em média, contra 219,7 s de três integrantes do grupo fazendo à mão. O modelo local mostrou-se viável como apoio a quem revisa.

<!-- fonte: TCC versão 8, Resumo e seção 6.8 (66,3 s e 219,7 s; fase5/medicao.json, tempo.geral) -->

## introducao

Em oito aplicações web, 73,62% das 1.065 quebras de teste envolviam os localizadores dos elementos da interface (Hammoudi, 2016). Na integração com APIs, mudanças incompatíveis na estrutura ou no comportamento dos dados podem comprometer os sistemas que as consomem (Lercher *et al.*, 2024). Este trabalho pergunta se um modelo de linguagem local, lendo a tela e o tráfego de rede, consegue diagnosticar essas falhas sozinho, numa máquina comum, sem GPU e sem enviar dados para fora.

<!-- fonte: TCC versão 8, seções 1.1 (Hammoudi, 2016, p. 10 e 35; Lercher et al., 2024) e 1.2 (a pergunta de pesquisa) -->

## objetivos

**Objetivo geral:** desenvolver, implementar e medir um agente de QA E2E autônomo que, com um modelo de linguagem executado na máquina do usuário, faz o *self-healing* dos localizadores e o diagnóstico de causa raiz a partir da interface e da rede.

- Preparar o ambiente e as aplicações-alvo com falhas injetadas
- Escolher, entre modelos locais quantizados, o modelo do agente
- Podar a árvore de acessibilidade para caber no modelo
- Construir a interceptação, a cura e o diagnóstico ao vivo
- Medir o agente e comparar o tempo dele com o de pessoas

<!-- fonte: TCC versão 8, seções 2.1 e 2.2 (os cinco objetivos específicos, um por item) -->

## metodologia

- Pesquisa aplicada e experimental, com as regras de leitura de cada medida fixadas antes de medir
- Duas aplicações-alvo do grupo, um site PHP legado e uma API FastAPI, com falhas injetadas de 23 causas raiz em seis classes
- Fases: modelos sem e com documentação, agente na tela e medida contra pessoas
- Medidas: acerto da causa, com intervalo de confiança e teste pareado, e o MTTR, o tempo até o resultado verificado
- Tudo numa máquina corporativa comum, só com CPU

<!-- fonte: TCC versão 8, seções 5.1, 5.3 e 5.7 -->

## tecnologias

- Python
- Playwright
- Ollama
- Qwen2.5 7B

## fluxo

1 | codigo | Roda o roteiro | O Playwright abre a página e segue os passos do teste.
2 | codigo | Detecta a falha | Um passo não passa, ou a resposta da API mudou.
3 | codigo | Reduz o que viu | A poda, em código, deixa só o que mudou contra a tela normal.
4 | codigo | Busca na biblioteca | Separa os 3 verbetes de documentação mais parecidos com o caso.
5 | modelo | Diagnostica | O modelo qwen2.5:7b, só em CPU, escolhe a causa numa lista fechada.
6 | codigo | Confere e dá o selo | O código confere a resposta e dá o selo de confiança.

<!-- fonte: TCC versão 8, seção 5.5 e a figura "Como o agente trabalha" (seção 5.1) -->

## saidas

Localizador quebrado | O código acha outro seletor e testa de novo, sem o modelo.
Falha de contrato | Relatório para quem revisa, com a causa, a evidência e o selo.
Trilha e hub | Cada passo fica gravado; no hub, o analista dá o veredito.

<!-- fonte: TCC versão 8, seções 5.6 (cura de seletor, em código) e 5.8 (relatório por caso e hub de revisão) -->

## legenda-1

Figura 1 – Como o agente trabalha, do roteiro aos resultados. Fonte: Autores (2026).

## indicadores

86,1% | causa certa em 31 de 36 casos de avaliação
160 | execuções de 16 quebras, curadas em código
66,3 s | tempo médio do agente; pessoas: 219,7 s

<!-- fonte: TCC versão 8, seções 6.7.2 e 6.9.2 (31 de 36, 86,1%, com a biblioteca de produção), 6.7.1 (160 execuções de 16 quebras) e 6.8 (66,3 s e 219,7 s) -->

## legenda-2

Figura 2 – Tempo até o resultado, em segundos: seis cenários de contrato (acima) e quatro de localizador (abaixo). Fonte: Autores (2026).

## conclusao

O objetivo foi cumprido: o agente foi construído e medido, a cura de localizador ficou em código e o modelo local, só em CPU, diagnostica a causa com a evidência para quem revisa. Nos dez cenários, ele chegou ao resultado antes das pessoas. Os limites são as falhas armadas, as duas aplicações do grupo, uma máquina e três estudantes como linha de base; o próximo passo é medir com analistas de fora do grupo.

<!-- fonte: TCC versão 8, seção 7 (os objetivos, a expectativa confirmada e os trabalhos futuros) e seção 6.9.3 (limitações) -->

## referencias

- HAMMOUDI, M.
- LERCHER, A.

<!-- ! Alteração de IA - Revisar: (04/12/2026) as seções `qr` e `qr-legenda` passam a ter o endereço do QR Code de avaliação da banca e a legenda "Avaliação da Banca", os valores do banner entregue em 04/12/2026; a imagem do QR Code é a enviada pelo orientador, `QRCode_Avaliacao_Squad-24.png`, nesta pasta.
     ! Motivo: o orientador pediu esse QR Code na issue #102 (03/12/2026), e a troca foi feita à mão no .pptx entregue (decisão 209); com o endereço do repositório aqui, `ferramentas/gerar_banner_tcc.py` voltaria a pôr a legenda antiga, e a leitura de volta, que compara o QR Code com a seção `qr`, reprovaria o banner. -->
## qr

https://asyncsoftware.com.br/a/hFHAFEdE3zjE4EklvN3LlQ

## qr-legenda

Avaliação da Banca
