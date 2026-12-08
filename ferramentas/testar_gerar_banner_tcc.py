#!/usr/bin/env python3
# ! Alteração de IA - Revisar: testes novos (02/12/2026) de `gerar_banner_tcc.py`, o gerador do banner A0 da apresentação final do
# TCC: leitura do texto-fonte, negrito e itálico, dados lidos do documento do TCC, conta das palavras do resumo, conferência dos
# números contra o documento, quebra de linha estimada, troca e remoção de formas do modelo e o pacote .pptx montado sem o
# PowerPoint (XML bem formado, nenhum texto de exemplo, nenhuma fonte abaixo de 22 pt, QR Code ligado ao slide).
# ! Motivo: o banner vai impresso em A0 e é conferido pelo orientador pelo checklist da issue; sem os testes, uma mudança no
# gerador poderia deixar texto de exemplo do modelo, fonte abaixo de 22 pt ou número sem origem no documento sem ninguém notar.
# ! Alteração de IA - Revisar: (04/12/2026) testes do QR Code de avaliação da banca: o leitor próprio (`ler_qr.py`) lê a imagem do
# orientador, não lê nada numa imagem sem QR Code nem num QR Code com um módulo trocado e acha o QR Code dentro do PDF; no pacote
# montado, o QR Code é a imagem do orientador, com 12 cm de lado, na posição do banner entregue em 04/12/2026, com a legenda
# "Avaliação da Banca" e sem sobra do QR Code do repositório; a geração falha quando o QR Code não abre o endereço do texto-fonte
# ou tem menos de 12 cm; e o banner guardado no repositório (.pptx e PDF) abre o link de avaliação.
# ! Motivo: na issue #102 (03/12/2026) o orientador pediu esse QR Code, com no mínimo 12 x 12 cm; a troca foi feita à mão no .pptx
# entregue, e o gerador, que ainda punha o QR Code do repositório com 8,8 cm, desfaria a troca na próxima geração sem nenhum teste
# notar. A leitura de volta dependia do pyzbar, que não está mais na máquina, e a geração passava sem ler o QR Code.
# Uso: python ferramentas/testar_gerar_banner_tcc.py
"""Testes de gerar_banner_tcc.py."""
from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
import zipfile
import zlib
from pathlib import Path
from xml.dom import minidom

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_banner_tcc as g  # noqa: E402
import ler_qr  # noqa: E402

# ! Alteração de IA - Revisar: (04/12/2026) endereços e imagem usados nos testes do QR Code.
# ! Motivo: o link de avaliação é o que o orientador deu na issue #102 e o que a imagem dele abre; o do repositório é o que o
# banner deixou de levar, e serve para provar que a geração falha quando o texto-fonte e a imagem não batem.
AVALIACAO = "https://asyncsoftware.com.br/a/hFHAFEdE3zjE4EklvN3LlQ"
REPOSITORIO = "https://github.com/EricDerre/TCC"
QR_DO_ORIENTADOR = g.PASTA / "QRCode_Avaliacao_Squad-24.png"   # cópia de TCC/Entrega_Banner_TCC/ do clone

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


# ! Alteração de IA - Revisar: (04/12/2026) testes do leitor de QR Code próprio (`ler_qr.py`), com a imagem real do orientador.
# ! Motivo: a conferência do banner passa a depender desse leitor; se ele lesse errado ou "achasse" texto onde não há QR Code, o
# banner podia sair com um QR Code que não abre o link de avaliação sem a geração falhar.
def pdf_com_imagens(*imagens: Image.Image) -> bytes:
    """PDF mínimo com cada imagem num objeto igual ao que o PowerPoint grava no banner: dicionário numa linha, FlateDecode,
    comprimento direto e `stream` depois de CR LF (o QR Code em cinza de 1 bit; a logo, em RGB de 8 bits)."""
    partes = [b"%PDF-1.7\r\n%\xb5\xb5\xb5\xb5\r\n"]
    for k, im in enumerate(imagens, start=1):
        cor, bits = {"1": (b"DeviceGray", 1), "L": (b"DeviceGray", 8), "RGB": (b"DeviceRGB", 8)}[im.mode]
        dados = zlib.compress(im.tobytes())
        partes.append(b"%d 0 obj\r\n<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/%s/BitsPerComponent %d"
                      b"/Interpolate false/Filter/FlateDecode/Length %d>>\r\nstream\r\n" % (k, im.width, im.height, cor, bits, len(dados))
                      + dados + b"\r\nendstream\r\nendobj\r\n")
    partes.append(b"trailer\r\n<<>>\r\n%%EOF\r\n")
    return b"".join(partes)


