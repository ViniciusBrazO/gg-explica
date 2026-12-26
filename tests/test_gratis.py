"""Jogo grátis automático: leitura da Epic e da Steam (respostas falsas) e o Reel montado."""
import io
import json
from datetime import datetime, timedelta, timezone

import pytest
from PIL import Image

from pipeline import gratis, jogos, variedade
from pipeline.fila import FUSO
from pipeline.marca import carregar_marca
from pipeline.modelos import Video
from pipeline.qualidade import checar_pauta

AGORA = datetime(2026, 12, 26, 13, 10, tzinfo=FUSO)


def _oferta_epic(titulo, preco=19990, desconto=0, horas=23, tipo="BASE_GAME"):
    ini = AGORA.astimezone(timezone.utc) - timedelta(hours=1)
    fim = ini + timedelta(hours=horas + 1)
    return {"title": titulo, "id": f"id-{titulo}", "offerType": tipo, "description": "Um jogo de tiro.",
            "seller": {"name": "Editora X"},
            "offerMappings": [{"pageSlug": "jogo-x"}],
            "keyImages": [{"type": "OfferImageTall", "url": "https://cdn1.epicgames.com/alta.jpg"},
                          {"type": "OfferImageWide", "url": "https://cdn1.epicgames.com/larga.jpg"}],
            "price": {"totalPrice": {"originalPrice": preco, "fmtPrice": {"originalPrice": f"R$\xa0{preco // 100},{preco % 100:02d}"}}},
            "promotions": {"promotionalOffers": [{"promotionalOffers": [
                {"startDate": ini.isoformat().replace("+00:00", "Z"), "endDate": fim.isoformat().replace("+00:00", "Z"),
                 "discountSetting": {"discountPercentage": desconto}}]}]}}


class Resposta:
    def __init__(self, dados=None, conteudo=b"", tipo="application/json"):
        self._dados, self.content, self.headers = dados, conteudo, {"Content-Type": tipo}

    def json(self):
        return self._dados

    def raise_for_status(self):
        pass


class Lojas:
    """Sessão falsa: Epic, Steam e as imagens."""

    def __init__(self, ofertas, na_steam=True):
        self.ofertas, self.na_steam = ofertas, na_steam
        buf = io.BytesIO()
        Image.new("RGB", (1280, 720), "#223344").save(buf, "JPEG")
        self.jpg = buf.getvalue()

    def get(self, url, params=None, headers=None, timeout=None):
        if "freeGamesPromotions" in url:
            return Resposta({"data": {"Catalog": {"searchStore": {"elements": self.ofertas}}}})
        if "storesearch" in url:
            itens = [{"id": 10, "name": params["term"]}] if self.na_steam else [{"id": 11, "name": "Outro Jogo"}]
            return Resposta({"items": itens})
        if "appdetails" in url:
            return Resposta({"10": {"success": True, "data": {
                "name": "Jogo X", "publishers": ["Editora X"],
                "price_overview": {"currency": "BRL", "initial_formatted": "R$ 249,95", "final_formatted": "R$ 49,99"},
                "screenshots": [{"path_full": f"https://cdn.akamai.steamstatic.com/s{i}.jpg"} for i in range(6)]}}})
        if "appreviews" in url:
            return Resposta({"query_summary": {"total_reviews": 2000, "total_positive": 1640}})
        return Resposta(conteudo=self.jpg, tipo="image/jpeg")


@pytest.fixture
def pastas(tmp_path, monkeypatch):
    monkeypatch.setattr(jogos, "PASTA", tmp_path / "cache" / "jogos")
    monkeypatch.setattr(jogos, "RAIZ", tmp_path)
    monkeypatch.setattr(gratis, "ARQUIVO", tmp_path / "gratis.json")
    monkeypatch.setattr(gratis, "PASTA_PAUTAS", tmp_path / "pautas")
    monkeypatch.setattr(gratis, "o_que_e", lambda oferta, steam=None: "")
    monkeypatch.setattr(variedade, "RAIZ", tmp_path)
    return tmp_path


def test_so_entra_jogo_pago_e_100_por_cento_gratis(pastas):
    ofertas = [_oferta_epic("Jogo X"), _oferta_epic("Pela Metade", desconto=50), _oferta_epic("Jogo Misterioso"),
               _oferta_epic("Sempre Grátis", preco=0, horas=24 * 60), _oferta_epic("Pacote", tipo="ADD_ON"),
               _oferta_epic("Já Acabou", horas=-2)]
    achadas = jogos.ofertas_epic(Lojas(ofertas), AGORA.astimezone(timezone.utc))
    assert [o.nome for o in achadas] == ["Jogo X"]
    assert achadas[0].preco == "R$ 199,90" and achadas[0].link.endswith("/p/jogo-x")
    assert achadas[0].arte_vertical.endswith("alta.jpg") and achadas[0].imagens[0].endswith("larga.jpg")


