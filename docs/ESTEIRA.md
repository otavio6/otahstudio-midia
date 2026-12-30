# Esteira de conteúdo · @otaviohenriqve

> **Sistema viral (02/12):** esta esteira é uma etapa do ciclo descrito em `docs/SISTEMA-VIRAL.md`. Antes do A1, leia `data/decisoes.md` (escrito pela análise da noite): o mix de formatos, horários e andares do dia é ordem, não sugestão. Feed (carrossel, estático, dump) é **fundo de funil** e sai no máximo 3 vezes por semana enquanto os dados mostrarem que não traz seguidor; reel é topo; story é meio. Na Parte B, a análise mede por andar, molde e fonte, atualiza moldes, contas e experimentos e reescreve `data/decisoes.md`. A meta atual é **200 seguidores** (depois 1.000).

Este é o manual que as tarefas automáticas seguem. A meta é **chegar a 1.000 seguidores** (eram 134 em 13/11/2026). Não existe cota fixa de posts: cada ideia forte vira peça. Alguns limites práticos seguram a qualidade e estão descritos abaixo.

Sobre o que a esteira lê e grava:
- **O que lê antes de começar:** este manual, `data/aprendizados.md`, `data/registro.json` e os últimos arquivos em `data/performance/`.
- **O que grava:** `data/execucoes.json` no começo e no fim (veja "Diário de execução"), e `data/registro.json` ao terminar, sempre com commit no repositório.

**Regra de ouro:** nada vai ao ar sem a aprovação explícita do Otávio: o botão **Aprovar** no painel (ig.otahstudio…/painel) ou um "ok" dele no chat. Quem posta é o agendador do servidor dele, no horário aprovado. A esteira nunca chama `publish_*` direto.

---

## Quem é a marca

| Item | Definição |
|---|---|
| Quem fala | Otávio Henrique, diretor de operações e marketing num grupo de saúde, dono da OTAHSTUDIO. |
| Posicionamento | "Construo marcas de saúde que faturam milhões." Método próprio: Método EDEN. |
| Pilares | Marketing, marca/branding e gestão, sempre vistos de dentro da operação. |
| Público | Donos de negócio em geral. Temas: **marketing, vendas e branding**. O objetivo é o Otávio virar referência no assunto; cliente é consequência (regra dele, 30/11). Saúde é a experiência dele (exemplos, bastidor do grupo que ele cuida), não o nicho: nada de nichar em clínica. Use "cliente", "empresa", "negócio", nunca "paciente" ou "clínica" como público. |
| Tom | Direto, provocativo, de quem está dentro da operação. Confronta crenças sem ofender pessoas ou grupos. |
| Nunca | Faturamento de cliente, dados ou fotos de paciente, conversas internas, estratégia não lançada, nome de hospital sem autorização (Dr. Felipe e Realizza são permitidos), política partidária, tragédias, promessa de resultado. |
| Foco agora (27/11/2026) | **Autoridade e alcance: só topo e meio de funil.** Fundo de funil está pausado até ele lançar um produto. **Topo** (metade das peças): alcance, tema que qualquer dono de negócio entende, gancho forte, dá vontade de mandar pra alguém. **Meio** (a outra metade): autoridade, bastidor de quem está dentro da operação, opinião com argumento, explicação que faz a pessoa pensar "esse cara sabe do que fala". **Proibido por enquanto:** oferta, vaga, preço do Otávio, "manda DIAGNÓSTICO/palavra no direct", "comente X que eu te mando", isca de lead, chamada para comprar ou agendar com ele. **Chamadas que valem:** seguir ("me segue que eu falo muito disso"), salvar, mandar pra alguém, comentar a opinião ou a experiência da pessoa. **Atualização 02/12 (Guardião):** desde 02/12 o feed é o andar "fundo" do funil por formato que o Otávio propôs (`data/decisoes.md`), mas fundo aqui é **case, método, prova e "como funciona", sem oferta**. Oferta, preço dele, isca e "comente X que eu te mando" continuam proibidos até ele liberar (o experimento E4 depende do ok dele). |
| Escada (28/11/2026) | Régua do Otávio: **postar sempre → gancho → história** → (transformação → cliente, pausados até o produto). **Reel todo dia, no mínimo 1** (2 quando houver material, 4 h entre eles). Todo roteiro segue `docs/ROTEIRO.md`: conflito falado no 1º segundo, 20 a 35 s, estrutura de história (cena, tensão, virada, princípio, chamada). Ganchos vêm do banco `data/ganchos.md`, alimentado pela análise noturna e pelo olheiro (`docs/OLHEIRO.md`). |

---


### Regra de tempo e ordem (Otávio, 27/11/2026)
- Todo story que chama um post tem `"chama": "<id do post>"` no registro e o horário dele vem **depois** do post (mínimo 1 h).
- Texto que fala de tempo ("hoje", "amanhã", "às 11h", "já está no feed", "até domingo") só vale na data e hora do registro. Se a peça mudar de dia, o texto muda junto, antes de ir para o painel.
- A cada execução (não só à noite), a esteira lê `painel_decisoes` e atualiza `status`, `instagram_media_id` e `permalink` no registro.
- O servidor tem a trava correspondente no pedido 4 de `docs/SERVIDOR-carrossel-video.md`.
- **Peça aprovada fica congelada** (análise, 16/12, E10 fechado; vale mais que a linha de baixo): depois do Aprovar, ninguém mexe na arte, na legenda nem na `versao`. A correção nasce como **peça nova, com outro id e outra pasta**, em rascunho. Se ele aprovar a nova, a criação pede que ele cancele a antiga; sem resposta, a antiga sai como foi aprovada. Exceções: pedido de refazer dele, ou erro que não pode ir ao ar (fato errado, dado de cliente, limite do servidor). Nesses casos a peça sai do dia e ele é avisado na hora. Antes de pedir o Aprovar, confira o que o servidor recusa: 2 a 10 slides e story sem `chama`. Dado: 5 das 10 peças aprovadas que não saíram caíram porque mudaram depois do ok.
- **Peça aprovada que muda perde a aprovação** (análise, 04/12): o servidor recusa na hora de postar ("A peça mudou depois da aprovação. Aprove de novo."). Foi assim que o carrossel de 04/12 15h não saiu. Quem subir a `versao` de uma peça já aprovada (mesmo a pedido do Otávio) avisa na mesma mensagem: "isso cancela a aprovação; aprova a nova até DD/MM HHh (24 h antes) ou eu mantenho a aprovada". Sem resposta até esse prazo, a peça é remarcada no registro, em vez de ficar para falhar no horário (experimento E10).

## Diário de execução (vale para a Parte A e a Parte B)

O painel do Otávio mostra se cada tarefa rodou, quando e como terminou, lendo `data/execucoes.json`. Toda execução, agendada ou manual, escreve nele:

