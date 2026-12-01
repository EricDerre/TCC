<!-- ! Alteração de IA - Revisar: arquivo de trabalho (30/11/2026) com a triagem do parecer do ChatGPT sobre o PDF v7 do TCC, ponto a ponto, contra a fonte do documento.
     ! Motivo: o parecer mistura o que o documento já diz, o que é defeito e o que é escolha; sem a triagem, a revisão final trataria tudo como defeito. Copiado para o Memorial em 01/12/2026. -->

# Triagem do parecer do ChatGPT sobre o TCC v7

Fonte conferida: `Documentacao/TCC - ABNT 14724 - V1.md` (texto fora dos comentários). "Linha" é a linha da fonte. Números citados saem do documento ou da fonte indicada. O documento não liga nome de integrante à linha de base; aqui também não.

Classes: (a) já está no documento; (b) defeito a consertar direto; (c) escolha do grupo; (d) só apresentação ou roteiro de arguição.

## 1. Tabela

| Ponto | Classe | Onde no documento | O que fazer |
|---|---|---|---|
| 3.1 Agente contra pessoas | a, d | 6.9, lista das limitações da Fase 5 (linhas 1528 a 1547): "uma das três sessões entrou fora de duas regras do protocolo"; 6.8, ressalva do Task Success; resumo | Nada no texto. Na apresentação, dar as duas afirmações separadas (tempo; Task Success sensível a uma sessão). O roteiro de arguição já tem a pergunta 3 |
| 3.2 MTTR agrega tarefas diferentes | a, c | 5.7 (linha 504): "Os dois MTTR não medem a mesma coisa, e a leitura os separa por tipo"; 6.8 (tempo por tipo, sem veredito, regra L10); 6.9 (linha 1522) | Escolha do grupo sobre o nome (ver 3.2 em 4) |
| 3.3 Generalização limitada | a, d | Resumo ("As falhas são armadas, e não ocorridas..."); 6.9 (linha 1522); Conclusão (linha 1586); 4.1.13 | Nada no texto. Roteiro de arguição, perguntas 4 e 5, cobre parte; as classes de falha de produção listadas pelo parecer ficam só para a fala |
| 3.4 100% no self-healing | a, b | 6.7.1 (linha 1500): "A taxa de 100% vem do desenho da corrida, e está declarada como limitação"; sinônimo abaixo do limiar; 5.6 (quatro modos) | Conserto de redação: "160 quebras" são 160 execuções de 16 quebras (B2) |
| 3.5 Confiança, AUROC e calibração | a, b, c | 4.1.9 (linha 261): "embora metade dos erros tenha saído confiante" e "triagem, e não de barreira: revisar os 10% de menor probabilidade pega 14 dos 46 erros"; 6.6.1 (linha 869) | Falta dizer que AUROC não é calibração (B3). Escolha sobre a frase "sabe quando não sabe" (ver 3.5 em 4) |
| 3.6 "Causa raiz" em taxonomia fechada | a, b, c | 5.3 (linha 436) e Apêndice A (linha 1963): "O modelo escolhe a causa de uma lista fechada de 23 nomes" | Falta a limitação "causa fora das 23" na Discussão e na Conclusão (B4). Escolha sobre o nome (ver 3.6 em 4) |
| 4.1 Divisão dos conjuntos e viés de seleção | a, d | 5.3 (linha 436), 5.4 (a regra de escolha usa os 36 casos de avaliação), 6.5 (32 certos nos 36 de avaliação e 26 nos 36 inéditos), 6.7.4 (linha 1096: "os sinais da busca ... foram escritos olhando os mesmos 37 casos, com a conferência em casos novos"); o documento nunca chama a avaliação de "independente" | Nada no texto. Na apresentação, dar os três nomes (aprendizado, avaliação que escolheu o modelo, inéditos) |
| 4.2 Comparação de modelos | a, d | 5.4, 6.2 a 6.4 (seis modelos locais, regra fixada antes), 3 Justificativa (execução local, sem GPU e sem nuvem) | Só preparar a resposta oral: por que 7B e por que não nuvem |
| 4.3 BM25 lexical, não RAG semântico | a, c, d | Glossário (linha 77, "relevância lexical"); 4.2.3 (linha 325, o motivo de não usar embeddings: cerca de 568 MB disputando RAM com o qwen2.5:7b); 6.7.5 ("falta o verbete certo na primeira busca") | Escolha: citar busca vetorial nos trabalhos futuros (ver 4.3 em 4). Resposta oral |
| 4.4 Falta de ablação rede e interface | a, c, d | 6.7 (linha 1104): "o caso da tela leva uma medida que o caso escrito não tem, e por isso o acerto maior na tela não diz que o modelo lê melhor da tela". Não há frase dizendo que não se isolou o ganho de cada fonte | Escolha: acrescentar a limitação (ver 4.4 em 4). Resposta oral |
| 6.1 Tipo de fonte | a, b | Prune4Web: referência (linha 1813) dá "AAAI Conference on Artificial Intelligence, 2026". Joseph: referência (linha 1709) diz "arXiv preprint", mas o texto (linhas 224 e 317) não. InstaTunnel: o texto (linha 232) já diz "texto técnico da InstaTunnel" | B5 (Joseph), B6 (InstaTunnel como único apoio de 4.1.5), B8 (Prune4Web "espinha dorsal"), B7 (Biswas) |
| 6.2 Referência de Biswas | b | Linha 1619 | B9. Conferido no site do periódico: o nome do documento está errado |
| 6.3 Fundamentação extensa | c | Capítulo 4, cerca de 5,8 mil palavras visíveis (contagem por script, sem comentários), 14 subseções em 4.1 e 4 em 4.2 | Escolha do grupo (ver 6.3 em 4) |
| Redação 1: "trilha de raciocínio aberta" | a, c | 4.1.7 (linha 245): "responde em quatro linhas fixas ... sem escrever raciocínio" e "consistência medida, e não fidelidade"; glossário (linha 1957) | Escolha do grupo (ver Redação 1 em 4) |
| Redação 2: "agente autônomo" | a, d | 1.1 (linha 146): "roda sozinho da detecção da falha ao resultado conferido ... a decisão sobre o código continua com o desenvolvedor"; 3 Justificativa (linha 182) repete | Nada no texto. Reforçar na apresentação |
| Redação 3: "30 de 36" no resumo | b | Resumo (linha 55) e abstract (linha 67) | B1 |
| Tabela 7, Resumo | b | Ver Redação 3 | B1 |
| Tabela 7, Introdução (lacuna científica) | a, c | A lacuna aparece só em 4.2.1 (linha 317): "nenhuma fonte verificada avalia modelos de 1,5 a 8B quantizados, só em CPU ... lacuna que este trabalho ocupa" | Escolha: subir uma frase para 1.1 (ver Introdução em 4) |
| Tabela 7, Objetivos x Conclusão | a, b | A Conclusão (linha 1568) passa pelos cinco objetivos. Mas o objetivo 5 (linha 174) não fala de linha de base manual, e a Conclusão e a 6.8 o leem assim | B10 |
| Tabela 7, Justificativa | b | Linhas 178 e 186: "perdem-se horas" e "A maior parte das equipes não dispõe de GPU" sem fonte | B11 |
| Tabela 7, Fundamentação (hierarquia de fontes) | b, c | Ver 6.1 e 6.3 | B5 a B8; 6.3 |
| Tabela 7, Metodologia mais visual | a, d | Duas figuras em 5: "Como o agente trabalha" (linha 353) e "As peças do agente e por onde os dados passam" (linha 412); tabela de fases em 5.1 | Nada no texto. Apresentação |
| Tabela 7, Resultados (principais e exploratórios) | a | 6.8: "conta exploratória, feita depois de ver os números"; título da tabela sem integrante diz "não é o veredito da leitura"; resumo diz "o resultado central" | Nada |
| Tabela 7, Discussão (validade externa e comparação humana) | a | 6.9, limitações da Fase 5 e "A comparação também é desigual em dois pontos" (linha 1512) | Nada |
| Tabela 7, Conclusão (expressões universais) | a, b | Conclusão (linha 1572): "O alcance é o do desenho: falhas armadas, dez cenários escolhidos pelo grupo, uma máquina, e três estudantes" | Só o conserto B2 ("160 quebras") |
| Pergunta 8 complementar: fonte canônica do contrato esperado | a, b, d | 5.5 (linha 458) diz "o que mudou contra uma corrida de referência em modo normal"; glossário (linha 1837) diz que a biblioteca tem verbetes de contrato. A palavra "OpenAPI" aparece zero vezes no documento, e é dele que sai o contrato do caso ao vivo | B12. Resposta oral pronta no item B12 |
| Checklist 1, explicar a comparação humana | a, d | Ver 3.1 | Apresentação |
| Checklist 2, revisar o uso de MTTR | a, c | Ver 3.2 | Escolha do grupo |
| Checklist 3, explicitar a fonte do contrato | a, b, d | Ver pergunta 8 | B12 |
| Checklist 4, delimitar o self-healing | a | Resumo ("autocura (self-healing) de localizadores"); 1.1; 5.7 (linha 504): "Nas quebras de contrato o agente não corrige a API, ele diagnostica"; 3 Justificativa | Nada |
| Checklist 5, atenuar generalização | a, b | Ver 3.4 | B2 |
| Checklist 6, explicar a confiança | a, b | Ver 3.5 | B3 |
| Checklist 7, resumo e referências | b | Ver Redação 3 e 6.2 | B1 e B9 |
| Checklist 8, arquitetura (código, modelo, analista) | a, d | Figura da linha 353: "O azul é código comum ... e o laranja é o passo em que o modelo responde"; "O modelo dá a opinião, e o código confere" | Apresentação: acrescentar a raia do analista |

