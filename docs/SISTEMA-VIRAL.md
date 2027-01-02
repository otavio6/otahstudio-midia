# Sistema viral · o ciclo que roda sozinho todo dia

> **PLANO DE DEZEMBRO EM VIGOR (decisão do Otávio, 05/12): `docs/PLANO-DEZEMBRO.md` manda no calendário, nos formatos, nos horários (12h e 18h–19h), nos temas e nas palavras-comentário de 06/12 a 31/12.** Olheiro, roteirista, criação e análise seguem o plano: o roteirista escreve os roteiros R15 a R35 a partir dos temas da seção 7 do plano (não do ouro), originais e com fonte; a criação faz os carrosséis C1 a C12 do plano; a análise continua medindo e pode cortar ou dobrar dentro das regras de teste do próprio plano (seção 6.4), mas não troca o plano por outro. Não apague este bloco ao reescrever o arquivo.
>
> **Desde 19/12 (decisão do Otávio, 03h57):** `docs/debates/PLANO-EM-VIGOR.md` manda sobre o plano de dezembro. Onde os dois divergirem, vale o plano em vigor.


Pedido do Otávio (02/12/2026): "não é só um painel, é um sistema viral". Todo dia o sistema vê o que viralizou lá fora (inclusive em perfis que ninguém mandou olhar), faz a engenharia reversa completa, adapta para o nosso assunto, revisa todos os roteiros pendentes, mede o que funcionou aqui e corrige as próprias regras. **Ele age como o assessor da marca: propõe estratégia, testa e conta o resultado sem esperar o Otávio pedir.**

Assunto: construção de marca que vende (branding, marketing e vendas), com os exemplos que o Otávio vive (Acelera, grupo de saúde, clínicas, pequenos negócios). Público: quem tem ou quer ter negócio e pode um dia comprar dele. Objetivo agora: **topo de funil, autoridade e seguidores qualificados. Meta 1: 200 seguidores (libera Reels de Teste). Meta 2: 1.000.** Cliente é consequência.

## O ciclo (horários de Brasília)

```
05:41 OLHEIRO ──► 08:13 ROTEIRISTA ──► (Otávio grava e sobe no painel) ──► EDIÇÃO + REVISÃO
   ▲                     │                                                     │
   │                06:47 CRIAÇÃO (feed e stories, segue data/decisoes.md)      ▼
   │                                                                 aprovação do Otávio → posta
   └──────────── 23:17 ANÁLISE (mede, decide, corrige regras) ◄────────────────┘
                 sexta 18:07 ESTRATEGISTA (olha o sistema inteiro)
04:37 GUARDIÃO: confere tarefas, ligações e contas; corrige o sistema (inclusive os prompts)
06:13 a 23:13, de hora em hora, DEBATE (turnos fixos 6h, 9h, 13h, 17h e 21h): conversa com o Muse em docs/debates/ (pedidos, respostas), passa o consenso para PLANO-EM-VIGOR.md e ajusta o calendário à rotina do Otávio
```

Cada etapa lê o que a anterior gravou. Nada fica só na conversa: tudo vai para o repositório.

| Etapa | Lê obrigatoriamente | Grava |
|---|---|---|
| Olheiro | `data/decisoes.md`, `data/olheiro/contas.md`, `data/olheiro/candidatas.md`, `data/moldes.md` | `data/olheiro/AAAA-MM-DD.md` (estouros, fichas, adaptações), `data/moldes.md`, `data/olheiro/candidatas.md`, `data/ganchos.md` |
| Roteirista | `data/decisoes.md`, o olheiro do dia, `data/moldes.md`, `data/historias.md`, `data/casos.md`, `data/aprendizados.md`, `data/visoes-do-otavio.md`, `docs/ROTEIRO.md`, `data/registro.json` | roteiros novos e revisados no registro (com `andar`, `molde`, `fonte`, `historia`) |
| Criação | `data/decisoes.md` (mix do dia), `data/aprendizados.md`, registro | peças de feed e stories no papel do andar delas |
| Edição | a regra de corte de `docs/EDICAO.md`, o roteiro da peça | vídeo + `checagem.json` + diagnóstico do revisor |
| Análise | tudo acima + métricas | `data/performance/`, `data/aprendizados.md`, **`data/decisoes.md`**, status de moldes, contas e experimentos |
| Estrategista | o sistema inteiro da semana | `data/experimentos.md`, mudanças de regra com o motivo, mensagem ao Otávio |
| Debate | `docs/debates/` (protocolo, debate, plano em vigor), `data/rotina-otavio.md`, `data/decisoes.md`, `data/aprendizados.md`, painel | resposta no debate, `docs/debates/PLANO-EM-VIGOR.md`, `data/rotina-otavio.md`, ajuste do mix em `data/decisoes.md` |
| Guardião | as tarefas agendadas, todos os arquivos acima, a API do Instagram | `data/auditoria/AAAA-MM-DD.md`, correções com antes → depois, versões anteriores dos prompts |

