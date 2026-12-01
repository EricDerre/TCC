<!-- ! Alteração de IA - Revisar: arquivo novo (27/11/2026): roteiro de arguição para a banca, com as seis perguntas que uma segunda revisão de fora previu e a resposta curta que o documento do TCC sustenta, com a seção de cada uma.
     ! Motivo: decisão 190: o Eric pediu o roteiro ao lado do relatório da Pós-Fase 4, para o grupo se preparar; as respostas saem só do documento, e as do parecer de fora não foram usadas. -->
<!-- ! Alteração de IA - Revisar: (01/12/2026) as seções citadas nas seis perguntas passaram a ser as da versão 8 do documento, a cura passou a "160 execuções de 16 quebras", e entraram as perguntas 7 a 11.
     ! Motivo: decisão 205: o segundo parecer de fora levantou cinco temas que o roteiro não cobria (ferramentas de teste de contrato, causa fora das 23, busca por palavras contra embedding, confiança contra calibração e proteção de dados); e o corte da versão 8 fundiu subseções e levou as limitações à seção 6.9.3, de modo que as remissões antigas apontavam para seções que não existem mais. -->

# Roteiro de arguição para a banca

Este roteiro serve para o grupo ensaiar onze perguntas prováveis da defesa: as seis que uma revisão de fora previu e as cinco que um segundo parecer de fora, lido só com o PDF na mão, levantou depois. Cada resposta é curta e sai só do documento do TCC; a seção indicada em cada pergunta é onde o leitor confere o que foi dito, e onde estão os números e as limitações com o texto completo.

## 1. Por que o agente chama o modelo antes de curar o localizador, se a cura em código é tão rápida?

**Resposta curta:** a cura de seletor feita só em código resolveu as 160 execuções de 16 quebras armadas, com mediana de 0,639 s. O agente completo, porém, chama o modelo para diagnosticar antes de curar, e por isso o tempo nos cenários de localizador é de outra ordem de grandeza: 67,6 s de mediana nos quatro cenários de localizador da corrida 21d e 74,0 s na média dos dez cenários. O documento diz que o tempo do agente é o tempo do modelo, e que a maior parte dele é a leitura do prompt. Nos quatro cenários de localizador da Fase 5 o agente levou de 39,0 a 65,4 s em média. O caminho rápido, que tente a cura em código antes de chamar o modelo, está declarado como trabalho futuro, e a lentidão na quebra de localizador está entre as limitações principais.

**Onde está no documento:** 6.7.1 (onde o tempo vai), 6.9.1 (o quadro das relações), 6.9.2 (terceira parte da pergunta), 6.9.3 (limitações), 7 (trabalhos futuros), Apêndice D (as duas contas, mediana e média).

## 2. A biblioteca escrita pelo próprio modelo fracassou?

**Resposta curta:** o ganho dela não se sustentou. Na Fase 3, das 63 edições revisadas, 23 eram corretas, 17 parciais e 23 erradas, e 21 das corretas repetiam o verbete original. A primeira versão da biblioteca do qwen2.5:7b fez 32 certos nos 36 casos de avaliação e 26 nos 36 inéditos, abaixo dos 27 da biblioteca original. Na corrida 25, sem as notas do modelo, o agente acertou 54 de 72 casos contra 56 com a biblioteca inteira (p = 0,6875), e o tempo do meio por caso caiu de 66,35 para 57,63 s. O que moveu o acerto na tela foi a busca passar a usar o que o caso mede contra a tela normal: o verbete certo chegou ao modelo em 36 dos 37 casos, e não em 21, e o acerto foi de 27 para 32. O documento diz que o limite da biblioteca editada pelo modelo foi medido, e a Conclusão atribui o acerto à busca, e não à escrita do modelo.

**Onde está no documento:** 6.4, 6.5, 6.7.1, 6.7.2, 6.7.5, 6.9.1 (o quadro das relações), 7 (Conclusão, quarto objetivo).

## 3. Como defender a comparação com as pessoas, sendo só três estudantes do próprio grupo?

**Resposta curta:** o documento não afirma superioridade sobre analistas de teste: a linha de base são três estudantes do grupo no começo da prática, e com gente mais experiente o tempo das pessoas tende a ser outro. O resultado central é o do tempo: o agente reparou mais rápido nos 10 cenários, com MTTR médio de 66,3 s contra 219,7 s (teste dos sinais, p = 0,0020), e a regra que diz quando um lado foi mais rápido foi fixada antes de qualquer medida. O Task Success foi de 49 de 50 execuções do agente contra 14 de 30 tentativas das pessoas, resultado que depende da sessão de um integrante e é lido com essa ressalva: sem essa sessão, o Task Success fica sem veredito, e o do tempo continua. O documento também diz que a pessoa lê o registro capturado antes, e não o site no ar, e que a entrega errada e rápida entra no tempo médio dela como tempo curto, o que favorece as pessoas.

