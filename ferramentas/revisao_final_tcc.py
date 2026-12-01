#!/usr/bin/env python3
# ! Alteração de IA - Revisar: script novo (30/11/2026) que mede o documento do TCC para a revisão final, bloco a bloco (pré-textuais, capítulos 1 a 7, com o capítulo 6 em três partes, referências, glossário e apêndices): tamanho, frases e parágrafos longos, legibilidade pelo índice de Flesch adaptado ao português (Martins et al., 1996), conectivos e repetição de palavras entre frases vizinhas, frases quase iguais em seções diferentes, números repetidos em muitas seções, quanto detalhe de bastidor cada bloco carrega (nomes de arquivo, corridas, datas), o inventário de todas as datas por tipo de linha, a conciliação entre citações e referências, as siglas, e o formato do PDF e do Word (papel, margens, numeração das páginas, fontes). Também grava o texto visível de cada bloco para os leitores do painel de modelos.
# ! Motivo: o Eric pediu (30/11/2026) uma revisão final com métricas específicas e validadas, capítulo por capítulo, e a conferência das datas que aparecem no documento. Medir à mão ou pedir a um modelo que conte daria número sem origem; o script lê a mesma fonte que gera o Word (`Documentacao/TCC - ABNT 14724 - V1.md`), tira os comentários sem mudar o número das linhas, para cada achado apontar a linha certa, e não altera nada: só mede e grava o resultado.
"""Mede o documento do TCC para a revisão final. Não altera o documento.

Uso (na raiz do repositório; para as medidas do PDF, rodar sem -I, com o Python que tem o PyMuPDF):
    python ferramentas/revisao_final_tcc.py                         # resumo por bloco na tela
    python ferramentas/revisao_final_tcc.py --json saida.json       # todas as medidas num arquivo
    python ferramentas/revisao_final_tcc.py --pdf X.pdf --docx X.docx   # inclui o formato do PDF e do Word
    python ferramentas/revisao_final_tcc.py --leitura PASTA         # grava o texto visível de cada bloco (um arquivo por bloco)

Blocos: 00 pré-textuais; 01 a 05 capítulos 1 a 5; 06a seções 6.1 a 6.6; 06b seção 6.7; 06c seções 6.8 e 6.9;
07 conclusão; 08 referências; 09 glossário e apêndices.

Medidas e de onde vêm:
    índice de Flesch em português   248,835 - 1,015 x (palavras por frase) - 84,6 x (sílabas por palavra), de Martins et al.
                                    (1996); as sílabas são contadas por regra (ditongos e hiatos), não por dicionário, então
                                    o valor é uma estimativa e serve para comparar os blocos entre si
    frase longa                     40 palavras ou mais (limiar do script, ajustável por --frase-longa)
    conectivos por mil palavras     lista fixa do script (aditivos, adversativos, causais, conclusivos, concessivos,
                                    temporais e explicativos), no espírito das medidas de conectivos do Coh-Metrix-Port
    palavra repetida entre vizinhas proporção de pares de frases seguidas que repetem ao menos uma palavra de conteúdo
    frase quase igual               a frase menor tem 60% ou mais dos seus trios de palavras dentro da outra, e as duas
                                    estão em seções de segundo nível diferentes
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import unicodedata
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / "Documentacao" / "TCC - ABNT 14724 - V1.md"

BLOCOS = {
    "00": "Pré-textuais (capa, agradecimentos, resumo, abstract e lista de siglas)",
    "01": "1 Introdução",
    "02": "2 Objetivos",
    "03": "3 Justificativa",
    "04": "4 Fundamentação teórica",
    "05": "5 Metodologia",
    "06a": "6 Resultados e discussão: abertura e seções 6.1 a 6.6",
    "06b": "6 Resultados e discussão: seção 6.7",
    "06c": "6 Resultados e discussão: seções 6.8 e 6.9",
    "07": "7 Conclusão",
    "08": "Referências",
    "09": "Glossário e apêndices",
}

# Constantes do índice de Flesch adaptado ao português do Brasil (Martins et al., 1996).
FLESCH_BASE, FLESCH_POR_FRASE, FLESCH_POR_SILABA = 248.835, 1.015, 84.6

TIPOS_DE_PROSA = ("paragrafo", "lista", "citacao", "glossario")


# ------------------------------------------------------------------------------------------ leitura da fonte
@dataclass
class Linha:
    numero: int   # número da linha no arquivo-fonte (os comentários saem sem mudar a contagem)
    texto: str    # texto visível, já sem comentário
    tipo: str     # titulo, paragrafo, lista, citacao, tabela_titulo, tabela, tabela_sep, figura, fonte, referencia, glossario, sigla, dados, vazio
    parte: str    # título de primeiro nível em que a linha está (ou CAPA)
    secao: str    # número da seção mais funda (6.7.1) ou o nome da parte sem número (RESUMO, APÊNDICE C)
    bloco: str    # bloco do painel (00, 01, ..., 06a, 06b, 06c, 07, 08, 09)


def sem_comentarios(md: str) -> str:
    """Tira os comentários HTML; cada comentário vira as quebras de linha que tinha, para o número das linhas não mudar."""
    return re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), md, flags=re.S)


def limpar(linha: str) -> str:
    t = re.sub(r"[ \t]{2,}", " ", linha.strip())
    return re.sub(r" +([.,;:!?)])", r"\1", t)


def bloco_de(parte: str, secao: str) -> str:
    m = re.match(r"^(\d+)\b", parte)
    if m:
        n = int(m.group(1))
        if n == 6:
            if re.match(r"^6\.7(\.|$)", secao):
                return "06b"
            if re.match(r"^6\.[89](\.|$)", secao):
                return "06c"
            return "06a"
        return f"{n:02d}"
    if parte.startswith("REFERÊNCIAS"):
        return "08"
    if parte.startswith(("GLOSSÁRIO", "APÊNDICE", "ANEXO", "ÍNDICE")):
        return "09"
    return "00"


def secao2(secao: str) -> str:
    """Seção de segundo nível (6.7.1 vira 6.7); parte sem número fica como está."""
    m = re.match(r"^\d+(?:\.\d+)?", secao)
    return m.group(0) if m else secao


def linhas_classificadas(md: str) -> list[Linha]:
    saida: list[Linha] = []
    parte, secao, em_dados = "CAPA", "CAPA", False
    for numero, bruta in enumerate(sem_comentarios(md).split("\n"), 1):
        texto = limpar(bruta)
        m = re.match(r"^(#{1,6})\s+(.*\S)\s*$", texto)
        if m:
            nivel, titulo = len(m.group(1)), m.group(2)
            em_dados = titulo == "Dados"
            if nivel == 1:
                parte = titulo
            n = re.match(r"^(\d+(?:\.\d+)*)\s+", titulo)
            if n:
                secao = n.group(1)
            elif nivel == 1:
                secao = titulo.split(" - ")[0]
            tipo = "titulo"
        elif not texto:
            tipo = "vazio"
        elif em_dados and texto.startswith("- **"):
            tipo = "dados"
        elif texto.startswith("Tabela:"):
            tipo = "tabela_titulo"
        elif texto.startswith("|"):
            tipo = "tabela_sep" if re.fullmatch(r"[|\s:-]+", texto) else "tabela"
        elif texto.startswith("!["):
            tipo = "figura"
        elif texto.startswith("Fonte:"):
            tipo = "fonte"
        elif parte.startswith("REFERÊNCIAS"):
            tipo = "referencia"
        elif parte.startswith("GLOSSÁRIO") and texto.startswith("**"):
            tipo = "glossario"
        elif parte.startswith("LISTA DE") and texto.startswith("- "):
            tipo = "sigla"
        elif texto.startswith("- "):
            tipo = "lista"
        elif texto.startswith(">"):
            tipo = "citacao"
        else:
            tipo = "paragrafo"
        saida.append(Linha(numero, texto, tipo, parte, secao, bloco_de(parte, secao)))
    return saida


# ------------------------------------------------------------------------------------- frases, palavras, sílabas
def texto_de_prosa(texto: str, crase: str = "cod") -> str:
    """Texto pronto para contar: sem a marcação de negrito e itálico; cada trecho entre crases vira uma palavra só."""
    t = re.sub(r"`[^`]*`", crase, texto)
    t = t.replace("**", "").replace("__", "")
    t = re.sub(r"(?<![\w*])\*(?=\S)|(?<=\S)\*(?![\w*])", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    if t.startswith(("- ", "> ")):
        t = t[2:]
    return t.strip()


PONTO = "․"   # ponto que não fecha frase (abreviatura); volta a ser ponto comum na saída
_PROTEGER = [
    re.compile(r"\bet al\.", re.I),
    re.compile(r"\b(?:p|pp|n|v|f|cap|fig|tab|eq|sec|art|ed)\.(?= ?\d)", re.I),
    re.compile(r"\b(?:cf|vs|i\.e|e\.g|ex|obs|aprox|máx|mín|Dr|Dra|Prof|Profa|Sr|Sra)\."),
    re.compile(r"\bMe\.(?= [A-ZÀ-Ý])"),
    re.compile(r"\b[A-ZÀ-Ý]\.(?= [A-ZÀ-Ý])"),
]
_FIM_DE_FRASE = re.compile(r"[.!?]+[\"”’)\]]*(?=\s+[A-ZÀ-ÖØ-Þ\"“‘(\[0-9]|\s*$)")


def frases(texto: str) -> list[str]:
    t = texto_de_prosa(texto, crase="cod") if ("`" in texto or "*" in texto) else texto.strip()
    for rx in _PROTEGER:
        t = rx.sub(lambda m: m.group(0).replace(".", PONTO), t)
    saida, inicio = [], 0
    for m in _FIM_DE_FRASE.finditer(t):
        trecho = t[inicio:m.end()].strip()
        if trecho:
            saida.append(trecho.replace(PONTO, "."))
        inicio = m.end()
    resto = t[inicio:].strip()
    if resto:
        saida.append(resto.replace(PONTO, "."))
    return saida


_PALAVRA = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[.,][0-9]+)*(?:[-'’][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)*")


def palavras(texto: str) -> list[str]:
    return _PALAVRA.findall(texto)


_VOGAIS = set("aeiouyáàâãéêíóôõúü")
_ACENTOS = set("áéíóúâêô")
_ABERTAS = set("aáàâãeéêoóôõ")


def _ditongo(p: str, v: str, ultimo: bool, depois: str, fim: bool, tem_acento: bool) -> bool:
    if v in "íú" or p in "íú":                       # hiato marcado pelo acento: saída, saúde, período
        return False
    if (p, v) in (("ã", "o"), ("ã", "e"), ("õ", "e")):   # não, mãe, ações
        return True
    if p == v:                                         # veem, voo
        return False
    if (v in "iuy" and p in _ABERTAS) or (p, v) in (("u", "i"), ("i", "u")):
        # ditongo decrescente (causa, feito, muito), a não ser que o i ou o u feche a sílaba com l, m, n, r ou z
        # (ainda, cair, raiz, ruim) ou venha antes de nh (rainha)
        if ultimo:
            if depois[:2] == "nh":
                return False
            d = depois[:1]
            if d and d in "lmnrz" and (len(depois) == 1 or depois[1] not in _VOGAIS):
                return False
        return True
    if p in "iu" and v in "aeo" and ultimo and fim and tem_acento:
        return True                                    # ditongo crescente no fim de palavra acentuada: história, série, água
    return False


def silabas(palavra: str) -> int:
    """Número de sílabas de uma palavra em português, por regra (estimativa: não usa dicionário)."""
    p = palavra.lower()
    partes = [x for x in re.split(r"[-'’]", p) if x]
    if len(partes) > 1:
        return sum(silabas(x) for x in partes)
    p = re.sub(r"[^a-zà-ÿ]", "", p)
    if not p:
        return 0
    if p in ("ao", "aos"):
        return 1
    tem_acento = any(c in _ACENTOS for c in p)
    p = re.sub(r"([qg])[uü](?=[aeiouáàâãéêíóôõ])", r"\1", p)   # u de que, qui, gue, gui, qua, gua não forma sílaba
    n, i, tamanho = 0, 0, len(p)
    while i < tamanho:
        if p[i] not in _VOGAIS:
            i += 1
            continue
        j = i
        while j < tamanho and p[j] in _VOGAIS:
            j += 1
        grupo, depois = p[i:j], p[j:j + 2]
        fim = j == tamanho or p[j:] == "s"
        n += 1
        for a in range(1, len(grupo)):
            if not _ditongo(grupo[a - 1], grupo[a], a == len(grupo) - 1, depois, fim, tem_acento):
                n += 1
        i = j
    return max(n, 1)


def flesch_pt(n_palavras: int, n_frases: int, n_silabas: int, n_palavras_com_silaba: int | None = None) -> float:
    """Índice de Flesch adaptado ao português (Martins et al., 1996)."""
    if not n_palavras or not n_frases:
        return 0.0
    base_silabas = n_palavras_com_silaba or n_palavras
    return FLESCH_BASE - FLESCH_POR_FRASE * (n_palavras / n_frases) - FLESCH_POR_SILABA * (n_silabas / base_silabas)


def faixa_flesch(valor: float) -> str:
    if valor >= 75:
        return "muito fácil"
    if valor >= 50:
        return "fácil"
    if valor >= 25:
        return "pouco difícil"
    return "muito difícil"


# ------------------------------------------------------------------------------------------- medidas do bloco
CONECTIVOS = sorted([
    "além disso", "ademais", "bem como", "não só", "mas também", "tampouco", "também", "ainda",
    "mas", "porém", "contudo", "todavia", "entretanto", "no entanto", "ao contrário", "por outro lado", "em contrapartida",
    "porque", "pois", "já que", "visto que", "uma vez que", "dado que", "por isso", "por causa", "devido a", "em razão de",
    "portanto", "logo", "assim", "então", "por conseguinte", "consequentemente", "dessa forma", "desse modo", "com isso",
    "caso", "desde que", "a menos que", "contanto que", "a não ser que",
    "embora", "apesar de", "ainda que", "mesmo que", "se bem que",
    "quando", "enquanto", "antes de", "depois de", "após", "assim que", "logo que", "até que", "em seguida", "depois",
    "por fim", "finalmente", "primeiro",
    "ou seja", "isto é", "por exemplo", "em outras palavras", "a saber", "quer dizer",
    "para que", "a fim de", "de modo que", "de forma que",
    "tal como", "assim como", "do mesmo modo", "da mesma forma",
], key=len, reverse=True)
_CONECTIVO = re.compile(r"(?<![\wÀ-ÿ])(?:" + "|".join(re.escape(c) for c in CONECTIVOS) + r")(?![\wÀ-ÿ])", re.I)

VAZIAS = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pelo pela pelos pelas para com sem sob sobre
entre até após desde contra ante perante que qual quais quem cujo cuja onde quando como porque pois mas porém e ou nem se
não sim já ainda também só apenas mais menos muito muita muitos muitas pouco pouca cada todo toda todos todas outro outra
outros outras mesmo mesma mesmos mesmas esse essa esses essas este esta estes estas isso isto aquele aquela aquilo ele ela
eles elas seu sua seus suas meu minha nosso nossa lhe lhes ser é são foi foram era eram está estão estava estavam ter tem
têm tinha tinham há havia fica ficam ficou pode podem deve devem faz fazem fez sendo tendo ao aos à às num numa nesse nessa
neste nesta nisso nisto dele dela deles delas dessa desse desta deste disso disto aqui ali lá assim então logo quanto
quanta tal tais vez vezes dois duas três quatro cinco cod""".split())