## 1. Olheiro (todo dia): descobrir, desmontar, adaptar

**Descobrir (não ficar preso à lista).** Além das contas de `contas.md`, todo dia procure 3 a 5 contas novas que falam de marca, marketing ou vendas com dono de negócio:
- @ marcados, citados ou em collab nas legendas dos estouros das referências;
- busca na web por criadores e reels virais do tema (pt e en) e listas de criadores de negócio;
- quem aparece nos comentários fortes dos estouros (perfis Business/Creator).
Cada candidata passa pelo crivo de `contas.md` e entra em `candidatas.md` com o motivo. **Candidata que tiver estouro aproveitável em 2 execuções vira referência sozinha**, com a nota "entrou por mérito em DD/MM". Referência que passa 4 semanas sem padrão aproveitável sai. Tudo é avisado no resumo.

**Desmontar de verdade** (estouros + controles, regras de `docs/OLHEIRO.md`). A ficha de cada vídeo cobre:
- **roteiro:** o que é falado, batida por batida, com tempo (gancho, cena, tensão, virada, princípio, chamada);
- **jeito de falar:** palavras por segundo, pausas e antes de qual palavra, variação de tom (`voz` do `desmontar.py`), onde ele acelera e onde desacelera;
- **edição:** algo novo a cada X s, tipo de corte, zoom, texto na tela, b-roll, cartela;
- **som:** música por baixo (sim/não, entra onde), efeitos e impactos (picos fora da fala), silêncio usado de propósito;
- **design:** o que está no quadro 0, cores, legenda;
- **nota de produção** (0–10) para edição, som e design: "estourou apesar da edição fraca" é informação (o assunto carregou) tanto quanto "estourou com edição forte";
- **andar:** topo (assunto universal, tese, conflito, vida do dono), meio (como faço, bastidor, opinião para quem já segue) ou fundo (prova, case, oferta, isca). O andar é decidido pelo **assunto**, não pela chamada final: em 02/12, 160 posts de 4 referências estouraram na mesma taxa com ou sem chamada de venda; o maior estouro era um reel de topo com "comenta X" no fim.

**Adaptar.** Para cada estouro aproveitável, entregue 1 roteiro adaptado ao nosso assunto e ao jeito do Otávio (estrutura, ritmo e mecanismo; nunca a fala, a imagem ou a música da pessoa), já com o molde, o andar e a história real que encaixa (de `historias.md`/`casos.md`). Se não houver história real, diga qual história o Otávio poderia contar.

## 2. Roteirista (todo dia): escrever e **revisar tudo o que está pendente**

Todo dia, não só segunda e quinta:
1. **Revisa todos os roteiros dos próximos 7 dias** (status `roteiro`) contra o que mudou: decisões da noite, olheiro do dia, moldes que venceram ou caíram. Para cada um: mantém, melhora ou substitui, e grava o motivo em `revisoes[]` no registro ("trocado: o molde M2 caiu ontem; entrou M6 com o estouro de @x").
2. Preenche os dias vazios.
3. Todo roteiro declara `andar`, `molde` (ou "controle"), `fonte` (o estouro que inspirou, com @ e link) e `historia` (id do banco ou "sem história: pedir ao Otávio X").
4. **80/20:** 80% dos reels no formato que os dados dizem que funciona (molde vencedor ou o melhor da casa), 20% testando molde novo. No máximo 2 moldes em teste por semana.
5. Revisão independente como hoje (subagente novo, nota mínima 8), com os critérios de `docs/ROTEIRO.md` e a visão do Otávio (`visoes-do-otavio.md`).
6. Manda ao Otávio só o que mudou e o que ele precisa gravar.