class TesteLeituraDoQr(unittest.TestCase):
    def test_le_a_imagem_do_orientador(self):
        self.assertEqual(ler_qr.ler_imagem(QR_DO_ORIENTADOR), [AVALIACAO])
        self.assertEqual(ler_qr.ler_imagem(QR_DO_ORIENTADOR.read_bytes()), [AVALIACAO])

    def test_imagem_sem_qr_code_nao_le_nada(self):
        self.assertEqual(ler_qr.ler_imagem(Image.new("1", (300, 300), 1)), [])
        self.assertEqual(ler_qr.ler_imagem(Image.new("RGB", (120, 45), (0, 48, 104))), [])   # um bloco da cor da logo

    def test_qr_code_com_um_modulo_trocado_nao_e_lido(self):
        # o símbolo do orientador tem 37 x 37 módulos de 23 px, depois de 92 px de margem: o módulo da linha 20, coluna 20
        # (pixels 552 a 574) é de dados; com ele trocado, o texto não confere com os blocos de correção e nada é devolvido
        im = Image.open(QR_DO_ORIENTADOR).convert("L")
        im.paste(255 - im.getpixel((563, 563)), (552, 552, 575, 575))
        self.assertEqual(ler_qr.ler_imagem(im), [])

    def test_tabela_de_caracteres_declarada(self):
        # um segmento ECI declara a tabela dos bytes seguintes: 26 é UTF-8, e o travessão vem em três bytes (E2 80 94); 23 é a
        # Windows-1252, em que o travessão é o byte 97 e que o leitor não conhece: ele se recusa a ler, em vez de devolver o byte
        # como outro caractere (em UTF-8 ou Latin-1, 97 não é o travessão)
        def palavras(bits: str) -> list[int]:
            bits += "0" * (-len(bits) % 8)
            return [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]

        utf8 = palavras("0111" + "00011010" + "0100" + "00000011" + "11100010" + "10000000" + "10010100" + "0000")
        self.assertEqual(ler_qr._decodificar(utf8, 1), "—")
        windows = palavras("0111" + "00010111" + "0100" + "00000001" + "10010111" + "0000")
        with self.assertRaises(ler_qr.ErroDeLeitura):
            ler_qr._decodificar(windows, 1)

    def test_le_o_qr_code_dentro_do_pdf(self):
        logo = Image.new("RGB", (120, 45), (0, 48, 104))
        pdf = pdf_com_imagens(logo, Image.open(QR_DO_ORIENTADOR))
        self.assertEqual(ler_qr.ler_pdf(pdf), [AVALIACAO])
        self.assertEqual(ler_qr.ler_pdf(pdf_com_imagens(logo)), [])


# ! Alteração de IA - Revisar: (04/12/2026) testes da conferência do QR Code do banner (`conferir_qr`): o lado mínimo de 12 cm,
# lido da forma no slide, e a leitura de volta da imagem, comparada com o endereço do texto-fonte.
# ! Motivo: são as duas exigências do orientador na issue #102; antes o lado era calculado pelo espaço acima do rodapé (8,8 cm) e a
# leitura de volta, sem o pyzbar, não reprovava nada.
def pic(nome: str, x: float, y: float, w: float, h: float) -> str:
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="190" name="{nome}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="rIdQR"/>'
            f'</p:blipFill><p:spPr><a:xfrm><a:off x="{g.emu(x)}" y="{g.emu(y)}"/><a:ext cx="{g.emu(w)}" cy="{g.emu(h)}"/></a:xfrm>'
            f'</p:spPr></p:pic>')


class TesteConferenciaDoQr(unittest.TestCase):
    def test_qr_code_de_12_cm_que_abre_o_link(self):
        slide = "<p:spTree>" + pic("QR Code - imagem", 69.965, 100.979, 12.0, 12.0) + "</p:spTree>"
        r = g.conferir_qr(slide, QR_DO_ORIENTADOR.read_bytes(), AVALIACAO)
        self.assertEqual(r["falhas"], [])
        self.assertAlmostEqual(r["lado_cm"], 12.0)
        self.assertEqual(r["lido"], [AVALIACAO])

    def test_qr_code_abaixo_de_12_cm_falha(self):
        for w, h in ((11.9, 11.9), (12.0, 11.9)):      # vale o lado menor
            slide = "<p:spTree>" + pic("QR Code - imagem", 69.965, 100.979, w, h) + "</p:spTree>"
            r = g.conferir_qr(slide, QR_DO_ORIENTADOR.read_bytes(), AVALIACAO)
            self.assertAlmostEqual(r["lado_cm"], 11.9)
            self.assertEqual(len(r["falhas"]), 1, r["falhas"])
            self.assertIn("11.9", r["falhas"][0])

    def test_qr_code_que_abre_outro_endereco_falha(self):
        slide = "<p:spTree>" + pic("QR Code - imagem", 69.965, 100.979, 12.0, 12.0) + "</p:spTree>"
        r = g.conferir_qr(slide, QR_DO_ORIENTADOR.read_bytes(), REPOSITORIO)
        self.assertEqual(len(r["falhas"]), 1, r["falhas"])
        self.assertIn(REPOSITORIO, r["falhas"][0])

    def test_banner_sem_o_qr_code_falha(self):
        r = g.conferir_qr("<p:spTree></p:spTree>", None, AVALIACAO)
        self.assertIsNone(r["lado_cm"])
        self.assertEqual(r["lido"], [])
        self.assertEqual(len(r["falhas"]), 2, r["falhas"])


