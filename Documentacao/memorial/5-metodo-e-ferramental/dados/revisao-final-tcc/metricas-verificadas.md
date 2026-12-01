<!-- ! Alteração de IA - Revisar: arquivo de trabalho (30/11/2026) com as métricas e os instrumentos da revisão final do documento do TCC, cada um com a fórmula e a fonte conferidas na web.
     ! Motivo: o Eric pediu métricas específicas e validadas; as constantes das fórmulas de legibilidade em português variam entre as adaptações, e escrever de memória daria número errado. Copiado para o Memorial em 01/12/2026. -->

# Métricas e instrumentos da revisão final: fórmulas e fontes conferidas

Data da conferência: 30/11/2026. Todas as fontes abaixo foram abertas nesta data (por isso "Acesso em: 30 nov. 2026").
Convenção: `[não confirmado]` marca o que não deu para ler na origem; a linha "Conferido na origem" diz o que foi lido de fato.

Resumo das diferenças que mudam o uso (ler antes):

1. O Flesch "adaptado" de Martins et al. (1996) NÃO tem constantes novas. O artigo usa a fórmula inglesa (206,835; 84,6; 1,015) e soma 42 pontos ao resultado dos textos em português. O "248,835" que aparece no NILC-Metrix é 206,835 + 42, ou seja, a mesma coisa escrita de outra forma.
2. As quatro faixas de Martins et al. são: muito fácil, fácil, **pouco difícil** (no texto em inglês, "fairly difficult") e muito difícil. A palavra "difícil" sozinha não é a do artigo.
3. O Flesch de Moreno et al. (2022) é outra coisa: constantes recalibradas por regressão (227; 1,04; 72). Os dois não dão o mesmo número para o mesmo texto; escolher um e dizer qual.
4. Moreno et al. definem "palavra complexa" de dois modos (Gunning original: 3 ou mais sílabas; ALT: fora das 5 mil formas mais frequentes de uma lista da Linguateca).
5. Nenhum guia de linguagem simples ou da ISO 24495-1 dá número oficial de palavras por frase que eu tenha conseguido ler na origem (item 7).
6. O estudo de confiabilidade de Finley (2011/2012) NÃO cobre a rubrica de Comunicação Escrita (cobre Pensamento Crítico, Aprendizagem Integrativa e Engajamento Cívico).

---

## 1. Índice de Flesch adaptado ao português do Brasil (Martins et al., 1996)

**O que mede:** facilidade de leitura a partir do comprimento médio de palavra (em sílabas) e de frase (em palavras). Escala de 0 a 100, maior = mais fácil.

**Fórmula, como está no relatório (seção II, Methodology and Results):**

`Reading Score = 206.835 - 84.6*syl.per.wd - 1.015*wds.per.sent`

em que `syl.per.wd` é a média de sílabas por palavra e `wds.per.sent` a média de palavras por frase.

**Ajuste para o português (mesma seção):** os textos em português pontuaram em média 42 pontos abaixo dos mesmos textos em inglês (comparação com livros de Física Introdutória e suas traduções). Para comparar as faixas, os autores somaram 42 pontos a todos os escores dos textos em português. Logo, a fórmula efetivamente aplicada é:

`Flesch_PT = 248,835 - 1,015 x (palavras/frases) - 84,6 x (sílabas/palavras)`   (248,835 = 206,835 + 42)

O NILC-Metrix (Leal et al.) imprime exatamente essa forma: "248.835 - [1.015 x (average words per sentence)] - [84.6 x (average syllables per word)]". É a confirmação independente de que o 248,835 vem do deslocamento de 42 pontos.

Observação do próprio relatório: em experimento subsidiário (mais de 40 relatórios científicos), palavras em inglês têm em média 1,8 sílaba e em português 2,2, e isso "leva a um deslocamento de cerca de 35 pontos". Ou seja, o 42 foi medido nos livros de Física e o autor admite que o valor poderia ser outro (cerca de 35) sem mudar as conclusões.

**Faixas de interpretação (Fig. 1 e Resumo, escores já com os +42):**

| Escore | Nível (nome no Resumo, em português) | Escolaridade correspondente |
|---|---|---|
| 75 a 100 | muito fácil | os quatro primeiros anos escolares (1ª a 4ª série) |
| 50 a 75 | fácil | da quinta à oitava série |
| 25 a 50 | pouco difícil (inglês: "fairly difficult") | colegial (ensino médio, 3 anos) e nível superior (textos introdutórios) |
| abaixo de 25 | muito difícil | textos acadêmicos |

Limites a declarar na revisão: a base foram 120 trechos de cerca de 150 palavras de livros didáticos (10 por série, da 1ª série ao nível universitário introdutório), sem equações, tabelas ou figuras. Os autores avisam que os escores de textos científicos podem ficar rebaixados por causa de palavras técnicas longas (exemplos citados: aminoácidos, macromoléculas). Isso vale para o TCC (termos técnicos de computação). Os autores também dizem que a fórmula mede legibilidade, não compreensão.

**Fonte (ABNT NBR 6023):**
MARTINS, Teresa B. F.; GHIRALDELO, Claudete M.; NUNES, Maria das Graças V.; OLIVEIRA JR., Osvaldo N. **Readability formulas applied to textbooks in Brazilian Portuguese**. São Carlos: ICMSC-USP, jun. 1996. 15 p. (Notas do ICMSC, Série Computação, n. 28). Disponível em: https://repositorio.usp.br/item/000906089 (PDF: https://repositorio.usp.br/directbitstream/73fba911-601e-4040-bda6-f17c07aad52b/906089.pdf). Acesso em: 30 nov. 2026.