Contagem por classe (um ponto pode ter mais de uma classe; são 34 pontos: 6 de 3.x, 4 de 4.x, 3 de 6.x, 3 de redação, 9 da tabela, 1 da pergunta 8 e 8 do checklist): (a) 27; (b) 16; (c) 10; (d) 12. Só (a): tabela 7 Resultados, Discussão e checklist 4. Só (b): 6.2, Redação 3, tabela 7 Resumo, tabela 7 Justificativa, checklist 7.

## 2. Pontos (b): trecho atual e redação proposta

**B1. "30 de 36" (resumo linha 55, abstract linha 67, também Redação 3, checklist 7).**
Atual (PT): "um analista de QA de fora do projeto avaliou 30 de 36 diagnósticos como o gabarito lendo esses relatórios, sem medida de tempo".
Fonte do projeto: `resultados_alvo/fase4/leitura_revisao_v3.md` tem as duas contas, "Adesão apropriada" 30 e "Avaliação igual ao gabarito" 30, e o corpo do documento (6.7.5, linha 1020) mede a decisão: "a decisão do analista foi a apropriada em 30 dos 36 relatórios". A frase do resumo é verdadeira, mas lê-se como "confirmou 30 diagnósticos", que é o que o parecer apontou.
Proposta (PT): "um analista de QA de fora do projeto, lendo esses relatórios, tomou a decisão apropriada (aceitar o diagnóstico certo, recusar o errado) em 30 de 36, sem medida de tempo".
Proposta (EN): "made the appropriate decision (accepting a correct diagnosis, rejecting a wrong one) on 30 of 36 reports, with no time measurement".
Atenção: o resumo foi cortado para caber no limite de 500 palavras (comentário da linha 52); recontar depois da troca.

