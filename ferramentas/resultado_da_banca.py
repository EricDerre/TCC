#!/usr/bin/env python3
# ! Alteração de IA - Revisar: script novo (08/12/2026) que lê o resultado da banca do TCC, transcrito da issue #104 do repositório
# da disciplina em `Documentacao/memorial/5-metodo-e-ferramental/dados/resultado-da-banca.json`, confere as contas da tabela (o total
# de cada avaliador é a soma dos quatro critérios, a nota de 0 a 10 é o total dividido por 4 e cada média é a dos cinco avaliadores)
# e escreve a capa do README: o selo ao lado dos outros selos e o bloco entre as marcas `resultado-da-banca:inicio` e
# `resultado-da-banca:fim`. Com `--check`, só confere: sai com erro se uma conta não fecha ou se o README não está igual ao que o
# script escreveria. O Início do painel (`painel_fases.secao_inicio`) lê os mesmos dados por `resumo` e `partes`.
# ! Motivo: o Eric pediu (08/12/2026) as notas da banca na capa do README, no fechamento do projeto (decisão 210); pela regra do
# projeto, número de resultado não é digitado à mão no documento: sai de um arquivo de dados com a origem, e a capa é escrita a
# partir dele. O repositório da disciplina é de acesso restrito à turma, então a capa aponta para a transcrição, não para a issue.
# Uso: python ferramentas/resultado_da_banca.py [--check]
"""Resultado da banca do TCC: conferência da transcrição e capa do README."""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_DOS_DADOS = "Documentacao/memorial/5-metodo-e-ferramental/dados/resultado-da-banca.json"
DADOS = RAIZ / CAMINHO_DOS_DADOS
README = RAIZ / "README.md"
INICIO = "<!-- resultado-da-banca:inicio -->"
FIM = "<!-- resultado-da-banca:fim -->"
PREFIXO_DO_SELO = "[![Banca do TCC"
SELO_DO_PAINEL = "[![Painel do projeto]"
COR_DO_SELO = "2ea44f"
TOLERANCIA = 0.005
POR_EXTENSO = {2: "dois", 3: "três", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete"}


def carregar(caminho: Path = DADOS) -> dict:
    return json.loads(caminho.read_text(encoding="utf-8"))


def numero(celula: str) -> float:
    """Uma célula da tabela da issue, com vírgula decimal ("9,40"), como número."""
    return float(celula.strip().replace(",", "."))


def br(x: float, casas: int = 2) -> str:
    """Número com vírgula decimal, como na issue."""
    return f"{x:.{casas}f}".replace(".", ",")


def data_br(iso: str) -> str:
    ano, mes, dia = iso.split("-")
    return f"{dia}/{mes}/{ano}"


def extenso(n: int) -> str:
    return POR_EXTENSO.get(n, str(n))


def partes(d: dict) -> tuple[list[str], list[list[str]], list[str], list[str], list[str]]:
    """Cabeçalho, linhas dos critérios, linha do total, linha da nota de 0 a 10 e nomes dos avaliadores da tabela transcrita."""
    cab, *linhas = d["tabela"]
    total = next(r for r in linhas if r[0].startswith("Total"))
    nota = next(r for r in linhas if r[0].startswith("Nota"))
    criterios = [r for r in linhas if r is not total and r is not nota]
    return cab, criterios, total, nota, cab[1:-1]


def conferir(d: dict) -> list[str]:
    """As contas da tabela que não fecham, uma frase por conta; lista vazia quando tudo fecha."""
    cab, criterios, total, nota, avaliadores = partes(d)
    n = len(avaliadores)
    erros = []
    if cab[-1] != "Média":
        erros.append(f"a última coluna da tabela deveria ser a Média, e é {cab[-1]!r}")
    erros += [f"{r[0]}: {len(r) - 2} notas para {n} avaliadores" for r in d["tabela"][1:] if len(r) != n + 2]
    if erros:
        return erros
    for r in criterios:
        erros += [f"{r[0]}, {a}: nota {r[1 + j]} fora de 0 a 10" for j, a in enumerate(avaliadores) if not 0 <= numero(r[1 + j]) <= 10]
    for j, a in enumerate(avaliadores):
        soma = sum(numero(r[1 + j]) for r in criterios)
        if abs(soma - numero(total[1 + j])) > TOLERANCIA:
            erros.append(f"{a}: a soma dos critérios dá {br(soma)}, e a linha {total[0]} diz {total[1 + j]}")
        convertida = numero(total[1 + j]) / len(criterios)
        if abs(convertida - numero(nota[1 + j])) > TOLERANCIA:
            erros.append(f"{a}: o total dividido por {len(criterios)} dá {br(convertida)}, e a linha {nota[0]} diz {nota[1 + j]}")
    for r in [*criterios, total, nota]:
        media = statistics.fmean(numero(c) for c in r[1:-1])
        if abs(round(media, 2) - numero(r[-1])) > TOLERANCIA:
            erros.append(f"{r[0]}: a média dos avaliadores dá {br(media)}, e a coluna Média diz {r[-1]}")
    return erros


def resumo(d: dict) -> dict:
    """O que a capa e o painel mostram em destaque: conceito, nota de 0 a 10, total, máximo do total e data da apresentação."""
    _, criterios, total, nota, avaliadores = partes(d)
    return {"conceito": d["conceito"], "nota": numero(nota[-1]), "total": numero(total[-1]), "maximo_do_total": 10 * len(criterios),
            "avaliadores": len(avaliadores), "criterios": len(criterios), "apresentacao": data_br(d["apresentacao"])}


def _juntar(itens: list[str]) -> str:
    return itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + " e " + itens[-1]


def frases(d: dict) -> dict:
    """Os textos da capa, os mesmos no README e no painel: o resultado, o "Como ler", os comentários da banca e a fonte."""
    _, criterios, total, nota, _ = partes(d)
    r = resumo(d)
    f = d["fonte"]
    return {
        "resultado": (f"**{r['conceito']} pela banca do TCC em {r['apresentacao']}.** O resultado oficial é o conceito {r['conceito']}. "
                      f"No retorno detalhado, a nota do trabalho foi **{br(r['nota'])} de 10** ({br(r['total'], 0)} de {r['maximo_do_total']} "
                      f"pontos), a média dos {extenso(r['avaliadores'])} avaliadores."),
        "como_ler": (f"**Como ler:** cada linha é um critério da banca, e cada coluna, a nota que um avaliador deu, de 0 a 10; quanto maior, "
                     f"melhor. A coluna Média é a média dos {extenso(r['avaliadores'])} avaliadores. A linha \"{total[0]}\" soma os "
                     f"{extenso(r['criterios'])} critérios, e a linha \"{nota[0]}\" é esse total dividido por {r['criterios']}."),
        "comentarios": ("**O que a banca escreveu para o grupo:** "
                        + _juntar([f"\"{c['texto']}\" ({c['avaliador'].lower()})" for c in d["comentarios"]]) + "."),
        "fonte": (f"Fonte: issue #{f['issue']} (\"{f['titulo']}\"), aberta pelo {f['aberta_por']} em {data_br(f['aberta_em'])} no "
                  f"repositório da disciplina, de acesso {f['acesso']}; a transcrição, com as contas conferidas por "
                  f"`ferramentas/resultado_da_banca.py`, está em [resultado-da-banca.json]({CAMINHO_DOS_DADOS})."),
    }


def bloco(d: dict) -> str:
    """O bloco da capa do README, entre as marcas: o resultado, a tabela dos avaliadores, o "Como ler", os comentários e a fonte."""
    cab, criterios, total, nota, _ = partes(d)
    t = frases(d)
    tabela = ["| " + " | ".join(cab) + " |", "|---|" + "---:|" * (len(cab) - 1)]
    tabela += ["| " + " | ".join(r[:-1]) + f" | **{r[-1]}** |" for r in [*criterios, total, nota]]
    return "\n".join([INICIO, "> " + t["resultado"], "", *tabela, "", t["como_ler"], "", t["comentarios"], "", t["fonte"], "", FIM])


def selo(d: dict) -> str:
    """O selo da banca, no mesmo estilo dos outros selos do alto do README, ligado à transcrição."""
    r = resumo(d)
    mensagem = f"{r['conceito'].lower()} · {br(r['nota'])} de 10"
    endereco = f"https://img.shields.io/badge/{quote('banca do TCC', safe='')}-{quote(mensagem, safe='')}-{COR_DO_SELO}"
    return f"[![Banca do TCC: {r['conceito'].lower()}, {br(r['nota'])} de 10]({endereco})]({CAMINHO_DOS_DADOS})"


def atualizar(texto: str, d: dict) -> str:
    """O README com o selo logo depois do selo do painel e o bloco da banca depois do parágrafo dos selos; da segunda vez em diante,
    só o selo e o que está entre as marcas mudam."""
    linhas = texto.split("\n")
    i_selo = next((i for i, linha in enumerate(linhas) if linha.startswith(PREFIXO_DO_SELO)), None)
    if i_selo is None:
        i_selo = next(i for i, linha in enumerate(linhas) if linha.startswith(SELO_DO_PAINEL)) + 1
        linhas.insert(i_selo, selo(d))
    else:
        linhas[i_selo] = selo(d)
    texto = "\n".join(linhas)
    if INICIO in texto and FIM in texto:
        return texto[:texto.index(INICIO)] + bloco(d) + texto[texto.index(FIM) + len(FIM):]
    j = i_selo
    while j + 1 < len(linhas) and linhas[j + 1].startswith("[!["):
        j += 1
    linhas[j + 1:j + 1] = ["", *bloco(d).split("\n")]
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    sys.stdout.reconfigure(encoding="utf-8")
    d = carregar()
    erros = conferir(d)
    for e in erros:
        print("conta que não fecha:", e)
    if erros:
        return 1
    texto = README.read_text(encoding="utf-8")
    novo = atualizar(texto, d)
    if "--check" in argv:
        if novo != texto:
            print("a capa do README não está igual ao que a transcrição dá: rode python ferramentas/resultado_da_banca.py")
            return 1
        print("resultado da banca: as contas fecham e a capa do README está em dia")
        return 0
    if novo != texto:
        README.write_text(novo, encoding="utf-8", newline="\n")
    print("capa do README " + ("atualizada" if novo != texto else "já estava em dia"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