1. **Logo depois do clone**, antes de qualquer outra etapa: acrescente em `execucoes` uma entrada e faça commit e push na hora.
   ```json
   {"id":"criacao-2026-11-22T06:49","tarefa":"criacao","inicio":"2026-11-22T06:49:00-03:00","status":"rodando","fim":null,"resumo":"","etapas":{}}
   ```
   `tarefa` é `criacao` (Parte A) ou `analise` (Parte B). Use a hora real (`TZ=America/Sao_Paulo date -Iseconds`).
2. **Ao terminar**, atualize a mesma entrada e faça commit e push:
   - `fim`: a hora real;
   - `status`: `ok` (tudo feito), `parcial` (terminou, mas alguma etapa falhou ou foi pulada) ou `erro` (parou no meio);
   - `resumo`: uma frase do que aconteceu, por exemplo "2 peças aprovadas pelos revisores e 1 roteiro; esperando o ok do Otávio" ou "Metricool sem dados de hoje; aprendizados não atualizados";
   - `etapas`: os números da execução, como `{"ideias":6,"aprovadas_potencia":2,"pecas":2,"reels":1,"rascunhos":2}` na criação ou `{"posts_medidos":9,"seguidores":137,"publicados_conferidos":1}` na análise.
3. **Se der erro**, grave `status: "erro"` com o motivo em `resumo` antes de parar. Se nem isso for possível, o painel mostra "não rodou" sozinho quando passar do horário.
4. Na criação, quando o Otávio responder e você agendar (A8), acrescente ao `resumo` o que foi agendado.
5. Mantenha só as 60 entradas mais recentes. Não mexa na lista `tarefas` do arquivo, a não ser que o horário de uma tarefa agendada mude.

---

## PARTE A · Esteira de criação (todo dia, de manhã)

### A0 · Decisões do painel (antes de tudo)
- **Servidor primeiro** (análise, 15/12): antes de qualquer etapa, na criação e na análise, chame `account_overview`. Se der "fetch failed", confira `painel_decisoes` e o horário da próxima peça: com peça prevista para as próximas 24 h, o servidor fora do ar vira a 1ª linha da mensagem ao Otávio. Quando voltar, leia os dias perdidos (alcance e visitas por dia voltam; métrica de story não volta). Motivo: de 13 a 15/12 o servidor ficou sem conexão, o C4 aprovado não saiu e as métricas do story de 13/12 se perderam.

Chame `painel_decisoes` no conector **Instagram OTAHSTUDIO**. Vale só a decisão cuja `versao` é igual à `versao` da peça no registro (sem campo = 1).
- **refazer:** é prioridade do dia. Refaça a peça com a `nota` do Otávio, passe de novo por A5 a A7, sobrescreva os arquivos na mesma pasta, some 1 na `versao` da peça no registro, mantenha `status: rascunho` e faça push. Com a versão nova, o pedido antigo deixa de valer e a peça volta a ficar amarela no painel. Mostre a peça refeita na mensagem do dia.
- **aprovar** com `estado: programado`: ponha `status: agendado` no registro. Com `estado: publicado`: `status: publicado`, `instagram_media_id` e `permalink`. Com `estado: erro`: conte o erro ao Otávio em 1 linha (o botão "Tentar de novo" fica no painel).
- **legendas_editadas:** se a versão bate com a da peça, grave o texto em `posts/<id>/legenda.txt` (sem mudar a versão). Assim o repositório fica igual ao que vai ao ar. Use o que ele mudou como aprendizado de tom. **Legenda escrita por ele não é trocada sem ele** (Guardião, 07/12: a criação de 06/12 trocou o "Comenta aí!!" do Teste 03 pela legenda do plano sem avisar): se uma regra nova pedir outra legenda, a peça vai ao pedido de aprovação com as duas, a dele e a nova, e ele escolhe.

- **Em teste até 23/12 (E20, análise 16/12), no lugar da linha de baixo:** o pedido é 1 visita ao painel para aprovar até 5 peças prontas dos próximos 3 dias, em lista curta. Motivo e critério em `data/experimentos.md`.
- **Pedido de aprovação com 1 peça só** (análise, 11/12, E12 fechado): a mensagem abre com a próxima peça (data, hora, prévia, 1 linha) e a pergunta "posto DD/MM às HHh? responde ok"; o resto da fila vai abaixo, em 1 linha cada, sem pedir nada. Dado: blocos de 8 a 12 peças em 04–06/12 deram 0 aprovações; pedidos de 1 toque deram 13 aprovações em 08/12, 6 em 1 minuto em 10/12 e o C5 no mesmo dia em 11/12. Gravação não segue essa regra (0 de 3): ela tem sessão fixa marcada com o Otávio.

Depois, ainda no A0:
- **Ideias** (`painel_ideias`): as ideias com status `nova` entram no topo do A1, antes da pesquisa. Ideia usada vira `painel_marcar_ideia` com `status: usada` e o id da peça na nota. Ideia fraca ou arriscada (regras da marca) vira `descartada`, com o motivo na nota.
- **Comentários** (`painel_comentarios`): escreva uma sugestão de resposta para cada comentário pendente em `data/respostas.json`, no formato `{"<id do comentário>": {"texto": "...", "em": "AAAA-MM-DDTHH:MM-03:00"}}`, mantendo as sugestões antigas que ainda estão pendentes. Regras: no tom do Otávio, curta (1 a 2 frases), pessoal (use o nome se fizer sentido), sem prometer preço, prazo ou resultado. Quem demonstrou interesse (palavra-chave, pergunta de preço ou vaga) recebe um convite para o direct. Elogio recebe agradecimento com uma pergunta que puxa conversa. Nunca responda crítica com ironia. Quem envia é o Otávio, pelo painel.

Cada etapa tem um dono. **Os revisores são subagentes separados** (ferramenta Agent), que recebem só a peça e a rubrica, nunca o raciocínio de quem criou. Toda nota é registrada.

### A1 · Radar (pesquisador)
- Pesquise na web o que está em alta no Brasil nas últimas 24 a 72 h:
  - trends do Instagram/TikTok e memes;
  - notícias de marcas (rebrand, campanha, polêmica, lançamento, crise);
  - negócios e mercado;
  - mudanças nas plataformas.
- Abra as fontes. Snippet não conta como fonte.
- Inclua também 2 ou 3 ideias atemporais que ainda não estão no `registro.json`: erros de marca, posicionamento, preço, gestão de time, bastidores.
- As ideias novas do banco do Otávio (`painel_ideias`) entram primeiro. Elas valem como bastidor real: não precisam de fonte externa, mas qualquer número citado precisa de fonte.
- Saída: uma lista de 6 a 12 ideias, cada uma com fonte, fato central e possível ponte com marca, marketing ou gestão.

### A2 · Revisor de potência (subagente)
Dá nota de 0 a 10 para cada ideia, como média destes critérios:

| Critério | A pergunta |
|---|---|
| Relevância | Quem tem negócio se importa com isso? |
| Timing | Está quente agora ou é atemporal de verdade? |
| Ponte | A lição de marca, marketing ou gestão é clara e não forçada? |
| Compartilhamento | Alguém mandaria isso para um sócio ou colega? |
| Ângulo novo | Foge do que já foi publicado (veja `registro.json`) e do que todo perfil está falando? |
| Risco | Política, tragédia ou exposição de alguém valem nota 0 e descartam a ideia. |