def midia_da_forma(z: zipfile.ZipFile, slide: str, nome: str) -> bytes:
    """Os bytes da imagem que a forma `nome` mostra, pelo r:embed dela e pelo rels do slide."""
    rid = re.search(r'name="' + re.escape(nome) + r'".*?r:embed="([^"]+)"', slide, flags=re.S).group(1)
    rels = z.read("ppt/slides/_rels/slide1.xml.rels").decode("utf-8")
    alvo = re.search(r'Id="' + re.escape(rid) + r'"[^>]*Target="\.\./media/([^"]+)"', rels).group(1)
    return z.read("ppt/media/" + alvo)


class TestePacote(unittest.TestCase):
    """Monta o banner de verdade, sem o PowerPoint, a partir do modelo e do texto do repositório."""

    @classmethod
    def setUpClass(cls):
        cls.pasta = tempfile.TemporaryDirectory()
        cls.saida = Path(cls.pasta.name) / "banner.pptx"
        # ! Alteração de IA - Revisar: (04/12/2026) o pacote é montado com o QR Code do próprio gerador (`g.QR`), sem gerar outro.
        # ! Motivo: antes o teste gerava, pelo segno, um QR Code do repositório; o banner passou a levar a imagem do orientador.
        cls.qr = g.QR
        cls.relatorio = g.montar(g.MODELO, g.CONTEUDO, g.FONTE_TCC, cls.qr, cls.saida)
        with zipfile.ZipFile(cls.saida) as z:
            cls.slide = z.read("ppt/slides/slide1.xml").decode("utf-8")
            cls.rels = z.read("ppt/slides/_rels/slide1.xml.rels").decode("utf-8")
            cls.tamanho = g.tamanho_do_slide(z.read("ppt/presentation.xml").decode("utf-8"))
            cls.nomes = z.namelist()
            cls.midia_do_qr = midia_da_forma(z, cls.slide, "QR Code - imagem")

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

    # ! Alteração de IA - Revisar: (04/12/2026) o QR Code do pacote passa a ser conferido pela imagem que a forma mostra (a do
    # orientador, que abre o link de avaliação), pela posição e pelo lado do banner entregue e pela legenda; nenhum texto do slide
    # pode citar o repositório.
    # ! Motivo: o teste antigo só via o arquivo `qr-repositorio.png` ligado ao slide; uma volta ao QR Code do repositório, ou ao
    # cálculo antigo (8,8 cm em y = 104,4 cm), passaria. Os valores esperados são os do .pptx entregue em 04/12/2026 (commit
    # 795d3e1 do clone), medidos em cm a partir das coordenadas dele.
    def test_qr_code_do_orientador_no_banner(self):
        self.assertEqual(self.midia_do_qr, QR_DO_ORIENTADOR.read_bytes())
        self.assertEqual(ler_qr.ler_imagem(self.midia_do_qr), [AVALIACAO])
        self.assertNotIn("github.com/EricDerre", self.slide)

    def test_qr_code_na_posicao_do_banner_entregue(self):
        for nome, esperado in (("QR Code - imagem", (69.965, 100.979, 12.0, 12.0)),
                               ("QR Code - legenda", (70.117, 113.296, 11.697, 1.963))):
            for valor, alvo, eixo in zip(caixa(self.slide, nome), esperado, "xywh"):
                self.assertAlmostEqual(valor, alvo, delta=0.01, msg=f"{nome}, {eixo}")

    def test_legenda_do_qr_code(self):
        corpo = g._exigir(self.slide, "QR Code - legenda").group(0)
        paragrafos = ["".join(re.findall(r"<a:t>(.*?)</a:t>", p)) for p in re.findall(r"<a:p>.*?</a:p>", corpo, flags=re.S)]
        self.assertEqual(paragrafos, ["Avaliação da Banca"])
        self.assertEqual(re.findall(r'<a:rPr[^>]* sz="(\d+)" b="(\d)"', corpo), [("2200", "1")])

    def test_conferencia_do_qr_no_relatorio(self):
        self.assertEqual(self.relatorio["qr"]["falhas"], [])
        self.assertGreaterEqual(self.relatorio["qr"]["lado_cm"], 12.0)

    def test_conferencia_do_pptx_acha_a_imagem_pela_forma(self):
        # a mesma conferência que roda no .pptx final, depois do PowerPoint: a imagem é achada pela forma, não pelo nome do arquivo
        qr = g.conferir_pptx(self.saida, AVALIACAO)["qr"]
        self.assertEqual(qr["falhas"], [])
        self.assertEqual(qr["lido"], [AVALIACAO])
        self.assertEqual(len(g.conferir_pptx(self.saida, REPOSITORIO)["qr"]["falhas"]), 1)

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


