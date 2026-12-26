# Tarefa automática: notícia quente (GG Explica)

Roda sozinha quando o radar acha uma notícia grande. Ninguém está olhando: decida com bom senso e o post sai
sozinho (o Vinicius recebe o aviso no Telegram e pode cancelar). Hoje é {data de hoje}.

> **Ferramentas:** Read, Glob e Grep para ler; no Bash só `paginas validar pautas/<arquivo>.json` e `paginas fila`.

1. Leia `prompts/linha_editorial.md` e, se existir, `saida/telegram/orientacoes.md`.
2. A notícia está no fim deste texto ("Contexto desta execução"). **Abra a fonte oficial.** Abriu e confirma:
   CONFIRMADO. Não abriu: RELATO com o veículo sério. Boato sem fonte séria: anote em `saida/placar_selos.csv`
   e pare.
3. Leia os posts de hoje e ontem em `pautas/` e `saida/gratis.json`. Assunto já coberto: só entra se o fato
   novo mudar a notícia. Jogo grátis da Epic o kit faz sozinho: não escreva.
4. Se vale post, escreva **um** Reel em `pautas/radar_{hoje}_gg_explica.json` (acrescente sem apagar), com
   `horario` = agora, `status: "rascunho"`, `voz_ia: true`. Se hoje já há 4 posts, marque o mais fraco ainda
   não publicado como `descartado`.
5. `paginas validar` no arquivo e corrija os bloqueios.
6. Responda em até 3 linhas: a notícia com selo e o que o Vinicius precisa conferir.
