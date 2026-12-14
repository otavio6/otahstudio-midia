# Aprendizados · atualizado em 2026-12-13 23:40 (-03:00)

Fonte: **a API da Meta pelo conector Instagram OTAHSTUDIO falhou a noite toda** ("fetch failed" em account_overview, account_insights, media_insights e list_recent_media, 23h18 e 23h25; a varredura de comentários e directs do servidor deu o mesmo erro às 02h19 UTC). O painel respondeu (decisões, brutos, leads, comentários). Números de peça vieram do Metricool (brandId 8094677: 10 reels e 12 posts de feed dos últimos 30 dias); o Metricool ainda não tem a linha de 13/12 da conta e não devolve stories. Seguidores de hoje: 139, leitura do Guardião pela API às 04h45. Contas feitas em código; dados em `data/performance/2026-12-13.json`.

## Placar · meta atual: 200
- Seguidores: **139** (04h45; sem leitura noturna). Faltam **61** para 200 (e 861 para 1.000).
- Ganho do dia: **sem leitura** (0 entre 12/12 23h e 13/12 04h45). Semana (06/12→13/12): **+2** (137→139). Desde 13/11: **+5** (134→139).
- Ritmo: **0,29 por dia** nos últimos 7 dias e **0,17** desde 13/11. Para bater 200 em 31/12: **3,4 por dia** durante 18 dias (14 a 31/12), quase 12× o ritmo atual.
- **Meta da semana (145 até 13/12): não saiu (139).** Próximo checkpoint: 160 até 20/12 (revisão em 18/12: abaixo de 150, dobrar o que venceu e rever o pago). O Guardião (13/12) concluiu que 200 até 31/12 não é alcançável no ritmo atual e propôs remarcar para 31/01; a decisão é do Otávio.
- Qual peça trouxe seguidor: **nenhuma com medida** (IGPO29 = 0 nas 12 peças de feed; a API não dá follows por reel).
- **Saiu hoje:** story 10h ("mensagem de Natal pra lista inteira?"), às 10h01, na v2 aprovada. Métricas sem leitura.
- **Gravação:** 0 brutos desde 30/11 (14 dias). 3º dia seguido sem reel (11, 12 e 13/12); 14/12 também fica sem.
- Leads: painel **vazio**, mas com erro na leitura de comentários e directs. Comentários pendentes: **sem como afirmar** (o painel devolveu lista vazia com erro).
- Lista de seguidores (quem entrou e quem saiu): **não comparada**; `otahstudio-brutos` não está liberado para esta tarefa agendada (10º dia, GitHub 403).

## Por andar
| Andar | Formato | Peças | O que mede | Resultado | Falta |
|---|---|---|---|---|---|
| Topo | reel | 0 novos (5 relidos) | alcance de quem não segue, seguidores | **Teste 07: 90** (Metricool, ~77 h; 89 no conector em 12 e 13/12): **parou de subir**. Teste 03 83, Teste 01 55, Teste 06 49, Teste 02 31 | não seguidores e follows por reel (a API não entrega; hoje nem respondeu) |
| Meio | story | 1 (10h01) | respostas e toques | publicado; sem leitura | métricas do story (API fora; Metricool sem stories) |
| Fundo | carrossel | 0 | directs, conversas | C3 11 de alcance, 0 follows; leads 0 (leitura com erro) | directs (servidor não leu) |

- **Por molde:** nenhum reel novo. **M4** segue 1 vitória (Teste 07) e 1 derrota (Teste 02), não seguidas: em teste. **M16:** sem reel (lote G3 não gravado).
- **Por fonte:** @thiagoreis e @thechrisdo (M4) seguem **1 × 1** (`data/olheiro/contas.md`). Casa: sem reel novo.

## Ranking dos últimos 30 dias (posts e reels; amostra pequena: sinal, não regra)
Janela 14/11–13/12. Reels com o pulo e o tempo médio do Metricool de hoje.

