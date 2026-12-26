"""O Reel do jogo grátis, feito sozinho pelo kit (sem o Claude): leu a loja, montou, agendou.

A cada ciclo o kit pergunta à Epic o que está de graça. Jogo novo vira uma pauta
`pautas/gratis_<dia>_<marca>.json` com um Reel curto: nome, preço, prazo, como pegar e o pedido de
envio. O resto (voz, vídeo, legenda, fila) é o caminho normal. É o formato que mais rendeu na
página (ganho concreto, de graça, com prazo) e tem data certa para voltar: é o motivo para seguir.
"""
from __future__ import annotations

import json
import re
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Callable, Optional

from . import jogos
from .fila import FUSO
from .marca import RAIZ
from .modelos import Pauta

ARQUIVO = RAIZ / "saida" / "gratis.json"
PASTA_PAUTAS = RAIZ / "pautas"
MAXIMO_POR_DIA = 2      # nas festas a Epic troca às 13h: o de ontem de manhã e o novo à tarde
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def _config() -> dict:
    from .radar import config
    return config().get("gratis") or {}


def ligado() -> bool:
    return bool(_config().get("ativo", False))


def _feitas() -> dict:
    return json.loads(ARQUIVO.read_text(encoding="utf-8")) if ARQUIVO.exists() else {}


def quando_publicar(agora: datetime) -> datetime:
    """Agora, se for horário de gente acordada; senão, na próxima manhã."""
    if 7 <= agora.hour < 22:
        return agora.replace(second=0, microsecond=0)
    dia = agora.date() if agora.hour < 7 else agora.date() + timedelta(days=1)
    return datetime.combine(dia, time(8, 0), tzinfo=agora.tzinfo)


def pendentes(sessao=None, agora: Optional[datetime] = None) -> list[jogos.Oferta]:
    """Ofertas que ainda não viraram Reel e que ainda dá tempo de resgatar quando o post sair."""
    agora = agora or datetime.now(FUSO)
    saida = quando_publicar(agora)
    feitas = _feitas()
    hoje = [k for k, v in feitas.items() if v.get("dia") == saida.date().isoformat()]
    if len(hoje) >= MAXIMO_POR_DIA:
        return []
    ofertas = [o for o in jogos.ofertas_epic(sessao, agora.astimezone(timezone.utc))
               if o.id not in feitas and o.fim - saida >= timedelta(hours=3)]
    ofertas.sort(key=lambda o: _centavos(o.preco), reverse=True)       # o mais caro primeiro: é a manchete
    return ofertas[:MAXIMO_POR_DIA - len(hoje)]


def _centavos(preco: str) -> int:
    return int(re.sub(r"\D", "", preco) or 0)


def preco_falado(preco: str) -> str:
    """'R$ 249,95' vira 'quase 250 reais': falado e na legenda do vídeo, o valor exato fica comprido."""
    reais, centavos = divmod(_centavos(preco), 100)
    if centavos >= 90:
        return f"quase {reais + 1} reais"
    return f"{reais} reais" if centavos == 0 else preco


def prazo_falado(fim: datetime) -> str:
    local = fim.astimezone(FUSO)
    hora = f"{local.hour}h" if local.minute == 0 else f"{local.hour}h{local.minute:02d}"
    return f"{DIAS[local.weekday()]}, dia {local.day}, às {hora}"


def prazo_curto(fim: datetime) -> str:
    local = fim.astimezone(FUSO)
    return f"ATÉ {local:%d/%m} ÀS {local.hour}H"


def o_que_e(oferta: jogos.Oferta, steam: Optional[dict] = None) -> str:
    """Uma frase sobre o jogo, escrita pelo Gemini só com a descrição da loja. Sem chave, fica sem."""
    from .gemini import disponivel, gerar_json
    descricao = (steam or {}).get("descricao") or oferta.descricao
    if not disponivel() or not descricao:
        return ""
    try:
        r = gerar_json(
            "Você escreve uma única frase falada, em português do Brasil, de no máximo 16 palavras, dizendo que "
            "tipo de jogo é este, para um Reel. Use só o que está na descrição. Sem adjetivo de propaganda, sem "
            "preço, sem 'grátis', sem travessão. Responda JSON: {\"frase\": \"...\"}",
            f"Jogo: {oferta.nome}\nDescrição da loja: {descricao[:800]}", temperatura=0.4)
        frase = str(r.get("frase", "")).strip()
    except Exception as e:  # noqa: BLE001  (sem a frase o Reel sai igual)
        print(f"  aviso: sem a frase sobre o jogo ({str(e)[:100]})")
        return ""
    return frase if 3 <= len(frase.split()) <= 22 else ""


