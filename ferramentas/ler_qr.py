#!/usr/bin/env python3
# ! Alteração de IA - Revisar: módulo novo (04/12/2026): leitor de QR Code em Python, sem pacote de fora (só o Pillow, que o gerador
# do banner já usa), para a leitura de volta do QR Code em `gerar_banner_tcc.py`: lê a imagem PNG e as imagens que o PowerPoint
# grava no PDF exportado. Só lê imagem limpa, gerada por programa e de frente (sem foto, perspectiva ou borrão), e só devolve o
# texto que os blocos de correção de erro (Reed-Solomon) do próprio QR Code confirmam.
# ! Motivo: a leitura de volta usava o pyzbar, baixado numa pasta temporária em 02/12/2026 e que não está mais na máquina; sem ele,
# a conferência devolvia "sem leitor" e a geração do banner passava sem ler o QR Code. Na issue #102 (03/12/2026) o orientador
# pediu o QR Code de avaliação da banca: um QR Code que não abrisse o link certo só seria notado pela banca, na apresentação.
"""Lê QR Codes de imagens limpas: geradas por programa, de frente, sem perspectiva, como o PNG enviado pelo orientador e a imagem
que o PowerPoint grava no PDF do banner. Segue a norma ISO/IEC 18004 (versões 1 a 40; modos numérico, alfanumérico e byte).

Uso: python ferramentas/ler_qr.py arquivo.png|arquivo.pdf ...
"""
from __future__ import annotations

import io
import re
import sys
import zlib
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError


class ErroDeLeitura(Exception):
    """A imagem não tem um QR Code que esta leitura consiga confirmar."""


# ---------------------------------------------------------------------------------------------- tabelas da norma