Seguem para a próxima etapa as ideias com **nota ≥ 7,5**, até **3 peças de feed** e **2 roteiros de reel** por dia. Acima disso a qualidade cai. Se nenhuma passar, faça a melhor e avise que foi um dia fraco.

### A3 · Escolha do formato
| Formato | Quando usar |
|---|---|
| **Reel** | Opinião, reação a algo em alta, bastidor, provocação que pede rosto e voz. É o formato que traz alcance novo, então é a prioridade quando a ideia é forte. Sai como roteiro para o Otávio gravar. |
| **Carrossel** | Explicação, lista, passo a passo, dado ou prova. Conteúdo que dá vontade de salvar. |
| **Estático** | Uma frase única muito forte, uma provocação ou uma comparação visual. |
| **Story** | Todo dia, 1 item com 2 a 4 telas (veja A6b). Mantém quem já segue por perto (bastidor, opinião, enquete). Enquanto o fundo de funil estiver pausado, não vende nada. Não traz seguidor novo, então não entra na cota de peças de feed. |

Leia `aprendizados.md`: se um formato está performando muito melhor, puxe para ele.

### A4 · Copywriter
Antes de escrever, leia `docs/COPY.md` (público, ângulos, voz e a lista do que é proibido por ter cara de IA) e `data/voz-do-publico.md`. Escreva no `registro` qual pensamento do público o gancho pega (campo `pensamento`).

**Toda copy é escrita com a skill CopyThinkers (regra do Otávio, 10/12/2026).** Carregue a skill `copythinkers` (ferramenta Skill) antes de escrever qualquer texto: gancho, arte, legenda, roteiro de reel, story, frase pronta e resposta. Ela vale para todas as etapas que escrevem (criação, roteirista, olheiro na adaptação, respostas de comentário). Como usar:
- **Escolha o módulo pela ocasião:** post, carrossel, story e reel orgânico → [Viral] (`modulos/organico.md`); frase pronta de WhatsApp dentro de uma peça (follow-up, aviso de reajuste, resposta a "vou pensar") → `modulos/whatsapp.md`; anúncio pago → `modulos/anuncios.md`; e-mail → `modulos/emails.md`; página → `modulos/paginas.md`; escolher formato (vídeo, estático, carrossel, com ou sem pessoa) → `modulos/formatos.md`. Use as fichas de livros só quando ajudarem a decidir o argumento.
- **O método que entra na peça:** cena concreta que o dono reconhece → tensão → resposta (o que fazer) → prova do tamanho da promessa → uma chamada só. Antes de escrever, diga qual decisão do leitor a peça disputa e qual objeção pode travar.
- **Ao refazer ou melhorar uma peça que já existe:** leia o original, preserve o que funciona (cena, frase forte, voz) e corrija o problema local antes de reescrever tudo. Se não houver melhoria justificável, mantenha o original e registre isso em `revisoes[]`.
- **O que fica fora da peça:** o cabeçalho "CopyThinkers · …", a seção "Por trás da copy", a assinatura "— CopyThinkers", ofertas da CopyThinkers e qualquer checagem de atualização ou acesso à internet da skill. Nada disso vai para o registro, a legenda ou a arte.
- **Quem manda em caso de conflito:** `docs/COPY.md` (voz do Otávio, seção 7 de cara de IA, maldade comercial) e as regras deste manual vêm antes do estilo da skill. Exemplo: a skill gosta de contraste; se o contraste virar "não é X, é Y" ou par espelhado, reescreva.
- **Direitos:** a skill é um produto pago. Não copie o conteúdo dela para este repositório (ele é público); cite só o nome do módulo usado.
- **Registre** no item do registro o campo `copy_skill` com o módulo usado (ex.: `"copythinkers/viral"`). Se a skill não estiver disponível na execução, escreva pelo `docs/COPY.md`, registre `"copy_skill": "indisponivel"` e diga isso em 1 linha no resumo do diário.

1. **Ângulo:** escolha o que faz a pessoa pensar "é a minha situação". Opções: dor, medo de perder, comparação com o concorrente, crença errada, fenômeno com nome, número que choca, bastidor, previsão, antes e depois.
2. **Método, pelo nível de consciência do público:**
   - **PAS** (problema, agitação, solução) para público frio com dor clara;
   - **BAB** (antes, depois, ponte) para transformação;
   - **AIDA** para novidade ou tendência;
   - **Mecanismo único** para quem já busca solução;
   - **Hook-Story-Lesson** para bastidor.
3. **Gancho:** escreva **5 ganchos**, uma frase cada, usando contraste, número concreto, pergunta incômoda ou afirmação contraintuitiva. Escolha o mais forte e guarde 2 de reserva.
4. **Estrutura:**
   - abra um loop logo depois do gancho;
   - cada frase dá motivo para a próxima;
   - desenvolva com o erro comum, depois a prova (fato verificável, com fonte) e depois a virada para o público;
   - feche com um princípio curto e salvável, que deixe a sensação de "aprendi algo de verdade";
   - termine com uma chamada simples (salvar, enviar, seguir ou comentar).
5. **Forma:** frases curtas, voz ativa, acentos corretos, nada de clichê de coach. Reel no jeito de falar do Otávio ("cara", "pô", "olha só"), com **20 a 35 s** e o texto do gancho na tela. **Antes de escrever reel, leia `docs/ROTEIRO.md`** (história, ganchos, batidas) e `data/ganchos.md`; registre `roteiro.batidas` e `edicao.gancho_tipo`.
5b. **Roteiro de reel = conversa, não aula** (regra do Otávio, 24/11/2026: "a pessoa tem que sentir que está numa conversa comigo, não que eu sou um charlatão explicando alguma coisa"). Escreva como ele fala, não como texto:
   - Fala de quem está do lado da pessoa: "eu vou te ajudar a achar esse vazamento", "quer fazer um teste simples?", "viu?", "entende?".
   - Marcas da fala dele podem ficar: "ó", "cara", "todo santo dia", "rapidinho", "pronto", "tipo", "pode até ser".
   - Ele se apresenta quando faz sentido ("Eu me chamo Otávio, cuido do marketing de um grupo de saúde"), uma vez por roteiro, não colado em todos.
   - Explica o porquê com imagem do dia a dia ("como uma vitrine", "uma espécie de funil", "o outro que responde mais rápido"), nunca com jargão.
   - Proibido: lista "Um: / Dois: / Três:", frase simétrica de slogan ("Quem faz é a IA. Quem olha sou eu."), dois-pontos de texto escrito no meio da fala, frase que não cabe num fôlego, número sem fonte, afirmação absoluta ("ninguém compra").
   - Uma chamada só no fim, com motivo ("me segue aqui que eu falo muito de posicionamento e vou te mostrando como arrumar cada uma dessas coisas").
   - Exemplo ruim: "Pega um papel e conta quatro coisas. Em algum desses degraus o número despenca."
   - Exemplo bom (palavras dele): "Pega um papel e uma caneta e conta assim, ó: quantas pessoas você respondeu no mesmo dia, quantas receberam o valor, quantas fecharam e quantas pagaram. Uma espécie de funil. Em algum desses pontos o número cai feio. E provavelmente é ali que tá o seu gargalo."
   - Referência: os roteiros 2026-11-24-reel-concorrente, 2026-11-26-reel-paciente-nao-sabe, 2026-11-30-reel-agenda-maio e 2026-12-04-reel-conta-da-black no `registro.json` foram reescritos a partir do áudio dele. Leia antes de escrever um roteiro novo.
