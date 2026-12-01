#!/usr/bin/env python3
# ! Alteração de IA - Revisar: testes novos (30/11/2026) de `revisao_final_tcc.py`, o script que mede o documento do TCC para a revisão final: tirar os comentários sem mudar o número das linhas, separar as frases sem quebrar em "et al." e em "p. 10", contar sílabas em português, a fórmula de Flesch de Martins et al. (1996), o inventário das datas por tipo de linha, a conciliação entre citações e referências e as frases quase iguais.
# ! Motivo: os números da revisão final (tamanho de frase, legibilidade, datas por capítulo, citações sem referência) vão para o registro do Memorial e decidem o que muda no texto; sem teste, uma frase cortada em "et al." ou uma fração "25/36" lida como data sairia como achado e ninguém perceberia.
# Uso: python ferramentas/testar_revisao_final_tcc.py
"""Testes de revisao_final_tcc.py."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import revisao_final_tcc as r

DOC = """<!-- ! Alteração de IA - Revisar: cabeçalho.
     ! Motivo: teste. -->
## Dados

- **Título:** Um título
- **Data:** 27/11/2026

# RESUMO

Texto do resumo com 66,3 s contra 219,7 s.

Palavras-chave: teste; revisão.

# 1 INTRODUÇÃO

## 1.1 Contexto

Hammoudi (2016) mediu 73,62% das quebras <!-- fonte: p. 35 -->. O agente levou 66,3 s (FACELI et al., 2025, p. 1-2).

# 6 RESULTADOS E DISCUSSÃO

## 6.1 Fase 1

Tabela: Fases e estado em 25/11/2026
| Fase | Estado |
|---|---|
| 2-B | Concluída (07 a 09/09/2026) |
Fonte: elaborado pelos autores.

## 6.7 Fase 4

O agente levou 66,3 s em 18/11. Foram 25 de 36 casos, e a fração 25/36 não é data.

### 6.7.1 Tela

![Legenda da figura](figuras/x.png)
Fonte: elaborado pelos autores.

## 6.8 Fase 5

O tempo médio foi de 66,3 s contra 219,7 s (OPITZ, 2024).

# 7 CONCLUSÃO

O tempo médio foi de 66,3 s contra 219,7 s, como mostra Silva e Souza (2020).

# REFERÊNCIAS

FACELI, K.; LORENA, A. C. **Inteligência Artificial**. 3. ed. Rio de Janeiro: LTC, 2025. E-book. Disponível em: https://exemplo.org/livro. Acesso em: 27 nov. 2026.

HAMMOUDI, M. **Why do tests break?** 2016. Dissertação (Mestrado) - University of Nebraska-Lincoln, Lincoln, 2016. Disponível em: https://exemplo.org/h. Acesso em: 27 nov. 2026.

OPITZ, J. A closer look. **TACL**, v. 12, p. 820-836, 2024.

SOBRA, A. **Nunca citada**. São Paulo: Editora, 2019.

# GLOSSÁRIO

**MTTR:** tempo médio de reparo.

# APÊNDICE A - Taxonomia

