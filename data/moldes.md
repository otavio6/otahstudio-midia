# Moldes de estrutura (engenharia reversa do olheiro)

Método em `docs/OLHEIRO.md` (ciclo assistir → desmontar → engenharia reversa → testar → validar). Um molde é só estrutura: nunca leva fala, imagem ou música de ninguém.

**Situação em 02/12 (análise):** nenhum reel com molde foi ao ar até hoje; nenhum molde venceu ou caiu. Os 5 reels da esteira são controle (pré-sistema). Mediana dos nossos reels para comparar: alcance 53, pulo 67,9%, tempo médio 9,5 s, % assistido 18,2%, compartilhamentos e salvamentos 0 por 1.000 (alcance de quem não segue: a API não entrega).

**Vence** quando ganha da mediana dos nossos últimos 10 reels em pelo menos 3 de 5 medidas, em 3 reels diferentes. As medidas são: taxa de pulo, tempo médio, % assistida, compartilhamentos e salvamentos por 1.000 de alcance, e alcance de quem não segue. **Cai** quando perde em 2 reels seguidos.

| Data | Molde (estrutura com tempo) | Mecanismo | Base (vídeos de fora e medidas) | Nossos testes (reel → resultado) | Status |
|---|---|---|---|---|---|
| 2026-11-30 | M6 · Tese + vivência + reenquadramento: tese contra algo que todo mundo usa ou critica, **dita e escrita no quadro 0, sem pergunta** (0–4 s) → "calma, que eu explico" (~5 s) → cena que o público reconhece → prova de vivência em 1 frase ("eu vivi isso", até ~19 s) → "sabe por quê?" → **virada que reenquadra** a coisa (ela serve para outra coisa), perto de 40% do vídeo → princípio que vira a tese do avesso → "concorda?" | conflito com uma crença + curiosidade | @falajoaobranco DfqCGWex1fZ (fator 7,6, virada aos 18,2 s de 49 s) e Df-ZjcVxMYd (7,5, virada aos 42 s de 120 s). Controles da conta (1,1 e 1,1) abrem com pergunta e não têm virada. O layout e o ritmo de cortes não explicam. `data/olheiro/2026-11-30.md` (2ª parte) | — | testar |
| 2026-11-30 | M7 · Vida do dono no quadro 0: frase escrita em 1ª pessoa com algo em jogo na vida real do dono (confissão ou posição pessoal) → cena real com outra pessoa falando até uns 25 s → o assunto de trabalho entra como **consequência** da cena, não como aula → fecho com contrapeso ou humor → chamada. **Só grava com fato verdadeiro** | identificação | @leandroladeiran DgNQrXbIx97 (6,5), DfTOls6ojT0 (3,5) e DfXqTEUIXeW (1,7). Controles da conta (0,6 e 0,6) abrem com promessa de tática e vendem produto no meio. O ritmo de edição não explica (um estouro tem algo novo a cada 9,8 s e um controle, a cada 5,6 s) | — | testar |
| 2026-11-30 | M1 · Escada que empilha: "se faz A → fraco; A+B → melhora; A+B+C → o desejo", um objeto empilhado na mesa a cada degrau (~2 s) | identificação + progressão | @handshakesnhugz Df8K26qMe9q, fator 13,5 (controle com a mesma escada: 0,6; a diferença foi a dor universal no 1º degrau). `data/olheiro/2026-11-30.md` | Testes 03, 04 e 10 de 01/12: nenhum foi ao ar (Teste 03 deu erro de permissão da Meta; 04 e 10 em roteiro). 0 medidas em 02/12 | testar |
| 2026-11-30 | M2 · Crença + recusa + teste: crença em pergunta direta → "não precisa, e nem deveria" → motivo → teste que a pessoa faz sozinha → o que fazer | conflito com uma crença | @thiagoreis DgNM0w-pdQt, fator 10,0 (controles da conta: 0,3) | Testes 05 e 06 de 01/12: descartados ou em rascunho, nenhum no ar. 0 medidas em 02/12 | testar |
| 2026-11-30 | M3 · Informação útil + como fazer + o ganho (fato verificável) | utilidade | @rafaelkiso, fatores 7,3 / 3,9 / 3,0 (controle "como saber se…": 0,6); @thiagoreis imposto, 5,0 | Teste 09 de 01/12: em roteiro, nenhum no ar. 0 medidas em 02/12 | testar |
| 2026-11-30 | M4 · Quem mais fecha faz diferente + frase pronta para copiar | contraintuitivo + utilidade | @thiagoreis DgSmwfBJRg3, fator 4,8; @thechrisdo "out of curiosity", 2,3 | Testes 02 e 07 de 01/12, refeitos como reel normal com a explicação completa (02/12, revisor 8): no painel para **03/12 e 04/12 18h**, esperando o Otávio. Se saírem, são as 2 primeiras medidas de molde da casa | testar (2 reels na fila) |
| 2026-11-30 | M5 · Frase curta de preço e valor + o que você faz sem perceber + regra | crença sobre preço | @thechrisdo De-hX8tg44O, fator 20,2 (só legenda) | Testes 01 e 08 de 01/12: Teste 01 deu erro de permissão da Meta; 08 em roteiro. 0 medidas. Liberado para teste na semana de 07/12 (`decisoes.md`) | testar |
| 2026-11-29 | Reel de Teste curto: frase do gancho na tela no quadro 0 + 5 a 15 s falados (gancho → desenvolvimento → conclusão → CTA), cena que combina com a frase | identificação (dor, desejo ou crença) + volume | reel enviado pelo Otávio sobre Reels de Teste (relato do autor: 80 testes, 12 viralizaram; números não conferidos) | 10 roteiros para 01/12 | testar |
| 2026-11-29 | Reel "post do X": moldura de post com texto em 3 tempos (tese contraintuitiva + caso de marca + loop aberto) e o vídeo embaixo | curiosidade + caso público | @walksbr, Prada (print enviado pelo Otávio; 44,1 mi de visualizações mostradas no próprio print, não conferidas) | — | testar |

