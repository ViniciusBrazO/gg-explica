"""Material oficial de outros jogos, direto das lojas (Steam e Epic), e as ofertas grátis da Epic.

Só as APIs públicas das próprias lojas (JSON), sem raspar página. A imagem e o trailer são o material
de divulgação oficial de cada jogo: entram em corte curto, com narração por cima e crédito. Os
arquivos ficam em saida/cache/jogos (cache das rodadas), nunca no repositório.

Nas pautas:
- `"midia": "jogo:Deathloop"`: screenshots e trechos do trailer oficial da página do jogo na Steam;
- `"midia": "url:https://... https://..."`: imagens oficiais da loja, por link.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import requests

from .marca import RAIZ

PASTA = RAIZ / "saida" / "cache" / "jogos"
PREFIXOS = ("jogo:", "url:")
# só material servido pelas próprias lojas
DOMINIOS = ("epicgames.com", "unrealengine.com", "steamstatic.com", "steampowered.com")
EPIC_GRATIS = "https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions"
STEAM_BUSCA = "https://store.steampowered.com/api/storesearch/"
STEAM_DETALHES = "https://store.steampowered.com/api/appdetails"
STEAM_AVALIACOES = "https://store.steampowered.com/appreviews/{}"
CABECALHO = {"User-Agent": "paginas-nicho (+https://github.com/ViniciusBrazO/gg-explica)"}
TAMANHO_MAXIMO = 20 * 1024 * 1024
SEGUNDOS_TRAILER, PULAR_ABERTURA, SEGUNDOS_TRECHO = 34, 24, 3.2
DIAS_DE_PROMOCAO = 16        # grátis por até duas semanas; mais que isso é jogo grátis de sempre


@dataclass
class Oferta:
    id: str
    nome: str
    descricao: str
    preco: str                     # "R$ 199,90" como a loja mostra; vazio se a loja não informar
    inicio: datetime               # UTC
    fim: datetime                  # UTC
    link: str
    editora: str = ""
    imagens: list[str] = field(default_factory=list)
    arte_vertical: str = ""        # arte em pé com o nome do jogo: vira a capa do Reel


def _json(url: str, params: dict, sessao=None) -> dict:
    r = (sessao or requests).get(url, params=params, headers=CABECALHO, timeout=30)
    r.raise_for_status()
    return r.json()


def _simples(texto: str) -> str:
    sem = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", sem).strip()


# ---------------------------------------------------------------- Epic: o que está de graça

def _data(texto: str) -> datetime:
    return datetime.fromisoformat(texto.replace("Z", "+00:00")).astimezone(timezone.utc)


def _link_epic(e: dict) -> str:
    slug = ""
    for lista in (e.get("offerMappings"), (e.get("catalogNs") or {}).get("mappings")):
        if lista:
            slug = lista[0].get("pageSlug", "")
            break
    slug = slug or (e.get("productSlug") or "").removesuffix("/home").strip("[]")
    if not slug:
        return "https://store.epicgames.com/pt-BR/free-games"
    tipo = "bundles" if e.get("offerType") == "BUNDLE" else "p"
    return f"https://store.epicgames.com/pt-BR/{tipo}/{slug}"


def ofertas_epic(sessao=None, agora: Optional[datetime] = None) -> list[Oferta]:
    """Jogos pagos que estão 100% de graça agora na Epic Games Store (preço em reais)."""
    agora = agora or datetime.now(timezone.utc)
    dados = _json(EPIC_GRATIS, {"locale": "pt-BR", "country": "BR", "allowCountries": "BR"}, sessao)
    saida = []
    for e in dados["data"]["Catalog"]["searchStore"]["elements"]:
        promos = (e.get("promotions") or {}).get("promotionalOffers") or []
        janelas = [(_data(p["startDate"]), _data(p["endDate"])) for bloco in promos
                   for p in bloco.get("promotionalOffers", [])
                   if (p.get("discountSetting") or {}).get("discountPercentage") == 0 and p.get("endDate")]
        janelas = [(i, f) for i, f in janelas if i <= agora < f]
        total = (e.get("price") or {}).get("totalPrice") or {}
        nome = (e.get("title") or "").strip()
        if not janelas or not nome or re.search(r"mystery|misterio", _simples(nome)) or e.get("offerType") == "ADD_ON":
            continue
        inicio, fim = janelas[0]
        if fim - inicio > timedelta(days=DIAS_DE_PROMOCAO):
            continue      # "grátis" sem prazo curto não é notícia
        # nos jogos surpresa de fim de ano a Epic informa preço 0: o preço cheio vem da Steam
        preco = (total.get("fmtPrice") or {}).get("originalPrice", "").replace("\xa0", " ").strip() \
            if total.get("originalPrice") else ""
        editora = (e.get("seller") or {}).get("name", "")
        descricao = (e.get("description") or "").strip()
        ordem = ["OfferImageWide", "DieselStoreFrontWide", "featuredMedia", "OfferImageTall",
                 "DieselStoreFrontTall", "Thumbnail"]
        imagens = [k["url"] for k in sorted((k for k in e.get("keyImages", []) if k.get("type") in ordem),
                                             key=lambda k: ordem.index(k["type"])) if k.get("url")]
        saida.append(Oferta(id=f"{e.get('id', nome)}|{inicio:%Y%m%d%H}", nome=nome,
                            descricao="" if _simples(descricao) == _simples(nome) else descricao, preco=preco,
                            inicio=inicio, fim=fim, link=_link_epic(e),
                            editora="" if "test account" in editora.lower() else editora,
                            imagens=list(dict.fromkeys(imagens)),
                            arte_vertical=next((k["url"] for k in e.get("keyImages", [])
                                                if k.get("type") in ("OfferImageTall", "DieselStoreFrontTall")), "")))
    return saida


# ---------------------------------------------------------------- Steam: material oficial do jogo

def achar_na_steam(nome: str, sessao=None) -> Optional[int]:
    """O appid do jogo na Steam, só quando o nome bate (arte de outro jogo seria pior que nenhuma)."""
    alvo = _simples(nome)
    itens = _json(STEAM_BUSCA, {"term": nome, "cc": "br", "l": "portuguese"}, sessao).get("items", [])
    candidatos = [(i, _simples(i.get("name", ""))) for i in itens]
    for i, n in candidatos:
        if n == alvo:
            return int(i["id"])
    for i, n in candidatos:
        if n.startswith(alvo + " ") or (alvo.startswith(n + " ") and len(n) > 5):
            if not re.search(r"\b(soundtrack|demo|dlc|pack|trilha|season pass)\b", n):
                return int(i["id"])
    return None


def dados_da_steam(nome: str, sessao=None) -> Optional[dict]:
    """{appid, nome, editora, screenshots, trailer, avaliacao (% positivas), total_avaliacoes, link}."""
    appid = achar_na_steam(nome, sessao)
    if not appid:
        return None
    bruto = _json(STEAM_DETALHES, {"appids": appid, "cc": "br", "l": "portuguese"}, sessao).get(str(appid), {})
    if not bruto.get("success"):
        return None
    d = bruto["data"]
    trailer = ""
    for m in d.get("movies") or []:
        mp4 = m.get("mp4") or {}
        trailer = mp4.get("max") or mp4.get("480") or m.get("hls_h264") or ""
        if trailer:
            break
    preco = d.get("price_overview") or {}
    info = {"appid": appid, "nome": d.get("name", nome), "descricao": d.get("short_description", ""),
            "preco_cheio": (preco.get("initial_formatted") or preco.get("final_formatted") or "")
            if preco.get("currency") == "BRL" else "",
            "editora": (d.get("publishers") or d.get("developers") or [""])[0],
            "screenshots": [s["path_full"] for s in d.get("screenshots") or [] if s.get("path_full")][:10],
            "trailer": trailer, "avaliacao": None, "total_avaliacoes": 0,
            "link": f"https://store.steampowered.com/app/{appid}/"}
    try:
        q = _json(STEAM_AVALIACOES.format(appid), {"json": 1, "language": "all", "purchase_type": "all",
                                                   "num_per_page": 0}, sessao).get("query_summary", {})
        if q.get("total_reviews"):
            info["total_avaliacoes"] = q["total_reviews"]
            info["avaliacao"] = round(100 * q["total_positive"] / q["total_reviews"])
    except (requests.RequestException, ValueError, KeyError):
        pass
    return info


# ---------------------------------------------------------------- arquivos

def _permitido(url: str) -> bool:
    u = urlparse(url)
    return u.scheme == "https" and any(u.hostname == d or (u.hostname or "").endswith("." + d) for d in DOMINIOS)


def baixar_imagem(url: str, sessao=None) -> Path:
    if not _permitido(url):
        raise ValueError(f"imagem fora das lojas oficiais: {url}")
    ext = Path(urlparse(url).path).suffix.lower()
    base = PASTA / "img" / hashlib.sha1(url.encode()).hexdigest()[:16]
    for e in (".jpg", ".png", ".webp"):
        if base.with_suffix(e).exists():
            return base.with_suffix(e)
    r = (sessao or requests).get(url, headers=CABECALHO, timeout=60)
    r.raise_for_status()
    tipo = r.headers.get("Content-Type", "").split(";")[0].strip()
    ext = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}.get(tipo) or ext
    if ext not in (".jpg", ".png", ".webp") or len(r.content) > TAMANHO_MAXIMO:
        raise ValueError(f"o link não é uma imagem aceitável ({tipo or 'sem tipo'})")
    destino = base.with_suffix(ext)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(r.content)
    return destino


def baixar_trailer(url: str) -> Optional[Path]:
    """Um pedaço do miolo do trailer oficial (sem som). O começo (logos e classificação) fica de fora;
    em trailer curto demais para isso, pega a partir dos 4 s."""
    if not _permitido(url):
        return None
    destino = PASTA / "trailer" / f"{hashlib.sha1(url.encode()).hexdigest()[:16]}_{PULAR_ABERTURA}c.mp4"
    if destino.exists():
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    parcial = destino.with_name(destino.stem + "_parcial.mp4")
    for pular in (PULAR_ABERTURA, 4):
        try:
            subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(pular),
                            "-i", url, "-t", str(SEGUNDOS_TRAILER), "-an", "-vf", "scale=-2:'min(1080,ih)'",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                            str(parcial)], check=True, timeout=240)
            if _duracao(parcial) >= 3 * SEGUNDOS_TRECHO:
                _tirar_tarjas(parcial)
                parcial.replace(destino)
                return destino
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, KeyError, ValueError) as e:
            print(f"  aviso: trailer não baixou a partir de {pular}s ({str(e)[:120]})")
        parcial.unlink(missing_ok=True)
    return None


def tarja_de(saida_do_cropdetect: str, largura: int, altura: int) -> Optional[str]:
    """"w:h:x:y" para tirar as tarjas pretas de cima e de baixo, ou None. O último valor do cropdetect é a
    maior área vista no vídeo todo; só vale corte horizontal (largura inteira) e que sobre 65% ou mais."""
    achados = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", saida_do_cropdetect)
    if not achados:
        return None
    w, h, x, y = (int(v) for v in achados[-1])
    if w < 0.97 * largura or not 0.65 * altura <= h <= 0.95 * altura:
        return None
    return f"{w}:{h}:{x}:{y}"


def _tirar_tarjas(arquivo: Path) -> None:
    """Trailer em formato de cinema vem com tarja preta: em pé, na tela do celular, sobra preto."""
    from . import sonda
    try:
        dim = sonda.video(arquivo)
        r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(arquivo), "-vf",
                            "cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"],
                           capture_output=True, text=True, timeout=120)
        corte = tarja_de(r.stderr, int(dim["width"]), int(dim["height"]))
        if not corte:
            return
        novo = arquivo.with_name(arquivo.stem + "_semtarja.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", str(arquivo),
                        "-vf", f"crop={corte}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", str(novo)], check=True, timeout=180)
        novo.replace(arquivo)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, RuntimeError, KeyError) as e:
        print(f"  aviso: não deu para tirar as tarjas do trailer ({str(e)[:120]})")


def _duracao(arquivo: Path) -> float:
    from .sonda import sondar
    return float(sondar(arquivo)["format"]["duration"])


def material_do_jogo(nome: str, sessao=None) -> Optional[dict]:
    """Baixa (uma vez) screenshots e trailer do jogo e devolve {imagens, trailer, editora}."""
    pasta = PASTA / (_simples(nome).replace(" ", "_")[:60] or "jogo")
    manifesto = pasta / "material3.json"
    if manifesto.exists():
        m = json.loads(manifesto.read_text(encoding="utf-8"))
        if all((RAIZ / x).exists() for x in m["imagens"]) and (not m["trailer"] or (RAIZ / m["trailer"]).exists()):
            return m
    try:
        info = dados_da_steam(nome, sessao)
    except (requests.RequestException, ValueError, KeyError) as e:
        print(f"  aviso: Steam não respondeu para '{nome}' ({str(e)[:120]})")
        return None
    if not info:
        return None
    imagens = []
    for url in info["screenshots"][:8]:
        try:
            imagens.append(baixar_imagem(url, sessao).relative_to(RAIZ).as_posix())
        except (requests.RequestException, ValueError, OSError):
            continue
    if not imagens:
        return None
    trailer = baixar_trailer(info["trailer"]) if info["trailer"] else None
    m = {"imagens": imagens, "trailer": trailer.relative_to(RAIZ).as_posix() if trailer else "",
         "editora": info["editora"]}
    pasta.mkdir(parents=True, exist_ok=True)
    manifesto.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
    return m


# ---------------------------------------------------------------- "jogo:..." e "url:..." nas cenas

def resolver(midia: str, evitar: Optional[set] = None, semente: str = "", preferir_video: bool = False,
             sessao=None):
    """A imagem ou o trecho de uma cena. Evita o que o post (e os vizinhos) já usaram."""
    from .catalogo import Escolha, chave_uso
    evitar = evitar or set()
    prefixo, valor = midia.split(":", 1)

    def sorte(chave: str) -> str:
        return hashlib.sha1(f"{semente}|{chave}".encode()).hexdigest()

    if prefixo == "url":
        urls = sorted(valor.split(), key=sorte)
        reserva = None
        for url in urls:
            try:
                arq = baixar_imagem(url, sessao)
            except (requests.RequestException, ValueError, OSError):
                continue
            rel = arq.relative_to(RAIZ).as_posix()
            escolha = Escolha(arq, 0.0, None, {"arquivo": rel})
            if rel not in evitar:
                return escolha
            reserva = reserva or escolha
        return reserva
    material = material_do_jogo(valor.strip(), sessao)
    if not material:
        return None
    candidatos = [Escolha(RAIZ / x, 0.0, None, {"arquivo": x}) for x in material["imagens"]]
    if material["trailer"] and preferir_video:
        dur = _duracao(RAIZ / material["trailer"])
        ini = 0.1
        while ini + SEGUNDOS_TRECHO < dur:
            candidatos.append(Escolha(RAIZ / material["trailer"], round(ini, 1), round(ini + SEGUNDOS_TRECHO, 1),
                                      {"arquivo": material["trailer"]}))
            ini += SEGUNDOS_TRECHO
    # mistura trechos do trailer e screenshots (limpos, sem cartela), sem repetir o que já saiu
    candidatos.sort(key=lambda c: (chave_uso(c) in evitar, sorte(chave_uso(c))))
    return candidatos[0] if candidatos else None
