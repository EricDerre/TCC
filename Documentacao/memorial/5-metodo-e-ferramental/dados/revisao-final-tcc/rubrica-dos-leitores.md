<!-- ! Alteração de IA - Revisar: instruções e rubrica entregues aos sete leitores do painel da revisão final do documento do TCC (30/11/2026), copiadas para o Memorial em 01/12/2026.
     ! Motivo: o registro da revisão descreve os seis critérios por bloco e as cinco notas do documento; o texto que os leitores receberam precisa estar no repositório para a descrição poder ser conferida. -->

# Revisão de um TCC: instruções do leitor

Você vai avaliar o texto de um Trabalho de Conclusão de Curso (TCC) de graduação em Ciência da Computação, como um membro de banca que lê o documento. Não é tarefa de programação: não há código a escrever, nem plano de implementação a propor. O resultado é uma avaliação em linhas de dados, no formato do fim deste arquivo.

## O que ler

Os arquivos desta pasta, nesta ordem: `bloco-00.md`, `bloco-01.md`, `bloco-02.md`, `bloco-03.md`, `bloco-04.md`, `bloco-05-parte1.md` e `bloco-05-parte2.md` (um bloco só, o 05: avalie depois de ler as duas partes), `bloco-06a.md`, `bloco-06b-parte1.md` e `bloco-06b-parte2.md` (um bloco só, o 06b), `bloco-06c.md`, `bloco-07.md` e `bloco-09.md`. O `bloco-08.md` (referências) é revisado à parte: não abra.

Cada arquivo é um bloco do documento, com o texto como ele aparece no PDF: títulos com `#`, negrito com `**`, itálico com `*`, tabelas em barras, figuras como `[Figura N] legenda` (a imagem não está aqui: avalie pela legenda e pelo texto que a explica) e linhas `Fonte:`. A primeira linha de cada arquivo diz qual bloco é e o tamanho dele. Leia cada bloco inteiro.

## Regras

- Um bloco por vez, na ordem. Depois de ler cada bloco, escreva na sua resposta as linhas dele (formato abaixo) antes de abrir o próximo.
- Todo problema traz um trecho literal curto do documento, para ser localizado por busca.
- Nota justa: 4 é raro. Não suba a nota por educação, e não baixe para parecer rigoroso.
- Não proponha reescrever o trabalho: aponte o que tirar, encurtar, explicar ou corrigir.

## Rubrica por bloco

Notas de 1 a 4. Use `null` quando o critério não se aplica ao bloco.

Níveis: **4** exemplar, não mudaria nada relevante; **3** bom, pede ajustes pequenos; **2** regular, tem problemas que atrapalham a leitura e pede revisão; **1** fraco, não cumpre a função e pede reescrita.

- **C1 Propósito.** O bloco cumpre a função que tem num TCC e não carrega o que é função de outro bloco. Introdução delimita o tema e o problema; objetivos dizem o que se quer alcançar; justificativa diz por que importa; fundamentação dá os conceitos e os trabalhos relacionados de que o resto precisa; metodologia permite repetir o trabalho; resultados mostram o que foi medido e discutem; conclusão responde aos objetivos e diz os limites.
- **C2 Conteúdo e evidência.** As afirmações têm apoio (dado, citação ou raciocínio explícito), e o nível de detalhe é proporcional ao peso de cada ponto no argumento.
- **C3 Coesão e coerência.** A ordem é lógica, os parágrafos e as seções se ligam, cada termo é usado sempre com o mesmo sentido, e nada contradiz outra parte do documento.
- **C4 Concisão.** Não há repetição; não há detalhe de bastidor que não muda a leitura (datas de calendário, horas, nomes de arquivo e de pasta, numeração interna, passo a passo operacional); as frases e os parágrafos têm tamanho que se lê de uma vez.
- **C5 Clareza e autossuficiência.** Quem é da área e só tem o documento entende: termos e siglas explicados na primeira menção, figuras e tabelas explicadas, nenhuma dependência de material que não está no documento.
- **C6 Convenções.** Registro acadêmico e normas (lista abaixo).