**Onde está no documento:** 6.8 (resultado e sessões), 6.9.3 (limitações), 7 (quinto objetivo, expectativa do projeto de pesquisa e trabalhos futuros), Apêndice D (as tentativas de cada integrante e a conta sem cada sessão), Apêndice E (o protocolo e as regras de leitura).

## 4. Como saber que o agente não está ajustado ao vocabulário da taxonomia e das aplicações do grupo?

**Resposta curta:** não dá para afirmar que não está, e o documento declara isso: as falhas são injetadas, não ocorridas, em duas aplicações sob controle do grupo, uma delas cedida por um integrante. A evidência em contrário são os casos inéditos, escritos só a partir do código do sistema: na corrida 18e o agente acertou 22 dos 25 que reproduzem na tela, e na corrida 24 acertou 25 dos 36 inéditos, com a ressalva de que são casos diferentes dos de avaliação. Quando o verbete certo chega ao modelo, são 18 de 20; quando não chega, 7 de 16, e a classe de tradução é a mais fraca, com 1 de 6. O documento também diz que os 36 inéditos foram escritos por IA e conferidos contra o código, que a regra R1 rodou mais larga que o texto do plano, e que as medidas valem para uma máquina e uma versão da biblioteca.

**Onde está no documento:** 5.3 (aplicações-alvo e injeção de falhas), 4.1.13 (representatividade da falha injetada), 6.5, 6.7.1, 6.7.2 (os casos inéditos), 6.7.4 (as regras da fase), 6.9.3 e 7 (limitações).

## 5. O agente serve para uma esteira de integração contínua, com cerca de um minuto por falha?

**Resposta curta:** o documento não mediu o agente dentro de uma esteira de integração contínua e diz isso como limitação. Cada falha custa ao agente cerca de um minuto de modelo em CPU, uma de cada vez (66,3 s de MTTR médio na corrida 28b), de modo que uma suíte com dezenas de falhas levaria dezenas de minutos. A maior parte desse tempo é a leitura do prompt: mediana de 83,1% do tempo do diagnóstico nos dez cenários da corrida 21b. Como trabalho futuro, o documento propõe agrupar as falhas de uma mesma rodada da esteira para chamar o modelo uma vez por causa provável, e não uma vez por falha. A seleção de cenários pelo Git também está descrita, e o documento diz que a seleção por arquivo não vê uma falha vinda de uma resposta ruim do modelo, e por isso a rodada completa volta em prazo fixo.

**Onde está no documento:** 6.7.1 (onde o tempo vai), 6.7.6 e Apêndice F (hub de revisão e seleção pelo Git), 6.9.3 (limitações), 7 (trabalhos futuros).

## 6. Por que não prender a saída do modelo por gramática, se uma execução falhou por falta da linha FONTE?

**Resposta curta:** a gramática de saída (GBNF) ficou adiada na Pré-Fase 4, porque exigia outro motor e uma medição prévia, e a probabilidade lida no primeiro token do rótulo da causa é o sinal de triagem do agente, com AUROC de 0,78 na sonda de confiança; o prompt ficou congelado desde as Fases 2-A e 2-B, por causa da sensibilidade ao formato. A única execução sem Task Success na Fase 5 foi uma resposta sem a linha FONTE: o rótulo saiu certo, mas o diagnóstico não foi conferido em código e o cronômetro não fechou; nas outras quatro repetições do cenário, passou. O documento já lista isso como trabalho futuro: a saída presa às quatro linhas por uma gramática, com nova tentativa quando uma linha falta, e com a conferência de que a gramática não muda a probabilidade que o selo de confiança usa.

**Onde está no documento:** 4.1.9 (a probabilidade do rótulo), 5.5 (diagnóstico ao vivo e a leitura do primeiro token), 4.2.2 e Apêndice G (o que foi avaliado e descartado ou adiado), 6.6, 6.8 (a execução sem a linha FONTE), 7 (trabalhos futuros).

## 7. Por que não usar ferramentas de teste de contrato, como o Pact ou a validação pelo OpenAPI?

