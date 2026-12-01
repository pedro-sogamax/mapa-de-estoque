"""Relatorio so com cabecalho: e "sem dados", nao um arquivo para mandar a industria.

Em 30/11/2026 o relatorio da MEDQUIMICA passou a vir sem o unico produto que tinha, so com
o cabecalho. A formatacao recusou, e o bruto foi enviado ao fornecedor duas vezes. Agora ele tem o mesmo destino do "nao ha registros" do Geweb.
"""

from __future__ import annotations

from contextlib import contextmanager
from datetime import date

import pytest

from src import main
from src.agenda import Tarefa
from src.config import Fabricante
from src.estado import EstadoDaAgenda
from src.formatador import RelatorioVazio, ler_relatorio
from src.periodo import mes_anterior
from tests.test_revisao import _cfg

CABECALHO = "<tr><th>ID</th><th>EAN</th><th>DESCRIÇÃO</th><th>MARCA</th><th>ESTOQUE</th></tr>"
PRODUTO = "<tr><td>32487</td><td>7896862993535</td><td>PARACETAMOL 750MG</td><td>MEDQUIMICA</td><td>0</td></tr>"


def test_so_cabecalho_e_relatorio_vazio(tmp_path):
    arquivo = tmp_path / "vazio.xls"
    arquivo.write_text(f"<table>{CABECALHO}", encoding="utf-8")
    with pytest.raises(RelatorioVazio):
        ler_relatorio(arquivo)


def test_com_produto_continua_lendo(tmp_path):
    arquivo = tmp_path / "cheio.xls"
    arquivo.write_text(f"<table>{CABECALHO}{PRODUTO}", encoding="utf-8")
    _, dados = ler_relatorio(arquivo)
    assert len(dados) == 1


def test_extracao_vazia_nao_vira_anexo(tmp_path, monkeypatch):
    cfg = _cfg(tmp_path)

    class TelaFalsa:
        def __init__(self, page, cfg):
            pass

        def extrair(self, fabricante, periodo, destino):
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(f"<table>{CABECALHO}", encoding="utf-8")
            return destino

    @contextmanager
    def sessao_falsa(cfg):
        yield None

    monkeypatch.setattr(main, "sessao_geweb", sessao_falsa)
    monkeypatch.setattr(main, "RelatorioComprasVendas", TelaFalsa)

    periodo = mes_anterior(date(2026, 12, 1))
    tarefa = Tarefa(Fabricante(nome="MEDQUIMICA", codigos=("47658",)), periodo, "mensal")
    estado = EstadoDaAgenda(cfg.estado_path)

    [resultado] = main.extrair_todos(cfg, [tarefa], estado)

    assert resultado.erro and resultado.erro.startswith("sem dados")
    assert resultado.arquivo is None and resultado.formatado is None
    assert not list(cfg.download_dir.rglob("*.xls")), "o bruto so com cabecalho ficou em disco"
    assert not list(cfg.formatado_dir.rglob("*.xlsx"))
    # Como o "nao ha registros": o mensal fica dado como entregue, sem insistir todo dia.
    assert estado.ja_gerou_mensal("MEDQUIMICA", periodo.rotulo)