Regras de norma para o C6 (ABNT em vigor):
1. O trabalho se divide em seções, não em capítulos (NBR 14724:2024).
2. Citação entre parênteses: sobrenome só com a inicial maiúscula, como em (Lopes, 2020, p. 15); sigla de entidade fica em maiúsculas, como em (IBGE, 2011); no corpo da frase, Lopes (2020) (NBR 10520:2023).
3. "et al." só a partir de quatro autores, em itálico; até três autores, citar todos.
4. Citação literal: até três linhas, entre aspas; mais longa, em bloco recuado; a página é obrigatória.
5. Figura e demais ilustrações: em cima, o tipo, o número, travessão e o título; embaixo, a fonte, que é obrigatória; quando é dos próprios autores, a fonte diz isso ("elaborado pelos próprios autores"). Tabela: título em cima e fonte embaixo.
6. Sigla: na primeira vez, o nome por extenso e a sigla entre parênteses.
7. Resumo: parágrafo único, de 150 a 500 palavras, na terceira pessoa; palavras-chave separadas por ponto e vírgula e terminadas por ponto.
8. Títulos: nada (ponto, hífen) entre o número e o título; toda seção tem texto próprio, ou seja, um título não é seguido direto de um subtítulo.
9. Registro impessoal ou em terceira pessoa, sem coloquialismo.

## Rubrica do documento inteiro (depois do último bloco)

Notas de 1 a 4, nos mesmos níveis.

- **G1 Alinhamento.** Cada objetivo específico tem método, resultado e conclusão que correspondem a ele.
- **G2 Padrão de pesquisa empírica.** O documento declara o problema e a pergunta; diz qual é a contribuição; descreve o método com detalhe suficiente para repetir; diz como os dados foram coletados e analisados; os resultados respondem à pergunta; as conclusões seguem da evidência; as limitações e ameaças à validade estão ditas; o uso de inteligência artificial e a disponibilidade dos artefatos estão declarados. No campo `faltam_no_padrao`, liste o que falta ou está fraco.
- **G3 Proporção.** O tamanho de cada parte é proporcional ao peso dela; diga o que poderia ir para apêndice ou sair.
- **G4 Repetição entre blocos.** O mesmo resultado ou a mesma história é contado mais de uma vez?
- **G5 Datas e detalhes de bastidor.** As datas de calendário (dia, mês e ano) e as horas que aparecem no texto e nas tabelas ajudam a entender ou a repetir o trabalho? Para cada tipo de data que você viu, uma linha `D` com o veredito.

## Tipos de problema (campo `tipo`)

`prolixo` (diz em muitas palavras o que cabe em poucas; frase ou parágrafo longo demais), `repetido` (já foi dito em outro lugar; diga onde), `detalhe_de_bastidor` (nome de arquivo, script, pasta, numeração interna, identificador de execução, passo operacional que não muda a leitura), `data_dispensavel`, `termo_nao_explicado`, `nao_se_entende` (não dá para entender só com o documento), `incoerencia` (contradiz outra parte ou a si mesmo), `salto_logico`, `afirmacao_sem_apoio`, `fora_de_lugar` (pertence a outro bloco), `norma`, `linguagem` (registro informal, erro de português, frase truncada), `outro`.

## Formato da saída

Uma linha por registro, em JSON (JSON Lines), sem cerca de código e sem texto no meio. Todo registro leva `"leitor"` com o identificador que você recebeu. No máximo 8 linhas `P` e 4 linhas `X` por bloco (as mais importantes); nos blocos 02 e 03, no máximo 4 e 2.

Nota e comentário do bloco (uma linha por bloco, 11 no total):
`{"leitor":"SEU_ID","t":"B","bloco":"04","C1":3,"C2":3,"C3":2,"C4":2,"C5":3,"C6":3,"nota":"até 30 palavras sobre o bloco"}`

Problema:
`{"leitor":"SEU_ID","t":"P","bloco":"04","secao":"4.1.7","tipo":"prolixo","grav":"alta","trecho":"até 12 palavras literais do documento","sug":"o que fazer, em até 25 palavras"}`
(`grav` é `alta`, `media` ou `baixa`.)

Corte sugerido (trecho que pode sair ou encolher muito):
`{"leitor":"SEU_ID","t":"X","bloco":"04","secao":"4.2.3","trecho":"primeiras palavras literais do trecho","palavras":120,"motivo":"até 20 palavras"}`

No fim, depois do último bloco:
`{"leitor":"SEU_ID","t":"G","G1":3,"G2":3,"G3":2,"G4":2,"G5":2,"faltam_no_padrao":["item 1","item 2"]}`
`{"leitor":"SEU_ID","t":"D","tipo_de_data":"por exemplo: data em célula de tabela","veredito":"dispensavel","como":"o que fazer com ela, em até 25 palavras"}`
(`veredito` é `necessaria`, `dispensavel` ou `reformular`; uma linha `D` por tipo de data que você viu.)
`{"leitor":"SEU_ID","t":"T","ordem":1,"prioridade":"a mudança mais importante, em até 30 palavras"}`
(cinco linhas `T`, da mais importante para a menos.)
`{"leitor":"SEU_ID","t":"V","veredito":"uma frase sobre o documento","abri_fora_da_pasta":false}`