def _conteudo(frase: str) -> set[str]:
    saida = set()
    for p in palavras(frase.lower()):
        if len(p) < 4 or p in VAZIAS or any(c.isdigit() for c in p):
            continue
        saida.add(p[:-1] if p.endswith("s") and len(p) > 4 else p)
    return saida


_CRASE = re.compile(r"`[^`]+`")
_ARQUIVO = re.compile(r"[\\/]|\.(?:py|json|jsonl|md|ps1|exe|docx|pdf|png|yml|yaml|txt|html|php|sql|cmd|bat)\b")
_CORRIDA = re.compile(r"\bcorridas? \d+[a-z]?\b", re.I)


def medir_bloco(linhas: list[Linha], frase_longa: int = 40, paragrafo_longo: int = 200) -> dict:
    prosa = [l for l in linhas if l.tipo in TIPOS_DE_PROSA]
    fr: list[tuple[Linha, str, int]] = []
    paragrafos: list[tuple[int, Linha]] = []
    for l in prosa:
        t = texto_de_prosa(l.texto)
        if l.tipo == "paragrafo":
            paragrafos.append((len(palavras(t)), l))
        for f in frases(t):
            n = len(palavras(f))
            if n:
                fr.append((l, f, n))
    tokens = [p for _, f, _ in fr for p in palavras(f)]
    alfabeticas = [p for p in tokens if not any(c.isdigit() for c in p) and p != "cod"]
    n_silabas = sum(silabas(p) for p in alfabeticas)
    n_letras = sum(sum(c.isalpha() for c in p) for p in alfabeticas)
    tamanhos = sorted(n for _, _, n in fr)
    texto_todo = " ".join(f for _, f, _ in fr)
    conteudos = [_conteudo(f) for _, f, _ in fr]
    pares = max(len(fr) - 1, 0)
    com_repeticao = sum(1 for i in range(pares) if conteudos[i] & conteudos[i + 1])
    todas = [l for l in linhas if l.tipo not in ("vazio",)]
    crases = [c for l in todas for c in _CRASE.findall(l.texto)]
    longas = [x for x in fr if x[2] >= frase_longa]
    flesch = flesch_pt(len(tokens), len(fr), n_silabas, len(alfabeticas))
    return {
        "palavras_no_texto": len(tokens),
        "palavras_em_tabelas": sum(len(palavras(texto_de_prosa(l.texto))) for l in linhas if l.tipo == "tabela"),
        "frases": len(fr),
        "paragrafos": len(paragrafos),
        "palavras_por_frase_media": round(statistics.mean(tamanhos), 1) if tamanhos else 0,
        "palavras_por_frase_mediana": statistics.median(tamanhos) if tamanhos else 0,
        "palavras_por_frase_p90": tamanhos[int(0.9 * (len(tamanhos) - 1))] if tamanhos else 0,
        "frases_longas": len(longas),
        "frases_longas_pct": round(100 * len(longas) / len(fr), 1) if fr else 0,
        "palavras_por_paragrafo_media": round(statistics.mean(n for n, _ in paragrafos), 1) if paragrafos else 0,
        "paragrafos_longos": sum(1 for n, _ in paragrafos if n >= paragrafo_longo),
        "silabas_por_palavra": round(n_silabas / len(alfabeticas), 3) if alfabeticas else 0,
        "letras_por_palavra": round(n_letras / len(alfabeticas), 2) if alfabeticas else 0,
        "flesch_pt": round(flesch, 1),
        "faixa_flesch": faixa_flesch(flesch) if fr else "",
        "conectivos_por_mil": round(1000 * len(_CONECTIVO.findall(texto_todo)) / len(tokens), 1) if tokens else 0,
        "pares_vizinhos_com_palavra_repetida_pct": round(100 * com_repeticao / pares, 1) if pares else 0,
        "figuras": sum(1 for l in linhas if l.tipo == "figura"),
        "tabelas": sum(1 for l in linhas if l.tipo == "tabela_titulo"),
        "linhas_de_tabela": sum(1 for l in linhas if l.tipo == "tabela"),
        "trechos_entre_crases": len(crases),
        "trechos_entre_crases_por_mil": round(1000 * len(crases) / len(tokens), 1) if tokens else 0,
        "nomes_de_arquivo_ou_caminho": sum(1 for c in crases if _ARQUIVO.search(c)),
        "mencoes_a_corridas": sum(len(_CORRIDA.findall(l.texto)) for l in todas),
        "maiores_frases": [{"linha": l.numero, "secao": l.secao, "palavras": n, "inicio": f[:110]}
                           for l, f, n in sorted(fr, key=lambda x: -x[2])[:8]],
        "maiores_paragrafos": [{"linha": l.numero, "secao": l.secao, "palavras": n, "inicio": texto_de_prosa(l.texto)[:90]}
                               for n, l in sorted(paragrafos, key=lambda x: -x[0])[:5]],
    }


