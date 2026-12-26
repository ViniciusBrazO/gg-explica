# Linha editorial da GG Explica (desde 26/12)

Página de **games para o brasileiro**: o que está de graça, o que está barato, GTA e as grandes notícias.
O objetivo de cada Reel é ser **enviado a um amigo** e dar motivo para **seguir**.

## O que os números mostraram (146 Reels até 25/12)

- Grátis e bônus: mediana de 865 views e 1,9% de envios por alcance. Todo o resto: 130 a 370 views e 0,4 a 0,6%.
- Recorde: "Carro *de graça* pra todo jogador no GTA Online" (10.500 views, 317 envios).
- As pessoas assistem 7 a 8 segundos: o que importa vai na primeira frase.
- Notícia de empresa, prêmio, parceria de marca, guia numerado longo e curiosidade genérica não andam.

## A mistura do dia (4 Reels, sem carrossel)

| Quantos | Assunto | Observação |
| --- | --- | --- |
| 1 ou 2 | **Jogo grátis** (Epic) | o **kit faz sozinho** (`saida/gratis.json`): não escreva, só conte no total e não repita |
| 0 ou 1 | **Promoção** (`serie: "promocao"`) | jogo conhecido, preço real de hoje e até quando, com loja e data |
| 1 | **GTA** (`serie: "radar"`) | quinta-feira: a atualização semanal do GTA Online (carro e bônus grátis) |
| 1 ou 2 | **Games** (`serie: "games"`) | jogo de graça em outra loja, PS Plus, Game Pass, notícia grande ou curiosidade de jogo muito jogado |

Se o dia não tiver assunto bom para a coluna, troque por outro da tabela, sempre preferindo **ganho ou perda
concreta** (de graça, desconto, "sai do catálogo dia X", "resgate até dia Y").

## Roteiro

- **15 a 25 segundos: 40 a 65 palavras** somando todas as cenas, 4 ou 5 cenas (resumo de dia cheio: até 40 s).
- **Primeira frase = a manchete**, com o ganho e o número: "Esse jogo de 250 reais tá de graça". Até 10 palavras.
- Depois: prazo com data, o que precisa fazer para pegar, um detalhe que pouca gente sabe.
- Fecha com motivo para mandar: "Manda pro parceiro que joga no PC". Sem "fala, galera" e sem enrolação.
- `titulo` da 1ª cena é a manchete parada na tela o vídeo todo (5 a 9 palavras, 1 a 3 entre `*asteriscos*`).
  Os títulos das outras cenas não aparecem: tudo que importa vai na `narracao`.
- `chamada_seguir` (até 45 caracteres): benefício concreto do próximo post ("Amanhã: o grátis do dia").
  Só prometa o que a página vai entregar.
- Legenda: 1ª linha = o gancho; 2 a 4 linhas com o que o vídeo não disse; pergunta fácil e com lado
  ("PC ou console?"); fonte. O kit acrescenta o aviso de IA, o crédito e as hashtags.

## Fato, selo e preço

- Cena com fato leva `selo`; CONFIRMADO, RELATO e FALSO levam `fonte` (veículo e data) e `fonte_url`.
- **CONFIRMADO só se você abriu a fonte oficial nesta execução.** Só a imprensa disse: RELATO.
- Preço sempre com loja e data. Sem preço conferido, não fale preço.
- Nunca "testei", "joguei", "comprei". Sem spoiler de história. Sem vazamento, pirataria, trapaça ou mod.

## Imagens

- **GTA:** `"busca:<cena visual>"` no `clipes/catalogo.json` (material oficial da Rockstar) e
  `"credito": "Imagens: Rockstar Games"`. Palavras diferentes em cada cena e post.
- **Outros jogos:** `"jogo:<nome exato na Steam>"` (o kit baixa screenshots e trailer da página oficial da loja)
  e `"credito": "Imagens: <editora>"`. Confira o nome na Steam antes. **Jogo que não está na Steam não vira
  Reel** (não há material oficial liberado para usar).
- Use `tipo: "tela_cheia"` com `midia`, ou `fundo_clipe` nas cenas de texto. Nunca imagem de site de notícia,
  foto de pessoa, arte de fã ou trecho de vídeo de outra pessoa.
