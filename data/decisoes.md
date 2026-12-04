# Decisões para o próximo dia (ordem, não sugestão)

Quem escreve: a análise da noite (e o estrategista na sexta). Quem obedece: olheiro, roteirista, criação e edição. Método em `docs/SISTEMA-VIRAL.md`. Peças já aprovadas pelo Otávio não mudam sem ele.

**Atualizado em 03/12/2026 23h50 pela análise** (base: `data/performance/2026-12-03.json`, `data/aprendizados.md` de hoje, painel às 23h21 e auditoria do Guardião de 03/12). Vale para sexta, 04/12, e segue valendo até a próxima análise.

## Meta e placar
- Meta 1: **200 seguidores** (libera Reels de Teste). Hoje: **137** (+1 no dia, 0 na semana, +3 desde 13/11). Faltam **63**.
- 01, 02 e 03/12: **3 dias seguidos sem reel e sem story**. Alcance 26, 13 e 17. Dias com reel novo: média 60,2; dias sem: 24,6 (**2,4×**, 11 dias).
- **O gargalo mudou de lugar: não é produção, é decisão.** Há 3 reels prontos no painel sem decisão do Otávio (Teste 02 v6 e Teste 07 v5 desde 02/12; E7 do reajuste desde 03/12). A aprovação do feed vem com mediana de **94,6 h** de antecedência (14 de 14 saíram no horário); a do reel, com **5,1 h**. Última decisão do Otávio no painel: 01/12 13h44. Resposta do sistema: **E9** (abaixo).
- Hoje, com 1 carrossel só, houve **14 visitas ao perfil** com alcance 17, e os 16 posts da grade subiram de 0 a 3 cada: quem chega olha o perfil. O checklist do perfil (fim deste arquivo) passa a ser prioridade.

## Mix de amanhã (sexta, 04/12) e dos próximos dias
| Data | Formato | Horário | Andar | Peça | Situação | Por quê (dado) |
|---|---|---|---|---|---|---|
| 04/12 | Reel | **18h** | topo | **Teste 07 "termina com uma data" v5** (M4) | pronto, **sem aprovação** | reel da tarde 68,0 contra 38,5 das 10h (n=5) |
| 04/12 | Carrossel | 15h | fundo | nome do serviço | aprovado na **v1**; capa nova (v2) de 03/12 **precisa de nova aprovação** | — |
| 04/12 | Story | **20h** | meio | últimos 10 clientes | pronto, sem aprovação | 0 stories de 01 a 03/12 |
| 05/12 | Reel | **15h** | topo | **E7 do reajuste** (carrossel → reel) | pronto, sem aprovação | 1ª medida do E7 |
| 05/12 | Carrossel | 10h | fundo | Pix depois do sim | aprovado v1, capa v2 precisa de nova aprovação | — |
| 06/12 | Reel | **18h** | topo | **Teste 02 "vou pensar" v6** (M4), remarcado de 03/12 (não aprovado a tempo) | pronto, sem aprovação | material pronto vale mais que roteiro não gravado |
| 06/12 | Carrossel | 18h | fundo | retrospectiva do cliente | aprovado v1, capa v2 precisa de nova aprovação | — |
| 07/12 | Carrossel | 10h | fundo | reunião, quem faz | aprovado v1, capa v2 precisa de nova aprovação | — |
| 07/12 em diante | Reel | 18h (14h para o 2º) | topo | só roteiros, **nenhum gravado** | — | — |

Regras do mix: 1 reel por dia (2 só com material, 4 h entre eles); story 1 por dia às 20h, sem `chama`; feed só o que já está aprovado, nenhuma peça nova até 13/12 (fora o reajuste de 08/12), porque 10 peças de feed fizeram 10 a 20 de alcance e 0 seguidores.

## Ordens por etapa