# palavras de correção por bloco e número de blocos, por nível de correção e versão (o índice 0 não é usado)
_CORRECAO_POR_BLOCO = {
    "L": (0, 7, 10, 15, 20, 26, 18, 20, 24, 30, 18, 20, 24, 26, 30, 22, 24, 28, 30, 28, 28, 28, 28, 30, 30, 26, 28, 30, 30, 30, 30,
          30, 30, 30, 30, 30, 30, 30, 30, 30, 30),
    "M": (0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26, 26, 28, 28, 28, 28, 28, 28, 28, 28, 28,
          28, 28, 28, 28, 28, 28, 28, 28, 28, 28),
    "Q": (0, 13, 22, 18, 26, 18, 24, 18, 22, 20, 24, 28, 26, 24, 20, 30, 24, 28, 28, 26, 30, 28, 30, 30, 30, 30, 28, 30, 30, 30, 30,
          30, 30, 30, 30, 30, 30, 30, 30, 30, 30),
    "H": (0, 17, 28, 22, 16, 22, 28, 26, 26, 24, 28, 24, 28, 22, 24, 24, 30, 28, 28, 26, 28, 30, 24, 30, 30, 30, 30, 30, 30, 30, 30,
          30, 30, 30, 30, 30, 30, 30, 30, 30, 30),
}
_BLOCOS = {
    "L": (0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 7, 8, 8, 9, 9, 10, 12, 12, 12, 13, 14, 15, 16, 17, 18, 19, 19, 20,
          21, 22, 24, 25),
    "M": (0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16, 17, 17, 18, 20, 21, 23, 25, 26, 28, 29, 31, 33, 35, 37,
          38, 40, 43, 45, 47, 49),
    "Q": (0, 1, 1, 2, 2, 4, 4, 6, 6, 8, 8, 8, 10, 12, 16, 12, 17, 16, 18, 21, 20, 23, 23, 25, 27, 29, 34, 34, 35, 38, 40, 43, 45, 48,
          51, 53, 56, 59, 62, 65, 68),
    "H": (0, 1, 1, 2, 4, 4, 4, 5, 6, 8, 8, 11, 11, 16, 16, 18, 16, 19, 21, 25, 25, 25, 34, 30, 32, 35, 37, 40, 42, 45, 48, 51, 54, 57,
          60, 63, 66, 70, 74, 77, 81),
}
_NIVEL_DO_FORMATO = {1: "L", 0: "M", 3: "Q", 2: "H"}       # os dois bits de nível na informação de formato
_ALFANUMERICO = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"
# as oito máscaras: o módulo de dados da linha r, coluna c, foi invertido quando a condição vale
_MASCARAS = (
    lambda r, c: (r + c) % 2 == 0,
    lambda r, c: r % 2 == 0,
    lambda r, c: c % 3 == 0,
    lambda r, c: (r + c) % 3 == 0,
    lambda r, c: (r // 2 + c // 3) % 2 == 0,
    lambda r, c: r * c % 2 + r * c % 3 == 0,
    lambda r, c: (r * c % 2 + r * c % 3) % 2 == 0,
    lambda r, c: ((r + c) % 2 + r * c % 3) % 2 == 0,
)
# localizador (7 x 7): anel escuro, anel claro e miolo escuro de 3 x 3
_LOCALIZADOR = [[max(abs(r - 3), abs(c - 3)) != 2 for c in range(7)] for r in range(7)]


def _tabelas_gf() -> tuple[list[int], list[int]]:
    """Potências e logaritmos no corpo de 256 elementos do QR Code (polinômio x^8 + x^4 + x^3 + x^2 + 1)."""
    exp, log, v = [0] * 512, [0] * 256, 1
    for i in range(255):
        exp[i], log[v] = v, i
        v <<= 1
        if v & 0x100:
            v ^= 0x11D
    for i in range(255, 512):
        exp[i] = exp[i - 255]
    return exp, log


_EXP, _LOG = _tabelas_gf()


def _codigos_de_formato() -> dict[int, int]:
    """Os 32 códigos de formato válidos (15 bits já com a máscara 0x5412), cada um com os 5 bits de nível e máscara."""
    codigos = {}
    for dados in range(32):
        resto = dados
        for _ in range(10):
            resto = (resto << 1) ^ ((resto >> 9) * 0x537)
        codigos[((dados << 10) | resto) ^ 0x5412] = dados
    return codigos


_FORMATOS = _codigos_de_formato()


# ---------------------------------------------------------------------------------------------- geometria do símbolo

def _alinhamento(versao: int) -> list[int]:
    """Linhas (e colunas) dos centros dos padrões de alinhamento."""
    if versao == 1:
        return []
    k = versao // 7 + 2
    passo = 26 if versao == 32 else (versao * 4 + k * 2 + 1) // (k * 2 - 2) * 2
    lado = versao * 4 + 17
    return [6] + [lado - 7 - i * passo for i in range(k - 1)][::-1]


def _modulos_de_dados(versao: int) -> int:
    """Módulos que levam palavras (dados e correção), incluídos os bits de sobra do fim."""
    n = (16 * versao + 128) * versao + 64
    if versao >= 2:
        k = versao // 7 + 2
        n -= (25 * k - 10) * k - 55
        if versao >= 7:
            n -= 36
    return n


def _funcao(versao: int) -> list[list[bool]]:
    """Módulos fixos do símbolo (localizadores, separadores, formato, temporização, alinhamento e versão), que não levam dados."""
    n = versao * 4 + 17
    f = [[False] * n for _ in range(n)]

    def bloco(r0: int, c0: int, altura: int, largura: int) -> None:
        for r in range(r0, r0 + altura):
            for c in range(c0, c0 + largura):
                f[r][c] = True

    bloco(0, 0, 9, 9)              # localizador de cima à esquerda, separador e as duas faixas de formato
    bloco(0, n - 8, 9, 8)          # localizador de cima à direita, separador e formato
    bloco(n - 8, 0, 8, 9)          # localizador de baixo à esquerda, separador, formato e o módulo escuro fixo
    for i in range(n):
        f[6][i] = f[i][6] = True   # temporização
    pos = _alinhamento(versao)
    for i, r in enumerate(pos):
        for j, c in enumerate(pos):
            if (i, j) not in ((0, 0), (0, len(pos) - 1), (len(pos) - 1, 0)):
                bloco(r - 2, c - 2, 5, 5)
    if versao >= 7:
        bloco(0, n - 11, 6, 3)     # informação de versão, nas duas cópias
        bloco(n - 11, 0, 3, 6)
    return f


# ---------------------------------------------------------------------------------------------- leitura da matriz

def _formato(m: list[list[bool]]) -> tuple[str, int]:
    """Nível de correção e máscara, pela cópia da informação de formato mais perto de um código válido (até 3 bits trocados)."""
    n = len(m)

    def bit(r: int, c: int) -> int:
        return 1 if m[r][c] else 0

    primeira = (sum(bit(i, 8) << i for i in range(6)) | bit(7, 8) << 6 | bit(8, 8) << 7 | bit(8, 7) << 8
                | sum(bit(8, 14 - i) << i for i in range(9, 15)))
    segunda = sum(bit(8, n - 1 - i) << i for i in range(8)) | sum(bit(n - 15 + i, 8) << i for i in range(8, 15))
    distancia, dados = min((bin(lido ^ codigo).count("1"), dados) for lido in (primeira, segunda) for codigo, dados in _FORMATOS.items())
    if distancia > 3:
        raise ErroDeLeitura("a informação de formato não confere com nenhum código válido")
    return _NIVEL_DO_FORMATO[dados >> 3], dados & 7


def _bloco_confere(bloco: list[int], n_correcao: int) -> bool:
    """Todas as síndromes zeradas: o bloco (dados e correção) é uma palavra do código Reed-Solomon, sem erro."""
    for i in range(n_correcao):
        raiz, s = _EXP[i], 0
        for byte in bloco:
            s = (_EXP[_LOG[s] + _LOG[raiz]] if s else 0) ^ byte
        if s:
            return False
    return True


# tabelas de caracteres que um segmento ECI pode declarar e que esta leitura conhece; sem ECI, os bytes são lidos como UTF-8 e,
# se não forem UTF-8 válido, como Latin-1, o padrão da norma
_TABELAS_ECI = {3: "iso-8859-1", 26: "utf-8"}


def _decodificar(dados: list[int], versao: int) -> str:
    """Os segmentos de dados (numérico, alfanumérico, byte e ECI) até o terminador. Uma tabela de caracteres declarada por ECI
    que não esteja em `_TABELAS_ECI` faz a leitura parar, em vez de devolver os bytes como outros caracteres."""
    bits = "".join(f"{b:08b}" for b in dados)
    pos = 0

    def ler(k: int) -> int:
        nonlocal pos
        if pos + k > len(bits):
            raise ErroDeLeitura("os dados acabam no meio de um segmento")
        valor = int(bits[pos:pos + k], 2)
        pos += k
        return valor

    faixa = 0 if versao <= 9 else 1 if versao <= 26 else 2
    pedacos: list[tuple[str | None, bytearray]] = [(None, bytearray())]   # (tabela declarada, bytes) a cada ECI
    while len(bits) - pos >= 4:
        saida = pedacos[-1][1]
        modo = ler(4)
        if modo == 0b0000:                       # terminador
            break
        if modo == 0b0111:                       # ECI: o número da tabela de caracteres dos segmentos seguintes
            primeiro = ler(8)
            if primeiro & 0x80 == 0:
                numero = primeiro
            elif primeiro & 0xC0 == 0x80:
                numero = (primeiro & 0x3F) << 8 | ler(8)
            elif primeiro & 0xE0 == 0xC0:
                numero = (primeiro & 0x1F) << 16 | ler(16)
            else:
                raise ErroDeLeitura("ECI inválido")
            if numero not in _TABELAS_ECI:
                raise ErroDeLeitura(f"a tabela de caracteres ECI {numero} não é conhecida por esta leitura")
            pedacos.append((_TABELAS_ECI[numero], bytearray()))
        elif modo == 0b0001:                     # numérico: 3 dígitos em 10 bits
            resta = ler((10, 12, 14)[faixa])
            for tamanho, largura in ((3, 10), (2, 7), (1, 4)):
                while resta >= tamanho:
                    valor = ler(largura)
                    if valor >= 10 ** tamanho:
                        raise ErroDeLeitura("dígito inválido")
                    saida += f"{valor:0{tamanho}d}".encode("ascii")
                    resta -= tamanho
        elif modo == 0b0010:                     # alfanumérico: 2 caracteres em 11 bits
            resta = ler((9, 11, 13)[faixa])
            while resta >= 2:
                valor = ler(11)
                if valor >= 45 * 45:
                    raise ErroDeLeitura("par alfanumérico inválido")
                saida += (_ALFANUMERICO[valor // 45] + _ALFANUMERICO[valor % 45]).encode("ascii")
                resta -= 2
            if resta:
                valor = ler(6)
                if valor >= 45:
                    raise ErroDeLeitura("caractere alfanumérico inválido")
                saida += _ALFANUMERICO[valor].encode("ascii")
        elif modo == 0b0100:                     # byte
            saida += bytes(ler(8) for _ in range(ler((8, 16, 16)[faixa])))
        else:
            raise ErroDeLeitura(f"modo {modo:04b} não suportado (kanji, anexo estruturado ou FNC1)")
    texto = ""
    for tabela, pedaco in pedacos:
        try:
            texto += pedaco.decode(tabela or "utf-8")
        except UnicodeDecodeError:
            if tabela:
                raise ErroDeLeitura(f"os bytes não são {tabela} válido") from None
            texto += pedaco.decode("iso-8859-1")
    return texto


def ler_matriz(m: list[list[bool]]) -> str:
    """O texto de um QR Code dado como matriz de módulos (True = escuro), na posição normal (localizadores em cima e à esquerda)."""
    n = len(m)
    if n < 21 or n > 177 or (n - 17) % 4 or any(len(linha) != n for linha in m):
        raise ErroDeLeitura(f"{n} módulos de lado não é o tamanho de um QR Code")
    for r0, c0 in ((0, 0), (0, n - 7), (n - 7, 0)):
        if sum(m[r0 + r][c0 + c] != _LOCALIZADOR[r][c] for r in range(7) for c in range(7)) > 3:
            raise ErroDeLeitura("faltam os três localizadores")
    versao = (n - 17) // 4
    nivel, mascara = _formato(m)
    funcao, inverte = _funcao(versao), _MASCARAS[mascara]
    bits: list[bool] = []
    direita = n - 1
    while direita >= 1:                         # colunas de duas em duas, da direita para a esquerda, subindo e descendo
        if direita == 6:
            direita = 5                         # a coluna 6 é a de temporização
        subindo = ((direita + 1) & 2) == 0
        for passo in range(n):
            r = n - 1 - passo if subindo else passo
            for c in (direita, direita - 1):
                if not funcao[r][c]:
                    bits.append(m[r][c] != inverte(r, c))
        direita -= 2
    total = _modulos_de_dados(versao) // 8
    palavras = [int("".join("1" if b else "0" for b in bits[8 * i:8 * i + 8]), 2) for i in range(total)]
    # as palavras vêm intercaladas entre os blocos: primeiro os dados de todos (os blocos curtos vêm antes), depois a correção
    n_blocos, n_correcao = _BLOCOS[nivel][versao], _CORRECAO_POR_BLOCO[nivel][versao]
    curtos = n_blocos - total % n_blocos
    dados_curto = total // n_blocos - n_correcao
    blocos: list[list[int]] = [[] for _ in range(n_blocos)]
    k = 0
    for i in range(dados_curto + 1):
        for j in range(n_blocos):
            if i < dados_curto or j >= curtos:
                blocos[j].append(palavras[k])
                k += 1
    for _ in range(n_correcao):
        for j in range(n_blocos):
            blocos[j].append(palavras[k])
            k += 1
    if not all(_bloco_confere(b, n_correcao) for b in blocos):
        raise ErroDeLeitura("os blocos de correção de erro não conferem com os dados")
    return _decodificar([byte for b in blocos for byte in b[:-n_correcao]], versao)


# ---------------------------------------------------------------------------------------------- imagem e PDF

def _matriz(im: Image.Image) -> list[list[bool]]:
    """Amostra o centro de cada módulo. O símbolo é a caixa do que é escuro, e o primeiro traço escuro da linha de cima (a borda
    do localizador de cima à esquerda) tem 7 módulos."""
    if im.mode in ("RGBA", "LA", "PA") or (im.mode == "P" and "transparency" in im.info):
        im = Image.alpha_composite(Image.new("RGBA", im.size, (255, 255, 255, 255)), im.convert("RGBA"))
    escuro = im.convert("L").point(lambda v: 255 if v < 128 else 0)
    caixa = escuro.getbbox()
    if caixa is None:
        raise ErroDeLeitura("a imagem não tem nada escuro")
    x0, y0, x1, y1 = caixa
    px = escuro.load()
    traco = 0
    while x0 + traco < x1 and px[x0 + traco, y0]:
        traco += 1
    if traco == 0:
        raise ErroDeLeitura("o canto de cima à esquerda não é um localizador")
    estimado = (x1 - x0) * 7 / traco
    n = min(range(21, 178, 4), key=lambda k: abs(k - estimado))
    if abs(n - estimado) > 2 or abs((y1 - y0) - (x1 - x0)) > (x1 - x0) / n:
        raise ErroDeLeitura("o desenho não tem as proporções de um QR Code")
    passo_x, passo_y = (x1 - x0) / n, (y1 - y0) / n
    return [[px[int(x0 + (c + 0.5) * passo_x), int(y0 + (r + 0.5) * passo_y)] > 0 for c in range(n)] for r in range(n)]


def ler_imagem(imagem: str | Path | bytes | Image.Image) -> list[str]:
    """O texto do QR Code da imagem, numa lista; vazia se a imagem não tiver um QR Code que esta leitura confirme."""
    if isinstance(imagem, (bytes, bytearray)):
        imagem = io.BytesIO(imagem)
    try:
        im = imagem if isinstance(imagem, Image.Image) else Image.open(imagem)
        return [ler_matriz(_matriz(im))]
    except (ErroDeLeitura, UnidentifiedImageError):
        return []


def _imagens_do_pdf(bruto: bytes):
    """As imagens gravadas no PDF como objetos de imagem com FlateDecode (cinza de 1 ou 8 bits, RGB de 8 bits) ou DCTDecode."""
    for m in re.finditer(rb"(?<!end)stream\r?\n", bruto):
        dic = bruto[bruto.rfind(b"obj", 0, m.start()):m.start()]
        if not re.search(rb"/Subtype\s*/Image\b", dic):
            continue

        def numero(chave: bytes) -> int | None:
            achado = re.search(rb"/" + chave + rb"\s+(\d+)\b(?!\s+\d+\s+R)", dic)
            return int(achado.group(1)) if achado else None

        largura, altura, bits, tamanho = (numero(k) for k in (b"Width", b"Height", b"BitsPerComponent", b"Length"))
        filtro = re.search(rb"/Filter\s*\[?\s*/(\w+)\s*\]?", dic)
        if largura is None or altura is None or filtro is None or re.search(rb"/Predictor\s+(?!1\b)\d+", dic):
            continue
        fim = m.end() + tamanho if tamanho is not None else bruto.find(b"endstream", m.end())
        dados = bruto[m.end():fim]
        if filtro.group(1) == b"DCTDecode":
            yield Image.open(io.BytesIO(dados))
            continue
        if filtro.group(1) != b"FlateDecode":
            continue
        cor = re.search(rb"/ColorSpace\s*/(DeviceGray|DeviceRGB)\b", dic)
        mascara = re.search(rb"/ImageMask\s+true", dic)
        modo = "1" if mascara else {(b"DeviceGray", 1): "1", (b"DeviceGray", 8): "L", (b"DeviceRGB", 8): "RGB"}.get(
            (cor.group(1) if cor else None, bits))
        if modo is None:
            continue
        cru = zlib.decompress(dados)
        esperado = (largura * {"1": 1, "L": 8, "RGB": 24}[modo] + 7) // 8 * altura
        if len(cru) < esperado:
            continue
        im = Image.frombytes(modo, (largura, altura), cru[:esperado])
        if re.search(rb"/Decode\s*\[\s*1(?:\.0*)?\s+0(?:\.0*)?\s*\]", dic):
            im = ImageOps.invert(im.convert("L"))
        yield im


def ler_pdf(pdf: str | Path | bytes) -> list[str]:
    """Os textos dos QR Codes das imagens gravadas no PDF, na ordem do arquivo (as imagens que não são QR Code ficam de fora)."""
    bruto = bytes(pdf) if isinstance(pdf, (bytes, bytearray)) else Path(pdf).read_bytes()
    lidos: list[str] = []
    for im in _imagens_do_pdf(bruto):
        lidos += ler_imagem(im)
    return lidos


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    arquivos = sys.argv[1:] if argv is None else argv
    if not arquivos:
        print(__doc__)
        return 2
    leu_todos = True
    for arquivo in arquivos:
        lidos = ler_pdf(arquivo) if arquivo.lower().endswith(".pdf") else ler_imagem(arquivo)
        print(f"{arquivo}: {' | '.join(lidos) if lidos else 'nenhum QR Code lido'}")
        leu_todos = leu_todos and bool(lidos)
    return 0 if leu_todos else 1


if __name__ == "__main__":
    sys.exit(main())
