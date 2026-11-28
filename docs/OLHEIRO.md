# Olheiro: o que está performando lá fora, traduzido para a identidade do Otávio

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

## De onde ele tira os vídeos (em ordem)

1. **O que o Otávio mandar.** Reel que ele achou bom, salvo como ideia no painel (`painel_ideias`) ou enviado no chat (print ou link). É a fonte mais valiosa, porque é o gosto dele. Exemplo: o reel "Embarrassingly simple way to turn content into clients" (escada de blocos), mandado em 28/11.
2. **Contas de referência** (`data/olheiro/contas.md`): lista de @ de marketing, marca e negócio, em português e em inglês, que o Otávio aprova. Precisa do pedido 5 no servidor.
3. **Hashtags e buscas do nicho** (#marketingdigital, #branding, #empreendedorismo…): top posts por hashtag. Precisa do pedido 5 no servidor e, para hashtag, de permissão extra da Meta.
4. **Busca na web:** matérias e listas de reels virais de marketing, tendências da semana, Creative Center do TikTok. É a fonte mais fraca, porque quase nunca traz o vídeo nem o número.

## O que falta no servidor (pedido 5, em `docs/SERVIDOR-carrossel-video.md`)

Sem isso, o olheiro só tem as fontes 1 e 4.