**B2. "160 quebras" (resumo, abstract, linha 186 da Justificativa, linha 1500 da Discussão, Conclusão linha 1568).**
Atual: "a cura de seletor resolveu as 160 quebras de localizador armadas".
Fonte: 6.7.1 (linha 1179): quatro roteiros, quatro modos de quebra, duas formas de armar e cinco repetições somam 160 execuções, com "16 das 16 células". Roadmap §2.11, limitações: o passo do alvo usa o estilo de localizador que o modo quebra, "porque com os localizadores do P2 só 3 das 16 células quebrariam". São 16 quebras distintas repetidas, num processo sem modelo.
Proposta: "resolveu as 160 execuções de quebra de localizador armadas (16 quebras distintas, em quatro modos, nas duas formas de armar e com cinco repetições)". Na Conclusão, somar "dentro dos quatro modos de quebra implementados". No resumo, se faltar palavra, "160 execuções de quebra armadas, em quatro modos".

**B3. AUROC não é calibração (4.1.9, linha 261; reforço em 6.9, linha 1482).**
Atual: "esse sinal separou acerto de erro com AUROC de 0,78 (...) embora metade dos erros tenha saído confiante." A definição de AUROC dada ("probabilidade de um caso certo receber escore maior que um errado") já é de ordenação, mas o texto não diz o que ela não garante.
Fonte: 6.9 (tabela): "Erro de 8,1% no selo alto e de 55,6% no baixo" (leitura por faixa, a única medida de confiabilidade do selo); Brier e erro de calibração esperado não foram calculados (não há no documento).
Proposta, depois de "saído confiante": "A AUROC mede só a ordem entre acertos e erros; ela não diz que uma probabilidade de 0,9 corresponda a 90% de acerto, e o trabalho não calculou índice de calibração (Brier, erro de calibração esperado). A confiabilidade vem da leitura por faixa do selo (seção 6.9)."