# ! Alteração de IA - Revisar: (04/12/2026) testes da geração inteira, sem o PowerPoint: com o texto-fonte do repositório ela passa
# e lê o link de avaliação; com o endereço do texto-fonte trocado pelo do repositório, ela falha.
# ! Motivo: um QR Code que não abre o endereço da seção `qr` do texto-fonte tem de reprovar a geração, porque só a banca notaria o
# erro, na apresentação; antes, sem o pyzbar, `conferir_qr` devolvia "sem leitor" e a geração terminava com "tudo ok" sem ter lido
# o QR Code.
class TesteGeracao(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.dir = Path(self.pasta.name)

    def gerar(self, *extra: str) -> tuple[int, dict]:
        registro = self.dir / "registro.json"
        with contextlib.redirect_stdout(io.StringIO()):
            codigo = g.main(["--saida", str(self.dir / "banner.pptx"), "--registro", str(registro), *extra])
        return codigo, json.loads(registro.read_text(encoding="utf-8"))

    def test_gera_sem_falhas_com_o_texto_do_repositorio(self):
        codigo, registro = self.gerar()
        self.assertEqual(registro["falhas"], [])
        self.assertEqual(codigo, 0)
        self.assertEqual(registro.get("qr", {}).get("lido"), [AVALIACAO])

    def test_falha_quando_o_qr_code_nao_abre_o_endereco_do_texto(self):
        texto = re.sub(r"(## qr\n\n)\S+", lambda m: m.group(1) + REPOSITORIO, g.CONTEUDO.read_text(encoding="utf-8"), count=1)
        conteudo = self.dir / "banner-tcc.md"
        conteudo.write_text(texto, encoding="utf-8")
        codigo, registro = self.gerar("--conteudo", str(conteudo))
        self.assertEqual(codigo, 1)
        self.assertTrue(any(REPOSITORIO in f for f in registro["falhas"]), registro["falhas"])


# ! Alteração de IA - Revisar: (04/12/2026) o banner guardado no repositório (`Documentacao/banner/Banner_TCC_Squad-24.pptx` e o
# PDF ao lado) tem o QR Code de pelo menos 12 cm e abre o link de avaliação, lido também de dentro do PDF.
# ! Motivo: o gerador grava esses dois arquivos mesmo quando alguma conferência falha; o PDF é o que vai para a impressão em A0, e
# o .pptx de 02/12/2026 ainda levava o QR Code do repositório, com 8,8 cm.
class TesteBannerDoRepositorio(unittest.TestCase):
    def test_pptx_abre_o_link_de_avaliacao(self):
        with zipfile.ZipFile(g.SAIDA) as z:
            slide = z.read("ppt/slides/slide1.xml").decode("utf-8")
            midia = midia_da_forma(z, slide, "QR Code - imagem")
        _, _, w, h = caixa(slide, "QR Code - imagem")
        self.assertGreaterEqual(min(w, h), 12.0 - 1e-6)
        self.assertEqual(ler_qr.ler_imagem(midia), [AVALIACAO])
        # o arquivo salvo pelo PowerPoint renomeia a imagem (image2.png) e a liga por outro rId; a conferência acha do mesmo jeito
        self.assertEqual(g.conferir_pptx(g.SAIDA, AVALIACAO)["qr"]["falhas"], [])

    def test_pdf_abre_o_link_de_avaliacao(self):
        self.assertEqual(ler_qr.ler_pdf(g.SAIDA.with_suffix(".pdf")), [AVALIACAO])
        self.assertEqual(g.conferir_pdf(g.SAIDA.with_suffix(".pdf"))["qr_lido"], [AVALIACAO])


if __name__ == "__main__":
    unittest.main(verbosity=1)
