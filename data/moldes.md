# Moldes de estrutura (engenharia reversa do olheiro)

Método em `docs/OLHEIRO.md` (ciclo assistir → desmontar → engenharia reversa → testar → validar). Um molde é só estrutura: nunca leva fala, imagem ou música de ninguém.

**Vence** quando ganha da mediana dos nossos últimos 10 reels em pelo menos 3 de 5 medidas, em 3 reels diferentes. As medidas são: taxa de pulo, tempo médio, % assistida, compartilhamentos e salvamentos por 1.000 de alcance, e alcance de quem não segue. **Cai** quando perde em 2 reels seguidos.

| Data | Molde (estrutura com tempo) | Mecanismo | Base (vídeos de fora e medidas) | Nossos testes (reel → resultado) | Status |
|---|---|---|---|---|---|
| 2026-11-30 | M1 · Escada que empilha: "se faz A → fraco; A+B → melhora; A+B+C → o desejo", um objeto empilhado na mesa a cada degrau (~2 s) | identificação + progressão | @handshakesnhugz Df8K26qMe9q, fator 13,5 (controle com a mesma escada: 0,6; a diferença foi a dor universal no 1º degrau). `data/olheiro/2026-11-30.md` | Testes 03, 04 e 10 de 01/12 | testar |
| 2026-11-30 | M2 · Crença + recusa + teste: crença em pergunta direta → "não precisa, e nem deveria" → motivo → teste que a pessoa faz sozinha → o que fazer | conflito com uma crença | @thiagoreis DgNM0w-pdQt, fator 10,0 (controles da conta: 0,3) | Testes 05 e 06 de 01/12 | testar |
| 2026-11-30 | M3 · Informação útil + como fazer + o ganho (fato verificável) | utilidade | @rafaelkiso, fatores 7,3 / 3,9 / 3,0 (controle "como saber se…": 0,6); @thiagoreis imposto, 5,0 | Teste 09 de 01/12 | testar |
| 2026-11-30 | M4 · Quem mais fecha faz diferente + frase pronta para copiar | contraintuitivo + utilidade | @thiagoreis DgSmwfBJRg3, fator 4,8; @thechrisdo "out of curiosity", 2,3 | Testes 02 e 07 de 01/12 | testar |
| 2026-11-30 | M5 · Frase curta de preço e valor + o que você faz sem perceber + regra | crença sobre preço | @thechrisdo De-hX8tg44O, fator 20,2 (só legenda) | Testes 01 e 08 de 01/12 | testar |
| 2026-11-29 | Reel de Teste curto: frase do gancho na tela no quadro 0 + 5 a 15 s falados (gancho → desenvolvimento → conclusão → CTA), cena que combina com a frase | identificação (dor, desejo ou crença) + volume | reel enviado pelo Otávio sobre Reels de Teste (relato do autor: 80 testes, 12 viralizaram; números não conferidos) | 10 roteiros para 01/12 | testar |
| 2026-11-29 | Reel "post do X": moldura de post com texto em 3 tempos (tese contraintuitiva + caso de marca + loop aberto) e o vídeo embaixo | curiosidade + caso público | @walksbr, Prada (print enviado pelo Otávio; 44,1 mi de visualizações mostradas no próprio print, não conferidas) | — | testar |

## Nossa linha de base (medida com engine/olheiro/desmontar.py)

| Reel | Duração | Algo novo a cada | 1ª mudança na tela | Trecho parado mais longo | Palavras/s |
|---|---|---|---|---|---|
| 2026-11-28-reel-orcamento-parado | 52,2 s | 3,3 s | 5,8 s | 7,1 s | 3,15 |
| 2026-11-27-reel-fevereiro | 70,8 s | 3,1 s | 6,8 s | 9,8 s | (sem transcrição do final) |