**Endereço onde confirmei:** o PDF acima (digitalização de imagem, 15 páginas). Páginas do PDF lidas: capa (p. 2), Resumo (p. 4), Introdução (p. 5), Metodologia e Resultados (pp. 6 e 7).

**Conferido na origem:** sim. Li as páginas do relatório original (digitalizadas, vistas como imagem). Fórmula, deslocamento de 42 pontos, os 35 pontos do experimento subsidiário e as quatro faixas foram lidos no texto do próprio relatório. O 248,835 foi cruzado com o NILC-Metrix (item 3).

---

## 2. Adaptações de outros índices ao português em Moreno et al. (2022), software ALT

**O que é:** o artigo propõe coeficientes para o português para seis índices e implementa tudo no software ALT (JavaScript). O método: 100 textos em português, cada um com a versão em inglês; calculou-se o índice com a fórmula original sobre a versão em inglês (ferramenta RTT) e, por regressão linear múltipla, ajustaram-se os coeficientes dos textos em português (via ALT) a esses valores. Ou seja, calibra o português contra o inglês traduzido, não contra leitores. O ajuste de cada fórmula foi medido (R2 e percentual de textos dentro de uma margem).

**Fórmulas finais para o português** (as arredondadas são as equações (10) a (14) do artigo; entre parênteses, os coeficientes da regressão sem arredondar, das Tabelas 1 a 5):

| Índice | Fórmula para o português | Sem arredondar (regressão) | R2 |
|---|---|---|---|
| Flesch (facilidade de leitura) | 227 - 1,04 x (palavras/sentenças) - 72 x (sílabas/palavras) | 226,614882; -1,036134; -72,451284 | 0,8907 |
| Flesch-Kincaid (nível de instrução) | -18 + 0,36 x (palavras/sentenças) + 10,4 x (sílabas/palavras) | -18,11589; 0,36001; 10,35177 | 0,9227 |
| Gunning Fog | 0,49 x (palavras/sentenças) + 19 x (palavras complexas/palavras) | intercepto 1,00156 (tratado como 0); 0,49261; 18,66057 | 0,7733 |
| ARI | -20 + 0,44 x (palavras/sentenças) + 4,6 x (caracteres/palavras) | -20,26065; 0,43664; 4,57058 | 0,9370 |
| Coleman-Liau | -14 + 5,4 x (caracteres/palavras) - 21 x (sentenças/palavras) | -13,66302; 5,39801; -20,57984 | 0,8922 |
| Gulpease | sem mudança: 89 + 300 x (sentenças/palavras) - 10 x (letras/palavras) | (coeficientes originais mantidos) | n/a |

Observação de consistência do artigo: na Tabela 5 (Coleman-Liau) o terceiro coeficiente aparece rotulado "sílabas/palavras", mas a equação (14) usa sentenças/palavras. Tratei a equação (14) como a fórmula do artigo e o rótulo da tabela como erro de rotulagem; `[não confirmado]` qual das duas é a intenção dos autores.

Fórmulas originais (inglês) como o artigo as apresenta, para conferência: Flesch 206,835 - 1,015 x (palavras/sentenças) - 84,6 x (sílabas/palavras) (eq. 1); Gunning 0,4 x (palavras/sentenças) + 40 x (palavras complexas/palavras) (eq. 2); ARI -21,43 + 0,50 x (palavras/sentenças) + 4,71 x (caracteres/palavras) (eq. 3); Flesch-Kincaid -15,59 + 0,39 x (palavras/sentenças) + 11,8 x (sílabas/palavras) (eq. 4); Gulpease 89 + 300 x (sentenças/palavras) - 10 x (letras/palavras) (eq. 7). A equação (6) de Coleman-Liau original aparece no artigo como "-15,8 - 2,96 x sentenças + 5,88 x letras" (extração de texto do PDF); não conferi contra Coleman e Liau (1975) a escala por 100 palavras, então não usar essa linha sem conferir.

**Como o artigo define "palavra complexa":**
- Gunning original: palavras com três ou mais sílabas; nomes próprios, jargões familiares e palavras compostas não entram.
- Adaptação do ALT (seção 4.2): em vez de contar sílabas, compara o vocábulo com a lista de frequência da Linguateca ("Todos os corpos brasileiros", coluna "Lista de frequência total das formas no corpo"), e só os 5 mil primeiros itens formam o banco. "Palavra complexa" = toda palavra além dessas 5 mil formas. Os autores dizem que fizeram isso para que o índice não repita o critério de sílabas do Flesch-Kincaid. O próprio artigo reconhece o ajuste fraco desse índice (R2 = 0,77; 73% dos textos dentro de 3 pontos; incerteza alta no coeficiente das palavras complexas) e sugere que a lista pode precisar de atualização.

**Resultado agregado do ALT (seção 5):** média aritmética de quatro índices na escala de nível de instrução, `(FK + GF + ARI + CL) / 4`, em geral entre 5 e 20. Faixas do ALT: abaixo de 13 = alta legibilidade; de 13 até abaixo de 17 = média; 17 ou mais = baixa. O Flesch e o Gulpease (escala de 0 a 100) são mostrados à parte, fora da média.

**Fonte (ABNT NBR 6023):**
MORENO, Gleice Carvalho de Lima; SOUZA, Marco P. M. de; HEIN, Nelson; HEIN, Adriana Kroenke. **ALT: um software para análise de legibilidade de textos em Língua Portuguesa**. arXiv:2203.12135v3 [cs.CL], 27 ago. 2022. Disponível em: https://arxiv.org/abs/2203.12135 (PDF: https://arxiv.org/pdf/2203.12135). Acesso em: 30 nov. 2026.
(Há uma versão em inglês, arXiv:2210.00553, "ALT: A software for readability analysis of Portuguese-language texts"; não foi aberta.)

