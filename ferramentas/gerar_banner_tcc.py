#!/usr/bin/env python3
# ! Alteração de IA - Revisar: script novo (02/12/2026) que gera o banner A0 da apresentação final do TCC (squad 24). Abre o modelo do
# orientador (`Documentacao/banner/Modelo_Banner_TCC_A0.pptx`), preenche os textos a partir de `Documentacao/banner/banner-tcc.md` e
# do bloco Dados e das referências do documento do TCC, desenha com formas do PowerPoint o fluxo do agente e o gráfico do agente
# contra as pessoas (dados de `fase5/medicao.json`, pelo `coletar()` de `gerar_figuras_documentos.py`), põe o QR Code de avaliação
# da banca, confere os números, o tamanho mínimo das fontes e o texto de exemplo esquecido, e, pelo PowerPoint (COM), apaga a
# página do guia, mede se algum texto transborda da caixa e exporta o PDF em A0.
# ! Motivo: a issue do banner, no repositório da disciplina, pede o .pptx editável e o PDF até 04/12/2026, sem texto abaixo de 22 pt,
# com resumo de até 100 palavras e imagens a 150 dpi; as figuras do documento, feitas para A4, ficariam com rótulos de cerca de 12 pt
# no banner, e o Eric escolheu (02/12/2026) desenhar as duas figuras com formas nativas, editáveis, e o QR Code para
# github.com/EricDerre/TCC. Cada número do texto do banner é conferido contra a versão 8 do TCC, para nenhum ser digitado sem origem.
# ! Alteração de IA - Revisar: (04/12/2026) o QR Code passa a ser a imagem de avaliação da banca enviada pelo orientador
# (`Documentacao/banner/QRCode_Avaliacao_Squad-24.png`), com 12 cm de lado e a legenda "Avaliação da Banca", na posição do banner
# entregue em 04/12/2026; a leitura de volta passa a ser feita por `ler_qr.py`, sem pacote de fora, no QR Code do .pptx montado,
# no do .pptx final e no do PDF, e reprova a geração, assim como um QR Code com menos de 12 cm; a opção --gerar-qr sai.
# ! Motivo: na issue #102 (03/12/2026) o orientador pediu esse QR Code, com no mínimo 12 x 12 cm, e a troca foi feita à mão no
# .pptx entregue (decisão 209); o gerador ainda punha o QR Code do repositório com 8,8 cm e desfaria a troca na próxima geração.
# A leitura de volta dependia do pyzbar, baixado numa pasta temporária em 02/12/2026 e que não está mais na máquina: sem ele, a
# geração terminava com "tudo ok" sem ter lido o QR Code.
"""Gera o banner A0 do TCC a partir do modelo do orientador.

Uso (na raiz do repositório, com o Python da venv do projeto):
    python ferramentas/gerar_banner_tcc.py                 # monta o .pptx e confere, sem o PowerPoint
    python ferramentas/gerar_banner_tcc.py --pdf           # e, pelo PowerPoint, apaga o guia, mede o texto e exporta o PDF
    python ferramentas/gerar_banner_tcc.py --pdf --copiar-para ..\\squad-24-projeto\\TCC\\Entrega_Banner_TCC
O QR Code é a imagem enviada pelo orientador (`Documentacao/banner/QRCode_Avaliacao_Squad-24.png`), lida de volta por `ler_qr.py`:
a geração falha se ele não abrir o endereço da seção `qr` do texto-fonte ou tiver menos de 12 cm de lado.
Saída: `Documentacao/banner/Banner_TCC_Squad-24.pptx` (e `.pdf`) e o registro da conferência em
`Documentacao/memorial/5-metodo-e-ferramental/dados/conferencia-banner-tcc.json`.
"""
from __future__ import annotations

import argparse
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

# ! Alteração de IA - Revisar: (04/12/2026) o leitor de QR Code próprio (`ler_qr.py`, na mesma pasta) entra no lugar do pyzbar.
# ! Motivo: rodando com `python -I`, a pasta do script não entra no caminho de importação; sem esta linha, `import ler_qr` falha.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ler_qr  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "Documentacao" / "banner"
MODELO = PASTA / "Modelo_Banner_TCC_A0.pptx"
CONTEUDO = PASTA / "banner-tcc.md"
# ! Alteração de IA - Revisar: (04/12/2026) o QR Code passa a ser a imagem do orientador, e o desenho dele segue o banner entregue
# em 04/12/2026: 12 cm de lado, o topo em y = 100,979 cm e a legenda 0,317 cm abaixo (y = 113,296 cm), centrado na caixa da legenda
# do modelo (x = 69,965 cm).
# ! Motivo: o orientador pediu na issue #102 o QR Code de avaliação com no mínimo 12 x 12 cm; a posição foi escolhida à mão no
# .pptx entregue, para caber acima do rodapé sem tocar o texto das referências, e o gerador a repete para não desfazer a entrega.
QR = PASTA / "QRCode_Avaliacao_Squad-24.png"
QR_LADO = 12.0               # cm, o lado desenhado
QR_LADO_MINIMO = 12.0        # cm, o mínimo pedido pelo orientador; abaixo disso a geração falha
QR_Y = 100.979               # cm, o topo do QR Code no banner entregue
QR_VAO_LEGENDA = 0.317       # cm entre o QR Code e a legenda, no banner entregue
SAIDA = PASTA / "Banner_TCC_Squad-24.pptx"
FONTE_TCC = RAIZ / "Documentacao" / "TCC - ABNT 14724 - V1.md"
EXPERIMENTOS = RAIZ / "Programacao" / "AgenteCore" / "experimentos"
REGISTRO = RAIZ / "Documentacao" / "memorial" / "5-metodo-e-ferramental" / "dados" / "conferencia-banner-tcc.json"
FONTES = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
PASTA_TEMPORARIA = Path.home() / "Documents" / "_tcc_tmp_banner"

EMU_CM = 360000
LARGURA_SLIDE, ALTURA_SLIDE = 84.1, 118.9
FATOR_LINHA = 1.2            # altura de uma linha de Arial em espaçamento simples, em múltiplos do corpo
FONTE_MINIMA = 22.0          # pt, regra da issue do banner
FOLGA_MEDIDA = 0.2           # cm somados à altura que o PowerPoint mediu, na segunda passada
# ! Alteração de IA - Revisar: (02/12/2026) margem de segurança de 2 cm, conferida em todo texto do slide por `textos_perto_da_borda`.
# ! Motivo: o guia do modelo do orientador pede "mantenha textos a pelo menos 2 cm da borda"; na entrega de 02/12/2026 o rodapé do
# modelo ficava a 0,9 cm da borda de baixo e a legenda do gráfico a 1,5 cm da borda direita, e nenhuma conferência do gerador via isso.
MARGEM_SEGURANCA = 2.0       # cm, guia do modelo do orientador
# cores do modelo do orientador
AZUL, VERDE, TINTA, MUDO, CLARO, BRANCO = "003068", "009C81", "1F2937", "5B6475", "EEF3F8", "FFFFFF"
CINZA, BORDA_CINZA, GRADE, PESSOAS = "F3F4F6", "9CA3AF", "E5E7EB", "6B7F99"
TEXTO_DE_EXEMPLO = ["[NOME DO CURSO]", "TÍTULO DO TRABALHO", "Subtítulo do trabalho", "Nome Completo do Aluno", "Nome do Orientador",
                    "Escreva aqui", "palavra 1", "Contextualize o tema", "descreva em uma frase", "Objetivo específico",
                    "Tipo de pesquisa e abordagem", "Etapas do desenvolvimento", "Forma de validação", "Tecnologia 1", "Tecnologia 2",
                    "Tecnologia 3", "Tecnologia 4", "Insira aqui", "Insira um gráfico", "Arquitetura da solução", "Descrição do resultado",
                    "indicador de desempenho", "testes ou usuários avaliados", "tempo de resposta médio", "Retome o objetivo geral",
                    "SOBRENOME, Nome", "INSTITUIÇÃO. Título", "Repositório / demonstração", "(AUTOR, ano)"]
TEXTO_DE_EXEMPLO_EXATO = ["00%", "000", "0,0 s", "QR Code"]
FORMAS_QUE_SAEM = ["Solução - imagem", "Solução - imagem - instrução", "Resultados - imagem", "Resultados - imagem - instrução",
                   "QR Code", "QR Code - instrução"]


class ErroDeConteudo(Exception):
    """O texto-fonte, o documento ou o modelo não têm o que o banner precisa."""


def emu(cm: float) -> int:
    return int(round(cm * EMU_CM))


def esc(texto: str) -> str:
    return html.escape(texto, quote=False)


def esc_attr(texto: str) -> str:
    return html.escape(texto, quote=True)


# ---------------------------------------------------------------------------------------------- texto-fonte

@dataclass
class Secao:
    paragrafos: list[str] = field(default_factory=list)
    itens: list[str] = field(default_factory=list)
    linhas: list[str] = field(default_factory=list)


def ler_conteudo(texto: str) -> dict[str, Secao]:
    """Seções `## nome` do texto-fonte, sem os comentários HTML: cada linha é um parágrafo, e a que começa por `- ` é item."""
    texto = re.sub(r"<!--.*?-->", "", texto, flags=re.S)
    secoes: dict[str, Secao] = {}
    atual: Secao | None = None
    for linha in texto.split("\n"):
        m = re.match(r"^##\s+(.+?)\s*$", linha)
        if m:
            atual = secoes.setdefault(m.group(1).strip(), Secao())
            continue
        l = linha.strip()
        if atual is None or not l:
            continue
        atual.linhas.append(l)
        if l.startswith("- "):
            atual.itens.append(l[2:].strip())
        else:
            atual.paragrafos.append(l)
    return secoes


