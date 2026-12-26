import pytest


@pytest.fixture(autouse=True)
def _padroes_dos_testes(monkeypatch, request, tmp_path):
    """Os testes de Reel narrado rodam como se a voz estivesse configurada, e a aprovação é manual
    (salvo nos testes do modo automático)."""
    if "so_carrossel" not in request.node.name:
        monkeypatch.setattr("pipeline.qualidade.so_carrossel", lambda: False)
    if "automatic" not in request.node.name:
        monkeypatch.setattr("pipeline.telegram.modo_aprovacao", lambda: "manual")
    # o jogo grátis consulta a Epic: fora dos testes dele, fica desligado (teste não acessa a internet)
    if "gratis" not in request.node.fspath.basename:
        monkeypatch.setattr("pipeline.gratis.ligado", lambda: False)
    # a fila de verdade (saida/fila.json) nunca entra nos testes
    monkeypatch.setattr("pipeline.fila.ARQUIVO_FILA", tmp_path / "fila_teste.json")
    monkeypatch.setattr("pipeline.cli.ARQ_API_INSTAGRAM", tmp_path / "instagram_api.json")
    # os testes antigos de montagem conferem o estilo de cartões; o estilo notícia tem os próprios testes
    if "noticia" not in request.node.name:
        monkeypatch.setattr("pipeline.estilo_noticia.ligado", lambda marca: False)
    # o limite diário de carrossel no feed (config real: 0, só Reels) tem teste próprio
    monkeypatch.setattr("pipeline.producao.carrosseis_por_dia", lambda: 99)
    # Facebook desligado na config real (18/11): os testes antigos contam com ele; o desligamento tem teste
    if "desligado" not in request.node.name:
        monkeypatch.setattr("pipeline.producao.redes_desligadas", lambda: set())