**Conferido na origem:** sim. Li o PDF completo do arXiv v3 (texto extraído): seções 2 (fórmulas originais), 4 (Tabelas 1 a 5, equações 10 a 14) e 5 (agregação e faixas).

---

## 3. Coh-Metrix-Port e NILC-Metrix

**Fontes de definição.** O artigo (Leal et al.) descreve as categorias em texto corrido e dá poucas fórmulas. A definição operacional de cada métrica está no código aberto (docstrings em português, campos "Descrição", "Forma de cálculo", "Interpretação"). Usei as duas camadas e marco de onde vem cada uma.

| Métrica (nome no NILC-Metrix) | Definição | Origem da definição |
|---|---|---|
| Palavras por sentença (`words_per_sentence`) | total de palavras dividido pelo número de sentenças; maior = mais complexo | docstring de `basic_counts.py` |
| Sentenças por parágrafo (`sentences_per_paragraph`) | média de sentenças por parágrafo (número de sentenças dividido pelo de parágrafos); "não está clara a relação com a complexidade" | docstring de `basic_counts.py` |
| Proporção de conectivos (`conn_ratio`) | ocorrências de conectivos do texto, identificados por uma lista, divididas pelo total de palavras; há versões por tipo (aditivo, temporal, causal, lógico, cada um positivo e negativo: `add_pos_conn_ratio`, etc.). Os autores dizem que não está clara a relação com a complexidade | docstring de `connectives.py` e seção 3.7 do artigo |
| Sobreposição de palavras de conteúdo entre sentenças adjacentes (`adj_cw_ovl`) | em cada par de sentenças em sequência (1-2, 2-3, ...), contam-se as palavras de conteúdo em comum; cada coincidência soma 1; divide-se pelo número de pares adjacentes. Palavras de conteúdo = substantivos, verbos, adjetivos e advérbios. Maior = mais repetição de referentes = texto menos complexo (exceto texto de uma só sentença). Há também `adj_stem_ovl` (radicais) e `adj_arg_ovl` (referentes: substantivos e pronomes) | docstring de `coref.py` e seção 3.3 do artigo |
| Relação tipo/token (`ttr`) | docstring: types (palavras sem repetição) divididos por tokens (com repetição), sem lematização. ATENÇÃO: o código retorna `rp.mattr(tokens)`, ou seja, a versão de média móvel (MATTR), não a razão simples; o artigo diz que a TTR simples depende do tamanho do texto | docstring e código de `tokens.py`; seção 3.6 do artigo |
| Índice de Brunet (`brunet`) | W = N^(V^-0,165), em que N = tokens e V = types; "menos sensível ao tamanho do texto"; valores típicos entre 10 e 20, e quanto menor, mais rico o vocabulário (citando Thomas et al., 2005) | docstring e código de `tokens.py`; artigo (seção 3.9: "constante -0.165") |
| Estatística de Honoré (`honore`) | R = 100 x log N / (1 - V1/V), N = tokens, V1 = palavras que aparecem uma só vez (hapax), V = types; maior = léxico mais rico (associado a maior complexidade). No código: log na base 10, palavras em minúsculas, e se o divisor for 0 usa 0,1 | docstring e código de `tokens.py` (HONORÉ, 1979; THOMAS et al., 2005) |
| Densidade de conteúdo (`content_density`) | em cada sentença, palavras de conteúdo divididas pelas palavras funcionais; depois soma-se a proporção de todas as sentenças e divide-se pelo número de sentenças. Conteúdo = classes abertas (substantivos, adjetivos, verbos, advérbios); funcionais = classes fechadas (numerais, artigos, pronomes, interjeições, preposições, conjunções). Marcação por etiquetador nlpnet | docstring de `guten.py`; artigo (seção 4.2.5) descreve como "proporção de palavras de conteúdo em relação às funcionais" |

Valores de referência do artigo (corpora infantis, não acadêmicos, só como ordem de grandeza): TTR 0,74 a 0,75; densidade de conteúdo 1,48 a 1,74. Classes de comprimento de sentença do artigo (seção 3.2, para facilidade de leitura): até 11 palavras = curta; 11 a 12 = média; 12 a 15 = longa; acima de 15 = muito longa. Os limites são impressos assim no artigo e são calibrados para textos de crianças; não servem de meta para um TCC.

Outras definições do mesmo artigo, úteis se o script as repetir: Flesch para português = 248,835 - 1,015 x (palavras/sentença) - 84,6 x (sílabas/palavra) (ver item 1); Dale-Chall adaptado = 0,1579 x (% de palavras não familiares) + 0,0496 x (palavras por sentença) + 3,6365, com "não familiares" = fora do Dicionário de Palavras Simples (Biderman, 1998); Gunning Fog = 0,4 x (comprimento médio da frase + % de palavras difíceis), difícil = mais de duas sílabas.