Texto do apêndice.
"""


class TestTextoVisivel(unittest.TestCase):
    def test_tira_comentario_e_mantem_o_numero_das_linhas(self):
        limpo = r.sem_comentarios(DOC)
        self.assertEqual(limpo.count("\n"), DOC.count("\n"))
        self.assertNotIn("Motivo", limpo)
        self.assertNotIn("fonte: p. 35", limpo)

    def test_nao_sobra_espaco_antes_do_ponto(self):
        linhas = r.linhas_classificadas(DOC)
        frase = next(l.texto for l in linhas if "Hammoudi (2016)" in l.texto)
        self.assertIn("das quebras. O agente", frase)


class TestClassificacao(unittest.TestCase):
    def setUp(self):
        self.linhas = r.linhas_classificadas(DOC)

    def tipo_de(self, trecho: str) -> str:
        return next(l.tipo for l in self.linhas if trecho in l.texto)

    def bloco_de(self, trecho: str) -> str:
        return next(l.bloco for l in self.linhas if trecho in l.texto)

    def test_tipos_de_linha(self):
        self.assertEqual(self.tipo_de("Um título"), "dados")
        self.assertEqual(self.tipo_de("Fases e estado"), "tabela_titulo")
        self.assertEqual(self.tipo_de("| 2-B |"), "tabela")
        self.assertEqual(self.tipo_de("Legenda da figura"), "figura")
        self.assertEqual(self.tipo_de("Fonte: elaborado"), "fonte")
        self.assertEqual(self.tipo_de("FACELI, K.; LORENA"), "referencia")
        self.assertEqual(self.tipo_de("tempo médio de reparo"), "glossario")
        self.assertEqual(self.tipo_de("Texto do resumo"), "paragrafo")

    def test_blocos_do_painel(self):
        self.assertEqual(self.bloco_de("Texto do resumo"), "00")
        self.assertEqual(self.bloco_de("Hammoudi (2016)"), "01")
        self.assertEqual(self.bloco_de("| 2-B |"), "06a")
        self.assertEqual(self.bloco_de("25 de 36 casos"), "06b")
        self.assertEqual(self.bloco_de("Legenda da figura"), "06b")
        self.assertEqual(self.bloco_de("(OPITZ, 2024)"), "06c")
        self.assertEqual(self.bloco_de("Silva e Souza"), "07")
        self.assertEqual(self.bloco_de("OPITZ, J."), "08")
        self.assertEqual(self.bloco_de("Texto do apêndice"), "09")

    def test_secao_de_cada_linha(self):
        self.assertEqual(next(l.secao for l in self.linhas if "25 de 36 casos" in l.texto), "6.7")
        self.assertEqual(next(l.secao for l in self.linhas if "Legenda da figura" in l.texto), "6.7.1")


class TestFrases(unittest.TestCase):
    def test_separa_no_ponto_final(self):
        self.assertEqual(len(r.frases("O agente levou 66,3 s. As pessoas, 219,7 s.")), 2)

    def test_nao_quebra_em_et_al_nem_em_pagina(self):
        f = r.frases("Segundo Faceli et al. (2025, p. 1-2), a regra é limitada. Em vez disso, usa-se o modelo.")
        self.assertEqual(len(f), 2)
        self.assertTrue(f[0].endswith("limitada."))

    def test_nao_quebra_em_versao_nem_em_nome_de_modelo(self):
        f = r.frases("A versão 0.40.2 do Ollama foi usada (cf. seção 5.2). O modelo é o qwen2.5:7b.")
        self.assertEqual(len(f), 2)

    def test_pergunta_e_aspas(self):
        self.assertEqual(len(r.frases('Qual é a causa? O campo mudou. Ele respondeu "não". Depois, parou.')), 4)

    def test_negrito_e_dois_pontos_nao_separam(self):
        f = r.frases("**Como ler:** cada linha é um modelo. O número é a porcentagem.")
        self.assertEqual(len(f), 2)
        self.assertTrue(f[0].startswith("Como ler:"))

    def test_inicial_de_nome_nao_separa(self):
        self.assertEqual(len(r.frases("O estudo de J. Opitz mostra a diferença. A métrica muda.")), 2)


class TestSilabas(unittest.TestCase):
    CASOS = {
        "casa": 2, "computador": 4, "não": 1, "também": 2, "ação": 2, "ações": 2, "avaliação": 5,
        "saúde": 3, "país": 2, "saída": 3, "conteúdo": 4, "período": 4,
        "biblioteca": 5, "categoria": 5, "tecnologia": 5, "dia": 2, "teoria": 4,
        "história": 3, "frequência": 3, "relatório": 4, "cenários": 3, "usuário": 4, "média": 2, "série": 2,
        "água": 2, "língua": 2, "linguagem": 3, "qualidade": 4, "quebra": 2, "seguinte": 3, "arquivo": 3,
        "ideia": 3, "maior": 2, "meio": 2, "apoio": 3,
        "ainda": 3, "aula": 2, "cair": 2, "raiz": 2, "ruim": 2, "construir": 3, "muito": 2, "possui": 2,
        "área": 3, "pessoa": 3, "atual": 3, "manual": 3, "diagnóstico": 5, "variável": 4,
        "localizador": 5, "automático": 5, "execução": 4, "informações": 4,
        "ao": 1, "caos": 2, "veem": 2, "end-to-end": 3,
    }

    def test_palavras_conhecidas(self):
        erradas = {p: (r.silabas(p), n) for p, n in self.CASOS.items() if r.silabas(p) != n}
        self.assertEqual(erradas, {})


class TestFlesch(unittest.TestCase):
    def test_formula_de_martins(self):
        # 100 palavras, 5 frases, 220 sílabas: 248,835 - 1,015 x 20 - 84,6 x 2,2
        self.assertAlmostEqual(r.flesch_pt(100, 5, 220), 248.835 - 1.015 * 20 - 84.6 * 2.2, places=6)

    def test_faixas(self):
        self.assertEqual(r.faixa_flesch(80.0), "muito fácil")
        self.assertEqual(r.faixa_flesch(60.0), "fácil")
        self.assertEqual(r.faixa_flesch(30.0), "pouco difícil")
        self.assertEqual(r.faixa_flesch(10.0), "muito difícil")


class TestDatas(unittest.TestCase):
    def setUp(self):
        self.datas = r.inventario_de_datas(r.linhas_classificadas(DOC))

    def achadas(self, padrao: str) -> list[dict]:
        return [d for d in self.datas if d["padrao"] == padrao]

    def test_data_completa_e_intervalo(self):
        textos = {d["texto"] for d in self.achadas("dd/mm/aaaa")}
        self.assertIn("27/11/2026", textos)
        self.assertIn("25/11/2026", textos)
        self.assertIn("07 a 09/09/2026", textos)

    def test_tipo_de_linha_da_data(self):
        por_texto = {d["texto"]: d["tipo"] for d in self.datas}
        self.assertEqual(por_texto["25/11/2026"], "tabela_titulo")
        self.assertEqual(por_texto["07 a 09/09/2026"], "tabela")
        self.assertEqual(por_texto["27/11/2026"], "dados")

    def test_data_sem_ano_e_fracao(self):
        sem_ano = {d["texto"] for d in self.achadas("dd/mm")}
        self.assertEqual(sem_ano, {"18/11"})

    def test_acesso_em_e_contado_a_parte(self):
        self.assertEqual(len(self.achadas("acesso em")), 2)
        self.assertTrue(all(d["tipo"] == "referencia" for d in self.achadas("acesso em")))

    def test_n_de_m_nao_e_data(self):
        self.assertFalse(any("25 de 36" in d["texto"] for d in self.datas))

    def test_placar_nao_e_data(self):
        doc = "# 6 RESULTADOS\n\nO teste deu (b/c 3/1, p = 0,6250) e 6/7 nos 72 casos. A etapa P0 (26/10) instalou tudo, como em 28/09.\n"
        sem_ano = [d["texto"] for d in r.inventario_de_datas(r.linhas_classificadas(doc)) if d["padrao"] == "dd/mm"]
        self.assertEqual(sem_ano, ["26/10", "28/09"])


class TestCitacoes(unittest.TestCase):
    def setUp(self):
        self.linhas = r.linhas_classificadas(DOC)

    def test_citacoes_entre_parenteses_e_no_texto(self):
        chaves = {(c["autor"], c["ano"]) for c in r.citacoes(self.linhas)}
        self.assertIn(("FACELI", "2025"), chaves)
        self.assertIn(("OPITZ", "2024"), chaves)
        self.assertIn(("HAMMOUDI", "2016"), chaves)
        self.assertIn(("SILVA", "2020"), chaves)

    def test_referencias_com_autor_e_ano(self):
        chaves = {(x["autor"], x["ano"]) for x in r.referencias(self.linhas)}
        self.assertEqual(chaves, {("FACELI", "2025"), ("HAMMOUDI", "2016"), ("OPITZ", "2024"), ("SOBRA", "2019")})

    def test_conciliacao(self):
        c = r.conciliar(r.citacoes(self.linhas), r.referencias(self.linhas))
        self.assertEqual([x["autor"] for x in c["citadas_sem_referencia"]], ["SILVA"])
        self.assertEqual([x["autor"] for x in c["referencias_sem_citacao"]], ["SOBRA"])

    def test_tres_autores_entre_parenteses_vale_o_primeiro(self):
        doc = "# 4 TEORIA\n\nA falha injetada tem de parecer real (NATELLA; COTRONEO; MADEIRA, 2016).\n"
        self.assertEqual([(c["autor"], c["ano"]) for c in r.citacoes(r.linhas_classificadas(doc))], [("NATELLA", "2016")])

    def test_inicial_do_prenome_separa_autores_de_mesmo_sobrenome(self):
        doc = ("# 4 TEORIA\n\nA poda vem antes (ZHANG, J. et al., 2026). Zhang, G. et al. (2026) medem o portão.\n\n"
               "# REFERÊNCIAS\n\nZHANG, G.; LI, A. **Portão**. [S. l.]: arXiv, 2026.\n\nZHANG, J.; WU, B. **Poda**. [S. l.]: AAAI, 2026.\n\n"
               "ZHANG, Q.; XU, C. **Outra**. [S. l.]: arXiv, 2026.\n")
        linhas = r.linhas_classificadas(doc)
        c = r.conciliar(r.citacoes(linhas), r.referencias(linhas))
        self.assertEqual(c["citadas_sem_referencia"], [])
        self.assertEqual([(x["autor"], x["linha"]) for x in c["referencias_sem_citacao"]], [("ZHANG", 11)])

    def test_palavra_antes_do_autor_nao_vira_autor(self):
        doc = ("# 4 TEORIA\n\nComplementarmente, Zhang et al. (2026) medem o portão. O limite é de dez segundos (MICROSOFT, [2026]).\n\n"
               "# REFERÊNCIAS\n\nMICROSOFT. **Use Test Impact Analysis**. Microsoft Learn, [2026].\n\nZHANG, G.; LI, A. **Portão**. [S. l.]: arXiv, 2026.\n")
        linhas = r.linhas_classificadas(doc)
        c = r.conciliar(r.citacoes(linhas), r.referencias(linhas))
        self.assertEqual(c["citadas_sem_referencia"], [])
        self.assertEqual(c["referencias_sem_citacao"], [])

    def test_ano_da_referencia_e_o_da_obra_nao_o_da_nota(self):
        doc = ("# REFERÊNCIAS\n\nISTQB. **Syllabus: versão 4.0**. Tradução: BSTQB. [S. l.]: ISTQB, 2023. 66 p. Versão de 21 abr. 2023; "
               "tradução revisada em 6 jan. 2025. Disponível em: https://bstqb.qa/. Acesso em: 7 nov. 2026.\n\n"
               "NIELSEN, J. **Response times**. Nielsen Norman Group, 1993. Trecho atualizado em 2014. Disponível em: https://x.org. Acesso em: 7 nov. 2026.\n")
        self.assertEqual([(x["autor"], x["ano"]) for x in r.referencias(r.linhas_classificadas(doc))], [("ISTQB", "2023"), ("NIELSEN", "1993")])

    def test_caixa_da_chamada(self):
        caixa = r.caixa_das_chamadas(self.linhas)
        self.assertEqual(caixa["maiusculas"], 2)
        self.assertEqual(caixa["minusculas"], 0)

    # ! Alteração de IA - Revisar: três testes novos (30/11/2026) para a chamada na forma da NBR 10520 de 2023: "et al." em
    # itálico, sobrenome só com a inicial maiúscula e sigla de entidade em maiúsculas.
    # ! Motivo: depois da troca da caixa na fonte do TCC (decisão 201), o leitor de citações pegava "ALIZADEH *ET AL.*" como
    # nome de autor e deixava de ver "Guan *et al.* (2025)"; a conciliação com as referências acusava 23 obras sem par.
    def test_et_al_em_italico_nao_entra_no_nome_do_autor(self):
        doc = ("# 4 TEORIA\n\nA base é conhecida (Faceli *et al.*, 2025). Guan *et al.* (2025) medem a trilha, e a poda vem "
               "antes (Zhang, J. *et al.*, 2026).\n\n# REFERÊNCIAS\n\nFACELI, K.; LORENA, A. **Livro**. Rio de Janeiro: LTC, 2025.\n\n"
               "GUAN, M. Y. *et al.* Monitoring monitorability. arXiv, 2025.\n\nZHANG, J.; WU, B. **Poda**. [S. l.]: AAAI, 2026.\n")
        linhas = r.linhas_classificadas(doc)
        self.assertEqual({(c["autor"], c["ano"]) for c in r.citacoes(linhas)}, {("FACELI", "2025"), ("GUAN", "2025"), ("ZHANG", "2026")})
        c = r.conciliar(r.citacoes(linhas), r.referencias(linhas))
        self.assertEqual(c["citadas_sem_referencia"], [])
        self.assertEqual(c["referencias_sem_citacao"], [])

    def test_caixa_so_com_a_inicial_maiuscula(self):
        doc = ("# 4 TEORIA\n\nHá limite (Ko; LaToza; Burnett, 2015), há teste (Faceli *et al.*, 2025) e há convenção "
               "(OpenTelemetry GenAI SIG, 2026), além do registro (Arize AI, 2026).\n")
        caixa = r.caixa_das_chamadas(r.linhas_classificadas(doc))
        self.assertEqual((caixa["minusculas"], caixa["maiusculas"], caixa["mista"], caixa["sigla"]), (4, 0, 0, 0))

    def test_caixa_sigla_de_entidade_e_nome_misturado(self):
        doc = "# 4 TEORIA\n\nO syllabus define (ISTQB, 2023, p. 26), o teste é antigo (McNEMAR, 1947) e a base também (SILVA, 2020).\n"
        caixa = r.caixa_das_chamadas(r.linhas_classificadas(doc))
        self.assertEqual((caixa["sigla"], caixa["mista"], caixa["maiusculas"], caixa["minusculas"]), (1, 1, 1, 0))


class TestRepeticao(unittest.TestCase):
    def test_frases_quase_iguais_em_secoes_diferentes(self):
        pares = r.frases_quase_iguais(r.linhas_classificadas(DOC), minimo_de_palavras=8)
        self.assertEqual(len(pares), 1)
        self.assertEqual({pares[0]["secao_a"], pares[0]["secao_b"]}, {"6.8", "7"})

    def test_numeros_repetidos(self):
        rep = {x["numero"]: x["secoes"] for x in r.numeros_repetidos(r.linhas_classificadas(DOC), minimo_de_secoes=4)}
        self.assertIn("66,3", rep)
        self.assertGreaterEqual(len(rep["66,3"]), 4)
        self.assertNotIn("73,62%", rep)


class TestMedidasDoBloco(unittest.TestCase):
    def test_conta_palavras_frases_e_tabelas(self):
        linhas = r.linhas_classificadas(DOC)
        m = r.medir_bloco([l for l in linhas if l.bloco == "06a"])
        self.assertEqual(m["tabelas"], 1)
        self.assertEqual(m["figuras"], 0)
        m7 = r.medir_bloco([l for l in linhas if l.bloco == "07"])
        self.assertEqual(m7["frases"], 1)
        self.assertGreater(m7["palavras_no_texto"], 10)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    unittest.main(verbosity=1)