def runs_de(texto: str) -> list[tuple[str, bool, bool]]:
    """`**negrito**` e `*itálico*` viram pedaços (texto, negrito, itálico)."""
    saida = []
    for m in re.finditer(r"\*\*(.+?)\*\*|\*(.+?)\*|([^*]+)", texto):
        if m.group(1) is not None:
            saida.append((m.group(1), True, False))
        elif m.group(2) is not None:
            saida.append((m.group(2), False, True))
        else:
            saida.append((m.group(3), False, False))
    return saida


def ler_fluxo(linhas: list[str]) -> list[tuple[str, ...]]:
    return [tuple(c.strip() for c in l.split("|")) for l in linhas]


def contar_palavras(texto: str) -> int:
    return len(re.sub(r"\*", "", texto).split())


# ---------------------------------------------------------------------------------------------- documento do TCC

def visivel(md: str) -> str:
    return re.sub(r"<!--.*?-->", "", md, flags=re.S)


def dados_do_tcc(md: str) -> dict:
    v = visivel(md)

    def campo(nome: str) -> str:
        m = re.search(rf"^- \*\*{re.escape(nome)}:\*\* (.+)$", v, flags=re.M)
        if not m:
            raise ErroDeConteudo(f"o bloco Dados do TCC não tem o campo {nome}")
        return m.group(1).strip()

    pc = re.search(r"^Palavras-chave:\s*(.+)$", v, flags=re.M)
    if not pc:
        raise ErroDeConteudo("o TCC não tem a linha Palavras-chave")
    return {"titulo": campo("Título"), "subtitulo": campo("Subtítulo"),
            "autores": [a.strip() for a in campo("Autores").split("|") if a.strip()],
            "orientador": re.sub(r"^(?:Orientador(?:\(a\))?:\s*)+", "", campo("Orientador")),
            "palavras_chave": pc.group(1).strip()}


def referencia(md: str, comeco: str) -> str:
    v = visivel(md)
    i, j = v.find("# REFERÊNCIAS"), v.find("# GLOSSÁRIO")
    bloco = v[i:j if j > i else len(v)]
    achadas = [l.strip() for l in bloco.split("\n") if l.strip().startswith(comeco)]
    if len(achadas) != 1:
        raise ErroDeConteudo(f"a referência que começa por {comeco!r} aparece {len(achadas)} vezes no TCC")
    return achadas[0]


_SEM_NUMERO = [r"qwen2\.5(?::\d+b)?", r"Qwen2\.5 \d+B", r"\bE2E\b", r"\b\d+B\b", r"(?<![\d,.])(?:19|20)\d\d(?!\d|,\d)",
               r"Figura \d+", r"\b\d\.\s", r"^\d+\s"]


def numeros_do_texto(texto: str) -> list[str]:
    t = re.sub(r"\*", "", texto)
    for p in _SEM_NUMERO:
        t = re.sub(p, " ", t, flags=re.M)
    achados = re.findall(r"\b\d+ d[eo]s? \d+\b", t)
    t2 = re.sub(r"\b\d+ d[eo]s? \d+\b", " ", t)
    for m in re.finditer(r"(?<![\w.,])\d{1,3}(?:\.\d{3})+(?:,\d+)?%?|(?<![\w.,])\d+(?:,\d+)?%?", t2):
        tok = m.group(0)
        if "," in tok or "." in tok or "%" in tok or int(re.sub(r"\D", "", tok)) >= 10:
            achados.append(tok)
    return achados


def numeros_sem_origem(texto: str, md_tcc: str) -> list[str]:
    """Números do banner que não aparecem no texto visível do TCC (31 de 36 vale também como 31 dos 36)."""
    v = visivel(md_tcc)
    faltam = []
    for n in numeros_do_texto(texto):
        m = re.fullmatch(r"(\d+) d[eo]s? (\d+)", n)
        padrao = rf"(?<![\d,.]){m.group(1)} d[eo]s? {m.group(2)}(?!\d)" if m else rf"(?<![\d,.]){re.escape(n)}(?![\d])"
        if not re.search(padrao, v) and n not in faltam:
            faltam.append(n)
    return faltam


# ---------------------------------------------------------------------------------------------- medida do texto

class Medidor:
    """Estima quantas linhas um texto ocupa numa caixa, pela largura real dos caracteres do Arial (o PowerPoint confere depois)."""

    ARQUIVOS = {(False, False): "arial.ttf", (True, False): "arialbd.ttf", (False, True): "ariali.ttf", (True, True): "arialbi.ttf"}

    def __init__(self, pasta: Path = FONTES):
        from PIL import ImageFont
        self._f = {k: ImageFont.truetype(str(pasta / v), 200) for k, v in self.ARQUIVOS.items()}

    def largura(self, texto: str, pt: float, b: bool = False, i: bool = False) -> float:
        return self._f[(b, i)].getlength(texto) / 200 * pt / 72 * 2.54

    def linhas(self, runs: list[tuple[str, bool, bool]], pt: float, largura_cm: float) -> int:
        # o PowerPoint quebra a linha um pouco antes da largura medida aqui: a folga evita a linha a mais que a estimativa não vê
        largura_cm -= max(0.25, 0.015 * largura_cm)
        n, atual = 1, 0.0
        for texto, b, i in runs:
            for pedaco in re.findall(r"[^ \t\n]+|[ \t\n]+", texto):
                w = self.largura(pedaco, pt, b, i)
                if pedaco.isspace():
                    atual += w
                elif atual > 0 and atual + w > largura_cm:
                    n, atual = n + 1, w
                else:
                    atual += w
        return n

    @staticmethod
    def linha_cm(pt: float) -> float:
        return pt * FATOR_LINHA / 72 * 2.54

    def altura(self, paragrafos: list[tuple[list, float, float, float]], largura_cm: float) -> float:
        """paragrafos: (runs, corpo em pt, recuo em cm, espaço depois em pt)."""
        total = 0.0
        for runs, pt, recuo, depois in paragrafos:
            total += self.linhas(runs, pt, largura_cm - recuo) * self.linha_cm(pt) + depois / 72 * 2.54
        return total


# ---------------------------------------------------------------------------------------------- formas do modelo

def _forma(xml: str, nome: str) -> re.Match | None:
    padrao = r'<p:(sp|pic)>(?:(?!</p:\1>).)*?<p:cNvPr id="\d+" name="' + re.escape(esc_attr(nome)) + r'"[^>]*>.*?</p:\1>'
    return re.search(padrao, xml, flags=re.S)


def _exigir(xml: str, nome: str) -> re.Match:
    m = _forma(xml, nome)
    if not m:
        raise ErroDeConteudo(f"o modelo não tem a forma {nome!r}")
    return m


def estilo(xml: str, nome: str, k: int = 0) -> dict:
    """Corpo, cor, negrito e itálico do k-ésimo pedaço de texto da forma no modelo."""
    corpo = _exigir(xml, nome).group(0)
    rprs = re.findall(r"<a:rPr([^>]*)>(.*?)</a:rPr>", corpo, flags=re.S)
    attrs, dentro = rprs[k]
    sz = re.search(r'sz="(\d+)"', attrs)
    cor = re.search(r'<a:srgbClr val="([0-9A-Fa-f]{6})"', dentro)
    return {"sz": int(sz.group(1)) / 100 if sz else None, "cor": cor.group(1).upper() if cor else TINTA,
            "b": ' b="1"' in attrs, "i": ' i="1"' in attrs}


def preencher(xml: str, nome: str, paragrafos: str | None = None, *, x: float | None = None, y: float | None = None,
              w: float | None = None, h: float | None = None) -> str:
    m = _exigir(xml, nome)
    corpo = m.group(0)
    if paragrafos is not None:
        corpo = re.sub(r"(<p:txBody>.*?<a:lstStyle/>).*?(</p:txBody>)", lambda k: k.group(1) + paragrafos + k.group(2), corpo, count=1, flags=re.S)
        corpo = re.sub(r"<a:bodyPr([^>]*?)/>", r"<a:bodyPr\1><a:noAutofit/></a:bodyPr>", corpo, count=1)
        corpo = re.sub(r"<a:bodyPr([^>]*)>.*?</a:bodyPr>", r"<a:bodyPr\1><a:noAutofit/></a:bodyPr>", corpo, count=1, flags=re.S)
    off = re.search(r'<a:off x="(\d+)" y="(\d+)"/>', corpo)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"/>', corpo)
    if off and (x is not None or y is not None):
        nx = emu(x) if x is not None else int(off.group(1))
        ny = emu(y) if y is not None else int(off.group(2))
        corpo = corpo.replace(off.group(0), f'<a:off x="{nx}" y="{ny}"/>', 1)
    if ext and (w is not None or h is not None):
        nw = emu(w) if w is not None else int(ext.group(1))
        nh = emu(h) if h is not None else int(ext.group(2))
        corpo = corpo.replace(ext.group(0), f'<a:ext cx="{nw}" cy="{nh}"/>', 1)
    return xml[:m.start()] + corpo + xml[m.end():]


def trocar_textos(xml: str, nome: str, textos: list[str | None]) -> str:
    """Troca, em ordem, o conteúdo dos <a:t> da forma; None deixa o texto do modelo."""
    m = _exigir(xml, nome)
    pedacos = iter(textos)

    def um(k: re.Match) -> str:
        novo = next(pedacos, None)
        return k.group(0) if novo is None else f"<a:t>{esc(novo)}</a:t>"

    corpo = re.sub(r"<a:t>(.*?)</a:t>", um, m.group(0), flags=re.S)
    return xml[:m.start()] + corpo + xml[m.end():]


def remover(xml: str, nome: str) -> str:
    m = _exigir(xml, nome)
    return xml[:m.start()] + xml[m.end():]


def texto_da_forma(xml: str, nome: str) -> str:
    return "".join(html.unescape(t) for t in re.findall(r"<a:t>(.*?)</a:t>", _exigir(xml, nome).group(0), flags=re.S))


