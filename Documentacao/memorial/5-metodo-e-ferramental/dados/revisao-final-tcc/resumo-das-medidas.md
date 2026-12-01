<!-- ! Alteração de IA - Revisar: resumo das medidas da versão 7 e da versão 8 do documento do TCC, gerado por script dos dois arquivos de medidas (01/12/2026).
     ! Motivo: o relatório da revisão final cita cada número pelo campo de origem; este resumo é a ponte entre os JSON e o texto. -->

# Medidas da versão 7 e da versão 8

Origem: `medidas-v7.json` e `medidas-v8.json`, gravados por `ferramentas/revisao_final_tcc.py`.

## Seções 1 a 7 (campo `total`)

| Medida (campo) | Versão 7 | Versão 8 |
|---|---|---|
| palavras de texto (`palavras_no_texto`) | 35528 | 28611 |
| palavras em tabelas (`palavras_em_tabelas`) | 2516 | 1877 |
| frases (`frases`) | 1012 | 1145 |
| palavras por frase, média (`palavras_por_frase_media`) | 35.1 | 25.0 |
| palavras por frase, mediana (`palavras_por_frase_mediana`) | 31.0 | 25 |
| palavras por frase, percentil 90 (`palavras_por_frase_p90`) | 59 | 40 |
| frases de 40 palavras ou mais (`frases_longas`) | 357 | 122 |
| frases de 40 palavras ou mais, em % (`frases_longas_pct`) | 35.3 | 10.7 |
| parágrafos (`paragrafos`) | 268 | 310 |
| palavras por parágrafo, média (`palavras_por_paragrafo_media`) | 125.8 | 80.0 |
| índice de Flesch adaptado ao português (`flesch_pt`) | 45.5 | 55.8 |
| maior frase, em palavras (`medidas_por_bloco.*.maiores_frases`) | 322 | 69 |

## Por bloco (campo `medidas_por_bloco`)

| Bloco | Palavras de texto v7 | v8 | Palavras por frase v7 | v8 | Frases de 40+ v7 | v8 | Flesch v7 | v8 |
|---|---|---|---|---|---|---|---|---|
| 00: Pré-textuais (capa, agradecimentos, resumo, abstract e lista de siglas) | 1011 | 1072 | 38.9 | 23.3 | 13 | 0 | 36.9 | 54.1 |
| 01: 1 Introdução | 1067 | 1063 | 35.6 | 21.7 | 9 | 4 | 15.6 | 35.2 |
| 02: 2 Objetivos | 208 | 240 | 34.7 | 34.3 | 2 | 3 | 5.0 | 12.8 |
| 03: 3 Justificativa | 526 | 459 | 37.6 | 27 | 6 | 2 | 26.6 | 37.1 |
| 04: 4 Fundamentação teórica | 5366 | 4653 | 37.5 | 28.4 | 58 | 25 | 28.5 | 43.7 |
| 05: 5 Metodologia | 10048 | 7018 | 38.5 | 25.8 | 116 | 35 | 42.2 | 53.7 |
| 06a: 6 Resultados e discussão: abertura e seções 6.1 a 6.6 | 4588 | 4058 | 32.5 | 22.1 | 40 | 10 | 50.7 | 65.2 |
| 06b: 6 Resultados e discussão: seção 6.7 | 8804 | 5891 | 30.6 | 23.5 | 78 | 15 | 60.1 | 65.7 |
| 06c: 6 Resultados e discussão: seções 6.8 e 6.9 | 3712 | 4194 | 33.7 | 26.7 | 40 | 22 | 54.8 | 59.3 |
| 07: 7 Conclusão | 1209 | 1035 | 63.6 | 23.5 | 8 | 6 | 18.9 | 54.7 |
| 09: Glossário e apêndices | 2312 | 6197 | 28.2 | 24.6 | 12 | 32 | 43.0 | 55.1 |

## Datas e horas (campo `datas`)

- versão 7: total 198; por tipo de linha: {'referencia': 97, 'paragrafo': 53, 'tabela': 39, 'fonte': 3, 'tabela_titulo': 2, 'lista': 2, 'dados': 1, 'glossario': 1}
- versão 8: total 137; por tipo de linha: {'referencia': 98, 'tabela': 35, 'paragrafo': 3, 'dados': 1}

## Citações e referências (campo `citacoes_e_referencias`) e caixa das chamadas (campo `caixa_das_chamadas`)

- versão 7: 119 chamadas, 96 obras, 98 referências; 0 citadas sem referência; 0 referências sem citação; caixa das chamadas entre parênteses: {'maiusculas': 73, 'minusculas': 0, 'mista': 1}
- versão 8: 134 chamadas, 95 obras, 98 referências; 0 citadas sem referência; 0 referências sem citação; caixa das chamadas entre parênteses: {'maiusculas': 0, 'minusculas': 89, 'mista': 0, 'sigla': 8}

## PDF (campo `formato_pdf`), quando o arquivo de medidas traz o PDF

- versão 7: 142 páginas; número da página a {'da_borda_direita': [1.89], 'do_topo': [1.22]} cm; página de cada parte: {'AGRADECIMENTOS': 5, 'RESUMO': 6, 'ABSTRACT': 7, 'LISTA DE ABREVIATURAS E SIGLAS': 12, '1 INTRODUÇÃO': 17, '2 OBJETIVOS': 20, '3 JUSTIFICATIVA': 21, '4 FUNDAMENTAÇÃO TEÓRICA': 23, '5 METODOLOGIA': 37, '6 RESULTADOS E DISCUSSÃO': 59, '7 CONCLUSÃO': 116, 'REFERÊNCIAS': 119, 'GLOSSÁRIO': 128, 'APÊNDICE A – Taxonomia de causas raiz': 134, 'APÊNDICE B – Onde está cada coisa no repositório': 136, 'APÊNDICE C – As corridas': 138, 'APÊNDICE D – Tabelas auxiliares por corrida': 141}
- versão 8: 144 páginas; número da página a {'da_borda_direita': [1.89], 'do_topo': [1.95]} cm; página de cada parte: {'AGRADECIMENTOS': 5, 'RESUMO': 6, 'ABSTRACT': 7, 'LISTA DE ABREVIATURAS E SIGLAS': 12, '1 INTRODUÇÃO': 17, '2 OBJETIVOS': 20, '3 JUSTIFICATIVA': 21, '4 FUNDAMENTAÇÃO TEÓRICA': 23, '5 METODOLOGIA': 35, '6 RESULTADOS E DISCUSSÃO': 54, '7 CONCLUSÃO': 102, 'REFERÊNCIAS': 105, 'GLOSSÁRIO': 115, 'APÊNDICE A – Taxonomia de causas raiz': 121, 'APÊNDICE B – Onde está cada coisa no repositório': 123, 'APÊNDICE C – As corridas': 125, 'APÊNDICE D – Tabelas auxiliares por corrida': 128}