**Criação (04/12)**
1. **A mensagem do dia abre com um bloco só de aprovação (E9),** antes das peças novas, nesta ordem, com prévia e uma linha cada: Teste 07 (hoje 18h), E7 do reajuste (05/12 15h), Teste 02 (06/12 18h), story dos últimos 10 clientes (hoje 20h) e as **capas v2 dos carrosséis de 04, 05, 06 e 07/12** ("aprova a capa nova ou mantém a antiga?"). Dado na abertura, 1 linha: "3 dias sem reel; dia com reel 60 de alcance, sem reel 25". Pergunta de fecho do bloco: "aprova, muda ou descarta?".
2. **Atualize no registro a data do Teste 02 para 06/12 18h**, com a linha em `revisoes[]` "03/12 · remarcado pela análise · não aprovado a tempo para 03/12" (peça não aprovada: o sistema pode mover).
3. **Story com 1 dia de antecedência:** entregar o story de **05/12** (20h), sem `chama` e sem texto de tempo. O story da logo de cabeça (2 datas sem aprovação) sai da fila do dia e fica como reserva, sem data.
4. **Nenhuma peça de feed nova até 13/12**, fora o reajuste de 08/12.
5. **Perfil:** reenviar a proposta de `posts/perfil-proposta/PROPOSTA.md` (nome, bio TAC, fixados, capas de destaque) no fim da mensagem, com o dado de hoje: 14 visitas ao perfil num dia de alcance 17.
6. Nenhuma peça de reel nova vai ao painel com menos de **72 h** do horário (E9). Exceção: reel da reserva (E8) num dia que já ficou sem reel.

**Roteirista (04/12)** — as ordens de 03/12 **não foram cumpridas** (a tarefa disparou às 08h13 de 03/12 e não deixou commit nem `revisoes[]`). Ficam repetidas:
1. **Vencidos:** "perfil reprova em 10 segundos" (era 02/12) → **11/12 18h**; os Reels de Teste ainda em "roteiro" com data de 01/12 (teste-04 escada do post, teste-08 nome do perfil, teste-09 link do WhatsApp, teste-10 posta quando sobra tempo) → `em_espera` com "bloqueado até 200 seguidores (erro 2207081)" em `revisoes[]`. Não contam como reel do dia.
2. **05/12 tem 2 roteiros às 18h e nenhum gravado** ("menos horas da equipe" e "paciente não sabe"): o reel de 05/12 passa a ser o E7 das 15h. "Menos horas da equipe" só sai em 05/12 18h se for gravado até 05/12 12h; senão vai para o 1º dia livre. "Paciente não sabe" → **12/12 18h**.
3. **06/12:** o reel das 18h é o Teste 02 (pronto). "O último a saber" vai para o 1º dia livre; "pergunta pra IA" segue em espera (se voltar, 14h).
4. **Todo roteiro pendente (05 a 13/12)** ganha `andar`, `molde`, `fonte`, `historia` e 1 linha em `revisoes[]`. Hoje nenhum tem `revisoes[]`; "vendedor-gerente" (08/12) está com `molde` vazio no registro, embora seja o reel do M6: preencher **M6**.
5. **E8:** separar **3 roteiros de reserva** (15 a 25 s, falados para a câmera, topo atemporal) e pedir ao Otávio **1 gravação de ~15 min**, junto com o **"cliente fiel paga mais"** (10/12, em espera), que é o 3º teste da afirmação contraintuitiva de preço (fevereiro 65 e concorrente 84, média 74,5, 1,7× os outros reels).
6. **M5** (liberado para 07–13/12) não tem roteiro: escrever 1 ou registrar em `revisoes[]` por que fica para depois.
7. Chamada final dos reels de topo: alternar seguir com motivo e comentar (E3).

**Edição**
- A ideia completa fica: corta erro, repetição e respiro, nunca a explicação (Otávio, 01/12). `checar.py` antes do revisor.
- Reserva do E8: os 3 reels prontos no painel com "reserva" no título, assim que gravados.

**Olheiro**
- Priorizar estouros curtos (15 a 25 s) que caibam na reserva do E8 e alimentar M5 e M6, os moldes da semana de 07/12.

**Para o Guardião (04/12, 04h37)**
- Conferir por que o Roteirista disparou em 03/12 08h13 e não deixou rastro (sem status no `list_triggers`, sem commit, sem `revisoes[]`). 2º dia sem rastro.
- Conferir o que o agendador fez às 15h com o carrossel de 04/12 (aprovação v1, arquivos v2) e registrar.