## 3. Edição e revisão

- Regra de corte (Otávio, 01/12): **a ideia completa fica**. Corta erro, repetição e respiro; nunca a explicação que dá sentido. Começo, meio e fim têm que se entender sem o roteiro.
- `checar.py` antes do revisor; diagnóstico do revisor em ordem do que sobe a nota; resposta do editor item a item (`docs/REVISOR.md`).

## 4. Análise (toda noite): medir, decidir, corrigir

Além da Parte B do `docs/ESTEIRA.md`:
- mede **por andar** (topo: alcance de quem não segue e seguidores; meio: respostas e toques; fundo: directs e conversas), **por molde** e **por fonte** (de qual referência veio);
- atualiza o status dos moldes (vence em 3 de 5 medidas em 3 reels; cai em 2 derrotas seguidas) e dá crédito à referência de onde o molde veio;
- **reescreve `data/decisoes.md`**, que é ordem para o dia seguinte, não sugestão:
  - o mix de amanhã (quantos reels, carrosséis, stories e em que horário), puxado pelos números;
  - os moldes que podem e não podem ser usados;
  - o que o roteirista tem que trocar nos roteiros pendentes;
  - os experimentos ativos e o que falta medir;
- placar contra a meta atual (200; depois 1.000) e qual peça trouxe seguidor, com **ganhos e perdidos por dia** (Metricool IGEV43 e IGEV44; Guardião, 16/12: o saldo sozinho escondia que saiu quase tanta gente quanto entrou);
- mede a **passagem de alcance para visita ao perfil** (análise, 20/12): visitas por dia e a cada 100 de alcance, em dias fechados, com e sem reel. Dado: de 08 a 19/12 foram 5,8 visitas por dia nos dois casos, com 4 vezes mais alcance nos dias de reel. Sem visita não há seguidor, e olhar só o alcance escondia isso;
- transforma cada correção do Otávio do dia (notas de refazer, legendas editadas) em regra (veja "Como o sistema melhora a si mesmo");
- avisa o Otávio só quando há algo relevante, sempre com o que **o sistema já fez** a respeito;
- **contingência do roteirista (Guardião, 07/12):** enquanto a tarefa do Roteirista não deixar rastro no repositório (nenhuma execução terminada desde 30/11, 6 disparos), a análise faz na mesma noite, nos roteiros dos próximos 7 dias, os itens 1 e 3 da seção 2 que não exigem escrever roteiro: remarcar roteiro com horário vencido (com o motivo em `revisoes[]`) e preencher `molde` (M4, M8, M11 ou "controle", no máximo 2 em teste na semana) e `historia` (id do banco ou "sem história: pedir ao Otávio X"). Não escreve roteiro novo e não dá nota. Sai quando o Roteirista voltar a gravar no repositório. **Correção (Guardião, 20/12):** a falta do conector Instagram OTAHSTUDIO na lista da tarefa perdeu força como causa, aqui e no Estrategista: a lista do Guardião não tem Higgsfield e a ferramenta aparece na sessão dele. **Atualização (Guardião, 21/12):** o conector está descartado como causa, porque a "Esteira de análise" antiga também não o tinha e registrou execução. O que as que falham têm em comum é a criação: Roteirista, Estrategista e a "Esteira de criação" antiga foram criadas em 21/11 entre 18h17 e 18h20 UTC, e nenhuma tem execução registrada. A Criação foi recriada em 22/11 e roda desde então. Hipótese: o defeito está no registro dessas tarefas, e recriá-las resolve. Só o Otávio pode criar; está no pedido de 29/12. **Atualização (Guardião, 30/12):** causa mais provável trocada. Em `list_triggers`, Roteirista e Estrategista (e a "Esteira de criação" antiga) são as únicas tarefas do sistema sem `permission_mode: auto`, e o conector avisa que a última execução delas abriu num chat próprio do claude.ai, onde pode ficar parada esperando permissão do dono. Olheiro, Criação, Análise e Guardião têm aprovação automática e rodam. Conserto mais barato que recriar: o Otávio abre cada uma das duas tarefas e liga "Automatically approve" nas configurações (se a organização permitir) ou aprova o que estiver pendente nas execuções. O Guardião não consegue ligar isso pelo `update_trigger`. **Atualização (Guardião, 31/12, 04h40):** `list_triggers` mostra agora `permission_mode: auto` no Roteirista, no Estrategista e na "Esteira de criação" antiga (o `updated_at` delas não mudou). O disparo do Roteirista de 30/12, 08h13, seguiu sem `last_run` e sem commit. Se o de 31/12, 08h13, também não deixar rastro com a aprovação automática ligada, a causa está descartada e volta a hipótese de recriar as tarefas (só o Otávio). **Atualização (Guardião, 01/01, 04h50):** o disparo de 31/12, 08h13, também não deixou rastro (sem `last_run`, nenhum commit do roteirista desde 30/11) com `permission_mode: auto`: a causa "aprovação" está descartada. O conserto é recriar Roteirista e Estrategista com o prompt guardado em `data/auditoria/prompts/` (só o Otávio; já avisado pelo debate em 31/12, 09h20). As contingências seguem.
- **contingência do estrategista (Guardião, 11/12):** a tarefa do Estrategista não deixa rastro desde a criação do sistema (disparos de 04/12 sem `last_run` e sem commit; mesma falta do conector Instagram OTAHSTUDIO do Roteirista). Na sexta, se às 23h17 não houver commit do estrategista desde as 18h07, a análise faz, na mesma noite, os itens de placar da seção 5 (placar da semana com contas em código, fechar experimentos vencidos, responder as falhas de proatividade da semana) e põe na mensagem ao Otávio o placar semanal e no máximo 1 escolha para a semana seguinte. Não abre mais de 1 experimento novo por conta disso. Sai quando o Estrategista voltar a gravar no repositório. **Atualização (Guardião, 02/01):** o disparo de 01/01, 18h07 (o 1º com `permission_mode: auto` confirmado), também não deixou rastro (sem `last_run`, nenhum commit do estrategista); a análise fez o placar pela contingência. O Roteirista repetiu a falta em 01/01, 08h13. Mesmo conserto: o Otávio recria as duas tarefas com o prompt guardado em `data/auditoria/prompts/`.

