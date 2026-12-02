# Olheiro: o que está performando lá fora, traduzido para a identidade do Otávio

> **Desde 02/12 o olheiro é a 1ª etapa do sistema viral (`docs/SISTEMA-VIRAL.md`).** Além do que está aqui: descobre 3 a 5 contas novas por dia (`data/olheiro/candidatas.md`), mede o jeito de falar (bloco `voz` do `desmontar.py`: tom, aceleração, ênfase, efeitos), dá nota de produção (edição, som, design), classifica o andar (topo, meio, fundo, pelo assunto) e entrega um roteiro adaptado por estouro aproveitável. Lê e obedece `data/decisoes.md`.

Pedido do Otávio em 28/11/2026: um agente que procure vídeos sobre marketing, marca e negócio que estão batendo muito acima da média, assista, entenda o roteiro e a edição, e traga o padrão para a nossa identidade. A ideia é testar e validar um método.

## O que ele entrega (a cada execução)

O arquivo `data/olheiro/AAAA-MM-DD.md` traz de 5 a 10 vídeos de fora. Cada vídeo tem:
- @, link e data;
- views, curtidas e comentários, e quanto isso está acima da média dos últimos 12 posts da própria conta (o "fator de estouro");
- o gancho, com as palavras exatas só como referência, no máximo 15 palavras;
- o tipo de gancho e o ângulo (tabelas de `docs/ROTEIRO.md`);
- a estrutura das batidas com tempo: gancho, cena, tensão, virada, princípio, chamada;
- a edição: cortes por segundo, tipo de texto na tela, trilha (estilo, onde entra), efeitos e duração;
- **a tradução para o Otávio:** 1 ou 2 ganchos novos no jeito dele, sobre um tema dele, com outro exemplo e outra história. Nunca a mesma fala.

Ele também atualiza `data/ganchos.md`: os padrões novos entram como "testar", com a fonte.

## Regras

- **Não copia.** Não usa fala, roteiro, imagem, música nem marca de ninguém. Só o padrão (tipo de gancho, estrutura, ritmo). Citação de até 15 palavras, só como referência interna.
- **Não baixa nem executa programa** de fora. Vídeo de terceiros, quando o servidor permitir baixar, serve só para análise (transcrição e quadros) e fica no repositório privado `otahstudio-brutos`, nunca no público.
- **Não interage:** não segue, não curte, não comenta, não manda direct.
- Fatos e números só do que ele abriu ou mediu. Se faltar o número de views, ele diz que falta.

## O ciclo: assistir → desmontar → engenharia reversa → testar → validar

Pedido do Otávio em 28/11 (11h39): o olheiro não só lista. Ele **assiste** os vídeos que mais performaram, entende a estrutura que gera o hype, faz a engenharia reversa, e **a gente testa aqui para validar**.

### 1. Escolher o que assistir
- Por conta de referência: os **3 reels de maior fator de estouro** dos últimos 30 dias (curtidas ÷ média dos 12 últimos posts da conta) **e 2 reels medianos** da mesma conta. Os medianos são o controle. Sem eles não dá para saber o que é estrutura de hype e o que é só o estilo da conta.
- O que o Otávio mandar entra sempre, antes de tudo.

### 2. Assistir de verdade (desmontar)
Para cada vídeo:
1. O arquivo vai para o repositório privado `otahstudio-brutos` em `olheiro/AAAA-MM-DD/<id>.mp4`. Sobe pelo `olheiro_baixar` (pedido 5) ou pelo vídeo/gravação de tela que o Otávio mandar.
2. `transcrever` (Whisper no VPS) dá a fala palavra por palavra com tempo.
3. `python engine/olheiro/desmontar.py VIDEO PASTA --transcricao palavras.json --rotulo "@conta · fator 4,2"` mede:
   - as mudanças na tela, com o tempo de cada uma e a força (corte forte ou outra mudança);
   - de quanto em quanto segundos aparece algo novo, e o trecho parado mais longo;
   - a 1ª palavra, as palavras por segundo e as pausas (onde e antes de qual palavra);
   - os picos graves (batida, impacto, entrada de trilha) e se há música por baixo da fala;
   - onde a fala acaba e quanto dura a cartela.
   Ele também gera `linha_do_tempo.md` (segundo a segundo), `folha_gancho.jpg` (0 a 3 s) e `folha_cortes.jpg` (um quadro depois de cada mudança).