| Peça | Formato | Data/hora | Alcance | Views | Salv. | Compart. | Tempo médio | % assistido | Pulo |
|---|---|---|---|---|---|---|---|---|---|
| **"qualquer coisa me chama" (Teste 07)** | reel | 10/12 18:01 | **90** | 130 | 0 | 0 | **14,1 s** | 22,2% | 54,1% |
| tem concorrente pior que você cobrando mais caro | reel | 29/11 18:20 | 87 | 131 | 0 | 0 | 8,1 s | 22,0% | 66,3% |
| venda parada no WhatsApp (Teste 03) | reel | 08/12 13:51 | 83 | 135 | 0 | 0 | 10,9 s | **40,4%** | **53,5%** |
| deu desconto na Black? fevereiro | reel | 28/11 14:02 | 69 | 106 | 0 | 0 | 12,9 s | 18,2% | 65,3% |
| 45% sem desconto real | reel | 25/11 12:02 | 58 | 101 | 0 | 0 | 9,6 s | 17,5% | 66,1% |
| cada post de um jeito (Teste 01) | reel | 08/12 18:01 | 55 | 99 | 0 | 0 | 7,3 s | 32,1% | 58,7% |
| antes do anúncio, o WhatsApp do atendimento | reel | 28/11 10:01 | 54 | 94 | 0 | 0 | 9,5 s | 18,2% | 55,2% |
| vive de indicação (Teste 06) | reel | 09/12 12:01 | 49 | 71 | 0 | 0 | 5,6 s | 26,7% | 63,5% |
| seus clientes de seis meses atrás | reel | 30/11 10:02 | 34 | 84 | 0 | 0 | 7,2 s | 19,2% | 72,1% |
| "vou pensar" (Teste 02) | reel | 10/12 12:01 | 31 | 51 | 0 | 0 | 6,1 s | 10,6% | 67,6% |
| cliente que te ama e zero avaliação | estático | 01/12 10:00 | 27 | 75 | — | — | — | — | — |
| o novato copia | carrossel | 30/11 18:01 | 20 | 74 | — | — | — | — | — |
| WhatsApp 3 mensagens | carrossel | 25/11 18:01 | 19 | 63 | — | — | — | — | — |
| "achei caro", Black em clínica, "alguém bom em" | feed | 24–29/11 | 16–18 | — | — | — | — | — | — |
| C2, "qual o valor?", atendente, 3 opções, Nivea | feed | 27/11–09/12 | 13–14 | — | — | — | — | — | — |
| mesmo serviço, mesmo R$ 2.500 (C3) | carrossel | 11/12 18:01 | 11 | 49 | — | — | — | — | — |

- **Top 5 por alcance:** Teste 07 90, concorrente 87, Teste 03 83, fevereiro 69, Black 58 (todos reels). **Bottom 5:** C3 11, 3 opções 13, Nivea 13, C2 14, "qual o valor?"/atendente 14 (todos feed).
- **Compartilhamento, salvamento e seguidores:** sem como ranquear: **0 salvamentos e 0 compartilhamentos nos 10 reels; 0 follows nas 12 peças de feed** (Metricool).
- **Medianas para moldes (8 reels com 48 h+, fora os M4):** alcance **56,5**, tempo médio **8,8 s**, % assistido **20,6%**, pulo **64,4%** (Teste 06 e Teste 01 baixaram 1 ponto no Metricool).
- **Médias de alcance (30 dias):** reels 61,0 × feed 16,3: **3,7×**. Dias com reel novo 60,9 × sem 20,3 (13 dias; 13/12 fora por falta de leitura): **3,0×**.

## O que funciona (com dados)
1. **Reel é o único formato que sai da bolha.** Os 10 primeiros por alcance são reels; nenhuma peça de feed passou de 27.
2. **"Venda que esfria no WhatsApp" é o assunto que mais segura:** os 3 menores pulos da conta são dele (Teste 03 53,5%, Teste 07 54,1%, orçamento 55,2%), e 2 deles estão no top 3 de alcance.
3. **Gancho com a dor do dono falada na 1ª frase + tela que repete** (vencedor provisório, `docs/ROTEIRO.md`): 4 reels a favor (Teste 03, 01, 06, 07). O Teste 02, que abre explicando o mecanismo, tem o 2º pior pulo (67,6%).
4. **Reel às 18–19h** (E5, regra desde 11/12): mediana 84 × 48 às 12h.
5. **Pedido pequeno é aprovado na hora** (E12): para aprovar, funciona; para gravar, não (E16, 0 de 3).