**Lista pública de conectivos:** `[não confirmado]` como arquivo público autônomo. O que verifiquei: (a) as listas de conectivos do NILC-Metrix não estão no repositório; o código as lê de uma tabela de um banco PostgreSQL (`rp.db_helper().get_all_connectives()` em `text_metrics/metrics/connectives.py`; as credenciais padrão em `database.py` apontam para um servidor `pgs_cohmetrix`); (b) o artigo diz que a implementação se baseia em Pardo e Nunes (2006), sobre o analisador de discurso DiZer; (c) as docstrings dão exemplos soltos por categoria (por exemplo "bem como", "além disso" como aditivos positivos; "mas", "porém", "todavia" como aditivos negativos; "mesmo embora", "contudo", "no entanto", "apesar de", "a menos que" como causais negativos), o que mostra que a lista inclui locuções de várias palavras; (d) o artigo cita a documentação das métricas em `fw.nilc.icmc.usp.br:23380/metrixdoc`, que não consegui abrir (erro de SSL); (e) a lista fechada de conjunções fundamentais `conjuncoes_fund.py` (393 bytes) existe no repositório, mas é para outro uso (facilidade de leitura). Pardo e Nunes (2006) não foi aberto. Caminho prático: montar a lista própria do script a partir dessas categorias e dizer que é lista própria.

**Fontes (ABNT NBR 6023):**
LEAL, Sidney Evaldo; DURAN, Magali Sanches; SCARTON, Carolina Evaristo; HARTMANN, Nathan Siegle; ALUÍSIO, Sandra Maria. NILC-Metrix: assessing the complexity of written and spoken language in Brazilian Portuguese. **Language Resources and Evaluation**, v. 58, n. 1, p. 73-110, 2024. DOI: 10.1007/s10579-023-09693-w. Pré-publicação: arXiv:2201.03445, 17 dez. 2021. Disponível em: https://arxiv.org/abs/2201.03445. Acesso em: 30 nov. 2026.
(Volume, páginas e ano vêm de resultado de busca e do endereço do DOI; o texto lido foi o do arXiv v1.)

LEAL, Sidney Evaldo et al. **nilcmetrix** (código-fonte, licença AGPL-3.0). Disponível em: https://github.com/sidleal/nilcmetrix. Acesso em: 30 nov. 2026. (Arquivos lidos: `text_metrics/metrics/tokens.py`, `connectives.py`, `coref.py`, `basic_counts.py`, `guten.py`, `database.py`.)