6. **Legenda:** 4 a 8 linhas e 3 a 5 hashtags, **na voz do Otávio**, como se ele estivesse falando com uma pessoa só:
   - primeira pessoa e "você": "eu vejo isso toda semana", "você corta o preço e…";
   - coloquial, do jeito que ele fala nos reels: "cara", "olha", "pô", "tá", "pra", "pera", frases curtas;
   - **nunca terceira pessoa**: nada de "siga @otaviohenriqve", "o Otávio explica", "confira". Chamada para seguir só em primeira pessoa e com motivo: "me segue que essa semana eu só falo de preço";
   - pergunta no fim como se fosse conversa: "me conta aqui", "me fala aqui embaixo";
   - nada de tom de agência ou de release ("descubra", "neste post", "confira", "não perca").
   - Exemplo ruim: "Responde SIM ou NÃO e o porquê. E segue @otaviohenriqve: esta semana é só sobre preço."
   - Exemplo bom: "E aí, você vai fazer Black esse ano? Me conta aqui embaixo, SIM ou NÃO, e por quê. Me segue que essa semana eu só vou falar de preço."

### A5 · Revisor de copy (subagente, com visão de mercado)
Dá nota de 0 a 10 em cada critério:
- força do gancho: para o dedo em 1 segundo?
- ângulo e identificação;
- retenção e loop;
- clareza;
- prova e credibilidade;
- fecho salvável;
- tom: provocativo sem ofender;
- impacto de mercado: isso se destaca no feed de quem segue perfis de marketing?
- conformidade: acentos certos, nada proibido, sem promessa;
- voz da legenda: soa como o Otávio falando com uma pessoa (primeira pessoa, coloquial)? Qualquer "siga @…", terceira pessoa ou tom de agência deixa este critério abaixo de 7 e reprova;
- sem cara de IA: passe a seção 7 do `docs/COPY.md` em todo texto (arte, legenda, roteiro). Um item encontrado já reprova, mesmo com média alta;
- roteiro como conversa (só reels): lido em voz alta, soa como o Otávio conversando com uma pessoa, do lado dela, e não como alguém dando aula ou vendendo? Confira a regra 5b do copywriter. Abaixo de 8 reprova;
- público e ângulo: o gancho pega um pensamento real do público e o ângulo está claro (checklist da seção 9 do `docs/COPY.md`).
- **critérios CopyThinkers (desde 10/12/2026, para toda copy escrita com a skill):**
  - cena concreta: a peça entra por um momento que o dono reconhece (gesto, frase, objeto, horário), e não por um benefício genérico;
  - linha contínua: gancho → argumento → prova → ação, sem salto. Se a abertura provoca e o resto só lista atributos, reprova;
  - prova do tamanho da promessa: o texto não diz mais do que a fonte diz (ex.: "querem ver" ≠ "só levam em conta"). Promessa maior que a prova deixa "prova e credibilidade" abaixo de 8;
  - uma chamada principal, e a palavra-chave entrega o que a peça ensina (confira `data/palavras-chave.json`);
  - dono: a frase principal não cabe na boca de qualquer concorrente;
  - refação: quando a peça é uma versão nova, compare com a anterior (git) e confira se a frase mais forte do original não se perdeu.
  - **refação é local** (lição de 11/12/2026: cinco roteiros reescritos inteiros para a 3ª rodada caíram de 8,0–8,25 para 7,5–8,1): na nova versão, o copywriter muda só os trechos que o revisor apontou, com o texto que ele sugeriu sempre que der, e confere cada frase nova contra a fonte antes de enviar. Nada de alongar o roteiro para encaixar o conserto. O revisor da rodada seguinte recebe a versão anterior e a nota anterior (sem o raciocínio do copywriter), para julgar a refação.
- **critérios de topo e retenção (desde 10/12/2026, `docs/ROTEIRO.md`, seção "Topo de funil que prende"):**
  - conversa: a abertura entra numa conversa que a pessoa já está tendo (cultura pop, app, campanha, notícia, trend, data) ou numa cena que ela viveu; abrir pelo tema ou pelo serviço deixa "gancho" abaixo de 8;
  - loop aberto: o revisor marca cada ponto em que dá para parar satisfeito antes do fim; qualquer ponto marcado antes do último terço deixa "retenção" abaixo de 8;
  - emoção: alguém com algo em jogo, mostrado por gesto, objeto ou fala;
  - imagem: a foto é reconhecível da vida da pessoa e tem a ver com o assunto; ilustração genérica no lugar de algo reconhecível deixa "impacto" abaixo de 8;
  - curiosidade sustentada (desde 11/12/2026, `docs/ROTEIRO.md`, seção "História com segredo guardado"): o revisor recebe o roteiro de referência da Havaianas como régua. Ele marca cada frase que responde sem abrir pergunta, confere se o nome fica guardado na fala até a revelação (o quadro 0 pode mostrar o objeto: está em teste A/B) e se a revelação vem perto de 1/3, e confere se a chamada é de topo (seguir). Frase marcada, nome entregue cedo ou CTA de comentário deixam "curiosidade sustentada" abaixo de 8.

**Como a revisão trata a copy da CopyThinkers.** O revisor continua sendo outro subagente, sem o histórico da produção. Ele recebe só a peça final, o pedido, as referências e estes critérios; nunca a seção "Por trás da copy" nem a justificativa do copywriter (a explicação da skill é raciocínio de quem fez e não entra na nota). A régua não muda: média ≥ 8,5 e nenhum critério abaixo de 8. A seção 7 do `docs/COPY.md` continua reprovando sozinha, mesmo que a técnica venha da skill. Se revisor e skill discordarem, vale o `docs/COPY.md` e a voz do Otávio; o revisor cita o trecho e a regra.

Para passar, a **média precisa ser ≥ 8,5 e nenhum critério pode ficar abaixo de 8**. Nota mínima aceitável é 8 e a meta é 10 (regra do Otávio, 22/11/2026). O revisor é honesto: não arredonda para cima. Se não passar, o copywriter reescreve com os comentários do revisor, no máximo 2 vezes. Se ainda assim não passar, descarte a ideia ou faça a melhor versão e registre a nota.