## O que não funciona (com dados)
1. **Ficar sem gravar derruba tudo:** 10 de 13 dias de dezembro sem reel; 14 dias sem bruto; 3 pedidos de gravação (selfie, lote, 1 roteiro) deram 0 vídeos.
2. **Reel bom para de alcançar sozinho em ~3 dias:** o Teste 07 subiu de 39 (5 h) para 84 (29 h) e 89 (53 h) e parou em 89–90. Sem reel novo ou pago, a conta some do Explorar.
3. **Feed não cresce a conta:** 12 peças em 30 dias, alcance 11 a 27, 0 follows.
4. **Aprovação na versão errada derruba post:** C1 caiu por 12 slides; o C5 segue com a aprovação da v1 e o registro na v3.
5. **Palavra-comentário sem audiência:** 0 comentários com palavra em 7 posts.
6. **Depender de uma só porta para os dados:** hoje a API da Meta pelo conector caiu e a noite ficou sem seguidores do dia, alcance da conta, story, comentários e directs.

## O que testar a seguir (até 3)
1. **Gravar 1 reel, não 7:** o Havaianas até 14/12 12h (sai 15/12 18h). Se não vier, o E16 fecha amanhã e a escolha "reel sem rosto montado pela edição × esperar a gravação" vai ao Otávio.
2. **Pago de R$ 100 (E17) no Teste 07 a partir de 14/12:** o orgânico dele parou em 90; é o único reel com vitória de 48 h.
3. **3º reel M4 como cena de WhatsApp** no próximo lote.