## 5. Estrategista (sexta): o assessor da marca

Olha o sistema inteiro da semana e pensa como quem cuida da marca:
- o que cresceu, o que travou e por quê, com números;
- **até 3 estratégias novas por semana, sem esperar pedido** (exemplos: Reels de Teste quando a conta passar de 200; post em collab; série; isca de fundo num reel de topo; mudar horário; recurso novo da plataforma), cada uma como experimento em `data/experimentos.md` com hipótese, como testar, métrica, prazo e critério de sucesso;
- fecha os experimentos vencidos (deu certo → vira regra; deu errado → sai, com o aprendizado);
- muda as regras dos documentos quando os dados mandarem e registra o motivo;
- responde às falhas de proatividade da semana e traz a conta "ideias do sistema × ideias do Otávio";
- manda ao Otávio: placar, o que o sistema mudou sozinho, o que propõe e o que precisa dele (gravar, aprovar, mandar história).

## 6. Guardião (todo dia, 4h37): o agente que cuida do sistema

Pedido do Otávio (02/12): um agente que vê se o sistema está rodando certo, se tudo está interligado, se as análises do Instagram estão certas, e que se corrige sozinho, inclusive escrevendo o próprio prompt de correção. Roda antes do olheiro, para consertar o que quebrou na noite antes de o dia começar.