def montar_video(oferta: jogos.Oferta, saida: datetime, steam: Optional[dict] = None, frase: str = "") -> dict:
    """O Reel em si (dicionário da pauta). Tudo que é fato vem da loja."""
    nome = oferta.nome
    if steam:
        midia, editora = f"jogo:{steam['nome']}", steam["editora"] or oferta.editora
    else:
        midia, editora = "url:" + " ".join(oferta.imagens), oferta.editora
    credito = f"Imagens: {editora or nome}"
    diario = oferta.fim - oferta.inicio <= timedelta(hours=36)
    fonte = f"Epic Games Store, {saida:%d/%m/%Y}"
    fato = {"selo": "confirmado", "fonte": fonte, "fonte_url": oferta.link}

    def cena(tipo: str, titulo: str, narracao: str, **extra) -> dict:
        if tipo in ("texto", "cta"):
            extra = {"texto": narracao, **extra}
        return {"tipo": tipo, "titulo": titulo, "narracao": narracao, "fundo_clipe": midia, "credito": credito,
                **extra}

    preco, onde = (oferta.preco, "Epic") if oferta.preco else ((steam or {}).get("preco_cheio", ""), "Steam")
    custa = f", que custa {preco_falado(preco)} na {onde}," if preco else ""
    cenas = [
        cena("gancho", f"*{nome}* de graça", f"{nome}{custa} está de graça no PC pela Epic.", estilo="manchete", **fato),
        cena("texto", "Prazo", f"Só até {prazo_falado(oferta.fim)}. Pegou, é seu para sempre.", **fato),
    ]
    if frase:
        cenas.append(cena("texto", "O jogo", frase))
    if steam and steam.get("avaliacao") and steam.get("total_avaliacoes", 0) >= 500 and steam["avaliacao"] >= 70:
        cenas.append(cena("texto", "Vale a pena?",
                          f"Na Steam, {steam['avaliacao']}% das avaliações são positivas.",
                          selo="confirmado", fonte=f"Steam, {saida:%d/%m/%Y}", fonte_url=steam["link"]))
    cenas.append(cena("texto", "Como pegar", "Entra na Epic Games Store, faz login e clica em obter."))
    ritmo = "todo dia" if diario else "toda semana"
    cenas.append(cena("cta", "Manda pro *parceiro*",
                      f"Manda pro parceiro que joga no PC. E segue, que {ritmo} tem jogo grátis aqui."))

    legenda = (f"{nome.upper()} DE GRAÇA NO PC! 🎮\n\n"
               f"Jogo grátis na Epic Games Store até {oferta.fim.astimezone(FUSO):%d/%m às %Hh} (Brasília)."
               f"{f' Preço cheio na {onde}: {preco} (em {saida:%d/%m}).' if preco else ''}\n"
               "Como pegar: abra a Epic Games Store (site ou app), entre na sua conta, ache o jogo e toque em "
               "obter. Depois é seu para sempre.\n\n"
               "Manda pro parceiro que joga no PC. Você já pegou?\n\n"
               f"Fonte: {fonte}.")
    slug = re.sub(r"[^a-z0-9]+", "_", jogos._simples(nome))[:40].strip("_") or "jogo"
    return {"id": f"gratis_{saida:%Y-%m-%d}_{slug}_reel", "serie": "gratis", "status": "rascunho",
            "data": saida.date().isoformat(), "horario": saida.strftime("%H:%M"), "formato": "reel",
            "legenda_post": legenda, "hashtags": ["#jogosgratis", "#epicgames"],
            "etiqueta": f"GRÁTIS {prazo_curto(oferta.fim)}",
            "chamada_seguir": f"Jogo grátis aqui {ritmo}", "cenas": cenas,
            "capa_midia": f"url:{oferta.arte_vertical}" if oferta.arte_vertical else ""}


def processar(marca_id: str = "gg_explica", sessao=None, agora: Optional[datetime] = None,
              mostrar: Callable[[str], None] = print) -> list[str]:
    """Cria a pauta do Reel de cada jogo grátis novo. Devolve os ids criados."""
    agora = agora or datetime.now(FUSO)
    saida = quando_publicar(agora)
    criados = []
    for oferta in pendentes(sessao, agora):
        try:
            steam = jogos.dados_da_steam(oferta.nome, sessao)
        except Exception as e:  # noqa: BLE001   (sem Steam, vai com a arte da Epic)
            mostrar(f"grátis: Steam não respondeu ({str(e)[:100]})")
            steam = None
        if steam and not jogos.material_do_jogo(steam["nome"], sessao):
            steam = None
        video = montar_video(oferta, saida, steam, o_que_e(oferta, steam))
        arq = PASTA_PAUTAS / f"gratis_{saida:%Y-%m-%d}_{marca_id}.json"
        dados = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {
            "marca": marca_id, "semana": f"{saida:%Y}-W{saida.isocalendar()[1]:02d}", "videos": []}
        dados["videos"] = [v for v in dados["videos"] if v["id"] != video["id"]] + [video]
        Pauta.model_validate(dados)          # erro de formato aparece aqui, não na hora de montar o vídeo
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
        feitas = _feitas()
        limite = (date.today() - timedelta(days=60)).isoformat()
        feitas = {k: v for k, v in feitas.items() if v.get("dia", "") >= limite}
        feitas[oferta.id] = {"nome": oferta.nome, "dia": saida.date().isoformat(), "video": video["id"],
                             "fim": oferta.fim.isoformat()}
        ARQUIVO.parent.mkdir(parents=True, exist_ok=True)
        ARQUIVO.write_text(json.dumps(feitas, ensure_ascii=False, indent=2), encoding="utf-8")
        mostrar(f"grátis: {oferta.nome} ({oferta.preco or 'preço não informado'}) para {saida:%d/%m %H:%M}")
        criados.append(video["id"])
    return criados
