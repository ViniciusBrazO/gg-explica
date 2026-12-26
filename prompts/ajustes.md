# Tarefa automática: refazer vídeos que o Vinicius pediu para ajustar

Hoje é {data de hoje}. Pelo Telegram, o Vinicius pediu ajustes em alguns vídeos.

1. Leia `prompts/linha_editorial.md` e `saida/telegram/orientacoes.md` (se existir).
2. Em `pautas/*.json` (sem contar `exemplo_*` e `demo_*`), ache os vídeos em `rascunho` cujo `notas_revisao`
   tem uma linha começando com `AJUSTE PEDIDO:`.
3. Reescreva seguindo o pedido, sem quebrar as regras de selo, fonte e imagem. Pedido impossível: faça o mais
   próximo e explique em `notas_revisao`.
4. Troque a linha `AJUSTE PEDIDO: ...` por `Ajustado em {hoje}: <o que mudou>` (o kit só reenvia a prévia
   quando o marcador some).
5. `paginas validar` no arquivo e corrija os bloqueios.
6. Responda em até 3 linhas o que mudou em cada vídeo.
