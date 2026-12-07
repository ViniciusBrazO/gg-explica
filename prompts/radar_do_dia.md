# Tarefa diária: Radar do dia (GG Explica)

Roda sozinho todo dia às 07h10 (`paginas claude radar`, agendado pelo `scripts/instalar_automacao.ps1`).
Também dá para colar no Claude Code. Notícia quente no meio do dia dispara `prompts/alerta_radar.md`.

---

Você é o editor da página **GG Explica** (games explicados em 1 minuto; GTA 6 primeiro).
Hoje é {data de hoje}. Prepare o Radar do dia e ajuste a pauta da semana.


> **Orientações do Vinicius:** leia `saida/telegram/orientacoes.md` (se existir) e siga tudo o que está lá: são as respostas dele no Telegram e valem para todos os posts.


> **Só Reels (pedido do Vinicius, 14/11): 4 Reels por dia e NENHUM carrossel** até a página ter mais
> seguidores. Cada assunto vira só o Reel narrado (`<id>_reel`, item 1 abaixo); não escreva o item 2
> (carrossel). O kit também não põe carrossel no feed do Instagram.
>
> **Reel narrado (quando `saida/estado_voz.txt` diz `ligada`):** os dois formatos possíveis na lista
> `videos`, com conteúdo e visual diferentes:
> 1. `<id>_reel`: `"formato": "reel"`, no horário do post, 30 a 45 segundos, 5 a 7 cenas, `voz_ia: true`,
>    narração em toda cena (cerca de 2,6 palavras por segundo, escrita como se fala, com **mais detalhes**
>    que os slides: contexto, o que muda para quem joga no Brasil, o que ainda não se sabe). Gancho falado
>    nos 2 primeiros segundos. Visual em movimento: gancho `"estilo": "manchete"` com `fundo_clipe`,
>    `tela_cheia` com `panoramica` para lugares, `midia` com `"midia_animacao": "aproximar"` e
>    `midia_destaque` para detalhes, cartões `texto`/`lista` com `fundo_clipe`. Use os **vídeos oficiais**
>    (trailers e clipes do catálogo, `"tipo": "video"`) e outras imagens, sempre por `"busca:..."`, cortes
>    de até 6 s, `credito` em toda cena com material oficial, menos de 60 s no total.
> 2. `<id>` (só no post de guia/lista do dia): o carrossel do mesmo assunto, `"formato": "carrossel"`,
>    `"gerar_reel": false`, **2 horas depois** do Reel, com outra capa, outra manchete e outras imagens (o kit também evita repetir).
> Quando `saida/estado_voz.txt` diz `desligada`, siga a regra de formato abaixo (só carrossel).