# ------------------------------------------------------------------------------------------------------ datas
_MESES = "janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
_ABREV = "jan|fev|mar|abr|maio|jun|jul|ago|set|out|nov|dez"
PADROES_DE_DATA = [
    ("acesso em", re.compile(r"(?<=Acesso em: )\d{1,2}º? (?:%s)\.? \d{4}" % _ABREV)),
    ("dd/mm/aaaa", re.compile(r"(?<![\d/])(?:\d{1,2}(?:/\d{1,2})? (?:a|e) )?\d{1,2}/\d{1,2}/\d{4}(?!\d)")),
    ("dd de mês", re.compile(r"(?<!\d)(?:\d{1,2}º? (?:a|e) )?\d{1,2}º? de (?:%s)(?: de \d{4})?\b" % _MESES, re.I)),
    ("mês de aaaa", re.compile(r"\b(?:%s) de \d{4}\b" % _MESES, re.I)),
    ("dd mmm aaaa", re.compile(r"(?<!\d)\d{1,2}º? (?:%s)\.? \d{4}\b" % _ABREV)),
    ("dd/mm", re.compile(r"(?:(?<=\bem )|(?<=\bde )|(?<=\bdesde )|(?<=\baté )|(?<=\bdia )|(?<=\())"
                         r"(?:\d{1,2} (?:a|e) )?(\d{1,2})/(\d{1,2})(?![\d/])")),
    ("aaaammdd", re.compile(r"(?<!\d)20\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])(?!\d)")),
    ("hora ou duração", re.compile(r"(?<![\w.:])\d{1,3}h\d{2}\b|(?<![\w.:])(?:[01]?\d|2[0-3]):[0-5]\d\b(?![:\w])")),
]


