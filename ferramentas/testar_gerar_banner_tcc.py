#!/usr/bin/env python3
# ! Alteração de IA - Revisar: testes novos (02/12/2026) de `gerar_banner_tcc.py`, o gerador do banner A0 da apresentação final do
# TCC: leitura do texto-fonte, negrito e itálico, dados lidos do documento do TCC, conta das palavras do resumo, conferência dos
# números contra o documento, quebra de linha estimada, troca e remoção de formas do modelo e o pacote .pptx montado sem o
# PowerPoint (XML bem formado, nenhum texto de exemplo, nenhuma fonte abaixo de 22 pt, QR Code ligado ao slide).
# ! Motivo: o banner vai impresso em A0 e é conferido pelo orientador pelo checklist da issue; sem os testes, uma mudança no
# gerador poderia deixar texto de exemplo do modelo, fonte abaixo de 22 pt ou número sem origem no documento sem ninguém notar.
# Uso: python ferramentas/testar_gerar_banner_tcc.py
"""Testes de gerar_banner_tcc.py."""
from __future__ import annotations

import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.dom import minidom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_banner_tcc as g  # noqa: E402

CONTEUDO = """<!-- comentário que some -->
## resumo

Um resumo curto com 66,3 s. <!-- fonte: x -->

## objetivos

**Objetivo geral:** fazer o *self-healing* dos localizadores.

- Primeiro item
- Segundo item

## fluxo

1 | codigo | Roda o roteiro | O Playwright abre a página.
2 | modelo | O modelo diagnostica | Escolhe a causa.
"""

TCC = """## Dados

- **Autores:** Ana Lima | Bruno Sá
- **Título:** Um título de teste
- **Subtítulo:** Um subtítulo
- **Orientador:** Orientador: Prof. Me. Fulano de Tal

# RESUMO

Texto com 66,3 s e 31 de 36 casos e 73,62% e 1.065 quebras.

Palavras-chave: teste; banner.

# REFERÊNCIAS

HAMMOUDI, M. **Why do tests break?** 2016. Dissertação.

LERCHER, A.; GLOCK, J. Microservice API. **Journal**, 2024.

# GLOSSÁRIO
"""


class TesteConteudo(unittest.TestCase):
    def test_secoes_sem_comentarios(self):
        c = g.ler_conteudo(CONTEUDO)
        self.assertEqual(c["resumo"].paragrafos, ["Um resumo curto com 66,3 s."])
        self.assertEqual(c["objetivos"].itens, ["Primeiro item", "Segundo item"])
        self.assertNotIn("fonte", " ".join(c["resumo"].linhas))

    def test_negrito_e_italico(self):
        runs = g.runs_de("**Objetivo geral:** fazer o *self-healing* dos localizadores.")
        self.assertEqual(runs, [("Objetivo geral:", True, False), (" fazer o ", False, False), ("self-healing", False, True),
                                (" dos localizadores.", False, False)])

    def test_fluxo(self):
        passos = g.ler_fluxo(g.ler_conteudo(CONTEUDO)["fluxo"].linhas)
        self.assertEqual(passos[1], ("2", "modelo", "O modelo diagnostica", "Escolhe a causa."))

    def test_palavras_do_resumo(self):
        self.assertEqual(g.contar_palavras("Testes de ponta a ponta (E2E) quebram em 66,3 s."), 10)


class TesteDocumento(unittest.TestCase):
    def test_dados_do_tcc(self):
        d = g.dados_do_tcc(TCC)
        self.assertEqual(d["autores"], ["Ana Lima", "Bruno Sá"])
        self.assertEqual(d["orientador"], "Prof. Me. Fulano de Tal")
        self.assertEqual(d["palavras_chave"], "teste; banner.")
        self.assertEqual(d["titulo"], "Um título de teste")

    def test_referencia_pelo_comeco(self):
        self.assertTrue(g.referencia(TCC, "LERCHER, A.").startswith("LERCHER, A.; GLOCK, J."))
        with self.assertRaises(g.ErroDeConteudo):
            g.referencia(TCC, "NINGUEM, X.")

    def test_numeros_conferidos_no_documento(self):
        self.assertEqual(g.numeros_sem_origem("Foram 31 de 36 casos, 73,62% de 1.065 quebras, em 66,3 s.", TCC), [])
        self.assertEqual(g.numeros_sem_origem("O agente levou 55,5 s em 2026, com o qwen2.5:7b.", TCC), ["55,5"])


class TesteMedida(unittest.TestCase):
    def test_texto_longo_quebra_em_mais_linhas(self):
        m = g.Medidor()
        curto = m.linhas([("Uma frase curta.", False, False)], 32, 37.7)
        longo = m.linhas([("Uma frase bem mais longa " * 12, False, False)], 32, 37.7)
        self.assertEqual(curto, 1)
        self.assertGreater(longo, 3)