**B4. Causa fora das 23 (6.9, lista da linha 1522 em diante; Conclusão, linha 1586).**
Atual: o documento diz "lista fechada de 23" (5.3, Apêndice A), mas nenhuma limitação diz o que isso impede.
Fonte: Apêndice A, as 23 causas, nenhuma genérica ("outra" ou "desconhecida"); os casos são só dessas 23.
Proposta (uma linha na lista da Discussão e uma na Conclusão): "o diagnóstico é a escolha de uma causa numa lista fechada de 23, sem a opção de dizer que a causa não está na lista; causas fora dela (concorrência, balanceador, infraestrutura, falhas combinadas) não foram testadas, e o trabalho não mede descoberta de causa desconhecida". Na Conclusão, nos trabalhos futuros: classe de causa desconhecida ou recusa explícita.

**B5. Joseph como preprint (linhas 224 e 317).**
Atual (224): "Complementarmente, Joseph (2026) mostra que a extração da árvore de acessibilidade constitui, por si só, uma estratégia de redução de contexto". Atual (317): "Joseph (2026) monta uma hierarquia de dez níveis ... e passou 31 de 31 testes".
Fonte: arXiv 2603.20358, submetido em 20/03/2026, versão única, sem campo de periódico; o resumo fala em 31 de 31 combinações de teste num único site (conforme a página do arXiv; o texto completo não foi lido). A referência (linha 1709) já tem "arXiv preprint".
Proposta: "Joseph (2026, preprint) relata que ..." nas duas linhas, e em 317 "num único site de demonstração" se o texto completo confirmar.

**B6. InstaTunnel como único apoio de 4.1.5 (linha 232).**
Atual: "princípio que fundamenta o gatilho de erro adotado neste projeto". O tipo da fonte já está certo ("texto técnico da InstaTunnel"), mas a subseção inteira se apoia só nele (referência da linha 1703: Medium, abr. 2026).
Proposta: "princípio que o projeto adota como regra de engenharia, e não como resultado de pesquisa; o problema em si tem base em Lercher et al. (2024)". Lercher já está nas referências (linha 1727, Journal of Systems and Software) e é citado em 1.1.