**Resposta curta:** o documento não compara o agente com ferramentas de teste de contrato e não afirma que ele as substitui; se a banca perguntar, a resposta é que essa comparação não foi feita. O que o documento sustenta é outra coisa: o agente entra quando a quebra já chegou ao teste de ponta a ponta, para dizer a causa a quem revisa, lendo o que o navegador vê e o tráfego de rede, sem acoplamento à lógica interna do servidor. O OpenAPI entra como uma das três fontes do caso: o contrato esperado vem do OpenAPI que a própria API gera, convertido para texto; o que mudou vem de uma corrida de referência sem falha; e a biblioteca, escrita pelo grupo e conferida contra o código das aplicações-alvo, é o que o modelo consulta. A base do problema, a mudança incompatível de API que quebra o consumidor, está em Lercher et al. (2024); a regra de detectar a deriva pelo erro é adotada como regra de engenharia, e não como resultado de pesquisa.

**Onde está no documento:** 1.2 (a pergunta de pesquisa e a restrição de não acoplar ao servidor), 4.1.5 (detecção de quebra de contrato), 5.5 (de onde vem o contrato esperado).

## 8. O que acontece quando a causa da falha não está entre as 23 da taxonomia?

**Resposta curta:** o agente responde com uma das 23, e erra sem avisar que a causa é de fora. O diagnóstico é a escolha numa lista fechada de 23 causas, sem a opção de dizer que a causa não está na lista, e todos os casos medidos são dessas 23. Causas de fora, como concorrência, infraestrutura e falhas combinadas, não foram testadas, e o trabalho não mede a descoberta de causa desconhecida. O que existe hoje é a triagem: a probabilidade que o modelo dá ao rótulo e o carimbo de conflito mandam o caso para revisão humana, e o veredito é sempre do analista. Uma classe de causa desconhecida, ou a recusa explícita do diagnóstico, está nos trabalhos futuros.

**Onde está no documento:** 5.3 e Apêndice A (a taxonomia e a lista fechada), 6.9.3 (limitações, no grupo do que as medidas medem), 7 (trabalhos futuros).

## 9. Por que a busca dos verbetes é por palavras (BM25), e não por embedding?

**Resposta curta:** porque foi medido. Na Fase 3-B o recuperador foi comparado, sem modelo, com o embedding denso e com a busca híbrida, nos 90 casos com a biblioteca original: o verbete certo ficou entre os três primeiros em 80,0% dos casos com o BM25 e os sinais em código, em 35,6% com o embedding e em 60,0% com o híbrido; nos 36 inéditos, 69,4% contra 44,4% e 55,6%. A busca híbrida saiu do desenho, e ficou o BM25 com sinais em código. A classe de tradução segue a mais fraca nos três métodos. Na Fase 4, o que mais moveu o acerto na tela foi a busca passar a usar o que o caso mede contra a tela normal.

**Onde está no documento:** 4.1.6 (recuperação de conhecimento), 6.5 (o experimento do recuperador), 6.7.1 e 6.9.1 (o que moveu o acerto na tela).

## 10. A confiança do agente é calibrada?

**Resposta curta:** não, e o documento diz isso. A probabilidade que o modelo dá ao rótulo separa acertos de erros com AUROC de 0,78 na sonda de confiança, e de 0,765 só pelo primeiro token, que é o que o agente lê. A AUROC mede só a ordem entre acertos e erros: ela não diz que uma probabilidade de 0,9 corresponda a 90% de acerto, e o trabalho não calculou o escore de Brier nem o erro de calibração esperado. A confiabilidade do selo vem da leitura por faixa: 8,1% de erro no selo alto e 55,6% no baixo. Por isso o sinal serve de triagem para a revisão humana, e não de barreira: ainda há erro com selo alto. O documento diz que o agente sinaliza quando pode estar errado, e não mais do que isso.

**Onde está no documento:** 4.1.9 (a probabilidade do rótulo e o que a AUROC não garante), 5.5 (o selo em três faixas), 6.6 (a sonda de confiança), 6.7.1 (o selo calibrado), 6.9.2 (segunda parte da pergunta), 6.9.3 (limitações).

## 11. Como ficam os dados da aplicação ao rodar o modelo na máquina?

**Resposta curta:** o modelo roda inteiro na máquina do usuário, sem serviço em nuvem; é uma das restrições da pergunta de pesquisa e do segundo objetivo específico. O hub de revisão é uma página local, servida só para a própria máquina. A ideia de que muitas equipes não podem enviar dados da aplicação a um serviço externo é declarada como premissa, que o grupo não mediu. O documento não faz uma avaliação de segurança nem de proteção de dados além disso: não testou vazamento, controle de acesso nem o que fica gravado nos registros das corridas, e isso deve ser dito com todas as letras se a banca perguntar.

**Onde está no documento:** 1.2 (a restrição de hardware local), 2.2 (segundo objetivo), 3 (a premissa, declarada como não medida), 5.2 (infraestrutura local), 5.8 e Apêndice F (o hub).