## Lições da primeira revisão independente (21/11, 3 carrosséis reprovados)
Notas de copy entre 6,1 e 6,3 e de visual entre 6,4 e 7,1. Os problemas se repetiram nos três:
1. **Tema batido** ("não copie o concorrente", "efeito halo", "assim não / assim sim" de fontes) não se destaca. É preciso um ângulo novo ou uma prova própria.
2. **Gancho sem tensão.** Pergunta de sim ou não e frase abstrata não funcionam. Use dinheiro, número, conflito, ou chame o público pelo nome ("dono de clínica", "dentista").
3. **Nicho ausente.** Os exemplos precisam parecer post de clínica de verdade (foto de consultório, oferta, preço), e não esqueletos genéricos.
4. **Zero prova.** Inclua um bastidor ("nas marcas de saúde que eu dirijo, o primeiro item auditado é…"), um número ou um antes e depois real.
5. **Último slide fraco.** Não deixe vazio grande. Precisa ter algo salvável (checklist ou teste), **CTA de seguir** com motivo e um gatilho de comentário.
6. **Legenda:** abra com o gancho, nunca com "Salve…" nem com data. Termine com pergunta ou palavra-chave. Use hashtags de nicho (#marketingparaclinicas, #marketingodontologico, #clinicadeestetica).
7. **Visual:**
   - o grid de fundo não pode passar por trás do texto;
   - nada encostando em outra coisa;
   - vazios grandes ganham imagem;
   - o acento lime ou azul só significa "certo" (nunca colorir o exemplo errado);
   - um acento por peça;
   - nada de dois contadores no mesmo slide.
8. **Selo de verificado:** a conta é verificada (confirmado pelo Otávio em 21/11). Manter o selo.

## Regras atuais
1. Priorize reel quando a ideia for forte; o carrossel serve para converter quem chega.
2. Gancho com conflito, número ou pergunta incômoda nos primeiros 3 s.
3. Nada de "notícia de marca famosa + lição genérica". O assunto em alta é a porta; a lição tem que doer no bolso do dono de negócio.

## Hipóteses para testar
1. Gancho provocativo em 1ª pessoa ("quase recusei um cliente por ego") contra gancho de dado.
2. Postar às 10h–12h contra 18h.
3. Carrossel com imagem nos slides de miolo contra só texto.


## Regra do Otávio (21/11/2026): legenda humana
Legenda na voz dele, em primeira pessoa, falando com uma pessoa só, coloquial como nos reels. Nunca "siga @otaviohenriqve" nem terceira pessoa. Chamada para seguir só como "me segue que…", com um motivo.

## Regra do Otávio (21/11/2026): sem cara de IA
Nada de antítese ("não é X, é Y"), pares espelhados de efeito ou fórmulas de IA, em nenhum texto. Copy parte do pensamento do público e de um ângulo claro (emocional, racional, bolso…). Guia completo em docs/COPY.md.

## Regra do Otávio (22/11/2026): régua de qualidade
Nota mínima aceitável 8 em todo critério, meta 10. Vale para arte e vídeo. O editor de vídeo precisa dominar todas as técnicas (cor, cortes, respiros, grid, tracking, recorte, VFX 2D, motion, legenda animada, zoom, tela dividida, sound design) e usar em cada vídeo só o que serve à mensagem e à marca.

## Vídeo (edição × métricas)
- **Fase atual: 1 · Gancho.** Miolo e CTA ficam no padrão até o gancho estar acertado (vencedor em 3+ reels e taxa de pulo caindo de forma consistente). Depois miolo, depois CTA.
- **Base de comparação:** reel de 06/11: alcance 201, tempo médio 13,0 s, taxa de pulo 56,1% (Metricool, leitura de 30/11).
- **Reel da Black (v5, 25/11 12:02, fechado).** Gancho visual BLACK FRIDAY em lima + pergunta-condição falada. Alcance 53, tempo médio 10,0 s de 55,1 s (**18,2%**), pulo **69,1%**, 0 compartilhamentos/salvamentos/comentários. Ponto contra.
- **Reel do orçamento parado (v2, 28/11 10:01, fechado).** Gancho falado "a primeira coisa que você deve fazer" + título ANTES DO ANÚNCIO no 1º quadro; nota do revisor 9. Alcance **47**, 85 views, tempo médio **9,5 s de 52,2 s (18,2%)**, pulo **58,0%** (+1,9 ponto sobre a base, o menor dos reels da esteira), 2 comentários. Segura melhor no começo, alcança menos.
- **Reel de fevereiro (v2, 28/11 14:02, fechado).** Gancho falado "deu desconto na Black pra vender mais?" + título DEU DESCONTO NA BLACK? no 1º quadro; nota do revisor 9. Alcance **63**, 99 views, tempo médio **13,8 s de 70,8 s (19,6%)**, o maior tempo médio da esteira, pulo **65,6%**. 2 comentários, 0 compartilhamentos apesar do "manda pra aquele amigo".
- **Reel do concorrente (v18, 29/11 18:20, fechado com 53 h).** Título CONCORRENTE / PIOR QUE VOCÊ / MAIS CARO no quadro 0 com zoom e punch-in; nota do revisor 9; 36,6 s. Alcance **82** (o maior da esteira), 116 views, tempo médio **6,1 s (16,6%)**, pulo **69,5%** (era 76,1% com 29 h), 7 curtidas, 0 comentários/compartilhamentos. Alcança mais e segura menos.
- **Reel da agenda de maio (v15, 30/11 10:02, fechado com 61 h em 02/12: alcance 24, 66 views, tempo médio 7,9 s (21,1%), pulo 75,9% no Metricool).** Leitura de 38 h: Gancho CLIENTE DE 6 MESES ATRÁS / SUMIU no quadro 0 + fala-comando "pega a lista de quem comprou de você seis meses atrás"; formato curto (37,5 s); nota do revisor 9. Alcance **23**, 64 views (2,78 por conta, a maior repetição entre os reels), tempo médio **8,1 s (21,6%, o maior % assistido da esteira)**, pulo **81,0%** com 51 views no Metricool (o maior da conta). Quem passa do gancho fica; quase ninguém passa.
- **Formato curto (≤ 37,5 s)**: concorrente 16,6% e agenda de maio 21,6% assistidos; os de 52 a 71 s ficam entre 18,2% e 19,6%. Com a leitura nova da agenda, fica **1 a favor, 1 contra** (regra só com 3).
- **Placar das variáveis (regra só com 3+ reels):** afirmação contraintuitiva falada no 1º segundo (fevereiro, concorrente): **2 a favor em alcance** (63 e 82), pulo pior que a base nos 2. Gancho visual de tema + pergunta-condição (Black): **0 a favor, 1 contra**. "A primeira coisa que você deve fazer" (orçamento): **1 reel**, menor pulo, alcance médio (47). Comando/tarefa (agenda de maio): **1 reel contra** (menor alcance e maior pulo). Formato curto: **1 a favor, 1 contra** no % assistido. Nenhuma regra ainda.
- **Leitura de 13/12 (Metricool; API da Meta fora):** nenhum reel novo. Teste 07 90 de alcance, pulo **54,1%**, 14,1 s (22,2%): parou de subir (89 no conector em 12 e 13/12). Teste 02 31, 67,6%. Pulo relido: Teste 03 53,5%, Teste 01 58,7%, Teste 06 63,5%; mediana dos 8 de base **64,4%**. **Gancho (fase 1):** vencedor provisório segue com 4 reels a favor; nada novo para medir edição.
- **Leitura de 12/12 (48 h do M4, conector + Metricool):** **Teste 07** (63,6 s, 18h01) 89 de alcance em 53 h, pulo **54,8%**, **14,2 s (22,4%)**; **Teste 02** (57,8 s, 12h01) 31 em 59 h, pulo **69,7%**, 6,1 s (10,6%). Mesma ficha de edição (lote de 30/11); muda o gancho (dor do dono × explicação do mecanismo), o assunto e o horário. **Gancho (fase 1):** o vencedor provisório passa a 4 reels a favor; a fase 1 segue até o pulo cair de forma consistente (mediana 65,0% em 10 reels, sem reel novo há 2 dias). Pulo relido: Teste 03 53,5%, Teste 01 59,7%, Teste 06 64,7%. Nenhum reel novo para medir edição.
- **Leitura de 11/12 (conector + Metricool, 1ª taxa de pulo do M4):** **Teste 07** (63,6 s, 18h01): 84 de alcance em 29 h, pulo **54,3%**, tempo médio **14,1 s (22,2%)**, 11 curtidas, 2 comentários. **Teste 02** (57,8 s, 12h01): 31 em 35 h, pulo **66,7%**, 6,4 s (11,1%). Os 2 longos têm a mesma ficha de edição (M4, lote de 30/11): o que muda é o assunto e o horário. Pulo relido: Teste 03 53,6%, Teste 01 59,7%, Teste 06 64,7%; mediana 65,0% (10 reels). **Duração (E14) fechada:** curto segura mais em %, não alcança mais; a regra de duração passa a ser o teste por faixa do `docs/ROTEIRO.md` (até 90 s). **Gancho (fase 1):** o Teste 07 abre pela dor ("qualquer coisa me chama" é onde o cliente some) e entra como 4º reel a favor do gancho vencedor provisório.
- **Leitura de 10/12 (conector + Metricool):** **Teste 02** (M4, 57,8 s, 12h01): 25 de alcance em 11,4 h, tempo médio **5,1 s (8,8%)**, 2 curtidas: o pior começo de reel da conta. **Teste 07** (M4, 63,6 s, 18h01): 39 em 5,4 h, tempo médio **15,6 s (24,6%)**, o maior em segundos da conta, 9 curtidas, 2 comentários. Teste 06 com 35 h: 47, 5,8 s (27,7%), **pulo 64,4%** (1ª leitura). Teste 03 fechou em 80 (10,5 s, 39,0%, pulo 54,9%); Teste 01 53 (7,2 s, 31,9%, pulo 59,3%).
- **Gancho (fase 1): vencedor provisório.** "Dor do dono falada na 1ª frase + tela que repete a dor com outras palavras": Teste 03 54,9%, Teste 01 59,3%, Teste 06 64,4% × mediana 64,85% (8 reels). 3 de 3 a favor, o 3º por 0,45 ponto. Regra em `docs/ROTEIRO.md` (Degrau 2). Fase 1 segue até o pulo cair de forma consistente; Teste 02 e 07 são a próxima leitura (Metricool).
- **Duração (E14), parcial:** % assistido curto × longo: 39,0 / 31,9 / 27,7 × 8,8 / 24,6. Em segundos o longo das 18h segura mais (15,6 s). Alcance na mesma idade: curto 12h 37 × longo 12h 25; curto 18h 33 × longo 18h 39. **1 a 1 no alcance**: veredito em 12/12.
- Compartilhamento: 0 nos 5 reels da esteira. Só a agenda de maio passou de 20% assistido.
- **Teste 03 (v4, 08/12 13:51, leitura de 9,6 h).** Lote da casa (30/11), 27 s, gancho falado "Quanto de venda você tá perdendo no seu WhatsApp?" + tela QUEM PEDIU PREÇO E SUMIU AINDA TÁ NO SEU WHATSAPP; caso real com número ("13 cirurgias vendidas no mês") até ~8 s; revisor 9. Alcance **64**, 109 views, tempo médio **11,2 s de 27 s (41,4%)**, 14 curtidas. Pulo: Metricool ainda sem o reel. O maior % assistido da conta.
- **Teste 01 (v4, 08/12 18:01, leitura de 5,5 h).** 22,7 s, gancho falado "Se cada post seu tem uma cor e uma fonte, o cliente não te reconhece no feed" + tela SEU FEED NÃO PARECE SEU; tomada da repetição refeita a pedido do Otávio (olhando para a câmera). Alcance **33**, 70 views, tempo médio **7,4 s (32,5%)**, 2 comentários.
- **Teste 06 (v4, 09/12 12:01, leitura de 11,5 h).** Lote da casa (30/11), 20,9 s, gancho falado "Vive de indicação? Então você depende da memória do cliente." + tela UM MÊS CHEIO, OUTRO VAZIO?; revisor 9. Alcance **37**, 56 views, tempo médio **6,2 s (29,5%)**, 6 curtidas. Pulo: Metricool ainda sem ele.
- **Leitura de 09/12 (Metricool, 1ª taxa de pulo dos reels de 08/12):** Teste 03 **55,6%** (tempo médio 10,4 s), Teste 01 **58,5%** (7,7 s). Relidos no conector: Teste 03 80 de alcance, 10,6 s (39,1%); Teste 01 52, 7,3 s (32,3%). **Gancho falado curto com a dor já na 1ª frase + tela que repete a dor: 2 reels com pulo abaixo da mediana (65,3%)**; falta 1 para regra de gancho (fase 1). Pulo atualizado dos de novembro: agenda 70,7%, concorrente 67,7%, Black 66,1%, fevereiro 65,3%, orçamento 55,2%.
- **Formato curto: 5 a favor, 0 contra no % assistido** (Teste 03 39,1%, Teste 01 32,3%, Teste 06 29,5%, agenda 20,7%, concorrente 20,6% × 17,7–18,3% dos 3 longos). Em 08/12 eram 4 a favor: (Teste 03 41,4%, Teste 01 32,5%, agenda 20,7%, concorrente 20,6% × 17,7–18,3% dos 3 longos). Regra: roteiro de reel com 20 a 30 s. Alcance por duração: E14 (Teste 06 curto × Teste 02 e 07 longos).
- Leitura de 08/12 (Metricool IGRE30, pulo atualizado): agenda 73,7%, concorrente 68,1%, fevereiro 66,2%, Black 65,6%, orçamento 57,1% (mediana **66,2%**); tempo médio mediano 9,6 s; % assistido mediano **18,3%** (durações do registro); alcance mediano **57**.
- Fila (07/12): nenhum reel novo pelo 7º dia. Teste 03 não saiu em 07/12 12h (sem aprovação) e foi para **08/12 12h** (segue como o pedido do E12); Teste 07 foi para **10/12 18h** (horário do R7 sem gravação). Reservas sem aprovação: Teste 03 e Teste 01 (08/12 12h e 18h), Teste 06 (09/12 12h), Teste 02 e Teste 07 (10/12 12h e 18h). O reel de 06/11 saiu da janela de 30 dias. Tempo médio na leitura de hoje (conector): agenda 7,5 s, concorrente 7,6 s, orçamento 9,6 s, Black 9,8 s, fevereiro 13,0 s (mediana 9,6 s).
- Fila (06/12): nenhum reel novo pelo 6º dia. Teste 02 não saiu em 06/12 12h (sem aprovação) e foi remarcado para **10/12 12h** (o dia que ficava sem reel). Reservas sem aprovação: Teste 03 (07/12 12h), Teste 07 e Teste 01 (08/12 12h e 18h), Teste 06 (09/12 12h), Teste 02 (10/12 12h). Tempo médio na leitura de hoje (conector): agenda 7,5 s, concorrente 7,6 s, orçamento 9,2 s, Black 9,8 s, fevereiro 13,0 s (mediana 9,2 s).
- Fila (05/12): nenhum reel novo pelo 5º dia. Reservas editadas e sem aprovação: Teste 02 (06/12 12h), Teste 03 (07/12 12h), Teste 07 e Teste 01 (08/12 12h e 18h), Teste 06 (09/12 12h), todos como reel normal. Reel E7 do reajuste fora (slides em sequência; o plano proíbe reel majoritariamente texto). Nada do plano gravado (G1 não aconteceu).
- Fila (04/12): Teste 03 e Teste 01 (Reels de Teste) com erro de permissão, parados até 200 seguidores. **Teste 02 (v6, agora 06/12 18h) e Teste 07 (v5, agora 07/12 18h)** seguem no painel **sem decisão do Otávio**; o Teste 07 não saiu em 04/12. Reel E7 do reajuste (05/12 15h, vídeo 7,0) também espera. De 08/12 em diante, só roteiros, nenhum gravado.
- Leitura de 03/12 (conector + Metricool IGRE30): agenda de maio 27 de alcance, pulo 76,7%, tempo médio 7,6 s; concorrente 84, pulo 69,0%, 7,6 s; fevereiro 65, 64,6%, 13,5 s; orçamento 50, 58,0%, 9,2 s; Black 55, 67,9%, 10,0 s. Todos subiram 2 a 3 de alcance hoje, sem reel novo (gente navegando no perfil: 14 visitas). Medianas para moldes (6 reels): pulo 66,3%, tempo médio 9,6 s, % assistido 19,1%; alcance (5 da esteira) 55.

- 2026-11-23 · **Fala de gente, não de relatório** (Otávio): "o consumidor percebeu" soa como IA e ninguém se identifica. Escrever como conversa, com cena e emoção ("não adianta tentar enganar o cliente, ele percebe: está namorando aquele produto faz tempo, dá um Google e acha o preço de antes"). Nunca "consumidor". Para empresário: "até você é cliente de alguma coisa". Regra em docs/COPY.md §6.

- 2026-11-23 · **Reel da Black Friday v5 aprovado pelo Otávio** ("de resto perfeito"). O que ele gostou: cenas variadas amarradas à fala (contador do estudo, gráfico de 100 quadrados, post simulado em tela dividida, balão do que o paciente pensa, loja × clínica, cartão final). Ajustes que viraram regra: moldura dele sempre centralizada; efeitos sonoros bem baixinhos, só de fundo. Processo que funcionou: storyboard antes, montagem por cenas em HTML/SVG, revisor separado que não editou (notas 3 → 6 → 6, com áudio 9 e imagem 8 na v4).

