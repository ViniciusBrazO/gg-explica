"""Monta o Reel do jogo grátis de agora só para conferir (nada entra na fila nem no repositório).

Saída em saida/amostras_voz/ (o workflow publica no ramo amostras-voz): o vídeo leve, a capa e uma
folha com um quadro a cada 2 s.
"""
import json
import shutil
import subprocess
from datetime import datetime

from pipeline import gratis, jogos
from pipeline.carrossel import capa_do_reel
from pipeline.fila import FUSO
from pipeline.marca import RAIZ, carregar_marca
from pipeline.modelos import Video
from pipeline.montagem import renderizar_video
from pipeline.producao import midia_da_capa
from pipeline.qualidade import checar_pauta

saida = RAIZ / "saida" / "amostras_voz"
saida.mkdir(parents=True, exist_ok=True)
marca = carregar_marca("gg_explica")
bruto = jogos._json(jogos.EPIC_GRATIS, {"locale": "pt-BR", "country": "BR", "allowCountries": "BR"})
for e in bruto["data"]["Catalog"]["searchStore"]["elements"]:
    total = (e.get("price") or {}).get("totalPrice") or {}
    promos = e.get("promotions") or {}
    print("epic:", e.get("title"), "|", e.get("offerType"), "|", total.get("originalPrice"), total.get("discountPrice"),
          "|", [(p.get("startDate"), p.get("endDate"), (p.get("discountSetting") or {}).get("discountPercentage"))
                for chave in ("promotionalOffers", "upcomingPromotionalOffers") for b in promos.get(chave) or []
                for p in b.get("promotionalOffers", [])])
for e in bruto["data"]["Catalog"]["searchStore"]["elements"]:
    print("detalhe:", json.dumps({k: e.get(k) for k in ("title", "id", "description", "seller", "productSlug",
          "urlSlug", "offerMappings", "catalogNs", "keyImages", "price")}, ensure_ascii=False)[:1800])
try:
    s = jogos.dados_da_steam("DEATHLOOP")
    print("steam:", json.dumps(s, ensure_ascii=False)[:1500])
    d = jogos._json(jogos.STEAM_DETALHES, {"appids": s["appid"], "cc": "br", "l": "portuguese"})[str(s["appid"])]["data"]
    print("steam preco:", json.dumps(d.get("price_overview"), ensure_ascii=False))
    print("steam filmes:", json.dumps((d.get("movies") or [])[:1], ensure_ascii=False)[:900])
except Exception as e:  # noqa: BLE001
    print("steam erro:", repr(e))
ofertas = jogos.ofertas_epic()
print(json.dumps([{"nome": o.nome, "preco": o.preco, "fim": o.fim.isoformat(), "link": o.link,
                   "editora": o.editora, "imagens": len(o.imagens), "capa": bool(o.arte_vertical)}
                  for o in ofertas], ensure_ascii=False, indent=2))
oferta = max(ofertas, key=lambda o: gratis._centavos(o.preco))
steam = jogos.dados_da_steam(oferta.nome)
print("steam:", json.dumps(steam, ensure_ascii=False)[:900] if steam else None)
material = jogos.material_do_jogo(steam["nome"]) if steam else None
print("material:", material and {"imagens": len(material["imagens"]), "trailer": material["trailer"]})
quando = gratis.quando_publicar(datetime.now(FUSO))
video = Video.model_validate(gratis.montar_video(oferta, quando, steam if material else None,
                                                 gratis.o_que_e(oferta)))
print("narração:", " | ".join(c.narracao for c in video.cenas))
print("checagem:", checar_pauta(marca, video))
info = renderizar_video(marca, video, saida / "tmp", registrar_clipes=False)
final = saida / "tmp" / info["video"]
shutil.copy2(final.with_name(final.stem + "_tg.mp4"), saida / "previa_gratis.mp4")
capa_do_reel(marca, video, midia_da_capa(video, info.get("midia_capa")), saida / "previa_capa.jpg", "grade")
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(final), "-vf",
                "fps=1/2,scale=270:-2,tile=6x3:padding=6", "-frames:v", "1", "-q:v", "3",
                str(saida / "previa_folha.jpg")], check=True)
shutil.rmtree(saida / "tmp", ignore_errors=True)
print(json.dumps({k: info[k] for k in ("duracao_s", "cenas", "palavras", "voz")}, ensure_ascii=False))