**B7. Biswas: o que o estudo diz e a contradição com a linha 317 (linhas 218 e 317).**
Atual (218): "A implementação do Playwright Healer Agent (BISWAS, 2026) sustenta o diferencial arquitetural deste trabalho, ao indicar que a interceptação do tráfego de rede aliada à IA reduz os falsos positivos do diagnóstico."
Fonte (PDF do periódico, resumo): estudo de caso de seis meses numa suíte própria, que relata redução de 73% nas falhas falso-positivas, queda de 45% no tempo médio de reparo das falhas legítimas e melhora de 62% na confiabilidade da suíte, com cura de localizador, repetição de ação com recuo exponencial, fluxos que tratam redirecionamento e simulação de serviços externos. A "interceptação" ali é a simulação (stub) de chamadas a serviços externos, não diagnóstico de contrato a partir do tráfego. E a linha 317 diz que o healer "não tem medida de eficácia publicada (MICROSOFT, 2025)", o que o próprio Biswas contradiz como relato de terceiro.
Proposta (218): "Biswas (2026) relata, num estudo de caso de seis meses numa suíte própria, que o healer do Playwright, com repetição de ações, fluxos que tratam redirecionamento e simulação de serviços externos, reduziu em 73% as falhas falso-positivas. É um relato do próprio autor e não trata de diagnóstico de contrato; o diferencial deste trabalho, a interceptação de rede usada para diagnosticar, é do projeto e foi medido aqui."
Proposta (317): "não tem medida de eficácia publicada pelo fabricante (MICROSOFT, 2025); há um relato de caso de terceiro (BISWAS, 2026)".

**B8. Prune4Web "espinha dorsal" (linha 222).**
Atual: "como o Prune4Web (ZHANG, J. et al., 2026), formam a espinha dorsal das técnicas de filtragem utilizadas neste projeto".
Fonte: no Prune4Web o modelo escreve programas de pontuação para filtrar o DOM (arXiv 2511.21398, aceito na AAAI 2026); aqui a poda é código fixo, sem modelo, sobre a árvore de acessibilidade (5.5, linha 458).
Proposta: "inspiram a filtragem usada neste projeto; no Prune4Web o modelo escreve o programa de poda, e aqui a poda é código fixo sobre a árvore de acessibilidade".

**B9. Referência de Biswas (linha 1619).** Ver seção 5. Proposta de referência:
"BISWAS, S. Enhancing End-to-End Test Stability Through AI-Assisted Self-Healing: A Case Study of Playwright Healer Agent Implementation. **International Journal of Engineering & Scientific Research**, v. 14, n. 1, p. 1-12, jan. 2026. Disponível em: https://www.ijmra.us/2026ijesr_january.php. Acesso em: 30 nov. 2026."
A inicial "S." e o sobrenome não estão confirmados (ver seção 5).

**B10. Objetivo 5 (linha 174) contra 6.8 (linha 1351) e Conclusão (linha 1568).**
Atual (2.2): "Mensurar e validar a precisão e o desempenho do agente contra as aplicações de teste, utilizando injeção determinística de falhas, com fuzzing ... reservado a fases posteriores". Atual (Conclusão): "o quinto (medição contra a linha de base manual) está cumprido".
Fonte: 5.1 (linha 390) chama a Fase 5 de "medição de valor". O texto do objetivo não cita linha de base nem pessoas.
Proposta (só redação, sem mexer no objetivo): Conclusão: "o quinto (mensurar o desempenho do agente, que a Fase 5 operacionalizou como MTTR e Task Success contra uma linha de base manual) está cumprido"; 6.8: "A Fase 5 responde ao quinto objetivo específico (seção 2.2), no que ele pede de desempenho: ...". Mudar o texto do objetivo é escolha do grupo (ver Objetivos em 4).

