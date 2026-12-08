#!/usr/bin/env python3
# ! Alteração de IA - Revisar: testes novos (08/12/2026) de `resultado_da_banca.py`, que lê o resultado da banca do TCC transcrito da
# issue #104 do repositório da disciplina (`Documentacao/memorial/5-metodo-e-ferramental/dados/resultado-da-banca.json`), confere as
# contas da tabela e escreve a capa do README: o selo ao lado dos outros e o bloco com o conceito, a nota, a tabela dos avaliadores,
# o "Como ler", os comentários da banca e a fonte.
# ! Motivo: a nota da banca vai para a capa do README e para o Início do painel no fechamento do projeto (decisão 210); sem os testes,
# um número trocado na transcrição, uma conta que não fecha (o total de um avaliador, a nota de 0 a 10 ou a média de um critério) ou
# uma capa que ficou diferente do arquivo de dados passariam sem ninguém notar.
# Uso: python ferramentas/testar_resultado_da_banca.py
"""Testes de resultado_da_banca.py."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resultado_da_banca as rb  # noqa: E402

README_MINIMO = (
    "# Título\n\n"
    "[![Licença MIT](https://img.shields.io/badge/x-y-z)](LICENSE)\n"
    "[![Painel do projeto](https://img.shields.io/badge/painel-do%20projeto-8957e5)](https://exemplo)\n\n"
    "Parágrafo de apresentação.\n"
)


class TesteContas(unittest.TestCase):
    def setUp(self):
        self.d = rb.carregar()

    def test_as_contas_da_transcricao_fecham(self):
        self.assertEqual(rb.conferir(self.d), [])

    def test_acusa_total_de_avaliador_que_nao_fecha(self):
        d = copy.deepcopy(self.d)
        linha = next(r for r in d["tabela"] if r[0].startswith("Total"))
        linha[2] = "36,00"
        erros = rb.conferir(d)
        self.assertTrue(any("Total" in e and "Avaliador(a) 2" in e for e in erros), erros)

    def test_acusa_media_de_criterio_que_nao_fecha(self):
        d = copy.deepcopy(self.d)
        d["tabela"][1][-1] = "9,60"
        erros = rb.conferir(d)
        self.assertTrue(any("Inovação" in e and "média" in e for e in erros), erros)

    def test_acusa_nota_fora_de_0_a_10(self):
        d = copy.deepcopy(self.d)
        d["tabela"][1][1] = "11,00"
        self.assertTrue(any("0 a 10" in e for e in rb.conferir(d)))

    def test_resumo(self):
        r = rb.resumo(self.d)
        self.assertEqual(r["conceito"], "Aprovado")
        self.assertAlmostEqual(r["nota"], 9.25)
        self.assertAlmostEqual(r["total"], 37.0)
        self.assertEqual(r["maximo_do_total"], 40)
        self.assertEqual(r["avaliadores"], 5)
        self.assertEqual(r["apresentacao"], "07/12/2026")


class TesteCapa(unittest.TestCase):
    def setUp(self):
        self.d = rb.carregar()

    def test_bloco_traz_conceito_nota_tabela_e_fonte(self):
        b = rb.bloco(self.d)
        for trecho in ("Aprovado pela banca do TCC em 07/12/2026", "9,25 de 10", "37 de 40",
                       "| Inovação | 10,00 | 9,00 | 10,00 | 10,00 | 8,00 | **9,40** |",
                       "**Como ler:**", "Excelente, convém caminhar para um Mestrado", "acesso restrito",
                       "(Documentacao/memorial/5-metodo-e-ferramental/dados/resultado-da-banca.json)"):
            self.assertIn(trecho, b)
        self.assertTrue(b.startswith(rb.INICIO) and b.endswith(rb.FIM))

    def test_bloco_sem_travessao_nem_seta(self):
        b = rb.bloco(self.d)
        for ruim in ("—", "→", "↔"):
            self.assertNotIn(ruim, b)

    def test_selo_aponta_para_a_transcricao(self):
        s = rb.selo(self.d)
        self.assertTrue(s.startswith("[![Banca do TCC: aprovado, 9,25 de 10](https://img.shields.io/badge/"), s)
        self.assertIn("9%2C25", s)
        self.assertTrue(s.endswith("(Documentacao/memorial/5-metodo-e-ferramental/dados/resultado-da-banca.json)"), s)

    def test_atualizar_poe_o_selo_ao_lado_dos_outros_e_o_bloco_depois(self):
        novo = rb.atualizar(README_MINIMO, self.d)
        linhas = novo.splitlines()
        i_painel = next(i for i, linha in enumerate(linhas) if linha.startswith("[![Painel do projeto]"))
        self.assertTrue(linhas[i_painel + 1].startswith("[![Banca do TCC"))
        self.assertLess(novo.index("[![Banca do TCC"), novo.index(rb.INICIO))
        self.assertLess(novo.index(rb.INICIO), novo.index("Parágrafo de apresentação."))

    def test_atualizar_duas_vezes_da_o_mesmo_texto(self):
        uma = rb.atualizar(README_MINIMO, self.d)
        self.assertEqual(rb.atualizar(uma, self.d), uma)

    def test_atualizar_troca_so_o_que_esta_entre_as_marcas(self):
        uma = rb.atualizar(README_MINIMO, self.d)
        d = copy.deepcopy(self.d)
        d["comentarios"] = d["comentarios"][:1]
        duas = rb.atualizar(uma, d)
        self.assertNotIn("Investir em segurança", duas)
        self.assertEqual(duas.count("[![Banca do TCC"), 1)
        self.assertIn("Parágrafo de apresentação.", duas)

    def test_readme_do_repositorio_esta_em_dia_com_a_transcricao(self):
        texto = rb.README.read_text(encoding="utf-8")
        self.assertEqual(rb.atualizar(texto, self.d), texto, "rode python ferramentas/resultado_da_banca.py")


if __name__ == "__main__":
    unittest.main()