# ! Alteração de IA - Revisar: (04/12/2026) função nova: posição e tamanho (cm) de uma forma do slide.
# ! Motivo: o QR Code passa a ser centrado na caixa da legenda do modelo, e a conferência do lado mínimo lê o tamanho da forma.
def caixa_da_forma(xml: str, nome: str) -> tuple[float, float, float, float]:
    corpo = _exigir(xml, nome).group(0)
    off = re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/>', corpo)
    ext = re.search(r'<a:ext cx="(\d+)" cy="(\d+)"/>', corpo)
    return (int(off.group(1)) / EMU_CM, int(off.group(2)) / EMU_CM, int(ext.group(1)) / EMU_CM, int(ext.group(2)) / EMU_CM)


def mover_grupo(xml: str, nomes: list[str], y: float) -> str:
    for n in nomes:
        xml = preencher(xml, n, y=y)
    return xml


# ---------------------------------------------------------------------------------------------- XML novo

def rpr(sz: float, cor: str, b: bool = False, i: bool = False) -> str:
    return (f'<a:rPr lang="pt-BR" sz="{round(sz * 100)}" b="{1 if b else 0}"' + (' i="1"' if i else '') +
            f' dirty="0"><a:solidFill><a:srgbClr val="{cor}"/></a:solidFill></a:rPr>')


def paragrafo(runs: list[tuple[str, bool, bool]], sz: float, cor: str, *, algn: str = "l", marcador: bool = False,
              depois: float = 0, cor_negrito: str | None = None) -> str:
    spc = f'<a:spcAft><a:spcPts val="{round(depois * 100)}"/></a:spcAft>' if depois else ""
    if marcador:
        ppr = f'<a:pPr marL="342900" indent="-342900" algn="{algn}">{spc}<a:buSzPct val="100000"/><a:buChar char="&#x2022;"/></a:pPr>'
    else:
        ppr = f'<a:pPr marL="0" indent="0" algn="{algn}">{spc}<a:buNone/></a:pPr>'
    corpo = "".join(f"<a:r>{rpr(sz, cor_negrito if (b and cor_negrito) else cor, b, i)}<a:t>{esc(t)}</a:t></a:r>" for t, b, i in runs if t)
    return f'<a:p>{ppr}{corpo}<a:endParaRPr lang="pt-BR" sz="{round(sz * 100)}" dirty="0"/></a:p>'


class Ids:
    def __init__(self, primeiro: int = 100):
        self.n = primeiro - 1

    def __call__(self) -> int:
        self.n += 1
        return self.n


def forma(id_: int, nome: str, x: float, y: float, w: float, h: float, *, geom: str = "rect", raio: int | None = None,
          preenchimento: str | None = None, borda: str | None = None, larg_borda: float = 0.0, paragrafos: str = "",
          ancora: str = "t", ins: tuple[float, float, float, float] = (0, 0, 0, 0), caixa_de_texto: bool = False) -> str:
    av = f'<a:avLst><a:gd name="adj" fmla="val {raio}"/></a:avLst>' if raio is not None else "<a:avLst/>"
    fill = f'<a:solidFill><a:srgbClr val="{preenchimento}"/></a:solidFill>' if preenchimento else "<a:noFill/>"
    ln = (f'<a:ln w="{round(larg_borda * 12700)}"><a:solidFill><a:srgbClr val="{borda}"/></a:solidFill></a:ln>' if borda
          else "<a:ln><a:noFill/></a:ln>")
    cnv = '<p:cNvSpPr txBox="1"/>' if caixa_de_texto else "<p:cNvSpPr/>"
    tx = ""
    if paragrafos:
        l, t, r, b = (emu(v) for v in ins)
        tx = (f'<p:txBody><a:bodyPr wrap="square" lIns="{l}" tIns="{t}" rIns="{r}" bIns="{b}" rtlCol="0" anchor="{ancora}">'
              f"<a:noAutofit/></a:bodyPr><a:lstStyle/>{paragrafos}</p:txBody>")
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{id_}" name="{esc_attr(nome)}"/>{cnv}<p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{geom}">{av}</a:prstGeom>{fill}{ln}</p:spPr>{tx}</p:sp>')


def seta(id_: int, nome: str, x1: float, y1: float, x2: float, y2: float, *, cor: str = MUDO, larg: float = 3.0,
         ponta: bool = True) -> str:
    flip = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
    cauda = '<a:tailEnd type="triangle" w="med" len="med"/>' if ponta else ""
    return (f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{id_}" name="{esc_attr(nome)}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
            f'<p:spPr><a:xfrm{flip}><a:off x="{emu(min(x1, x2))}" y="{emu(min(y1, y2))}"/>'
            f'<a:ext cx="{emu(abs(x2 - x1))}" cy="{emu(abs(y2 - y1))}"/></a:xfrm>'
            f'<a:prstGeom prst="straightConnector1"><a:avLst/></a:prstGeom>'
            f'<a:ln w="{round(larg * 12700)}"><a:solidFill><a:srgbClr val="{cor}"/></a:solidFill>{cauda}</a:ln></p:spPr></p:cxnSp>')


def imagem(id_: int, nome: str, rid: str, x: float, y: float, w: float, h: float, descr: str) -> str:
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{id_}" name="{esc_attr(nome)}" descr="{esc_attr(descr)}"/>'
            f'<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def rotulo(ids: Ids, nome: str, texto: str, x: float, y: float, w: float, h: float, *, sz: float = 22, cor: str = TINTA,
           algn: str = "l", ancora: str = "ctr", b: bool = False) -> str:
    return forma(ids(), nome, x, y, w, h, paragrafos=paragrafo([(texto, b, False)], sz, cor, algn=algn), ancora=ancora, caixa_de_texto=True)


# ---------------------------------------------------------------------------------------------- figura 1: o fluxo do agente

ESTILOS_DO_FLUXO = {"codigo": (CLARO, AZUL, AZUL, TINTA), "modelo": (VERDE, VERDE, BRANCO, BRANCO), "saida": (CINZA, BORDA_CINZA, TINTA, TINTA)}


def desenhar_fluxo(passos: list[tuple[str, ...]], saidas: list[tuple[str, ...]], x0: float, y0: float, w: float, m: Medidor,
                   ids: Ids) -> tuple[list[str], float]:
    """Seis passos em duas linhas (1 a 3 para a direita, 4 a 6 para a esquerda) e as três saídas embaixo, com a legenda das cores."""
    if len(passos) != 6 or len(saidas) != 3:
        raise ErroDeConteudo("o fluxo do banner tem de ter 6 passos e 3 saídas")
    vao, tit, cor_pt, ins = 1.6, 26, 24, 0.4
    cw = (w - 2 * vao) / 3
    util = cw - 2 * ins

    def alt(titulo: str, texto: str) -> float:
        return (0.3 + m.linhas([(titulo, True, False)], tit, util) * m.linha_cm(tit) + 0.15
                + m.linhas([(texto, False, False)], cor_pt, util) * m.linha_cm(cor_pt) + 0.3)

    hp = max(alt(f"{p[0]}. {p[2]}", p[3]) for p in passos) + 0.1
    hs = max(alt(s[0], s[1]) for s in saidas) + 0.1
    col = [x0 + i * (cw + vao) for i in range(3)]
    meio = [c + cw / 2 for c in col]
    y1, y2 = y0, y0 + hp + 1.4
    y_barra, y_saida = y2 + hp + 0.9, y2 + hp + 1.8
    xml: list[str] = []

    def caixa(nome: str, tipo: str, titulo: str, texto: str, x: float, y: float, h: float) -> str:
        fundo, borda, cor_t, cor_c = ESTILOS_DO_FLUXO[tipo]
        pars = (paragrafo([(titulo, True, False)], tit, cor_t, depois=4) + paragrafo([(texto, False, False)], cor_pt, cor_c))
        return forma(ids(), nome, x, y, cw, h, geom="roundRect", raio=7000, preenchimento=fundo, borda=borda, larg_borda=2.25,
                     paragrafos=pars, ins=(ins, 0.3, ins, 0.3))

    lugares = [(col[0], y1), (col[1], y1), (col[2], y1), (col[2], y2), (col[1], y2), (col[0], y2)]
    for (n, tipo, titulo, texto), (x, y) in zip(passos, lugares):
        xml.append(caixa(f"Fluxo - passo {n}", tipo, f"{n}. {titulo}", texto, x, y, hp))
    for (titulo, texto), x in zip(saidas, col):
        xml.append(caixa(f"Fluxo - saída {titulo}", "saida", titulo, texto, x, y_saida, hs))
    meio1, meio2 = y1 + hp / 2, y2 + hp / 2
    xml.append(seta(ids(), "Fluxo - seta 1-2", col[0] + cw + 0.2, meio1, col[1] - 0.2, meio1))
    xml.append(seta(ids(), "Fluxo - seta 2-3", col[1] + cw + 0.2, meio1, col[2] - 0.2, meio1))
    xml.append(seta(ids(), "Fluxo - seta 3-4", meio[2], y1 + hp + 0.15, meio[2], y2 - 0.15))
    xml.append(seta(ids(), "Fluxo - seta 4-5", col[2] - 0.2, meio2, col[1] + cw + 0.2, meio2))
    xml.append(seta(ids(), "Fluxo - seta 5-6", col[1] - 0.2, meio2, col[0] + cw + 0.2, meio2))
    xml.append(seta(ids(), "Fluxo - linha do passo 6", meio[0], y2 + hp + 0.15, meio[0], y_barra, ponta=False))
    xml.append(seta(ids(), "Fluxo - linha das saídas", meio[0], y_barra, meio[2], y_barra, ponta=False))
    for i in range(3):
        xml.append(seta(ids(), f"Fluxo - seta da saída {i + 1}", meio[i], y_barra, meio[i], y_saida - 0.15))
    # legenda das cores
    y_leg = y_saida + hs + 0.5
    itens = [("codigo", "Feito em código"), ("modelo", "Feito pelo modelo de linguagem"), ("saida", "O que sai no fim")]
    larguras = [1.3 + 0.35 + m.largura(t, 22) + 0.2 for _, t in itens]
    x = x0 + (w - sum(larguras) - 1.2 * (len(itens) - 1)) / 2
    for (tipo, texto), larg in zip(itens, larguras):
        fundo, borda, _, _ = ESTILOS_DO_FLUXO[tipo]
        xml.append(forma(ids(), f"Fluxo - legenda {texto}", x, y_leg + 0.1, 1.3, 0.75, geom="roundRect", raio=20000,
                         preenchimento=fundo, borda=borda, larg_borda=2.25))
        xml.append(rotulo(ids, f"Fluxo - legenda {texto} - texto", texto, x + 1.65, y_leg - 0.05, larg - 1.6, 1.05, cor=MUDO))
        x += larg + 1.2
    return xml, (y_leg + 1.0) - y0