class TesteFormas(unittest.TestCase):
    XML = ('<p:spTree><p:sp><p:nvSpPr><p:cNvPr id="4" name="Título"></p:cNvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="1" y="2"/>'
           '<a:ext cx="3" cy="4"/></a:xfrm></p:spPr><p:txBody><a:bodyPr anchor="ctr"><a:normAutofit/></a:bodyPr><a:lstStyle/>'
           '<a:p><a:r><a:rPr lang="en-US" sz="8000" b="1"><a:solidFill><a:srgbClr val="003068"/></a:solidFill></a:rPr><a:t>TÍTULO</a:t></a:r></a:p>'
           '</p:txBody></p:sp><p:sp><p:nvSpPr><p:cNvPr id="5" name="Sai"></p:cNvPr></p:nvSpPr></p:sp></p:spTree>')

    def test_estilo_do_modelo(self):
        self.assertEqual(g.estilo(self.XML, "Título"), {"sz": 80.0, "cor": "003068", "b": True, "i": False})

    def test_preencher_troca_texto_e_posicao(self):
        novo = g.preencher(self.XML, "Título", "<a:p><a:r><a:t>Novo</a:t></a:r></a:p>", y=10.0, h=7.0)
        self.assertIn("<a:t>Novo</a:t>", novo)
        self.assertNotIn("TÍTULO", novo)
        self.assertNotIn("normAutofit", novo)
        self.assertIn(f'y="{g.emu(10.0)}"', novo)
        self.assertIn(f'cy="{g.emu(7.0)}"', novo)

    def test_remover_forma(self):
        self.assertNotIn('name="Sai"', g.remover(self.XML, "Sai"))
        with self.assertRaises(g.ErroDeConteudo):
            g.remover(self.XML, "Não existe")


# ! Alteração de IA - Revisar: (02/12/2026) testes da margem de segurança de 2 cm: a conferência `textos_perto_da_borda` numa
# página montada à mão, medida também contra o tamanho real do slide do modelo, e, no pacote, nenhum texto a menos de 2 cm da
# borda (com qualquer altura de rodapé medida pelo PowerPoint) e a legenda do gráfico dentro da coluna da direita.
# ! Motivo: o guia do modelo do orientador pede textos a pelo menos 2 cm da borda; na entrega de 02/12/2026 o rodapé (herdado do
# modelo) estava a 0,9 cm da borda de baixo e a legenda do gráfico passava da coluna, a 1,5 cm da borda direita, sem nenhum teste
# notar; e o slide do modelo tem 118,8974 cm de altura, não os 118,9 do A0, o que deixava a 1,997 cm um rodapé posto "a 2 cm".
def caixa(slide: str, nome: str) -> tuple[float, ...]:
    m = re.search(r'name="' + re.escape(nome) + r'".*?<a:off x="(\d+)" y="(\d+)"/>\s*<a:ext cx="(\d+)" cy="(\d+)"/>', slide, flags=re.S)
    return tuple(int(v) / g.EMU_CM for v in m.groups())


class TesteMargem(unittest.TestCase):
    @staticmethod
    def sp(nome: str, x: float, y: float, w: float, h: float, texto: str | None) -> str:
        corpo = f"<p:txBody><a:bodyPr/><a:p><a:r><a:t>{texto}</a:t></a:r></a:p></p:txBody>" if texto is not None else ""
        return (f'<p:sp><p:nvSpPr><p:cNvPr id="9" name="{nome}"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{g.emu(x)}" y="{g.emu(y)}"/>'
                f'<a:ext cx="{g.emu(w)}" cy="{g.emu(h)}"/></a:xfrm></p:spPr>{corpo}</p:sp>')

    def test_so_texto_perto_da_borda_conta(self):
        slide = "<p:spTree>" + "".join([
            self.sp("Rodapé", 3.0, 116.7, 78.0, 1.3, "Apresentação Final"),       # termina a 0,9 cm da borda de baixo
            self.sp("Faixa", 0.0, 0.0, g.LARGURA_SLIDE, 6.0, None),            # fundo sem texto encostado na borda: não conta
            self.sp("Caixa vazia", 0.5, 0.5, 5.0, 1.0, " "),                    # sem texto visível: não conta
            self.sp("Legenda", 70.6, 78.1, 12.0, 1.1, "Pessoas"),               # termina a 1,5 cm da borda direita
            self.sp("No limite", 2.0, 20.0, g.LARGURA_SLIDE - 4.0, 2.0, "ok"),  # exatamente a 2 cm dos dois lados
        ]) + "</p:spTree>"
        self.assertEqual(g.textos_perto_da_borda(slide), ["Rodapé (0.9 cm)", "Legenda (1.5 cm)"])

    def test_tamanho_real_do_slide(self):
        # o modelo do orientador não tem 84,1 x 118,9 cm exatos; uma caixa a 2 cm da medida nominal fica a menos de 2 cm da real
        with zipfile.ZipFile(g.MODELO) as z:
            largura, altura = g.tamanho_do_slide(z.read("ppt/presentation.xml").decode("utf-8"))
        self.assertAlmostEqual(largura, 30275784 / g.EMU_CM)
        self.assertAlmostEqual(altura, 42803064 / g.EMU_CM)
        slide = "<p:spTree>" + self.sp("Rodapé", 3.0, 115.8, 78.0, 1.1, "Apresentação Final") + "</p:spTree>"
        self.assertEqual(g.textos_perto_da_borda(slide), [])
        self.assertEqual(g.textos_perto_da_borda(slide, tamanho=(largura, altura)), ["Rodapé (2.0 cm)"])