**B11. Justificativa (linhas 178 e 186).**
Atual: "Tradicionalmente, quando ocorre uma falha silenciosa ... perdem-se horas cruzando capturas de tela com logs" e "A maior parte das equipes não dispõe de GPU nem pode enviar dados da aplicação a um serviço externo". Nenhuma das duas frases tem fonte, e o documento não mediu nem uma nem outra.
Proposta: "pode consumir horas" no lugar de "perdem-se horas"; "Muitas equipes não dispõem de GPU, ou não podem enviar dados da aplicação a um serviço externo" no lugar de "A maior parte". "O projeto visa melhorar o tempo de resposta" pode ficar, porque a própria Justificativa já limita o ODS 8 a "esses cenários".

**B12. Fonte do contrato esperado (5.5, linha 458; pergunta 8 e checklist 3).**
Atual: o documento diz que o caso leva "o que mudou contra uma corrida de referência em modo normal" e que a biblioteca tem verbetes de contrato, mas não diz de onde sai o contrato do caso ao vivo.
Fonte: `Programacao/AgenteCore/experimentos/caso_ao_vivo.py` (cabeçalho e linhas 36 a 50): o contrato esperado do caso ao vivo é lido do `openapi.json` que a CobaiaAPI gera ao subir (GET /openapi.json), gravado uma vez em `fixtures_fase4/` e convertido para a forma textual dos casos ("id: inteiro | nome: texto"); com um ajuste manual no `preco` (o OpenAPI diz texto por causa do Decimal do Pydantic, e a rota devolve número no fio). Os verbetes de contrato da biblioteca (por exemplo `contrato-produto`, cujo cabeçalho diz "conferido em schemas.py e produtos.py") são o que a busca entrega ao modelo; a corrida de referência em modo normal dá o que mudou.
Proposta (uma frase em 5.5, depois de "o caso ao vivo é montado ..."): "O contrato esperado do caso vem do OpenAPI que a própria API gera (convertido para texto, com um ajuste no tipo do preço), o que mudou vem da corrida de referência em modo normal, e a biblioteca, escrita pelo grupo e conferida contra o código das aplicações-alvo, é o que o modelo consulta."
Resposta oral pronta: "são três fontes com papéis diferentes: o OpenAPI diz o que a API declara, a corrida de referência diz o que ela devolvia sem falha, e a biblioteca diz o que cada causa quer dizer".
Cuidado: o OpenAPI é o da API do projeto, gerado pelo próprio servidor; o documento afirma "sem acoplamento à lógica interna do servidor" (1.2), e a banca pode perguntar se ler o OpenAPI conta como acoplamento. Convém decidir a resposta antes. O documento também não cita Pact nem OpenAPI como alternativa (pergunta 3); ver Pergunta 3 em 4.

## 3. Pontos (d): só apresentação ou roteiro de arguição

- 3.1: duas afirmações separadas; nunca "IA melhor que profissional de QA". O roteiro de arguição (pergunta 3) já cobre; faltam os três pontos que o parecer cita e o roteiro não cita: máquinas diferentes, biblioteca só do agente, material pré-capturado (todos estão em 6.9).
- 3.3: lista de falhas de produção (autenticação, mensageria, concorrência) só para a fala. O roteiro (perguntas 4 e 5) cobre falha armada e esteira de integração contínua.
- 4.1: dizer os três conjuntos com nome. 4.2: por que 7B e por que não nuvem. 4.3: por que BM25. 4.4: não se isolou o ganho de cada fonte.
- Redação 2: "executa a detecção, a análise e a verificação; não altera o código sem aprovação humana".
- Perguntas do parecer que o roteiro de arguição (seis perguntas) não tem: Pact, OpenAPI e contract testing; causa fora das 23; BM25 contra embeddings; confiança como calibração; proteção de dados ao rodar local. Podem entrar no roteiro.
- Checklist 8: a arquitetura com três raias (código, modelo, analista) para os slides; a figura da linha 353 tem as duas primeiras.

## 4. Pontos (c): opções