# ---------------------------------------------------------------------------------------------- figura 2: agente contra pessoas

def dados_do_grafico() -> dict:
    sys.path.insert(0, str(EXPERIMENTOS))
    import gerar_figuras_documentos as gf  # noqa: E402
    f = gf.coletar()["agente-e-pessoas"]
    linhas = [{"nome": l[0], "tipo": l[1], "agente": l[2], "pessoas": l[5]} for l in f["linhas"]]
    if any(not isinstance(l["agente"], (int, float)) or not isinstance(l["pessoas"], (int, float)) for l in linhas):
        raise ErroDeConteudo("há cenário sem tempo de um dos lados em fase5/medicao.json")

    def n_de(texto: str) -> int:
        return int(re.search(r"de (\d+)", texto).group(1))

    return {"linhas": linhas, "n_agente": n_de(f["linhas"][0][9]), "n_pessoas": n_de(f["linhas"][0][10]), "geral": f["geral"],
            "fonte": f["fonte"]}


def desenhar_grafico(dados: dict, x0: float, y0: float, w: float, h: float, m: Medidor, ids: Ids) -> tuple[list[str], dict]:
    linhas = dados["linhas"]
    xml: list[str] = []
    pt = 22
    h_leg, h_eixo = 1.1, 1.0
    h_linha = min(1.8, (h - h_leg - 0.3 - h_eixo) / len(linhas))
    if h_linha < 1.35:
        raise ErroDeConteudo(f"o gráfico não cabe: {h_linha:.2f} cm por cenário")
    larg_nome = max(m.largura(l["nome"], pt) for l in linhas) + 0.3
    larg_valor = m.largura("000 s", pt) + 0.4
    xb = x0 + larg_nome + 0.3
    teto = math.ceil(max(max(l["agente"], l["pessoas"]) for l in linhas) / 100) * 100
    escala = (x0 + w - larg_valor - xb) / teto
    y_lin = y0 + h_leg + 0.3
    y_fim = y_lin + h_linha * len(linhas)
    # legenda
    itens = [(VERDE, f"Agente: média das {dados['n_agente']} repetições"), (PESSOAS, f"Pessoas: média dos {dados['n_pessoas']} integrantes")]
    larguras = [1.0 + 0.3 + m.largura(t, pt) + 0.2 for _, t in itens]
    # ! Alteração de IA - Revisar: (02/12/2026) a legenda começa no início das barras só se couber; senão recua até terminar na
    # borda direita da coluna.
    # ! Motivo: começando no início das barras, a legenda das pessoas terminava em 82,6 cm, 1,6 cm além da coluna e a 1,5 cm da borda
    # direita do banner, contra a margem de segurança de 2 cm do guia do modelo.
    total = sum(larguras) + 1.0 * (len(itens) - 1) + 0.1      # a caixa do último rótulo passa 0,1 cm da largura reservada
    if total > w:
        raise ErroDeConteudo(f"a legenda do gráfico não cabe na coluna: {total:.1f} cm")
    x = min(xb, x0 + w - total)
    for (cor, texto), larg in zip(itens, larguras):
        xml.append(forma(ids(), f"Gráfico - legenda {texto}", x, y0 + 0.25, 1.0, 0.6, preenchimento=cor))
        xml.append(rotulo(ids, f"Gráfico - legenda {texto} - texto", texto, x + 1.3, y0, larg - 1.2, h_leg, cor=MUDO))
        x += larg + 1.0
    # grade e eixo
    for v in range(0, teto + 1, 100):
        xg = xb + v * escala
        xml.append(seta(ids(), f"Gráfico - grade {v}", xg, y_lin, xg, y_fim, cor=GRADE, larg=1.0, ponta=False))
        xml.append(rotulo(ids, f"Gráfico - eixo {v}", str(v), xg - 1.5, y_fim + 0.05, 3.0, h_eixo - 0.05, cor=MUDO, algn="ctr"))
    # separação entre contrato e localizador
    tipos = [l["tipo"] for l in linhas]
    if "localizador" in tipos and "contrato" in tipos:
        k = tipos.index("localizador")
        ys = y_lin + k * h_linha
        xml.append(seta(ids(), "Gráfico - separação contrato e localizador", x0, ys, x0 + w, ys, cor=BORDA_CINZA, larg=1.5, ponta=False))
    # o vão entre as duas barras de um cenário afasta os dois valores, que ficam ao lado das barras e têm 22 pt de altura
    entre = 0.16
    t = min(0.62, (h_linha - 0.3 - entre) / 2)
    for i, l in enumerate(linhas):
        yr = y_lin + i * h_linha
        ya = yr + (h_linha - (2 * t + entre)) / 2
        yp = ya + t + entre
        xml.append(rotulo(ids, f"Gráfico - cenário {i + 1}", l["nome"], x0, yr, larg_nome, h_linha, algn="r"))
        for lado, yy, cor in (("agente", ya, VERDE), ("pessoas", yp, PESSOAS)):
            comp = l[lado] * escala
            xml.append(forma(ids(), f"Gráfico - barra {lado} {i + 1}", xb, yy, comp, t, preenchimento=cor))
            xml.append(rotulo(ids, f"Gráfico - valor {lado} {i + 1}", f"{round(l[lado])} s", xb + comp + 0.15, yy + t / 2 - 0.47,
                              larg_valor, 0.94, cor=TINTA))
    return xml, {"altura_por_cenario_cm": round(h_linha, 2), "escala_max_s": teto, "largura_dos_nomes_cm": round(larg_nome, 2)}


# ---------------------------------------------------------------------------------------------- QR Code

# ! Alteração de IA - Revisar: (04/12/2026) a conferência do QR Code passa a olhar o banner, e não só a imagem de origem: o lado
# menor da forma "QR Code - imagem" (mínimo de 12 cm) e o que o leitor próprio (`ler_qr.py`) lê da imagem que essa forma mostra,
# comparado com o endereço do texto-fonte; as duas falhas vão para a lista de falhas da geração. `gerar_qr` (segno) sai.
# ! Motivo: o orientador pediu, na issue #102, o QR Code de avaliação com no mínimo 12 x 12 cm; antes o lado não era conferido
# (o gerador o encolhia até 8,8 cm), a leitura de volta só via o PNG de origem e, sem o pyzbar na máquina, devolvia "sem leitor"
# sem reprovar a geração. O QR Code agora é a imagem do orientador, que o gerador não pode refazer.
def lado_do_qr(slide: str) -> float | None:
    """O lado menor (cm) da forma "QR Code - imagem"; None se o slide não tiver essa forma."""
    if not _forma(slide, "QR Code - imagem"):
        return None
    _, _, w, h = caixa_da_forma(slide, "QR Code - imagem")
    return min(w, h)


def imagem_da_forma(z: zipfile.ZipFile, slide: str, nome: str) -> bytes | None:
    """Os bytes da imagem que a forma mostra, pelo r:embed dela e pelas relações do slide 1 (o PowerPoint renomeia a mídia)."""
    m = _forma(slide, nome)
    rid = re.search(r'r:embed="([^"]+)"', m.group(0)) if m else None
    rels = z.read("ppt/slides/_rels/slide1.xml.rels").decode("utf-8") if rid else ""
    rel = re.search(r'<Relationship [^>]*Id="' + re.escape(rid.group(1)) + r'"[^>]*>', rels) if rid else None
    alvo = re.search(r'Target="\.\./media/([^"]+)"', rel.group(0)) if rel else None
    return z.read("ppt/media/" + alvo.group(1)) if alvo else None


def conferir_qr(slide: str, png: bytes | None, url: str) -> dict:
    """O QR Code do banner: o lado menor (cm), o que a leitura própria lê da imagem `png` e as falhas (lado abaixo de 12 cm, ou a
    leitura diferente de exatamente `url`)."""
    lado = lado_do_qr(slide)
    lido = ler_qr.ler_imagem(png) if png else []
    falhas = []
    if lado is None:
        falhas.append("o banner não tem a forma QR Code - imagem")
    elif lado < QR_LADO_MINIMO - 1e-6:
        falhas.append(f"o QR Code tem {lado:.2f} cm de lado; o orientador pede no mínimo {QR_LADO_MINIMO:.0f} cm")
    if lido != [url]:
        falhas.append(f"o QR Code lido de volta abre {' | '.join(lido) or 'nada'}, e não {url}")
    return {"lado_cm": round(lado, 3) if lado is not None else None, "lido": lido, "falhas": falhas}


# ---------------------------------------------------------------------------------------------- conferências

def restos_do_modelo(slide: str) -> list[str]:
    textos = [html.unescape(t) for t in re.findall(r"<a:t>(.*?)</a:t>", slide, flags=re.S)]
    junto = "\n".join(textos)
    achados = [s for s in TEXTO_DE_EXEMPLO if s in junto]
    achados += [s for s in TEXTO_DE_EXEMPLO_EXATO if s in textos]
    return achados