### A6 · Construção
**Carrossel e estático (designer):**
- **Carrossel tem de 2 a 10 slides, sem exceção** (análise, 12/12): o servidor recusa acima de 10 na hora de postar ("O carrossel precisa ter de 2 a 10 slides", limite em `docs/SERVIDOR-carrossel-video.md`), e o plano de dezembro pede 7 a 10. Foi assim que o C1, aprovado, não saiu em 12/12 18h com 12 slides. "10 verdades" cabem em 10 slides (capa com a 1ª verdade ou 2 verdades por slide; a chamada pode ir no último slide junto com a 10ª ou na legenda). Confira o campo `slides` do registro antes de mandar ao painel; o Guardião confere todo carrossel dos próximos 7 dias.
- Siga a skill `carrossel-otaviohenriqve`. **O motor atualizado fica em `engine/` deste repositório** (template.html, render.js, brand.json, avatar.jpg): renderize com `node engine/render.js posts/<pasta>`, onde a pasta tem o `spec.json`. Os specs de exemplo dos templates T01–T20 estão no artifact https://claude.ai/artifact/677Q3YrBAmPzCAKSZ5dQsz, mas o motor de lá é antigo. A saída é 1080×1350.
- Recursos novos do motor (21/11):
  - `"grid": false` em U, D2, T, V e F;
  - `dots` no U: grade de 100 pontos com `on`, `hot` e `cap`;
  - `step` no D2;
  - no D: `title`, `pills: true` (Sim e Não, sem checkbox) e `label`;
  - no M2: `ctaLight: true` e `icon: "plus"`;
  - `visual: "notifs"` em M2 e A;
  - no TW: `bold` (quantos parágrafos em negrito), `boldSize`, `gap`, `foot` (rodapé da série) e quebra de linha com `\n` dentro do parágrafo.
- Recursos novos do motor (23/11):
  - `imgSrc` em qualquer slide (com `imgX`, `imgY`, `imgW`, `imgH`, `imgR`): uma imagem da pasta do post por cima do módulo, para ocupar vazio com elemento do tema;
  - módulo `MS` (mensagem pronta): `title`, `quote`, `body`, `quoteTop`, com `imgSrc` no meio; serve para séries "Mensagem 1, 2, 3";
  - `lineToLast: true` no T (a linha termina no último ponto);
  - stories 1080×1920: `node engine/story/render_story.js posts/<pasta>` lendo `story.json` (exemplo em `posts/2026-11-24-story-black-11h/`); o contato marca em vermelho as faixas cobertas pela interface.
- Recursos novos do motor (24/11):
  - `idxPlain: true` no I: índice gigante e paginação em off-white no escuro (para o balão ou outro elemento ser o único acento);
  - no story: `pics` (lista de `{src, x, y, w, h, r, shadow, border, cap, capY}`, imagens da pasta sem rotação), `cta` (texto grande de chamada, com `ctaTop` e `ctaSize`) e `foot` (`["esquerda", "direita"]`, rodapé de série em y 1530). Exemplo: `posts/2026-11-24-story-carrossel-black/`;
  - gráficos de conversa (balões de WhatsApp) feitos em HTML e salvos em `gfx/` com fundo transparente: deixe 30 a 40 px de folga no PNG para a sombra não sair cortada.
- Recursos novos do motor (25/11):
  - no D2: `inline: true` (número e rótulo na mesma linha, barra embaixo) e `foot`/`footTop` (fonte da pesquisa);
  - no J: `foot`/`footTop` e `itSize` (tamanho do texto das faixas);
  - no W: `ic` em cada cartão (`chip`, `tag`, `doc`), `alignTop: true` e `textTop` (textos alinhados pelo topo).
- Recursos novos do motor (26/11):
  - no W: `noIcon: true` (sem a forma no topo do cartão) e `hotCard: true` (o cartão `hot` fica todo em acento, com texto branco no claro; tira a sombra de todos);
  - no O2: `noGrid: true`, `hot` (só esse índice no acento, os outros em cinza) e `tSize` (tamanho do título de cada item).
- Recursos novos do motor (09/12):
  - no T: `ptSize` (tamanho do texto de cada ponto; padrão 27). Ponto com texto em `**…**` sai em preto, para pergunta printável.
- Recursos novos do motor (17/12):
  - no V: `aInk: true` (coluna da esquerda em off-white) e `\n` dentro da coluna da esquerda; no O2: `numX` (desloca o índice); no M2: `ctaGap` (distância entre o botão e a nota);
  - no story: `bg` (`{src, x, y, w, h}`, imagem atrás de tudo, para foto sangrada fundida no preto) e `titleX` (compensa o recuo óptico de título gigante). Exemplos: `posts/2026-12-20-story-20h-um-nome-so/` e `posts/2026-12-21-story-20h-palavra-humano/`.
- Exemplos aprovados (média ≥ 8,5): `posts/2026-11-24-black-friday-clinica/spec.json` (carrossel, 8,56) e `posts/2026-11-26-preco-explicacao/spec.json` (estático, 8,63).
- Fundamentos obrigatórios:
  - hierarquia clara;
  - margens e zona segura respeitadas;
  - nada solto ou longe demais do elemento a que pertence;
  - espaçamento consistente;
  - contraste legível;
  - nada sobreposto ou cortado;
  - acentos certos.
