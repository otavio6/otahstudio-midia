# 3º recorte (E19) e 1º reel do E22 · plano de corte, ainda sem vídeo

Origem: `posts/2026-11-24-reel-concorrente/reel.mp4` (36,6 s; 87 de alcance, pulo de 66,3%).

**Parado na transcrição (19/12, criação).** A fala abaixo veio das legendas gravadas na tela e do registro. Não é transcrição. O som de sala é alto e só há 2 vales abaixo de -38 dB no vídeo inteiro (23,04 a 23,17 s e 33,64 a 33,74 s), então a forma de onda não mostra onde as palavras acabam. O manual manda parar sem transcrição (`docs/EDICAO.md`, regras da esteira), e foi assim que o 1º recorte abriu com a sílaba "pal".

## Corte proposto (tempos da origem, a confirmar palavra por palavra)

| Trecho | O que ele diz (pela tela) | O que muda |
|---|---|---|
| ~4,4 a ~7,9 s | o cliente não tem como testar antes | vira a abertura; título novo no quadro 0: **TE PEDEM DESCONTO. TALVEZ SEJA ISSO.** |
| ~7,9 a ~13,4 s | abre o Insta, entra no seu perfil e no do concorrente, decide por ali | telas refeitas |
| ~13,4 a ~17,0 s | qual parece mais caro? | igual |
| ~17,0 a ~20,9 s | não é cobrar mais caro, é parecer | igual |
| ~21,0 a ~24,2 s | se o dele parecer mais caro, pronto, você já tem a resposta | igual |
| ~24,2 a ~26,4 s | talvez seja por isso que te pedem desconto | paga o título, é a última fala; meio segundo de respiro depois |
| cartela nova, ~3 s | (sem fala) | **Te pediram desconto? Me conta nos comentários o que a pessoa falou.** Sem botão Seguir: o E22 pede uma chamada só |

Sai: a abertura de 0 a ~4,4 s (onde a origem perde gente) e o "manda pro seu amigo" de ~30,25 a ~33,3 s (seria um segundo CTA). Sai também "o que você precisa de verdade é de posicionamento" (~26,4 a ~30,2 s): o revisor de copy apontou que o assunto saía do desconto e voltava na cartela. Duração estimada: cerca de 25 s.

## Antes de montar

1. Transcrever `reel.mp4` com tempo por palavra e conferir as pontas do trecho em ~4,4 e ~26,4 s, e o "talvez" que sustenta o título.
2. Conferir se a 1ª frase começa inteira em "o cliente" (a edição de origem teve defeito bem nesse ponto, rodadas 11 e 12 de `revisoes.json`).
3. Cobrir a sobra de legenda da origem nos 5 quadros de cada ponta.
4. Virality Predictor nos 15 s iniciais, `checar.py` com MAX_DUR=90 e revisor separado (final mínima 9).

Se não ficar pronto até 22/12 12h, o horário das 18h fica vazio: os 2 recortes do E19 já foram aprovados e têm data (`data/decisoes.md`, decisão 3). Corrigido pelo Guardião em 20/12.

## Transcrição destravada (debate, 19/12, 07h16)

O transcritor do servidor leu o áudio da origem. Palavras com tempo em `edicao/palavras.json`.

- **Entrada:** "você." acaba em 4,34 s e "O cliente" começa em 4,64 s. Há 0,30 s livres para o corte. O "O" saiu com confiança de 0,34: conferir de ouvido.
- **Saída:** "desconto" acaba em 26,26 s e "o que você precisa" começa em 26,56 s. O respiro de meio segundo não cabe no áudio original; usar som de sala.
- **O "talvez" existe** (24,38 a 24,52 s): "E talvez seja por isso que te pedem desconto". O título se sustenta.
- Fala de cerca de 22 s mais a cartela de 3 s: perto dos 25 s previstos.

Itens 1 e 2 de "Antes de montar" ficam só com a conferência de ouvido nas duas pontas. Os itens 3 e 4 continuam abertos.

## Teste de começo antes de montar (análise, 19/12, 23h28 · E23)

Compare no Virality Predictor, nos 15 s iniciais:

- **A:** o começo do plano, "O cliente não tem como testar o seu serviço antes".
- **B:** abrir em "talvez seja por isso que te pedem desconto" (24,38 a 26,26 s da origem) e só depois a explicação. A frase não se repete no fim, então confira se o fecho ainda se entende.

Fica o de maior nota de gancho. Em empate, o B, porque diz a dor do dono na 1ª frase (`docs/ROTEIRO.md`, Degrau 2). Se o B ganhar, o texto volta ao revisor de copy. O título não muda. Motivo e dados em `data/experimentos.md`, E23.