4. O agente **olha as duas folhas e lê a linha do tempo junto**. Escreve a ficha do vídeo:
   - as batidas com tempo: gancho, cena, tensão, virada, princípio e chamada;
   - o que aparece no quadro 0;
   - onde está o pico e o que acontece nele (som, imagem e texto);
   - como o loop é aberto e onde é fechado.

### 3. Engenharia reversa (o porquê do hype)
O agente compara os 3 que estouraram com os 2 medianos da mesma conta e responde:
- **O que os que estouraram têm e os medianos não têm?** Só entra o que aparece nos 3 (ou em 2 de 3) e falta nos medianos.
- **Qual o mecanismo?** Escolhe um destes:
  - curiosidade (pergunta sem resposta);
  - conflito ou inimigo;
  - identificação ("isso sou eu");
  - contraste visual ou objeto;
  - número que choca;
  - prova (antes e depois, print);
  - humor;
  - status ou aspiração.
- **Onde ele acontece no tempo?** O segundo exato.

O resultado é um **molde**: uma receita de estrutura sem nenhuma fala, imagem ou música de ninguém. Exemplo de molde: "objeto físico na mesa no quadro 0 + frase de conflito em 1 s + revelação do objeto em 18 s + princípio em 1 frase + cartela". Cada molde entra em `data/moldes.md` com status **testar**, as medidas que o sustentam e o link dos vídeos.

### 4. Testar aqui
- Cada molde vira **1 roteiro do Otávio**, num tema dele, com a história dele. O roteirista marca `edicao.molde` no `registro.json`.
- Muda só a estrutura. O ângulo e a duração ficam parecidos com os nossos reels de controle, para comparar.
- Publica como Trial Reel quando der, senão no feed normal.
- Medidas depois de 48 h, comparadas com a **mediana dos nossos últimos 10 reels**:
  - taxa de pulo (quem sai nos 3 primeiros segundos);
  - tempo médio assistido e % assistida;
  - compartilhamentos e salvamentos por 1.000 de alcance;
  - alcance de quem não segue.

### 5. Validar
- **Molde vencedor:** ganha da mediana em pelo menos 3 das 5 medidas em **3 reels diferentes**. Aí vira regra em `docs/ROTEIRO.md` e passa a fazer parte dos 80% do formato padrão.
- **Descartado:** perde em 2 reels seguidos.
- Um molde por vez em teste por semana, no máximo 2, para não misturar o efeito.
- A análise noturna atualiza `data/moldes.md` e avisa o Otávio quando um molde vence ou cai.

### Ritmo
- **Todo dia (5h41):** lista os estouros da véspera nas contas de referência.
- **Segunda e quinta:** assiste e desmonta os 3+2 da semana e entrega até 2 moldes novos para os roteiros do lote seguinte.

## De onde ele tira os vídeos (em ordem)

1. **O que o Otávio mandar.** Reel que ele achou bom, salvo como ideia no painel (`painel_ideias`) ou enviado no chat (print ou link). É a fonte mais valiosa, porque é o gosto dele. Exemplo: o reel "Embarrassingly simple way to turn content into clients" (escada de blocos), mandado em 28/11.
2. **Contas de referência** (`data/olheiro/contas.md`): lista de @ de marketing, marca e negócio, em português e em inglês, que o Otávio aprova. Precisa do pedido 5 no servidor.
3. **Hashtags e buscas do nicho** (#marketingdigital, #branding, #empreendedorismo…): top posts por hashtag. Precisa do pedido 5 no servidor e, para hashtag, de permissão extra da Meta.
4. **Busca na web:** matérias e listas de reels virais de marketing, tendências da semana, Creative Center do TikTok. É a fonte mais fraca, porque quase nunca traz o vídeo nem o número.

## O que falta no servidor (pedido 5, em `docs/SERVIDOR-carrossel-video.md`)

Sem isso, o olheiro só tem as fontes 1 e 4, e só consegue assistir os vídeos que o Otávio mandar.

Enquanto o pedido 5 não sai: o Otávio manda o vídeo no chat (o arquivo ou uma gravação de tela do celular) e o desmonte roda na hora.