class TestePacote(unittest.TestCase):
    """Monta o banner de verdade, sem o PowerPoint, a partir do modelo e do texto do repositório."""

    @classmethod
    def setUpClass(cls):
        cls.pasta = tempfile.TemporaryDirectory()
        cls.saida = Path(cls.pasta.name) / "banner.pptx"
        cls.qr = Path(cls.pasta.name) / "qr.png"
        g.gerar_qr("https://github.com/EricDerre/TCC", cls.qr, exigir=False)
        if not cls.qr.exists():
            cls.qr = g.QR
        cls.relatorio = g.montar(g.MODELO, g.CONTEUDO, g.FONTE_TCC, cls.qr, cls.saida)
        with zipfile.ZipFile(cls.saida) as z:
            cls.slide = z.read("ppt/slides/slide1.xml").decode("utf-8")
            cls.rels = z.read("ppt/slides/_rels/slide1.xml.rels").decode("utf-8")
            cls.tamanho = g.tamanho_do_slide(z.read("ppt/presentation.xml").decode("utf-8"))
            cls.nomes = z.namelist()

    @classmethod
    def tearDownClass(cls):
        cls.pasta.cleanup()

    def test_xml_bem_formado(self):
        minidom.parseString(self.slide.encode("utf-8"))
        minidom.parseString(self.rels.encode("utf-8"))

    def test_nenhum_texto_de_exemplo(self):
        self.assertEqual(g.restos_do_modelo(self.slide), [])

    def test_nenhuma_fonte_abaixo_de_22_pt(self):
        tamanhos = [int(s) / 100 for s in re.findall(r'<a:(?:rPr|endParaRPr|defRPr)[^>]* sz="(\d+)"', self.slide)]
        self.assertTrue(tamanhos)
        self.assertGreaterEqual(min(tamanhos), 22)

    def test_qr_code_ligado_ao_slide(self):
        self.assertIn("ppt/media/qr-repositorio.png", self.nomes)
        self.assertIn('Target="../media/qr-repositorio.png"', self.rels)
        self.assertIn('name="QR Code - imagem"', self.slide)

    def test_resumo_e_numeros_conferidos(self):
        self.assertLessEqual(self.relatorio["resumo_palavras"], 100)
        self.assertEqual(self.relatorio["numeros_sem_origem"], [])

    def test_formas_dentro_do_slide(self):
        self.assertEqual(self.relatorio["formas_fora_do_slide"], [])

    def test_texto_em_portugues(self):
        self.assertNotIn('lang="en-US"', self.slide)

    def test_textos_a_pelo_menos_2_cm_da_borda(self):
        self.assertEqual(g.textos_perto_da_borda(self.slide, tamanho=self.tamanho), [])
        self.assertEqual(self.relatorio["textos_perto_da_borda"], [])

    def test_rodape_a_2_cm_com_qualquer_altura_medida(self):
        # na segunda passada a altura do rodapé vem do PowerPoint; nenhuma delas pode deixar a caixa abaixo da linha dos 2 cm
        for k in range(12):
            medida = 0.9 + k * 0.0123
            saida = Path(self.pasta.name) / f"rodape-{k}.pptx"
            rel = g.montar(g.MODELO, g.CONTEUDO, g.FONTE_TCC, self.qr, saida, alturas={"Rodapé": medida})
            self.assertEqual(rel["textos_perto_da_borda"], [], f"altura medida {medida:.4f} cm")

    def test_legenda_do_grafico_dentro_da_coluna(self):
        x, _, w, _ = caixa(self.slide, "Referências - título")    # o título das referências ocupa a coluna da direita inteira
        nomes = re.findall(r'name="(Gráfico - legenda [^"]*)"', self.slide)
        self.assertEqual(len(nomes), 4)
        for nome in nomes:
            xl, _, wl, _ = caixa(self.slide, nome)
            self.assertGreaterEqual(xl, x - 1e-3, nome)
            self.assertLessEqual(xl + wl, x + w + 1e-3, nome)


if __name__ == "__main__":
    unittest.main(verbosity=1)