## Correção do Guardião (04/12, 04h50)
Motivo: o Roteirista **nunca deixou rastro** desde que existe (nenhum commit dele nos últimos 400 commits; `list_triggers` sem registro de execução em 30/11 e 03/12). As ordens mecânicas de 02 e 03/12 ficaram paradas, então o Guardião fez as que são só arrumação de registro (peças não aprovadas):
- 4 Reels de Teste vencidos de 01/12 (teste-04, 08, 09, 10): `roteiro` → `em_espera` (bloqueados até 200).
- "Perfil reprova em 10 segundos": 02/12 → **11/12 18h**. "Paciente não sabe": 05/12 → **12/12 18h**.
- "Vendedor-gerente" (08/12): `molde` vazio → **M6**.
- Cada uma com linha em `revisoes[]` (por: guardiao).
**Continua com o Roteirista (se rodar hoje às 08h13):** itens 3 a 7 da lista acima (revisoes[] em todos os pendentes, 3 roteiros de reserva do E8, roteiro do M5, chamada alternada do E3). **10/12 está sem reel** (só "cliente fiel paga mais", em espera): o roteirista preenche.
**Criação (04/12):** o Teste 02 continua com data 03/12 no registro; a remarcação para 06/12 18h (item 2 da Criação) segue com ela.

## Moldes
- **Liberados até 06/12:** **M4** (Teste 07 em 04/12, Teste 02 em 06/12). Medir em 48 h contra as medianas novas: alcance 55, pulo 66,3%, tempo médio 9,6 s, assistido 19,1%.
- **Liberados de 07 a 13/12 (no máximo 2):** **M6** (vendedor-gerente, 08/12) e **M5**.
- **Na fila:** M1, M2, M3, M8 (olheiro, 03/12) e o "post do X". **M7** só com fato real da semana do Otávio. O M8 entra na semana de 14/12 se o M4 tiver medida até lá.
- **Proibidos:** Reel de Teste (a Meta recusa abaixo de 200: erro 2207081); pergunta escrita no quadro 0; isca e "comenta PALAVRA" (E4, sem o ok do Otávio). **Evitar** abrir reel com comando: 1 reel, o pior da conta (27 de alcance, 76,7% de pulo); ainda não é regra (saiu às 10h).
- Nenhum molde venceu ou caiu: nenhum reel com molde foi ao ar.

## Experimentos ativos (detalhe em `data/experimentos.md`)
- **E9 (novo, aberto hoje pela análise):** reel no painel com 72 h de antecedência e pedido de aprovação em bloco com o feed. Medida: antecedência da aprovação dos reels (base 5,1 h) e dias sem reel por falta de decisão (base 3 de 3). Prazo 17/12.
- **E3** (seguir com motivo × comentar): 0 de 6 medidos.
- **E5** (reel da tarde × 10h): base 68,0 × 38,5; próximas medidas nos reels de 04, 05 e 06/12.
- **E7** (reel feito de carrossel): 0 de 3; o 1º está pronto para 05/12 15h. Critério: passar de 30 (2× a mediana do feed, 15).
- **E8** (reserva de 3 reels): roteiros não separados; depende de o Otávio gravar.
- Esperando o Otávio: **E1** (recado à rede, prazo 09/12), **E2** (collab), **E4** (isca). Bloqueado: **E6** (Reels de Teste, 137/200).

## Perfil (checklist do curso, ainda não aplicado)
- Proposta pronta em `posts/perfil-proposta/PROPOSTA.md` (criação, 03/12): bio no método TAC, nome com segmento, 2 fixados (apresentação + o reel mais forte, o de 06/11, 201 de alcance), destaques Quem sou · Resultados · Como funciona. "Seguindo" em 296 (limite 400). O Otávio aplica no app. Motivo para agora: 14 visitas ao perfil em 03/12, com alcance 17.

## O que falta medir (dado que não temos)
- Alcance de quem não segue e seguidores por reel: a API do conector não entrega.
- Directs sem palavra-chave: o painel não conta.
- Quem entrou e quem saiu: o repositório privado `otahstudio-brutos` não está liberado para a tarefa da análise.
