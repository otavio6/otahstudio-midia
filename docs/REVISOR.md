# Revisor de vídeo (agente separado)

**Quem edita não dá nota.** Toda nota de portão, inclusive a final, vem de um agente revisor aberto do zero: ele não viu a edição sendo feita, não leu o raciocínio do editor e não tem interesse em aprovar. Nota dada pelo próprio editor não vale e não libera etapa. Esta regra veio do Otávio (23/11/2026), depois de um reel que o editor avaliou com 9 e ele achou ruim.

## Como chamar

O editor abre um subagente novo, sem passar o histórico dele, e entrega só:
- o vídeo da etapa (ou a folha de quadros dela, para etapas sem vídeo);
- a transcrição e o objetivo do vídeo, em uma frase;
- a referência aprovada (`docs/EDICAO.md` §8) e este arquivo.

O revisor assiste por quadros: um a cada 0,5 s, mais os quadros de troca de cena, mais um recorte do áudio medido (volume, pico, espectro). Ele não recebe o `04_plano.json` antes de dar a primeira impressão, para julgar o que está na tela e não a intenção.

## O que ele avalia (0 a 10 cada, com o motivo)

1. **Áudio.** A voz soa natural, sem cara de processada (abafada, "debaixo d'água", chiado de redutor, volume bombando)? Sem estalo nos cortes? Volume perto de -14 LUFS, pico até -1 dB? **Toda palavra inteira e entendível**: nenhum pedaço de palavra cortada sobrando, nenhum começo ou fim de palavra comido, nenhum "s" repetido na emenda. O revisor lê `07_audio.json` (transcrição do áudio cortado comparada com a fala esperada, inclusive plural x singular) e confere de ouvido cada emenda que aparece lá. Problema sem explicação no `07_audio.json` = Áudio no máximo 5.
2. **Imagem.** Está tão nítida quanto o bruto? Sem trepidação, sem quadro repetido, sem serrilhado, sem cor estourada? Pele natural?
3. **Corte.** Palavras inteiras, respiros naturais, nenhum pulo estranho, começa prendendo no primeiro segundo?
4. **A edição explica o que está sendo dito.** Cada recurso na tela ajuda a entender aquela frase? Onde dava para ser didático (gráfico, esquema, comparação, print, tela cheia, tela dividida) e ficou só texto?
5. **Variedade.** Algum recurso se repete sem motivo? Mais de 2 vezes o mesmo truque, ou a mesma sequência (fundo preto, texto, volta ao normal) em loop, reprova este critério.
6. **Composição.** Textos centralizados no eixo do vídeo (ou num grid claro), nada cortado na borda, nada fora da zona segura, nada em cima do rosto ou da boca, hierarquia clara.
7. **Identidade.** Só preto e lima no texto, sem contorno nem sombra no texto, Inter, cara premium e minimalista. Nada parece efeito pronto jogado.
8. **Nível da referência.** Lado a lado com a referência aprovada, está no mesmo nível de acabamento?
9. **Propósito.** Uma pessoa que nunca viu o Otávio entende a ideia, fica até o fim e sabe o que fazer depois? O vídeo tem **começo, meio e fim**: gancho, desenvolvimento e uma conclusão que fecha o que foi dito, antes da chamada (regra do Otávio, 29/11). Vídeo que acaba do nada, ou que vai da virada direto para o CTA, fica no máximo com 7 neste critério.

## Regras da nota

- A nota da etapa é a **menor** entre os critérios que valem para ela, não a média.
- Etapa passa com 8 ou mais. A final só libera com 9 ou mais em todos os critérios.
- O revisor lista os defeitos em ordem de gravidade, cada um com o tempo (ex.: "12,4 s: texto cortado na borda direita") e o que fazer.
- Se ele achar que o problema é de repertório (o editor não tem o recurso certo), diz qual recurso faltou.
- Na dúvida, nota menor. Melhor refazer do que chegar ruim no Otávio.

## Diagnóstico para o editor (regra do Otávio, 01/12)

A nota sozinha não serve. O revisor **sempre** entrega um diagnóstico que o editor consegue executar sem adivinhar, em ordem do que mais sobe a nota. A nota do vídeo é a menor entre os critérios, então os primeiros itens são sempre os do critério mais baixo.

Cada item do diagnóstico tem:

| Campo | O que é | Exemplo |
|---|---|---|
| `id` | número do item | `D3` |
| `tempo` | segundo exato no vídeo (ou intervalo) | `16,125 s` |
| `criterio` | qual critério ele derruba | `4. Nenhuma palavra cortada` |
| `tipo` | `reprova` (medido), `ouvir` (suspeita sem medida conclusiva) ou `sugestao` | `reprova` |
| `evidencia` | o que foi medido, com número | `graves a -18 dB 20 ms antes do corte; nas outras emendas < -40 dB` |
| `acao` | a mudança concreta, com número | `atrasar o fim do trecho em 80 ms` |
| `ganho` | quanto o critério sobe se o item for resolvido | `4: 7 → 9` |

Regras do diagnóstico:
- **Só `reprova` derruba a nota.** Suspeita sem medida conclusiva vira `ouvir` e vai para o Otávio conferir em poucos segundos; não gera rodada nova.
- **Item sem `acao` concreta não vale.** "Melhorar o ritmo" não é ação; "tirar a pausa de 0,45 s em 8,85 s" é.
- O revisor fecha com a frase: "resolvidos D1 a Dn, a nota vai para X". Se X < 9, ele diz o que falta e se depende de regravar.
- Formato em arquivo: `posts/<id>/edicao/diagnostico-rN.json` (lista de itens com os campos acima, mais `notas` por critério e `nota_final`).

## Resposta do editor

O editor atua **só** sobre o diagnóstico, na ordem dele, e responde item por item em `posts/<id>/edicao/resposta-rN.json`:
- `feito`: o que mudou, com os números novos (ex.: "fim do trecho 52,90 → 52,98 s");
- `contestado`: quando a medida do revisor está errada, com a evidência (ex.: transcrição do trecho mostrando que a palavra termina antes do corte). Contestar sem evidência não vale;
- `para_otavio`: quando a correção depende de regravar ou de uma decisão dele.

Na rodada seguinte, o revisor (de novo um agente novo, sem o histórico da produção) recebe o vídeo novo, o diagnóstico anterior e a resposta do editor. Primeiro ele confere se cada item `feito` foi resolvido e se cada `contestado` procede; só depois procura defeito novo, e defeito novo só entra como `reprova` se for medido. **Máximo de 3 rodadas**: o que sobrar vai para o Otávio decidir, com a lista aberta.

## Régua fixa (Reels de Teste, formato leve)

Números iguais para todo revisor, para duas revisões não medirem a mesma coisa de jeitos diferentes. O editor roda `engine/video/leve/checar.py <pasta do job> <pasta do post>` antes de chamar o revisor. O script separa cada item em **ok**, **atenção** e **reprova**: com qualquer "reprova", o editor corrige antes de chamar o revisor; os itens de "atenção" vão no relatório (`checagem.json`) para o revisor conferir. O revisor não precisa remedir o que já está ok. Régua calibrada em 01/12 com os 5 Reels de Teste aprovados nesse dia.

| Item | Passa se |
|---|---|
| Resolução e quadros | 1080×1920, 24 fps (ou o do bruto) |
| Volume | -15 a -13 LUFS integrado, pico real até -1 dBTP |
| Duração | até 28 s |
| Gancho | texto no quadro 0, até 6 palavras |
| Bloco de legenda | reprova abaixo de 0,6 s na tela ou acima de 30 caracteres por segundo; atenção de 0,6 a 0,8 s ou de 20 a 30 car/s (fala rápida não tem como ficar abaixo disso sem a legenda sair de sincronia) |
| Sincronia | o bloco entra até 0,2 s antes ou depois da primeira palavra dele (pela transcrição do trecho) |
| Emenda | nos 20 ms antes de cada corte, som até 12 dB acima do ruído de sala do próprio vídeo; acima disso, atenção: o revisor confere na transcrição se o corte cai entre duas palavras |
| Silêncio digital | nenhum trecho de silêncio absoluto maior que 30 ms (pausa vai com ruído de sala) |
| Legenda do post | `legenda.txt` existe e não está vazia |
| Zona segura | nenhum texto acima de 250 px nem abaixo de 1580 px |

Para a sincronia e as emendas, o editor transcreve de novo, no servidor, os trechos curtos do vídeo final e entrega a transcrição ao revisor: o revisor não ouve, e sem isso ele mede palavra por forma de onda e erra.

## O que fica registrado

`posts/<id>/edicao/revisoes.json`, uma entrada por portão: etapa, versão, notas por critério, defeitos, decisão (passa ou refaz) e `"revisor": "agente separado"`. A ficha `edicao` do registro só recebe as notas do revisor.