# ! Alteração de IA - Revisar: (02/12/2026) as conferências de borda passam a receber o tamanho real do slide, lido do
# `ppt/presentation.xml` do arquivo (`tamanho_do_slide`); sem ele, valem os 84,1 x 118,9 cm do A0.
# ! Motivo: o slide do modelo do orientador tem 84,0994 x 118,8974 cm, e o PowerPoint, ao salvar, acerta o tamanho na grade dele
# (1/576 de polegada) e o banner sai com 118,8993 cm; medido pelo A0 nominal, o rodapé posto a 2 cm ficava a 1,997 cm da borda real.
def tamanho_do_slide(presentation_xml: str) -> tuple[float, float]:
    cx, cy = re.search(r'<p:sldSz cx="(\d+)" cy="(\d+)"', presentation_xml).groups()
    return int(cx) / EMU_CM, int(cy) / EMU_CM


def formas_fora_do_slide(slide: str, margem: float = 0.0, tamanho: tuple[float, float] = (LARGURA_SLIDE, ALTURA_SLIDE)) -> list[str]:
    largura, altura = tamanho
    fora = []
    for m in re.finditer(r'name="([^"]*)".*?<a:off x="(\d+)" y="(\d+)"/>\s*<a:ext cx="(\d+)" cy="(\d+)"/>', slide, flags=re.S):
        nome = html.unescape(m.group(1))
        x, y, w, h = (int(m.group(k)) / EMU_CM for k in range(2, 6))
        if x < margem - 1e-6 or y < margem - 1e-6 or x + w > largura - margem + 1e-6 or y + h > altura - margem + 1e-6:
            fora.append(nome)
    return fora


# ! Alteração de IA - Revisar: (02/12/2026) conferência nova: formas com texto visível cuja caixa fica a menos de 2 cm de uma borda.
# ! Motivo: `formas_fora_do_slide` só pega o que sai do slide; o rodapé a 0,9 cm da borda e a legenda do gráfico a 1,5 cm passavam.
# Só contam formas com texto visível, porque a regra do guia é para texto (fundos, barras e linhas ficam de fora).
def textos_perto_da_borda(slide: str, margem: float = MARGEM_SEGURANCA,
                          tamanho: tuple[float, float] = (LARGURA_SLIDE, ALTURA_SLIDE)) -> list[str]:
    largura, altura = tamanho
    perto = []
    for forma_xml in re.findall(r"<p:sp>.*?</p:sp>", slide, flags=re.S):
        if not "".join(re.findall(r"<a:t>(.*?)</a:t>", forma_xml, flags=re.S)).strip():
            continue
        m = re.search(r'name="([^"]*)".*?<a:off x="(\d+)" y="(\d+)"/>\s*<a:ext cx="(\d+)" cy="(\d+)"/>', forma_xml, flags=re.S)
        if not m:
            continue
        x, y, w, h = (int(m.group(k)) / EMU_CM for k in range(2, 6))
        d = min(x, y, largura - x - w, altura - y - h)
        if d < margem - 1e-6:
            perto.append(f"{html.unescape(m.group(1))} ({d:.1f} cm)")
    return perto


def fonte_minima(slide: str) -> float:
    return min(int(s) / 100 for s in re.findall(r'<a:(?:rPr|endParaRPr|defRPr)[^>]* sz="(\d+)"', slide))


# ---------------------------------------------------------------------------------------------- montagem