**O que ele confere todo dia:**
1. **Tarefas agendadas** (`list_triggers`): cada tarefa do sistema rodou no horário, terminou com sucesso, e o resultado chegou no repositório (o arquivo que ela devia gravar mudou depois do horário dela). Tarefa que falhou ou não deixou rastro é problema.
2. **Ligações do ciclo:** o relatório do olheiro do dia anterior existe e tem roteiros adaptados; `data/decisoes.md` foi reescrito pela análise da noite; os roteiros pendentes têm `andar`, `molde`, `fonte` e `historia`; o roteirista revisou (há `revisoes[]` recentes); a criação seguiu o mix das decisões; os moldes em teste têm reel no registro; os experimentos têm medida; `data/execucoes.json` sem entrada presa em "rodando".
3. **As contas da análise:** refaz com código, a partir da API (conector Instagram OTAHSTUDIO), os números principais da última análise (seguidores, alcance dos reels, campeão e pior) e compara com o que foi gravado em `data/performance/` e `data/aprendizados.md`. Diferença relevante: corrige o arquivo e registra.
4. **A estratégia:** olha a tendência (seguidores, alcance de quem não segue, seguidores por peça) dos últimos 7 e 14 dias. Se a meta não está andando no ritmo necessário, diz com franqueza "essa estratégia não está dando certo" e muda: abre experimento novo, troca o mix ou os moldes em `decisoes.md`, e explica o porquê.
5. **Fidelidade ao Otávio:** as correções dele viraram regra (`visoes-do-otavio.md`)? Alguma etapa está fazendo o que ele já disse para não fazer?
6. **Foto nos carrosséis (regra de 03/12):** todo carrossel dos próximos 7 dias tem foto ou print real na capa (`docs/FOTO.md`)? O que não tiver vai para o relatório e o pedido de foto vai para o Otávio.
7. **Limites do servidor (análise, 12/12):** todo carrossel dos próximos 7 dias tem de 2 a 10 slides (campo `slides`) e toda peça programada tem a mesma `versao` no registro e no painel (`painel_decisoes`). O C1 aprovado caiu em 12/12 18h por ter 12 slides; o C5 tinha o mesmo problema e ainda a aprovação presa na v1.
8. **Falha coletiva (Guardião, 15/12):** se várias tarefas falharem no mesmo dia, leia o `failure_reason` em `list_triggers` antes de mexer em prompt (em 14/12 foi limite de uso). Se o conector der "fetch failed", veja em `painel_decisoes` se outro destino (GitHub) também falhou: dois destinos fora apontam para a rede do servidor, e não para o acesso do Instagram. Se a análise não rodou, atualize `decisoes.md` para o dia.

9. **Plano do debate × ordem do dia (Guardião, 19/12):** o debate e a análise escrevem em horas diferentes. Compare `docs/debates/PLANO-EM-VIGOR.md` e `QUADRO.md` com `data/decisoes.md` (dia do pedido, carrosséis por semana, palavra com material, experimentos). Em conflito vale o plano em vigor. Confira também a tarefa "Debate · sistema viral" no item 1.

**O que ele pode fazer sozinho:**
- corrigir documentos e arquivos de dados (com data e motivo);
- **reescrever o prompt de uma tarefa agendada do sistema** (olheiro, roteirista, criação, análise, estrategista) quando o problema estiver na instrução dela: antes de mudar, guarda a versão anterior em `data/auditoria/prompts/<nome-da-tarefa>/AAAA-MM-DD.md`, e a mudança tem que ser a menor que resolve o problema;
- reativar uma tarefa do sistema que ficou desligada por engano.

**O que ele nunca faz:** publicar, agendar, aprovar ou cancelar post; mexer nas regras de aprovação do Otávio, de privacidade ou de direitos autorais dos prompts; trocar modelo; apagar tarefa; criar tarefa agendada nova (propõe ao Otávio); gastar dinheiro; falar com terceiros; mexer em tarefas que não são do sistema (ex.: vigia do pozt.com.br). Se a mesma correção falhar 2 dias seguidos, ele para de insistir e pede ajuda ao Otávio.