SCARTON, Carolina; ALUÍSIO, Sandra. Análise da inteligibilidade de textos via ferramentas de Processamento de Língua Natural: adaptando as métricas do Coh-Metrix para o português. **Linguamática**, v. 2, n. 1, p. 45-61, 2010. `[não confirmado]` o intervalo de páginas (uma fonte indica 45-62; a referência não foi aberta). O que li do Coh-Metrix-Port foi o artigo de Aluísio, Specia, Gasperin e Scarton (2010), "Readability assessment for text simplification" (BEA5, Rochester, Univ. of Rochester, disponível em https://www.cs.rochester.edu/~tetreaul/bea5/Aluisio-BEA5.pdf), que lista as 48 a 59 métricas do Coh-Metrix-Port (palavras por sentença, sentenças por parágrafo, TTR, conectivos, incidência de palavras de conteúdo, índice de Flesch para português) mas sem fórmulas, e o artigo do NILC-Metrix, que diz que o Coh-Metrix-Port tinha 48 métricas iniciais e que o NILC-Metrix as incorporou.

**Conferido na origem:** artigo NILC-Metrix (arXiv v1) lido; código-fonte do GitHub lido (docstrings e funções); Scarton e Aluísio (2010) NÃO lido (só a referência, por busca); Pardo e Nunes (2006) NÃO lido; documentação `metrixdoc` não acessível.

---

## 4. Rubrica VALUE de Comunicação Escrita (AAC&U)

**O que mede:** a rubrica avalia "como a escrita responde às necessidades do(s) público(s) do trabalho" (pergunta central, nas palavras do texto de apresentação). Definição: comunicação escrita é o desenvolvimento e a expressão de ideias por escrito. Foi feita para uso institucional, "não para dar nota". Quem avalia precisa saber qual era a tarefa ou o propósito da escrita.

**Cinco dimensões (nomes exatos):**
1. Context of and Purpose for Writing (contexto e propósito da escrita: público, propósito, circunstâncias da tarefa)
2. Content Development (desenvolvimento do conteúdo)
3. Genre and Disciplinary Conventions (convenções de gênero e da disciplina)
4. Sources and Evidence (fontes e evidências)
5. Control of Syntax and Mechanics (controle de sintaxe e mecânica)

**Níveis:** quatro: Capstone (4), Milestones (3 e 2, dois níveis intermediários) e Benchmark (1). A rubrica recomenda atribuir zero ao trabalho que não atinge o nível Benchmark. (Se a revisão usar notas de 0 a 4, o zero é previsto pela própria rubrica.)

**Evidência de confiabilidade publicada:**
- Finley (2011/2012), "How Reliable Are the VALUE Rubrics?": estudo com 44 docentes (distribuídos entre humanidades, ciências naturais, sociais e profissionais/aplicadas), três trabalhos por rubrica, estatística kappa para vários avaliadores. Rubricas testadas: Pensamento Crítico, Aprendizagem Integrativa e Engajamento Cívico. **A de Comunicação Escrita não foi testada nesse estudo.** Resultados (média das três): concordância exata 32%, kappa 0,18; juntando categorias vizinhas até 4 categorias, 57% e 0,42; até 3 categorias, 80% e 0,69. O texto diz que o padrão para kappa "alto" ou "aceitável" é 0,70. Pensamento Crítico, a melhor: kappa 0,29 (exata), 0,52 (4 categ.), 0,83 (3 categ.). O autor lista como limites: calibração só por uma rodada de prática e conversa por telefone.
- AAC&U, relatório On Solid Ground (2017): segundo resumo de busca, faixas de confiabilidade entre avaliadores de 0,60 a 0,84 nas dimensões de Comunicação Escrita (0,50 a 0,62 em Raciocínio Quantitativo e 0,64 a 0,70 em Pensamento Crítico). `[não confirmado]` no original: a cópia do relatório em unco.edu devolveu HTML, não o PDF; só vi o resumo da busca.
- Szafran (2017), Practical Assessment, Research & Evaluation: crítica de que a confiabilidade das rubricas da AAC&U foi relatada de forma incorreta e, corrigida, é inadequada. `[não confirmado]` no original: a página da UMass bloqueou o acesso (Anubis); só vi o resumo da busca.
Implicação: para dizer que a rubrica é "validada" na revisão, a frase segura é que a rubrica é de uso amplo e com validade de conteúdo por especialistas (Finley), e que a confiabilidade entre avaliadores é moderada e depende de calibração; não afirmar um número para Comunicação Escrita.

**Fontes (ABNT NBR 6023):**
ASSOCIATION OF AMERICAN COLLEGES AND UNIVERSITIES. **Written Communication VALUE Rubric**. Washington, DC: AAC&U, [2009]. Disponível em: https://www.aacu.org/initiatives/value-initiative/value-rubrics/value-rubrics-written-communication (página oficial; o texto completo da rubrica é baixado por https://aacu.my.site.com/s/product-details?id=a1BUt000000BsDJMA0). Texto lido em cópia institucional: https://assessment.ucdavis.edu/sites/g/files/dgvnsk5396/files/files/page/VALUE_Rubric-Written_Communication.pdf. Acesso em: 30 nov. 2026. (O ano [2009] vem da edição original da rubrica, que não consegui conferir na cópia lida; `[não confirmado]`. A página oficial hoje mostra "© 2026".)
FINLEY, Ashley P. How reliable are the VALUE rubrics? **Peer Review**, Washington, DC: AAC&U, v. 13, n. 4 / v. 14, n. 1, p. 30-32, fall 2011/winter 2012. Disponível em: https://dgmg81phhvh63.cloudfront.net/content/user-photos/Publications/Archives/Peer-Review/PR_FA11WI12_Vol13No4_Vol14No1.pdf. Acesso em: 30 nov. 2026.

**Conferido na origem:** rubrica lida na íntegra (cópia da UC Davis, PDF com texto) e a página oficial da AAC&U (só a descrição, sem o texto da rubrica); Finley lido na origem (PDF da AAC&U); On Solid Ground e Szafran só por resumo de busca.

---

## 5. ACM SIGSOFT Empirical Standards

**Fonte geral (ABNT NBR 6023):**
RALPH, Paul et al. **Empirical standards for software engineering research**. arXiv:2010.03525 [cs.SE], 7 out. 2020 (v2: 4 mar. 2021). Disponível em: https://arxiv.org/abs/2010.03525. Acesso em: 30 nov. 2026.
ACM SIGSOFT. **Empirical Standards** (repositório vivo, com os padrões em Markdown). Disponível em: https://github.com/acmsigsoft/EmpiricalStandards (site: https://www2.sigsoft.org/EmpiricalStandards/docs/standards). Acesso em: 30 nov. 2026.

Endereços dos padrões (arquivos lidos):
- General Standard: https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/GeneralStandard.md
- Engineering Research: https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/EngineeringResearch.md
- Experiments (with Human Participants): https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/Experiments.md
- Benchmarking: https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/standards/Benchmarking.md

**General Standard, atributos essenciais (paráfrase, uma linha cada):**
- Introdução: declara propósito, problema ou pergunta de pesquisa; explica por que é importante; define jargão, siglas e conceitos-chave.
- Método: nomeia a metodologia; ela é adequada ao propósito (não precisa ser a ótima); descreve em detalhe o que, onde, quando e como os dados foram coletados; descreve em detalhe como foram analisados.
- Resultados: apresenta resultados; respondem diretamente às perguntas de pesquisa; enumera e valida as premissas dos testes estatísticos usados.
- Discussão: discute as implicações; revela todas as limitações importantes; tem conclusões claras ligadas à pergunta e apoiadas em evidência ou argumento explícito.
- Outros: contribui ao corpo de conhecimento; a linguagem não induz ao erro e problemas gramaticais não atrapalham a compreensão; reconhece e mitiga riscos e danos da pesquisa; visualizações não enganam; cumpre os padrões empíricos aplicáveis.
Desejáveis que interessam à revisão do TCC: apresentação "concisa, precisa, bem organizada e fácil de ler"; visualizações que avançam o argumento; esclarece quem fez o quê (papéis dos autores); autorreflexão sobre o trabalho; uso de vários avaliadores quando há julgamento subjetivo (com o suplemento de concordância entre avaliadores). Extraordinários: duas ou mais estratégias sobre a mesma pergunta; múltiplas perspectivas epistemológicas; inovar na metodologia.

**Engineering Research (propõe e avalia artefatos tecnológicos; aplica-se a algoritmos, modelos, métodos, sistemas, ferramentas), essenciais:**
- Descreve o artefato proposto com detalhe suficiente.
- Justifica a necessidade, a utilidade ou a relevância do artefato.
- Avalia o artefato conceitualmente, com pontos fortes, fracos e limitações.
- Avalia o artefato empiricamente por um método declarado (pesquisa-ação, estudo de caso, experimento controlado com humanos, simulação quantitativa, benchmarking ou outro com justificativa) e diz qual usou.
- Discute as alternativas do estado da arte, ou explica por que não existem, ou argumenta que comparar é impraticável.
- Compara empiricamente com alternativas ou benchmarks do estado da arte, ou justifica por que a comparação é impraticável.
- Premissas explícitas, plausíveis e sem contradição; notação consistente.

**Experiments (with Human Participants) (experimento controlado ou quase-experimento com participantes humanos), essenciais:**
- Hipóteses formais (bilaterais, ou justifica unilateral).
- Descreve e justifica a medida das variáveis dependentes (unidade, instrumento) e como as independentes são manipuladas ou medidas.
- Descreve as variáveis estranhas e como são controladas.
- Justifica o tamanho da amostra (por exemplo, análise de poder).
- Descreve o desenho e o protocolo (tratamentos, materiais, tarefas, alocação, período, logística).
- Usa atribuição aleatória e explica a logística, ou justifica por que não e como mitiga o viés de grupos desiguais.
- Descreve e justifica os objetos experimentais; reconhece confundimento objeto-tratamento.
- Informa incentivos oferecidos aos participantes (ou que não houve).
- Descreve os participantes (idade, formação, experiência relevante).
- Estatística descritiva e inferencial apropriada, com testes justificados; tamanhos de efeito com intervalos de confiança.
- Discute validade de construto, de conclusão, interna e externa, e interpretações alternativas.

**Benchmarking (sistema de software sob carga ou perfil de uso definido, com procedimento automatizado e repetível), essenciais:**
- Justifica o benchmark público ou padrão escolhido, OU define um novo (qualidade medida, métrica, método de medição, carga ou amostra de tarefas) e justifica o desenho.
- Descreve o ambiente experimental em detalhe que permita replicação.
- Especifica a carga ou o perfil de uso em detalhe que permita replicação.
- Permite que configurações diferentes do sistema compitam sem limitações artificiais.
- Avalia estabilidade ou confiabilidade com repetições e duração suficientes.
- Discute a validade de construto: o benchmark mede o que deveria medir?

**Conferido na origem:** sim. Li os quatro arquivos Markdown dos padrões no repositório oficial e o resumo do artigo de Ralph et al. no arXiv; o texto do artigo completo não foi lido. O atributo de "uso de vários avaliadores" remete ao suplemento https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/supplements/InterRaterReliabilityAndAgreement.md (lido em parte: cita Cohen, Fleiss e Krippendorff como medidas de concordância; não fixa limiar).

---

## 6. Painel de modelos como avaliadores

Todas as quatro fontes foram abertas em PDF ou resumo do arXiv.

**Verga et al. (2024), "Replacing Judges with Juries" (PoLL).**
- Achado: um painel de avaliadores de modelos menores e de famílias diferentes concorda mais com humanos (kappa de Cohen) do que um único juiz grande (GPT-4), tem menos viés intramodelo e custa mais de sete vezes menos; testado em três cenários e seis conjuntos de dados. Não há um "melhor juiz" único em todos os cenários, o painel é consistente.
- Para desenhar o painel: usar modelos de famílias distintas (não variações do mesmo fornecedor), cada um dá sua nota de forma independente e as notas são agrupadas por uma função de votação (o artigo testa máximo e média). Ao avaliar pares, testar as duas ordens.
- Fonte: VERGA, Pat et al. **Replacing judges with juries**: evaluating LLM generations with a panel of diverse models. arXiv:2404.18796v2 [cs.CL], 1 maio 2024. Disponível em: https://arxiv.org/abs/2404.18796. Acesso em: 30 nov. 2026.

**Zheng et al. (2023), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena".**
- Achado: juízes fortes (GPT-4) concordam com preferências humanas em mais de 80% dos casos, o mesmo nível de concordância entre humanos. Vieses descritos: de posição (favorece a primeira ou a segunda resposta), de verbosidade (favorece respostas longas) e de autovalorização (favorece respostas do próprio modelo); capacidade limitada para corrigir matemática e raciocínio.
- Para desenhar o painel: trocar a ordem das respostas e só declarar vitória se valer nas duas ordens (ou sortear a posição); usar exemplos de avaliação no prompt; pedir raciocínio em cadeia; dar uma resposta de referência quando houver. O artigo avalia comparação em par e nota individual.
- Fonte: ZHENG, Lianmin et al. Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In: NEURIPS DATASETS AND BENCHMARKS TRACK, 2023. arXiv:2306.05685v4, 24 dez. 2023. Disponível em: https://arxiv.org/abs/2306.05685. Acesso em: 30 nov. 2026.

**Liu et al. (2023), G-Eval.**
- Achado: framework que dá ao modelo a descrição da tarefa e os critérios, pede que ele gere passos de avaliação em cadeia de raciocínio e preencha um formulário de nota; a nota final pode ser a soma ponderada pelas probabilidades dos tokens de cada nota. Com GPT-4 chegou a correlação de Spearman de 0,514 com humanos na sumarização (SummEval). Dois problemas que o artigo aponta para notas diretas: um dígito domina a distribuição (por exemplo 3 em escala de 1 a 5), o que dá pouca variância, e os modelos devolvem só inteiros, o que cria empates. O artigo também aponta que o avaliador pode preferir texto gerado por LLM a texto humano.
- Para desenhar o painel: critérios explícitos e passos de avaliação fixados; notas com mais de uma amostra ou por probabilidade (não uma nota inteira única); atenção a empates e à pouca variância.
- Fonte: LIU, Yang et al. G-Eval: NLG evaluation using GPT-4 with better human alignment. arXiv:2303.16634v3 [cs.CL], 23 maio 2023. Disponível em: https://arxiv.org/abs/2303.16634. Acesso em: 30 nov. 2026.

**Panickssery, Bowman e Feng (2024), "LLM Evaluators Recognize and Favor Their Own Generations".**
- Achado: GPT-4 e Llama 2 reconhecem o próprio texto com acerto acima do acaso; ao ajustar os modelos para reconhecer melhor o próprio texto, a autopreferência cresce junto, e experimentos controlados sugerem relação causal.
- Para desenhar o painel: não deixar o modelo que escreveu (ou ajudou a escrever) o texto ser juiz único dele; incluir modelos de famílias diferentes da do autor do texto. Isto pesa neste caso porque o TCC teve apoio de IA.
- Fonte: PANICKSSERY, Arjun; BOWMAN, Samuel R.; FENG, Shi. **LLM evaluators recognize and favor their own generations**. arXiv:2404.13076 [cs.CL], 15 abr. 2024. Disponível em: https://arxiv.org/abs/2404.13076. Acesso em: 30 nov. 2026. (Publicação em anais: `[não confirmado]`.)

**Leniência (notas sistematicamente altas):** `[não confirmado]` como achado de fonte primária que eu tenha lido. O que li e serve de apoio indireto: (a) G-Eval, a dominância de um dígito na escala e a baixa variância (acima); (b) Li et al. (2025), "Evaluating Scoring Bias in LLM-as-a-Judge" (arXiv:2506.22316, aceito no DASFAA 2026): juízes de nota absoluta variam a nota conforme a ordem dos critérios da rubrica, os identificadores dos níveis e a nota da resposta de referência, mesmo nos melhores modelos; (c) Sato et al. (2026), "Exploring the Effects of Alignment on Numerical Bias in LLMs" (arXiv:2601.16444): notas concentradas em alguns valores, agravado pelo alinhamento (ajuste por instrução e preferência); o ajuste da faixa de notas reduziu o viés. Um resultado sobre leniência direcional apareceu só como resumo de busca (listagem do NeurIPS 2026) e não foi aberto. Recomendação operacional derivada dessas fontes: embaralhar a ordem dos critérios, ancorar cada nível da rubrica com descritor, medir a distribuição das notas de cada modelo (se todos dão 3 ou 4, o painel não discrimina) e comparar as notas do painel com a revisão humana de uma amostra.

**Conferido na origem:** Verga (PDF completo), Zheng (PDF completo; seções de vieses e mitigação), Liu (PDF; seção de pontuação e Tabela 1), Panickssery (só o resumo do arXiv), Li et al. e Sato et al. (só os resumos do arXiv).

---

## 7. Concisão e tamanho de frase e de parágrafo

**ISO 24495-1:2023 (Plain language, Part 1: Governing principles and guidelines) e ABNT NBR ISO 24495-1:2024 (Linguagem simples, Parte 1: Princípios e diretrizes norteadores).**
- Estrutura lida: quatro princípios (o leitor recebe o que precisa: relevante; encontra com facilidade: "findable"; entende com facilidade: "understandable"; usa a informação com facilidade: "usable"). As diretrizes do terceiro princípio incluem, nos títulos do sumário, "Choose familiar words", cláusulas para frases e a 5.3.5 "Write clear and concise paragraphs" (títulos intermediários ilegíveis na extração; `[não confirmado]` o título exato das 5.3.3 e 5.3.4).
- A introdução da norma diz que ela foca em quão bem o leitor consegue usar o documento, "em vez de medidas mecânicas, como fórmulas de legibilidade".
- Número de palavras por frase ou de frases por parágrafo: **não há número na parte da norma que li.** `[não confirmado]` no texto final publicado: o que li foi o rascunho final (ISO/FDIS 24495-1, 11 páginas de prévia, só introdução, sumário e parte das cláusulas 5.1 e 5.2), não a norma publicada nem a edição brasileira, que são pagas (consta que a ABNT tornou o acesso gratuito; não verificado). Uma fonte secundária informa que a norma deixa a cada país a adaptação com práticas locais, como o tamanho de frase.
- Fonte: ISO 24495-1:2023. **Plain language**: Part 1: Governing principles and guidelines. Genebra: ISO, 2023. Disponível em: https://www.iso.org/standard/78907.html (a página bloqueou meu acesso; lida a prévia do FDIS em https://cdn.standards.iteh.ai/samples/78907/43608e20875f4928a5b6aa27fa1630ce/ISO-FDIS-24495-1.pdf). ABNT NBR ISO 24495-1:2024. **Linguagem simples**: Parte 1: Princípios e diretrizes norteadores. Rio de Janeiro: ABNT, 2024. Acesso em: 30 nov. 2026.

**Guias brasileiros que dão número (lidos na origem):**
- Governo da Bahia, Secretaria de Administração (SAEB-BA). **Simplifique aí: cartilha para uso prático da Linguagem Simples** (baseada na ABNT NBR ISO 24495-1:2024), 2025. Diz "frases curtas, de até 20 palavras", e em outro ponto "frases curtas, entre 20 e 25 palavras" e, na lista de conferência, "Frases curtas (até 25 palavras)"; também "uma ideia por parágrafo". O guia se contradiz entre 20 e 25 e não cita a fonte do número. Disponível em: https://www.ba.gov.br/bahiadigital/sites/site-bahiadigital/files/2025-11/Linguagem%20Simples%20-%20Cartilha%20Pr%C3%A1tica%20de%20Aplica%C3%A7%C3%A3o%20para%20o%20ba.gov_.br_.pdf. Acesso em: 30 nov. 2026.
- Tribunal de Justiça de Minas Gerais (TJMG). **Guia de linguagem simples e direito visual** [s.d.]. Parágrafos: "prefira parágrafos com até 6 linhas"; para frases só pede que sejam curtas e com uma única ideia (sem número). Disponível em: https://tjmg.jus.br/data/files/F5/92/7C/C3/37DDF910D980ACF99208CCA8/Guia%20de%20linguagem%20simples%20e%20direito%20visual.pdf. Acesso em: 30 nov. 2026. (Ano de publicação: `[não confirmado]`.)

**Referência quantitativa de pesquisa:** os limites de classes de comprimento de frase do NILC-Metrix (até 11 palavras curta, mais de 15 muito longa; item 3) vêm de textos para crianças; não aplicáveis a TCC.

**O que não achei:** número de palavras por frase com fonte para texto científico ou acadêmico em português. Guias de redação científica brasileiros que procurei (Othon Garcia, "Comunicação em prosa moderna") não apareceram com número verificável nas buscas; não li o livro. **Conclusão para a revisão: não existe limite oficial verificado para um TCC.** O que a revisão pode defender é (a) dizer que a ISO 24495-1 pede frases claras e concisas e parágrafos claros e concisos, sem número; (b) usar como alerta, não como meta, os números de guias públicos brasileiros (20 a 25 palavras por frase; parágrafo de até 6 linhas), citando-os como guias de linguagem simples para público geral e não para texto acadêmico; (c) preferir medidas relativas ao próprio documento (média, desvio padrão e máximo de palavras por frase, como o NILC-Metrix, e as frases do topo da distribuição) a um corte fixo.

**Conferido na origem:** Bahia e TJMG lidos em PDF; ISO só a prévia do rascunho final; norma brasileira não lida.

---

## 8. Concordância entre avaliadores em escala ordinal: alfa de Krippendorff

**O que mede:** concordância de dois ou mais avaliadores, corrigida pelo acaso, para qualquer número de avaliadores, qualquer tipo de escala (nominal, ordinal, intervalar, razão) e dados faltantes.

**Definição:** α = 1 - Do / De, em que Do é a discordância observada e De é a discordância esperada por acaso. A diferença entre dois valores muda com o tipo de escala; para escala ordinal (valores tratados como postos):

`delta_ord(v, v') = ( soma de n_g de g = v até v'  -  (n_v + n_v') / 2 )^2`

em que n_g é a frequência do posto g. Com isso, discordar por um nível pesa menos do que por três níveis.

**Faixas usuais de leitura (Krippendorff, 2004, p. 241-243):** α >= 0,800 = dado confiável; 0,667 <= α < 0,800 = só conclusões provisórias ("tentativas"), aceitável em pesquisa em que conclusões provisórias são toleráveis (por exemplo, comunicação); α < 0,667 = descartar. Krippendorff diz que o limite depende do custo de decidir errado.

**Fonte (ABNT NBR 6023):**
KRIPPENDORFF, Klaus. **Content analysis**: an introduction to its methodology. 2. ed. Thousand Oaks, CA: Sage, 2004. p. 241-243 (limiares). 3. ed., 2013. Para a computação do alfa: KRIPPENDORFF, Klaus. **Computing Krippendorff's alpha-reliability**. Philadelphia: University of Pennsylvania, 2011 `[não aberto]`. Para o uso em engenharia de software: HAYES, Andrew F.; KRIPPENDORFF, Klaus. Answering the call for a standard reliability measure for coding data. **Communication Methods and Measures**, v. 1, n. 1, p. 77-89, 2007 (citada na fonte secundária; não aberta).
Endereço onde confirmei as definições e os limiares (fonte secundária): https://en.wikipedia.org/wiki/Krippendorff%27s_alpha. Acesso em: 30 nov. 2026. Também confirmado por resultado de busca que cita a mesma passagem: "alfa maior que 0,800; conclusões provisórias com 0,667".
Uso em engenharia de software: GONZÁLEZ-PRIETO, Ángel; PEREZ, Jorge; DIAZ, Jessica; LÓPEZ-FERNÁNDEZ, Daniel. Reliability in software engineering qualitative research through inter-coder agreement. arXiv:2008.00977. Disponível em: https://arxiv.org/abs/2008.00977 (só o resumo aberto). Acesso em: 30 nov. 2026.

**Conferido na origem:** `[não confirmado]` na origem de Krippendorff. O livro (2004) e o texto "Computing Krippendorff's alpha-reliability" da Penn não puderam ser abertos (acesso negado e conexão recusada). Fórmula, diferença ordinal e limiares foram lidos em fonte secundária (Wikipedia, que cita o livro de 2004, p. 241-243); a página da Wikipedia nota que a edição de 2004 não aparece na sua lista de referências. Para a revisão, citar Krippendorff (2004) e conferir os limiares na edição do livro antes de fechar o texto.

---

## Uso na revisão: o que o script e o painel devem declarar

- Flesch: escolher entre (a) Martins et al. com +42 (248,835), que dá escores comparáveis às faixas de escolaridade da época, ou (b) Moreno et al. (227; 1,04; 72). Reportar a fórmula usada. Em qualquer caso, a contagem de sílabas do script precisa ser a de português (ALT descreve um algoritmo de contagem de vogais e ditongos na seção 3).
- Termos técnicos de computação puxam o Flesch para baixo (aviso do próprio Martins et al.). Reportar também a distribuição de palavras por frase, que não sofre desse efeito.
- Notas de painel de modelos: modelos de famílias diferentes e diferentes do que ajudou a escrever; ordem dos critérios embaralhada; mais de uma passada por modelo; distribuição de notas por modelo; amostra conferida por humano; α de Krippendorff ordinal entre modelos com a leitura de 0,667 e 0,800.