def montar(modelo: Path, conteudo: Path, fonte_tcc: Path, qr_png: Path, saida: Path, alturas: dict[str, float] | None = None) -> dict:
    """Monta o .pptx. Com `alturas` (cm, medidas pelo PowerPoint numa primeira passada), cada caixa de texto da lista
    ALTURA_MEDIDA ganha a altura real do texto no lugar da estimativa, e a coluna da esquerda reparte o espaço que sobra."""
    c = ler_conteudo(conteudo.read_text(encoding="utf-8"))
    tcc = fonte_tcc.read_text(encoding="utf-8")
    d = dados_do_tcc(tcc)
    m = Medidor()
    ids = Ids()

    def medida(nome: str, estimada: float) -> float:
        """Altura da caixa: a medida pelo PowerPoint (com uma folga pequena) ou, na primeira passada, a estimada."""
        return alturas[nome] + FOLGA_MEDIDA if alturas and nome in alturas else estimada

    if not qr_png.is_file():
        raise ErroDeConteudo(f"falta o QR Code: {qr_png}")
    with zipfile.ZipFile(modelo) as z:
        partes = {n: z.read(n) for n in z.namelist()}
    xml = partes["ppt/slides/slide1.xml"].decode("utf-8").replace('lang="en-US"', 'lang="pt-BR"')
    tamanho = tamanho_do_slide(partes["ppt/presentation.xml"].decode("utf-8"))   # o real, do modelo; não o A0 nominal
    avisos: list[str] = []
    novas: list[str] = []
    textos_do_banner: list[str] = []

    def secao(nome: str) -> Secao:
        if nome not in c:
            raise ErroDeConteudo(f"o texto-fonte não tem a seção {nome!r}")
        return c[nome]

    # ---------------- cabeçalho
    xml = trocar_textos(xml, "Curso", [secao("curso").paragrafos[0], None])
    e = estilo(xml, "Título")
    h_tit = medida("Título", m.linhas([(d["titulo"], True, False)], e["sz"], 78.0) * m.linha_cm(e["sz"]) + 0.3)
    y = 8.6
    xml = preencher(xml, "Título", paragrafo([(d["titulo"], True, False)], e["sz"], e["cor"]), y=y, h=h_tit)
    y += h_tit + 0.2
    e = estilo(xml, "Subtítulo")
    xml = preencher(xml, "Subtítulo", paragrafo([(d["subtitulo"], e["b"], e["i"])], e["sz"], e["cor"]), y=y, h=m.linha_cm(e["sz"]) + 0.2)
    y += m.linha_cm(e["sz"]) + 0.6
    e = estilo(xml, "Autores")
    autores = "  ·  ".join(a.replace(" ", "\u00a0") for a in d["autores"])   # nenhum nome quebra no meio
    h_aut = medida("Autores", m.linhas([(autores, e["b"], False)], e["sz"], 78.0) * m.linha_cm(e["sz"]) + 0.2)
    xml = preencher(xml, "Autores", paragrafo([(autores, e["b"], False)], e["sz"], e["cor"]), y=y, h=h_aut)
    y += h_aut + 0.3
    e = estilo(xml, "Orientador e local")
    orient = re.sub(r"^Orientador\(a\):.*?(\s+\|)", lambda k: f"Orientador: {d['orientador']}" + k.group(1), texto_da_forma(xml, "Orientador e local"))
    h_ori = medida("Orientador e local", m.linhas([(orient, e["b"], False)], e["sz"], 78.0) * m.linha_cm(e["sz"]) + 0.2)
    xml = preencher(xml, "Orientador e local", paragrafo([(orient, e["b"], False)], e["sz"], e["cor"]), y=y, h=h_ori)
    y += h_ori
    textos_do_banner += [orient]

    # ---------------- resumo
    y_f = max(25.7, y + 1.4)
    resumo = " ".join(secao("resumo").paragrafos)
    textos_do_banner.append(resumo)
    e = estilo(xml, "Resumo - texto")
    h_res = medida("Resumo - texto", m.altura([(runs_de(resumo), e["sz"], 0, 0)], 73.9) + 0.3)
    xml = preencher(xml, "Resumo - título", y=y_f + 1.0)
    xml = preencher(xml, "Resumo - texto", paragrafo(runs_de(resumo), e["sz"], e["cor"], algn="just"), y=y_f + 3.8, h=h_res)
    y_pc = y_f + 3.8 + h_res + 0.3
    e1, e2 = estilo(xml, "Palavras-chave", 0), estilo(xml, "Palavras-chave", 1)
    pc_runs = [("Palavras-chave: ", True, False), (d["palavras_chave"], False, False)]
    h_pc = medida("Palavras-chave", m.altura([(pc_runs, e1["sz"], 0, 0)], 73.9) + 0.2)
    xml = preencher(xml, "Palavras-chave", paragrafo(pc_runs, e1["sz"], e2["cor"], cor_negrito=e1["cor"]), y=y_pc, h=h_pc)
    h_f = y_pc + h_pc + 0.9 - y_f
    xml = preencher(xml, "Resumo - fundo", y=y_f, h=h_f)
    y0 = y_f + h_f + 1.9

    # ---------------- rodapé
    # ! Alteração de IA - Revisar: (02/12/2026) o rodapé sobe para a caixa, da altura de uma linha, terminar no milímetro inteiro
    # acima da linha dos 2 cm da borda de baixo real do slide (116,8 cm), e o limite de baixo das duas colunas (conclusão,
    # referências e QR Code) passa a ser 0,3 cm acima dele, no lugar de 116,4 cm fixos.
    # ! Motivo: no modelo o rodapé ia de 116,7 a 118,0 cm, a 0,9 cm da borda de baixo, contra a margem de segurança de 2 cm do guia;
    # o milímetro de folga cobre o acerto que o PowerPoint faz no tamanho do slide ao salvar (até 0,002 cm para mais ou para menos).
    e = estilo(xml, "Rodapé")
    h_rod = medida("Rodapé", m.linha_cm(e["sz"]) + 0.1)
    y_rod = math.floor((tamanho[1] - MARGEM_SEGURANCA) * 10) / 10 - h_rod
    xml = preencher(xml, "Rodapé", y=y_rod, h=h_rod)
    limite = y_rod - 0.3

    # ---------------- coluna da esquerda
    e = estilo(xml, "Introdução - texto")
    sz, cor = e["sz"], e["cor"]
    intro = " ".join(secao("introducao").paragrafos)
    textos_do_banner.append(intro)
    par_intro = [(runs_de(intro), sz, 0, 0)]
    obj = secao("objetivos")
    textos_do_banner += obj.paragrafos + obj.itens
    par_obj = [(runs_de(obj.paragrafos[0]), sz, 0, 8)] + [(runs_de(i), sz, 0.9525, 8) for i in obj.itens]
    met = secao("metodologia")
    textos_do_banner += met.itens
    par_met = [(runs_de(i), sz, 0.9525, 8) for i in met.itens]
    conc = " ".join(secao("conclusao").paragrafos)
    textos_do_banner.append(conc)
    par_conc = [(runs_de(conc), sz, 0, 0)]
    alt = {k: medida(f"{n} - texto", m.altura(p, 37.7) + 0.4) for k, n, p in (("intro", "Introdução", par_intro), ("obj", "Objetivos", par_obj),
                                                                          ("met", "Metodologia", par_met), ("conc", "Conclusão", par_conc))}
    y_conc = 100.1
    fixo = 3 * 4.4 + 0.9 + 3.0
    vao = (y_conc - y0 - fixo - alt["intro"] - alt["obj"] - alt["met"]) / 3
    if vao < 1.2:
        avisos.append(f"coluna da esquerda apertada: {vao:.2f} cm entre as seções (mínimo 1,2)")
    y = y0
    for prefixo, chave, pars, marcador in (("Introdução", "intro", par_intro, False), ("Objetivos", "obj", par_obj, None),
                                            ("Metodologia", "met", par_met, True)):
        xml = mover_grupo(xml, [f"{prefixo} - número", f"{prefixo} - número texto", f"{prefixo} - título"], y)
        if chave == "obj":
            corpo = (paragrafo(runs_de(obj.paragrafos[0]), sz, cor, depois=8, cor_negrito=VERDE)
                     + "".join(paragrafo(runs_de(i), sz, cor, marcador=True, depois=8) for i in obj.itens))
        elif chave == "met":
            corpo = "".join(paragrafo(runs_de(i), sz, cor, marcador=True, depois=8) for i in met.itens)
        else:
            corpo = paragrafo(runs_de(intro), sz, cor, algn="just")
        xml = preencher(xml, f"{prefixo} - texto", corpo, y=y + 4.4, h=alt[chave])
        y += 4.4 + alt[chave]
        if chave == "met":
            tecs = secao("tecnologias").itens
            if len(tecs) != 4:
                raise ErroDeConteudo("o modelo tem quatro etiquetas de tecnologia; o texto-fonte tem de ter quatro itens")
            for k, t in enumerate(tecs, 1):
                xml = preencher(xml, f"Tecnologia {k} - fundo", y=y + 0.9)
                xml = trocar_textos(preencher(xml, f"Tecnologia {k}", y=y + 0.9), f"Tecnologia {k}", [t])
            y += 0.9 + 3.0
        y += vao
    xml = mover_grupo(xml, ["Conclusão - número", "Conclusão - número texto", "Conclusão - título"], y_conc)
    xml = preencher(xml, "Conclusão - texto", paragrafo(runs_de(conc), sz, cor, algn="just"), y=y_conc + 4.3, h=alt["conc"])
    if y_conc + 4.3 + alt["conc"] > limite:
        avisos.append("a conclusão passa do rodapé")

    # ---------------- coluna da direita
    xml = mover_grupo(xml, ["Solução - número", "Solução - número texto", "Solução - título"], y0)
    for nome in FORMAS_QUE_SAEM:
        xml = remover(xml, nome)
    passos = ler_fluxo(secao("fluxo").linhas)
    saidas = ler_fluxo(secao("saidas").linhas)
    textos_do_banner += [" ".join(p[2:]) for p in passos] + [" ".join(s) for s in saidas]
    fluxo, h_fluxo = desenhar_fluxo(passos, saidas, 43.3, y0 + 4.4, 37.7, m, ids)
    novas += fluxo
    y = y0 + 4.4 + h_fluxo + 0.4
    e = estilo(xml, "Figura 1 - legenda")
    leg1 = secao("legenda-1").paragrafos[0]
    textos_do_banner.append(leg1)
    h_l1 = medida("Figura 1 - legenda", m.linhas([(leg1, False, True)], e["sz"], 37.7) * m.linha_cm(e["sz"]) + 0.15)
    xml = preencher(xml, "Figura 1 - legenda", paragrafo([(leg1, False, True)], e["sz"], e["cor"], algn="ctr"), y=y, h=h_l1)
    y += h_l1 + 0.9
    xml = mover_grupo(xml, ["Resultados - número", "Resultados - número texto", "Resultados - título"], y)
    y_ind = y + 4.4
    ind = [tuple(x.strip() for x in l.split("|")) for l in secao("indicadores").linhas]
    if len(ind) != 3:
        raise ErroDeConteudo("o modelo tem três indicadores; o texto-fonte tem de ter três linhas")
    for k, (valor, texto) in enumerate(ind, 1):
        textos_do_banner.append(f"{valor} {texto}")
        ev, er = estilo(xml, f"Indicador {k} - valor"), estilo(xml, f"Indicador {k} - rótulo")
        xml = preencher(xml, f"Indicador {k} - fundo", y=y_ind)
        xml = preencher(xml, f"Indicador {k} - valor", paragrafo([(valor, True, False)], ev["sz"], ev["cor"], algn="ctr"), y=y_ind + 0.5)
        h_r = medida(f"Indicador {k} - rótulo", m.linhas([(texto, False, False)], er["sz"], 10.2) * m.linha_cm(er["sz"]) + 0.1)
        xml = preencher(xml, f"Indicador {k} - rótulo", paragrafo([(texto, False, False)], er["sz"], er["cor"], algn="ctr"), y=y_ind + 4.0, h=h_r)
        if h_r > 2.75:
            avisos.append(f"o rótulo do indicador {k} passa da caixa")
    y = y_ind + 6.9 + 0.9
    e = estilo(xml, "Figura 2 - legenda")
    leg2 = secao("legenda-2").paragrafos[0]
    textos_do_banner.append(leg2)
    h_l2 = medida("Figura 2 - legenda", m.linhas([(leg2, False, True)], e["sz"], 37.7) * m.linha_cm(e["sz"]) + 0.15)
    y_ref = 100.1
    h_graf = y_ref - 0.8 - h_l2 - 0.4 - y
    dados = dados_do_grafico()
    graf, sobre_o_grafico = desenhar_grafico(dados, 43.3, y, 37.7, h_graf, m, ids)
    novas += graf
    xml = preencher(xml, "Figura 2 - legenda", paragrafo([(leg2, False, True)], e["sz"], e["cor"], algn="ctr"), y=y + h_graf + 0.4, h=h_l2)

    # ---------------- referências e QR Code
    e = estilo(xml, "Referências - texto")
    refs = [referencia(tcc, comeco) for comeco in secao("referencias").itens]
    h_refs = medida("Referências - texto", m.altura([(runs_de(r), max(e["sz"], FONTE_MINIMA), 0, 10) for r in refs], 25.9) + 0.3)
    xml = preencher(xml, "Referências - texto", "".join(paragrafo(runs_de(r), max(e["sz"], FONTE_MINIMA), e["cor"], depois=10) for r in refs),
                    h=h_refs)
    if 104.4 + h_refs > limite:
        avisos.append("as referências passam do rodapé")
    url = secao("qr").paragrafos[0]
    leg_qr = secao("qr-legenda").paragrafos
    # ! Alteração de IA - Revisar: (04/12/2026) o QR Code deixa de encolher para caber acima do rodapé: fica com 12 cm de lado, o
    # topo em y = 100,979 cm e o centro alinhado ao centro da caixa "QR Code - legenda" do modelo; a legenda vai 0,317 cm abaixo
    # (y = 113,296 cm), numa caixa com a altura de duas linhas de 22 pt, a primeira linha em negrito. É o desenho do banner entregue
    # em 04/12/2026. Se a legenda passar do limite de cima do rodapé, a geração avisa.
    # ! Motivo: o lado calculado pelo espaço acima do rodapé dava 8,8 cm com o topo em 104,4 cm, e a próxima geração desfaria o
    # QR Code de avaliação com no mínimo 12 x 12 cm que o orientador pediu na issue #102 e que foi posto à mão no .pptx entregue
    # (decisão 209). A caixa da legenda manteve no banner entregue a altura de duas linhas da legenda de 02/12/2026 (nome e
    # endereço do repositório); com a mesma altura, uma segunda linha na seção `qr-legenda` cabe sem mexer no QR Code.
    x_leg, _, w_leg, _ = caixa_da_forma(xml, "QR Code - legenda")
    y_leg_qr = QR_Y + QR_LADO + QR_VAO_LEGENDA
    h_leg_qr = max(2, len(leg_qr)) * m.linha_cm(FONTE_MINIMA) + 0.1
    if y_leg_qr + h_leg_qr > limite:
        avisos.append(f"a legenda do QR Code termina em {y_leg_qr + h_leg_qr:.2f} cm, abaixo do limite do rodapé ({limite:.2f} cm)")
    novas.append(imagem(ids(), "QR Code - imagem", "rIdQR", x_leg + w_leg / 2 - QR_LADO / 2, QR_Y, QR_LADO, QR_LADO,
                        f"QR Code ({' '.join(leg_qr)}): {url}"))
    e = estilo(xml, "QR Code - legenda")
    xml = preencher(xml, "QR Code - legenda", "".join(paragrafo([(t, k == 0, False)], FONTE_MINIMA, e["cor"], algn="ctr") for k, t in enumerate(leg_qr)),
                    y=y_leg_qr, h=h_leg_qr)

    # ---------------- grava
    xml = xml.replace("</p:spTree>", "".join(novas) + "</p:spTree>")
    rels = partes["ppt/slides/_rels/slide1.xml.rels"].decode("utf-8")
    # ! Alteração de IA - Revisar: (04/12/2026) a imagem do QR Code vai para o pacote como `ppt/media/qr-code.png`, no lugar de
    # `qr-repositorio.png`.
    # ! Motivo: a imagem passou a ser a do QR Code de avaliação da banca, e o nome antigo diria que é o do repositório.
    if 'Id="rIdQR"' not in rels:
        rels = rels.replace("</Relationships>", '<Relationship Id="rIdQR" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
                                                'relationships/image" Target="../media/qr-code.png"/></Relationships>')
    partes["ppt/slides/slide1.xml"] = xml.encode("utf-8")
    partes["ppt/slides/_rels/slide1.xml.rels"] = rels.encode("utf-8")
    partes["ppt/media/qr-code.png"] = qr_png.read_bytes()
    # o modelo traz o orientador como autor e "Modelo de Banner de TCC (A0)" como título; o PDF exportado herda os dois
    ajustar_propriedades(partes, "; ".join(d["autores"]), f"{d['titulo']}: {d['subtitulo']}")
    saida.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for nome in ([n for n in partes if n == "[Content_Types].xml"] + [n for n in partes if n != "[Content_Types].xml"]):
            z.writestr(nome, partes[nome])
    # ! Alteração de IA - Revisar: (04/12/2026) o relatório troca `lado_do_qr_cm` e `url_do_qr` por `qr`: o lado e a leitura de volta
    # do QR Code tirados do .pptx recém-gravado (a imagem achada pela forma e pelas relações do slide) e as falhas dessa conferência.
    # ! Motivo: conferir o arquivo gravado, e não a imagem de origem, pega também uma relação do slide que aponte para outra imagem.
    with zipfile.ZipFile(saida) as z:
        qr = conferir_qr(xml, imagem_da_forma(z, xml, "QR Code - imagem"), url)
    return {"resumo_palavras": contar_palavras(resumo), "numeros_sem_origem": numeros_sem_origem("\n".join(textos_do_banner), tcc),
            "texto_de_exemplo_que_ficou": restos_do_modelo(xml), "fonte_minima_pt": fonte_minima(xml),
            "formas_fora_do_slide": formas_fora_do_slide(xml, tamanho=tamanho),
            "textos_perto_da_borda": textos_perto_da_borda(xml, tamanho=tamanho),
            "espaco_entre_secoes_da_esquerda_cm": round(vao, 2), "qr": qr,
            "grafico": sobre_o_grafico, "fonte_do_grafico": dados["fonte"], "avisos": avisos}