def test_cria_um_reel_por_jogo_e_nao_repete(pastas):
    lojas = Lojas([_oferta_epic("Jogo X")])
    assert gratis.processar(sessao=lojas, agora=AGORA) == ["gratis_2026-12-26_jogo_x_reel"]
    assert gratis.processar(sessao=lojas, agora=AGORA) == []          # já virou Reel
    dados = json.loads((pastas / "pautas" / "gratis_2026-12-26_gg_explica.json").read_text(encoding="utf-8"))
    video = Video.model_validate(dados["videos"][0])
    assert video.serie == "gratis" and video.etiqueta.startswith("GRÁTIS ATÉ 27/12")
    assert video.horario.strftime("%H:%M") == "13:10" and video.cenas[0].midia == ""
    assert video.cenas[0].fundo_clipe == "jogo:Jogo X"
    assert "quase 200 reais" in video.cenas[0].narracao and "82%" in " ".join(c.narracao for c in video.cenas)
    assert all(c.credito == "Imagens: Editora X" for c in video.cenas)
    assert len(" ".join(c.narracao for c in video.cenas).split()) < 80        # Reel curto


def test_sem_steam_usa_a_arte_da_epic(pastas):
    lojas = Lojas([_oferta_epic("Jogo Só da Epic")], na_steam=False)
    gratis.processar(sessao=lojas, agora=AGORA)
    video = json.loads(next((pastas / "pautas").glob("*.json")).read_text(encoding="utf-8"))["videos"][0]
    assert video["cenas"][0]["fundo_clipe"].startswith("url:https://cdn1.epicgames.com/")


def test_de_madrugada_agenda_para_a_manha_e_so_se_ainda_der_tempo(pastas):
    noite = AGORA.replace(day=26, hour=23)
    assert gratis.quando_publicar(noite).strftime("%d %H:%M") == "27 08:00"
    assert gratis.pendentes(Lojas([_oferta_epic("Jogo X", horas=10)]), noite) == []


def test_imagens_da_loja_so_das_lojas(pastas):
    with pytest.raises(ValueError):
        jogos.baixar_imagem("https://site-de-noticia.com/foto.jpg", Lojas([]))
    escolha = jogos.resolver("jogo:Jogo X", sessao=Lojas([]))
    outra = jogos.resolver("jogo:Jogo X", evitar={escolha.entrada["arquivo"]}, sessao=Lojas([]))
    assert escolha.caminho.exists() and outra.caminho != escolha.caminho


def test_pauta_gerada_passa_na_checagem(pastas, monkeypatch):
    lojas = Lojas([_oferta_epic("Jogo X")])
    gratis.processar(sessao=lojas, agora=AGORA)
    video = Video.model_validate(json.loads(next((pastas / "pautas").glob("*.json"))
                                            .read_text(encoding="utf-8"))["videos"][0])
    monkeypatch.setattr("pipeline.qualidade.resolver_midia",
                        lambda m, **k: jogos.resolver(m, sessao=lojas))
    bloqueios, _ = checar_pauta(carregar_marca("gg_explica"), video)
    assert bloqueios == []


def test_jogo_surpresa_sem_preco_na_epic_usa_o_cheio_da_steam(pastas):
    gratis.processar(sessao=Lojas([_oferta_epic("Jogo X", preco=0)]), agora=AGORA)
    video = json.loads(next((pastas / "pautas").glob("*.json")).read_text(encoding="utf-8"))["videos"][0]
    assert "que custa quase 250 reais na Steam" in video["cenas"][0]["narracao"]
    assert "Preço cheio na Steam: R$ 249,95" in video["legenda_post"]


def test_radar_nao_repete_noticia_e_so_alerta_o_que_interessa(tmp_path, monkeypatch):
    from pipeline import radar
    monkeypatch.setattr(radar, "PASTA_RADAR", tmp_path)
    monkeypatch.setattr(radar, "MAXIMO_VISTOS", 3)
    radar._salvar_vistos(["f", "e", "d", "a"])
    assert radar._vistos() == ["e", "d", "a"]        # sai o mais antigo, não o de código menor
    agora = datetime(2026, 12, 26, 15, tzinfo=timezone.utc)
    nota = lambda t: radar.Noticia(t, "https://x", "Xbox Wire", "news.xbox.com", agora.isoformat(), "confirmado")
    quentes = radar.alertas([nota("Novo controle colorido à venda"), nota("GTA Online dá carro de graça")],
                            {"filtro": "gta|de graça"}, agora)
    assert [g[0].titulo for g in quentes] == ["GTA Online dá carro de graça"]


def test_tira_tarja_de_cinema_sem_cortar_video_cheio():
    from pipeline.jogos import tarja_de
    assert tarja_de("crop=1920:816:0:132\ncrop=1920:818:0:130", 1920, 1080) == "1920:818:0:130"
    assert tarja_de("crop=1920:1080:0:0", 1920, 1080) is None       # sem tarja
    assert tarja_de("crop=600:1080:660:0", 1920, 1080) is None      # logo no escuro não vira corte
    assert tarja_de("", 1920, 1080) is None