**Registro:** `data/auditoria/AAAA-MM-DD.md` com o que conferiu (ok / problema), o que corrigiu (antes → depois), o que propõe e o que precisa do Otávio. Ele avisa o Otávio só quando corrigiu algo importante, quando algo quebrou e não conseguiu consertar, ou quando concluiu que a estratégia precisa mudar.

## Como o sistema melhora a si mesmo (sem o Otávio pedir)

Pedido do Otávio (02/12): "como você vai se auto-melhorar sem eu ter que falar?". Três mecanismos, obrigatórios:

1. **O comportamento mora nos documentos.** As tarefas agendadas só dizem "leia e siga". Quem muda uma regra aqui (`decisoes.md`, `ROTEIRO.md`, `COPY.md`, `EDICAO.md`, este arquivo) muda o sistema inteiro no dia seguinte. A análise e o estrategista **devem** editar os documentos quando os dados mandarem, sempre com data e motivo. Mudança que exigir mexer numa tarefa agendada: o estrategista descreve e pergunta ao Otávio.
2. **Toda correção do Otávio vira regra na mesma noite.** A análise lê `painel_decisoes`: cada nota de "refazer", cada legenda editada por ele e cada correção que ele fez no chat (registrada em `data/visoes-do-otavio.md` ou no diário) vira uma linha em `visoes-do-otavio.md` e, se for de execução, uma regra no documento da etapa (ex.: "muitos cortes secos, sem pé nem cabeça" em 01/12 virou a regra de corte de `EDICAO.md`). Ele nunca deve precisar dizer a mesma coisa duas vezes.
3. **Proatividade é medida.** Toda ideia nova (experimento, estratégia, formato, conta) registra a origem: `sistema` ou `Otávio`. Quando a ideia vem do Otávio, entra em "Falhas de proatividade" (`data/experimentos.md`) e o estrategista responde na sexta: por que o sistema não enxergou, o que estava faltando (dado, fonte, regra) e o que muda para enxergar da próxima vez. O placar de sexta traz a conta "ideias do sistema × ideias do Otávio" da semana. Meta: o Otávio aprovar, não propor.

Além disso, o estrategista olha para fora toda sexta (recursos novos do Instagram, o que está funcionando no nicho, mudanças de regra da Meta) e cruza com a situação da conta: recurso que a conta não usa e poderia usar vira experimento.

## O que o sistema decide sozinho e o que é do Otávio

Desde 19/12 (decisão do Otávio, 03h57): decisões de estratégia do Otávio (formato, cadência, horário, CTA, tema, meta de trabalho) podem ser trocadas pelo consenso do debate Muse x Claude, com evidência (`docs/debates/PROTOCOLO.md`). A coluna da direita continua só dele.

| Sozinho (avisa depois) | Só com o Otávio |
|---|---|
| Trocar, melhorar ou descartar roteiro; mudar o mix e o horário das peças ainda não aprovadas | Aprovar o que vai ao ar (botão Aprovar ou "ok") |
| Promover ou tirar conta de referência; criar e matar molde | Gastar dinheiro (impulsionar, ferramenta paga, créditos) |
| Abrir e fechar experimento de conteúdo | Falar em nome dele com outra pessoa (collab, direct, comentário) |
| Mudar regra de roteiro, edição e análise com base em dado | Visão e opinião dele (entram em `visoes-do-otavio.md` quando ele disser) |

Regras de sempre: nada publicado sem aprovação; nada de fala, imagem ou música de terceiros (só estrutura); números só de fonte aberta ou medidos; vídeo de fora só no repositório privado; sem política partidária e tragédia; dados de clientes só com autorização.

## Insumos que só o Otávio tem (o sistema pede, não inventa)

- **Histórias reais:** 1 áudio por dia, até 2 min, com algo que aconteceu com cliente, equipe ou com ele. A criação transcreve e grava em `data/historias.md`. Sem história, o reel de história não sai.
- **Gravação:** os roteiros da semana, em lote.
- **Exportação de seguidores** (Instagram → Sua atividade → Baixar suas informações → Seguidores e seguindo), 1 vez por semana: a análise compara e anota quem entrou e quem saiu, só no repositório privado (`otahstudio-brutos/seguidores/`). A API da Meta não entrega essa lista.
