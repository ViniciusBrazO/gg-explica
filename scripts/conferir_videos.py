"""Confere os Reels guardados no cache: a imagem vai até o fim do áudio? (tarefa `amostra`)"""
from datetime import datetime
from pathlib import Path

from pipeline.marca import RAIZ
from pipeline.sonda import duracao, duracao_da_imagem

videos = sorted((RAIZ / "saida" / "videos" / "gg_explica").glob("*.mp4"), key=lambda p: p.stat().st_mtime)
for v in videos:
    if v.stem.endswith("_tg"):
        continue
    try:
        total, imagem = duracao(v), duracao_da_imagem(v)
    except RuntimeError as e:
        print(f"ERRO {v.name}: {e}")
        continue
    marca = "CORTADO" if imagem < total - 0.6 else "ok"
    quando = datetime.fromtimestamp(v.stat().st_mtime).strftime("%d/%m %H:%M")
    print(f"{marca:8} imagem {imagem:5.1f}s de {total:5.1f}s  {quando}  {v.name}")