**3.2 / Checklist 2: nome do MTTR agregado.**
- Opção 1, manter MTTR e a separação por tipo que o texto já faz. Custo: nenhum. Risco: a banca pergunta "reparo" no contrato, onde nada é reparado.
- Opção 2, manter MTTR no localizador e chamar o agregado "tempo até o resultado verificado". Custo: 38 ocorrências de "MTTR" no texto visível, mais o eixo da figura `agente-e-pessoas.png`, as colunas de tabela, o glossário e o Apêndice D; as regras L1 a L15, fixadas antes da medida, usam MTTR, e o projeto de pesquisa também; trocar depois pode parecer mudança de métrica pós-resultado.
- Opção 3, manter MTTR e pôr a definição curta junto de cada primeira menção: resumo e 6.9 (a 6.8 já tem). Custo: poucas palavras no resumo (limite de 500).

**3.5: "sabe quando não sabe" (linha 152, na pergunta de pesquisa; linha 1482; a linha 910 já diz "sabe quando pode estar errado").**
- Opção 1, manter. Custo: nenhum; o texto já diz "triagem, e não barreira".
- Opção 2, trocar nas linhas 152 e 1482 por "sabe quando pode estar errado", como a 6.7.1. Custo: duas frases; muda o enunciado da pergunta de pesquisa, que o orientador aprovou.

**3.6: nome "diagnóstico de causa raiz" (título, resumo, objetivo geral).**
- Opção 1, manter e pôr a limitação B4 e uma frase de definição na 1.1 ("escolha, entre 23 causas, a que melhor explica a evidência"). Custo: uma frase.
- Opção 2, trocar por "classificação da causa". Custo: título, resumo, objetivos, conclusão, glossário; afasta o texto do projeto de pesquisa aprovado.

**4.3: busca vetorial.**
- Opção 1, só resposta oral.
- Opção 2, uma linha nos trabalhos futuros (linha 1598): "comparar a busca lexical com busca vetorial ou híbrida". Custo: uma frase; 4.2.3 já explica o motivo de ter ficado de fora.

**4.4: ablação.**
- Opção 1, só resposta oral.
- Opção 2, uma linha na lista das limitações da Fase 4 (linha 1104): "não se mediu o acerto só com a rede nem só com a interface; o ganho de cada fonte não está isolado". Custo: uma linha. Não afirma nada novo, e cobre a pergunta provável.

**6.3: fundamentação mais objetiva.**
- Opção 1, manter: o grupo decidiu em 27/11/2026 que o documento se explica sozinho; encurtar tira contexto do leitor.
- Opção 2, mover 4.1.10 a 4.1.14 e 4.2.4 para um apêndice ou para o Memorial, deixando no capítulo 4 só o que sustenta a arquitetura. Custo: refazer as remissões das seções 5 e 6, a numeração, a estrutura descrita na 1.3 e as referências; gerar versão 8.
- Opção 3, só cortar frases dentro das subseções. Custo menor, ganho pequeno.

**Redação 1: "trilha de raciocínio aberta" (15 ocorrências no texto visível, mais o título de 5.5 e o glossário).**
- Opção 1, manter e fortalecer a frase de 4.1.7 que já diz "sem escrever raciocínio".
- Opção 2, trocar por "trilha de auditoria e proveniência das decisões" em todo o texto. Custo: 15 ocorrências, títulos de 4.1.7, 4.1.8 e 5.5, o glossário, o resumo e o abstract (e a ordem do limite de palavras), mais o código, o hub e o Memorial, que usam "raciocínio aberto" (a seção 4.1.7 também leva o termo no título).
- Opção 3, manter o nome no resumo e acrescentar entre parênteses "(registro de evidências e decisões, não a cadeia de pensamento do modelo)". Custo: poucas palavras.