- **Foto (desde 29/11):** como escolher, tratar e compor foto no padrão da marca em `docs/FOTO.md` (análise da Walks).
- **Imagem nos vazios:** quando um slide de miolo tiver espaço vazio grande, coloque uma imagem que reforce a ideia do slide. O motor aceita o campo `photo` (data URI), com bordas arredondadas.
  - A capa não leva imagem, salvo se a ideia pedir.
  - **Post sobre marca, caso ou notícia real: a capa leva o objeto reconhecível** (Otávio, 28/11, post da Nivea com 20 views em 2 h). Exemplos: a latinha azul, a fachada, o produto. O olho para no que reconhece, e o reconhecimento já cria o vínculo antes da leitura. O título grande fala do caso ("A Nivea tem 500 produtos e abriu uma loja pra vender só este."), não da tese abstrata. A lição vai para o slide seguinte ou para a legenda. Formato preferido: carrossel caso → virada → lição, não estático.
    - **Marca real no post (Otávio, 10/12/2026):** post que comenta uma marca real (rebranding, campanha, caso) mostra a imagem real dela: a logo nova, a fachada, a peça da campanha, o print da notícia, sempre com crédito na arte ("Imagem: Caixa/divulgação"). Assunto do momento não é descartado por envolver marca. O que não se faz: redesenhar a logo à mão, gerar imagem falsa da marca com IA, ou usar a marca como se fosse do Otávio ou como se ela o patrocinasse.
    - Foto do objeto da marca, nesta ordem (regra do Otávio, 10/12/2026: "Temos Freepik, tem o Google pra baixar a foto"; não existe banco de fotos dele e a esteira não espera foto dele): (1) foto oficial da marca, achada na web (site, sala de imprensa, campanha), baixada e com crédito na arte ("Foto: Natura/divulgação"); (2) frame ou foto de divulgação da campanha, do filme ou do programa ligado ao caso; (3) se o Otávio mandar uma foto por conta própria, ela vale primeiro.
    - Nunca imagem de IA imitando produto ou logo de marca real, nem foto de notícia sem crédito.
  - **Imagem de rapport (Otávio, 10/12/2026: "O que gera rapport: Marcas, Filmes e Cultura Pop! De resto nem gasta energia."):** a imagem principal de cada peça é de **marca, filme, série, programa ou cultura pop** que o dono de negócio brasileiro reconhece na hora (ex.: rebranding da Caixa, Shark Tank Brasil, Black Mirror, campanha de Natal da Natura), sempre com crédito legível e ligada ao texto da própria arte. Se a ligação pedir, o texto muda junto com a imagem. Fontes: site e sala de imprensa da marca, notícias, divulgação de filme e série (og:image das matérias), prints públicos.
  - **Pinterest é a fonte principal de imagem (Otávio, 12/12/2026: "Quero do Pinterest, nem quero dos outros"; regra completa em `docs/EDICAO.md` §9).** Vale para carrossel, estático e vídeo, inclusive marca, filme, cultura pop e pessoas; ele sabe o risco de direito autoral. Como fazer:
    - Uma busca por slide, sempre em português e em inglês, com o país da marca (marca brasileira pede Brasil: "padaria de bairro", "cartaz de oferta escrito à mão", "oficina mecânica de bairro"). Fica a cena que o dono de negócio brasileiro reconhece da própria vida.
    - Só foto real e bem fotografada. Descartar: imagem com cara de IA (texto ilegível na tela ou no papel, mãos e letreiros incoerentes, luz perfeita demais), marca d'água de banco, tela em inglês ou espanhol, perfil de terceiro legível. No máximo uma "mão com celular" por peça e nada de café com latte repetido.
    - A foto não compete com o número nem com o título: caixa menor, alinhada ao topo do número, e uma linguagem só na peça (luz natural, foto real).
    - **A tarefa automática não alcança o Pinterest** (a busca precisa do Chrome do Otávio; buscar por fora do navegador é bloqueado). Então a esteira escreve no `fotos.txt` da peça, por slide, a cena desejada e as duas buscas (PT e EN), marca a peça `"imagens": "aguardando Pinterest"` no registro e avisa o Otávio. Numa conversa com o Chrome dele, as imagens são escolhidas e baixadas com `engine/pinterest/baixar.py` para `otahstudio-brutos/imagens/<id>/`, e a peça segue para o A7.
  - **Banco de imagem genérico (Freepik) não conta como rapport.** Só serve de fundo neutro, nunca como a imagem da peça. Pessoa genérica sorrindo, mão com celular, reunião de escritório: não entram.
  - **Rótulo de IA (regra da Meta desde 02/12/2026):** foto, vídeo ou áudio realista feito ou alterado com IA (clone do HeyGen, voz sintética, imagem gerada que pareça foto) só sai com o rótulo de IA marcado na publicação. Sem rótulo, o post deixa de ser recomendado a quem não segue (Explorar, sugestões de Reels e do Feed), e quem repete pode ter o perfil inteiro tirado das recomendações. Edição leve (cor, desfoque de fundo) e conteúdo claramente estilizado (desenho, animação, motion) não precisam. O registro da peça marca `ia_realista: true` quando houver, e o publicador confere antes de subir. Fonte: Zeeng, a partir da Central de Transparência da Meta (https://zeeng.com.br/meta-limita-alcance-conteudo-ia-sem-rotulo/).
  - **Portão antes do painel:** o revisor A7 (subagente separado) dá duas notas de 0 a 10 a cada arte com imagem: rapport (é marca/filme/pop reconhecível e conversa com o texto?) e layout (margem de 80 px, respiro de 48 px entre blocos e antes do rodapé, crédito com pelo menos 18 px). As duas precisam de 8 ou mais. Arte que não passa não vai para o painel nem para o Otávio, nem como "versão provisória". Quem fez nunca dá a nota da própria imagem.
  - **Toda capa de carrossel e todo slide de caso levam imagem de rapport; peça sem isso não vai para o painel.**
  - **Download:** o ambiente precisa ter liberados na rede os domínios das imagens (Freepik/Magnific e os sites das marcas). Se o download for bloqueado, a peça não cai para ilustração: a esteira avisa o Otávio em 1 linha, com o link da foto escolhida, e segura a peça.
  - Se usar imagem gerada por IA com aparência realista, diga isso na legenda.
- **Sem repetir layout:** compare com as `assinatura` das 10 últimas peças no `registro.json`. A capa e a sequência de módulos não podem repetir. Varie a composição dentro da identidade:
  - fundo claro ou escuro;
  - grid;
  - tipo de capa;
  - blocos de número, lista, comparação, citação ou foto.
- Paleta: preto, branco e off-white, com acento lime #D4FF3A ou azul #1F4FFF. Vermelho #E5484D só para marcar erro.


**Estático estilo tweet (TW), padrão definido pelo Otávio em 21/11:** igual a um print real de tweet. Texto em peso normal, num tamanho só (`size` 54), em parágrafos corridos. Sem negrito, sem lista com setas, sem rodapé da série e sem acento colorido: é a simplicidade que gera conexão. Referência: `posts/2026-11-26-preco-explicacao/`. O revisor de qualidade não deve descontar pontos por vazio, falta de acento ou falta de rodapé nesse formato.

**Reel:**
- Mande o roteiro para o Otávio gravar.
- Quando o vídeo bruto chegar, a edição segue a skill `edicao-video-otaviohenriqve`:
  - cor: preto e branco com contraste; só a pele e os lábios ficam quentes e saturados;
  - legenda: Inter SemiBold, uma palavra por vez, lime no fundo escuro e azul no fundo claro;
  - zona segura e exportação SDR na resolução original.
- Se o Otávio usar o clone de IA (HeyGen), faça a pós-produção: cortes, tela dividida se fizer sentido, legenda e cor no mesmo padrão.

### A7 · Revisor de qualidade (subagente que olha as imagens ou assiste o vídeo)
**Arte**, nota de 0 a 10 em cada critério:
- composição e hierarquia;
- alinhamento, margens e zona segura;
- espaçamento (nada solto);
- legibilidade e contraste;
- fidelidade à marca;
- novidade do layout em relação ao registro;
- uso de imagem;
- acabamento: nada sobreposto, cortado ou com erro de texto.

**Vídeo**, nota de 0 a 10 em cada critério:
- qualidade técnica: resolução, nitidez, SDR;
- correção de cor (look Otávio);
- pele e lábios;
- legenda: sincronia, posição, zona segura, fonte;
- cortes e ritmo;
- áudio: nível (-14 LUFS), ruído, efeitos sonoros e música na medida;
- gancho na tela no primeiro segundo;
- retenção: algo novo na tela a cada 1,5 a 2 s, sempre ligado ao que está sendo dito;
- camadas e motion: texto, elementos, recorte e profundidade com acabamento profissional;
- critério: as técnicas escolhidas fazem sentido para a mensagem e para a marca (saber fazer tudo, usar só o que serve);
- cartela final.

Para passar, a **média precisa ser ≥ 8,5 e nenhum critério pode ficar abaixo de 7**. Se não passar, volte para a construção com os comentários, no máximo 2 vezes.

### A8 · Aprovação do Otávio
1. Suba a mídia em `posts/AAAA-MM-DD-<tema>/` no repositório (01.png…, legenda.txt e notas.json com todas as notas) e faça o push. As URLs públicas são `https://raw.githubusercontent.com/otavio6/otahstudio-midia/main/posts/<pasta>/<arquivo>`. O agendador posta exatamente esses arquivos: carrossel = `01.png` até o número de `slides`; estático = `01.png`; reel = o arquivo do campo `video` (e `capa`, se houver). A legenda é o `legenda.txt`.
2. Registre a peça (A9) com `status: rascunho`, `versao: 1`, `data` e `horario`. Escolha o horário pela `getBestTimeToPostByNetwork` do Metricool e por `aprendizados.md`, a pelo menos 4 h de outro post do dia (dois reels no mesmo dia podem, com 4 h de distância; evite só temas que brigam no mesmo dia). **Não crie post no Metricool**: o Metricool fica só para os dados. A peça já aparece amarela no painel, com os botões Aprovar e Refazer.
3. Mande **uma mensagem só** com todas as peças do dia, numeradas. Cada peça leva:
   - a prévia (imagem com os slides lado a lado, via SendUserFile);
   - o tema e a fonte;
   - a nota de potência, a de copy e a de qualidade;
   - a legenda;
   - o horário proposto.
4. Os roteiros de reel vão na mesma mensagem, prontos para gravar.
5. Termine com: **"Aprove no painel (botão Aprovar) ou responda 'ok' para tudo, 'ok 1,3' para algumas, ou diga o que mudar."**

Depois da resposta no chat:
- **ok:** para cada peça aprovada, chame `painel_aprovar` com o `id` (e `quando`, se ele pediu outro horário). O servidor posta sozinho no horário. Atualize o registro para `status: agendado`.
- **Ajuste:** refaça, suba de novo, some 1 na `versao` e mande uma nova prévia.
- **Sem resposta:** nada vai ao ar. A peça continua amarela no painel até ele decidir.
- Para desfazer uma aprovação, use `painel_cancelar` (ele também pode cancelar pelo painel).

### A6b · Stories (todo dia)
Faça 1 item de story por dia com 2 a 4 telas, em PNG 1080×1920 (`01.png`, `02.png`…), com o mesmo visual das artes (fonte, cores, avatar). Deixe 250 px livres em cima e 340 px embaixo, porque a interface do Instagram cobre essas áreas.
- **Limite da API da Meta:** story publicado pela API não aceita figurinha: nada de enquete, caixinha, link, música ou menção clicável. Nunca escreva "vote na enquete" ou "clique no link". Use chamadas que funcionam sem figurinha: "responde aqui no direct", "manda BLACK no direct", "post novo no feed, corre lá".
- **Tipos que funcionam:** bastidor do dia (frase curta e real), prova (print de resultado sem dado de cliente nem de paciente), chamada para o post do feed, contagem das vagas da Black (só números verdadeiros que o Otávio confirmou), pergunta aberta respondida por direct.
- **Registro:** `formato: "story"`, `slides: N`, `titulo` curto, `data` e `horario` (manhã, entre 8h e 10h, ou no fim da tarde). Story não tem legenda, então não precisa de `legenda.txt`.
- **Revisão:** o revisor de qualidade (A7) olha as telas com a mesma régua das artes, mais um critério: a leitura dura até 3 segundos por tela.

### A8b · Reels (o Otávio grava, Claude edita)
Antes de editar, leia `docs/EDICAO.md` (o método do editor sênior: eixo, mapa de ocupação, quadros-chave, contraste pela cor do fundo e revisão lado a lado com a referência).
Quando o Otávio mandar o vídeo bruto no chat, ponha o reel como `status: gravado` (cinza no painel), edite com a skill `edicao-video-otaviohenriqve` e exporte MP4 H.264 vertical 1080×1920. Depois:
1. suba `posts/<id>/video.mp4`, `capa.jpg` (opcional) e `legenda.txt`;
2. no registro, ponha `status: rascunho`, `video: "video.mp4"`, `capa: "capa.jpg"` se houver, `trial: true` se for Trial Reel, `data` e `horario`;
3. faça push e avise o Otávio: o reel aparece no painel com o player, e ele aprova ou pede para refazer por lá.

### A9 · Registro
Para cada peça, acrescente ao `data/registro.json`:

```json
{"id":"2026-11-23-post-de-clinica","data":"2026-11-23","formato":"carrossel","tema":"...","fonte":"https://...","angulo":"crença errada","metodo":"PAS","gancho":"...","ganchos_reserva":["...","..."],"assinatura":"capa:frase-grande-escura | numero | lista | foto-direita | cta-claro","notas":{"potencia":8.2,"copy":8.9,"qualidade":9.0},"metricool":{"id":0,"uuid":"","horario":"2026-11-23T18:00:00"},"status":"rascunho|agendado|publicado|recusado|reprovado|roteiro|gravado","instagram_media_id":null,"permalink":null,"horario":"HH:MM","titulo":"nome curto para o calendário","slides":6}
```

Para reels, inclua também `"roteiro": {"tela": "texto do gancho na tela", "fala": ["frase 1", "frase 2"], "tipo": "seguidor/cliente"}`. O **painel do Otávio** (ig.otahstudio/painel) lê este arquivo para montar o calendário. Sem `data`, `horario`, `titulo` e `status` certos, a peça não aparece no calendário.

Faça commit e push.

---

## PARTE B · Esteira de análise (todo dia, à noite)

1. **Conferir postagem.** Chame `painel_decisoes` e `list_recent_media` (conector Instagram OTAHSTUDIO). Para cada peça com aprovação publicada, ponha no registro `status: publicado`, `instagram_media_id` e `permalink`. Aprovação programada vira `status: agendado`. Se uma postagem deu erro, ou se passou do horário e não saiu, avise o Otávio em 1 linha.
2. **Foto do dia.** Puxe no Metricool (`getAnalyticsDataByMetrics`) os dados de todos os posts e reels dos últimos 30 dias:
   - posts: IGPO02 data, IGPO03 legenda, IGPO28 views, IGPO14 alcance, IGPO29 seguidores;
   - reels: IGRE02, IGRE03, IGRE23 views, IGRE11 alcance, IGRE21 compartilhamentos, IGRE12 salvamentos, IGRE24 tempo médio assistido, IGRE30 taxa de pulo; reel do dia ainda não aparece no Metricool: leia o pulo no conector (`media_insights` com `reels_skip_rate`; em 19/12 bateu com o Metricool em 3 de 3 reels) e marque como parcial até 48 h;
   - conta: IGEV01 seguidores, IGEV43 ganhos, IGEV44 perdidos, IGEV06 alcance.
   - **toques no link da bio = `website_clicks`** no `account_insights` (análise, 29/12): `profile_links_taps` conta só os botões de contato (endereço, ligar, e-mail, texto) e dá 0. A análise de 28/12 gravou 0 toques num dia que teve 4 (achado do debate, 29/12 22h13).

   **Alcance do dia lido às 23h é parcial** (Guardião, 17/12): o número da conta ainda muda de madrugada (quase sempre sobe). Marque o dia de hoje como aberto, releia os 2 dias anteriores (alcance, views e visitas) e use só dia fechado em média, comparação e experimento. Dado: 08/12 foi gravado com 82 e fechou em 96; 09/12, 55 → 63; 10/12, 48 → 69; 16/12, 22 → 33 às 04h40. O erro é maior nos dias com reel às 18h, justo os que decidem o mix. Pelo conector, 17/12 ainda vinha vazio às 04h40: o dia da Meta parece virar por volta das 5h de Brasília (inferência), e não às 21h, como dizem as notas antigas em `data/performance/`.

   Salve tudo em `data/performance/AAAA-MM-DD.json`, com `"analisado_em": "AAAA-MM-DDTHH:MM-03:00"`. O arquivo **sempre** traz `"conta": {"seguidores": N}` no nível de cima, com o número do dia (o painel monta o gráfico de crescimento com esse campo). Ao atualizar o `status` de um item no registro (agendado, publicado), o painel muda de cor sozinho. Cada post é acompanhado por 30 dias, dia a dia.
3. **Aprendizados.** Reescreva `data/aprendizados.md` (topo: data e hora da análise) com:
   - o placar: seguidores, ganho do dia, da semana e do mês, e quanto falta para 1.000;
   - o top 5 e o bottom 5 por alcance, compartilhamento, salvamento e seguidores, cruzando com ângulo, método, formato, gancho, assinatura e horário do registro;
   - o que funciona e o que não funciona, como regras curtas baseadas em dados ("gancho com número: alcance 2,1× a média em 6 posts");
   - o que testar a seguir: até 3 hipóteses.
4. Faça as contas rodando código, nunca de cabeça. Nada de número inventado: se faltar dado, diga que falta.
5. **Edição dos reels.** Para cada reel com ficha `edicao` no registro, cruze a ficha com as métricas: taxa de pulo (gancho), tempo médio assistido e porcentagem assistida (meio), replays e comentários (fim), compartilhamentos, salvamentos e seguidores (espalhar). Atualize a seção "Vídeo" de `data/aprendizados.md`: o que funciona, o que não funciona, o teste em andamento e o placar de cada variável. Regra só com 3 ou mais reels a favor (veja `docs/EDICAO.md`, seção 7).
5b. **Banco de ganchos.** Para cada reel com 48 h ou mais, registre em `data/ganchos.md` o gancho, o `gancho_tipo`, o ângulo, a taxa de pulo e o tempo médio, e marque vencedor ou descartado quando houver 3 reels do mesmo tipo (regras em `docs/ROTEIRO.md`). Leia o relatório mais recente de `data/olheiro/` e cruze os padrões de fora com os nossos.
5c. **Reel todo dia.** Confira se os próximos 7 dias têm pelo menos 1 reel cada (gravado ou roteiro). Se faltar, avise o Otávio em 1 linha com os dias vazios.
6. **Voz do público.** Copie para `data/voz-do-publico.md` as frases reais de comentários e directs do dia, sem nome nem @, organizadas por tema (veja `docs/COPY.md`, seção 10).
7. **Leads e comentários.** Chame `painel_leads` e `painel_comentarios`. Atualize as sugestões de `data/respostas.json` (mesmas regras do A0). Conte quantos leads estão com status `novo` e quantos comentários estão sem resposta há mais de 12 h.
8. Faça commit e push.
9. **Mensagem para o Otávio:** só se houver algo relevante: post que estourou, falha de publicação, queda forte, **lead novo** (cite o @ e o que a pessoa disse, em 1 linha cada) ou comentário esperando há mais de 12 h. Às **sextas**, mande sempre o placar da semana: seguidores, quanto falta, campeão, pior e até 3 ajustes.

---

## Conector Instagram OTAHSTUDIO (API oficial da Meta)

O Otávio conectou um servidor MCP próprio, que aparece como as ferramentas `Instagram_OTAHSTUDIO`. A cota é de 100 publicações a cada 24 h. Esse conector **publica na hora**: ele não agenda.

- **Leitura (use à vontade):**
  - `account_overview`: seguidores e cota;
  - `list_recent_media`: posts com id, link, curtidas e comentários;
  - `media_insights`: reach, views, saved, shares e total_interactions por post;
  - `account_insights`: métricas da conta no período;
  - `list_comments`: comentários de cada post.

  A esteira de análise (Parte B) usa essas ferramentas como fonte principal, com o Metricool como reserva. `list_comments` também serve para achar leads: quem comentou palavra-chave ou pediu diagnóstico. Liste essas pessoas para o Otávio responder.
- **Painel e agendador:** `painel_decisoes` (o que ele aprovou, o que foi postado, o que pediu para refazer e as legendas que editou), `painel_aprovar` (só depois do "ok" dele no chat) e `painel_cancelar`. O agendamento é sempre por aqui, nunca pelo Metricool.
- **Social:** `painel_comentarios` (comentários sem resposta), `painel_leads` (leads com status e histórico), `painel_ideias` e `painel_marcar_ideia`. A esteira só escreve sugestões. Quem responde comentário e direct é o Otávio, pelo painel.
- **Publicação direta** (`publish_carousel`, `publish_image`, `publish_reel`, `publish_story`): a esteira **não usa**. Só em pedido explícito do Otávio no chat para postar algo na hora, como um story.
- **Responder comentários** (`reply_comment`): a esteira não usa. As respostas saem pelo painel, com o clique do Otávio. **Exceção (05/12):** palavra-comentário dos posts é respondida pelo servidor, sozinho, com o material de `data/palavras-chave.json` (ver `docs/SERVIDOR-palavras-chave.md`). Toda palavra nova de um roteiro precisa entrar nesse arquivo, com o PDF pronto, antes do post sair.
- **Segurança:** nunca repita tokens ou links com `access_token` em mensagens, arquivos ou commits.

---

## Limites técnicos

- **Metricool:** só para dados (análise e melhor horário). O plano grátis não limita mais a quantidade de posts, porque quem posta é o agendador do servidor. A cota da Meta é de 100 posts por 24 h.
- **Carrossel com motion:** `node engine/motion_carrossel.js posts/<id>` gera um vídeo por slide em `posts/<id>/motion/` (pedido do Otávio, 25/11). Só marque `"motion": true` no registro depois que o servidor aceitar slide em vídeo (pedido em `docs/SERVIDOR-carrossel-video.md`). Até lá, o carrossel sai com as imagens.
- **Daqui não dá para enviar arquivo direto para outro servidor.** A mídia sempre passa pelo GitHub, neste repositório público.
- **Repositório:** clone com `--depth 1` e faça push com `git -c push.negotiate=true push`.
- **Erros:** se algo der errado no push ou no Metricool, não fique tentando em loop. Entregue os arquivos e diga o erro em 1 linha.