# ---------------------------------------------------------------------------------------------- PowerPoint (COM)

# Só ASCII e "-": o Windows PowerShell 5.1 lê .ps1 sem BOM na codepage ANSI (regra do projeto); mesmo assim vai com BOM.
SCRIPT_PS1 = r"""
param([string]$Entrada, [string]$Pptx, [string]$Pdf, [string]$Medidas, [string]$Autor, [string]$Titulo)
$ErrorActionPreference = 'Stop'
$app = $null
$p = $null
try {
    $app = New-Object -ComObject PowerPoint.Application
    $p = $app.Presentations.Open($Entrada, -1, 0, 0)
    while ($p.Slides.Count -gt 1) { $p.Slides.Item($p.Slides.Count).Delete() }
    $props = $p.BuiltInDocumentProperties
    $pares = @(@('Author', $Autor), @('Title', $Titulo), @('Company', ''), @('Manager', ''), @('Subject', ''), @('Keywords', ''), @('Comments', ''))
    foreach ($par in $pares) { try { $props.Item($par[0]).Value = $par[1] } catch { } }
    $linhas = New-Object System.Collections.Generic.List[string]
    $linhas.Add('SLIDES=' + $p.Slides.Count + "`t" + $p.PageSetup.SlideWidth + "`t" + $p.PageSetup.SlideHeight)
    foreach ($sh in $p.Slides.Item(1).Shapes) {
        $l = $sh.Name + "`t" + $sh.Left + "`t" + $sh.Top + "`t" + $sh.Width + "`t" + $sh.Height
        if ($sh.HasTextFrame -eq -1) {
            $tf = $sh.TextFrame2
            if ($tf.HasText -eq -1) {
                $l = $l + "`t" + $tf.TextRange.BoundHeight + "`t" + $tf.MarginTop + "`t" + $tf.MarginBottom
            }
        }
        $linhas.Add($l)
    }
    [System.IO.File]::WriteAllLines($Medidas, $linhas, (New-Object System.Text.UTF8Encoding($false)))
    $p.SaveAs($Pptx)
    $p.SaveAs($Pdf, 32)
    Write-Output 'OK'
}
finally {
    if ($p -ne $null) { try { $p.Close() } catch { } }
    if ($app -ne $null) { try { $app.Quit() } catch { } }
}
"""


def _numero(texto: str) -> float:
    return float(texto.replace(",", "."))


def exportar(rascunho: Path, pptx: Path, pdf: Path, autor: str, titulo: str) -> list[dict]:
    """Pelo PowerPoint: apaga o guia, mede cada caixa de texto, salva o .pptx final e exporta o PDF."""
    PASTA_TEMPORARIA.mkdir(parents=True, exist_ok=True)
    try:
        entrada, saida, saida_pdf = PASTA_TEMPORARIA / "rascunho.pptx", PASTA_TEMPORARIA / "banner.pptx", PASTA_TEMPORARIA / "banner.pdf"
        medidas, script = PASTA_TEMPORARIA / "medidas.txt", PASTA_TEMPORARIA / "exportar.ps1"
        shutil.copyfile(rascunho, entrada)
        script.write_bytes(b"\xef\xbb\xbf" + SCRIPT_PS1.encode("utf-8"))
        try:
            r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), "-Entrada", str(entrada),
                                "-Pptx", str(saida), "-Pdf", str(saida_pdf), "-Medidas", str(medidas), "-Autor", autor, "-Titulo", titulo],
                               capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired as erro:
            subprocess.run(["taskkill", "/F", "/IM", "POWERPNT.EXE"], capture_output=True)
            raise ErroDeConteudo("o PowerPoint não respondeu em 10 minutos") from erro
        if r.returncode != 0 or "OK" not in r.stdout or not saida_pdf.is_file():
            raise ErroDeConteudo(f"o PowerPoint (COM) falhou: {(r.stderr or r.stdout).strip()[:600]}")
        linhas = medidas.read_text(encoding="utf-8").splitlines()
        pptx.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(saida, pptx)
        shutil.copyfile(saida_pdf, pdf)
    finally:
        shutil.rmtree(PASTA_TEMPORARIA, ignore_errors=True)
    cab = linhas[0].split("\t")
    saida_medidas = [{"slides": int(cab[0].split("=")[1]), "largura_pt": _numero(cab[1]), "altura_pt": _numero(cab[2])}]
    for l in linhas[1:]:
        c = l.split("\t")
        item = {"nome": c[0], "topo_pt": _numero(c[2]), "altura_pt": _numero(c[4])}
        if len(c) >= 8:
            item.update({"texto_pt": _numero(c[5]), "margens_pt": _numero(c[6]) + _numero(c[7])})
        saida_medidas.append(item)
    return saida_medidas


def ajustar_propriedades(partes: dict[str, bytes], autor: str, titulo: str) -> None:
    """Autor, último a salvar e título do arquivo passam a ser os do banner, e Company e Manager ficam vazios."""
    core = partes["docProps/core.xml"].decode("utf-8")
    for tag, valor in (("dc:creator", autor), ("cp:lastModifiedBy", autor), ("dc:title", titulo)):
        if re.search(rf"<{tag}>.*?</{tag}>|<{tag}/>", core, flags=re.S):
            core = re.sub(rf"<{tag}>.*?</{tag}>|<{tag}/>", lambda _m: f"<{tag}>{esc(valor)}</{tag}>", core, count=1, flags=re.S)
        else:
            core = core.replace("</cp:coreProperties>", f"<{tag}>{esc(valor)}</{tag}></cp:coreProperties>")
    partes["docProps/core.xml"] = core.encode("utf-8")
    app = partes["docProps/app.xml"].decode("utf-8")
    app = re.sub(r"<(Company|Manager)>.*?</\1>", r"<\1/>", app, flags=re.S)
    app = re.sub(r"<Template>.*?</Template>", "", app, flags=re.S)
    partes["docProps/app.xml"] = app.encode("utf-8")


