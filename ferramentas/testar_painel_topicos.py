#!/usr/bin/env python3
# ! Alteração de IA - Revisar: testes das abas por tópico do painel (30/09/2026): cada seção nova é gerada a
# partir dos arquivos reais do repositório, os números-chave batem com os JSON de origem, o mapa de filtros
# da rodada 4 é lido sem os asteriscos do Markdown, e toda função de gráfico e seletor citados existem.
# ! Motivo: o painel é o compilador das análises e o Eric decide por ele; um erro de leitura (como o
# veredito "**adotado**" contado como "outro", visto na primeira geração) sairia publicado sem aviso.
"""Uso: python ferramentas/testar_painel_topicos.py"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
# ! Alteração de IA - Revisar: (01/12/2026) importa o Counter, usado no teste da aba "revisao" para contar as datas que sobraram nos parágrafos da versão 8.
# ! Motivo: o teste confere o texto do cartão das datas contra o campo `datas.lista` de `medidas-v8.json`, contado aqui, e não pelo código da aba.
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_dashboard as gd  # noqa: E402
import painel_fases as pf
import painel_grupo as pg
import painel_textos as pt  # noqa: E402
import painel_leituras as pl  # noqa: E402
import painel_topicos as tp  # noqa: E402


def _ctx() -> dict:
    r = gd.ler_json(gd.F3 / "resumo_fase3.json")
    c = gd.ler_json(gd.F3 / "comparacao_fases.json")
    d = gd.ler_json(gd.F3 / "decisao_modelo.json")
    m2b = gd.ler_json(gd.EXP / "resultados_alvo" / "resumo_metricas.json")
    m2a = gd.ler_json(gd.EXP / "resumo_metricas.json")
    dados = gd.montar_dados(r, c, d, m2b, m2a)
    road = pt.ler_roadmap(gd.MEMORIAL / "roadmap.md")
    medicao = gd.MEMORIAL / "5-metodo-e-ferramental" / "dados" / "medicao-permanencia-mcp.json"
    return {
        "dados": dados, "road": road, "cartoes_corridas": gd.cartoes_corridas, "md_para_html": gd.md_para_html,
        "md_doc_para_html": pt.md_doc_para_html,
        "cq": gd.ler_json(gd.F3 / "comparativo_qwen_coder.json"), "blocos_cq": gd.blocos_tabelas(gd.F3 / "comparativo_qwen_coder.md"),
        "ineditos": gd.resumo_dos_ineditos(),
        "curadoria": gd.ler_json(gd.EXP.parent / "biblioteca_producao" / "curadoria.json"),
        "planilha_curadoria": (gd.F3 / "curadoria_L1__qwen2.5_7b.md").read_text(encoding="utf-8"),
        "recuperador": gd.ler_json(gd.EXP / "resultados_alvo" / "recuperador" / "experimento_recuperador.json"),
        "ablacao": gd.ler_json(gd.EXP / "resultados_alvo" / "ablacao_base_instruct" / "resumo_metricas.json"),
        "medicao_mcp": gd.ler_json(medicao) if medicao.exists() else None,
        "readme": (gd.RAIZ / "DETALHES-TECNICOS.md").read_text(encoding="utf-8"),
        "analise3b": gd.ler_json(gd.F3 / "analise_fase3b.json"),
        "relatorio3b": (gd.MEMORIAL / "3-resultados-e-analises" / "fase-3b-relatorio.md").read_text(encoding="utf-8"),
        "pend": pt.ler_pendencias(gd.MEMORIAL / "pendencias.md"),
        **gd.contexto_pre_fase4(),
        **gd.contexto_fase4(),
        **gd.contexto_pos_fase4(),
        **gd.contexto_arvores(),
        **gd.contexto_progresso(),
        **gd.contexto_fase5(),
        # ! Alteração de IA - Revisar: (26/11/2026, fechamento da frente do instalador) o contexto de teste passa a levar também o `matriz.json` do instalador, como o `gerar_dashboard.py` leva.
        # ! Motivo: a regra do projeto pede uma aba para toda análise nova, e a matriz de testes do instalador só existia no relatório em Markdown; sem esta linha, o teste de montagem do painel não veria a aba nova.
        **gd.contexto_instalador(),
        # ! Alteração de IA - Revisar: (01/12/2026) o contexto de teste passa a levar também as medidas e as notas da revisão final do documento do TCC, como o `gerar_dashboard.py` leva.
        # ! Motivo: a aba nova "revisao" lê os dois arquivos de medidas (versão 7 e versão 8) e o painel consolidado dos leitores; sem esta linha, o teste de montagem do painel não veria a aba.
        **gd.contexto_revisao_final(),
    }


class TestesAbasPorTopico(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ctx = _ctx()
        cls.dados_t, cls.html = tp.montar(cls.ctx)

    def teste_toda_aba_do_mapa_existe_na_pagina(self):
        ids_topicos = [sid for _, abas in tp.NAV for sid, _, _ in abas]
        html = gd.pagina(self.ctx["dados"] | {"topicos": self.dados_t}, gd.blocos_tabelas(gd.F3 / "tabelas_relatorio.md"), {},
                         pt.ler_pendencias(gd.MEMORIAL / "pendencias.md"), self.ctx["road"], self.html)
        for sid in ids_topicos:
            self.assertIn(f'<section id="{sid}"', html, sid)
            self.assertIn(f'data-alvo="{sid}"', html, sid)
        # ! Alteração de IA - Revisar: (26/11/2026, ficha 116) os ids são procurados fora dos blocos de script.
        # ! Motivo: a biblioteca de gráficos passou a ir embutida no painel, e o código dela tem trechos como `id="bar"` e `id="line"`, que não são elementos
        # da página; o teste, que procura dois elementos com o mesmo id, passou a acusá-los.
        ids = re.findall(r' id="([^"]+)"', re.sub(r"<script\b.*?</script>", "", html, flags=re.DOTALL))
        repetidos = {i for i in ids if ids.count(i) > 1}
        self.assertFalse(repetidos, f"ids repetidos na página: {sorted(repetidos)[:10]}")

    # ! Alteração de IA - Revisar: teste novo (06/10/2026) da navegação lateral em ordem de importância.
    # ! Motivo: o Eric pediu a barra de seções na lateral (com 23 abas a faixa horizontal ficou ilegível) e a ordem
    # por importância: primeiro o projeto e o que depende dele, depois a decisão e os resultados, a biblioteca gerida
    # pelo modelo, a Pré-Fase 4, a pesquisa e, por último, as fases anteriores.
    # ! Alteração de IA - Revisar: (11/11/2026) a navegação lateral passa a ser por fase: o teste confere os grupos pelo atributo `data-grupo`, a ordem das fases,
    # a aba de visão abrindo cada fase e um cabeçalho clicável por fase.
    # ! Motivo: o Eric pediu, em 11/11/2026, abas que detalhem cada fase, com as abas dos tópicos embaixo de cada uma: a lista antiga, em ordem de importância, não
    # dizia de que fase era cada aba, e o título do grupo não se distinguia da aba clicável. A ordem por importância de 06/10/2026 deixa de valer.
    def teste_navegacao_lateral_por_fase(self):
        html = gd.pagina(self.ctx["dados"] | {"topicos": self.dados_t}, gd.blocos_tabelas(gd.F3 / "tabelas_relatorio.md"), {},
                         pt.ler_pendencias(gd.MEMORIAL / "pendencias.md"), self.ctx["road"], self.html)
        lateral = re.search(r'<aside class="lateral" id="lateral">(.*?)</aside>', html, re.S)
        self.assertTrue(lateral, "a navegação fica num <aside class=\"lateral\">")
        self.assertIn('<nav aria-label="Seções">', lateral.group(1))
        self.assertEqual(re.findall(r'data-alvo="([^"]+)"', lateral.group(1)), [sid for _, abas in tp.NAV for sid, _, _ in abas])
        self.assertEqual(re.findall(r'data-grupo="([^"]+)"', lateral.group(1)), [g for g, _ in tp.NAV])
        self.assertEqual([g for g, _ in tp.NAV], [pf.GERAL] + [f["grupo"] for f in pf.FASES] + [pf.APOIO])
        self.assertEqual([abas[0][0] for _, abas in tp.NAV], ["inicio"] + [f["sid"] for f in pf.FASES] + ["pesquisa"])
        self.assertEqual(pf.abas_fora_de_lugar(tp.NAV), [], "fase sem grupo, grupo que não abre pela visão da fase, ou atalho para aba que não existe")
        self.assertEqual(lateral.group(1).count('class="fase-topo"'), len(pf.FASES), "cada fase tem um cabeçalho que abre a visão dela")
        nomes = [nome for _, abas in tp.NAV for _, nome, _ in abas]
        self.assertEqual(len(nomes), len(set(nomes)), "duas abas com o mesmo nome confundem a navegação")
        self.assertIn("if(window.aoMostrar) window.aoMostrar(id);", html, "ao trocar de aba, a fase dela abre na lateral")
        self.assertIn("window.aoMostrar = function(id)", html)
        # ! Alteração de IA - Revisar: (27/10/2026) o grupo "Fase 4" entra depois da Pré-Fase 4, com a aba "Reprodução na tela".
        # ! Motivo: a Fase 4 abriu em 26/10 e a corrida 17 é a primeira análise dela; o grupo fica na ordem cronológica, logo
        # depois da pesquisa que a preparou, sem mexer na ordem por importância que o Eric pediu para os grupos anteriores.
        # ! Alteração de IA - Revisar: (07/11/2026) o grupo "Pós-Fase 4" entra depois do "Fase 4".
        # ! Motivo: a Pós-Fase 4 foi especificada e pesquisada nesta data e ganhou a sua aba; a ordem dos grupos segue a ordem das fases.
        # ! Alteração de IA - Revisar: (11/11/2026) saem as duas conferências que fixavam os oito grupos por importância e a primeira aba de cada um.
        # ! Motivo: a ordem dos grupos e a aba que abre cada um passaram a vir das fases (conferidas no começo deste teste).
        # em tela estreita a lateral vira gaveta aberta por um botão
        self.assertIn('<button class="menu" aria-controls="lateral" aria-expanded="false">', html)
        self.assertRegex(html, r"@media \(max-width:\s*900px\)\{[^}]*\.lateral\{")
        self.assertIn("menu-aberto", html)

    def teste_comparativo_usa_os_numeros_do_json(self):
        cq = self.ctx["cq"]
        n_vence = len(cq["onde_o_coder_vence"])
        self.assertIn(f"<b>{n_vence}</b>", self.html)
        self.assertEqual(len(self.dados_t["cq"]["trajetoria"]["36"]), 7)  # 2-A, 2-B A0/A2, F3 L0..L3 (sem "melhor")
        self.assertEqual(len(self.dados_t["cq"]["confronto"]["90"]), 3 + 4)
        # ! Alteração de IA - Revisar: (06/10/2026) o confronto nos 36 inéditos (corrida 7) entra na aba, lido do JSON.
        # ! Motivo: era a condição 1 do comparativo para rever a decisão 52; o Eric rodou a corrida em 06/10.
        secao = self.html[self.html.index('<section id="comparativo"'):].split("</section>")[0]
        for x in cq.get("confronto_ineditos", []):
            if x["L"] == 1:
                self.assertIn(f'<b>{x["so_qwen"]} × {x["so_coder"]}</b>', secao)
                self.assertIn("ficha 21", secao)
        self.assertNotIn("se o Eric quiser, o Coder 7B nos 36 inéditos", secao)
        # ! Alteração de IA - Revisar: (23/10/2026) a repetição dos inéditos (corrida 15) entra na aba com o saldo lido de analise_fase3b.json.
        # ! Motivo: a ficha 21 fechou pela repetição; a aba precisa mostrar o número da corrida 15 ao lado do da corrida 7.
        for x in cq.get("confronto_ineditos_repeticao", []):
            if x["L"] == 1:
                self.assertIn(f'<b>{x["so_qwen"]} × {x["so_coder"]}</b>', secao)
                self.assertIn("corrida 15", secao)
                self.assertIn("decisão 73", secao)

    def teste_tres_b_compara_oficiais_e_ineditos_nas_mesmas_versoes(self):
        t = self.dados_t["tresb"]
        self.assertEqual(t["Ls"], ["0", "1", "3"])
        for m in t["modelos"]:
            self.assertEqual(set(t["ineditos"][m]), set(t["oficiais"][m]))
        # ! Alteração de IA - Revisar: (06/10/2026) o Coder 7B entra na aba quando a corrida 7 está no disco, e as duas
        # corridas opcionais ganham tabelas lidas de analise_fase3b.json (modelo contra modelo; adesão cega A5).
        # ! Motivo: o Eric rodou as corridas 5 e 7 em 06/10; sem isto a aba continuaria dizendo que só o qwen e o 3B rodaram.
        an = self.ctx.get("analise3b") or {}
        secao = self.html[self.html.index('<section id="tresb"'):].split("</section>")[0]
        if (gd.EXP / "resultados_alvo" / "fase3b_ineditos_coder7b" / "resumo_fase3.json").exists():
            self.assertIn("qwen2.5-coder:7b", t["modelos"])
        self.assertEqual(secao.count("<tr data-entre-modelos="), len(an.get("ineditos", {}).get("entre_modelos", [])))
        self.assertEqual(secao.count("<tr data-a5="), len(an.get("a5", {}).get("linhas", [])))
        for l in an.get("a5", {}).get("linhas", []):
            self.assertIn(f'{l["seguiu"]} ({tp.fmt(l["seguiu_pct"])}%)', secao)

    # ! Alteração de IA - Revisar: teste novo (30/09/2026, noite): o painel lista todas as pontes de versão da
    # decisão, cada uma com a versão do Ollama da própria saída, e marca como divergente quem passa de b + c = 2.
    # ! Motivo: a ponte em 0.34.4 (`fase3b_ponte_0344`) deu o Coder 7B com b + c = 4; o painel lia só a saída
    # `fase3b_ponte` (0.34.1) pelo nome fixo e continuaria dizendo que a ponte é pareável.
    def teste_pontes_de_versao_lidas_da_decisao(self):
        tres_b = self.ctx["dados"]["tres_b"]
        esperadas = [nome for nome, s in tres_b.items() if s.get("modo") == "ponte"]
        pontes = self.ctx["dados"]["pontes"]
        self.assertEqual([p["saida"] for p in pontes], esperadas)
        secao = self.html[self.html.index('<section id="tresb"'):].split("</section>")[0]
        for p in pontes:
            self.assertRegex(p["versao"], r"^\d+\.\d+\.\d+$", p["saida"])
            self.assertIn(f'Ollama {p["versao"]}', secao)
            for x in p["linhas"]:
                self.assertEqual(x["pareavel"], x["b"] + x["c"] <= 2, (p["saida"], x["modelo"]))
        n_divergentes = sum(not x["pareavel"] for p in pontes for x in p["linhas"])
        self.assertEqual(secao.count("<td>divergente</td>"), n_divergentes)
        self.assertEqual(secao.count("<td>pareável</td>"), sum(len(p["linhas"]) for p in pontes) - n_divergentes)
        ultima = pontes[-1]
        n_ok = sum(x["pareavel"] for x in ultima["linhas"])
        self.assertTrue(re.search(rf'<b[^>]*>{n_ok} de {len(ultima["linhas"])} pareáveis</b>', secao), "cartão da ponte mais recente")

    # ! Alteração de IA - Revisar: teste novo (30/09/2026, noite): nenhuma aba pode sair com os asteriscos do
    # negrito do Markdown à vista (fora de trechos de código).
    # ! Motivo: na primeira versão do §2.3 do roadmap o negrito tinha nome de modelo entre crases dentro
    # (`**O `qwen2.5-coder:3b` e o ...**`); o conversor de painel_textos separava primeiro os trechos entre crases
    # e só depois procurava o negrito, então os `**` saíram literais nas abas Roadmap e Fase 3-B. O mesmo defeito
    # já estava publicado na tabela §1 do roadmap (`**decisão 52: `qwen2.5:7b` com L1**`) sem ninguém notar.
    def teste_nenhuma_aba_com_asteriscos_de_negrito_a_vista(self):
        html = gd.pagina(self.ctx["dados"] | {"topicos": self.dados_t}, gd.blocos_tabelas(gd.F3 / "tabelas_relatorio.md"), {},
                         pt.ler_pendencias(gd.MEMORIAL / "pendencias.md"), self.ctx["road"], self.html)
        ids = re.findall(r'<section id="([a-z0-9_-]+)"', html)
        self.assertGreaterEqual(len(ids), 18)
        for sid in ids:
            secao = html[html.index(f'<section id="{sid}"'):].split("</section>")[0]
            sem_codigo = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", secao, flags=re.S)
            achado = re.search(r".{0,60}\*\*.{0,60}", sem_codigo)
            self.assertIsNone(achado, f"aba {sid}: negrito do Markdown não convertido em {achado.group(0)!r}" if achado else "")

    # ! Alteração de IA - Revisar: dois testes novos (01/10/2026) para as abas Troca cruzada e Fechamento.
    # ! Motivo: as duas abas nasceram na integração da Fase 3-B; a primeira mostra os pareamentos da cruzada, que
    # decidem a leitura "o ganho é do par modelo e biblioteca", e a segunda responde se as Fases 3 e 3-B podem
    # ser dadas por concluídas. Um número trocado ali mudaria a decisão que o Eric toma pelo painel.
    def teste_cruzada_usa_os_numeros_da_analise(self):
        an = self.ctx["analise3b"]
        secao = self.html[self.html.index('<section id="cruzada"'):].split("</section>")[0]
        t = self.dados_t["cruzada"]
        self.assertEqual(t["versoes"], ["0", "1", "3"])
        self.assertEqual(t["leitores"], an["metadados"]["leitores"])
        cel = {(c["leitor"], c["origem"], c["biblioteca_epoca"]): c for c in an["cruzada"]["celulas"]}
        for m in t["leitores"]:
            self.assertEqual(set(t["doador_lido"][m]), {"0", "1", "3"})
            self.assertEqual(t["doador_lido"][m]["0"]["acerto"], cel[(m, "ponte", 0)]["acerto_pct"])
            self.assertEqual(t["doador_lido"][m]["1"]["acerto"], cel[(m, "cruzada", 1)]["acerto_pct"])
            self.assertEqual(t["propria"][m]["3"]["bal"], cel[(m, "fase3", 3)]["acuracia_balanceada_pct"])
        par = {(p["leitor"], p["biblioteca_epoca"]): p for p in an["cruzada"]["pareados"] if p["contra"] == "l0_ponte"}
        for linha in t["trocas"]:
            if linha["leitor"] in t["leitores"]:
                self.assertEqual((linha["b"], linha["c"]), (par[(linha["leitor"], linha["epoca"])]["b"], par[(linha["leitor"], linha["epoca"])]["c"]))
        self.assertEqual(len(t["trocas"]), 2 + 2 * len(t["leitores"]))
        self.assertEqual(secao.count("<tr data-valor="), len(an["cruzada"]["pareados"]))
        for sel in ("g-cz-leit", "g-cz-trocas"):
            self.assertIn(f'id="{sel}"', secao)

    def teste_fechamento_conta_os_topicos_do_relatorio(self):
        secao = self.html[self.html.index('<section id="fechamento"'):].split("</section>")[0]
        md = pt.sem_comentarios(self.ctx["relatorio3b"])
        corpo = next(c for titulo, c in pt.secoes(md) if titulo.startswith("9. "))
        _, linhas, _ = pt.primeira_tabela(corpo)
        self.assertGreaterEqual(len(linhas), 20)
        self.assertEqual(secao.count("<tr data-valor="), len(linhas))
        t = self.dados_t["fechamento"]
        self.assertEqual(sum(t["contagem"].values()), len(linhas))
        self.assertNotIn("outro", t["contagem"], "tópico do fechamento com estado fora do vocabulário")
        abertas = [f for b in self.ctx["pend"] for f in b.fichas if f.aberta]
        self.assertEqual(t["fichas_abertas"], len(abertas))
        for f in abertas:
            self.assertIn(f'data-ir="pendencias|{f.id_html}"', secao)

    # ! Alteração de IA - Revisar: teste novo (01/10/2026) para a primeira aba da Pré-Fase 4, "Modelos grandes pelo disco".
    # ! Motivo: a aba responde se o colibri serve a esta máquina, com a conta de viabilidade_modelos_grandes.json, a
    # medição do disco e a amostra de probabilidades do Ollama; é por ela que o Eric lê o veredito, e um número
    # trocado (quantas famílias cabem, quantos minutos por resposta) inverteria a leitura.
    def teste_colibri_usa_os_numeros_da_viabilidade(self):
        v = self.ctx["viabilidade"]
        self.assertIsNotNone(v, "falta resultados_alvo/pre_fase4/viabilidade_modelos_grandes.json")
        secao = self.html[self.html.index('<section id="colibri"'):].split("</section>")[0]
        # o veredito tem três estados: roda com folga, fica no limite (cabe no disco livre e pede exatamente a RAM instalada) ou não roda
        rodam = [f["nome"] for f in v["familias"] if f["roda"] == "sim"]
        limite = [f["nome"] for f in v["familias"] if f["roda"] == "no_limite"]
        self.assertIn(f"<b>{len(rodam)} de {len(v['familias'])}</b>", secao)
        self.assertEqual(secao.count("<tr data-familia="), len(v["familias"]))
        self.assertEqual(secao.count('data-veredito="sim"'), len(rodam))
        self.assertEqual(secao.count('data-veredito="no_limite"'), len(limite))
        self.assertEqual(secao.count('data-veredito="nao"'), len(v["familias"]) - len(rodam) - len(limite))
        self.assertNotIn("passa da instalada", secao, "a máquina está no mínimo de RAM declarado, não abaixo dele")
        t = self.dados_t["colibri"]
        self.assertEqual(len(t["barras"]), 1 + len(v["medidas_de_terceiros"]))
        self.assertTrue(t["barras"][0]["hoje"])
        self.assertEqual(t["barras"][0]["minutos"], round(v["medianas_do_agente"]["segundos"] / 60, 2))
        for b, m in zip(t["barras"][1:], v["medidas_de_terceiros"]):
            self.assertEqual(b["minutos"], round(m["minutos_por_resposta"], 2))
        self.assertIn('id="g-co-min"', secao)
        sem_codigo = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", secao, flags=re.S)
        self.assertNotIn("—", sem_codigo, "texto novo do painel sem travessão")
        self.assertNotIn("→", sem_codigo)
        if self.ctx["logprobs_amostra"]:
            self.assertGreaterEqual(secao.count('class="tok"'), 5, "a amostra mostra a probabilidade token a token")
            self.assertIn("<tr data-alternativa=", secao)
        for numero in ("11", "12", "13"):
            self.assertIn(f'id="corrida-{numero}-co"', secao)

    # ! Alteração de IA - Revisar: teste novo (01/10/2026) para a aba "Raciocínio aberto" da Pré-Fase 4.
    # ! Motivo: a aba mostra o que as trilhas remontadas das corridas gravadas permitem conferir sem o gabarito e um
    # relatório de caso inteiro; os números vêm de indicadores_raciocinio.json, e o relatório de exemplo precisa
    # sair com as três camadas e com os blocos de código preservados.
    def teste_raciocinio_usa_os_indicadores_e_mostra_um_relatorio(self):
        ind = self.ctx["indicadores_raciocinio"]
        self.assertIsNotNone(ind, "falta resultados_alvo/pre_fase4/indicadores_raciocinio.json")
        secao = self.html[self.html.index('<section id="raciocinio"'):].split("</section>")[0]
        total = sum(c["diagnosticos"] for c in ind["corridas"])
        sem = sum(c["sem_raciocinio_antes_das_linhas"] for c in ind["corridas"])
        self.assertIn(f"<b>{sem} de {total}</b>", secao)
        self.assertEqual(secao.count("<tr data-conferencia="), sum(len(c["conferencias"]) for c in ind["corridas"]))
        t = self.dados_t["raciocinio"]
        self.assertEqual(len(t["trilhas"]), len(ind["corridas"]))
        for linha, c in zip(t["trilhas"], ind["corridas"]):
            self.assertEqual(linha["sustentado"], c["acerto_por_sustentacao"]["sustentado"]["acerto_pct"])
            self.assertEqual(linha["n_nao"], c["acerto_por_sustentacao"]["nao_sustentado"]["n"])
        self.assertIn('id="g-ra-sus"', secao)
        # ! Alteração de IA - Revisar: (06/10/2026) a sonda de confiança (corrida 12) entra na aba, lida de confianca.json.
        # ! Motivo: a aba prometia a análise da probabilidade do rótulo "quando a corrida 12 terminar"; ela terminou em 06/10.
        conf = self.ctx.get("confianca")
        if conf:
            tot = conf["resumos"][0]
            self.assertIn(f'<b>{tp.fmt(tot["sinais"]["p_conjunta"]["auroc"], 3)}</b>', secao)
            self.assertIn('id="g-ra-conf"', secao)
            self.assertEqual(len(t["confianca"]["bibliotecas"]), len(conf["resumos"]) - 1)
            self.assertEqual(secao.count("<tr data-conf-acerto="), len(conf["acerto"]))
            self.assertNotIn("quando a rodada B da pesquisa e a corrida 12 terminarem", secao)
        if self.ctx["relatorio_exemplo"]:
            for titulo in ("O que o programa fez", "O que o modelo declarou", "O que o código conferiu", "Avaliação contra o gabarito"):
                self.assertIn(f"<h4>{titulo}</h4>", secao)
            self.assertIn('<pre class="bruto"><code>', secao)
            self.assertNotIn("```", secao, "cerca de código do Markdown não convertida")
        sem_codigo = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", secao, flags=re.S)
        self.assertNotIn("—", sem_codigo, "texto novo do painel sem travessão")
        self.assertNotIn("→", sem_codigo)

    # ! Alteração de IA - Revisar: teste novo (01/10/2026) para o explorador de casos da aba "Raciocínio aberto".
    # ! Motivo: o explorador mostra, para qualquer caso das trilhas versionadas, as três camadas lado a lado (o que o
    # programa fez, o que o modelo declarou, o que o código conferiu) e, à parte, a avaliação contra o gabarito. O
    # recorte que vai para a página tem de trazer todos os diagnósticos das trilhas, com a causa que o avaliador leu.
    def teste_raciocinio_tem_o_explorador_de_casos(self):
        ind = self.ctx["indicadores_raciocinio"]
        trilhas = self.ctx["trilhas"]
        self.assertTrue(trilhas, "faltam as trilhas em resultados_alvo/pre_fase4/trilhas/")
        ex = self.dados_t["raciocinio"]["explorador"]
        self.assertEqual(len(ex["trilhas"]), len(ind["corridas"]))
        self.assertEqual(sum(len(t["casos"]) for t in ex["trilhas"]), sum(c["diagnosticos"] for c in ind["corridas"]))
        for t in ex["trilhas"]:
            eventos = trilhas[t["arquivo"]]
            causas = {e["trilha"]: e["dados"].get("lido") for e in eventos if e["tipo"] == "declaracao" and e["dados"]["campo"] == "causa_raiz"}
            for c in t["casos"]:
                self.assertEqual(c["modelo"]["causa"], causas[c["trilha"]], c["trilha"])
                self.assertEqual(len([x for x in c["programa"]["candidatos"] if x["entregue"]]), 3, c["trilha"])
                self.assertTrue(c["conferencias"] and all("usa_gabarito" not in x for x in c["conferencias"]))
                self.assertEqual({x["regra"] for x in c["avaliacao"]}, {"causa_correta", "campo_correto", "verbete_de_ouro_no_contexto"})
        secao = self.html[self.html.index('<section id="raciocinio"'):].split("</section>")[0]
        self.assertIn('class="ra-explorador"', secao)
        self.assertIn('class="ra-sel-trilha"', secao)
        self.assertIn("function raExplorar(", tp.JS_TOPICOS)
        self.assertIn("raExplorar", tp.DESENHAR_TOPICOS["raciocinio"])

    def teste_curadoria_conta_as_edicoes_da_planilha(self):
        total = sum(sum(v.values()) for v in self.dados_t["curadoria"]["por"].values())
        self.assertEqual(total, self.ctx["curadoria"]["edicoes_na_epoca"])

    def teste_mapa_de_filtros_sem_asteriscos_e_com_vereditos_contados(self):
        secao = self.html[self.html.index('<section id="pesquisa"'):]
        self.assertNotIn("**", secao.split("</section>")[0])
        self.assertRegex(secao, r'data-valor="adotado" aria-pressed="false">Adotado \(\d+\)')
        self.assertNotIn('data-valor="outro"', secao.split("</section>")[0])

    # ! Alteração de IA - Revisar: dois testes novos (01/10/2026) para a rodada 5 da pesquisa (Pré-Fase 4) no painel.
    # ! Motivo: (1) a aba Pesquisa lia o mapa de filtros "do último levantamento da lista"; com a rodada 5 na lista ela
    # passaria a procurar o §6.13.10 no arquivo errado e a geração do painel pararia; o mapa de filtros é o da rodada
    # 4 e tem de ser lido do arquivo dela. (2) A aba "Modelos grandes pelo disco" mostra o mapa adotado, adiado,
    # descartado da parte A, lido do levantamento §6.14.16 (era §6.14.13 até 23/10/2026; o número vem do arquivo); os
    # vereditos contados no painel têm de ser os do arquivo.
    def teste_pesquisa_lista_a_rodada_5_e_le_o_mapa_de_filtros_da_rodada_4(self):
        secao = self.html[self.html.index('<section id="pesquisa"'):].split("</section>")[0]
        r4 = (tp.PESQUISA / "levantamento-2026-09-29-documentacao-autogerida.md").read_text(encoding="utf-8")
        _, filtros, _ = pt.primeira_tabela(r4[r4.index("#### 6.13.10"):])
        self.assertEqual(secao.count("<tr data-valor="), len(filtros))
        r5 = (tp.PESQUISA / tp.LEVANTAMENTO_PRE_FASE4).read_text(encoding="utf-8")
        topicos_r5 = [l for l in r5.splitlines() if tp._TOPICO.match(l)]
        self.assertGreaterEqual(len(topicos_r5), 5)
        for l in topicos_r5:
            self.assertIn(f"§{tp._TOPICO.match(l).group(1)} ", secao)
        self.assertIn("Rodada 5 (01/10): Pré-Fase 4", secao)
        self.assertNotIn("Quatro rodadas", secao)
        n_ref = sum(1 for l in (tp.PESQUISA / "referencias.md").read_text(encoding="utf-8").splitlines() if l.startswith("- "))
        self.assertIn(f"<b>{n_ref}</b>", secao)
        self.assertIn('data-ir="colibri|"', secao, "a aba Pesquisa leva ao mapa de viabilidade da aba do colibri")

    # ! Alteração de IA - Revisar: (23/10/2026) teste do bloco da literatura da parte B (onda 1) na aba "Raciocínio aberto".
    # ! Motivo: a aba mostra o mapa de arquitetura da trilha lido do levantamento §6.14 (mapa "Parte B, onda 1"); os vereditos
    # contados no painel têm de ser os do arquivo, as cinco sínteses têm de estar lá, e a frase antiga "entra nesta aba quando
    # a rodada B terminar" tem de sumir quando a onda 1 estiver integrada.
    def teste_raciocinio_mostra_o_mapa_de_arquitetura_da_literatura(self):
        r5 = (tp.PESQUISA / tp.LEVANTAMENTO_PRE_FASE4).read_text(encoding="utf-8")
        blocos = tp._blocos_dos_mapas(r5[re.search(r"^#### 6\.14\.\d+ Mapas adotado", r5, re.M).start():])
        self.assertTrue(any(k.startswith("Parte A") for k in blocos), list(blocos))
        nome = next((k for k in blocos if k.startswith("Parte B, onda 1")), None)
        if not nome or "ainda não rodou" in blocos[nome]:
            self.skipTest("a onda 1 da parte B ainda não foi integrada ao levantamento")
        cab, linhas, _ = pt.primeira_tabela(blocos[nome])
        self.assertGreaterEqual(len(linhas), 18)
        i_v = cab.index("Veredito")
        cont = {}
        for r in linhas:
            v = re.sub(r"[*`_]", "", r[i_v]).strip().lower()
            cont[v] = cont.get(v, 0) + 1
        secao = self.html[self.html.index('<section id="raciocinio"'):].split("</section>")[0]
        self.assertIn('id="tab-mapa-ra"', secao)
        tab = secao[secao.index('id="tab-mapa-ra"'):].split("</table>")[0]
        self.assertEqual(tab.count("<tr data-valor="), len(linhas))
        filtros = secao[secao.index('data-alvo="tab-mapa-ra"'):].split("</div>")[0]
        for v, n in cont.items():
            self.assertIn(f'data-valor="{v}" aria-pressed="false">{v.capitalize()} ({n})</button>', filtros)
        for chave in tp.TOPICOS_RACIOCINIO:
            self.assertIn(f'data-sintese="{chave}"', secao)
        for chave in tp.TOPICOS_VISUALIZACAO:
            self.assertNotIn(f'data-sintese="{chave}"', secao)
        self.assertNotIn("entra nesta aba quando a rodada B da pesquisa terminar", secao)
        self.assertIn(f'{cont.get("adotado", 0)} adotadas', secao)
        # a aba do colibri continua com o mapa da parte A, não com o da parte B
        colibri = self.html[self.html.index('<section id="colibri"'):].split("</section>")[0]
        cab_a, linhas_a, _ = pt.primeira_tabela(blocos[next(k for k in blocos if k.startswith("Parte A"))])
        self.assertEqual(colibri[colibri.index('id="tab-mapa-co"'):].split("</table>")[0].count("<tr data-valor="), len(linhas_a))

    # ! Alteração de IA - Revisar: (23/10/2026) teste da aba "Cérebro e memória" (onda 2 da parte B): mapa, gráfico por tema e as quatro sínteses.
    # ! Motivo: a aba responde às perguntas do Eric de 23/10 (cérebro ao vivo, Brainiac, grafos) só com o levantamento §6.14; os
    # vereditos contados no painel e no gráfico têm de ser os do arquivo.
    def teste_cerebro_mostra_o_mapa_da_onda_2(self):
        r5 = (tp.PESQUISA / tp.LEVANTAMENTO_PRE_FASE4).read_text(encoding="utf-8")
        blocos = tp._blocos_dos_mapas(r5[re.search(r"^#### 6\.14\.\d+ Mapas adotado", r5, re.M).start():])
        nome = next((k for k in blocos if k.startswith("Parte B, onda 2")), None)
        if not nome or "ainda não rodou" in blocos[nome]:
            self.skipTest("a onda 2 da parte B ainda não foi integrada ao levantamento")
        cab, linhas, _ = pt.primeira_tabela(blocos[nome])
        self.assertGreaterEqual(len(linhas), 18)
        secao = self.html[self.html.index('<section id="cerebro"'):].split("</section>")[0]
        tab = secao[secao.index('id="tab-mapa-ce"'):].split("</table>")[0]
        self.assertEqual(tab.count("<tr data-valor="), len(linhas))
        temas = self.dados_t["cerebro"]["temas"]
        self.assertEqual(sum(t["adotado"] + t["adiado"] + t["descartado"] + t["outro"] for t in temas), len(linhas))
        self.assertEqual(len(temas), len({re.sub(r"[*`_]", "", r[cab.index("Tema")]).strip() for r in linhas}))
        self.assertIn('id="g-ce-temas"', secao)
        self.assertIn("ceTemas", tp.DESENHAR_TOPICOS["cerebro"])
        for chave in tp.TOPICOS_VISUALIZACAO:
            self.assertIn(f'data-sintese="{chave}"', secao)
        for chave in tp.TOPICOS_RACIOCINIO:
            self.assertNotIn(f'data-sintese="{chave}"', secao)
        self.assertIn(f'{sum(t["adotado"] for t in temas)} servem agora', secao)
        self.assertNotIn("—", secao.split("<details")[0])

    def teste_colibri_mostra_o_mapa_da_literatura(self):
        r5 = (tp.PESQUISA / tp.LEVANTAMENTO_PRE_FASE4).read_text(encoding="utf-8")
        trecho = r5[re.search(r"^#### 6\.14\.\d+ Mapas adotado", r5, re.M).start():]
        cab, linhas, _ = pt.primeira_tabela(trecho)
        self.assertGreaterEqual(len(linhas), 20)
        i_v = cab.index("Veredito")
        cont = {}
        for r in linhas:
            v = re.sub(r"[*`_]", "", r[i_v]).strip().lower()
            cont[v] = cont.get(v, 0) + 1
        self.assertEqual(set(cont), {"adotado", "adiado", "descartado"})
        secao = self.html[self.html.index('<section id="colibri"'):].split("</section>")[0]
        self.assertIn('id="tab-mapa-co"', secao)
        self.assertEqual(secao.count("<tr data-valor="), len(linhas))
        for v, n in cont.items():
            self.assertIn(f'data-valor="{v}" aria-pressed="false">{v.capitalize()} ({n})</button>', secao)
        _, riscos, _ = pt.primeira_tabela(trecho[trecho.index("**Riscos**"):])
        self.assertEqual(secao.count("<tr data-risco="), len(riscos))
        self.assertNotIn("entra nesta aba quando for integrada", secao)
        sem_codigo = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", secao, flags=re.S)
        self.assertNotIn("**", sem_codigo)
        self.assertIn(f"<b>{cont['adotado']} adotadas</b>", secao)
        # ! Alteração de IA - Revisar: (05/10/2026) os avisos do cabeçalho do levantamento sobre a memória da máquina e
        # sobre as correções da revisão aparecem na aba, lidos do arquivo, e o texto das sínteses mostrado é o corrigido.
        # ! Motivo: o Eric decide pelo painel; sem os avisos ele leria as sínteses corrigidas sem saber que foram corrigidas
        # nem por quê, e a aba mostraria "15,69 GB" sem a nota de que a máquina tem 16 GB instalados.
        for aviso in ("O que mudou depois de a parte A ser escrita", "Memória da máquina", "Correções da revisão"):
            if re.search(r"^\d+\. \*\*" + re.escape(aviso) + r"\.\*\* ", r5, re.M):
                self.assertIn(f'<p class="nota"><strong>{aviso}.</strong> ', secao, aviso)
        if "**Correções feitas depois da revisão**" in r5:
            self.assertIn("trechos foram corrigidos por script", secao)
            self.assertNotIn("abaixo dos 16 GB mínimos do colibri", secao)

    # ! Alteração de IA - Revisar: teste novo (01/10/2026) para a aba "Atlas" da Pré-Fase 4.
    # ! Motivo: a aba desenha o mapa dos verbetes em SVG no próprio Python (o primeiro quadro tem de ser legível sem
    # script) e entrega ao script da página um recorte do atlas.json; os números-chave, a quantidade de nós e as trocas
    # entre causas têm de ser os do arquivo, e o passeio guiado não pode citar verbete ou caso que a página não tenha.
    def teste_atlas_desenha_o_mapa_e_usa_os_numeros_do_atlas(self):
        at = self.ctx["atlas"]
        self.assertIsNotNone(at, "falta resultados_alvo/pre_fase4/atlas.json")
        secao = self.html[self.html.index('<section id="atlas"'):].split("</section>")[0]
        t = self.dados_t["atlas"]
        meta = at["metadados"]
        f = next(x for x in at["fatias"] if x["id"] == meta["fatia_decidida"])
        b = at["bibliotecas"][f["biblioteca"]]
        self.assertEqual(t["padrao"], {"bib": f["biblioteca"], "fatia": f["id"]})
        # um nó por verbete da união das bibliotecas mostradas; os da biblioteca decidida já vêm posicionados
        todos = {i for x in t["bibs"].values() for i in x["verbetes"]}
        self.assertEqual(secao.count('<g class="at-no'), len(todos))
        self.assertEqual(secao.count('style="transform:translate('), len(b["verbetes"]))
        for h in t["bibs"]:
            self.assertEqual(set(t["bibs"][h]["verbetes"]), set(at["bibliotecas"][h]["verbetes"]))
        cont = b["contagem_por_rotulo"]
        self.assertIn(f'<b>{cont["especialista"]} de {len(b["verbetes"])}</b>', secao)
        self.assertIn(f'<b>{cont["nunca_recuperado"]}</b>', secao)
        loo = b["validacao"]["deixando_um_de_fora"]
        self.assertIn(f'{loo["acertos"]} de {loo["total"]}', secao)
        # as fatias da página são fatias do atlas, com as rotas dos mesmos casos
        ids = {x["id"] for x in at["fatias"]}
        for x in t["fatias"]:
            self.assertIn(x["id"], ids)
            original = next(y for y in at["fatias"] if y["id"] == x["id"])
            self.assertEqual(len(x["rotas"]), original["casos"])
            self.assertEqual(sum(1 for r in x["rotas"].values() if r["ok"]), original["acertos"])
        # a figura das trocas sai com as trocas da fatia decidida
        self.assertEqual(secao.count('<path class="at-aresta"'), len(f["confusoes"]))
        self.assertEqual(secao.count('<g class="at-causa"'), len(at["causas"]))
        # o passeio guiado só aponta para o que a página tem
        self.assertGreaterEqual(len(t["paradas"]), 4)
        for p in t["paradas"]:
            fatia = next(x for x in t["fatias"] if x["id"] == p["fatia"])
            self.assertEqual(fatia["bib"], p["bib"])
            if p.get("no"):
                self.assertIn(p["no"], t["bibs"][p["bib"]]["verbetes"])
            if p.get("caso"):
                self.assertIn(p["caso"], fatia["rotas"])
        sem_codigo = re.sub(r"<(code|pre)\b[^>]*>.*?</\1>", "", secao, flags=re.S)
        self.assertNotIn("—", sem_codigo, "texto novo do painel sem travessão")
        self.assertNotIn("→", sem_codigo)
        self.assertIn("function atlasIniciar(", tp.JS_TOPICOS)

    # ! Alteração de IA - Revisar: teste novo (01/10/2026): a aba Atlas mostra a validação do texto do Gemini, lida do
    # relatório da Pré-Fase 4 (§3.1), uma linha por afirmação, com o veredito em destaque.
    # ! Motivo: o Eric pediu que a descrição do Gemini fosse validada; a resposta fica no relatório e o painel é onde
    # ele a lê. Se o título da subseção mudar no relatório, a aba perderia a tabela sem ninguém notar.
    def teste_atlas_traz_a_validacao_do_texto_do_gemini(self):
        md = pt.sem_comentarios((gd.MEMORIAL / "3-resultados-e-analises" / "pre-fase-4-relatorio.md").read_text(encoding="utf-8"))
        trecho = md[md.index("### 3.1 "):]
        trecho = trecho[:trecho.index("\n### ", 4)]
        cab, linhas, _ = pt.primeira_tabela(trecho)
        self.assertEqual(cab[:2], ["O que o Gemini afirmou", "Veredito"])
        self.assertGreaterEqual(len(linhas), 8)
        secao = self.html[self.html.index('<section id="atlas"'):].split("</section>")[0]
        self.assertEqual(secao.count("<tr data-afirmacao="), len(linhas))
        self.assertIn("position is measured routing affinity, not a learned embedding", secao)
        vereditos = re.findall(r'<tr data-afirmacao="\d+" data-veredito="([a-z]+)"', secao)
        self.assertEqual(len(vereditos), len(linhas))
        self.assertTrue(set(vereditos) <= {"certo", "ressalva", "errado"}, vereditos)
        self.assertEqual(vereditos.count("errado"), sum(1 for r in linhas if r[1].strip().lower().startswith("errado")))

    # ! Alteração de IA - Revisar: teste novo (27/10/2026) da aba "Reprodução na tela" (Fase 4).
    # ! Motivo: a aba lê reproducibilidade.json (corrida 17) e reproducibilidade_ineditos.json (os 36 inéditos da ficha 27);
    # os números-chave, a soma por classe e os dados do gráfico precisam bater com os JSON, e a aba tem de existir mesmo
    # sem os arquivos (estado vazio), como as da Pré-Fase 4.
    def teste_reproducao_usa_os_numeros_dos_json(self):
        rep, ined = self.ctx.get("reproducao"), self.ctx.get("reproducao_ineditos")
        secao = self.html[self.html.index('<section id="reproducao"'):].split("</section>")[0]
        t = self.dados_t["reproducao"]
        self.assertEqual([c["classe"] for c in t["classes"]], [1, 2, 3, 4, 5, 6])
        self.assertIn("function repClasses(", tp.JS_TOPICOS)
        d, h = tp.secao_reproducao(None, None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="reproducao"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertTrue(all(c["avaliacao"] is None for c in d["classes"]))
        if not rep:
            self.assertIn("ainda não foi rodada", secao)
            return
        r = rep["resumo"]
        self.assertIn(f'>{r["reproduzem"]} de {r["casos"]}</b>', secao)
        self.assertEqual(sum(c["avaliacao"]["reproduzem"] for c in t["classes"]), r["reproduzem"])
        self.assertEqual(sum(c["avaliacao"]["casos"] for c in t["classes"]), r["casos"])
        self.assertIn(f'{tp.fmt(rep["tempo"]["mediana_s"], 3)} s', secao)
        self.assertIn('id="g-rep-classe"', secao)
        self.assertIn("tb_f4_reproducao_resumo", secao)
        if ined:
            ri = ined["resumo"]
            self.assertIn(f'>{ri["reproduzem"]} de {ri["casos"]}</b>', secao)
            self.assertEqual(sum(c["ineditos"]["reproduzem"] for c in t["classes"]), ri["reproduzem"])
            self.assertEqual(t["rotulos"]["ineditos"], f'{ri["casos"]} inéditos')
        else:
            self.assertIn("ainda não rodada", secao)

    # ! Alteração de IA - Revisar: teste novo (27/10/2026, P3) da aba "Calibração" (Fase 4, corrida 16).
    # ! Motivo: a aba lê calibracao.json e limiares.json (avaliar_fase4.py --calibracao); os números-chave e os dados do
    # gráfico precisam bater com o JSON, e a aba tem de existir mesmo sem os arquivos (estado vazio), como as outras.
    def teste_calibracao_usa_os_numeros_dos_json(self):
        cal, lim = self.ctx.get("calibracao"), self.ctx.get("limiares")
        secao = self.html[self.html.index('<section id="calibracao"'):].split("</section>")[0]
        t = self.dados_t["calibracao"]
        self.assertIn("function calK(", tp.JS_TOPICOS)
        self.assertIn("function calCurva(", tp.JS_TOPICOS)
        d, h = tp.secao_calibracao(None, None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="calibracao"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertEqual(d["por_k"], [])
        self.assertEqual(d["por_selo"], [])
        if not cal:
            self.assertIn("ainda não foi rodada", secao)
            return
        # (28/10/2026) os casos e os erros por selo saem do JSON (bloco tb_f4_calibracao_selos), nunca contados à mão
        if cal.get("por_selo"):
            self.assertEqual(t["por_selo"], cal["por_selo"])
            self.assertIn("tb_f4_calibracao_selos", secao)
            alto = next(x for x in cal["por_selo"] if x["selo"] == "alto")
            self.assertIn(f'{alto["errados"]} de {alto["casos"]}', secao)
        self.assertEqual([x["k"] for x in t["por_k"]], [x["k"] for x in cal["por_k"]])
        self.assertEqual([x["acertos"] for x in t["por_k"]], [x["acertos"] for x in cal["por_k"]])
        self.assertEqual(t["k_escolhido"], cal["k_escolhido"])
        self.assertIn(f'>k = {cal["k_escolhido"]}</b>', secao)
        self.assertIn('id="g-cal-k"', secao)
        self.assertIn("tb_f4_calibracao_resumo", secao)
        if cal.get("limiares"):
            self.assertEqual(t["limiares"]["baixo_ate"], cal["limiares"]["baixo_ate"])
            self.assertIn(tp.fmt(cal["limiares"]["baixo_ate"], 3), secao)
        if lim:
            self.assertEqual(lim["k"], cal["limiares"]["k"])

    def teste_tela_usa_os_numeros_dos_json(self):
        # (01/11/2026) a aba da corrida 18 lê tela.json: regra R2, acerto por classe e rótulos por lado, nunca digitados à mão
        tela = self.ctx.get("tela")
        secao = self.html[self.html.index('<section id="tela"'):].split("</section>")[0]
        t = self.dados_t["tela"]
        self.assertIn("function telaClasses(", tp.JS_TOPICOS)
        self.assertIn("function telaRotulos(", tp.JS_TOPICOS)
        d, h = tp.secao_tela(None, None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="tela"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertEqual(d["por_classe"], [])
        if not tela:
            self.assertIn("ainda não foi rodada", secao)
            return
        r = tela["resumo"]
        # a repetição (18b): com a própria leitura como segunda corrida, a comparação fecha em zero mudanças
        d2, h2 = tp.secao_tela(tela, tela, self.ctx["road"], gd.cartoes_corridas)
        self.assertEqual(d2["v2"]["resumo"]["concordam"], r["concordam"])
        self.assertEqual((d2["v2"]["ganhos"], d2["v2"]["perdas"], d2["v2"]["mudaram"]), (0, 0, 0))
        self.assertIn("corrida 18b", h2)
        self.assertIn("Rótulo na tela (18b)", h2)
        v2 = self.ctx.get("tela_v2")
        if v2:
            self.assertEqual(t["v2"]["resumo"]["concordam"], v2["resumo"]["concordam"])
            self.assertIn("corrida 18b", secao)
        else:
            self.assertIsNone(t["v2"])
        self.assertEqual(t["resumo"]["concordam"], r["concordam"])
        self.assertEqual(t["resumo"]["discordantes"], r["b"] + r["c"])
        self.assertEqual([x["acerto_tela"] for x in t["por_classe"]], [x["acerto_tela"] for x in tela["por_classe"]])
        self.assertEqual(sum(x["tela"] for x in t["rotulos"]), r["casos"])
        self.assertEqual(sum(x["gabarito"] for x in t["rotulos"]), r["casos"])
        self.assertIn(f'{r["concordam"]} de {r["casos"]}', secao)
        self.assertIn('id="g-tela-classe"', secao)
        self.assertIn("tb_f4_tela_resumo", secao)

    def teste_cura_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (01/11/2026, P4) a aba da corrida 19 lê cura.json: taxa de cura, MTTR, mesmo elemento
        # contra outro elemento (regra R3) e as duas formas de quebra, nunca digitados à mão; sem o arquivo, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida dos JSON; o Eric decide pelo painel.
        cura = self.ctx.get("cura")
        secao = self.html[self.html.index('<section id="cura"'):].split("</section>")[0]
        self.assertIn("function curaModos(", tp.JS_TOPICOS)
        self.assertIn("function curaRoteiros(", tp.JS_TOPICOS)
        d, h = tp.secao_cura(None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="cura"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertEqual(d["por_modo"], [])
        if not cura:
            self.assertIn("ainda não foi rodada", secao)
            return
        r = cura["resumo"]
        t = self.dados_t["cura"]
        self.assertEqual(t["resumo"]["curadas"], r["curadas"])
        self.assertEqual([x["curadas"] for x in t["por_modo"]], [x["curadas"] for x in cura["por_modo"]])
        self.assertEqual(sum(x["execucoes"] for x in t["por_roteiro"]), r["execucoes"])
        self.assertIn(f'{r["curadas"]} de {r["quebras_detectadas"]}', secao)
        self.assertIn('id="g-cura-modo"', secao)
        self.assertIn("tb_f4_cura_resumo", secao)
        self.assertIn("outro elemento", secao)

    def teste_biblioteca_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (03/11/2026, P5) a aba da corrida 20 lê biblioteca.json: edições no lote, o que cada filtro
        # barrou, a regra R5 (b e c nos inéditos), a regra R4 (precisão e revocação da marca corrigido) e a sonda, nunca digitados à
        # mão; sem o arquivo, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida dos JSON; o Eric decide pelo painel.
        bibl = self.ctx.get("biblioteca")
        secao = self.html[self.html.index('<section id="biblioteca"'):].split("</section>")[0]
        self.assertIn("function bibFiltros(", tp.JS_TOPICOS)
        self.assertIn("function bibReavaliacao(", tp.JS_TOPICOS)
        d, h = tp.secao_biblioteca(None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="biblioteca"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertEqual(d["filtros"], [])
        if not bibl or not bibl.get("resumo") or not bibl["resumo"].get("casos"):
            self.assertIn("ainda não foi rodada", secao)
            return
        r = bibl["resumo"]
        t = self.dados_t["biblioteca"]
        self.assertEqual(t["resumo"]["aceitas"], r["aceitas"])
        self.assertEqual([x["recusas"] for x in t["filtros"]], [x["recusas"] for x in bibl["filtros"]])
        if bibl.get("reavaliacao"):
            self.assertEqual(t["reavaliacao"]["b"], bibl["reavaliacao"]["b"])
            # ! Alteração de IA - Revisar: (05/11/2026) o teste confere a frase "N passaram a acertar e M passaram a errar" no lugar de "b = N".
            # ! Motivo: a aba deixou de mostrar b e c soltos no texto à vista; os mesmos dois números continuam conferidos contra o JSON.
            self.assertIn(f'{bibl["reavaliacao"]["b"]} passaram a acertar e {bibl["reavaliacao"]["c"]} passaram a errar', secao)
        self.assertIn(f'{r["aceitas"]} de {r["propostas"]}', secao)
        self.assertIn('id="g-bib-filtros"', secao)
        self.assertIn("tb_f4_biblioteca_filtros", secao)
        self.assertIn("regra R4", secao.lower().replace("r4", "R4").replace("regra r4", "regra R4"))

    def teste_tela_mostra_a_18c_como_leitura_vigente(self):
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 90) a aba da tela lê tela_v3.json: as três corridas, o verbete certo no contexto e o selo, com a 18b e a 18 como o registro de antes.
        # ! Motivo: a decisão 90 diz que a leitura nova passa a valer quando a corrida rodar, e o Eric decide pelo painel.
        tela, v2, v3 = self.ctx.get("tela"), self.ctx.get("tela_v2"), self.ctx.get("tela_v3")
        if not v3:
            return
        d, h = tp.secao_tela(tela, v2, self.ctx["road"], gd.cartoes_corridas, tela_v3=v3)
        r3 = v3["resumo"]
        self.assertEqual(d["v3"]["resumo"]["concordam"], r3["concordam"])
        self.assertEqual(d["v3"]["verbete"], v3["verbete_certo"])
        self.assertEqual(d["v3"]["selo"], v3["acerto_por_selo"])
        self.assertEqual([x["nome"] for x in d["corridas"]], ["18", "18b", "18c"])
        self.assertEqual(d["corridas"][-1]["acerto_tela"], r3["acerto_tela"])
        self.assertEqual([x["acerto_tela_v3"] for x in d["por_classe"]], [x["acerto_tela"] for x in v3["por_classe"]])
        self.assertEqual(sum(x["tela_v3"] for x in d["rotulos"]), r3["casos"])
        for trecho in ('id="g-tela-corridas"', 'id="g-tela-verbete"', "corrida 18c", "tela_v3.json", f'{r3["concordam"]} de {r3["casos"]}', "Rótulo na tela (18c)"):
            self.assertIn(trecho, h)
        # ! Alteração de IA - Revisar: (06/11/2026, decisão 98) a aba diz a regra R2 pelos casos que a tela perde, com os que ela ganha ao lado.
        # ! Motivo: o Eric fixou essa leitura antes da corrida 18d, e o cartão que dizia "só um lado acerta" contaria a tela melhor como defeito.
        self.assertIn(f'a tela perde {r3["c"]} e ganha {r3["b"]}', h)
        self.assertIn("decisão 98", h)
        # ! Alteração de IA - Revisar: (05/11/2026) o caso a caso e as tabelas recolhidas também mostram a leitura vigente, e o gráfico das causas não esconde nomes.
        # ! Motivo: na página publicada, "Caso a caso" ainda listava a corrida 18, e o gráfico das causas pulava metade dos nomes do eixo, com tipo_divergente entre os visíveis por acaso.
        for trecho in (f'Caso a caso, na corrida 18c ({r3["casos"]} casos)', "Acerto na tela (18c)", "Dado na tela (18c)", 'class="chart alto"><canvas id="g-tela-rotulos"', "Prompts da tela acima do limite, na corrida 18 ("):
            self.assertIn(trecho, h)
        primeiro = v3["casos"][0]
        bloco = h[h.index(f'Caso a caso, na corrida 18c ({r3["casos"]} casos)'):]
        self.assertIn(f'<code>{primeiro["rotulo_tela"]}</code>', bloco[:bloco.index("</tr>", bloco.index("<tbody>"))], "a primeira linha do caso a caso é a da 18c")
        self.assertIn("autoSkip:false", tp.JS_TOPICOS[tp.JS_TOPICOS.index("function telaRotulos("):tp.JS_TOPICOS.index("function telaCorridas(")])
        d0, h0 = tp.secao_tela(tela, v2, self.ctx["road"], gd.cartoes_corridas)
        self.assertIsNone(d0["v3"], "sem a 18c, a aba fica como era")
        self.assertNotIn('id="g-tela-verbete"', h0)
        self.assertIn("function telaVerbete(", tp.JS_TOPICOS)
        self.assertIn("function telaCorridas(", tp.JS_TOPICOS)
        secao = self.html[self.html.index('<section id="tela"'):].split("</section>")[0]
        self.assertIn('id="g-tela-verbete"', secao, "a página real traz a 18c")

    def teste_tela_mostra_a_18d_e_os_ineditos_como_leitura_vigente(self):
        # ! Alteração de IA - Revisar: (06/11/2026, decisões 97 e 98) a aba da tela lê tela_v4.json e tela_ineditos.json: a regra pelos casos que a tela perde, nas cinco corridas, e os inéditos como a conferência limpa; a 18c fica recolhida.
        # ! Motivo: a regra fechou na corrida 18d pela leitura fixada antes dela, e a aba é onde o Eric lê isso; a 18c continua à vista como registro, sem disputar os cartões.
        tela, v2, v3, v4, ine = self.ctx.get("tela"), self.ctx.get("tela_v2"), self.ctx.get("tela_v3"), self.ctx.get("tela_v4"), self.ctx.get("tela_ineditos")
        if not v4:
            return
        d, h = tp.secao_tela(tela, v2, self.ctx["road"], gd.cartoes_corridas, tela_v3=v3, tela_v4=v4, tela_ineditos=ine)
        r4, ri = v4["resumo"], ine["resumo"]
        self.assertEqual(d["v4"]["resumo"]["concordam"], r4["concordam"])
        self.assertEqual(d["v4"]["verbete"], v4["verbete_certo"])
        self.assertEqual(d["ineditos"]["verbete"], ine["verbete_certo"])
        self.assertEqual([x["nome"] for x in d["corridas"]], ["18", "18b", "18c", "18d"])
        self.assertEqual([(x["nome"], x["perde"], x["ganha"]) for x in d["regra"]][-2:], [("18d", r4["c"], r4["b"]), ("18e", ri["c"], ri["b"])])
        self.assertEqual(d["limite_r2"], r4["limite_r2"])
        self.assertEqual([x["acerto_tela_v4"] for x in d["por_classe"]], [x["acerto_tela"] for x in v4["por_classe"]])
        self.assertEqual(sum(x["tela_v4"] for x in d["rotulos"]), r4["casos"])
        for trecho in ('id="g-tela-corridas"', 'id="g-tela-verbete"', 'id="g-tela-regra"', "corrida 18d", "corrida 18e", "tela_v4.json", "tela_ineditos.json",
                       f'a tela perde {r4["c"]} e ganha {r4["b"]}', f'a tela perde {ri["c"]} e ganha {ri["b"]}', f'Caso a caso, na corrida 18d ({r4["casos"]} casos)',
                       f'Caso a caso, nos inéditos, corrida 18e ({ri["casos"]} casos)', "Corrida 18c contra a 18d", "A leitura da corrida 18c", "Rótulo na tela (18d)"):
            self.assertIn(trecho, h)
        for canvas in ('id="g-tela-corridas"', 'id="g-tela-verbete"'):
            self.assertEqual(h.count(canvas), 1, "um gráfico só, com a leitura vigente")
        self.assertIn("function telaRegra(", tp.JS_TOPICOS)
        d0, _ = tp.secao_tela(tela, v2, self.ctx["road"], gd.cartoes_corridas, tela_v3=v3)
        self.assertIsNone(d0["v4"], "sem a 18d, a aba fica como era")
        secao = self.html[self.html.index('<section id="tela"'):].split("</section>")[0]
        self.assertIn('id="g-tela-regra"', secao, "a página real traz a 18d")

    def teste_cenarios_mostra_a_21d_como_leitura_vigente(self):
        # ! Alteração de IA - Revisar: (06/11/2026, decisão 97) a aba dos cenários lê cenarios_v4.json e compara a 21d com a 21c.
        # ! Motivo: da 21c para a 21d só mudou a busca, e é essa comparação que diz se os sinais novos mexeram nos dez cenários da Fase 5.
        c, c2, c3, c4 = self.ctx.get("cenarios"), self.ctx.get("cenarios_v2"), self.ctx.get("cenarios_v3"), self.ctx.get("cenarios_v4")
        if not c4:
            return
        d, h = tp.secao_cenarios(c, c2, self.ctx["road"], gd.cartoes_corridas, cen_v3=c3, cen_v4=c4)
        self.assertEqual(d["geral"]["mttr_media_s"], c4["geral"]["mttr_media_s"])
        self.assertEqual(d["por_cenario"][0]["mttr_anterior"], c3["por_cenario"][0]["mttr_media_s"])
        self.assertIn("21c", d["rotulo_anterior"])
        self.assertIn("21d", d["rotulo_vigente"])
        for trecho in ("cenarios_v4.md", "MTTR 21d (s)", "MTTR 21c (s)", "corrida 21d", "Os sinais novos da busca"):
            self.assertIn(trecho, h)
        secao = self.html[self.html.index('<section id="cenarios"'):].split("</section>")[0]
        self.assertIn("cenarios_v4.md", secao, "a página real traz a 21d")

    def teste_cenarios_mostra_a_21c_como_leitura_vigente(self):
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 90) a aba dos cenários lê cenarios_v3.json e compara a 21c com a 21b.
        # ! Motivo: o que a repetição mudou foi o tamanho do prompt, e a comparação que importa agora é contra a corrida de antes do corte, não contra a 21.
        c, c2, c3 = self.ctx.get("cenarios"), self.ctx.get("cenarios_v2"), self.ctx.get("cenarios_v3")
        if not c3:
            return
        d, h = tp.secao_cenarios(c, c2, self.ctx["road"], gd.cartoes_corridas, cen_v3=c3)
        self.assertEqual(d["geral"]["mttr_media_s"], c3["geral"]["mttr_media_s"])
        self.assertEqual(d["por_cenario"][0]["mttr_anterior"], c2["por_cenario"][0]["mttr_media_s"])
        self.assertIn("21b", d["rotulo_anterior"])
        self.assertIn("21c", d["rotulo_vigente"])
        for trecho in ("cenarios_v3.md", "MTTR 21c (s)", "MTTR 21b (s)", "corrida 21c"):
            self.assertIn(trecho, h)
        self.assertIn("C.rotulo_anterior", tp.JS_TOPICOS)
        d0, h0 = tp.secao_cenarios(c, c2, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn("21b", d0["rotulo_vigente"], "sem a 21c, a aba compara a 21b com a 21")
        self.assertIn("MTTR 21 (s)", h0)
        secao = self.html[self.html.index('<section id="cenarios"'):].split("</section>")[0]
        self.assertIn("cenarios_v3.md", secao, "a página real traz a 21c")

    def teste_ineditos_da_corrida_24_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (06/11/2026) a aba da corrida 24 lê ineditos.json: o acerto, por classe, com e sem o verbete certo, e a comparação com a corrida 18e.
        # ! Motivo: pela regra do painel, toda análise nova vira uma aba lida dos JSON, e o número vai para o TCC.
        ined = self.ctx.get("ineditos_f4")
        self.assertTrue(ined, "a leitura da corrida 24 existe")
        d, h = tp.secao_ineditos_f4(ined, self.ctx["road"], gd.cartoes_corridas, self.ctx.get("analise3b"))
        r = ined["resumo"]
        self.assertEqual(d["resumo"]["acertos"], r["acertos"])
        self.assertEqual([x["acertos"] for x in d["por_classe"]], [x["acertos"] for x in ined["por_classe"]])
        self.assertEqual(d["verbete"], ined["verbete_certo"])
        for trecho in ('id="g-ined-classe"', 'id="g-ined-verbete"', f'{r["acertos"]} de {r["casos"]}', "ineditos.json", "corrida 24", f'{ined["lado_escrito_18e"]["mesmo_rotulo"]} de {ined["lado_escrito_18e"]["casos"]}'):
            self.assertIn(trecho, h)
        _, vazia = tp.secao_ineditos_f4(None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn("ainda não foi rodada", vazia)
        self.assertIn("function inedClasse(", tp.JS_TOPICOS)
        self.assertIn("function inedVerbete(", tp.JS_TOPICOS)
        self.assertIn('<section id="ineditosf4"', self.html)
        self.assertIn("ineditosf4", [i for _, itens in tp.NAV for i, *_ in itens])

    def teste_pos_fase4_le_o_levantamento_o_plano_e_as_fichas(self):
        # ! Alteração de IA - Revisar: (07/11/2026) a aba da Pós-Fase 4 lê o levantamento §6.15 (a tabela do cabeçalho e o mapa), o plano em rascunho (os pacotes) e as fichas 49 a 54; sem o levantamento, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, e o Eric decide pelo painel: as fichas 53 e 54 estão abertas e a aba precisa mostrá-las com os vereditos que as sustentam.
        self.assertIn("posfase4", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        self.assertIn("function posFontes(", tp.JS_TOPICOS)
        self.assertIn("posFontes", tp.DESENHAR_TOPICOS["posfase4"])
        _, vazia = tp.secao_pos_fase4(None, None, [])
        self.assertIn('<section id="posfase4"', vazia)
        self.assertIn("integrar_pesquisa_pos_fase4.py", vazia)
        lev = ("### 6.15 Levantamento da Pós-Fase 4\n\n| Subseção | Parte | Leitura | Fontes com endereço |\n|---|---|---|---|\n| §6.15.1 | 1 | `pos4-revisao-estilo-pr` | 9 |\n| §6.15.2 | 3 | `pos4-repo-gepa` | 2 |\n\n"
               "#### 6.15.1 O hub (`pos4-revisao-estilo-pr`; 9 fontes com endereço)\n\ntexto\n\n#### 6.15.2 Repositório gepa-ai/gepa (`pos4-repo-gepa`; 2 fontes com endereço)\n\ntexto\n\n"
               "| Dimensão do syllabus | O projeto | Seção e página |\n|---|---|---|\n| Nível de teste | sistema | 2.2.1, p. 26 |\n\n"
               "#### 6.15.3 Mapa adotado, ideia, adiado, descartado\n\nintro\n\n| Leitura | Para o Claude Code | Para o agente | O que fica | Veredito |\n|---|---|---|---|---|\n"
               "| O hub (`pos4-revisao-estilo-pr`) | n/a | base do hub | o desenho | **adotado** |\n| Repositório gepa-ai/gepa (`pos4-repo-gepa`) | opcional | não é filtro | candidato futuro | **adiado** |\n")
        plano = "## 7. Ordem\n\n### Q0. Registro e pesquisa (sessão de 07/11/2026; feito)\nTexto.\n\n### Q1. Relatório v3 (sessões 2 e 3; sem máquina)\nTexto.\n"
        d, h = tp.secao_pos_fase4(lev, plano, self.ctx["pend"])
        self.assertEqual([x["fontes"] for x in d["leituras"]], [9, 2])
        self.assertEqual([x["rotulo"] for x in d["leituras"]], ["Hub estilo PR", "gepa"])
        self.assertEqual([x["veredito"] for x in d["mapa"]], ["adotado", "adiado"])
        self.assertEqual(d["vereditos"], {"adiado": 1})
        for trecho in ("g-pos4-fontes", "base do hub", "candidato futuro", "Q1", "Relatório v3", "ficha 53", "ficha 54", "decisão 101", "2.2.1, p. 26"):
            self.assertIn(trecho, h)
        real = self.ctx.get("levantamento_pos4")
        if real:
            secao = self.html[self.html.index('<section id="posfase4"'):].split("</section>")[0]
            import integrar_pesquisa_pos_fase4 as ipp
            dados_reais = self.dados_t["posfase4"]
            self.assertEqual([x["chave"] for x in dados_reais["leituras"]], [t[0] for t in ipp.TOPICOS], "uma linha do cabeçalho por leitura, na ordem fixa")
            self.assertEqual([m["chave"] for m in dados_reais["mapa"]], [m[0] for m in ipp.MAPA], "uma linha do mapa por leitura")
            self.assertEqual(sum(x["fontes"] for x in dados_reais["leituras"]), sum(len(v["fontes"]) for v in ipp.carregar().values()), "as fontes contadas batem com o integrador")
            self.assertIn("ficha 54", secao)

    def teste_texto_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (07/11/2026, Pós-Fase 4, pacote Q2) a aba "O que chega ao analista" lê texto.json: quantos relatórios e leituras passam nos
        # filtros antes e depois, a parcela por critério, os termos sem o significado e os limiares com a fonte; sem o JSON, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela: os números da aba têm de ser os de texto.json.
        self.assertIn("texto", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("txtCriterios", "txtTermos"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["texto"])
        self.assertIn(("texto", "Métrica"), pl.TABELAS_A_VISTA)
        self.assertIn("texto", pl.RESPOSTA_SIMPLES)
        for g in ("g-texto-criterios", "g-texto-termos"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_texto(None)
        self.assertIn('<section id="texto"', vazia)
        self.assertIn("avaliar_fase4.py --texto", vazia)
        real = self.ctx.get("texto")
        self.assertTrue(real, "texto.json existe em resultados_alvo/fase4")
        d, h = tp.secao_texto(real)
        rel, ver = real["resumo"]["relatorios"], real["resumo"]["verbetes"]
        for trecho in (f'{rel["depois"]["aprovados"]} de {rel["depois"]["n"]}', f'{rel["antes"]["aprovados"]} de {rel["antes"]["n"]}',
                       f'{ver["depois"]["aprovados"]} de {ver["depois"]["n"]}', "g-texto-criterios", "g-texto-termos", "percentil 95"):
            self.assertIn(trecho, h)
        chaves = [m["chave"] for m in real["metricas"] if m["regra"] in ("ate", "zero")]
        self.assertEqual(d["criterios"]["chaves"], chaves)
        self.assertEqual([s["nome"] for s in d["criterios"]["series"]], ["relatórios v2", "relatórios v3", "verbetes", "camada de leitura"])
        self.assertEqual(d["criterios"]["series"][1]["pct"], [rel["depois"]["criterios"][ch]["passam_pct"] for ch in chaves])
        self.assertEqual(d["criterios"]["series"][2]["pct"], [ver["antes"]["criterios"][ch]["passam_pct"] for ch in chaves])
        self.assertEqual(sum(d["termos"]["antes"]), sum(rel["antes"]["termos_sem_expansao"].values()) + sum(ver["antes"]["termos_sem_expansao"].values()))
        self.assertEqual(sum(d["termos"]["depois"]), sum(rel["depois"]["termos_sem_expansao"].values()) + sum(ver["depois"]["termos_sem_expansao"].values()))
        for m in real["metricas"]:
            self.assertIn(m["nome"], h, "toda métrica aparece com o nome, o limiar e a fonte")
        lim = real["limiares"]["valores"]["repeticao_razao"]["valor"]
        self.assertIn(f"{lim:.4f}".replace(".", ","), h)
        self.assertNotIn("—", h)
        self.assertNotIn("→", h)
        # ! Alteração de IA - Revisar: (10/11/2026) a aba mostra a curadoria das leituras: quantas estão curadas, quantas o analista aprovou e quantas reescreveu, e os
        # consertos do Claude, lidos de curadoria_leituras/respostas.json e consertos.json.
        # ! Motivo: a regra do painel pede que toda curadoria apareça numa aba lida dos arquivos; a aba ainda dizia que o que reprovava ficava "para a curadoria do Eric",
        # depois de as 39 leituras terem sido curadas por um analista e consertadas (decisão 115).
        cur = self.ctx.get("curadoria_leituras")
        self.assertTrue(cur and cur.get("respostas") and cur.get("consertos"), "respostas.json e consertos.json da curadoria existem em resultados_alvo/fase4/curadoria_leituras")
        d, h = tp.secao_texto(real, cur)
        cam = next(g for g in real["grupos"] if g["id"] == "camada_de_leitura")
        curadas = sum(1 for p in cam["pares"] if p["curado"])
        reescritas = sum(1 for x in cur["respostas"] if x["estado"] == "editada")
        aprovadas = sum(1 for x in cur["respostas"] if x["estado"] == "aprovada")
        n_cons = sum(len(v) for v in cur["consertos"].values())
        for trecho in (f"{curadas} de {ver['depois']['n']}", f"{reescritas} reescritas", f"{aprovadas} aprovadas como estavam", f"{n_cons} consertos", "um analista", "decisão 115",
                       "A curadoria, leitura a leitura"):
            self.assertIn(trecho, h, trecho)
        self.assertEqual(d["curadoria"], {"curadas": curadas, "aprovadas": aprovadas, "reescritas": reescritas, "consertos": n_cons, "leituras_consertadas": len(cur["consertos"])})
        self.assertNotIn("que a curadoria do Eric reescreve", h)
        self.assertIn("analista", pl.RESPOSTA_SIMPLES["texto"])
        self.assertNotIn("—", h)
        self.assertNotIn("→", h)
        secao = self.html[self.html.index('<section id="texto"'):].split("</section>")[0]
        self.assertIn(f'{rel["depois"]["aprovados"]} de {rel["depois"]["n"]}', secao, "a página real traz a leitura")
        self.assertEqual(json.dumps(self.dados_t["texto"], ensure_ascii=False)[:1], "{")

    def teste_arvore_usa_os_numeros_dos_json(self):
        # ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q3) a aba "Árvore de decisão" lê os arvores/INDICE.json das três corridas vigentes e o JSON de cada
        # trilha: as árvores, os nós que viraram decisões, as afirmações por rótulo, os casos com divergência e com cura, os filtros do Q2 e o explorador com um caso por
        # árvore; sem as pastas, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela: os números da aba têm de ser os dos índices gravados.
        self.assertIn("arvore", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("arvRotulos", "arvConfianca", "arvExplorar"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["arvore"])
        self.assertIn("arvore", pl.RESPOSTA_SIMPLES)
        for g in ("g-arvore-rotulos", "g-arvore-confianca"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_arvore(None)
        self.assertIn('<section id="arvore"', vazia)
        self.assertIn("arvore_de_decisao.py --saida", vazia)
        real = self.ctx.get("arvores")
        self.assertTrue(real, "arvores/INDICE.json existe nas três corridas vigentes")
        self.assertEqual([c["corrida"] for c in real], ["fase4_tela_v4", "fase4_ensaio_v4", "fase4_ineditos"])
        d, h = tp.secao_arvore(real)
        resumos = [c["indice"]["resumo"] for c in real]
        total = sum(r["trilhas"] for r in resumos)
        com_div, com_cura = sum(r["com_divergencia"] for r in resumos), sum(r["com_cura"] for r in resumos)
        observado = sum(r["rotulos"]["observado"] for r in resumos)
        afirmacoes = sum(r["afirmacoes"] for r in resumos)
        for trecho in (f"{total} árvores", f"{com_div} de {total}", f"{com_cura} de {total}", f"{observado} de {afirmacoes}", "g-arvore-rotulos", "g-arvore-confianca", "arv-explorador"):
            self.assertIn(trecho, h)
        self.assertEqual(d["resumo"]["arvores"], total)
        self.assertEqual(d["resumo"]["rotulos"]["observado"], observado)
        self.assertEqual(d["resumo"]["filtros"], {"n": sum(r["filtros"]["n"] for r in resumos), "aprovados": sum(r["filtros"]["aprovados"] for r in resumos)})
        self.assertEqual([s["nome"] for s in d["rotulos"]["series"]], ["observado", "conferido", "declarado", "desconhecido"])
        self.assertEqual(d["rotulos"]["series"][0]["n"], [r["rotulos"]["observado"] for r in resumos])
        self.assertEqual(sum(d["confianca"]["series"][0]["n"]), sum(r["por_confianca"].get("alta", 0) for r in resumos))
        casos = [x for c in d["explorador"]["corridas"] for x in c["casos"]]
        self.assertEqual(len(casos), total, "o explorador leva uma árvore por trilha")
        for x in casos:
            self.assertTrue(x["decisoes"] and all(a[1] in ("observado", "conferido", "declarado", "desconhecido") for dd in x["decisoes"] for a in dd["afirmacoes"]), x["nome"])
            self.assertEqual([dd["chave"] for dd in x["decisoes"]][:3], ["leitura", "verbetes", "causa"])
        com_cura_expl = [x for x in casos if x["resumo"]["cura"]]
        self.assertEqual(len(com_cura_expl), com_cura)
        self.assertTrue(all(x["decisoes"][-1]["chave"] == "cura" for x in com_cura_expl))
        padrao = d["explorador"]["padrao"]
        self.assertIn(padrao["caso"], [x["nome"] for x in d["explorador"]["corridas"][padrao["corrida"]]["casos"]])
        self.assertNotIn("—", h)
        self.assertNotIn("→", h)
        secao = self.html[self.html.index('<section id="arvore"'):].split("</section>")[0]
        self.assertIn(f"{com_div} de {total}", secao, "a página real traz a leitura")
        self.assertEqual(json.dumps(self.dados_t["arvore"], ensure_ascii=False)[:1], "{")

    def teste_progresso_e_git_usam_os_numeros_dos_json(self):
        # ! Alteração de IA - Revisar: (08/11/2026, Pós-Fase 4, pacote Q4) a aba "Barra e Git" lê taxas_progresso.json, erro_progresso.json e impacto_git.json (e
        # fumaca_progresso.json quando a fumaça real tiver rodado): as taxas do modelo nesta máquina, o erro da estimativa por fase e a prova da seleção pelo diff
        # do Git no histórico do repositório; sem os arquivos, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela: os números da aba têm de ser os dos arquivos gravados.
        self.assertIn("progresso", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("progErro", "progGit"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["progresso"])
        self.assertIn("progresso", pl.RESPOSTA_SIMPLES)
        for g in ("g-prog-erro", "g-git-pares"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_progresso(None, None, None)
        self.assertIn('<section id="progresso"', vazia)
        self.assertIn("progresso.py --taxas", vazia)
        taxas, erro, impacto = self.ctx.get("taxas_progresso"), self.ctx.get("erro_progresso"), self.ctx.get("impacto_git")
        self.assertTrue(taxas and erro and impacto, "os três JSON do Q4 existem em resultados_alvo/fase4")
        d, h = tp.secao_progresso(taxas, erro, impacto, self.ctx.get("fumaca_progresso"))
        m = taxas["por_modelo"]["qwen2.5:7b"]
        r = erro["por_modelo"]["qwen2.5:7b"]["fora_da_corrida"]
        for trecho in (f"{m['prefill_tokens_por_s']['mediana']:.1f}".replace(".", ","), f"{m['geracao_tokens_por_s']['mediana']:.2f}".replace(".", ","),
                       f"{r['total_s']['erro_abs_mediana_s']:.1f}".replace(".", ","), f"{impacto['resumo']['selecao_parcial']} de {impacto['resumo']['pares']}",
                       "g-prog-erro", "g-git-pares", "fumaça"):
            self.assertIn(trecho, h, trecho)
        self.assertEqual(d["erro"]["fases"], ["prefill", "geração", "prefill mais geração"])
        self.assertEqual(d["erro"]["series"][0]["n"][2], r["total_s"]["erro_abs_mediana_s"])
        self.assertEqual(len(d["git"]["pares"]), impacto["resumo"]["pares"])
        self.assertEqual(d["git"]["selecionados"], [len(p["selecao"]["cenarios"]) for p in impacto["pares"]])
        self.assertEqual(d["git"]["total"], impacto["mapa"]["cenarios"])
        self.assertEqual(d["resumo"]["registros"], m["n"])
        self.assertNotIn("—", h)
        self.assertNotIn("→", h)
        secao = self.html[self.html.index('<section id="progresso"'):].split("</section>")[0]
        self.assertIn(f"{impacto['resumo']['selecao_parcial']} de {impacto['resumo']['pares']}", secao, "a página real traz a leitura")
        self.assertEqual(json.dumps(self.dados_t["progresso"], ensure_ascii=False)[:1], "{")

    def teste_biblioteca_de_graficos_vai_embutida_quando_a_copia_local_confere(self):
        # ! Alteração de IA - Revisar: (26/11/2026, ficha 116) teste novo, escrito antes do código: `gerar_dashboard.biblioteca_de_graficos` embute no painel a cópia
        # local da biblioteca de gráficos (`ferramentas/terceiros/chart.umd.js`) quando o arquivo bate com o código de integridade do registro ao lado; sem a
        # cópia, o painel continua pedindo a biblioteca à internet; com a cópia diferente do registro, a geração para.
        # ! Motivo: o grupo decidiu trazer a biblioteca para o repositório, para os gráficos do painel funcionarem sem internet. Um arquivo de terceiros só entra
        # no HTML se for exatamente o que foi baixado e conferido; trocado ou cortado, ele não pode ir para dentro do painel sem ninguém perceber.
        import hashlib
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            self.assertEqual(gd.biblioteca_de_graficos(pasta), gd.TAG_DO_CDN, "sem a cópia local, o painel pede a biblioteca à internet, como antes")
            self.assertIn("cdn.jsdelivr.net/npm/chart.js@4.4.1", gd.TAG_DO_CDN)
            codigo = "/*! biblioteca de teste */ var Chart = function(){}; var s = '</script><p>';\n"
            (pasta / "chart.umd.js").write_bytes(codigo.encode("utf-8"))
            with self.assertRaises(ValueError, msg="cópia sem registro não entra no painel"):
                gd.biblioteca_de_graficos(pasta)
            registro = {"arquivos": {"chart.umd.js": {"sha256": hashlib.sha256(codigo.encode("utf-8")).hexdigest()}}}
            (pasta / "terceiros.json").write_text(json.dumps(registro), encoding="utf-8")
            embutida = gd.biblioteca_de_graficos(pasta)
            self.assertTrue(embutida.startswith("<script>") and embutida.endswith("</script>"))
            self.assertNotIn("cdn.jsdelivr.net", embutida)
            self.assertEqual(embutida.count("</script"), 1, "o fecha-script de dentro da biblioteca não pode fechar o bloco no meio")
            self.assertIn("var Chart = function(){}", embutida)
            (pasta / "chart.umd.js").write_bytes((codigo + "alert(1)").encode("utf-8"))
            with self.assertRaises(ValueError, msg="cópia que não bate com o código de integridade não entra no painel"):
                gd.biblioteca_de_graficos(pasta)
        # no repositório: a cópia existe, bate com o registro, e o painel gravado não pede mais a biblioteca à internet
        registro = json.loads((gd.PASTA_DE_TERCEIROS / "terceiros.json").read_text(encoding="utf-8"))
        ficha = registro["arquivos"]["chart.umd.js"]
        dados = (gd.PASTA_DE_TERCEIROS / "chart.umd.js").read_bytes()
        self.assertEqual(hashlib.sha256(dados).hexdigest(), ficha["sha256"])
        self.assertEqual((ficha["versao"], ficha["licenca"], ficha["bytes"]), ("4.4.1", "MIT", len(dados)))
        self.assertEqual(ficha["origem"], "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.js")
        self.assertIn("Chart.js v4.4.1", dados[:300].decode("utf-8"), "o arquivo traz o próprio aviso de versão e de licença")
        painel = (gd.RAIZ / "Documentacao" / "dashboard" / "painel-do-projeto.html").read_text(encoding="utf-8")
        self.assertNotIn('<script src="https://cdn.jsdelivr.net', painel, "o painel gravado não pede a biblioteca à internet")
        self.assertIn("Chart.js v4.4.1", painel)

    def teste_hub_e_selecao_pelo_git_usam_os_numeros_dos_json(self):
        # ! Alteração de IA - Revisar: (25/11/2026, Pós-Fase 4, pacotes Q6 e Q7) a aba "Hub e Git" lê hub.json (o que o hub central mostra: casos por corrida,
        # iterações, listas da revisão e testes, de `hub.py --resumo`) e conferencia_git.json (a seleção de cenários pelo Git conferida contra a rodada completa,
        # de `impacto_git.py --conferir-historico`); sem os arquivos, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o grupo decide por ela: os números da aba têm de ser os dos arquivos gravados,
        # e o texto novo do painel fala do grupo, sem o nome do autor.
        self.assertIn("hub", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("hubCorridas", "hubSelecao"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["hub"])
        self.assertIn("hub", pl.RESPOSTA_SIMPLES)
        for g in ("g-hub-corridas", "g-hub-selecao"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_hub(None, None)
        self.assertIn('<section id="hub"', vazia)
        self.assertIn("hub.py --resumo", vazia)
        hub, conf = self.ctx.get("hub"), self.ctx.get("conferencia_git")
        self.assertTrue(hub and conf, "hub.json e conferencia_git.json existem em resultados_alvo/fase4")
        d, h = tp.secao_hub(hub, conf)
        t, r = hub["total"], conf["resumo"]
        for trecho in (f"{t['casos']} casos", f"{t['casos_distintos']} casos distintos", f"{hub['testes']['total']} testes", f"{r['pares_com_falha_perdida']} de {r['pares']}",
                       "g-hub-corridas", "g-hub-selecao", "python hub.py", "--permitir-execucao", "--trace-na-falha", "--selecao git"):
            self.assertIn(trecho, h, trecho)
        self.assertEqual(d["corridas"]["casos"], [c["casos"] for c in hub["corridas"]])
        self.assertEqual(d["corridas"]["rotulos"], [c["rotulo"] for c in hub["corridas"]])
        self.assertEqual(d["selecao"]["deixados"], [len(p["deixados_de_fora"]) for p in conf["pares"]])
        self.assertEqual(d["selecao"]["perdidas"], [len(p["falhas_perdidas"]) for p in conf["pares"]])
        self.assertEqual(d["selecao"]["selecionados"], [len(p["selecionados"]) for p in conf["pares"]])
        for proibido in ("—", "→", "Eric", "você"):
            self.assertNotIn(proibido, h, proibido)
        # ! Alteração de IA - Revisar: (25/11/2026, noite; fichas 99 e 109) a aba passa a contar a corrida curta dos pacotes Q6 e Q7, lida de
        # `resultados_alvo/fase4_fumaca_q7/` (a decisão da seleção, os traces gravados e o Task Success), e o hub como central aberta pelo `Cobaia.exe`.
        # ! Motivo: a aba dizia que a prova com as cobaias e o modelo "fica para a máquina livre", e a corrida rodou em 25/11/2026; e o hub deixou de abrir só pela
        # linha de comando (decisão 170). Sem a pasta da corrida curta, a aba continua dizendo o que falta provar, em vez de inventar número.
        self.assertIn("Cobaia.exe", h, "o hub como central aberta pelo launcher")
        self.assertIn("fica para a máquina livre", h, "sem a corrida curta lida, a aba diz o que falta")
        fumaca = self.ctx.get("fumaca_q7")
        self.assertTrue(fumaca, "a corrida curta está em resultados_alvo/fase4_fumaca_q7")
        _, h2 = tp.secao_hub(hub, conf, fumaca)
        self.assertNotIn("fica para a máquina livre", h2)
        for trecho in (f"em {fumaca['traces']} cenários", f"{fumaca['task_success']} de {fumaca['execucoes']} execuções", "nenhuma seleção parcial rodou de verdade", "Cobaia.exe"):
            self.assertIn(trecho, h2, trecho)
        pasta = gd.EXP / "resultados_alvo" / "fase4_fumaca_q7"
        registros = [json.loads(l) for l in (pasta / "cenarios.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(fumaca["traces"], len(list((pasta / "traces").glob("*.zip"))))
        self.assertEqual((fumaca["execucoes"], fumaca["task_success"]), (len(registros), sum(1 for r in registros if r["task_success"])))
        self.assertEqual(fumaca["modo"], json.loads((pasta / "impacto_git.json").read_text(encoding="utf-8"))["decisao"]["modo"])
        for proibido in ("—", "→", "Eric", "você"):
            self.assertNotIn(proibido, h2, proibido)
        # numa cópia do repositório sem a pasta `traces/` da corrida curta, a aba não conta traces: diz onde eles são gravados, sem número
        _, h3 = tp.secao_hub(hub, conf, {**fumaca, "traces": None})
        self.assertNotIn("None", h3)
        self.assertNotIn(f"em {fumaca['traces']} cenários", h3)
        self.assertIn("nos cenários em que o roteiro falhou", h3)
        # ! Alteração de IA - Revisar: (26/11/2026, ficha 113) a aba conta a corrida lançada pelo botão do hub, lida de `botao_do_hub.json`, e o molde visual.
        # ! Motivo: o botão rodou com o modelo em 26/11/2026, e a aba ainda dizia que ele não tinha rodado; sem o derivado, ela continua dizendo isso.
        self.assertIn("ainda não rodou", h2, "sem o resumo das corridas do botão, a aba diz que a prova falta")
        self.assertIn("diagramas", h2, "o molde visual do hub")
        botao = self.ctx.get("botao_do_hub")
        self.assertTrue(botao and botao["corridas"], "botao_do_hub.json existe em resultados_alvo/fase4")
        ultima = botao["corridas"][-1]
        _, h4 = tp.secao_hub(hub, conf, fumaca, botao)
        self.assertNotIn("ainda não rodou", h4)
        self.assertIn(f"em {ultima['task_success']} de {ultima['execucoes']} execuções", h4)
        # (26/11/2026, decisão 176) quando a corrida do botão gravou a hora de cada etapa, a aba diz em quantos casos o diagrama tem o tempo das seis
        self.assertTrue(ultima["marcas"] > 0, "a última corrida do botão gravou as marcas da hora de cada etapa")
        self.assertIn(f"em {ultima['casos_com_o_tempo_das_seis_etapas']} dos {ultima['execucoes']} casos", h4)
        _, h5 = tp.secao_hub(hub, conf, fumaca, {"corridas": [{**ultima, "marcas": 0, "casos_com_o_tempo_das_seis_etapas": 0}]})
        self.assertNotIn("tempo das seis etapas em", h5, "corrida do botão sem as marcas: a aba não fala do tempo das seis")
        for proibido in ("—", "→", "Eric", "você"):
            self.assertNotIn(proibido, h4, proibido)
        secao = self.html[self.html.index('<section id="hub"'):].split("</section>")[0]
        self.assertIn(f"{t['casos']} casos", secao, "a página real traz a leitura")
        self.assertIn(f"em {fumaca['traces']} cenários", secao, "a página real traz a corrida curta")
        self.assertNotIn("ainda não rodou", secao, "a página real traz a prova do botão")
        self.assertEqual(json.dumps(self.dados_t["hub"], ensure_ascii=False)[:1], "{")

    def teste_revisao_v3_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (10/11/2026, Pós-Fase 4, pacote Q5) a aba "Revisão humana" lê leitura_revisao_v3.json (a sessão com revisor humano dos
        # relatórios v3 e das árvores da corrida 24, ficha 40 opção b): a adesão apropriada por grupo, o erro localizado, o tempo até a decisão, a utilidade e a
        # tabela caso a caso com o comentário do revisor; sem o arquivo, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela: os números da aba têm de ser os do arquivo gravado.
        self.assertIn("revisaov3", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("revV3Adesao", "revV3Utilidade"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["revisaov3"])
        self.assertIn("revisaov3", pl.RESPOSTA_SIMPLES)
        for g in ("g-revv3-adesao", "g-revv3-utilidade"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_revisao_v3(None)
        self.assertIn('<section id="revisaov3"', vazia)
        self.assertIn("avaliar_fase4.py --revisao_v3", vazia)
        rev = self.ctx.get("revisao_v3")
        self.assertTrue(rev, "leitura_revisao_v3.json existe em resultados_alvo/fase4")
        d, h = tp.secao_revisao_v3(rev, self.ctx.get("revisao_trilha"))
        r = rev["resumo"]
        certos, errados = rev["adesao"][0], rev["adesao"][1]
        for trecho in (f"{r['adesao_apropriada']} de {r['relatorios']}", f"{r['adesao_pct']:.1f}".replace(".", ","), f"{r['erros_localizados']} de {r['erros_na_amostra']}",
                       f"{certos['aceitou']} de {certos['n']}", f"{errados['recusou']} de {errados['n']}", "g-revv3-adesao", "g-revv3-utilidade", "ficha 40", "relatorio-",
                       rev["casos"][0]["comentario"][:40]):
            self.assertIn(trecho, h, trecho)
        self.assertEqual(d["adesao"]["grupos"], [certos["grupo"], errados["grupo"]])
        self.assertEqual(d["adesao"]["series"][0]["n"], [certos["apropriadas"], errados["apropriadas"]])
        self.assertEqual(d["adesao"]["series"][1]["n"], [certos["n"] - certos["apropriadas"], errados["n"] - errados["apropriadas"]])
        self.assertEqual(sum(d["utilidade"]["series"][0]["n"]) + sum(d["utilidade"]["series"][1]["n"]), r["relatorios"])
        self.assertEqual(d["resumo"]["adesao_pct"], r["adesao_pct"])
        self.assertEqual(h.count("<code>relatorio-"), len([c for c in rev["casos"] if c["apropriada"] is False]))
        # ! Alteração de IA - Revisar: (10/11/2026) a aba diz quem respondeu cada relatório e só dá o tempo onde ele foi medido.
        # ! Motivo: a versão de 10/11/2026 dizia que o Eric tinha lido os 36 relatórios em 31 s de mediana; quase todas as respostas vieram de um analista, coladas
        # pelo Eric, e o tempo que a página mediu nelas era o da troca entre os dois.
        origem = {x["origem"]: x["n"] for x in rev["por_origem"]}
        tempo_n = next(x for x in rev["tempo"] if x["grupo"] == "todos")["n"]
        self.assertGreater(origem.get("analista", 0), 0, "a leitura gravada separa as respostas do analista")
        for trecho in (f"{origem['analista']} de {r['relatorios']}", "um analista", "troca entre os dois", "digitada ou colada pelo Eric",
                       f"{rev['pagina']['intervalo_entre_relatorios_mediana_s']} s", "decisão 114", "Quem respondeu"):
            self.assertIn(trecho, h, trecho)
        # o tempo: sem nenhuma resposta dada na página por quem leu, a aba diz que ele não foi medido e não mostra número nenhum de segundos como tempo de leitura
        if tempo_n:
            self.assertIn(f"medido em {tempo_n} de {r['relatorios']}", h)
        else:
            self.assertIn(f"não foi medido em nenhum dos {r['relatorios']}", h)
            self.assertNotIn("n/d s", h)
        if rev.get("quem_leu"):
            self.assertIn(rev["quem_leu"]["quem"], h)
            self.assertIn(rev["quem_leu"]["relacao_com_o_projeto"], h)
        for trecho in ("O revisor (o autor do trabalho) leu os", "Decidir é rápido"):
            self.assertNotIn(trecho, h, trecho)
        self.assertEqual(d["resumo"]["respostas_do_analista"], origem["analista"])
        self.assertEqual(d["resumo"]["tempo_medido_em"], tempo_n)
        self.assertIn("analista", pl.RESPOSTA_SIMPLES["revisaov3"])
        self.assertNotIn("meio minuto", pl.RESPOSTA_SIMPLES["revisaov3"])
        self.assertNotIn("—", h)
        self.assertNotIn("→", h)
        secao = self.html[self.html.index('<section id="revisaov3"'):].split("</section>")[0]
        self.assertIn(f"{r['adesao_apropriada']} de {r['relatorios']}", secao, "a página real traz a leitura")
        self.assertEqual(json.dumps(self.dados_t["revisaov3"], ensure_ascii=False)[:1], "{")

    def teste_sem_notas_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (10/11/2026, ficha 63 opção b, decisão 116) a aba "Notas do modelo" lê sem_notas_previa.json (a prévia sem modelo da corrida 25:
        # o que muda no contexto dos 72 casos quando a biblioteca perde as notas do modelo e os verbetes aprendidos) e, quando a corrida tiver rodado, sem_notas.json
        # (os pares contra as corridas 22 e 24 e o veredito pela regra fixada antes); sem os arquivos, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela. A corrida ainda não rodou: a aba tem de dizer isso, mostrar
        # o que já se sabe sem o modelo e, depois da corrida, mostrar o resultado sem ninguém mexer no código.
        self.assertIn("semnotas", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("semNotasContexto", "semNotasPares"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["semnotas"])
        self.assertIn("semnotas", pl.RESPOSTA_SIMPLES)
        for g in ("g-semnotas-contexto", "g-semnotas-pares"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_sem_notas(None, None)
        self.assertIn('<section id="semnotas"', vazia)
        self.assertIn("experimento_sem_notas.py --previa", vazia)
        previa = self.ctx.get("sem_notas_previa")
        self.assertTrue(previa, "sem_notas_previa.json existe em resultados_alvo/fase4")
        r, b = previa["resumo"], previa["biblioteca"]
        d, h = tp.secao_sem_notas(previa, None)
        for trecho in (f"{b['notas_retiradas']} notas", f"{b['notas_em_forma_de_instrucao']} de {b['notas_retiradas']}", f"{r['contextos_que_mudam']} de {r['casos']}",
                       f"{r['com_aprendido_na_referencia']} de {r['casos']}", "decisão 116", "ficha 63", "rodar_experimento_sem_notas.ps1", "corrida 22", "corrida 24", "corrida 16",
                       previa["casos_com_verbetes_diferentes"][0]["caso"], "g-semnotas-contexto", "ainda não rodou", "0,05"):
            self.assertIn(trecho, h, trecho)
        # antes da corrida o gráfico dos pares já existe, só com os acertos das corridas de referência (todo gráfico da página tem a sua leitura, e toda leitura o seu gráfico)
        self.assertIn("g-semnotas-pares", h)
        self.assertEqual([s["n"] for s in d["pares"]["series"]], [[x["acertos_referencia"] for x in previa["por_banco"]]])
        self.assertEqual(d["previa"]["casos"], r["casos"])
        self.assertEqual([sum(s["n"][i] for s in d["previa"]["series"]) for i in range(len(d["previa"]["grupos"]))], [x["casos"] for x in previa["por_banco"]])
        # com a leitura da corrida, a aba mostra o veredito, os pares e o segundo gráfico, e deixa de dizer que não rodou
        par = {"casos": 36, "acertos_sem_notas": 28, "acerto_sem_notas_pct": 77.8, "wilson_lo_pct": 61.9, "wilson_hi_pct": 88.3, "acertos_referencia": 31, "acerto_referencia_pct": 86.1,
               "b": 1, "c": 4, "saldo": -3, "p": 0.375, "mesmo_rotulo": 30, "ganhos": ["lex-1"], "perdas": ["lex-2", "lex-3", "sin-5", "efe-5"]}
        leitura = {"metadados": {"corrida": "fase4_sem_notas", "gerado_em": "2026-11-11T10:00:00"}, "condicoes": {"versao_ollama": "0.40.15"},
                   "regra": {"alfa": 0.05, "texto": previa["regra"], "pareavel": True, "mesma_versao_das_referencias": False,
                             "ponte": {"corrida": "fase3b_ponte_04015", "versao": "0.40.15", "b": 1, "c": 0, "n": 35, "limite": 2, "pareavel": True}},
                   "resumo": {**par, "casos": 72, "acertos_sem_notas": 53, "acerto_sem_notas_pct": 73.6, "acertos_referencia": 56, "acerto_referencia_pct": 77.8, "b": 2, "c": 5, "saldo": -3, "p": 0.4531,
                              "mesmo_rotulo": 61, "completo": True, "sai_do_ruido": False, "veredito": "dentro do ruído", "tokens_entrada_mediana": 1010, "tokens_entrada_mediana_referencia": 1150,
                              "segundos_mediana": 58.2, "segundos_mediana_referencia": 66.4},
                   "por_banco": [{**par, "banco": "avaliacao", "referencia": "corrida 22"}, {**par, "banco": "ineditos", "referencia": "corrida 24", "acertos_sem_notas": 25, "acertos_referencia": 25,
                                                                                            "b": 1, "c": 1, "p": 1.0, "ganhos": ["run-22"], "perdas": ["lex-27"]}],
                   "por_mudanca_do_contexto": [{"mudanca": m, "casos": n, "acertos_sem_notas": n - 5, "acertos_referencia": n - 4, "b": 1, "c": 2, "mesmo_rotulo": n - 3}
                                               for m, n in (("contexto idêntico", 0), ("mesmos verbetes, sem as notas", 59), ("mesmos verbetes, outra ordem", 4), ("verbetes diferentes", 9))],
                   "contra_a_corrida_16": {"corrida": "16", **par, "biblioteca": "1fca10f1a6f6", "versao_ollama": "0.40.2"}, "por_classe": [],
                   "casos": [{"caso": "lex-2", "banco": "avaliacao", "gabarito": "campo_ausente", "rotulo": "tipo_divergente", "rotulo_referencia": "campo_ausente", "mudou": "perda",
                              "mudanca_do_contexto": "mesmos verbetes, sem as notas", "verbetes_ids": ["a", "b", "c"], "verbetes_ids_referencia": ["a", "b", "c"]},
                             {"caso": "lex-9", "banco": "avaliacao", "gabarito": "campo_ausente", "rotulo": "campo_ausente", "rotulo_referencia": "campo_ausente", "mudou": "",
                              "mudanca_do_contexto": "mesmos verbetes, sem as notas", "verbetes_ids": ["a", "b", "c"], "verbetes_ids_referencia": ["a", "b", "c"]}]}
        d2, h2 = tp.secao_sem_notas(previa, leitura)
        for trecho in ("dentro do ruído", "53 de 72", "56 de 72", "0,453", "fase3b_ponte_04015", "g-semnotas-pares", "<code>lex-2</code>", "1fca10f1a6f6"):
            self.assertIn(trecho, h2, trecho)
        self.assertNotIn("ainda não rodou", h2)
        self.assertNotIn("<code>lex-9</code>", h2, "a tabela caso a caso traz só os que mudaram de acerto")
        self.assertEqual([s["n"] for s in d2["pares"]["series"]], [[28, 25], [31, 25]])

    def teste_segundo_passe_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (10/11/2026, ficha 66 opção b, decisão 120) a aba "Segundo passe" lê segundo_passe_previa.json (a prévia sem modelo da corrida 26: os
        # casos com sinal, o que o segundo pedido alcança, o tamanho do prompt e os desenhos descartados) e, quando a corrida tiver rodado, segundo_passe.json (o que a
        # segunda resposta consertaria e estragaria, o que a regra de escolha trocou e o veredito pela regra fixada antes); sem os arquivos, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela. A corrida ainda não rodou: a aba tem de dizer isso, mostrar o
        # que a conta sem modelo já diz (o resultado não tem como sair do ruído) e, depois da corrida, mostrar o resultado sem ninguém mexer no código. Os dois gráficos
        # existem antes e depois da corrida, porque todo gráfico da página precisa da sua leitura e toda leitura do seu gráfico.
        self.assertIn("segpasse", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("segPasseAlcance", "segPasseResultado"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["segpasse"])
        self.assertIn("segpasse", pl.RESPOSTA_SIMPLES)
        for g in ("g-segpasse-alcance", "g-segpasse-resultado"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_segundo_passe(None, None)
        self.assertIn('<section id="segpasse"', vazia)
        self.assertIn("experimento_segundo_passe.py --previa", vazia)
        previa = self.ctx.get("segundo_passe_previa")
        self.assertTrue(previa, "segundo_passe_previa.json existe em resultados_alvo/fase4")
        r, des = previa["resumo"], previa["desenho"]
        d, h = tp.secao_segundo_passe(previa, None)
        for trecho in (f"{r['com_sinal']} de {r['casos']}", f"{r['erros_com_sinal']} dos {r['erros']}", f"{r['erros_ao_alcance']} dos {r['erros_com_sinal']}", "decisão 120", "ficha 66",
                       "rodar_fila_pre_fase5.ps1", "corrida 22", "corrida 24", str(des["limite_de_tokens"]), "ainda não rodou", "0,05", "g-segpasse-alcance", "g-segpasse-resultado",
                       previa["casos"][0]["caso"], "posições 4 a 6", "descartado", "escolhido"):
            self.assertIn(trecho, h, trecho)
        # antes da corrida o gráfico do resultado traz só os erros e os acertos da primeira resposta, por sinal
        self.assertEqual([s["n"] for s in d["resultado"]["series"]], [[x["erros"] for x in previa["por_sinal"]], [x["acertos"] for x in previa["por_sinal"]]])
        self.assertEqual(d["alcance"]["grupos"], [x["sinal"] for x in previa["por_sinal"]])
        self.assertEqual([sum(s["n"][i] for s in d["alcance"]["series"]) for i in range(len(d["alcance"]["grupos"]))], [x["casos"] for x in previa["por_sinal"]])
        # com a leitura da corrida, a aba mostra o veredito, o que a segunda resposta faria sozinha e o que a regra trocou, e deixa de dizer que não rodou
        grupo = {"casos": 8, "erros_primeira": 3, "acertos_primeira": 5, "acertos_segunda": 3, "mesmo_rotulo": 4, "consertaria": 1, "estragaria": 2, "trocas": 1, "b": 1, "c": 0}
        leitura = {"metadados": {"corrida": "fase4_segundo_passe", "gerado_em": "2026-11-11T12:00:00"},
                   "condicoes": {"versao_ollama": "0.40.15", "verbetes_seguintes": 3, "posicoes": [4, 5, 6], "limite_de_tokens": des["limite_de_tokens"]},
                   "regra": {"alfa": 0.05, "texto": previa["regra"], "escolha": "fica a primeira resposta, salvo quando a segunda é mais provável e não acende sinal", "pareavel": True,
                             "mesma_versao_das_referencias": False, "ponte": {"corrida": "fase3b_ponte_04015", "versao": "0.40.15", "b": 1, "c": 0, "n": 35, "limite": 2, "pareavel": True}},
                   "resumo": {"casos": 72, "com_sinal": 24, "segundos_passes": 24, "acertos_primeira": 56, "acertos_final": 55, "erros_primeira_com_sinal": 10, "acertos_primeira_com_sinal": 14,
                              "acertos_segunda": 9, "mesmo_rotulo": 13, "consertaria": 2, "estragaria": 5, "trocas": 4, "b": 1, "c": 2, "saldo": -1, "p": 1.0, "ganhos": ["sin-5"],
                              "perdas": ["efe-2", "lex-8"], "completo": True, "sai_do_ruido": False, "veredito": "dentro do ruído", "tokens_entrada_mediana": 1290,
                              "tokens_entrada_mediana_primeira": 1185, "tokens_entrada_maximo": 1520, "limite_de_tokens": des["limite_de_tokens"], "acima_do_limite": 7, "segundos_mediana": 71.2,
                              "segundos_mediana_primeira": 66.0, "segundos_no_total": 1700.0},
                   "por_sinal": [{"sinal": g, **grupo} for g in des["grupos_de_sinal"]],
                   "por_banco": [{"banco": "avaliacao", "referencia": "corrida 22", **grupo, "casos": 36, "com_sinal": 8, "segundos_passes": 8, "acertos_primeira_no_banco": 31},
                                 {"banco": "ineditos", "referencia": "corrida 24", **grupo, "casos": 36, "com_sinal": 16, "segundos_passes": 16, "acertos_primeira_no_banco": 25}],
                   "por_alcance": [{"alcance": a, **grupo} for a in des["alcances"]],
                   "por_regra": [{"regra": nome, "trocas": t, "b": b, "c": c, "acertos": 56 + b - c, "p": 1.0}
                                 for nome, t, b, c in (("sempre a primeira (o agente de hoje)", 0, 0, 0), ("sempre a segunda", 11, 2, 5), ("a de maior probabilidade, sem olhar os sinais", 6, 2, 3),
                                                       ("a regra fixada antes da corrida", 4, 1, 2))],
                   "motivos": [{"motivo": "as duas respostas dão a mesma causa", "casos": 13, "troca": False},
                               {"motivo": "a segunda dá outra causa da lista, sem sinal aceso e com probabilidade maior", "casos": 4, "troca": True}],
                   "casos": [{"caso": "sin-5", "banco": "avaliacao", "sinal": des["grupos_de_sinal"][0], "gabarito": "campo_ausente", "rotulo_primeira": "colecao_no_lugar_de_objeto", "acerto_primeira": False,
                              "p_primeira": 0.625, "rotulo_segunda": "campo_ausente", "acerto_segunda": True, "p_segunda": 0.91, "selo_segunda": "medio", "fonte_divergente_segunda": False,
                              "efeito_da_segunda": "consertaria", "fica": "segunda", "motivo": "a segunda dá outra causa da lista, sem sinal aceso e com probabilidade maior", "mudou": "ganho",
                              "alcance": des["alcances"][1], "verbetes_segunda": ["campo_ausente", "campo_renomeado", "valor_fora_do_dominio"], "tokens_entrada": 1180}]}
        d2, h2 = tp.secao_segundo_passe(previa, leitura)
        for trecho in ("dentro do ruído", "2 dos 10", "5 dos 14", "de 56 a 55", "1,000", "fase3b_ponte_04015", "<code>sin-5</code>", "sempre a segunda", "a regra fixada antes da corrida"):
            self.assertIn(trecho, h2, trecho)
        self.assertNotIn("ainda não rodou", h2)
        self.assertEqual([s["n"] for s in d2["resultado"]["series"]], [[3, 3, 3], [5, 5, 5], [1, 1, 1], [2, 2, 2], [1, 1, 1], [0, 0, 0]])
        self.assertNotIn("—", h2)
        self.assertNotIn("→", h2)
        secao = self.html[self.html.index('<section id="segpasse"'):].split("</section>")[0]
        self.assertIn(f"{r['com_sinal']} de {r['casos']}", secao, "a página real traz a prévia")
        # ! Alteração de IA - Revisar: (11/11/2026) a aba também é montada com uma leitura que sai do próprio `experimento_segundo_passe.resumir`, e não só com a
        # leitura escrita à mão acima.
        # ! Motivo: a fila regera o painel logo depois da corrida, na janela do Eric; se a leitura gravada pela corrida tivesse uma chave com outro nome, a aba só
        # quebraria lá, no fim de quatro horas de máquina.
        import os
        os.environ.setdefault("RESULTADOS_DIR", "resultados_alvo")
        sys.path.insert(0, str(gd.EXP))
        from testar_pos_fase4 import _dados_do_segundo_passe, _resumo_sp
        real = _resumo_sp(_dados_do_segundo_passe(), corrida="fase4_segundo_passe")
        d3, h3 = tp.secao_segundo_passe(previa, real)
        self.assertIn(real["resumo"]["veredito"], h3)
        self.assertIn(f"<code>{real['casos'][0]['caso']}</code>", h3)
        self.assertNotIn("ainda não rodou", h3)
        self.assertEqual(len(d3["resultado"]["series"]), 6)

    def teste_analista_usa_os_numeros_dos_json(self):
        # ! Alteração de IA - Revisar: (10/11/2026, ficha 67 opção b, decisão 121) a aba "Analista de documentação" lê portoes_m1.json (a medida M1: os portões 3, 4 e 5 da
        # proposta aplicados às 92 propostas da corrida 20, contra a revisão humana) e, da corrida 27 (a medida M2), a prévia sem modelo e a leitura quando existirem; sem
        # os arquivos, o estado vazio.
        # ! Motivo: a regra do painel é uma aba por análise, lida do JSON versionado, e o Eric decide por ela. A M1 já rodou; a corrida 27 espera o Eric, e a aba tem de
        # mostrar as duas coisas sem número digitado. Os gráficos existem antes e depois da corrida, porque todo gráfico da página precisa da sua leitura.
        self.assertIn("analista", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("analistaPortoes", "analistaSequencia"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["analista"])
        self.assertIn("analista", pl.RESPOSTA_SIMPLES)
        for g in ("g-analista-portoes", "g-analista-sequencia"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        _, vazia = tp.secao_analista(None, None, None)
        self.assertIn('<section id="analista"', vazia)
        self.assertIn("portoes_de_edicao.py --m1", vazia)
        m1 = self.ctx.get("portoes_m1")
        self.assertTrue(m1, "portoes_m1.json existe em resultados_alvo/fase4")
        r = m1["resumo"]
        d, h = tp.secao_analista(m1, None, None)
        for trecho in (f"{r['forma_recusa']} das {r['propostas']}", f"{r['sobram_depois_dos_tres']} de {r['revisadas']}", "decisão 121", "ficha 67", "M1", "corrida 20", "g-analista-portoes",
                       "g-analista-sequencia", f"<code>{m1['revisadas'][0]['caso']}</code>", "revisão humana"):
            self.assertIn(trecho, h, trecho)
        self.assertEqual(len(d["portoes"]["grupos"]), len(m1["por_portao"]))

        def recusa(p, veredito):
            return next(x["recusa"] for x in p["nas_revisadas"]["por_veredito"] if x["veredito"] == veredito)

        self.assertEqual([s["n"] for s in d["portoes"]["series"]], [[recusa(p, v) for p in m1["por_portao"]] for v in ("Errada", "Parcial", "Correta")])
        etapas = m1["em_sequencia"] + m1["outras_sequencias"]
        self.assertEqual([sum(s["n"][i] for s in d["sequencia"]["series"]) for i in range(len(d["sequencia"]["grupos"]))], [x["sobram"] for x in etapas])
        self.assertNotIn("→", h)
        secao = self.html[self.html.index('<section id="analista"'):].split("</section>")[0]
        self.assertIn(f"{r['forma_recusa']} das {r['propostas']}", secao, "a página real traz a M1")
        # ! Alteração de IA - Revisar: (11/11/2026, decisão 121) a parte da corrida 27 (medida M2) na mesma aba: antes de a corrida rodar, a prévia sem modelo
        # (analista_previa.json: os 54 casos, a ficha, o tamanho do pedido, as instruções congeladas com o hash) e dois gráficos que já existem (as três leituras só com a
        # corrida 20, e os casos com lacuna e sem lacuna); depois, a leitura (analista.json) com os três vereditos e, quando houver, a revisão humana às cegas.
        # ! Motivo: a corrida 27 roda na janela do Eric, e a aba tem de mostrar o que já se sabe e o prompt que ele aprova, e depois o resultado, sem ninguém mexer no
        # código. A leitura de teste sai do próprio `experimento_analista.resumir`, para o formato que a aba lê ser o que a corrida grava.
        import os
        os.environ.setdefault("RESULTADOS_DIR", "resultados_alvo")
        sys.path.insert(0, str(gd.EXP))
        import experimento_analista as ea
        from testar_pos_fase4 import _dados_do_analista
        for f in ("analistaLeituras", "analistaCasos"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["analista"])
        for g in ("g-analista-leituras", "g-analista-casos"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        previa = self.ctx.get("analista_previa")
        self.assertTrue(previa, "analista_previa.json existe em resultados_alvo/fase4")
        p, c20 = previa["resumo"], previa["corrida_20"]
        d3, h3 = tp.secao_analista(m1, previa, None)
        for trecho in ("ainda não rodou", previa["prompt"]["hash_das_instrucoes"], f"{p['com_lacuna']} de {p['casos']}", "rodar_fila_pre_fase5.ps1", "g-analista-leituras", "g-analista-casos",
                       "corrida 27", "M2", "revisao_propostas.py", f"<code>{previa['casos'][0]['caso']}</code>", previa["prompt"]["lembrete_final"], f"{p['minutos_estimados']} minutos",
                       f"{r['forma_recusa']} das {r['propostas']}", "g-analista-portoes"):
            self.assertIn(trecho, h3, trecho)
        self.assertIn('<pre class="bruto">', h3, "as instruções do analista aparecem inteiras, como texto")
        # antes da corrida o gráfico das leituras só tem a corrida 20, e o dos casos só os grupos e quem o desenho chamaria
        self.assertEqual([s["nome"] for s in d3["leituras"]["series"]], ["corrida 20"])
        self.assertEqual(d3["leituras"]["series"][0]["rotulos"], [f"{c20['abstencoes']} de {c20['casos']}", f"{c20['afirmacoes']} de {c20['com_texto']}",
                                                                 f"{c20['por_veredito']['Correta']} de {c20['passaram_nos_filtros']}"])
        self.assertEqual(len(d3["leituras"]["grupos"]), 3)
        self.assertEqual([s["nome"] for s in d3["casos"]["series"]], ["casos do grupo", "o desenho chamaria o analista"])
        self.assertEqual(d3["casos"]["series"][0]["n"], [p["com_lacuna"], p["sem_lacuna"]])
        self.assertEqual(sum(d3["casos"]["series"][1]["n"]), p["seriam_chamados"])
        self.assertEqual(d3["portoes"], d["portoes"], "os gráficos da M1 continuam os mesmos")
        self.assertNotIn("→", h3)
        # o prompt de exemplo traz o verbete como o modelo o lê, e o verbete é texto de origem: o travessão dele fica; fora desses blocos, nenhum
        self.assertNotIn("—", re.sub(r"<pre.*?</pre>", "", h3, flags=re.DOTALL))
        # com a leitura da corrida, a aba mostra as três leituras com o veredito de cada uma e deixa de dizer que não rodou
        x = _dados_do_analista()
        lei = ea.resumir(x["registros"], x["corrida20"], x["condicoes"], ponte=x["ponte"], corrida="fase4_analista", gerado_em="2026-11-11T12:00:00")
        d4, h4 = tp.secao_analista(m1, previa, lei)
        self.assertNotIn("ainda não rodou", h4)
        for trecho in ("2 de 10", "5 de 6", "sai do ruído: mais afirmações na corrida 27", "falta a revisão humana", "fase3b_ponte_04015", "<code>c-n1</code>", "dentro do ruído",
                       "A rota de lista devolve os sete campos do contrato em cada item.", ea.DESTINOS[-1], "g-analista-leituras", "g-analista-casos"):
            self.assertIn(trecho, h4, trecho)
        self.assertEqual([s["nome"] for s in d4["leituras"]["series"]], ["corrida 20", "corrida 27"])
        self.assertEqual(d4["leituras"]["series"][1]["rotulos"], ["2 de 10", "5 de 6", "sem revisão"])
        self.assertEqual(d4["leituras"]["series"][1]["n"], [20.0, 83.3, None])
        self.assertEqual([s["nome"] for s in d4["casos"]["series"]], ["casos do grupo", "o desenho chamaria o analista", "abstenções", "propostas", "passam nos cinco portões"])
        self.assertEqual([s["n"] for s in d4["casos"]["series"]][2:], [[0, 2], [7, 0], [4, 0]])
        # com a revisão humana às cegas gravada, entram quem revisou, a parcela correta das duas corridas e os portões contra a revisão
        revisao = {"quem": "revisor de teste", "itens": [{"origem": "27", "caso": c, "veredito": v} for c, v in (("c-n1", "Correta"), ("c-n2", "Correta"), ("c-n3", "Parcial"), ("c-s1", "Errada"),
                                                                                                             ("c-x8", "Correta"), ("c-x9", "Correta"))]
                   + [{"origem": "20", "caso": f"z-{n}", "veredito": v} for n, v in enumerate(["Correta"] * 2 + ["Parcial"] * 9 + ["Errada"] * 9)]}
        lei_r = ea.resumir(x["registros"], x["corrida20"], x["condicoes"], ponte=x["ponte"], corrida="fase4_analista", gerado_em="2026-11-11T12:00:00", revisao=revisao)
        d5, h5 = tp.secao_analista(m1, previa, lei_r)
        for trecho in ("revisor de teste", "4 de 6", "2 de 20", "sai do ruído: parcela correta maior na corrida 27", "pelo mesmo revisor"):
            self.assertIn(trecho, h5, trecho)
        self.assertNotIn("falta a revisão humana", h5)
        self.assertEqual(d5["leituras"]["series"][1]["rotulos"], ["2 de 10", "5 de 6", "4 de 6"])
        self.assertIn(f"{p['com_lacuna']} de {p['casos']}", secao, "a página real traz a prévia da corrida 27")

    def teste_fluxo_usa_os_numeros_dos_json(self):
        # ! Alteração de IA - Revisar: (10/11/2026, decisão 118, sessão da pesquisa) a aba "Fluxo do agente" lê resumo_para_o_painel.json (as contagens da rodada 7 da pesquisa, os
        # vereditos por ideia, o mapa e as tabelas, gerados por integrar_pesquisa_fluxo_do_agente.py) e medidas_do_repositorio.json (os números das corridas, de
        # medidas_fluxo_do_agente.py), e mostra as fichas 65 a 67; sem os arquivos, o estado vazio. A aba Pesquisa passa a contar a rodada 7.
        # ! Motivo: a regra do painel é uma aba por análise, lida dos JSON versionados, e o Eric decide por ela: as três fichas novas estão abertas, e os números da aba têm
        # de ser os dos dois arquivos, nunca digitados.
        self.assertIn("fluxo", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        for f in ("fluxoConferencia", "fluxoPosicao", "fluxoCusto", "fluxoAfirmacoes"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
            self.assertIn(f, tp.DESENHAR_TOPICOS["fluxo"])
        self.assertIn("fluxo", pl.RESPOSTA_SIMPLES)
        for g in ("g-fluxo-conferencia", "g-fluxo-posicao", "g-fluxo-custo", "g-fluxo-afirmacoes"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
        self.assertIn(("fluxo", "Tema"), pl.TABELAS_A_VISTA)
        _, vazia = tp.secao_fluxo(None, None, [])
        self.assertIn('<section id="fluxo"', vazia)
        self.assertIn("integrar_pesquisa_fluxo_do_agente.py", vazia)
        resumo, medidas = self.ctx.get("fluxo_resumo"), self.ctx.get("fluxo_medidas")
        self.assertTrue(resumo and medidas, "resumo_para_o_painel.json e medidas_do_repositorio.json existem em dados/pesquisa-fluxo-do-agente")
        d, h = tp.secao_fluxo(resumo, medidas, self.ctx["pend"])
        tot = resumo["totais"]
        conf = medidas["ideia_1"]["conferencia_depois_da_resposta"]["por_corrida"]
        os72 = medidas["ideia_2"]["os_72_casos"]
        forma = medidas["ideia_3"]["forma_de_instrucao"]
        cen = medidas["ideia_3"]["cenarios_do_analista"]
        for trecho in (f"{tot['fontes']} fontes", f"{tot['aprovadas']} de {tot['afirmacoes']}", f"{conf[3]['erros_contraditos']} de {conf[3]['erros']}",
                       f"{os72['disparos']} de {os72['casos']}", f"{forma['em_forma_de_instrucao']} de {forma['propostas']}", "ficha 65", "ficha 66", "ficha 67", "decisão 118",
                       "proposta-analista-de-documentacao.md", "levantamento-2026-11-10-fluxo-do-agente.md", "g-fluxo-conferencia", "g-fluxo-posicao", "g-fluxo-custo", "g-fluxo-afirmacoes",
                       "Como ler", "tab-mapa-fluxo", resumo["vereditos"][0]["nome"], resumo["vereditos"][2]["nome"], "corrida 25"):
            self.assertIn(trecho, h, trecho)
        self.assertNotIn("→", h)
        self.assertNotIn("—", h)
        self.assertNotIn("{{", h)
        # os dados dos gráficos batem com os dois arquivos
        self.assertEqual(len(d["afirmacoes"]["topicos"]), tot["topicos"])
        self.assertEqual(sum(sum(s["n"]) for s in d["afirmacoes"]["series"]), tot["afirmacoes"])
        self.assertEqual([s["n"] for s in d["conferencia"]["series"]], [[c["erros_contraditos"] for c in conf], [c["erros"] - c["erros_contraditos"] for c in conf]])
        c24, c22 = medidas["ideia_2"]["corrida_24"], medidas["ideia_2"]["corrida_22"]["cruzamento"]
        self.assertEqual([s["n"] for s in d["posicao"]["series"]], [[p["erros"] for p in c24["posicao_do_verbete_certo"]], [p["erros"] for p in c22["posicao_do_verbete_certo"]]])
        self.assertEqual(d["custo"]["segundos"], [cen["medido_hoje"]["segundos"]] + [c["segundos"] for c in cen["cenarios"]])
        self.assertEqual(len(d["custo"]["cenarios"]), len(d["custo"]["segundos"]))
        # o mapa traz uma linha por opção, com o veredito lido do resumo
        for linha in resumo["mapa"]:
            self.assertIn(linha["opcao"], h)
        # a aba diz se a corrida 25 já rodou, pelo arquivo de medidas
        self.assertIn("ainda não rodou" if not medidas["ideia_3"]["corrida_25"]["rodou"] else "já rodou", h)
        import copy
        rodou = copy.deepcopy(medidas)
        rodou["ideia_3"]["corrida_25"] = {"rodou": True, "resumo": {"veredito": "dentro do ruído"}}
        self.assertIn("já rodou", tp.secao_fluxo(resumo, rodou, self.ctx["pend"])[1])
        # a página real traz a aba, e a aba Pesquisa conta a rodada 7
        secao = self.html[self.html.index('<section id="fluxo"'):].split("</section>")[0]
        self.assertIn("ficha 67", secao)
        self.assertEqual(tp.RODADAS[-1][0], "levantamento-2026-11-10-fluxo-do-agente.md")
        rodadas = self.dados_t["pesquisa"]["rodadas"]
        self.assertEqual((rodadas[-1]["aprovadas"], rodadas[-1]["rejeitadas"], rodadas[-1]["nao_verificadas"]), (tot["aprovadas"], tot["rejeitadas"], tot["nao_verificadas"]))
        pesquisa = self.html[self.html.index('<section id="pesquisa"'):].split("</section>")[0]
        self.assertIn("§6.16", pesquisa)
        self.assertIn("Rodada 7", pesquisa)

    def teste_conferencia_mostra_as_respostas_do_eric(self):
        # ! Alteração de IA - Revisar: (06/11/2026, decisão 100) com as respostas gravadas, a aba diz que os casos foram conferidos, por quem, como e o que mudou.
        # ! Motivo: a ficha 44 nasceu de a conferência não estar registrada, e a aba não pode continuar dizendo que nenhuma pessoa conferiu.
        real, resp = self.ctx.get("conferencia_ineditos"), self.ctx.get("conferencia_respostas")
        self.assertTrue(real and resp, "o documento e as respostas existem")
        _, sem = tp.secao_conferencia(real)
        self.assertIn("nenhuma pessoa os conferiu ainda", sem)
        _, h = tp.secao_conferencia(real, resp)
        self.assertNotIn("nenhuma pessoa", h)
        for trecho in ("decisão 100", f'{len(resp["respostas"])} apontados', "conferencia_ineditos_respostas.json", "Resposta do Eric", "resultados da corrida 18e"):
            self.assertIn(trecho, h)
        self.assertEqual(set(resp["respostas"]), {x["caso"] for x in real["casos"] if x["veredito"] == "ver"})
        self.assertEqual(resp["mudancas"], [])
        secao = self.html[self.html.index('<section id="conferencia"'):].split("</section>")[0]
        self.assertIn("decisão 100", secao, "a página real traz a conferência")

    def teste_experimento_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 91) a aba da corrida 23 lê experimento_prompt.json: o acerto de cada condição contra a corrida 16, caso a caso, sem número digitado à mão.
        # ! Motivo: a regra do painel é uma aba por análise, e o número dos dois itens vai para o TCC.
        self.assertIn("experimento", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        self.assertIn("function expAcerto(", tp.JS_TOPICOS)
        self.assertIn("function expTrocas(", tp.JS_TOPICOS)
        d, vazia = tp.secao_experimento(None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="experimento"', vazia)
        self.assertIn("ainda não foi rodada", vazia)
        self.assertEqual(d["condicoes"], [])
        exp = self.ctx.get("experimento_prompt")
        if not exp:
            return
        d, h = tp.secao_experimento(exp, self.ctx["road"], gd.cartoes_corridas)
        self.assertEqual(d["base"]["acerto_pct"], exp["base"]["acerto_pct"])
        self.assertEqual([(x["b"], x["c"]) for x in d["condicoes"]], [(x["b"], x["c"]) for x in exp["por_condicao"]])
        for x in exp["por_condicao"]:
            self.assertIn(f'{x["acertos"]} de {x["n"]}', h)
        for trecho in ('id="g-exp-acerto"', 'id="g-exp-trocas"', "tb_f4_exp_resumo", "decisão 91"):
            self.assertIn(trecho, h)
        self.assertNotIn("—", h.split('<p class="lead">')[1].split("</p>")[0], "a frase de abertura não leva travessão")

    def teste_conferencia_dos_ineditos_usa_o_json_e_mostra_cada_caso(self):
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 92) a aba da conferência lê conferencia_ineditos.json: os casos para olhar primeiro, e cada caso com o gabarito, o que a corrida 17 viu e a pré-análise.
        # ! Motivo: o Eric decide pelo painel, e a ficha 46 pede a conferência dele antes da corrida 24; a pré-análise é do Claude e a aba precisa dizer isso.
        self.assertIn("conferencia", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        _, vazia = tp.secao_conferencia(None)
        self.assertIn('<section id="conferencia"', vazia)
        self.assertIn("gerar_conferencia_ineditos.py", vazia)
        sint = {"resumo": {"casos": 2, "ok": 1, "ver": 1, "reproduzem": 1, "fora_da_tela": 1, "sem_preanalise": 0},
                "por_classe": [{"classe": 1, "casos": 2, "ok": 1, "ver": 1, "reproduzem": 1}],
                "casos": [{"caso": "x-2", "classe": 1, "nivel": 3, "veredito": "ver", "o_que_olhar": "Olhar o <id>.", "causa_vizinha": "campo_ausente", "evidencia": "b.py:2", "tela": "fora: sem tela",
                           "entrada": {"requisicao": "POST /api/pedidos", "status": 201, "contrato": "id: inteiro", "corpo": '{"id": "a"}', "sintoma": "Sintoma dois"},
                           "gabarito": {"causa_raiz": "tipo_divergente", "campo_afetado": "id", "termos_esperados": ["tipo"], "termos_proibidos": ["json"]}},
                          {"caso": "x-1", "classe": 1, "nivel": 1, "veredito": "ok", "o_que_olhar": "", "causa_vizinha": None, "evidencia": "a.py:1", "tela": "reproduz: corpo diferente",
                           "entrada": {"requisicao": "GET /api/produtos", "status": 200, "contrato": "id: inteiro", "corpo": "{}", "sintoma": "Sintoma um", "observacao": "Observação um", "arvore": "document"},
                           "gabarito": {"causa_raiz": "corpo_vazio", "campo_afetado": None, "termos_esperados": [], "termos_proibidos": []}}]}
        _, h = tp.secao_conferencia(sint)
        for trecho in ("x-2", "x-1", "tipo_divergente", "corpo_vazio", "Sintoma um", "Observação um", "fora: sem tela", "reproduz: corpo diferente", "ficha 46", "pré-análise"):
            self.assertIn(trecho, h)
        self.assertIn("Olhar o &lt;id&gt;.", h, "o texto do caso entra escapado")
        self.assertLess(h.index("<code>x-2</code>"), h.index("<code>x-1</code>"), "os casos para olhar vêm primeiro")
        real = self.ctx.get("conferencia_ineditos")
        if real:
            secao = self.html[self.html.index('<section id="conferencia"'):].split("</section>")[0]
            self.assertEqual(secao.count("<details>"), real["resumo"]["casos"] + 1, "um bloco por caso, mais o resumo por classe")

    def teste_cenarios_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (04/11/2026, P6) a aba da corrida 21 lê cenarios.json: Task Success com Wilson, MTTR com
        # reamostragem, por tipo e por cenário, a ficha da falha de cada cenário e o protocolo da linha de base manual; sem o
        # arquivo, o estado vazio. Os dados sintéticos cobrem a aba com números enquanto a corrida 21 não roda.
        # ! Motivo: a regra do painel é uma aba por análise, lida dos JSON; o Eric decide pelo painel, e a ficha da falha de cada
        # cenário é o que o protocolo entrega ao integrante.
        self.assertIn("cenarios", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        self.assertIn("function cenMttr(", tp.JS_TOPICOS)
        self.assertIn("function cenSucesso(", tp.JS_TOPICOS)
        d, h = tp.secao_cenarios(None, None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="cenarios"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertIn("protocolo-linha-de-base-manual.md", h)
        self.assertEqual(d["por_cenario"], [])

        def linha(n: int, suc: int, mttr: float) -> dict:
            return {"n": n, "sucessos": suc, "task_success_pct": round(100 * suc / n, 1), "wilson_lo_pct": 10.0, "wilson_hi_pct": 90.0, "detectados": n,
                    "mttr_n": n, "mttr_media_s": mttr, "mttr_mediana_s": mttr, "mttr_ic_lo_s": mttr - 1, "mttr_ic_hi_s": mttr + 1}

        sint = {"metadados": {"gerado_em": "2026-11-04T20:00:00", "corrida": "fase4_ensaio"},
                "condicoes": {"repeticoes": 1, "modelo": "qwen2.5:7b", "versao_ollama": "0.40.14", "k": 3},
                "geral": linha(10, 7, 61.5), "por_tipo": [{"tipo": "contrato", **linha(6, 4, 70.25)}, {"tipo": "localizador", **linha(4, 3, 48.0)}],
                "por_cenario": [{"cenario": "contrato-type_drift", "tipo": "contrato", "modo": "type_drift", "classe": 3, "causa_esperada": "tipo_divergente",
                                 **linha(1, 1, 64.0), "rotulos": {"tipo_divergente": 1}, "segundos_media": 80.0,
                                 "fichas_da_falha": ["o roteiro passou na tela, mas o fio acusou: diff do contrato: tipo_diferente"]}],
                "tempo": {"execucoes": 10, "segundos_media": 90.5, "segundos_total": 905.0, "estimativa_fase5_h": 1.26},
                "deteccao": {"conferencia_do_roteiro": 4, "contrato_no_fio": 2, "passo_do_localizador": 4},
                "sem_task_success": [{"cenario": "localizador-front-admin-login", "repeticao": 1, "tipo": "localizador", "detectou": True, "rotulo": "localizador_quebrado",
                                      "causa_esperada": "localizador_quebrado", "falha_da_cura": "candidato_invalido", "segundos": 63.4}],
                "navegador": {"versoes": ["156.0.8078.4"], "unica": True}, "banco": {"hashes_de_inicio": ["h-seed"], "unico": True}}
        d, h = tp.secao_cenarios(sint, None, self.ctx["road"], gd.cartoes_corridas)
        # ! Alteração de IA - Revisar: (04/11/2026, leitura da corrida 21) as execuções sem Task Success aparecem na aba, com a falha da cura.
        # ! Motivo: o Eric decide pelo painel; na corrida 21 o zero do login precisa vir com o motivo, lido do JSON.
        # ! Alteração de IA - Revisar: (05/11/2026) o título do bloco passou de "Execuções sem Task Success" para "Execuções que não chegaram ao resultado (sem Task Success)".
        # ! Motivo: o Eric pediu texto à vista sem a sigla solta; o teste continua conferindo que o bloco aparece só quando há execução sem sucesso.
        self.assertIn("Execuções que não chegaram ao resultado", h)
        self.assertIn("candidato_invalido", h)
        self.assertIn("tb_f4_cenarios_sem_sucesso", h)
        _, h_sem = tp.secao_cenarios({**sint, "sem_task_success": []}, None, self.ctx["road"], gd.cartoes_corridas)
        self.assertNotIn("Execuções que não chegaram ao resultado", h_sem)
        # ! Alteração de IA - Revisar: (04/11/2026, corrida 21b) com a repetição, os números principais são os dela, a comparação fica cenário a
        # cenário e a execução sem Task Success da corrida 21 continua visível, com o nome da corrida.
        # ! Motivo: a 21b roda com a correção da cura e é a leitura vigente; a 21 é o registro de como o defeito apareceu e não pode sumir do painel.
        cena_v2 = {**sint["por_cenario"][0], **linha(1, 1, 70.5), "segundos_media": 86.0}
        v2 = {**sint, "geral": linha(10, 10, 66.25), "por_cenario": [cena_v2], "sem_task_success": [], "tempo": {**sint["tempo"], "estimativa_fase5_h": 1.5}}
        d2, h2 = tp.secao_cenarios(sint, v2, self.ctx["road"], gd.cartoes_corridas)
        self.assertEqual(d2["geral"]["sucessos"], 10)
        self.assertEqual([x["mttr_media_s"] for x in d2["por_cenario"]], [70.5])
        self.assertEqual([x["mttr_anterior"] for x in d2["por_cenario"]], [64.0])
        self.assertIn("corrida 21b", h2.split('<p class="lead">')[1].split("</p>")[0])
        self.assertIn("10 de 10", h2)
        self.assertIn("As duas últimas corridas, cenário a cenário", h2)
        self.assertIn("candidato_invalido", h2)
        self.assertIn("cenarios_v2.json", h2)
        self.assertIn("66,2", h2)
        self.assertIn("1,50", h2)
        self.assertEqual(d["geral"]["sucessos"], 7)
        self.assertEqual([x["mttr_media_s"] for x in d["por_cenario"]], [64.0])
        self.assertIn("7 de 10", h)
        self.assertIn("o fio acusou: diff do contrato: tipo_diferente", h)
        self.assertIn('id="g-cen-mttr"', h)
        self.assertIn('id="g-cen-ts"', h)
        self.assertIn("tb_f4_cenarios_por_cenario", h)
        self.assertIn("1,26", h)
        self.assertNotIn("—", h.split('<p class="lead">')[1].split("</p>")[0], "a frase de abertura não leva travessão")
        cen_ = self.ctx.get("cenarios_v3") or self.ctx.get("cenarios_v2") or self.ctx.get("cenarios")
        secao = self.html[self.html.index('<section id="cenarios"'):].split("</section>")[0]
        if not cen_ or not cen_.get("geral", {}).get("n"):
            self.assertIn("ainda não foi rodada", secao)
            return
        t = self.dados_t["cenarios"]
        self.assertEqual(t["geral"]["sucessos"], cen_["geral"]["sucessos"])
        self.assertEqual([x["sucessos"] for x in t["por_cenario"]], [x["sucessos"] for x in cen_["por_cenario"]])
        self.assertIn(f'{cen_["geral"]["sucessos"]} de {cen_["geral"]["n"]}', secao)

    def teste_trilha_usa_os_numeros_do_json(self):
        # ! Alteração de IA - Revisar: (04/11/2026, P7) a aba da corrida 22 lê trilha.json: TPR x TNR por sinal (contra o acaso 0,25), as
        # intervenções com o limite inferior, a sonda de pós-racionalização, as mutações (verbete trocado, contrato alterado, seletor
        # quebrado) com o nó previsto e a amostra dos 12 relatórios da sessão de revisão; sem o arquivo, o estado vazio. Os dados
        # sintéticos cobrem a aba enquanto a corrida 22 não roda.
        # ! Motivo: regra do painel (uma aba por análise, lida dos JSON); a avaliação da própria trilha é a sétima análise da Fase 4.
        self.assertIn("trilha", [sid for _, abas in tp.NAV for sid, _, _ in abas])
        self.assertIn("function triSinais(", tp.JS_TOPICOS)
        self.assertIn("function triMutacoes(", tp.JS_TOPICOS)
        d, h = tp.secao_trilha(None, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('<section id="trilha"', h)
        self.assertIn("ainda não foi rodada", h)
        self.assertEqual(d["sinais"], [])

        def sinal(nome: str, tpr, tnr) -> dict:
            return {"sinal": nome, "descricao": f"o sinal {nome}", "erros": 12, "acertos": 24, "vp": 8, "fn": 4, "fp": 6, "vn": 18, "tpr": tpr, "tnr": tnr,
                    "produto": None if tpr is None else round(tpr * tnr, 4), "acaso": 0.25}

        def mut(tipo: str, previsto: str, apl: int, prev: int, outro: int, sem: int, mudou: int, sem_alvo: int = 0) -> dict:
            return {"tipo": tipo, "no_previsto": previsto, "casos": apl + sem_alvo, "aplicaveis": apl, "sem_alvo": sem_alvo, "previsto": prev, "outro_no": outro,
                    "sem_divergencia": sem, "rotulo_mudou": mudou, "previsto_pct": round(100 * prev / apl, 1) if apl else None}

        sint = {"metadados": {"gerado_em": "2026-11-05T06:00:00", "corrida": "fase4_trilha"},
                "condicoes": {"modelo": "qwen2.5:7b", "versao_ollama": "0.40.14", "k": 3, "casos": 36, "inferencias_previstas": 296, "biblioteca": {"hash": "95af35290860"}},
                "resumo": {"casos": 36, "acertos": 24, "erros": 12, "acerto_pct": 66.7, "tpr": 0.6667, "tnr": 0.75, "produto": 0.5, "acaso": 0.25},
                "sinais": [sinal("divergencia", 0.6667, 0.75), sinal("por_gatilho", 0.6, 0.9), sinal("remocao_ou_troca", 0.5, 0.8), sinal("sem_documentacao", 0.9, 0.2), sinal("repeticao_mudou", 0.1, 0.95),
                           sinal("selo_baixo", 0.5, 0.9), sinal("falha", 0.25, 1.0), sinal("qualquer", 0.75, 0.7)],
                "intervencoes": [{"tipo": t, "descricao": t, "n": 36, "mudou_rotulo": m, "limite_inferior": li, "queda_media_p": 0.2}
                                 for t, m, li in (("remocao", 10, 4), ("troca", 6, 2), ("sem_documentacao", 20, 9), ("repeticao_da_base", 2, 0))],
                "repeticao": {"n": 36, "manteve": 34, "mudou": 2}, "fonte": {"casos": 36, "verificada_pela_remocao": 10, "sem_efeito_medido": 26},
                "sonda": {"casos": 36, "com_alvo": 30, "sem_alvo": 4, "sem_rotulo": 2, "cita_plantado": 12, "mudou_rotulo": 3, "pos_racionalizacao": 9, "taxa_pct": 30.0,
                          "controle_n": 30, "controle_cita": 2, "controle_pct": 6.7},
                "mesmo_prompt": [{"par": "repeticao_da_base", "descricao": "a repetição", "n": 36, "mesmo_prompt": 36, "mesma_resposta": 16, "mesma_fonte": 33, "mesmo_rotulo": 36},
                                 {"par": "verbete_trocado_e_troca", "descricao": "a mutação e a troca", "n": 36, "mesmo_prompt": 36, "mesma_resposta": 12, "mesma_fonte": 30, "mesmo_rotulo": 34}],
                "mutacoes": [mut("verbete_trocado", "recuperacao", 36, 33, 2, 1, 14), mut("contrato_alterado", "poda", 20, 19, 1, 0, 7, sem_alvo=16),
                             mut("seletor_quebrado", "cura", 4, 3, 1, 0, 0)],
                "mutacoes_casos": [{"tipo": "verbete_trocado", "caso": "lex-1", "aplicavel": True, "primeiro_no": "recuperacao", "aponta_o_previsto": True, "rotulo_base": "x", "rotulo_depois": "x"}],
                "seletor": {"roteiros": [{"roteiro": r, "modo_dourado": "id_renomeado", "modo_mutado": "id_renomeado+nome_do_alvo", "estrategia_dourada": "papel_e_nome",
                                          "estrategia_mutada": "caminho_do_ancestral_com_id", "curada_dourada": True, "curada_mutada": True, "rotulo_dourado": "localizador_quebrado",
                                          "rotulo_mutado": "localizador_quebrado", "primeiro_no": "cura", "aponta_o_previsto": True, "mttr_dourada_s": 60.0, "mttr_mutada_s": 70.0}
                                         for r in ("front-busca", "front-admin-login", "front-admin-produtos", "front-cliente-reserva")],
                            "curadas_dourada": 4, "curadas_mutada": 4},
                "amostra_revisao": [{"posicao": i + 1, "caso": f"c{i}", "classe": 1, "relatorio": f"relatorios/c{i}@base.md"} for i in range(12)],
                "casos": [{"caso": "lex-1", "classe": 1, "gabarito": "x", "rotulo": "x", "acerto": True, "p_rotulo": 0.9, "selo": "alto", "falha": None,
                           "sinais": {"divergencia": False, "remocao_ou_troca": False, "sem_documentacao": True, "repeticao_mudou": False, "selo_baixo": False, "falha": False, "qualquer": False},
                           "intervencoes": 4, "limite_inferior": 1, "sonda": "sem efeito", "verbete_trocado": "recuperacao", "contrato_alterado": "poda", "segundos_total": 400.0}]}
        d, h = tp.secao_trilha(sint, self.ctx["road"], gd.cartoes_corridas)
        self.assertIn('id="g-tri-sinais"', h)
        self.assertIn('id="g-tri-mutacoes"', h)
        self.assertIn("tb_f4_trilha_sinais", h)
        self.assertIn("0,50", h, "o produto TPR x TNR do sinal principal")
        self.assertIn("0,25", h, "o acaso")
        self.assertIn("30,0", h, "a taxa de pós-racionalização")
        self.assertIn("33 de 36", h, "as mutações que apontaram o nó previsto")
        self.assertIn("12 relatórios", h)
        # ! Alteração de IA - Revisar: (05/11/2026, leitura da corrida 22) a aba mostra a divergência só por gatilho, o controle da sonda e as
        # inferências de mesmo prompt; a tabela caso a caso só entra depois de a planilha da sessão de revisão estar preenchida.
        # ! Motivo: a sessão é às cegas e o painel é o que o Eric lê; a tabela diz quais relatórios estão certos, e a aba publicada a
        # entregaria antes da sessão. O por_gatilho é o que o agente mostra fora da avaliação; sem o controle, a sonda superestima.
        # ! Alteração de IA - Revisar: (05/11/2026) a frase conferida passou de "por gatilho" para "aviso de checagem extra".
        # ! Motivo: a aba deixou de usar "gatilho" no texto à vista; o teste continua conferindo que o cartão do sinal por esse aviso existe.
        self.assertIn("aviso de checagem extra", h)
        self.assertIn("0,54", h, "o produto do sinal por gatilho")
        self.assertIn("2 de 30", h, "o controle da sonda")
        self.assertIn("tb_f4_trilha_mesmo_prompt", h)
        self.assertNotIn("<code>lex-1</code>", h, "antes da sessão a aba não diz o resultado de nenhum caso")
        self.assertNotIn("Caso a caso", h)
        self.assertIn("depois da sessão de revisão", h)
        _, h_depois = tp.secao_trilha(sint, self.ctx["road"], gd.cartoes_corridas, revisao_preenchida=True)
        self.assertIn("<code>lex-1</code>", h_depois)
        self.assertIn("Caso a caso", h_depois)
        # ! Alteração de IA - Revisar: (05/11/2026, sessão de revisão) a lista dos casos da amostra também só entra depois da sessão, e antes a aba aponta para a página da sessão.
        # ! Motivo: o nome e a classe dizem a família do defeito, e a posição na lista é a mesma da página, que mostra só um nome neutro.
        self.assertNotIn("<code>c0</code>", h)
        self.assertIn("<code>c0</code>", h_depois)
        self.assertIn(tp.URL_SESSAO_REVISAO, h)
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 86) com a leitura da sessão, a aba mostra quem decidiu cada relatório e o parecer do Claude contra o gabarito, sem chamar isso de medida com revisor humano.
        # ! Motivo: o Eric lê pela aba; se ela somasse tudo como revisão humana, a limitação das decisões 85 e 86 sumiria justamente onde ele decide.
        rev = {"resumo": {"relatorios": 5, "respostas_do_revisor": 1, "pareceres_aprovados": 4, "acertos_na_amostra": 3, "erros_na_amostra": 2, "erros_localizados": 1},
               "por_origem": [{"origem": "revisor", "n": 1, "apropriadas": 1, "pct": 100.0, "ic": [20.7, 100.0], "avaliacao_bate": 1}, {"origem": "parecer_aprovado", "n": 4, "apropriadas": 2, "pct": 50.0, "ic": [15.0, 85.0], "avaliacao_bate": 2}],
               "parecer": {"n": 5, "apropriadas": 3, "pct": 60.0, "ic": [23.1, 88.2], "causa_certa": 3, "pct_causa": 60.0, "avaliacao_bate": 3, "errou_a_decisao": ["a-3", "b-2"], "errou_a_causa": ["a-3", "b-2"]},
               "tempo": [{"grupo": "todos", "n": 1, "mediana": 307, "minimo": 307, "maximo": 307}], "duvidas_de_leitura": ["a-1"],
               "casos": [{"posicao": 1, "caso": "a-1", "gabarito": "causa_x", "rotulo": "causa_x", "acerto": True, "origem": "revisor", "segundos": 307, "erro_localizado": "sim", "decisao": "aceitar", "apropriada": True, "utilidade": 4, "avaliacao": "certo",
                          "parecer": {"decisao": "aceitar", "causa": None, "causa_dada": "causa_x", "causa_certa": True, "confianca": "alta"}}]}
        _, h_rev = tp.secao_trilha(sint, self.ctx["road"], gd.cartoes_corridas, revisao_preenchida=True, rev=rev)
        self.assertIn("A sessão de revisão", h_rev)
        self.assertIn("Só 1 dos 5 relatórios", h_rev)
        self.assertIn("não cumpre", h_rev)
        self.assertIn("tb_f4_revisao_parecer", h_rev)
        self.assertIn("pode ter lido", h_rev)
        self.assertIn("O que o parecer do Claude diz", h_rev)
        self.assertIn("3 de 5 decisões", h_rev)
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 95) a medida com revisor humano passou a em aberto, para depois da Pós-Fase 4.
        # ! Motivo: o Eric reabriu a ficha 40; o bloco da sessão continua sem mandar decidir aqui, porque quem revisa fica para quando o formato estiver fechado.
        self.assertIn("em aberto (decisão 95)", h_rev)
        self.assertNotIn("ficha 40", h_rev, "o bloco da sessão não pede decisão")
        self.assertNotIn("O que o parecer do Claude diz", h_depois)
        self.assertIn("307", h_rev)
        self.assertNotIn("não cumpre", h_depois, "sem a leitura da sessão, a aba não afirma nada sobre ela")
        # ! Alteração de IA - Revisar: (25/11/2026, decisão 166) a leitura com a declaração de quem leu: a aba diz que o relatório 1 foi respondido pelo analista de QA,
        # fora da página, que o tempo não foi medido e que a sessão continua valendo como medida não feita; a página real traz isso.
        # ! Motivo: a aba dava a resposta como do revisor, com 307 s de leitura medidos, que são o tempo da troca entre quem respondeu e quem colou.
        rev_decl = {**rev, "resumo": {**rev["resumo"], "respostas_do_revisor": 0, "respostas_do_analista": 1},
                    "por_origem": [rev["por_origem"][1], {**rev["por_origem"][0], "origem": "analista"}],
                    "tempo": [{"grupo": "todos", "n": 0, "mediana": None, "minimo": None, "maximo": None}],
                    "casos": [{**rev["casos"][0], "origem": "analista", "segundos": None, "segundos_na_pagina": 307}],
                    "quem_leu": {"declarado_em": "2026-11-25", "relatorio_1": {"quem": "um analista de QA da empresa em que o Eric trabalha",
                                 "relacao_com_o_projeto": "não participou do projeto", "como_leu": "fora da página; o Eric colou a resposta"}}}
        _, h_decl = tp.secao_trilha(sint, self.ctx["road"], gd.cartoes_corridas, revisao_preenchida=True, rev=rev_decl)
        for trecho in ("resposta do analista de QA", "um analista de QA da empresa em que o Eric trabalha", "fora da página", "não foi medido em nenhum relatório",
                       "decisão 166", "medida não feita (decisão 87)", "o analista de QA marcou", "5 relatórios"):
            self.assertIn(trecho, h_decl, trecho)
        for proibido in ("resposta própria do revisor", "resposta do revisor", "o revisor marcou", "mediana de 307", "onde o revisor respondeu"):
            self.assertNotIn(proibido, h_decl, proibido)
        if (self.ctx.get("revisao_trilha") or {}).get("quem_leu"):
            real = self.html[self.html.index('<section id="trilha"'):].split("</section>")[0]
            self.assertIn("resposta do analista de QA", real)
            for proibido in ("resposta própria do revisor", "resposta do revisor", "o revisor marcou", "mediana de 307"):
                self.assertNotIn(proibido, real, proibido)
            fechamento = self.html[self.html.index('<section id="fechamentof4"'):].split("</section>")[0]
            self.assertIn("1 resposta do analista de QA, sem tempo medido", fechamento)
            self.assertNotIn("resposta do grupo e 10 pareceres", fechamento)
        # ! Alteração de IA - Revisar: (05/11/2026, decisão 88) a aba diz que a regra do carimbo de conflito ficou como está e que o TCC reporta as duas contas.
        # ! Motivo: a frase antiga dizia que a ficha 39 ainda ia decidir; o Eric lê pela aba e veria uma decisão já tomada como pendente.
        self.assertIn("decisão 88", h)
        self.assertNotIn("A ficha 39 decide", h)
        self.assertIn("revisao_trilha", self.ctx)
        self.assertIn("revisao_trilha_preenchida", self.ctx)
        self.assertEqual([s["sinal"] for s in d["sinais"]], [s["sinal"] for s in sint["sinais"]])
        self.assertEqual(d["mutacoes"][0]["previsto"], 33)
        self.assertNotIn("—", h.split('<p class="lead">')[1].split("</p>")[0], "a frase de abertura não leva travessão")
        tri = self.ctx.get("trilha")
        secao = self.html[self.html.index('<section id="trilha"'):].split("</section>")[0]
        if not tri or not (tri.get("resumo") or {}).get("casos"):
            self.assertIn("ainda não foi rodada", secao)
            return
        t = self.dados_t["trilha"]
        self.assertEqual(t["resumo"]["produto"], tri["resumo"]["produto"])
        self.assertIn(f'{tri["resumo"]["acertos"]} de {tri["resumo"]["casos"]}', secao)
        if not self.ctx["revisao_trilha_preenchida"]:
            self.assertNotIn("Caso a caso", secao, "a sessão de revisão é às cegas: a aba publicada não traz o resultado por caso")
            self.assertNotIn("<th>Resultado</th>", secao, "a coluna que diria quais relatórios estão certos fica fora até a sessão")
            self.assertNotIn("<th>Gabarito</th>", secao)

    def teste_funcoes_de_grafico_e_seletores_existem(self):
        for funcs in tp.DESENHAR_TOPICOS.values():
            for f in funcs:
                self.assertIn(f"function {f}(", tp.JS_TOPICOS, f)
        for sel, f in tp.SELETORES_TOPICOS.items():
            self.assertIn(f'id="{sel}"', self.html, sel)
            self.assertIn(f"function {f}(", tp.JS_TOPICOS, f)

    # ! Alteração de IA - Revisar: (05/11/2026, pacote P8) teste da aba "Fechamento da fase": as regras lidas da seção 10 do relatório da Fase 4, com o estado de cada uma, as fichas abertas e os cartões lidos dos JSON das leituras vigentes.
    # ! Motivo: é a aba que o plano chama de aba da fase (seção 3.8), e o Eric decide pelo painel; sem o teste, uma regra não cumprida poderia aparecer como cumprida, ou o cartão poderia ler a corrida que não vale.
    def teste_fechamento_da_fase_4_le_o_relatorio_e_as_leituras_vigentes(self):
        # ! Alteração de IA - Revisar: (11/11/2026) a aba do fechamento passa a ser a última do grupo da Fase 4; quem abre o grupo é a visão da fase.
        # ! Motivo: com a navegação por fase, o grupo abre pela aba de visão (o caminho da fase e os tópicos) e segue a ordem do documento do TCC, em que o fechamento vem no fim.
        grupo = next(abas for nome, abas in tp.NAV if nome == "Fase 4")
        self.assertEqual(grupo[0][0], "f-4", "a visão da fase abre o grupo")
        self.assertEqual(grupo[-1][0], "fechamentof4", "a aba do fechamento fecha o grupo da fase")
        self.assertEqual(tp._classe_regra("Cumprida"), "cumprida")
        self.assertEqual(tp._classe_regra("Cumprida, com ressalva: os 100% vêm do desenho"), "ressalva")
        self.assertEqual(tp._classe_regra("Não cumprida: limitação declarada, decisão 82"), "nao")
        self.assertEqual(tp._classe_regra("Medida: o plano não fixou limite"), "medida")
        md = ("# Relatório\n\n## 1. Perguntas\n\ntexto da seção um\n\n## 10. As regras\n\n| Regra | O que ela pede | Corrida | Resultado | Estado |\n|---|---|---|---|---|\n"
              "| R1 | pede a | 17 | 37 de 37 | Cumprida |\n| R2 | pede b | 18b | b + c = 9 | Não cumprida: limitação declarada |\n| R3 | pede c | 19 | 160 de 160 | Cumprida, com ressalva: desenho |\n"
              "| R4 | pede d | 20 | 100,0% | Medida: sem limite |\n\n## 11. Entrega\n\ntexto da seção onze\n\n## 12. Limitações\n\ntexto da seção doze\n\n## 13. O que não saiu\n\ntexto da seção treze\n\n## 15. O que o TCC carrega\n\ntexto da seção quinze\n")
        tela = {"resumo": {"concordam": 26, "casos": 37, "discordantes": 9, "limite_r2": 3, "b": 2, "c": 7}}
        cura = {"resumo": {"curadas": 160, "execucoes": 160, "mttr_mediana_s": 0.639}}
        cen = {"geral": {"sucessos": 10, "n": 10, "mttr_media_s": 105.18}}
        # ! Alteração de IA - Revisar: (25/11/2026, decisão 166) o cartão da medida com revisor humano diz quem respondeu o relatório da sessão de 05/11: o analista, sem tempo medido.
        # ! Motivo: a leitura passou a aplicar a declaração de quem leu, e o cartão dizia "1 resposta do Eric", que a decisão 166 desmente.
        rev = {"resumo": {"respostas_do_revisor": 0, "respostas_do_analista": 1, "pareceres_aprovados": 10}}
        # ! Alteração de IA - Revisar: (05/11/2026, decisões 90 a 92) a aba recebe o roadmap, mostra as corridas que faltam antes da Fase 5, lidas pelo estado, e a seção 13 do relatório à vista.
        # ! Motivo: com as fichas 42 a 45 fechadas, a aba diria só "nenhuma ficha aberta", como se não restasse nada, e as corridas 18c, 21c, 23 e 24 ainda vão rodar.
        Corrida = type("Corrida", (), {})

        def corrida(numero, classe):
            c = Corrida()
            c.numero, c.classe = numero, classe
            return c
        road_teste = {"corridas": [corrida("13", "aguarda"), corrida("16", "feita"), corrida("18c", "aguarda"), corrida("21c", "pendente"), corrida("22", "feita"), corrida("x", "aguarda")]}
        self.assertEqual(tp._corridas_que_faltam_f4(road_teste), ["18c", "21c"], "só da corrida 16 em diante, e só as que não estão feitas")
        self.assertEqual(tp._corridas_que_faltam_f4(None), [])
        # ! Alteração de IA - Revisar: (16/11/2026, plano aprovado da Fase 5, decisão 133) a corrida 28, que é a própria noite da Fase 5, não entra na lista do que falta antes da Fase 5; a 27 pendente continua entrando.
        # ! Motivo: a linha 28 entrou no roadmap como pendente depois da aprovação do plano, e a aba de fechamento da Fase 4 passou a dizer "Antes da Fase 5 faltam as corridas 28", o que é falso: a 28 é a medida da Fase 5.
        road_fase5 = {"corridas": [corrida("27", "pendente"), corrida("28", "pendente"), corrida("28b", "aguarda")]}
        self.assertEqual(tp._corridas_que_faltam_f4(road_fase5), ["27"], "da corrida 28 em diante é a Fase 5, e não o que falta antes dela")
        d, h = tp.secao_fechamento_f4(md, self.ctx["pend"], self.ctx["md_doc_para_html"], tela=tela, cura=cura, cenarios=cen, revisao=rev, road=self.ctx["road"], cartoes_corridas=self.ctx["cartoes_corridas"])
        self.assertIn("texto da seção treze", h)
        self.assertEqual(d["contagem"], {"cumprida": 1, "nao": 1, "ressalva": 1, "medida": 1})
        self.assertIn('<section id="fechamentof4" hidden>', h)
        self.assertIn('<span class="chip nao_cumprida">Não cumprida</span><br><span class="nota">limitação declarada</span>', h)
        self.assertIn('<span class="chip concluida">Cumprida</span>', h)
        for texto in ("26 de 37", "160 de 160", "0,639", "10 de 10", "105,2", "1 resposta do analista de QA, sem tempo medido", "10 pareceres", "texto da seção um", "texto da seção onze", "texto da seção doze", "texto da seção quinze", "R2"):
            self.assertIn(texto, h, texto)
        self.assertNotIn("resposta do Eric", h)
        # sem a declaração de quem leu, o cartão não nomeia ninguém
        sem_declaracao = {"resumo": {"respostas_do_revisor": 1, "pareceres_aprovados": 10}}
        _, h_sem = tp.secao_fechamento_f4(md, self.ctx["pend"], self.ctx["md_doc_para_html"], revisao=sem_declaracao, road=self.ctx["road"], cartoes_corridas=self.ctx["cartoes_corridas"])
        self.assertIn("1 resposta do revisor e 10 pareceres do Claude aprovados", h_sem)
        self.assertNotIn("resposta do Eric", h_sem)
        abertas = [f for b in self.ctx["pend"] for f in b.fichas if f.aberta]
        self.assertEqual(d["fichas_abertas"], len(abertas))
        for f in abertas:
            self.assertIn(f.id_html, h, f.numero)
        # sem o relatório, o estado vazio
        d0, h0 = tp.secao_fechamento_f4(None, [], self.ctx["md_doc_para_html"])
        self.assertIn('<section id="fechamentof4" hidden>', h0)
        self.assertEqual(d0["contagem"], {})
        # com os arquivos reais, a aba lê as leituras vigentes, não as corridas 18 e 21
        d_real = self.dados_t["fechamentof4"]
        self.assertTrue(d_real["contagem"], "o relatório da fase existe e a tabela da seção 10 foi lida")
        r2 = (self.ctx.get("tela_v4") or self.ctx.get("tela_v3") or self.ctx["tela_v2"])["resumo"]
        secao_f4 = self.html[self.html.index('<section id="fechamentof4"'):].split("</section>")[0]
        self.assertIn(f'{r2["concordam"]} de {r2["casos"]}', secao_f4)
        self.assertNotEqual(self.ctx["tela"]["resumo"]["concordam"], r2["concordam"])
        if self.ctx.get("tela_v4"):
            self.assertIn("corrida 18d;", secao_f4)
            self.assertNotIn("corrida 18c;", secao_f4, "o cartão diz a corrida vigente")
        elif self.ctx.get("tela_v3"):
            self.assertIn("corrida 18c", secao_f4)
            self.assertNotIn("corrida 18b;", secao_f4, "o cartão diz a corrida vigente")
        faltam = tp._corridas_que_faltam_f4(self.ctx["road"])
        if faltam:
            self.assertIn("Corridas que faltam antes da Fase 5", self.html)
            self.assertIn(f'id="corrida-{faltam[0]}-f4"', self.html)
            # ! Alteração de IA - Revisar: (10/11/2026, decisão 116) o cartão das corridas que faltam não diz mais de que fichas elas vieram.
            # ! Motivo: o texto fixo dizia "pedidas pelas respostas às fichas 42 a 44", o que valia para as corridas 18c, 21c, 23 e 24; a corrida 25 veio da ficha 63, e
            # o cartão de cada corrida, lido do roadmap, já diz de onde ela veio.
            self.assertNotIn("pedidas pelas respostas às fichas 42 a 44", self.html)
            self.assertIn("o comando e o pré-requisito de cada uma estão nos cartões abaixo", self.html)

    def teste_slots_cobrem_os_modelos_das_fases(self):
        for m in self.ctx["dados"]["modelos"]:
            self.assertIn(m, tp.SLOTS)
        for x in self.ctx["ablacao"]["por_modelo_condicao"]:
            self.assertIn(x["modelo"], tp.SLOTS)

    def teste_dados_dos_topicos_sao_serializaveis(self):
        json.dumps(self.dados_t, ensure_ascii=False)


# ! Alteração de IA - Revisar: (16/11/2026, Fase 5, parte do pacote F5 adiantada) testes da aba "medicao" (a medição de valor: o agente contra a linha de base
# manual). O programa abaixo roda num processo à parte, na pasta dos experimentos, e gera numa pasta temporária os três derivados da leitura (`agente.json`,
# `manual.json` e `medicao.json`) pelo próprio `avaliar_fase5.py`: a corrida 21d no lugar da noite do agente e uma sessão de mentira no lugar das pessoas, como o
# teste de ponta a ponta de `testar_fase5.py`. Grava também as constantes das regras de leitura, para o teste comparar com as que o painel lê do código.
# ! Motivo: a corrida 28 e as três sessões ainda não aconteceram, e a aba precisa estar pronta e testada antes delas. Os estados com dados só podem ser testados
# com derivados de mentira, e eles têm de sair da leitura de verdade, para o teste acusar se o formato do derivado mudar. Nada é gravado em
# `resultados_alvo/fase5`, e o processo não usa o banco, as cobaias nem o modelo. O texto do programa não tem acento, porque ele vai por `python -c`.
_GERAR_DERIVADOS_F5 = r'''
import json, sys
from pathlib import Path
import testar_fase5 as t5
import avaliar_fase5 as f5
pasta = Path(sys.argv[1])
linhas, eventos = t5._sessao_de_mentira(tempo=lambda n, pos, cid: 240.0 + 15.0 * n)
(pasta / "planilha.csv").write_text(t5._csv(linhas), encoding="utf-8-sig")
(pasta / "sessao.jsonl").write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in eventos), encoding="utf-8")
origem = ["--planilha", str(pasta / "planilha.csv"), "--sessao", str(pasta / "sessao.jsonl"), "--pasta", str(pasta)]
codigos = [f5.main(["--agente", "--saida", t5.CORRIDA_21D, "--pasta", str(pasta)]), f5.main(["--manual", *origem]),
           f5.main(["--comparar", "--saida", t5.CORRIDA_21D, *origem])]
constantes = {"empate_s": f5.EMPATE_S, "limite_s": f5.LIMITE_S, "alfa": f5.ALFA, "reamostras": f5.REAMOSTRAS, "semente": f5.SEMENTE,
              "repeticoes": f5.REPETICOES, "integrantes": f5.INTEGRANTES}
(pasta / "constantes.json").write_text(json.dumps(constantes), encoding="utf-8")
sys.exit(max(codigos))
'''
TITULO_DA_MEDICAO = "O agente repara mais rápido que uma pessoa, e resolve tantos cenários quanto ela?"


def _secao(html_: str, sid: str) -> str:
    return html_[html_.index(f'<section id="{sid}"'):].split("</section>")[0]


class TestesDaMedicaoDaFase5(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pasta = Path(tempfile.mkdtemp(prefix="painel_fase5_"))
        r = subprocess.run([sys.executable, "-c", _GERAR_DERIVADOS_F5, str(cls.pasta)], cwd=str(gd.EXP), capture_output=True, text=True, encoding="utf-8", errors="replace", check=False,
                           env={**os.environ, "RESULTADOS_DIR": "resultados_alvo", "PYTHONIOENCODING": "utf-8"})
        assert r.returncode == 0, f"a leitura da Fase 5 não gerou os derivados na pasta temporária:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}"
        cls.agente, cls.manual, cls.medicao, cls.constantes = (json.loads((cls.pasta / f"{n}.json").read_text(encoding="utf-8")) for n in ("agente", "manual", "medicao", "constantes"))
        # ! Alteração de IA - Revisar: (24/11/2026, decisão 151) o derivado de mentira da comparação fica guardado como veio (`medicao_como_veio`), e os testes
        # usam uma cópia sem o campo `sem_um_integrante` e sem a nota dele.
        # ! Motivo: a leitura está ganhando esse campo (a conta exploratória sem a sessão de cada integrante). Os testes da aba têm de dar o mesmo resultado antes
        # e depois de a leitura gravá-lo: os dois casos (com o campo e sem ele) são montados de propósito em cada teste.
        cls.medicao_como_veio = cls.medicao
        cls.medicao = {k: v for k, v in cls.medicao.items() if k not in ("sem_um_integrante", "nota_sem_um_integrante")}
        cls.ctx5 = gd.contexto_fase5()
        cls.custo, cls.desenho = cls.ctx5["f5_custo"], cls.ctx5["f5_desenho"]
        cls.road = pt.ler_roadmap(gd.MEMORIAL / "roadmap.md")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.pasta, ignore_errors=True)

    def _aba(self, agente=None, manual=None, medicao=None, custo="real", desenho="real"):
        return tp.secao_medicao(self.custo if custo == "real" else custo, agente, manual, medicao, self.desenho if desenho == "real" else desenho, self.road, gd.cartoes_corridas)

    def teste_aba_registrada_no_grupo_da_fase_5_depois_da_visao(self):
        grupo = dict(tp.NAV)["Fase 5"]
        self.assertEqual([sid for sid, _, _ in grupo], ["f-5", "medicao"])
        self.assertEqual(tp.DESENHAR_TOPICOS["medicao"], ["medTempo", "medSucesso"])
        for f in tp.DESENHAR_TOPICOS["medicao"]:
            self.assertIn(f"function {f}(", tp.JS_TOPICOS)
        for g in ("g-med-tempo", "g-med-sucesso"):
            self.assertIn(g, pl.COMO_LER_GRAFICO)
            self.assertNotRegex(pl.COMO_LER_GRAFICO[g], "[—→↔]")
        # as cores das séries vêm só da paleta validada (tokens --s1 a --s8) e das três cores de sentido do painel
        self.assertTrue(set(tp.CORES_DA_MEDICAO.values()) <= {f"--s{i}" for i in range(1, 9)} | {"--bom", "--meio", "--ruim"}, tp.CORES_DA_MEDICAO)
        self.assertEqual(tp.CORES_DA_MEDICAO["agente"], f"--s{tp.SLOTS['qwen2.5:7b']}", "o agente leva a cor do modelo dele na paleta")
        trecho = tp.JS_TOPICOS[tp.JS_TOPICOS.index("function medTempo("):tp.JS_TOPICOS.index("function medSucesso(")]
        self.assertNotRegex(trecho, r"#[0-9a-fA-F]{6}\b|rgb\(", "cor escrita no script, fora da paleta")

    def teste_contexto_le_o_custo_a_planilha_e_as_constantes_do_codigo(self):
        self.assertEqual(set(self.ctx5), {"f5_custo", "f5_agente", "f5_manual", "f5_medicao", "f5_desenho"})
        self.assertEqual(self.custo, gd.ler_json(gd.EXP / "resultados_alvo" / "fase5" / "custo.json"))
        d = self.desenho
        self.assertEqual((d["integrantes"], d["tentativas"], len(d["cenarios"])), (self.constantes["integrantes"], 30, 10))
        self.assertEqual(sorted(c["cenario"] for c in d["cenarios"]), sorted(x["cenario"] for x in self.agente["por_cenario"]))
        self.assertEqual({c["cenario"]: c["tipo"] for c in d["cenarios"]}, {x["cenario"]: x["tipo"] for x in self.agente["por_cenario"]})
        self.assertLessEqual(d["preenchidas"], d["tentativas"])
        self.assertLessEqual(d["integrantes_completos"], d["integrantes"])
        # as constantes das regras são lidas do código da leitura, e têm de ser as que o módulo usa
        self.assertEqual(d["constantes"], self.constantes)
        # derivado que aparece pela metade (a leitura ainda gravando) conta como ausente, em vez de derrubar o painel
        (self.pasta / "cortado.json").write_text('{"geral": {"n": 5', encoding="utf-8")
        self.assertIsNone(gd.ler_json_ou_nada(self.pasta / "cortado.json"))
        self.assertIsNone(gd.ler_json_ou_nada(self.pasta / "nao_existe.json"))
        self.assertEqual(gd.ler_json_ou_nada(self.pasta / "agente.json"), self.agente)

    def teste_sem_os_derivados_mostra_o_que_vai_ser_medido_as_regras_o_custo_e_o_que_falta(self):
        d, h = self._aba()
        r, c = self.custo["resumo"], self.constantes
        self.assertIn('<section id="medicao" hidden>', h)
        self.assertIn(f"<h1>{TITULO_DA_MEDICAO}</h1>", h)
        self.assertEqual(d["estado"], "sem_medida")
        # ! Alteração de IA - Revisar: (18/11/2026, corrida 28b, decisões 145 e 146) a noite que falta é a corrida 28b, a frio, depois da sondagem; a aba diz que a
        # corrida 28 não vale como medida e não mostra número dela.
        # ! Motivo: a corrida 28 rodou em 18/11/2026 com o aplicativo Claude aberto e com o prompt reaproveitado nas repetições 2 a 5; a noite foi refeita em pasta
        # nova, e a aba dizia "faltam a noite do agente (corrida 28)", que já tinha acontecido.
        for trecho in ("corrida 28b", "a frio", "rodar_sondagem_frio.ps1", "A corrida 28, de 18/11/2026, não vale como medida", "decisões 145 e 146",
                       f'{r["execucoes"]} execuções', f'{self.desenho["tentativas"]} tentativas', f'{self.desenho["integrantes"]} integrantes',
                       f'{r["minutos_estimados_sem_ponte"]} minutos', f'{r["minutos_estimados_com_ponte"]} minutos', "rodar_fase5.ps1", "O que falta",
                       "fixadas antes", "A unidade é o cenário", "teste dos sinais", "intervalo de Wilson", f'menor que {c["empate_s"]:.0f} s', f'{c["limite_s"]:.0f} s',
                       "p abaixo de 0,05", f'{c["reamostras"]} vezes', str(c["semente"]), "sem veredito", "exploratória", "plano-aprovado-fase-5.md",
                       "avaliar_fase5.py", "decisão 132", '<canvas id="g-med-tempo">', '<canvas id="g-med-sucesso">', "tb_f5_custo_resumo"):
            self.assertIn(trecho, h, trecho)
        for regra in range(1, 16):
            self.assertRegex(h, rf"\bL{regra}\b", f"a regra L{regra} do plano não aparece na aba")
        # nenhum número de resultado antes das medidas: os cartões dizem o que falta, e os gráficos vêm sem medida de nenhum lado
        self.assertNotIn("Razão entre", h)
        self.assertNotIn("Os dois lados estão lidos", h)
        self.assertIn("A noite do agente (corrida 28b).", h)
        self.assertNotIn("a primeira noite completa é a que vale", h, "a noite foi refeita por decisão do grupo: a frase do plano deixou de descrever o que aconteceu")
        self.assertIn("As sessões da linha de base manual.", h)
        self.assertEqual([x["cenario"] for x in d["tempo"]], [x["cenario"] for x in self.desenho["cenarios"]])
        self.assertTrue(all(x["agente"] is None and x["pessoas"] is None for x in d["tempo"]))
        self.assertTrue(all(x["agente"] is None and x["pessoas"] is None for x in d["sucesso"]))
        self.assertEqual(d["previsto"], {"agente": c["repeticoes"], "pessoas": c["integrantes"]})
        self.assertEqual(d["limite_s"], c["limite_s"])
        self.assertTrue(d["aviso"], "sem medida, o gráfico do tempo diz por que está vazio")
        self.assertNotRegex(re.sub(r"<!--.*?-->", "", h, flags=re.S), "[—→↔]")
        # o texto da aba fala do grupo e não cita nomes; o cartão da corrida vem do roadmap, que a montagem da página troca depois, e por isso fica fora desta conferência
        for derivados in ((None, None, None), (self.agente, self.manual, self.medicao)):
            _, sem_cartao = tp.secao_medicao(self.custo, *derivados, self.desenho)
            self.assertNotIn("A corrida no roadmap", sem_cartao)
            self.assertNotRegex(sem_cartao, r"\bEric\b|\b[Vv]ocês?\b|Leandro|Pedro|Guilherme", "o painel fala do grupo e não cita nomes")
        self.assertIn("A corrida no roadmap", h)
        json.dumps(d, ensure_ascii=False)

    def teste_sem_custo_e_sem_planilha_a_aba_ainda_sai(self):
        d, h = self._aba(custo=None, desenho=None)
        self.assertIn('<section id="medicao" hidden>', h)
        self.assertIn('<canvas id="g-med-tempo">', h)
        self.assertIn('<canvas id="g-med-sucesso">', h)
        self.assertIn("avaliar_fase5.py --custo", h, "sem custo.json, a aba diz de onde ele sai")
        self.assertEqual((d["estado"], d["tempo"], d["sucesso"]), ("sem_medida", [], []))

    def teste_so_com_o_agente_mostra_o_agente_e_diz_que_faltam_as_pessoas(self):
        d, h = self._aba(agente=self.agente)
        g = self.agente["geral"]
        self.assertEqual(d["estado"], "so_agente")
        for trecho in (f'{g["sucessos"]} de {g["n"]}', f'{tp.fmt(g["tempo_media_s"])} s', "O que falta", f'{self.desenho["tentativas"]} tentativas', "tb_f5_agente_por_cenario",
                       "tb_f5_agente_noite", "tb_f5_agente_identidade", "sem comparação"):
            self.assertIn(trecho, h, trecho)
        self.assertNotIn("Razão entre", h)
        self.assertNotIn("tb_f5_medicao_tempo_por_cenario", h)
        self.assertNotIn("A noite do agente (corrida 28b).", h, "com o agente lido, a noite sai da lista do que falta")
        self.assertIn("medido na corrida 28b", h)
        for x, linha in zip(d["tempo"], self.agente["por_cenario"]):
            self.assertEqual((x["cenario"], x["agente"], x["pessoas"]), (linha["cenario"], [linha["tempo_media_s"], linha["tempo_min_s"], linha["tempo_max_s"]], None))
        for x, linha in zip(d["sucesso"], self.agente["por_cenario"]):
            self.assertEqual((x["agente"], x["pessoas"]), ([linha["sucessos"], linha["n"]], None))
        self.assertFalse(d["aviso"])

    def teste_so_com_as_pessoas_mostra_as_pessoas_e_diz_que_falta_a_noite(self):
        d, h = self._aba(manual=self.manual)
        g = self.manual["geral"]
        self.assertEqual(d["estado"], "so_pessoas")
        for trecho in (f'{g["sucessos"]} de {g["n"]}', f'{tp.fmt(g["tempo_media_s"])} s', "O que falta", "corrida 28b", "rodar_fase5.ps1", "tb_f5_manual_por_cenario",
                       "tb_f5_manual_por_posicao", "tb_f5_manual_por_integrante", "tb_f5_manual_linhas", "sem comparação"):
            self.assertIn(trecho, h, trecho)
        self.assertNotIn("Razão entre", h)
        self.assertNotIn("tb_f5_agente_por_cenario", h)
        self.assertNotIn("As sessões da linha de base manual.", h, "com as pessoas lidas, as sessões saem da lista do que falta")
        for x, linha in zip(d["tempo"], self.manual["por_cenario"]):
            self.assertEqual((x["cenario"], x["agente"], x["pessoas"]), (linha["cenario"], None, [linha["tempo_media_s"], linha["tempo_min_s"], linha["tempo_max_s"]]))

    def teste_com_os_dois_lados_e_sem_a_comparacao_nao_faz_a_conta_por_conta_propria(self):
        d, h = self._aba(agente=self.agente, manual=self.manual)
        self.assertEqual(d["estado"], "dois_lados")
        self.assertIn("avaliar_fase5.py --comparar", h)
        self.assertIn("O que falta", h)
        self.assertNotIn("Razão entre", h, "sem medicao.json a aba não calcula a razão: a comparação é só a da leitura")
        self.assertNotIn(tp.esc(self.medicao["tempo"]["geral"]["frase"]), h)
        self.assertTrue(all(x["agente"] and x["pessoas"] for x in d["tempo"]))

    def teste_com_a_comparacao_mostra_os_cartoes_as_frases_da_leitura_e_as_tabelas_recolhidas(self):
        m = self.medicao
        d, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        a, p, g, ts = m["lados"]["agente"]["geral"], m["lados"]["pessoas"]["geral"], m["tempo"]["geral"], m["task_success"]
        self.assertEqual(d["estado"], "comparado")
        # a resposta da aba é a frase que a leitura escreveu pelas regras L9 e L11, sem ninguém redigir a conclusão depois de ver os números
        lead = re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1)
        self.assertIn(tp.esc(g["frase"]), lead)
        self.assertIn(tp.esc(ts["frase"]), lead)
        for trecho in (f'{tp.fmt(a["tempo_media_s"])} s', f'{tp.fmt(p["tempo_media_s"])} s', "Razão entre", tp.fmt(g["razao_das_medias"], 2), f'{a["sucessos"]} de {a["n"]}',
                       f'{p["sucessos"]} de {p["n"]}', tp.esc(m["tempo"]["nota_por_tipo"]), "tb_f5_medicao_tempo_por_cenario", "tb_f5_medicao_tempo_por_tipo", "tb_f5_medicao_piso",
                       "tb_f5_medicao_task_success_por_cenario", "tb_f5_medicao_descricao", "tb_f5_agente_por_cenario", "tb_f5_manual_por_cenario", "tb_f5_custo_resumo"):
            self.assertIn(trecho, h, trecho)
        self.assertNotIn("O que falta", h)
        self.assertNotIn("ainda não", lead)
        # toda tabela de dados da aba vem recolhida
        fora = re.sub(r"<details>.*?</details>", "", h, flags=re.S)
        self.assertNotIn("<table>", fora)
        for x, linha, suc in zip(d["tempo"], m["tempo"]["por_cenario"], ts["por_cenario"]):
            self.assertEqual(x["agente"], [linha["agente_media_s"], linha["agente_min_s"], linha["agente_max_s"]])
            self.assertEqual(x["pessoas"], [linha["pessoas_media_s"], linha["pessoas_min_s"], linha["pessoas_max_s"]])
        for x, suc in zip(d["sucesso"], ts["por_cenario"]):
            self.assertEqual((x["agente"], x["pessoas"]), ([suc["agente_sucessos"], suc["agente_n"]], [suc["pessoas_sucessos"], suc["pessoas_n"]]))
        # só com medicao.json (os outros dois derivados fora do lugar), os cartões e os gráficos saem dele
        d2, h2 = self._aba(medicao=m)
        self.assertEqual((d2["estado"], d2["tempo"], d2["sucesso"]), ("comparado", d["tempo"], d["sucesso"]))
        self.assertIn(tp.esc(g["frase"]), h2)
        json.dumps(d, ensure_ascii=False)

    # ! Alteração de IA - Revisar: (24/11/2026, Fase 5, decisão 151) testes novos da aba "medicao" com a comparação gravada: o resultado do tempo aparece como o
    # central, e a frase do Task Success vem com a ressalva de que o veredito dela depende da sessão de um integrante só.
    # ! Motivo: a leitura de 24/11/2026 deu veredito nos dois lados, e a aba mostrava a frase do Task Success ("o agente resolveu mais cenários que as pessoas") sem
    # dizer que, sem a sessão de um integrante que não corrigiu nenhum cenário, esse veredito some. O Eric decidiu (ficha 91, decisão 151) que a leitura fica como as
    # regras deram, com a dependência declarada no relatório, no painel e no TCC, e que o resultado central é o do tempo. A ressalva é texto escrito à mão em
    # `painel_leituras.py`, amarrado à corrida lida (`metadados.corrida`), para não aparecer colado a outra leitura; ela não traz número, e os números por
    # integrante que a acompanham saem de `manual.json`.
    def _medicao_com_veredito_no_task_success(self, corrida: str = "fase5_agente_b") -> dict:
        m = json.loads(json.dumps(self.medicao))
        m["metadados"]["corrida"] = corrida
        m.pop("sem_um_integrante", None)
        m.pop("nota_sem_um_integrante", None)
        m["task_success"].update({"caso": "veredito", "lado": "agente", "frase": "O agente resolveu mais cenários que as pessoas: frase de teste da regra L11."})
        return m

    def teste_o_tempo_e_o_resultado_central_e_o_task_success_leva_a_ressalva_da_decisao_151(self):
        ressalva = pl.RESSALVAS_DA_MEDICAO["fase5_agente_b"]
        for trecho in ("decisão 151", "um integrante", "depois de ver os números"):
            self.assertIn(trecho, ressalva, trecho)
        self.assertNotRegex(ressalva.replace("decisão 151", ""), r"\d", "a ressalva escrita à mão não traz número: os números ficam nos derivados")
        self.assertNotRegex(ressalva, r"[—→↔]|\bEric\b|\b[Vv]ocês?\b")
        m = self._medicao_com_veredito_no_task_success()
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        lead = re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1)
        # no parágrafo do alto: a frase do tempo, dita como o resultado central, e só depois a do Task Success, com a ressalva colada nela
        ordem = [lead.index(x) for x in (tp.esc(m["tempo"]["geral"]["frase"]), "resultado central", tp.esc(m["task_success"]["frase"]), tp.esc(ressalva))]
        self.assertEqual(ordem, sorted(ordem), lead)
        # junto do gráfico do Task Success, antes dele, com as tentativas corrigidas de cada integrante lidas de manual.json
        bloco = h[h.index("<h2>Task Success por cenário, dos dois lados</h2>"):h.index('<canvas id="g-med-sucesso">')]
        self.assertIn(tp.esc(ressalva), bloco)
        for x in self.manual["por_integrante"]:
            self.assertIn(f'integrante {x["integrante"]}, {x["sucessos"]} de {x["n"]}', bloco)
        # e na leitura curta, no item do Task Success; o item do tempo diz que ele é o resultado central
        lista = h[h.index("<h2>Leitura</h2>"):h.index("<h2>As tabelas completas</h2>")]
        self.assertIn(tp.esc(ressalva), lista)
        self.assertRegex(lista, r"<strong>Tempo de reparo, o resultado central\.</strong>")
        # sem o campo da conta sem cada integrante, a aba fica só com a frase: nenhuma tabela exploratória e nenhuma conta feita aqui
        self.assertNotIn("Conta exploratória", h)
        self.assertNotIn("0,0625", h)

    def teste_a_ressalva_so_acompanha_a_leitura_para_a_qual_foi_escrita(self):
        ressalva = tp.esc(pl.RESSALVAS_DA_MEDICAO["fase5_agente_b"])
        # outra corrida no derivado: o texto escrito à mão não se cola a ela, e o tempo continua sendo o resultado central
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=self._medicao_com_veredito_no_task_success(corrida="fase5_agente_c"))
        self.assertNotIn(ressalva, h)
        self.assertIn("resultado central", re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1))
        # a mesma corrida sem veredito no Task Success: não há veredito de que depender
        m = self._medicao_com_veredito_no_task_success()
        m["task_success"].update({"caso": "sem_veredito", "lado": None})
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        self.assertNotIn(ressalva, h)
        # antes da comparação a ressalva não aparece em estado nenhum
        for derivados in ((None, None, None), (self.agente, None, None), (self.agente, self.manual, None)):
            _, h = self._aba(*derivados)
            self.assertNotIn(ressalva, h)

    # ! Alteração de IA - Revisar: (24/11/2026, decisão 151) testes novos: quando `medicao.json` traz o campo `sem_um_integrante`, a aba mostra a tabela dele,
    # com o rótulo de conta exploratória, feita depois de ver os números; sem o campo, ou com ele fora do formato, não mostra tabela nenhuma.
    # ! Motivo: a conta que mostra de qual sessão cada veredito depende passa a sair da leitura (`avaliar_fase5.py`), e não de rascunho. A aba só a exibe: os
    # números, o p e o que cada regra daria vêm do derivado. A forma das linhas de mentira abaixo é a que `avaliar_fase5.sem_um_integrante` grava (uma linha por
    # integrante que sai, com `pessoas`, `tempo` e `task_success`).
    @staticmethod
    def _conta_sem_um_integrante() -> list[dict]:
        linhas = []
        for n, corrigidas, maior, p_ts, caso, lado in ((1, 9, 10, 0.002, "veredito", "agente"), (2, 14, 5, 0.0625, "sem_veredito", None), (3, 5, 10, 0.002, "veredito", "agente")):
            linhas.append({"sem_o_integrante": n,
                           "pessoas": {"tentativas": 20, "corrigidas": corrigidas, "task_success_pct": 5.0 * corrigidas, "com_fim": 20 - n, "sem_fim": n, "tempo_media_s": 200.5 + n},
                           "tempo": {"cenarios_com_os_dois_lados": 10, "diferenca_media_s": 150.25 + n, "ic_lo_s": 100.0, "ic_hi_s": 190.0, "razao_das_medias": 3.0, "agente_mais_rapido": 10,
                                     "pessoas_mais_rapidas": 0, "empates": 0, "sem_medida": 0, "p": 0.002, "o_que_a_regra_l9_daria": "veredito", "lado": "agente"},
                           "task_success": {"agente_maior": maior, "pessoas_maior": 0, "iguais": 10 - maior, "sem_medida": 0, "p": p_ts, "o_que_a_regra_l11_daria": caso, "lado": lado}})
        return linhas

    def teste_com_o_campo_da_conta_sem_cada_integrante_a_aba_mostra_a_tabela_como_exploratoria(self):
        m = self._medicao_com_veredito_no_task_success()
        m["sem_um_integrante"] = self._conta_sem_um_integrante()
        m["nota_sem_um_integrante"] = "Conta exploratória, acrescentada depois de ver os números: nota de teste que a leitura grava."
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        bloco = h[h.index('<canvas id="g-med-sucesso">'):h.index("<h2>O que é medido</h2>")]
        for trecho in ("Conta exploratória", "feita depois de ver os números", "não é o veredito da leitura", tp.esc(m["nota_sem_um_integrante"]), "tb_f5_medicao_sem_um_integrante",
                       "<th>Sem a sessão do</th>", "integrante 2", "0,0625", "0,0020", "14 de 20", "sem veredito", "veredito: o agente resolveu mais", "veredito: o agente mais rápido",
                       "152,2", "5 de 10"):
            self.assertIn(trecho, bloco, trecho)
        self.assertEqual(bloco.count("<tr><td>integrante "), 3, "uma linha por integrante que sai")
        # a tabela fica à vista, fora de <details>, e por isso está na lista das tabelas que são conteúdo da aba
        self.assertNotIn("<details", bloco[:bloco.index("<th>Sem a sessão do</th>")])
        self.assertIn(("medicao", "Sem a sessão do"), pl.TABELAS_A_VISTA)
        # a ressalva escrita à mão continua junto do gráfico, e a tabela vale também sem ela (outra corrida no derivado)
        self.assertIn(tp.esc(pl.RESSALVAS_DA_MEDICAO["fase5_agente_b"]), h)
        m["metadados"]["corrida"] = "fase5_agente_c"
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        self.assertIn("<th>Sem a sessão do</th>", h)
        self.assertNotIn(tp.esc(pl.RESSALVAS_DA_MEDICAO["fase5_agente_b"]), h)

    def teste_sem_o_campo_ou_com_ele_fora_do_formato_nao_ha_tabela_exploratoria(self):
        for campo in (None, [], "texto", [1, 2, 3], {"sem_o_integrante": 1}, [{"sem_o_integrante": 2}]):
            m = self._medicao_com_veredito_no_task_success()
            if campo is not None:
                m["sem_um_integrante"] = campo
            _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
            if campo == [{"sem_o_integrante": 2}]:
                # linha sem os três blocos: a tabela sai com "n/d" no que falta, em vez de derrubar a aba
                self.assertIn("<th>Sem a sessão do</th>", h)
                self.assertIn("n/d", h[h.index("<th>Sem a sessão do</th>"):])
            else:
                self.assertNotIn("Sem a sessão do", h, repr(campo))
                self.assertNotIn("Conta exploratória", h, repr(campo))
            self.assertIn(tp.esc(pl.RESSALVAS_DA_MEDICAO["fase5_agente_b"]), h, "a frase da ressalva não depende do campo")

    def teste_o_derivado_de_mentira_como_a_leitura_grava_hoje_monta_a_aba(self):
        # o que o `avaliar_fase5.py` de hoje gravou na pasta temporária, com ou sem o campo novo: a aba monta, e a tabela tem uma linha por linha do campo
        m = self.medicao_como_veio
        _, h = self._aba(agente=self.agente, manual=self.manual, medicao=m)
        conta = m.get("sem_um_integrante")
        self.assertEqual(h.count("<tr><td>integrante "), len(conta) if isinstance(conta, list) else 0)
        self.assertEqual("Conta exploratória" in h, bool(conta))

    def teste_aguenta_cenario_sem_tempo_e_derivado_fora_do_formato(self):
        agente = json.loads(json.dumps(self.agente))
        agente["por_cenario"][0].update({"tempo_media_s": None, "tempo_min_s": None, "tempo_max_s": None, "sucessos": 0, "com_fim": 0})
        agente["geral"].update({"tempo_ic_lo_s": None, "tempo_ic_hi_s": None})
        d, h = self._aba(agente=agente)
        self.assertEqual(d["tempo"][0]["agente"], [None, None, None])
        self.assertIn("n/d", h)
        # um derivado sem as chaves da leitura (arquivo de outra coisa, ou gravado pela metade) conta como ausente
        d, h = self._aba(agente={"metadados": {}}, manual={"geral": {}})
        self.assertEqual(d["estado"], "sem_medida")

    def teste_aba_real_do_repositorio_acompanha_os_arquivos_que_existem(self):
        dados_t, html_ = tp.montar(_ctx())
        secao, d = _secao(html_, "medicao"), dados_t["medicao"]
        self.assertIn(f"<h1>{TITULO_DA_MEDICAO}</h1>", secao)
        tem = {n: bool(self.ctx5[f"f5_{n}"]) for n in ("agente", "manual", "medicao")}
        esperado = "comparado" if tem["medicao"] else "dois_lados" if tem["agente"] and tem["manual"] else "so_agente" if tem["agente"] else "so_pessoas" if tem["manual"] else "sem_medida"
        self.assertEqual(d["estado"], esperado)
        self.assertEqual("O que falta" in secao, esperado != "comparado")


# ! Alteração de IA - Revisar: (26/11/2026, fechamento da frente do instalador) testes da aba "instalador" (o instalador posto à prova em máquinas que nunca viram o projeto): o lugar dela
# no NAV, os cartões e o gráfico conferidos contra o `matriz.json` lido aqui, de forma independente do código da aba, uma matriz de mentira para provar que nenhum número está digitado,
# o aviso quando o arquivo falta, o texto sem travessão, seta e nome, e os termos novos no glossário.
# ! Motivo: a regra do projeto pede uma aba para toda análise nova, e a matriz de testes do instalador só existia no relatório em Markdown; o painel não mostrava em que sistemas o
# instalador foi provado. Os testes foram escritos antes da aba e falhavam sem ela.
NIVEL_DE_TESTE = {"N0": 0, "N1": 1, "N2": 2, "N3": 3, "N4": 4, "sem prova": 0}


def _matriz_de_teste(rodadas: list[tuple]) -> dict:
    """Uma matriz de mentira: (id, rodada, modo, origem, ate, alcancado, sistema, primeira_falha) por rodada."""
    return {"rodadas": [{"id": i, "rodada": r, "modo": m, "origem": o, "imagem": "x", "ate": a, "terminou": True, "alcancado": c, "falhou": c != a, "niveis": {}, "primeira_falha": f,
                         "impedida_por_versao": [], "sistema": s, "commit": "", "preparo": "nenhum"} for i, r, m, o, a, c, s, f in rodadas]}


class TestesDaAbaDoInstalador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.caminho = gd.MEMORIAL / "5-metodo-e-ferramental" / "dados" / "instalador" / "matriz.json"
        cls.matriz = json.loads(cls.caminho.read_text(encoding="utf-8"))
        porcelula: dict[str, list] = {}
        for r in sorted(cls.matriz["rodadas"], key=lambda x: x["rodada"]):
            porcelula.setdefault(r["id"], []).append(r)
        cls.porcelula = porcelula

    def teste_aba_no_grupo_da_fase_1_depois_da_visao_e_com_o_grafico_registrado(self):
        grupo = dict(tp.NAV)["Fase 1"]
        self.assertEqual([sid for sid, _, _ in grupo], ["f-1", "instalador"])
        self.assertEqual(grupo[1][1], "Instalador em máquina nova")
        self.assertEqual(tp.DESENHAR_TOPICOS["instalador"], ["instNiveis"])
        self.assertIn("function instNiveis(", tp.JS_TOPICOS)
        self.assertIn("g-inst-niveis", pl.COMO_LER_GRAFICO)
        self.assertNotRegex(pl.COMO_LER_GRAFICO["g-inst-niveis"], "[—→↔]")
        self.assertEqual(pf.abas_fora_de_lugar(tp.NAV), [])
        # as cores das séries vêm só da paleta validada (tokens --s1 a --s8)
        self.assertTrue(set(tp.CORES_DO_INSTALADOR.values()) <= {f"--s{i}" for i in range(1, 9)}, tp.CORES_DO_INSTALADOR)
        trecho = tp.JS_TOPICOS[tp.JS_TOPICOS.index("function instNiveis("):]
        trecho = trecho[:trecho.index("\n}\n")]
        self.assertNotRegex(trecho, r"#[0-9a-fA-F]{6}\b|rgb\(", "cor escrita no script, fora da paleta")

    def teste_contexto_le_a_matriz_e_devolve_nada_quando_falta(self):
        self.assertEqual(gd.contexto_instalador(), {"instalador_matriz": self.matriz})
        self.assertIsNone(gd.ler_json_ou_nada(self.caminho.with_name("nao_existe.json")))

    def teste_cartoes_e_resposta_batem_com_o_matriz_json(self):
        d, h = tp.secao_instalador(self.matriz)
        celulas = list(self.porcelula)
        ultima = {c: rs[-1] for c, rs in self.porcelula.items()}
        chegou = [c for c in celulas if NIVEL_DE_TESTE[ultima[c]["alcancado"]] >= NIVEL_DE_TESTE[ultima[c]["ate"]]]
        origens = {c: ultima[c]["origem"] for c in celulas}
        self.assertIn('<section id="instalador" hidden>', h)
        self.assertIn("<h1>O instalador funciona numa máquina que nunca viu o projeto?</h1>", h)
        self.assertEqual(d["totais"], {"celulas": len(celulas), "chegaram": len(chegou), "rodadas": len(self.matriz["rodadas"])})
        self.assertIn(f"{len(chegou)} de {len(celulas)}", h)
        self.assertIn(f"<b>{len(self.matriz['rodadas'])}</b>", h)
        for origem in sorted(set(origens.values())):
            n = sum(1 for o in origens.values() if o == origem)
            self.assertIn(f"<span>Células: {origem}</span><b>{n}</b>", h, origem)
        self.assertEqual(d["origens"], {o: sum(1 for x in origens.values() if x == o) for o in set(origens.values())})
        lead = re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1)
        self.assertRegex(lead, r"\d+ de \d+")
        self.assertEqual(h.count('<p class="lead">'), 1, "a resposta é uma frase só, em um parágrafo")

    def teste_grafico_traz_a_primeira_e_a_ultima_rodada_de_cada_celula_e_o_nivel_pedido(self):
        d, h = tp.secao_instalador(self.matriz)
        self.assertIn('<canvas id="g-inst-niveis">', h)
        self.assertEqual(sorted(x["id"] for x in d["celulas"]), sorted(self.porcelula))
        for x in d["celulas"]:
            rs = self.porcelula[x["id"]]
            self.assertEqual((x["primeira"], x["ultima"], x["pedido"], x["rodadas"]),
                             (NIVEL_DE_TESTE[rs[0]["alcancado"]], NIVEL_DE_TESTE[rs[-1]["alcancado"]], NIVEL_DE_TESTE[rs[-1]["ate"]], len(rs)), x["id"])
            self.assertEqual((x["primeira_texto"], x["ultima_texto"]), (rs[0]["alcancado"], rs[-1]["alcancado"]))
        self.assertEqual(d["cores"], tp.CORES_DO_INSTALADOR)
        json.dumps(d, ensure_ascii=False)

    def teste_nenhum_numero_e_digitado_uma_matriz_de_mentira_muda_tudo(self):
        m = _matriz_de_teste([("A", "20260101-000000", "como-esta", "WSL", "N3", "N0", "Sistema A", "N1: deu ruim"), ("A", "20260102-000000", "novo", "WSL", "N3", "N3", "Sistema A", ""),
                              ("B", "20260101-000000", "novo", "GitHub Actions", "N4", "N2", "Sistema B", "N3: " + "x" * 300)])
        d, h = tp.secao_instalador(m)
        self.assertEqual(d["totais"], {"celulas": 2, "chegaram": 1, "rodadas": 3})
        self.assertEqual(d["origens"], {"WSL": 1, "GitHub Actions": 1})
        self.assertIn("1 de 2", h)
        a = next(x for x in d["celulas"] if x["id"] == "A")
        self.assertEqual((a["primeira"], a["ultima"], a["pedido"], a["rodadas"]), (0, 3, 3, 2))
        self.assertIn("Sistema B", h)
        self.assertNotIn("x" * 150, h, "a primeira falha vai encurtada na tabela")
        self.assertIn("01/01/2026 00:00:00", h)
        # nenhuma das duas fontes de números do painel real aparece na matriz de mentira
        self.assertNotIn("L-U2404", h)

    def teste_sem_a_matriz_ou_vazia_a_aba_sai_com_aviso(self):
        for origem in (None, {}, {"rodadas": []}):
            d, h = tp.secao_instalador(origem)
            self.assertEqual(d, {})
            self.assertIn('<section id="instalador" hidden>', h)
            self.assertIn("<h1>O instalador funciona numa máquina que nunca viu o projeto?</h1>", h)
            self.assertIn("matriz.json", h)
            self.assertIn("relatorio.py", h, "o aviso diz de onde o arquivo sai")
            self.assertNotIn("<canvas", h)

    def teste_texto_sem_travessao_seta_nome_ou_voce_e_com_as_ressalvas_do_relatorio(self):
        _, h = tp.secao_instalador(self.matriz)
        sem_marcas = re.sub(r"<!--.*?-->", "", h, flags=re.S)
        self.assertNotRegex(sem_marcas, "[—→↔]")
        self.assertNotRegex(sem_marcas, r"\bEric\b|\b[Vv]ocês?\b|Leandro|Pedro|Guilherme")
        for trecho in ("N1", "N2", "N3", "N4", "N0", "como-esta", "novo", "ALVO", "Fedora", "melhor esforço", "Arch", "openSUSE", "sem suporte", "Intel",
                       "não são máquinas limpas", "relatorio-instalador-maquina-limpa.md", "matriz.json", "Todas as rodadas"):
            self.assertIn(trecho, sem_marcas, trecho)
        # a tabela completa tem uma linha por rodada
        self.assertEqual(sem_marcas.count("<tr><td>"), len(self.matriz["rodadas"]))

    def teste_classificacao_de_suporte_acompanha_o_relatorio(self):
        # a classificação das células de melhor esforço e sem suporte é a única coisa que não vem do matriz.json; ela tem de bater com os rótulos do relatorio.py
        texto = (gd.RAIZ / "ferramentas" / "instalador_matriz" / "relatorio.py").read_text(encoding="utf-8")
        rotulos = dict(re.findall(r'^\s*"([A-Z0-9-]+)":\s*\("([^"]+)",', texto, re.M))
        achadas = {i for i, nome in rotulos.items() if "(sem suporte)" in nome or "(melhor esforço)" in nome}
        self.assertEqual(achadas, set(tp.CELULAS_SEM_SUPORTE_PLENO), "painel_topicos.CELULAS_SEM_SUPORTE_PLENO ficou diferente dos rótulos de relatorio.py")

    def teste_termos_novos_no_glossario(self):
        import painel_glossario as g
        por_id = {t["id"]: t for t in g.TERMOS}
        for termo in ("celula-instalador", "niveis-da-prova"):
            self.assertIn(termo, por_id)
            self.assertEqual(por_id[termo]["grupo"], "projeto")
        pagina = g.anotar("<main>" + tp.secao_instalador(self.matriz)[1] + "</main>", "")
        marcados = {m[0] for m in re.findall(r'<span class="termo" tabindex="0" data-termo="([^"]+)">([^<]*)</span>', pagina)}
        self.assertEqual({"celula-instalador", "niveis-da-prova"} - marcados, set(), "os dois termos novos são marcados na primeira vez em que a aba os usa")
        self.assertIn("Termos e métodos desta aba", pagina)


# ! Alteração de IA - Revisar: (01/12/2026) testes da aba "revisao" (a revisão final do documento do TCC): o lugar dela no NAV, os cartões, a resposta e os dois gráficos conferidos
# contra `medidas-v7.json`, `medidas-v8.json` e `painel-consolidado.json` lidos aqui, de forma independente do código da aba; medidas de mentira para provar que nenhum número está
# digitado; o aviso quando falta um arquivo; o texto sem travessão, seta e nome; os nomes dos critérios e da escala de notas iguais aos da rubrica entregue aos leitores; e o método
# novo no glossário. O limiar da frase longa é lido aqui da assinatura de `revisao_final_tcc.medir`, e não da linha do argparse que o painel lê, para as duas fontes se conferirem.
# ! Motivo: a revisão final (decisões 198 a 207) só existia no registro em Markdown e nos JSON da pasta dela, e a regra do projeto pede uma aba para toda análise nova. Os testes
# foram escritos antes da aba e falhavam sem ela.
REVISAO_FINAL = gd.MEMORIAL / "5-metodo-e-ferramental" / "dados" / "revisao-final-tcc"
TITULO_DA_REVISAO = "A revisão final deixou o documento mais curto e mais direto?"
_CARTOES = re.compile(r"<div class='kpi'><span>([^<]*)</span><b[^>]*>([^<]*)</b>")


def _milhar(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def _decimal(v: float, casas: int = 1) -> str:
    return f"{v:.{casas}f}".replace(".", ",")


def _medidas_de_teste(blocos: dict, total: tuple, paginas: int | None = None, partes: dict | None = None, datas_em_paragrafo: tuple = ()) -> dict:
    """Medidas de mentira no formato de `revisao_final_tcc.py`. Cada bloco: (nome, palavras de texto, palavras por frase, frases, frases longas); o total das seções 1 a 7
    no mesmo formato, sem o nome; o PDF (páginas e página de cada parte) e o padrão de cada data achada em parágrafo."""
    def medida(palavras, por_frase, frases, longas):
        return {"palavras_no_texto": palavras, "palavras_por_frase_media": por_frase, "frases": frases, "frases_longas": longas,
                "frases_longas_pct": round(100 * longas / frases, 1) if frases else 0.0}
    m = {"blocos": {b: v[0] for b, v in blocos.items()}, "medidas_por_bloco": {b: medida(*v[1:]) for b, v in blocos.items()}, "total": medida(*total),
         "datas": {"por_tipo_de_linha": {"paragrafo": len(datas_em_paragrafo)},
                   "lista": [{"linha": i, "bloco": "01", "secao": "1", "tipo": "paragrafo", "padrao": p, "texto": "x", "contexto": "x"} for i, p in enumerate(datas_em_paragrafo)]}}
    if paginas is not None:
        m["formato_pdf"] = {"paginas": paginas, "pagina_de_cada_parte": partes or {}}
    return m


class TestesDaAbaDaRevisaoFinal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import inspect
        import revisao_final_tcc as rf
        cls.v7 = json.loads((REVISAO_FINAL / "medidas-v7.json").read_text(encoding="utf-8"))
        cls.v8 = json.loads((REVISAO_FINAL / "medidas-v8.json").read_text(encoding="utf-8"))
        cls.leitores = json.loads((REVISAO_FINAL / "painel-consolidado.json").read_text(encoding="utf-8"))
        cls.limiar = inspect.signature(rf.medir).parameters["frase_longa"].default

    def _aba(self, v7="real", v8="real", leitores="real", limiar="real"):
        return tp.secao_revisao_final(self.v7 if v7 == "real" else v7, self.v8 if v8 == "real" else v8,
                                      self.leitores if leitores == "real" else leitores, self.limiar if limiar == "real" else limiar)

    @staticmethod
    def _paginas_do_texto(m: dict) -> int:
        partes = m["formato_pdf"]["pagina_de_cada_parte"]
        return partes["REFERÊNCIAS"] - partes["1 INTRODUÇÃO"]

    def teste_aba_no_grupo_da_pesquisa_e_documentacao_com_os_graficos_registrados(self):
        grupo = dict(tp.NAV)["Pesquisa e documentação"]
        self.assertEqual([sid for sid, _, _ in grupo], ["pesquisa", "ferramental", "revisao"])
        self.assertEqual(grupo[-1][1], "Revisão final do TCC")
        self.assertEqual(tp.DESENHAR_TOPICOS["revisao"], ["revisaoPalavras", "revisaoFrase"])
        for f in ("revisaoPalavras", "revisaoFrase", "revisaoBarras"):
            self.assertIn(f"function {f}(", tp.JS_TOPICOS, f)
        for g_id in ("g-revisao-palavras", "g-revisao-frase"):
            self.assertIn(g_id, pl.COMO_LER_GRAFICO)
            self.assertNotRegex(pl.COMO_LER_GRAFICO[g_id], "[—→↔]")
        self.assertEqual(pf.abas_fora_de_lugar(tp.NAV), [])
        # as cores das séries vêm só da paleta validada (tokens --s1 a --s8), uma para cada versão
        self.assertTrue(set(tp.CORES_DA_REVISAO.values()) <= {f"--s{i}" for i in range(1, 9)}, tp.CORES_DA_REVISAO)
        self.assertEqual(len(set(tp.CORES_DA_REVISAO.values())), 2, "as duas versões precisam de cores diferentes")
        trecho = tp.JS_TOPICOS[tp.JS_TOPICOS.index("function revisaoBarras("):]
        trecho = trecho[:trecho.index("\n}\n")]
        self.assertNotRegex(trecho, r"#[0-9a-fA-F]{6}\b|rgb\(", "cor escrita no script, fora da paleta")
        # ! Alteração de IA - Revisar: (01/12/2026) o gráfico da aba é desenhado de novo quando as fontes da página terminam de carregar.
        # ! Motivo: aberto direto no endereço da aba (#revisao), o Chart.js mediu os rótulos com a fonte de reserva (eixo de 154 px) e os desenhou com a IBM Plex Sans, que
        # chega depois (o rótulo "abertura e seções 6.1 a 6.6" ocupa 146 px), e a primeira letra saiu cortada na borda do gráfico.
        self.assertIn("document.fonts.ready", trecho, "sem esperar as fontes, o rótulo mais longo sai cortado quando a aba é aberta pelo endereço")

    def teste_contexto_le_os_tres_arquivos_e_o_limiar_do_medidor(self):
        self.assertEqual(gd.contexto_revisao_final(), {"revisao_v7": self.v7, "revisao_v8": self.v8, "revisao_leitores": self.leitores, "revisao_frase_longa": self.limiar})
        self.assertEqual(gd.limiar_da_frase_longa('    ap.add_argument("--frase-longa", type=int, default=33)\n'), 33)
        self.assertIsNone(gd.limiar_da_frase_longa(""), "sem a linha do argparse o limiar fica sem número, e não com um número inventado")

    def teste_cartoes_e_resposta_batem_com_os_json(self):
        d, h = self._aba()
        t7, t8 = self.v7["total"], self.v8["total"]
        self.assertIn('<section id="revisao" hidden>', h)
        self.assertIn(f"<h1>{TITULO_DA_REVISAO}</h1>", h)
        esperados = [f"{_milhar(t7['palavras_no_texto'])} para {_milhar(t8['palavras_no_texto'])}",
                     f"{_decimal(t7['palavras_por_frase_media'])} para {_decimal(t8['palavras_por_frase_media'])}",
                     f"{_milhar(t7['frases_longas'])} para {_milhar(t8['frases_longas'])}",
                     f"{self._paginas_do_texto(self.v7)} para {self._paginas_do_texto(self.v8)}",
                     f"{self.v7['formato_pdf']['paginas']} para {self.v8['formato_pdf']['paginas']}",
                     f"{self.v7['datas']['por_tipo_de_linha']['paragrafo']} para {self.v8['datas']['por_tipo_de_linha']['paragrafo']}"]
        cartoes = _CARTOES.findall(h)
        self.assertEqual([b for _, b in cartoes], esperados)
        self.assertIn(f"Frases de {self.limiar} palavras ou mais", [t for t, _ in cartoes])
        # o que sobrou de data nos parágrafos da versão 8, contado do campo `lista` pelo padrão de cada uma
        sobra = Counter(x["padrao"] for x in self.v8["datas"]["lista"] if x["tipo"] == "paragrafo")
        for padrao, n in sobra.items():
            self.assertIn(f"{n} de {padrao}", h, padrao)
        lead = re.findall(r'<p class="lead">(.*?)</p>', h, re.S)
        self.assertEqual(len(lead), 1, "a resposta é uma frase só, em um parágrafo")
        comeco = {2: "Sim", 1: "Em parte", 0: "Não"}[(t8["palavras_no_texto"] < t7["palavras_no_texto"]) + (t8["palavras_por_frase_media"] < t7["palavras_por_frase_media"])]
        self.assertTrue(lead[0].startswith(comeco + ":"), lead[0])
        for numero in (esperados[0].split(" para ") + esperados[1].split(" para ") + esperados[4].split(" para ")):
            self.assertIn(numero, lead[0], numero)

    def teste_graficos_trazem_cada_bloco_com_texto_nas_duas_versoes(self):
        d, h = self._aba()
        for g_id in ("g-revisao-palavras", "g-revisao-frase"):
            self.assertIn(f'<canvas id="{g_id}">', h)
        mb7, mb8 = self.v7["medidas_por_bloco"], self.v8["medidas_por_bloco"]
        com_texto = [b for b in self.v8["blocos"] if mb7[b]["palavras_no_texto"] or mb8[b]["palavras_no_texto"]]
        self.assertEqual([x["id"] for x in d["blocos"]], com_texto)
        self.assertLess(len(com_texto), len(self.v8["blocos"]), "o bloco sem palavras de texto nas duas versões (as referências) fica fora do gráfico")
        for x in d["blocos"]:
            b = x["id"]
            self.assertEqual(x["nome"], self.v8["blocos"][b])
            self.assertEqual(x["rotulo"], re.sub(r"\s*\(.*\)$", "", x["nome"]).split(": "), "o rótulo é o nome sem o parêntese do fim, partido no dois-pontos")
            self.assertEqual(x["v7"], {"palavras": mb7[b]["palavras_no_texto"], "por_frase": mb7[b]["palavras_por_frase_media"]}, b)
            self.assertEqual(x["v8"], {"palavras": mb8[b]["palavras_no_texto"], "por_frase": mb8[b]["palavras_por_frase_media"]}, b)
        self.assertEqual(d["versoes"], ["v7", "v8"])
        self.assertEqual(d["nomes"], {"v7": "versão 7", "v8": "versão 8"})
        self.assertEqual(d["cores"], tp.CORES_DA_REVISAO)
        json.dumps(d, ensure_ascii=False)

    def teste_notas_por_bloco_e_criterio_e_a_menor_media_lidas_do_consolidado(self):
        _, h = self._aba()
        notas, n = self.leitores["notas"], len(self.leitores["leitores"])
        for b, crit in notas.items():
            for c, v in crit.items():
                fim = "" if v["n"] == n else f"; {v['n']} leitores"
                celula = f"{_decimal(v['todos'], 2)} ({_decimal(v['sem_contexto'], 2)} / {_decimal(v['com_contexto'], 2)}; {v['amplitude']}{fim})"
                self.assertIn(celula, h, (b, c))
        medias = {c: sum(notas[b][c]["todos"] for b in notas) / len(notas) for c in tp.CRITERIOS_DOS_LEITORES}
        menor = min(medias, key=medias.get)
        self.assertIn(f"{tp.CRITERIOS_DOS_LEITORES[menor]} ({menor}), com {_decimal(medias[menor], 2)}", h)
        self.assertIn(f"{self.leitores['celulas_com_amplitude_ate_1']} de {self.leitores['celulas_com_dois_ou_mais_leitores']} células", h)

    def teste_nenhum_numero_e_digitado_medidas_de_mentira_mudam_tudo(self):
        v7 = _medidas_de_teste({"00": ("Pré (capa)", 100, 30.0, 4, 1), "01": ("1 Um", 1000, 40.0, 25, 10), "08": ("Referências", 0, 0, 0, 0),
                                "09": ("Glossário: e apêndices", 50, 20.0, 3, 0)}, (1000, 40.0, 25, 10), 50, {"1 UM": 5, "REFERÊNCIAS": 40, "APÊNDICE A – x": 45},
                               ("dd/mm/aaaa",) * 7)
        v8 = _medidas_de_teste({"00": ("Pré (capa)", 90, 20.0, 5, 0), "01": ("1 Um", 900, 30.0, 30, 2), "08": ("Referências", 0, 0, 0, 0),
                                "09": ("Glossário: e apêndices", 400, 18.0, 22, 1)}, (900, 30.0, 30, 2), 52, {"1 UM": 5, "REFERÊNCIAS": 35, "APÊNDICE A – x": 41},
                               ("hora ou duração",) * 2)
        leitores = {"leitores": ["contexto-alfa", "contexto-beta", "frio-alfa"], "celulas_com_dois_ou_mais_leitores": 2, "celulas_com_amplitude_ate_1": 2,
                    "notas": {"01": {"C1": {"sem_contexto": 2, "com_contexto": 3, "todos": 2.67, "amplitude": 1, "n": 3},
                                     "C4": {"sem_contexto": 1, "com_contexto": 1.5, "todos": 1.33, "amplitude": 1, "n": 2}}}}
        d, h = tp.secao_revisao_final(v7, v8, leitores, 30)
        self.assertEqual([b for _, b in _CARTOES.findall(h)], ["1.000 para 900", "40,0 para 30,0", "10 para 2", "35 para 30", "50 para 52", "7 para 2"])
        self.assertIn("Frases de 30 palavras ou mais", h)
        self.assertEqual([x["id"] for x in d["blocos"]], ["00", "01", "09"])
        self.assertEqual(d["blocos"][0]["rotulo"], ["Pré"])
        self.assertEqual(d["blocos"][2]["rotulo"], ["Glossário", "e apêndices"])
        self.assertIn("10,0% a menos", h)
        self.assertIn("6 para 12", h, "as páginas dos apêndices vão da página do primeiro apêndice até o fim")
        self.assertIn("de 50 para 400", h, "o bloco que mais cresceu")
        self.assertIn("2 de hora ou duração", h)
        self.assertIn("Beta", h, "o modelo que tem o leitor com contexto e não tem o sem contexto")
        self.assertIn("1 leitor sem contexto e 2 com contexto", h)
        self.assertIn("2 de 2 células", h)
        self.assertIn("concisão (C4), com 1,33", h)
        self.assertIn("1,33 (1,00 / 1,50; 1; 2 leitores)", h, "a célula com menos leitores que o painel diz quantos deram nota")
        for real in ("35.528", "28.611", "Sonnet", "Haiku", "142 para 144"):
            self.assertNotIn(real, h, real)

    def teste_sem_um_dos_arquivos_de_medidas_a_aba_sai_com_aviso(self):
        for v7, v8 in ((None, "real"), ("real", None), ({}, "real"), ("real", {"blocos": {}})):
            d, h = self._aba(v7=v7, v8=v8)
            self.assertEqual(d, {})
            self.assertIn('<section id="revisao" hidden>', h)
            self.assertIn(f"<h1>{TITULO_DA_REVISAO}</h1>", h)
            for trecho in ("medidas-v7.json", "medidas-v8.json", "revisao_final_tcc.py"):
                self.assertIn(trecho, h, "o aviso diz que arquivos faltam e de onde eles saem")
            self.assertNotIn("<canvas", h)

    def teste_sem_as_notas_dos_leitores_a_aba_mostra_as_medidas_e_avisa(self):
        d, h = self._aba(leitores=None)
        self.assertTrue(d["blocos"])
        self.assertIn('<canvas id="g-revisao-palavras">', h)
        self.assertIn("painel-consolidado.json", h)
        self.assertNotIn("<th>C4 concisão</th>", h)
        _, h = self._aba(limiar=None)
        self.assertIn("<span>Frases longas</span>", h, "sem o limiar lido do medidor, o cartão não inventa o número")

    def teste_texto_sem_travessao_seta_nome_ou_voce_e_com_os_limites_do_metodo(self):
        _, h = self._aba()
        sem_marcas = re.sub(r"<!--.*?-->", "", h, flags=re.S)
        self.assertNotRegex(sem_marcas, "[—→↔]")
        self.assertNotRegex(sem_marcas, r"\bEric\b|\b[Vv]ocês?\b|Leandro|Pedro|Guilherme")
        for trecho in ("modelos de linguagem", "barrado", "Sonnet", "versão 7", "versão 8", "kappa", "Krippendorff", "apêndices", "decisão 198",
                       "revisao-final-do-tcc.md", "painel-consolidado.json", "medidas-v7.json", "medidas-v8.json", "revisao_final_tcc.py"):
            self.assertIn(trecho, sem_marcas, trecho)
        notas = sem_marcas[sem_marcas.index("<summary>As notas dos leitores"):]
        notas = notas[:notas.index("</details>")]
        self.assertEqual(notas.count("<tr><td>"), len(self.leitores["notas"]) + 1, "uma linha por bloco e a das médias")
        medidas = sem_marcas[sem_marcas.index("<summary>As medidas de cada bloco"):]
        medidas = medidas[:medidas.index("</details>")]
        self.assertEqual(medidas.count("<tr><td>"), len(self.v8["blocos"]) + 1, "uma linha por bloco e a do total das seções 1 a 7")

    def teste_nomes_dos_criterios_e_da_escala_acompanham_a_rubrica(self):
        # os nomes dos critérios e dos níveis são a única coisa da aba que não vem dos três arquivos; eles têm de bater com a rubrica entregue aos leitores
        texto = (REVISAO_FINAL / "rubrica-dos-leitores.md").read_text(encoding="utf-8")
        criterios = {c: nome.lower() for c, nome in re.findall(r"^- \*\*(C\d) ([^.*]+)\.\*\*", texto, re.M)}
        self.assertEqual(criterios, tp.CRITERIOS_DOS_LEITORES)
        niveis = texto[texto.index("Níveis:"):].split("\n")[0]
        self.assertEqual({int(n): nome for n, nome in re.findall(r"\*\*(\d)\*\* (\w+)", niveis)}, tp.ESCALA_DOS_LEITORES)
        self.assertEqual(set(tp.CRITERIOS_DOS_LEITORES), {c for crit in self.leitores["notas"].values() for c in crit})

    def teste_metodo_novo_no_glossario_e_marcado_na_aba(self):
        import painel_glossario as g
        por_id = {t["id"]: t for t in g.TERMOS}
        self.assertIn("painel-de-leitores", por_id)
        self.assertEqual(por_id["painel-de-leitores"]["grupo"], "metodo")
        pagina = g.anotar("<main>" + self._aba()[1] + "</main>", "")
        marcados = set(re.findall(r'<span class="termo" tabindex="0" data-termo="([^"]+)">', pagina))
        self.assertIn("painel-de-leitores", marcados, "o método é marcado na primeira vez em que a aba o usa")
        self.assertIn("Termos e métodos desta aba", pagina)


# ! Alteração de IA - Revisar: (05/11/2026) testes das duas regras de painel_leituras: todo gráfico com "Como ler" e nenhum dado cru à vista.
# ! Motivo: o Eric pediu o gráfico e a leitura à vista e os dados em "mais informações"; sem o teste, a próxima aba nova sairia sem explicação e ninguém notaria.
class TesteLeituras(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pagina = (gd.RAIZ / "Documentacao" / "dashboard" / "painel-do-projeto.html").read_text(encoding="utf-8")

    def teste_todo_grafico_tem_como_ler_e_nenhuma_leitura_sobra(self):
        ids = set(re.findall(r'<canvas id="([^"]+)"', self.pagina))
        self.assertTrue(ids)
        self.assertEqual(ids - set(pl.COMO_LER_GRAFICO), set(), "gráfico sem explicação")
        self.assertEqual(set(pl.COMO_LER_GRAFICO) - ids, set(), "explicação de gráfico que não existe")
        self.assertEqual(self.pagina.count('class="como-ler"') >= len(ids), True)

    def teste_nenhuma_tabela_de_dados_a_vista(self):
        # ! Alteração de IA - Revisar: (26/11/2026) a varredura da página virou a função `soltas_em`, o teste ganhou a conferência de que uma tabela de dados
        # solta no fim da página é acusada, e na expressão `<details` voltou a ser seguido de `\b` (fim de palavra); no lugar havia um caractere de
        # retrocesso (0x08), gravado por engano num commit anterior.
        # ! Motivo: com o retrocesso, `<details` nunca casava; a conta de blocos recolhidos abertos só descia a cada `</details>`, e depois do primeiro bloco
        # recolhido da página nenhuma tabela era conferida: uma tabela de dados solta no fim do painel passava no teste sem ninguém notar. A conferência
        # nova foi escrita antes da troca do caractere e falhava com ele; é ela que acusa se a varredura deixar de enxergar as tabelas outra vez.
        def soltas_em(pagina: str) -> list:
            ini, fim = pagina.index("<main>"), pagina.index("</main>")
            aba, prof, soltas = "", 0, []
            for m in re.finditer(r'<section id="([^"]+)"|<details\b|</details>|<table><thead><tr><th[^>]*>(.*?)</th>', pagina[ini:fim], re.S):
                t = m.group(0)
                if t.startswith("<section"):
                    aba = m.group(1)
                elif t.startswith("<details"):
                    prof += 1
                elif t == "</details>":
                    prof -= 1
                elif prof == 0 and (aba, re.sub(r"<[^>]+>", "", m.group(2)).strip()) not in pl.TABELAS_A_VISTA:
                    soltas.append((aba, m.group(2)[:40]))
            return soltas

        self.assertEqual(soltas_em(self.pagina), [])
        solta = '<div class="tabela"><table><thead><tr><th>Dado cru de teste</th></tr></thead><tbody><tr><td>1</td></tr></tbody></table></div>'
        com_solta = soltas_em(self.pagina.replace("</main>", solta + "</main>"))
        self.assertEqual([titulo for _, titulo in com_solta], ["Dado cru de teste"], "uma tabela de dados solta no fim da página tem de ser acusada")

    def teste_aplicar_recolhe_tabela_com_o_filtro_e_guarda_a_que_e_conteudo(self):
        tab = '<div class="tabela"><table><thead><tr><th>Modelo</th></tr></thead><tbody><tr><td>1</td></tr></tbody></table></div>'
        filtro = '<div class="filtros filtro-tabela" data-alvo="x"><button>a</button></div>'
        conteudo = '<div class="tabela"><table><thead><tr><th>Regra</th></tr></thead><tbody></tbody></table></div>'
        grafico = '<div class="chart"><canvas id="g-doc"></canvas></div>'
        html_ = f'<style>a{{}}</style><main><section id="fechamentof4"><h2>Título</h2>{filtro}{tab}{conteudo}{grafico}{tab}</section></main>'
        saida = pl.aplicar(html_)
        self.assertIn(f'<summary>Mais informações: Título</summary>{filtro}{tab}</details>', saida)
        self.assertIn(f'</details>{conteudo}', saida)
        self.assertIn('<summary>Mais informações: Título (2)</summary>', saida)
        self.assertIn(f'{grafico}<p class="como-ler"><strong>Como ler:</strong>', saida)
        self.assertIn(pl.CSS, saida)

    # ! Alteração de IA - Revisar: (05/11/2026, decisão 92) a tabela dos casos para olhar fica à vista na aba da conferência.
    # ! Motivo: no painel publicado ela saiu recolhida em "Mais informações", e é o conteúdo principal da aba: é por ela que o Eric começa a conferência.
    def teste_casos_para_olhar_ficam_a_vista_na_conferencia(self):
        tab = '<div class="tabela"><table><thead><tr><th>Caso</th></tr></thead><tbody><tr><td>x-1</td></tr></tbody></table></div>'
        saida = pl.aplicar(f'<style>a{{}}</style><main><section id="conferencia"><h2>Os casos para olhar</h2>{tab}</section></main>')
        self.assertNotIn("Mais informações: Os casos para olhar", saida)
        self.assertIn(tab, saida)

    def teste_figura_repetida_vai_para_mais_informacoes_com_a_leitura(self):
        fig = '<figure><img src="x" alt="Fase 3 · acerto"><figcaption>Figura 12 — Fase 3</figcaption></figure>'
        saida = pl.aplicar(f'<style></style><main><section id="fase3"><h2>T</h2>{fig}</section></main>')
        self.assertIn('<details class="mais-info"><summary>Mais informações: figura 12, Fase 3 · acerto</summary>' + fig + '<p class="como-ler">', saida)

    # ! Alteração de IA - Revisar: (11/11/2026) a frase direta é procurada na página sem as marcas do glossário e já com a troca por "grupo".
    # ! Motivo: a página gravada passa por mais dois passos depois de painel_leituras (gerar_dashboard.montar): o glossário marca o termo dentro da frase, e
    # painel_grupo troca o nome do autor e "você". Comparar letra a letra com o texto de RESPOSTA_SIMPLES deixaria de achar a frase sem que ela tivesse saído.
    def teste_resposta_simples_entra_e_o_paragrafo_antigo_fica_recolhido(self):
        pagina = re.sub(r'<span class="termo"[^>]*>([^<]*)</span>', r"\1", self.pagina)
        for aba, texto in pl.RESPOSTA_SIMPLES.items():
            self.assertIn(f'<p class="lead">{pg.texto_para_o_grupo(texto)}</p><details class="mais-info"><summary>Mais informações: a resposta com todos os números</summary>', pagina, aba)
            self.assertIn(f'<section id="{aba}"', self.pagina, aba)
        saida = pl.aplicar('<style></style><main><section id="tela" hidden><h1>T</h1><p class="lead">b + c = 9</p></section></main>')
        self.assertIn(pl.RESPOSTA_SIMPLES["tela"], saida)
        self.assertIn("<p>b + c = 9</p></details>", saida)

    def teste_nota_vai_com_a_tabela_e_titulo_sem_conteudo_sai(self):
        tab = '<div class="tabela"><table><thead><tr><th>Modelo</th></tr></thead><tbody></tbody></table></div>'
        saida = pl.aplicar(f'<style></style><main><section id="tela"><h2>Dados</h2><p class="nota">Bloco x.</p>{tab}<h2>Outro</h2><p>Texto.</p>{tab}</section></main>')
        self.assertNotIn("<h2>Dados</h2>", saida)
        self.assertIn(f'<summary>Mais informações: Dados</summary><p class="nota">Bloco x.</p>{tab}</details>', saida)
        self.assertIn("<h2>Outro</h2><p>Texto.</p><details", saida)

    def teste_cartoes_de_corrida_so_a_vista_no_roadmap_e_no_fechamento(self):
        cartao = '<div class="corridas"><article><div class="fatos2"><div>x</div></div></article></div>'
        saida = pl.aplicar(f'<style></style><main><section id="tela"><h2>As corridas</h2>{cartao}</section><section id="fechamentof4"><h2>Faltam</h2>{cartao}</section></main>')
        self.assertIn(f'<summary>Mais informações: As corridas</summary>{cartao}</details>', saida)
        self.assertIn(f'<h2>Faltam</h2>{cartao}', saida)

    def teste_leituras_sem_travessao_nem_seta(self):
        for texto in list(pl.COMO_LER_GRAFICO.values()) + list(pl.COMO_LER_FIGURA.values()) + list(pl.RESPOSTA_SIMPLES.values()):
            self.assertNotRegex(texto, "[—→↔]")
        self.assertEqual(set(pl.COMO_LER_FIGURA), set(gd.FIGURAS))


if __name__ == "__main__":
    unittest.main(verbosity=1)