**Tabela 7, Introdução: lacuna científica.**
- Opção 1, manter em 4.2.1.
- Opção 2, subir a frase "nenhuma fonte verificada avalia modelos de 1,5 a 8B quantizados, só em CPU, no diagnóstico de causa raiz de quebra de contrato" para o fim da 1.1. Custo: uma frase, que é uma afirmação forte para ficar logo no início; manter o "verificada".

**Tabela 7, Objetivos (ver B10).**
- Opção 1, só a redação de B10 (Conclusão e 6.8).
- Opção 2, reescrever o objetivo 5 para dizer "inclusive contra uma linha de base manual". Custo: mexer num objetivo aprovado.

**Pergunta 3: Pact, OpenAPI e contract testing.**
- Opção 1, só resposta oral.
- Opção 2, uma frase em 4.1.5 dizendo que são ferramentas complementares para contratos conhecidos. Custo: uma frase, e precisa de fonte revisada por pares ou documentação oficial (hoje a 4.1.5 só tem a InstaTunnel).

## 5. Conferência na web

**Biswas (2026).**
- Periódico, pelo site do próprio periódico (International Journals of Multidisciplinary Research Academy, IJMRA): **International Journal of Engineering & Scientific Research (IJESR)**, ISSN 2347-6532, **volume 14, número 1, janeiro de 2026**, páginas 1 a 12. Endereço da edição: https://www.ijmra.us/2026ijesr_january.php. PDF: https://www.ijmra.us/project%20doc/2026/IJESR_JANUARY2026/IJESR1_Jan26.pdf, cujo cabeçalho diz "International Journal of Engineering & Scientific Research Vol. 14 Issue 01, January 2026, ISSN 2347-6532 ... Double-Blind Peer Reviewed" (declaração do próprio periódico).
- O nome da referência do documento (linha 1619), "International Journal of Scientific Engineering and Research", está errado. Volume, número, mês, ano e páginas (v. 14, n. 1, p. 1-12, jan. 2026) estão certos. A origem provável do erro é o ResearchGate, cujos metadados, segundo o resultado de busca, dão "International Journal of Scientific Engineering and Research 14(01):1-12"; a página do ResearchGate respondeu 403 e não foi lida. O endereço atual do documento, https://www.researchgate.net/publication/399515915, é uma cópia, não o site do periódico.
- Autoria: a página da edição não lista autor para o artigo, e o texto extraível do PDF não traz o nome (só o corpo e as referências). "Biswas" não foi confirmado por fonte do periódico; o grupo precisa abrir a primeira página do PDF e conferir o sobrenome e a inicial antes de manter "BISWAS, S.".
- Conteúdo: ver B7. O estudo é um relato de caso do próprio autor, sem comparação com grupo de controle no resumo.

**Tipo de fonte no texto.**
- Prune4Web (linha 222, referência 1813): é artigo de conferência, aceito na AAAI 2026 (arXiv 2511.21398, indicando aceite; a página dos anais da AAAI não foi encontrada). A referência diz "AAAI Conference on Artificial Intelligence, 2026", tipo certo. O texto não diz que é de anais, o que não é erro; o problema é o "espinha dorsal" (B8).
- Joseph (linhas 224 e 317, referência 1709): arXiv 2603.20358, autor único, submetido em 20/03/2026, sem indicação de revisão por pares ou periódico. A referência diz "arXiv preprint", mas o texto trata como fato estabelecido (B5). Duas afirmações do texto se apoiam só nele: "a árvore de acessibilidade constitui, por si só, uma estratégia de redução de contexto" e "31 de 31 testes".
- InstaTunnel (linha 232, referência 1703): Medium, abr. 2026, texto de empresa. O texto já o chama de "texto técnico da InstaTunnel", tipo certo. Mas a subseção 4.1.5 inteira se apoia só nele, e o "fundamenta o gatilho de erro" é a única afirmação central do capítulo que repousa só em fonte técnica (B6).
- Outra afirmação central apoiada em fonte não revisada por pares: a de Biswas na linha 218, "sustenta o diferencial arquitetural deste trabalho" (B7).