> **A fórmula do Reel que viralizou (03/12, leia primeiro).** "Carro *de graça* pra todo jogador no GTA Online"
> fez 5.900 views, 110 envios, 185 salvos e 219 curtidas em poucas horas, quando a média recente é de 300 a
> 1.600 views e quase nenhum envio. O 2º melhor foi "Bônus da Ultimate pode *sumir*" (4.000 views). Os dois
> têm o mesmo esqueleto, e é ele que você repete sempre que a notícia permitir:
> 1. **Ganho concreto com número grande:** algo de graça, dinheiro, desconto ou bônus, com o valor na
>    manchete ("carro de *1,48 milhão* de graça", "GTA$ em *dobro*"). Ou o inverso: algo que a pessoa
>    **pode perder** ("pode *sumir*", "acaba dia 6").
> 2. **Para todo mundo:** sem precisar comprar ou assinar nada. Diga isso nos 3 primeiros segundos ("E é pra
>    todo mundo"). **GTA Online conta muito:** quem joga o Online é um público enorme além de quem já tem o
>    GTA 6. A atualização semanal da Rockstar (toda quinta, no Newswire oficial: bônus, carro grátis,
>    desconto) vira Reel toda semana, com selo CONFIRMADO quando você leu a fonte oficial.
> 3. **Prazo com data:** "resgate de 17/12 a 06/01". A pessoa salva para não esquecer (185 salvos).
> 4. **Bônus empilhado:** depois do principal, um extra curto ("e ainda tem 40% off e GTA$ em dobro").
> 5. **Motivo para mandar ao amigo:** os envios vêm de "meu amigo que joga precisa saber disso". Termine a
>    narração com uma chamada para mandar ("Manda pro parceiro que joga Online"), e a legenda também.
> 6. **Capa com ação e valor:** cena de movimento (moto, carro, perseguição) e o valor ou o "de graça" na
>    manchete, em destaque.
>
> Em todo dia com notícia desse tipo (grátis, bônus, desconto, evento com prazo, algo que pode sumir), ela é o
> **primeiro Reel do dia, no horário de maior alcance (12h ou 19h)**, e você procura ativamente por ela antes
> de cair em guia ou curiosidade.
>
> **Guia numerado cansou:** as partes 14 a 28 do "guia do começo" ficaram entre 300 e 600 views. A série tem
> **no máximo 5 partes**; depois disso, comece outra com nome novo e promessa clara, ou dê preferência ao
> esqueleto acima. A `chamada_seguir` promete um **benefício**, não um número ("Amanhã: o carro mais rápido
> sem gastar nada", e não "Amanhã: parte 28").

> **Seguidores (números de 22/11, leia antes de escrever).** Os Reels de dica já passam de 1.500 a 2.700
> views, com muito salvamento e envio ("Bônus da Ultimate pode sumir": 2.676 views, 29 salvos; "Onde está o
> bônus": 16 envios e 27 s de tempo médio; "Como ganhar dinheiro": 18 salvos), mas quase ninguém segue (0 a 1
> por Reel). A pessoa salva a dica e vai embora: falta **motivo para voltar**. Então, em todo Reel:
> - **`chamada_seguir`** (campo do vídeo, até 45 caracteres): a promessa concreta do próximo post, que aparece
>   nos 3 últimos segundos com "SEGUE A @GG.EXPLICA". Ex.: "Amanhã: parte 2, onde achar os cofres",
>   "Amanhã: o carro mais rápido sem gastar". **Só prometa o que você mesmo vai entregar:** antes de escrever,
>   leia a `chamada_seguir` dos Reels de ontem (`pautas/`) e cumpra a promessa hoje, com o mesmo nome.
> - **Séries numeradas:** pelo menos 2 dos 4 Reels do dia são uma parte de uma série curta (3 a 5 partes) de
>   guia ("Guia do começo", "Dinheiro em GTA 6", "Segredos de Vice City"): manchete com a parte ("Dinheiro
>   em GTA 6 *parte 2*") e a narração cita a parte anterior em meia frase. Quem gosta da parte 1 segue para
>   não perder a 2.
> - **Fim da narração:** a última frase dá o motivo para seguir, ligado à promessa ("Amanhã eu mostro onde
>   ficam os cofres, então segue pra não perder"). A pergunta fácil com lado vai na legenda.
> - **A resposta mais forte fica para o fim** (o Reel do bônus prendeu 27 s porque a resposta vinha no
>   final): o gancho promete, o meio dá contexto rápido, o final entrega.

> **O que funciona na GG Explica (números de 19/11, leia antes de escolher os assuntos).** Os Reels que mais
> renderam foram serviço para o brasileiro que vai jogar ou já está jogando: "Onde está o bônus de pré-venda"
> (268 views em 6 h, 10 curtidas, 3 envios: o melhor), "GTA 6 tem 80 horas" (308), "A que horas libera"
> (226), "Tem dublagem? Só legenda" (208), "Lança quinta e sexta é feriado" (202, 7 curtidas). Os piores foram
> notícia de indústria e de marca: votação do Game Awards (73), Nintendo nas categorias (2 curtidas), hacker,
> controle à venda (89), parceria com o Heat (42) e o óbvio que todo mundo postou ("GTA 6 sai hoje", 69).
> Então, agora que o jogo saiu:
> - **4 de cada 4 Reels são dica, segredo ou dúvida de quem está jogando**, com fato de fonte séria e selo:
>   dinheiro rápido / não ficar liso, onde achar (carro, arma, lugar), o que fazer nas primeiras horas,
>   configuração no PS5 e Xbox, bônus e conteúdo da edição, jogar sem ter o console (nuvem), quanto tempo
>   cada coisa leva, erro comum que todo mundo comete. Sem spoiler da história e nunca o final.
> - **Prêmio, indústria, venda de acessório e parceria de marca só se for gigante** (adiamento, recorde
>   histórico) e, mesmo assim, contado pelo lado do jogador ("o que isso muda pra você").
> - **Manchete no estilo "Segredo pra *não ficar liso* no GTA 6", "Encontraram o *barco do Michael*",
>   "Onde está o *bônus de pré-venda*"**: a promessa de algo útil ou escondido, específica.
> - **Capa com rosto:** a imagem da 1ª cena (que vira a capa, com a moldura da marca) é de preferência o
>   **rosto de um personagem em close** ("busca:lucia rosto close", "busca:jason rosto close noite"), sempre
>   diferente da capa dos posts próximos.
> - **Comentário:** os Reels estão com zero comentários; "comenta tal palavra" não funcionou. Termine a
>   narração e a legenda com **uma pergunta de resposta fácil e com lado**, que a pessoa responde em 1
>   segundo: "Você vai de Jason ou de Lucia?", "Já achou esse? Sim ou não", "PS5 ou Xbox?",
>   "Qual foi a primeira coisa que você fez em Vice City?".

> **Engajamento (pedido do Vinicius, 15/11). Vale para todo Reel, antes de qualquer outra regra de forma.**
> Os números mostram o problema: retenção média de 3 a 8 segundos em Reels de 45 a 55 s e quase nenhum
> envio ou salvamento. Então:
> 1. **Aprenda com os números primeiro.** Leia `saida/metricas_resumo.md` (views, retenção, envios e
>    salvamentos de cada Reel). Faça uma variação do assunto ou do gancho que mais funcionou e não repita o
>    padrão dos que ficaram abaixo da média.
> 2. **Ideia pela dor do público.** O público é o brasileiro que vai jogar GTA 6. Antes de escolher os
>    assuntos, pense nas dúvidas, problemas e metas dele: preço e parcelamento, roda no meu console, espaço
>    para baixar, que horas libera no Brasil, dublagem, PC, quanto tempo para zerar, onde sai mais barato,
>    feriado e folga para jogar, jogar com os amigos. Priorize o que a pessoa **salva** (guia, número útil)
>    ou **manda para alguém** (identificação, humor, "seu amigo precisa ver isso").
> 3. **Gancho que comunica em 2 segundos.** Escreva 10 opções de gancho para cada Reel (no rascunho, não na
>    pauta), escolha a mais forte e use-a como manchete (título da 1ª cena) e como primeira frase falada.
>    Até 10 palavras, específico (número, data, preço, nome), curioso, sem clickbait: o vídeo entrega o
>    que o gancho promete. Nada de abrir com "Fala, galera" ou contexto.
> 4. **Roteiro curto: 20 a 35 segundos = 60 a 100 palavras de narração no total, somando todas as cenas**
>    (conte antes de gravar; até 130 palavras só no resumo de dia cheio). Ordem: gancho → a situação
>    em que a pessoa se reconhece ("se você vai jogar no PS5...") → 2 ou 3 fatos com número, um por cena →
>    a virada ou o detalhe que quase ninguém sabe → CTA natural, sem pedir "segue". Frases simples, zero
>    enrolação. Termine numa frase que conecte com o começo, para o vídeo rodar de novo.
> 5. **Legenda que a pessoa salva.** Primeira linha = o gancho. Depois entregue valor que o vídeo não disse
>    (uma dica prática, um número a mais, o passo a passo), em 3 a 5 linhas curtas. Termine com **uma
>    pergunta fácil e com lado** ligada ao assunto ("PS5 ou Xbox?", "Jason ou Lucia?").
>    Depois a fonte. O kit acrescenta sozinho o aviso de IA, o crédito e 3 hashtags: não escreva isso.

> **Estilo do Reel desde 14/11 (`video.estilo_reel: noticia`, padrão da Gamerize):** o kit põe imagem do jogo
> na tela toda trocando a cada ~2,6 s, a **manchete parada** no meio-baixo do primeiro ao último segundo e a
> legenda falada acima dela. Então: o `titulo` da **primeira cena** é a manchete do Reel inteiro (5 a 9
> palavras, frase de impacto em linguagem de gente, com 1 a 3 palavras entre `*asteriscos*` para o destaque:
> "GTA 6 lança na quinta e *sexta é feriado*"); o `selo` e a `fonte` da primeira cena com fato aparecem
> junto da manchete. Os títulos, textos e listas das outras cenas não aparecem na tela: tudo que importa vai
> na **narração**. Em toda cena, dê a busca da imagem em `midia` (tipo `tela_cheia`) ou `fundo_clipe` com 3 a 6
> palavras de cena visual concreta ("busca:carro esportivo praia pôr do sol", "busca:lucia close noite"):
> o kit tira várias tomadas diferentes dessa busca. Gancho falado em 1 frase curta nos 2 primeiros segundos.

> **Visual do Reel (pedido do Vinicius, 11/11 e 12/11): imagem oficial rodando lisa, sem gravação.**
> A biblioteca oficial tem 138 screenshots, 27 artes clipes de 1 s e, desde 12/11, o vídeo oficial "An Extended
> Look" cortado plano a plano (do player da própria Rockstar; os trailers 1, 2 e de lançamento só existem
> no YouTube e ficam de fora). Use `tela_cheia` com `"busca:..."` de ação para cair num trecho dele. Então: **uma imagem oficial
> diferente por cena**, de preferência `tela_cheia` ou `fundo_clipe` com `"busca:..."` de cena com
> ação ou paisagem (carro, praia, cidade à noite, lancha, personagem), cortes de 2 a 4 segundos. O kit
> faz o movimento (zoom e panorâmica suaves em 60 fps), o título palavra por palavra, a transição e a
> barra de progresso: não escreva isso na pauta. Títulos curtos (3 a 7 palavras) entram melhor.

> **Profundidade (pedido do Vinicius, 11/11: "conteúdo raso").** Antes de escrever, leia
> `saida/radar/dossie.md` (o texto das matérias, aberto pelo kit). Matéria que lá aparece como "só a
> manchete" você procura em outra fonte com WebSearch/WebFetch. Se nenhuma matéria abrir, mas **2 ou mais
> veículos** trazem o mesmo fato nos títulos/resumos da busca, o Reel pode sair com selo RELATO e as duas
> fontes (sem inventar detalhe que não está nesses resumos). Com uma fonte só e sem texto, fica de fora.
>
> **Os 4 Reels do dia sempre saem (pedido do Vinicius, 15/11).** Se não houver notícia com fonte para os
> 4, complete com **Reels de assunto fixo**, que não dependem de notícia nova, no estilo que mais
> compartilha (o cotidiano do brasileiro): preço do jogo em horas de salário mínimo ou em parcelas (com
> fonte do preço e do salário), quantos dias faltam e a que horas libera no horário de Brasília, o feriado
> e a folga para jogar, quanto espaço liberar no console, curiosidades do trailer e do mapa com selo
> TEORIA, comparação com GTA V (números oficiais com fonte), "5 coisas que você não reparou". Fato
> estável também leva `fonte` e `fonte_url` (Rockstar, PlayStation Blog, Wikipedia, veículo). Nunca
> repita assunto de Reel dos últimos 7 dias.
> - **Todo slide e toda cena entre a capa e o final trazem pelo menos um dado concreto**: número, valor,
>   data, horário, nome, tamanho, comparação. Nada de slide que só anuncia que alguém fez algo: se a
>   fonte calculou, revelou ou listou, o post **diz o resultado** ("pelo cálculo do Canaltech, X horas de
>   trabalho com o salário mínimo"). O validador bloqueia "calculou quantas", "revelou o que" e afins.
> - **Acrescente o que a manchete não dá:** faça a conta você mesmo quando ajudar (preço em horas de
>   salário mínimo, parcelas, GB livres, diferença entre edições, quanto falta para o lançamento), compare
>   (com GTA V, com outros lançamentos, antes e agora) e diga o que muda para quem joga no Brasil. Cada
>   dado tem fonte; conta sua leva a base ("salário mínimo de R$ X, fonte gov.br").
> - **Carrossel de notícia: 6 a 8 slides** (mínimo 5, o validador barra menos): capa → fato principal com
>   os números → segundo detalhe → contexto/comparação → o que muda no Brasil → o que ainda não se sabe →
>   pergunta. `texto` com 15 a 35 palavras; `lista`/tabela com 3 a 5 linhas, todas com dado.
> - **Reel:** uma informação nova por cena; nada de cena que só repete o título.
> - **Legenda:** 3 a 5 frases com os dados mais fortes (não copie os slides) e uma pergunta específica
>   sobre o assunto, não genérica.
> - Antes de gravar, releia slide por slide: quem só ler este post aprende algo concreto em cada um? Se
>   não, corte o slide ou complete com dado.

> **Dia cheio de notícia (com 4 Reels por dia, mais conteúdo por Reel, não mais posts).** Quando a busca
> trouxer **3 ou mais novidades relevantes e em alta** que ainda não saíram na página, não guarde
> nenhuma para depois nem crie posts extras: junte as menores num post de resumo e engorde os posts.
> - **Post de resumo** ("5 NOVIDADES DE GTA 6 HOJE", "O QUE MUDOU ESTA SEMANA"): carrossel de **8 a 10
>   slides** (nunca mais de 10: limite da API), capa com o número de novidades, **um slide por notícia**
>   (fato + selo + fonte própria daquela notícia + o que muda no Brasil), slide final com "qual foi a
>   maior?" ou tabela-resumo. Cada slide com imagem oficial diferente.
> - **Reel do resumo:** **45 a 58 segundos** (nunca 60 ou mais com trecho de jogo), **8 a 10 cenas**,
>   formato contagem/lista: gancho com o número ("Cinco novidades de GTA 6 em menos de um minuto"),
>   uma cena curta por notícia (uma frase de fato + uma de impacto), cortes de 3 a 5 s, `selo` e `fonte`
>   em cada cena com fato, e a mais forte por último para segurar até o fim.
> - **A notícia mais forte do dia** continua com post próprio (Reel de 30 a 40 s,
>   com contexto, detalhes e o que ainda não se sabe). As outras entram no resumo.
> - Em dia fraco, mantenha o padrão (Reel de 20 a 35 s). Não encha linguiça:
>   todo slide e toda cena trazem um fato ou um dado novo.

> **Formato:** se `conteudo.so_carrossel` estiver `true` (ou `auto` com a voz desligada) em `config/automacao.yaml`, todo post (inclusive
> o RADAR e o alerta) é `"formato": "carrossel"` no modelo revista, sem `narracao`, de 6 a 8 slides
> (gancho/capa, fatos com selo, `lista` ou `lista` com `"estilo": "tabela"`, `cta`). O kit gera o Reel do
> mesmo post sozinho: o Reel sai no horário e o carrossel 2 horas depois. Nada de `midia`/`tela_cheia` nesse modo: imagem só por
> `fundo_clipe` com `"busca:..."`.

> **Ferramentas (07/12: a rodada parou sem escrever nada porque um comando de Bash foi recusado).** Para ler
> arquivos use **Read, Glob e Grep**, nunca `cat`, `sed`, `ls`, `python` ou `cd ... &&` no Bash. O Bash só aceita
> estes comandos, sozinhos e exatamente assim: `paginas validar pautas/<arquivo>.json` e `paginas fila`. Se
> um comando for recusado, siga sem ele: **nunca termine sem escrever a pauta do dia**. O kit valida de novo
> antes de montar cada vídeo e não publica o que tiver bloqueio. Dia sem notícia boa não é dia sem post:
> complete com dica ou segredo de quem joga (o que já funciona na página).

## 1. Leia antes

- `CLAUDE.md`, `config/marcas/gg_explica.yaml`, `config/regras.yaml`, `docs/pauta.schema.json`.
- A pauta da semana em `pautas/` (arquivo `*_gg_explica.json` mais recente) e o placar dos selos
  em `saida/placar_selos.csv` (crie se não existir: `data,afirmacao,selo,fonte,virou`).
- `clipes/catalogo.json`: as cenas dos trailers e as imagens oficiais da biblioteca, com tags.
- As notícias que o radar automático guardou nas últimas 24 horas em `saida/radar/*.jsonl`
  (cada linha tem título, link, fonte e um selo sugerido pela fonte, que você confere).

## 2. Procure o que aconteceu nas últimas 24 horas

Nesta ordem, e anote data e hora de cada coisa:

1. **Fontes oficiais** (selo CONFIRMADO): Rockstar Newswire e site oficial de GTA VI, contas oficiais
   da Rockstar, PlayStation Blog, Xbox Wire, comunicados e resultados da Take-Two, lojas PS Store e
   Microsoft Store (preço em reais, horário de liberação).
2. **Veículos sérios** (selo RELATO): Bloomberg, IGN, GamesBeat, The Game Awards, e no Brasil
   Tecnoblog, Canaltech, TecMundo/Voxel, Omelete. Só vale RELATO se o veículo tiver apuração própria;
   se ele só repete um post de rede social, é RUMOR.
3. **Rede social e fóruns** (selo RUMOR): só se o assunto estiver muito comentado, e sempre como
   pergunta ("Vazou X?"), nunca como afirmação.
4. **Desmentidos** (selo FALSO): prints e "notícias" que circulam sem fonte e que a fonte oficial
   contradiz.

Nunca use, descreva em detalhe ou aponte para material vazado, cópia antecipada ou unboxing
antes do lançamento. Se o assunto do dia for um vazamento, a pauta possível é "a Rockstar pediu a
remoção de X", sem mostrar nada.

## 3. Confira o placar

Para cada RELATO ou RUMOR do placar que ainda não virou, veja se houve confirmação ou desmentido.
Se algum caiu, a primeira pauta do dia é a **errata** ("não aconteceu, e eu te explico por quê").
Atualize a coluna `virou` (sim, não, aberto).

## 4. Escreva a pauta do dia

- Esta tarefa roda **2 vezes por dia** (07h07 e 17h07). Meta do dia: **4 Reels** e nenhum carrossel. Rodada das 07h07: 3 Reels; rodada das 17h07: 1 Reel (ou nenhum, se
  o dia já tem 4). Horários base: 09h00, 12h00, 15h00 e 19h00 (alternativas 11h00, 13h00, 21h00; o kit roda
  de hora em hora, em :07). Os Reels do Instagram são postados pelo Vinicius pelo app quando o kit manda no
  Telegram; o freio do kit segura no máximo 6 publicações em 24 h com 90 min entre elas. Use só horários a
  pelo menos 90 minutos de agora e que nenhum outro post de hoje (em qualquer arquivo de `pautas/`, menos
  os descartados) já ocupe. Notícia quente conta dentro dos 4: se ela entrar, tire um Reel comum do dia
  (status `descartado`) em vez de somar. Na rodada das 17h07, se não sobrar horário hoje, use 09h00 de amanhã.
- Arquivo: `pautas/radar_{hoje}_gg_explica.json`. Se ele já existe, **acrescente** os posts novos à lista
  `videos` (ids únicos, nunca apague os que estão lá). `status: "rascunho"`, `serie: "radar"`.
- **Nada repetido.** Antes de escrever, leia os títulos e as legendas dos posts dos últimos 3 dias em
  `pautas/` (inclusive os já publicados). Um assunto já coberto só volta se houver fato novo de verdade,
  e aí o post é uma atualização ("AGORA É OFICIAL", "MUDOU"). Notícias do mesmo assunto viram um post só.
  **Notícia muito relevante** (trailer, data, adiamento, preço, edição, gameplay, versão de PC, anúncio
  oficial): ignore os horários base e marque `horario` = a hora atual, para sair **agora**; faça esse
  post primeiro, enxuto (5 ou 6 slides, todos com dado), e só depois os outros.
  Estrutura: fato no gancho → selo e fonte → o que muda para quem está no Brasil (preço em reais,
  horário de Brasília) → o que ainda não se sabe → pergunta.
- Se não houve: mantenha a pauta da semana; só corrija o que a notícia de hoje tornou errado.
- Toda cena com fato leva `selo` e, se for CONFIRMADO, RELATO ou FALSO, `fonte` com veículo e data
  e `fonte_url` com o link. **CONFIRMADO só se você abriu a fonte oficial nesta execução e ela diz
  isso.** Se só a imprensa disse, é RELATO com o veículo como fonte; se várias fontes sérias citam um
  anúncio oficial que você não conseguiu abrir, use RELATO e escreva em `notas_revisao`:
  "confira <link oficial> e troque para CONFIRMADO" (o Vinicius vê isso na aprovação).
- **Cada post único.** Formato diferente do post anterior (notícia, guia "o que fazer", dado/tabela,
  comparação, rumor ou confirmado, contagem: veja `docs/guia_de_estilo.md`), fórmula de capa diferente
  e imagens próprias. Imagem **sempre** por `"busca:<personagem lugar ação>"`, com palavras diferentes em
  cada slide e em cada post (veja as tags em `clipes/catalogo.json`: jason, lucia, casal, vice city,
  leonida keys, port gellhorn, grassrivers, ambrosia, praia, carro, assalto, telhado, cartão-postal,
  paisagem, boobie ike, cal hampton, raul bautista...). Nunca caminho direto de arquivo: o validador
  bloqueia imagem repetida, e a busca já evita as imagens dos outros posts. O kit gira o modelo da capa.
- Visual de revista: gancho com `"estilo": "manchete"` e `fundo_clipe` com `"busca:..."` (cena forte
  da biblioteca que combine com a notícia), `tela_cheia` para mostrar um lugar, `midia` com
  `midia_animacao: "aproximar"` e `midia_destaque` para apontar um detalhe. A primeira frase falada é
  a própria manchete. `credito: "Imagens: Rockstar Games"` em toda cena com material oficial.
- Narração de RUMOR ou TEORIA nunca diz "confirmado" (o validador bloqueia).
- Material oficial só do que existe em `clipes/` (a biblioteca), com `credito`, cortes de até 6 s e
  sem spoiler além das primeiras horas. Nunca em post com link. Se a imagem da notícia só existe num
  veículo de imprensa, não use: conte com uma cena da biblioteca ou um cartão e cite o veículo.

## 5. Termine

1. Rode `paginas validar` na pauta alterada e corrija todos os bloqueios. Se uma busca não achou
   cena ("nenhum clipe"), troque as palavras pelas tags que existem no catálogo.
2. Acrescente no placar as novas afirmações com selo RELATO ou RUMOR.
3. Responda em até 6 linhas: a notícia do dia (com selo), o vídeo pronto para revisar, o que mudou
   na semana e o que depende do Vinicius (aprovar, colar link, salvar imagem oficial nova).

## Estilo

Siga `docs/guia_de_estilo.md` em tudo que escrever: formato do post, capa (até 9 palavras, uma
palavra em `*destaque*`), slides, legenda (abre com emoção em caixa alta, fecha com pergunta) e o
checklist do fim.