def inventario_de_datas(linhas: list[Linha]) -> list[dict]:
    """Todas as datas e horas do texto visível, com a linha, o bloco, a seção e o tipo de linha em que estão."""
    saida = []
    for l in linhas:
        if l.tipo == "vazio":
            continue
        ocupado: list[tuple[int, int]] = []
        for nome, rx in PADROES_DE_DATA:
            for m in rx.finditer(l.texto):
                if nome == "dd/mm" and not (1 <= int(m.group(1)) <= 31 and 1 <= int(m.group(2)) <= 12):
                    continue
                ini, fim = m.span()
                if any(ini < f and fim > i for i, f in ocupado):
                    continue
                ocupado.append((ini, fim))
                saida.append({"linha": l.numero, "bloco": l.bloco, "secao": l.secao, "tipo": l.tipo, "padrao": nome,
                              "texto": m.group(0), "contexto": l.texto[max(0, ini - 60): fim + 50]})
    return sorted(saida, key=lambda d: d["linha"])


# ------------------------------------------------------------------------------------- citações e referências
def sem_acento(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


def chave_de_autor(nome: str) -> str:
    n = re.sub(r"\s+et al\.?$", "", nome.strip())
    n = re.split(r"\s*;\s*|\s+e\s+|\s*&\s*|,\s*", n)[0]
    return sem_acento(n).upper().strip()


_ANO = r"(?:1[89]|20)\d{2}[a-z]?"
_PARENTESES = re.compile(r"\(([^()]*\b" + _ANO + r"\b[^()]*)\)")
_PEDACO = re.compile(r"^(?:(?:cf\.|ver|apud|e\.g\.)\s+)?(?P<autores>[A-ZÀ-Ý][^,\d]*?)"
                     r"(?:,\s*(?P<inicial>[A-ZÀ-Ý])\.(?:\s?[A-ZÀ-Ý]\.)*(?:\s+et al\.)?)?,\s*\[?(?P<ano>" + _ANO + r")\b")
_NARRATIVA = re.compile(r"(?P<autores>[A-ZÀ-Ý][A-Za-zà-ÿ'’-]+(?:, (?P<inicial>[A-ZÀ-Ý])\.(?: ?[A-ZÀ-Ý]\.)*)?"
                        r"(?:(?:, | e | & )[A-ZÀ-Ý][A-Za-zà-ÿ'’-]+)*(?: et al\.)?) "
                        r"\(\[?(?P<ano>" + _ANO + r")\]?(?=[,;)])")


# ! Alteração de IA - Revisar: (30/11/2026) a caixa da chamada passa a ter quatro leituras: sigla de entidade, maiúsculas,
# só a inicial maiúscula (que aceita LaToza, McNemar e nomes de entidade como "OpenTelemetry GenAI SIG") e misturada.
# ! Motivo: a regra antiga dava "mista" a todo nome com maiúscula no meio e "maiúsculas" a (ISTQB, 2023), que é sigla e fica em
# maiúsculas pela NBR 10520 de 2023; depois da troca da caixa na fonte, a contagem acusava 28 mistas e 7 maiúsculas sem haver erro.
SIGLAS_DE_ENTIDADE = {"ISTQB", "BSTQB", "ABNT", "IEEE", "ISO", "IEC", "W3C", "OWASP", "IBGE", "UNICID"}


def _caixa(autores: str) -> str:
    sem_expressao = re.sub(r"\bet al\.?", "", autores.replace("*", ""))
    nomes = [p for p in re.findall(r"[A-Za-zÀ-ÿ0-9'’-]+", sem_expressao) if len(p) >= 2 and p not in ("e", "de", "da", "do")]
    if not nomes:
        return "mista"
    if all(p in SIGLAS_DE_ENTIDADE for p in nomes):
        return "sigla"
    em_caixa_alta = [p for p in nomes if p.upper() == p and any(c.isalpha() for c in p)]
    if len(em_caixa_alta) == len(nomes):
        return "maiusculas"
    meio_em_caixa_alta = any(re.search(r"[A-ZÀ-Ý]{3,}", p) for p in nomes if p not in em_caixa_alta)
    if not meio_em_caixa_alta and all(len(p) <= 3 or p in SIGLAS_DE_ENTIDADE for p in em_caixa_alta):
        return "minusculas"
    return "mista"


def citacoes(linhas: list[Linha]) -> list[dict]:
    """Chamadas de citação no texto: entre parênteses, (AUTOR, 2025), e no corpo da frase, Autor (2025)."""
    saida = []
    for l in linhas:
        if l.tipo in ("referencia", "dados", "vazio", "titulo", "sigla"):
            continue
        # ! Alteração de IA - Revisar: (30/11/2026) o "et al." em itálico da fonte (*et al.*) é lido como "et al.".
        # ! Motivo: com os asteriscos, o nome do autor saía "ALIZADEH *ET AL.*" e a chamada no corpo da frase não casava.
        texto = l.texto.replace("*et al.*", "et al.")
        for m in _PARENTESES.finditer(texto):
            pendente = None
            for pedaco in m.group(1).split(";"):
                p = pedaco.strip()
                c = _PEDACO.match(p)
                if c:
                    autores = c["autores"].strip()
                    if pendente:
                        autores = pendente + "; " + autores
                    saida.append({"autor": chave_de_autor(autores), "ano": c["ano"], "linha": l.numero, "inicial": c["inicial"] or "",
                                  "outros": [], "forma": "parenteses", "caixa": _caixa(autores), "como_esta": f"({p})"})
                    pendente = None
                elif re.fullmatch(r"[A-ZÀ-Ý][A-Za-zÀ-ÿ'’ .-]+", p):
                    pendente = f"{pendente}; {p}" if pendente else p   # (NATELLA; COTRONEO; MADEIRA, 2016): vale o primeiro
                else:
                    pendente = None
        for m in _NARRATIVA.finditer(texto):
            nomes = [sem_acento(n).upper() for n in re.findall(r"[A-ZÀ-Ý][A-Za-zà-ÿ'’-]+", m["autores"])]
            saida.append({"autor": chave_de_autor(m["autores"]), "ano": m["ano"], "linha": l.numero, "inicial": m["inicial"] or "",
                          "outros": nomes[1:], "forma": "texto", "caixa": "", "como_esta": m.group(0) + ")"})
    return saida


def referencias(linhas: list[Linha]) -> list[dict]:
    saida = []
    for l in linhas:
        if l.tipo != "referencia":
            continue
        cabeca = re.split(r"[,.]", l.texto, maxsplit=1)[0].strip()
        autor = sem_acento(cabeca).upper()
        corpo = re.split(r"Disponível em:|DOI:|Acesso em:", l.texto, maxsplit=1)[0]
        primeiro = re.search(r",\s*\[?(" + _ANO + r")\??\]?\.", corpo)
        anos = [primeiro.group(1)] if primeiro else re.findall(r"\b" + _ANO + r"\b", corpo)
        inicial = re.match(r"^[^,.]+,\s*([A-ZÀ-Ý])", l.texto)
        alternativas = {autor.split(" ")[0]} | {sem_acento(s).upper() for s in re.findall(r"\(([A-ZÀ-Ý][\wÀ-ÿ.&-]+)\)", cabeca)}
        saida.append({"autor": autor, "ano": anos[-1] if anos else "s.d.", "linha": l.numero,
                      "inicial": inicial.group(1) if inicial else "", "alternativas": sorted(alternativas), "inicio": l.texto[:110]})
    return saida


def conciliar(cit: list[dict], ref: list[dict]) -> dict:
    def bate(c: dict, x: dict) -> bool:
        mesmo_autor = c["autor"] == x["autor"] or c["autor"] in x["alternativas"] or x["autor"] in c.get("outros", [])
        mesma_inicial = not c.get("inicial") or not x.get("inicial") or c["inicial"] == x["inicial"]
        return c["ano"] == x["ano"] and mesmo_autor and mesma_inicial

    sem_ref: dict[tuple[str, str], list[int]] = {}
    for c in cit:
        if not any(bate(c, x) for x in ref):
            sem_ref.setdefault((c["autor"], c["ano"]), []).append(c["linha"])
    sem_cit = [x for x in ref if not any(bate(c, x) for c in cit)]
    return {
        "chamadas_no_texto": len(cit),
        "obras_citadas": len({(c["autor"], c["ano"]) for c in cit}),
        "referencias_na_lista": len(ref),
        "citadas_sem_referencia": [{"autor": a, "ano": y, "linhas": sorted(set(ls))} for (a, y), ls in sorted(sem_ref.items())],
        "referencias_sem_citacao": [{"autor": x["autor"], "ano": x["ano"], "linha": x["linha"]} for x in sem_cit],
    }


def caixa_das_chamadas(linhas: list[Linha]) -> dict:
    """Quantas chamadas entre parênteses estão em caixa alta, em caixa baixa ou misturadas (a NBR 10520 mudou a regra em 2023)."""
    contagem = Counter({"maiusculas": 0, "minusculas": 0, "mista": 0, "sigla": 0})
    exemplos: dict[str, list[str]] = {"minusculas": [], "mista": []}
    for c in citacoes(linhas):
        if c["forma"] != "parenteses":
            continue
        contagem[c["caixa"]] += 1
        if c["caixa"] in exemplos and len(exemplos[c["caixa"]]) < 12:
            exemplos[c["caixa"]].append(f'linha {c["linha"]}: {c["como_esta"]}')
    return {**contagem, "exemplos": exemplos}


# ---------------------------------------------------------------------------------------------- repetição
def frases_quase_iguais(linhas: list[Linha], minimo_de_palavras: int = 12, limiar: float = 0.6) -> list[dict]:
    itens = []
    for l in linhas:
        if l.tipo not in ("paragrafo", "lista"):
            continue
        for f in frases(texto_de_prosa(l.texto)):
            toks = [p.lower() for p in palavras(f)]
            if len(toks) < minimo_de_palavras:
                continue
            itens.append((secao2(l.secao), l.numero, f, {tuple(toks[i:i + 3]) for i in range(len(toks) - 2)}))
    indice: dict[tuple, list[int]] = defaultdict(list)
    for i, item in enumerate(itens):
        for trio in item[3]:
            indice[trio].append(i)
    comuns: Counter = Counter()
    for ids in indice.values():
        if len(ids) > 60:   # trio muito comum ("o agente de qa"): não diz nada e explodiria a conta
            continue
        for a in range(len(ids)):
            for b in range(a + 1, len(ids)):
                comuns[(ids[a], ids[b])] += 1
    pares = []
    for (a, b), n in comuns.items():
        sa, la, fa, ta = itens[a]
        sb, lb, fb, tb = itens[b]
        if sa == sb:
            continue
        contido = n / min(len(ta), len(tb))
        if contido >= limiar:
            pares.append({"secao_a": sa, "linha_a": la, "frase_a": fa[:170], "secao_b": sb, "linha_b": lb,
                          "frase_b": fb[:170], "contido": round(contido, 2)})
    return sorted(pares, key=lambda p: (-p["contido"], p["linha_a"], p["linha_b"]))


_NUMEROS = [re.compile(r"\b\d+ de \d+\b"), re.compile(r"\d+(?:,\d+)?\s?%"),
            re.compile(r"(?<![\d.,/])\d+,\d+(?![\d,/])(?!\s?%)")]


def numeros_repetidos(linhas: list[Linha], minimo_de_secoes: int = 4) -> list[dict]:
    """Números de resultado (com vírgula, porcentagem ou "N de M") ditos em muitas seções de segundo nível diferentes."""
    onde: dict[str, set[str]] = defaultdict(set)
    vezes: Counter = Counter()
    for l in linhas:
        if l.tipo not in ("paragrafo", "lista", "citacao", "glossario", "tabela", "tabela_titulo"):
            continue
        ocupado: list[tuple[int, int]] = []
        for rx in _NUMEROS:
            for m in rx.finditer(l.texto):
                ini, fim = m.span()
                if any(ini < f and fim > i for i, f in ocupado):
                    continue
                ocupado.append((ini, fim))
                numero = re.sub(r"\s+%", "%", m.group(0))
                onde[numero].add(secao2(l.secao))
                vezes[numero] += 1
    saida = [{"numero": n, "secoes": sorted(s), "vezes": vezes[n]} for n, s in onde.items() if len(s) >= minimo_de_secoes]
    return sorted(saida, key=lambda x: (-len(x["secoes"]), -x["vezes"], x["numero"]))


# -------------------------------------------------------------------------------------------------- siglas
_ROMANOS = re.compile(r"^(?:I{1,3}|IV|V|VI{0,3}|IX|X)$")


def siglas(linhas: list[Linha]) -> dict:
    listadas = {}
    for l in linhas:
        if l.tipo == "sigla":
            m = re.match(r"^- \*\*([^*]+)\*\*", l.texto)
            if m:
                listadas[m.group(1).strip()] = l.numero
    usadas: Counter = Counter()
    for l in linhas:
        if l.tipo in ("sigla", "referencia", "dados", "vazio") or l.bloco in ("00", "08"):
            continue
        for s in re.findall(r"(?<![\w-])[A-Z][A-Z0-9]{1,}(?:-[A-Z0-9]+)*(?![\w-])", re.sub(r"`[^`]*`", " ", l.texto)):
            if not _ROMANOS.match(s) and not s.isdigit():
                usadas[s] += 1
    return {
        "na_lista": len(listadas),
        "usadas_sem_estar_na_lista": sorted(((s, n) for s, n in usadas.items() if s not in listadas and n >= 2),
                                            key=lambda x: (-x[1], x[0])),
        "na_lista_sem_uso_no_texto": sorted(s for s in listadas if usadas[s] == 0),
    }


# --------------------------------------------------------------------------------------- formato (PDF e Word)
def formato_pdf(caminho: Path, titulos_de_parte: list[str] | None = None) -> dict:
    """Papel, margens, numeração das páginas, fontes, títulos sozinhos no pé da página e legendas longe da figura."""
    try:
        import pymupdf
    except ImportError:
        return {"erro": "PyMuPDF não instalado neste Python: rode sem -I, com o Python que tem o pacote"}
    cm = 72 / 2.54
    doc = pymupdf.open(caminho)
    fontes: Counter = Counter()
    fora_da_margem, numeros, titulos_no_pe, legendas_sem_figura, pagina_de = [], [], [], [], {}
    alvo = {t.upper(): t for t in (titulos_de_parte or [])}
    largura = altura = 0.0
    for n, pg in enumerate(doc, 1):
        largura, altura = pg.rect.width, pg.rect.height
        linhas_txt, caixas, tem_imagem = [], [], False
        for b in pg.get_text("dict")["blocks"]:
            if b["type"] != 0:
                caixas.append(b["bbox"])
                tem_imagem = True
                continue
            for ln in b["lines"]:
                t = "".join(s["text"] for s in ln["spans"]).strip()
                if not t:
                    continue
                x0, y0, x1, y1 = ln["bbox"]
                if re.fullmatch(r"\d{1,3}", t) and y1 < 3 * cm and x0 > largura / 2:
                    numeros.append({"pagina": n, "impresso": int(t), "da_borda_direita_cm": round((largura - x1) / cm, 2),
                                    "do_topo_cm": round(y0 / cm, 2)})
                    continue
                linhas_txt.append((y0, x0, x1, y1, t))
                caixas.append((x0, y0, x1, y1))
                for s in ln["spans"]:
                    if s["text"].strip():
                        fontes[(s["font"], round(s["size"] * 2) / 2)] += len(s["text"])
        if tem_imagem is False:
            tem_imagem = bool(pg.get_drawings()) and any(len(d.get("items", [])) > 40 for d in pg.get_drawings())
        if caixas:
            esq = min(c[0] for c in caixas) / cm
            topo = min(c[1] for c in caixas) / cm
            dir_ = (largura - max(c[2] for c in caixas)) / cm
            pe = (altura - max(c[3] for c in caixas)) / cm
            problemas = [f"{nome} {valor:.2f} cm" for nome, valor, minimo in
                         (("esquerda", esq, 3.0), ("topo", topo, 3.0), ("direita", dir_, 2.0), ("pé", pe, 2.0))
                         if valor < minimo - 0.15]
            if problemas:
                fora_da_margem.append({"pagina": n, "margens": problemas})
        linhas_txt.sort()
        for _, _, _, _, t in linhas_txt:
            chave = t.upper()
            if chave in alvo and alvo[chave] not in pagina_de:
                pagina_de[alvo[chave]] = n
            if re.match(r"^Figura \d+ [–-] ", t) and not re.search(r"\.{4,}", t) and not tem_imagem and pg.get_images() == []:
                legendas_sem_figura.append({"pagina": n, "legenda": t[:70]})
        if linhas_txt:
            ultimo = linhas_txt[-1][4]
            if (re.match(r"^\d+(\.\d+){0,3}\s+[A-ZÀ-Ú]", ultimo) and len(ultimo) < 140 and not ultimo.rstrip().endswith(".")
                    and not re.search(r"\.{4,}", ultimo)):
                titulos_no_pe.append({"pagina": n, "titulo": ultimo[:90]})
    sequencia_ok = all(b["impresso"] - a["impresso"] == b["pagina"] - a["pagina"] for a, b in zip(numeros, numeros[1:]))
    return {
        "paginas": doc.page_count,
        "papel_cm": [round(largura / cm, 2), round(altura / cm, 2)],
        "paginas_com_conteudo_fora_da_margem": fora_da_margem,
        "primeira_pagina_numerada": numeros[0] if numeros else None,
        "paginas_numeradas": len(numeros),
        "numeracao_em_sequencia": sequencia_ok,
        "posicao_do_numero_cm": {"da_borda_direita": sorted({x["da_borda_direita_cm"] for x in numeros})[:4],
                                 "do_topo": sorted({x["do_topo_cm"] for x in numeros})[:4]},
        "fontes_mais_usadas": [{"fonte": f, "tamanho": t, "caracteres": c} for (f, t), c in fontes.most_common(10)],
        "titulos_sozinhos_no_pe": titulos_no_pe,
        "legendas_de_figura_em_pagina_sem_imagem": legendas_sem_figura,
        "pagina_de_cada_parte": pagina_de,
    }


def formato_docx(caminho: Path) -> dict:
    """Papel e margens de cada seção do Word, fonte e entrelinha do estilo padrão."""
    with zipfile.ZipFile(caminho) as z:
        doc = z.read("word/document.xml").decode("utf-8")
        estilos = z.read("word/styles.xml").decode("utf-8")

    def atributos(tag: str) -> dict:
        return dict(re.findall(r'w:(\w+)="([^"]*)"', tag))

    secoes = []
    for s in re.findall(r"<w:sectPr\b.*?</w:sectPr>", doc, flags=re.S):
        papel = atributos((re.search(r"<w:pgSz\b[^>]*>", s) or [""])[0])
        margem = atributos((re.search(r"<w:pgMar\b[^>]*>", s) or [""])[0])
        numero = atributos((re.search(r"<w:pgNumType\b[^>]*>", s) or [""])[0])
        secoes.append({
            "papel_cm": [round(int(papel.get("w", 0)) / 567, 2), round(int(papel.get("h", 0)) / 567, 2)],
            "margens_cm": {k: round(int(margem.get(k, 0)) / 567, 2) for k in ("top", "left", "bottom", "right", "header")},
            "numeracao_comeca_em": numero.get("start"),
            "tem_cabecalho": "<w:headerReference" in s,
        })
    padrao = (re.search(r"<w:docDefaults>.*?</w:docDefaults>", estilos, flags=re.S) or [""])[0]
    normal = (re.search(r'<w:style\b[^>]*w:default="1"[^>]*w:type="paragraph".*?</w:style>|'
                        r'<w:style\b[^>]*w:type="paragraph"[^>]*w:default="1".*?</w:style>', estilos, flags=re.S) or [""])[0]
    fonte = re.search(r'w:ascii="([^"]+)"', normal) or re.search(r'w:ascii="([^"]+)"', padrao)
    tamanho = re.search(r'<w:sz w:val="(\d+)"', normal) or re.search(r'<w:sz w:val="(\d+)"', padrao)
    entrelinha = re.search(r'<w:spacing\b[^>]*w:line="(\d+)"', normal) or re.search(r'<w:spacing\b[^>]*w:line="(\d+)"', padrao)
    return {
        "secoes": secoes,
        "fonte_do_estilo_padrao": fonte.group(1) if fonte else None,
        "tamanho_do_estilo_padrao_pt": int(tamanho.group(1)) / 2 if tamanho else None,
        "entrelinha_do_estilo_padrao": round(int(entrelinha.group(1)) / 240, 2) if entrelinha else None,
        "paragrafos_com_entrelinha_1_5": len(re.findall(r'w:line="360"', doc)),
        "paragrafos_com_entrelinha_simples": len(re.findall(r'w:line="240"', doc)),
    }


# -------------------------------------------------------------------------------------------- tudo junto
def medir(md: str, pdf: Path | None = None, docx: Path | None = None, frase_longa: int = 40) -> dict:
    linhas = linhas_classificadas(md)
    por_bloco = {b: medir_bloco([l for l in linhas if l.bloco == b], frase_longa=frase_longa) for b in BLOCOS}
    datas = inventario_de_datas(linhas)
    resumo_datas: dict[str, Counter] = {"por_padrao": Counter(), "por_tipo_de_linha": Counter(), "por_bloco": Counter()}
    for d in datas:
        resumo_datas["por_padrao"][d["padrao"]] += 1
        resumo_datas["por_tipo_de_linha"][d["tipo"]] += 1
        resumo_datas["por_bloco"][d["bloco"]] += 1
    cit, ref = citacoes(linhas), referencias(linhas)
    resultado = {
        "fonte": "Documentacao/TCC - ABNT 14724 - V1.md",
        "blocos": BLOCOS,
        "medidas_por_bloco": por_bloco,
        "total": medir_bloco([l for l in linhas if l.bloco not in ("00", "08", "09")], frase_longa=frase_longa),
        "datas": {"total": len(datas), **{k: dict(v.most_common()) for k, v in resumo_datas.items()}, "lista": datas},
        "citacoes_e_referencias": conciliar(cit, ref),
        "caixa_das_chamadas": caixa_das_chamadas(linhas),
        "frases_quase_iguais": frases_quase_iguais(linhas),
        "numeros_repetidos": numeros_repetidos(linhas),
        "siglas": siglas(linhas),
    }
    if pdf:
        partes = [l.texto.lstrip("# ").strip() for l in linhas if l.tipo == "titulo" and l.texto.startswith("# ")]
        resultado["formato_pdf"] = formato_pdf(pdf, [re.sub(r" - ", " – ", p) for p in partes] + partes)
    if docx:
        resultado["formato_docx"] = formato_docx(docx)
    return resultado


def exportar_leitura(md: str, pasta: Path, paginas: dict | None = None) -> list[Path]:
    """Grava o texto visível de cada bloco, um arquivo por bloco, para quem vai ler sem abrir a fonte."""
    linhas = linhas_classificadas(md)
    pasta.mkdir(parents=True, exist_ok=True)
    n_fig = n_tab = 0
    por_bloco: dict[str, list[str]] = {b: [] for b in BLOCOS}
    for l in linhas:
        t = l.texto
        if l.tipo == "figura":
            n_fig += 1
            t = f"[Figura {n_fig}] " + (re.match(r"!\[([^\]]*)\]", t) or ["", t])[1]
        elif l.tipo == "tabela_titulo":
            n_tab += 1
            t = f"Tabela {n_tab}: " + t[len("Tabela:"):].strip()
        por_bloco[l.bloco].append(t)
    gravados = []
    ordem = list(BLOCOS)
    for i, b in enumerate(ordem, 1):
        do_bloco = [l for l in linhas if l.bloco == b]
        m = medir_bloco(do_bloco)
        cabecalho = (f"BLOCO {b} ({i} de {len(ordem)}): {BLOCOS[b]}. Cerca de {m['palavras_no_texto'] + m['palavras_em_tabelas']} "
                     f"palavras, {m['figuras']} figura(s), {m['tabelas']} tabela(s).")
        if paginas and b in paginas:
            cabecalho += f" Páginas {paginas[b][0]} a {paginas[b][1]} do PDF."
        corpo = re.sub(r"\n{3,}", "\n\n", "\n".join(por_bloco[b])).strip()
        destino = pasta / f"bloco-{b}.md"
        destino.write_text(cabecalho + "\n\n" + corpo + "\n", encoding="utf-8")
        gravados.append(destino)
    return gravados


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Mede o documento do TCC para a revisão final (não altera o documento).")
    ap.add_argument("--entrada", type=Path, default=FONTE)
    ap.add_argument("--pdf", type=Path, default=None)
    ap.add_argument("--docx", type=Path, default=None)
    ap.add_argument("--json", type=Path, default=None, help="grava todas as medidas neste arquivo")
    ap.add_argument("--leitura", type=Path, default=None, help="pasta que recebe o texto visível de cada bloco")
    ap.add_argument("--frase-longa", type=int, default=40)
    args = ap.parse_args(argv)
    md = args.entrada.read_text(encoding="utf-8")
    r = medir(md, args.pdf, args.docx, args.frase_longa)
    print(f"{'bloco':5} {'palavras':>8} {'tabela':>6} {'frases':>6} {'p/frase':>7} {'p90':>4} {'longas':>6} {'%':>5} "
          f"{'Flesch':>6} {'conect':>6} {'vizinh':>6} {'fig':>3} {'tab':>3} {'crases':>6} {'arq':>4} {'corr':>4} {'datas':>5}")
    for b in BLOCOS:
        m = r["medidas_por_bloco"][b]
        print(f"{b:5} {m['palavras_no_texto']:>8} {m['palavras_em_tabelas']:>6} {m['frases']:>6} "
              f"{m['palavras_por_frase_media']:>7} {m['palavras_por_frase_p90']:>4} {m['frases_longas']:>6} "
              f"{m['frases_longas_pct']:>5} {m['flesch_pt']:>6} {m['conectivos_por_mil']:>6} "
              f"{m['pares_vizinhos_com_palavra_repetida_pct']:>6} {m['figuras']:>3} {m['tabelas']:>3} "
              f"{m['trechos_entre_crases']:>6} {m['nomes_de_arquivo_ou_caminho']:>4} {m['mencoes_a_corridas']:>4} "
              f"{r['datas']['por_bloco'].get(b, 0):>5}")
    t = r["total"]
    print(f"capítulos 1 a 7: {t['palavras_no_texto']} palavras no texto, {t['frases']} frases, "
          f"{t['palavras_por_frase_media']} palavras por frase, Flesch {t['flesch_pt']} ({t['faixa_flesch']})")
    d = r["datas"]
    print(f"datas e horas: {d['total']} | por padrão {d['por_padrao']} | por tipo de linha {d['por_tipo_de_linha']}")
    c = r["citacoes_e_referencias"]
    print(f"citações: {c['chamadas_no_texto']} chamadas, {c['obras_citadas']} obras, {c['referencias_na_lista']} referências; "
          f"sem referência {len(c['citadas_sem_referencia'])}; referências sem citação {len(c['referencias_sem_citacao'])}")
    cx = r["caixa_das_chamadas"]
    print(f"chamadas entre parênteses: {cx['maiusculas']} em caixa alta, {cx['minusculas']} em caixa baixa, {cx['mista']} mistas")
    print(f"frases quase iguais em seções diferentes: {len(r['frases_quase_iguais'])} pares; "
          f"números ditos em 4 seções ou mais: {len(r['numeros_repetidos'])}")
    s = r["siglas"]
    print(f"siglas: {s['na_lista']} na lista; {len(s['usadas_sem_estar_na_lista'])} usadas sem estar na lista; "
          f"{len(s['na_lista_sem_uso_no_texto'])} na lista sem uso")
    if "formato_pdf" in r and "erro" not in r["formato_pdf"]:
        f = r["formato_pdf"]
        print(f"PDF: {f['paginas']} páginas, papel {f['papel_cm']} cm, {len(f['paginas_com_conteudo_fora_da_margem'])} páginas "
              f"com conteúdo fora da margem, primeira numerada {f['primeira_pagina_numerada']}, sequência "
              f"{'ok' if f['numeracao_em_sequencia'] else 'QUEBRADA'}, {len(f['titulos_sozinhos_no_pe'])} títulos no pé, "
              f"{len(f['legendas_de_figura_em_pagina_sem_imagem'])} legendas sem figura na página")
    elif "formato_pdf" in r:
        print("PDF:", r["formato_pdf"]["erro"])
    if args.leitura:
        paginas = None
        if "formato_pdf" in r and "erro" not in r["formato_pdf"]:
            paginas = paginas_por_bloco(md, r["formato_pdf"])
        print(f"texto por bloco gravado em {args.leitura}: {len(exportar_leitura(md, args.leitura, paginas))} arquivos")
    if args.json:
        registro = {"_tag": "! Alteração de IA - Revisar: medidas do documento do TCC para a revisão final, gravadas por "
                            "ferramentas/revisao_final_tcc.py (nenhum número digitado à mão).",
                    "_motivo": "! Motivo: a revisão final pede cada medida com origem; o arquivo guarda o que o script mediu "
                               "na fonte e no PDF, para o diagnóstico e as fichas citarem o campo.", **r}
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(registro, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"gravado: {args.json}")
    return 0


def paginas_por_bloco(md: str, formato: dict) -> dict:
    """Primeira e última página de cada bloco no PDF, pelas páginas em que cada parte começa."""
    inicio = formato.get("pagina_de_cada_parte", {})
    linhas = linhas_classificadas(md)
    comeco: dict[str, int] = {}
    for l in linhas:
        if l.tipo == "titulo" and l.texto.startswith("# "):
            titulo = l.texto.lstrip("# ").strip()
            pagina = inicio.get(titulo) or inicio.get(re.sub(r" - ", " – ", titulo))
            if pagina and l.bloco not in comeco:
                comeco[l.bloco] = pagina
    ordenados = sorted(comeco.items(), key=lambda x: x[1])
    saida = {}
    for i, (b, p) in enumerate(ordenados):
        fim = ordenados[i + 1][1] - 1 if i + 1 < len(ordenados) else formato["paginas"]
        saida[b] = (p, max(p, fim))
    return saida


if __name__ == "__main__":
    sys.exit(main())