def limpar_propriedades(pptx: Path, autor: str, titulo: str) -> None:
    """Depois de o PowerPoint salvar: ele grava o usuário do Office como último a salvar; volta aos autores do banner."""
    with zipfile.ZipFile(pptx) as z:
        itens = {n: z.read(n) for n in z.namelist()}
    ajustar_propriedades(itens, autor, titulo)
    temp = pptx.with_suffix(".tmp")
    with zipfile.ZipFile(temp, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, dados in itens.items():
            z.writestr(nome, dados)
    temp.replace(pptx)


def transbordos(medidas: list[dict], folga_pt: float = 1.0) -> list[str]:
    return [f"{x['nome']}: texto {x['texto_pt'] + x['margens_pt']:.1f} pt em caixa de {x['altura_pt']:.1f} pt"
            for x in medidas[1:] if "texto_pt" in x and x["texto_pt"] + x["margens_pt"] > x["altura_pt"] + folga_pt]


def conferir_pdf(pdf: Path) -> dict:
    bruto = pdf.read_bytes()
    caixas = re.findall(rb"/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]", bruto)
    paginas = len(re.findall(rb"/Type\s*/Page(?![s\w])", bruto))
    tamanho = [round(float(c) / 72 * 2.54, 1) for c in caixas[0]] if caixas else None
    marcas = [t for t in ("claude", "anthropic", "de IA - Revisar", "! Motivo") if t.encode("utf-8").lower() in bruto.lower()]
    # ! Alteração de IA - Revisar: (04/12/2026) o QR Code também é lido de volta no PDF exportado (`qr_lido`), pelas imagens que o
    # PowerPoint grava nele.
    # ! Motivo: o PDF é o arquivo que vai para a impressão; se a exportação estragasse a imagem, só a banca notaria, na apresentação.
    return {"paginas": paginas, "tamanho_cm": tamanho, "marcas_de_ia": marcas, "qr_lido": ler_qr.ler_pdf(bruto)}


def conferir_pptx(pptx: Path, url: str) -> dict:
    with zipfile.ZipFile(pptx) as z:
        slides = [n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]
        junto = b"".join(z.read(n) for n in z.namelist() if n.endswith(".xml"))
        slide = z.read("ppt/slides/slide1.xml").decode("utf-8")
        # ! Alteração de IA - Revisar: (02/12/2026) a margem de 2 cm é conferida também no .pptx final, já salvo pelo PowerPoint.
        # ! Motivo: o PowerPoint acerta o tamanho do slide ao salvar; a conferência da montagem vê o tamanho do modelo, não o final.
        perto = textos_perto_da_borda(slide, tamanho=tamanho_do_slide(z.read("ppt/presentation.xml").decode("utf-8")))
        # ! Alteração de IA - Revisar: (04/12/2026) o QR Code do .pptx final é conferido como o da montagem: lado de no mínimo
        # 12 cm e leitura de volta igual a `url`, com a imagem achada pela forma "QR Code - imagem".
        # ! Motivo: o PowerPoint renomeia as imagens ao salvar (image1.png, image2.png...), então a imagem só se acha pela relação
        # da forma; e é o .pptx final que vai para a entrega.
        qr = conferir_qr(slide, imagem_da_forma(z, slide, "QR Code - imagem"), url)
    marcas = [t for t in ("claude", "anthropic", "de IA - Revisar", "! Motivo") if t.encode("utf-8").lower() in junto.lower()]
    return {"slides": len(slides), "marcas_de_ia": marcas, "textos_perto_da_borda": perto, "qr": qr}


# ---------------------------------------------------------------------------------------------- linha de comando

def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelo", type=Path, default=MODELO)
    ap.add_argument("--conteudo", type=Path, default=CONTEUDO)
    ap.add_argument("--saida", type=Path, default=SAIDA)
    ap.add_argument("--pdf", action="store_true", help="apaga o guia, mede o texto e exporta o PDF pelo PowerPoint")
    ap.add_argument("--copiar-para", type=Path, default=None, help="pasta que recebe o .pptx e o .pdf (a de entrega no clone)")
    ap.add_argument("--registro", type=Path, default=REGISTRO)
    args = ap.parse_args(argv)
    falhas: list[str] = []
    try:
        url = ler_conteudo(args.conteudo.read_text(encoding="utf-8"))["qr"].paragrafos[0]
        rascunho = args.saida.with_name(args.saida.stem + "-rascunho.pptx") if args.pdf else args.saida
        rel = montar(args.modelo, args.conteudo, FONTE_TCC, QR, rascunho)
        # ! Alteração de IA - Revisar: (04/12/2026) as falhas da conferência do QR Code do .pptx montado (lado abaixo de 12 cm, ou
        # leitura de volta diferente do endereço da seção `qr` do texto-fonte) entram nas falhas da geração; sai a leitura do PNG
        # de origem pelo pyzbar.
        # ! Motivo: sem o pyzbar na máquina, a conferência antiga devolvia "sem leitor" e a geração terminava com "tudo ok" sem ter
        # lido o QR Code.
        falhas += rel["qr"]["falhas"]
        d = dados_do_tcc(FONTE_TCC.read_text(encoding="utf-8"))
        if rel["resumo_palavras"] > 100:
            falhas.append(f"o resumo tem {rel['resumo_palavras']} palavras")
        if rel["numeros_sem_origem"]:
            falhas.append("números sem origem no TCC: " + "; ".join(rel["numeros_sem_origem"]))
        if rel["texto_de_exemplo_que_ficou"]:
            falhas.append("texto de exemplo do modelo: " + "; ".join(rel["texto_de_exemplo_que_ficou"]))
        if rel["fonte_minima_pt"] < FONTE_MINIMA:
            falhas.append(f"fonte de {rel['fonte_minima_pt']} pt")
        if rel["formas_fora_do_slide"]:
            falhas.append("formas fora do slide: " + "; ".join(rel["formas_fora_do_slide"]))
        # ! Alteração de IA - Revisar: (02/12/2026) texto a menos de 2 cm da borda passa a ser falha da geração.
        # ! Motivo: o guia do modelo pede essa margem de segurança, e o rodapé a 0,9 cm da borda saiu na entrega de 02/12/2026 sem aviso.
        if rel["textos_perto_da_borda"]:
            falhas.append("texto a menos de 2 cm da borda: " + "; ".join(rel["textos_perto_da_borda"]))
        if args.pdf:
            pdf = args.saida.with_suffix(".pdf")
            autor, titulo = "; ".join(d["autores"]), f"{d['titulo']}: {d['subtitulo']}"
            medidas = exportar(rascunho, args.saida, pdf, autor, titulo)
            # segunda passada: as caixas de texto ganham a altura que o PowerPoint mediu, e o espaço entre as seções fica igual
            alturas = {x["nome"]: (x["texto_pt"] + x["margens_pt"]) / 72 * 2.54 for x in medidas[1:] if "texto_pt" in x}
            rel = montar(args.modelo, args.conteudo, FONTE_TCC, QR, rascunho, alturas=alturas)
            medidas = exportar(rascunho, args.saida, pdf, autor, titulo)
            rascunho.unlink(missing_ok=True)
            limpar_propriedades(args.saida, autor, titulo)
            rel["transbordos"] = transbordos(medidas)
            rel["pdf"] = conferir_pdf(pdf)
            rel["pptx"] = conferir_pptx(args.saida, url)
            rel["slides_no_powerpoint"] = medidas[0]["slides"]
            if rel["transbordos"]:
                falhas.append("texto que transborda: " + "; ".join(rel["transbordos"]))
            if rel["pdf"]["paginas"] != 1 or rel["pdf"]["tamanho_cm"] != [LARGURA_SLIDE, ALTURA_SLIDE]:
                falhas.append(f"PDF com {rel['pdf']['paginas']} páginas e tamanho {rel['pdf']['tamanho_cm']}")
            if rel["pdf"]["marcas_de_ia"] or rel["pptx"]["marcas_de_ia"] or rel["pptx"]["slides"] != 1:
                falhas.append("o .pptx ou o PDF têm marca de IA ou mais de um slide")
            # ! Alteração de IA - Revisar: (02/12/2026) texto a menos de 2 cm da borda no .pptx final também é falha.
            # ! Motivo: é o arquivo que vai para a entrega, com o tamanho de slide que o PowerPoint gravou ao salvar.
            if rel["pptx"]["textos_perto_da_borda"]:
                falhas.append("no .pptx final, texto a menos de 2 cm da borda: " + "; ".join(rel["pptx"]["textos_perto_da_borda"]))
            # ! Alteração de IA - Revisar: (04/12/2026) o QR Code do .pptx final e o do PDF também são lidos de volta, e o do .pptx
            # final tem o lado conferido; qualquer diferença é falha, antes da cópia para a pasta de entrega.
            # ! Motivo: são os dois arquivos que vão para a entrega e para a impressão; a conferência da montagem vê o rascunho,
            # antes de o PowerPoint salvar e exportar.
            falhas += ["no .pptx final, " + f for f in rel["pptx"]["qr"]["falhas"]]
            if rel["pdf"]["qr_lido"] != [url]:
                falhas.append(f"no PDF, o QR Code lido de volta abre {' | '.join(rel['pdf']['qr_lido']) or 'nada'}, e não {url}")
            # ! Alteração de IA - Revisar: (02/12/2026) a cópia para a pasta de entrega só acontece se nenhuma conferência falhou.
            # ! Motivo: antes o banner ia para `TCC/Entrega_Banner_TCC` do clone mesmo com falha (texto na borda, fonte pequena),
            # e de lá seguia para o commit da entrega.
            if args.copiar_para and falhas:
                print(f"não copiado para {args.copiar_para}: a geração tem falhas", file=sys.stderr)
            elif args.copiar_para:
                args.copiar_para.mkdir(parents=True, exist_ok=True)
                for arq in (args.saida, pdf):
                    shutil.copyfile(arq, args.copiar_para / arq.name)
                rel["copiado_para"] = str(args.copiar_para)
    except ErroDeConteudo as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    rel["falhas"] = falhas
    registro = {"_tag": "! Alteração de IA - Revisar: registro da conferência do banner A0 do TCC, gravado por ferramentas/gerar_banner_tcc.py.",
                "_motivo": "! Motivo: o checklist da issue do banner pede resumo de até 100 palavras, nenhum texto abaixo de 22 pt, nenhum "
                           "texto de exemplo e o PDF em A0; o registro guarda o que o script conferiu.", **rel}
    args.registro.parent.mkdir(parents=True, exist_ok=True)
    args.registro.write_text(json.dumps(registro, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for chave in ("resumo_palavras", "numeros_sem_origem", "texto_de_exemplo_que_ficou", "fonte_minima_pt", "formas_fora_do_slide",
                  "textos_perto_da_borda", "espaco_entre_secoes_da_esquerda_cm", "qr", "grafico",
                  "transbordos", "pdf", "pptx", "avisos"):
        if chave in rel:
            print(f"{chave}: {rel[chave]}")
    print("RESULTADO: " + ("tudo ok" if not falhas else "FALHAS: " + " | ".join(falhas)))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