## Nossa linha de base (medida com engine/olheiro/desmontar.py)

| Reel | Duração | Algo novo a cada | 1ª mudança na tela | Trecho parado mais longo | Palavras/s |
|---|---|---|---|---|---|
| 2026-11-28-reel-orcamento-parado | 52,2 s | 3,3 s | 5,8 s | 7,1 s | 3,15 |
| 2026-11-27-reel-fevereiro | 70,8 s | 3,1 s | 6,8 s | 9,8 s | (sem transcrição do final) |

## Ganchos para testar os moldes de 30/11 (2ª parte)

Escritos no jeito do Otávio, sobre temas dele. Passam pela seção 7 do `docs/COPY.md` e pelo revisor de copy antes de virar roteiro.

**M6 · Tese + vivência + reenquadramento**
- "Aquele concorrente pior que você, cobrando mais caro, está te fazendo um favor. Calma, que eu explico." Virada: ele prova que o seu cliente paga mais, e a diferença está na forma como você se apresenta. Vivência: os perfis de clientes que o Otávio já analisou.
- "Responder orçamento só com a tabela de preço no WhatsApp está com os dias contados." Virada: o cliente que pede o preço quer saber se pode confiar, e a tabela sozinha não responde isso. Vivência: os prints de orçamento parado que chegam para ele.

**M7 · Vida do dono no quadro 0** (só com fato real da semana do Otávio; se não houver, não grave)
- "Quase perdi um cliente essa semana por causa de uma mensagem que eu esqueci de responder." Daí sai: atendimento também é marca.
- "Trabalhar com a minha própria marca é mais difícil do que com a dos clientes, e ponto final." Daí sai: casa de ferreiro, espeto de pau. Contrapeso no fecho.
