# Bíblia de edição · editor de vídeo sênior

Vale para todo vídeo que a esteira edita. O editor sabe fazer tudo, mas cada vídeo usa só o que o eixo pede. Nada é jogado: cada elemento tem um motivo, um lugar na grade e uma cor escolhida pelo fundo.

## 0. A esteira do vídeo (método)

Nada de "vou ver e editar". O vídeo passa por etapas na ordem abaixo, e **depois de cada etapa tem uma revisão com nota de 0 a 10**. A etapa só passa para a próxima com nota 8 ou mais. Abaixo disso, ela é refeita com o comentário do revisor. Cada etapa é um agente separado. **O revisor de cada portão é outro agente, aberto do zero, que não fez o trabalho e não viu ele sendo feito (veja `docs/REVISOR.md`). Nota dada por quem editou não vale.** Tudo fica em `posts/<id>/edicao/`, com as notas em `revisoes.json`.

### Etapa 1 · Assistir e entender (Analista)
- Assiste o vídeo inteiro, quadro a quadro: movimentação, gestos, enquadramento, luz, cenário.
- Transcreve com o tempo de cada palavra (Whisper no VPS) e entende o assunto, a ideia central e onde estão as frases fortes.
- Marca respiros, vícios ("né", "tipo"), gaguejos, repetições e takes repetidos do gancho.
- Faz o mapa de ocupação (rosto, mãos e corpo em cada quadro) e mede volume e ruído.
- Entrega `01_analise.json`.
- **Revisão 1:** a transcrição bate com o áudio? Nenhuma palavra errada? O assunto e as frases fortes foram entendidos? O mapa de ocupação acompanha os gestos?

### Etapa 2 · Cor (Colorista)
- Diagnóstico: como o bruto está (branco, exposição, contraste, saturação, pele) e como vai ficar.
- Grading **natural e levemente cinematográfico**: mexer no básico, sem pesar.
  - Pretos mais pretos (ponto preto firme), contraste leve.
  - Saturação geral baixa: o resto da imagem fica mais esbranquiçado e neutro.
  - Pele com cor natural e o rosa da boca preservado.
  - Igualar os takes entre si.
- Entrega `02_cor.json` + quadros antes e depois.
- **Revisão 2:** está gostoso de assistir? Não está forte nem pesado? A pele está natural e a boca rosada? O preto está firme sem esmagar detalhe? Os takes estão iguais?

### Etapa 3 · Corte (Montador)
- Corta junto vídeo e respiros do áudio: silêncios, vícios, gaguejos, repetições. Escolhe o melhor take do gancho.
- Respiro certo: curto na explicação, um pouco mais longo antes de frase forte.
- O começo pega no primeiro segundo.
- **Começo, meio e fim** (regra do Otávio, 29/11): o vídeo cortado precisa ter gancho, desenvolvimento e **uma conclusão que fecha o que foi dito**, antes da chamada. Não pode acabar do nada. Antes de cortar, marque na transcrição as quatro partes (gancho, corpo, conclusão, CTA). Se a conclusão gravada é fraca ou some no corte, avise o Otávio no storyboard em vez de pular direto para o CTA.
- **Todo corte cai dentro de um silêncio medido no áudio, nunca no tempo do Whisper** (`cortar.py` faz isso sozinho). O Whisper erra o começo e o fim das palavras em dezenas de milissegundos; cortar pelo tempo dele deixou pedaço de palavra ("é de", "re", "recosto", "s" repetido) e comeu começo de palavra no reel da Black Friday.
- Vício ou repetição **colado** numa palavra que fica (sem silêncio entre os dois, como "verdade a" ou "assim no") **não sai**: fica inteiro no áudio e só some da legenda. Melhor um "na verdade" inteiro do que meia palavra. Eles aparecem em `03_cortes.json → mantidas`. Se o Otávio quiser tirar um desses, a saída é regravar a frase ou cobrir com corte de imagem, nunca cortar no meio da fala.
- Entrega `03_cortes.json` + prévia cortada.
- **Revisão do áudio (obrigatória, antes da Revisão 3):**
  1. `python conferir_audio.py preparar PASTA` gera `conferir.mp3` (o áudio cortado) e `esperado.json` (as palavras que deveriam ficar).
  2. Sobe `conferir.mp3` para o repositório privado de brutos (`jobs/<id>/`) e roda a ferramenta `transcrever` nele. Salva o resultado em `PASTA/transcricao_corte.json`.
  3. `python conferir_audio.py comparar PASTA` compara palavra por palavra (inclusive **plural x singular**), mede cada emenda (voz no ponto do corte, "s" dos dois lados) e confere no áudio original que o que ficou de fora logo antes e depois de cada corte é silêncio nas três faixas (pega começo ou fim de palavra comido que o Whisper "completa" no texto, como "caram" lido como "ficaram"). Gera `07_audio.json`.
  4. Cada item de `problemas` é explicado ou corrigido: palavra **faltando** ou **trocada perto de uma emenda** é defeito de corte e volta para o corte; **sobrando** só é aceito se for vício colado (está em `mantidas`); grafia diferente do Whisper ("postos"/"posts", "de"/"do") vira aviso, não problema. Diferença longe de qualquer emenda costuma ser o Whisper ouvindo diferente nas duas passadas: confirme pelo contexto da frase.
  5. Só passa com zero problema sem explicação. O resultado entra na revisão final (critério Áudio do `REVISOR.md`).
- **Revisão 3:** todas as palavras estão certas e inteiras? Nenhuma sílaba cortada, nenhum pulo estranho na imagem? A frase continua fazendo sentido? O começo prende?

### Etapa 4 · Mapeamento de edição (Diretor de edição)
- Passa trecho por trecho e pergunta o que cabe em cada um:
  - dá para deixar **didático** (passo a passo, lista, número na tela)?
  - dá para deixar **explicativo** (esquema, comparação, tela dividida)?
  - dá para usar **imagem real** (print, foto, vídeo de apoio)?
  - qual **variação** de linguagem funciona melhor (texto atrás, recorte, zoom, rastreio, motion)?
- Para cada trecho, propõe de 2 a 3 opções e dá nota de **potencial de retenção** (prender e fazer assistir até o fim) a cada uma.
- Escolhe o caminho com a maior nota e escreve o plano: eixo, sistema visual (grade, tipografia, cor pelo fundo, um tipo de movimento) e o que acontece em cada frase.
- Entrega `04_mapa.md`.
- **Revisão 4:** o caminho escolhido é o de maior potencial? Tudo serve ao eixo? Tem algo novo a cada 1,5 a 2 s? Está coerente, sem efeito jogado?

### Etapa 5 · Edição (Designer + Motion + Legendista)
- Primeiro os quadros-chave parados, na grade e nas áreas livres, com a cor escolhida pelo fundo. Depois a animação, com uma curva só e no tempo das palavras. Por último a legenda palavra a palavra, embaixo do queixo, com as palavras-chave destacadas.
- Entrega a prévia editada + `05_edicao.json`.
- **Revisão 5:** nada cobre o rosto, nada cortado na borda, nada ilegível? O contraste está certo? O ritmo está bom? A legenda está sincronizada e sem erro? Lado a lado com a referência, o nível é comparável?

### Etapa 6 · Som (Sound designer)
- Assiste o vídeo editado e decide onde cabe efeito sonoro: só nas entradas que importam.
- Limpa a voz, nivela em -14 LUFS e coloca música (se houver) abaixando sozinha quando a voz entra.
- Entrega `06_mix.wav`.
- **Revisão 6:** o som ajuda ou distrai? A voz está sempre na frente? O volume está certo no celular?

### Etapa 7 · Finalização e revisão final (Finalizador + Revisor)
- Exporta (H.264, SDR bt709, 1080×1920, **na mesma taxa de quadros do bruto**: gravou em 24, sai em 24), gera a capa e confere no tamanho do celular.
- **Revisão final (agente revisor separado, `docs/REVISOR.md`):** assiste do começo ao fim e dá a nota geral. **Só passa com 9 ou 10**, junto com a frase: "este vídeo está pronto para cumprir o propósito dele". Só então ele vai para o Otávio aprovar. Abaixo de 9, volta para a etapa que puxou a nota para baixo.

### Virality Predictor em todo vídeo (Otávio, 12/12/2026: "Sempre usar o virality predictor nos vídeos, ok?")
Passo fixo, pelo conector Higgsfield (plano Starter, não gasta crédito; procedimento em `docs/HIGGSFIELD.md`):
- **Na etapa 3 (corte), antes de escolher o gancho:** corta os primeiros 15 s de cada tomada de gancho e roda o Predictor em todas. A nota de gancho e a retenção são registradas, mas **não escolhem nem desempatam o começo** (análise, 23/12, E23 fechado: nota de gancho × pulo com Spearman +0,16 em 7 reels desta conta; nos 2 recortes do E19, notas 37 e 45 deram 78,0% e 74,4%). Quem escolhe é o critério do editor, com a 1ª frase que fala com o dono sobre o problema dele (E26). Já está autorizado pelo Otávio rodar em todas as tomadas de cada vídeo, sem pedir ok a cada vez.
- **Na etapa 7, antes de mandar ao Otávio:** roda nos primeiros 15 s do corte final. A mensagem ao Otávio leva a nota de viralização, a do gancho e a retenção, sempre como "nota do Predictor" (é estimativa da ferramenta, não substitui a nota do revisor nem garante resultado).
- Tudo vai para `otahstudio-brutos/previsoes-virais.md`; depois de publicado, anotar as visualizações reais (24 h e 7 dias) para ver se a ferramenta acerta.
- Se o Predictor estiver fora do ar ou bater o limite diário, a esteira segue e avisa o Otávio em 1 linha.

Regras da esteira:
- Uma etapa não começa sem o arquivo e a nota aprovada da anterior. Se faltar dado (transcrição, por exemplo), ela para e avisa. Ela não inventa.
- Cada agente só mexe no que é dele. O montador não muda cor, o colorista não corta.
- O revisor devolve para a etapa certa, não para o começo.
- Tudo o que o Otávio corrigir vira regra na etapa responsável.

## 1. Antes de editar (pré-produção)

1. **Decupagem:** transcreva a fala com o tempo de cada palavra, marque as frases, as palavras-chave e os respiros.
2. **Eixo:** em uma frase, qual é a ideia do vídeo e qual sensação ele precisa deixar. Tudo o que entra serve ao eixo.
3. **Sistema visual do vídeo:** grade, tamanhos de tipografia (no máximo 3), cores (a paleta da marca), um tipo de movimento (mesma curva, mesma duração, mesma direção) e um tipo de som. Escreva antes de começar.
4. **Mapa de ocupação:** quadro a quadro, onde estão o rosto, as mãos e o corpo (detector de rosto + recorte da pessoa). Isso define as áreas livres.
5. **Quadros-chave:** desenhe os momentos principais como imagens paradas e avalie com a régua de design (grade, hierarquia, respiro, contraste) antes de animar. Se o quadro parado não fica bonito, o vídeo também não vai ficar.

## 2. Regras de posição

- Elemento só entra em área livre da grade. Se a mão vai passar por ali, ele muda de lugar ou espera a mão sair.
- Texto atrás da cabeça só de propósito, e a palavra importante precisa ficar inteira e legível.
- Nada encosta na borda nem sai cortado, a não ser numa saída animada de propósito.
- Respeite a zona segura do Reels: 250 px livres em cima e 340 px embaixo (1080×1920), e a lateral direita onde ficam os botões.
- A legenda fica abaixo do queixo e acima da zona de baixo. Nunca em cima da boca ou dos olhos.

## 3. Regras de cor (identidade do Otávio)

Atualizado em 12/12/2026 pelo Otávio ("podemos fazer fundo lima com texto preto e usar branco também... Ou branco com azul... Temos essa liberdade"). Antes era só preto ou lima.

- **Cores de texto liberadas:** preto #0B0B0C, lima #D4FF3A, branco #FFFFFF e azul da marca #1F4FFF. Nenhuma outra. Nada de contorno nem de sombra.
- **Pares fundo → texto (contraste medido):**
  - fundo preto ou escuro → lima (17:1) ou branco;
  - fundo lima chapado → preto (17:1);
  - fundo azul #1F4FFF chapado → branco (5,8:1) ou lima (5,0:1); preto no azul só em texto grande (3,4:1);
  - fundo branco ou branco-gelo #F2F2EE → azul (5,2 a 5,8:1) ou preto.
- **Hierarquia das telas chapadas (Otávio, 12/12, 12h14):** a maioria em **fundo branco** com texto e traço pretos, e o lima entrando como forma (marca-texto atrás da anotação, preenchimento de diagrama, pílula); ou **fundo lima** com texto e traço pretos, e o branco entrando como forma. Azul e branco ficam secundários. Lima sobre branco e branco sobre lima dão 1,2:1: nunca como texto nem como traço fino, só como área cheia com texto preto em cima. Testes aprovados para comparação: `docs/referencias/fontes/teste_desenho_branco.png` e `teste_desenho_lima.png`.
- **Azul da ID: em conferência.** O #1F4FFF veio do sistema de carrosséis; o azul medido no carrossel fixado da OTAHSTUDIO é ~#0050FF (mais puro e vibrante; branco nele dá 5,85:1, lima 5,06:1). O Otávio achou o #1F4FFF claro e pouco vibrante: usar #0050FF no vídeo até ele confirmar o hex oficial.
- **A cor sai do fundo, não do gosto.** Antes de colocar um texto ou elemento, meça a luminância do que está atrás dele. O lima nunca entra em fundo claro, porque some.
- O contraste mínimo é 4,5:1 para texto pequeno e 3:1 para texto grande. Se o fundo varia (parede, rosto, mão) e nenhuma cor passa, **o texto muda de lugar** (ou de tempo, ou uma tela chapada da marca entra atrás). Nunca se resolve com contorno ou sombra.
- Num mesmo vídeo, no máximo duas cores de texto sobre o rosto (ex.: branco na frase corrida e lima na palavra-chave); as telas chapadas seguem os pares acima.
- Vermelho #E5484D só como sinal de erro, nunca na legenda corrida.
- Vale para legenda, títulos, rótulos, mira e cartela final.

## 4. Movimento e ritmo

- Algo novo na tela a cada 1,5 a 2 s, sempre ligado ao que está sendo dito naquele momento.
- Os elementos entram no tempo da palavra (com tolerância de 2 quadros).
- Uma curva de movimento para o vídeo inteiro, com entrada rápida e saída suave. Nada de cada elemento se mexer de um jeito.
- Zoom e corte servem à fala: ênfase, troca de ideia, respiro. Nunca por enfeite.

## 5. Som

- **Mexer o mínimo na voz.** Filtro leve de grave (abaixo de 70 Hz) e volume. Redutor de ruído só se o ruído atrapalhar de verdade, e leve. Voz com cara de processada reprova (Otávio, 23/11: "parece que mexeu muito no áudio").
- O áudio fica sem perda (WAV/PCM) do bruto até o render final: é comprimido uma vez só, na exportação.
- Voz em primeiro lugar, a -14 LUFS.
- Efeito sonoro só em entrada que importa (troca de cena, palavra-chave, impacto) e **bem baixinho, só de fundo** (Otávio, 23/11: "quero mais baixinho, apenas de fundinho"). Padrão do `som.py`: `--nivel_sfx 0.02`.
- A música, quando houver, abaixa sozinha quando a voz entra.

## 6. Revisão (antes de chegar no Otávio)

Quem faz a revisão é o agente revisor separado (`docs/REVISOR.md`), nunca quem editou.

1. Compare lado a lado com a referência da vez, no mesmo tempo.
2. Dê nota de 0 a 10 por critério: eixo e coerência, grade e posição, contraste e cor, tipografia, ritmo, legenda, som, acabamento, fidelidade à marca.
3. **Nos portões das etapas, o mínimo é 8. Na revisão final, o mínimo é 9 e a meta é 10.** Abaixo disso, volte e corrija antes de mostrar.
4. Confira quadro a quadro os momentos de entrada e saída: nada cobrindo rosto, nada cortado, nada ilegível.

## 6b. Lições do reel da Black Friday (23/11/2026, reprovado pelo Otávio)

- **Qualidade de imagem:** um único encode com perda, no final. Intermediários sem perda ou quase. Nunca converter 24 → 30 quadros (quadro repetido trepida). Conferir a taxa de bits do bruto ao chegar: se veio comprimido pelo envio, avisar antes de editar.
- **Contorno neon em volta da pessoa:** não é padrão. Só se uma cena específica pedir, e no máximo uma vez.
- **Textos centralizados** no eixo do vídeo por padrão. Alinhamento à esquerda só com motivo de composição.
- **A moldura com ele (modo canto) também fica centralizada** no eixo x=540 (Otávio, 23/11: "meu vídeo poderia estar centralizado ao invés de direita").
- **Repertório, não fórmula:** fundo preto + texto + volta ao normal, em loop, é repetição. Cada ideia da fala pede a forma mais clara de mostrar: tela cheia em motion (você some e entra gráfico, contador, comparação, ícones), tela dividida, você pequeno no canto, print da fonte, tipografia animada. Cada bloco do vídeo tem linguagem diferente, e nenhum recurso repete duas vezes seguidas.
- **Storyboard antes do render:** o diretor manda uma folha com um quadro por cena e o porquê, para o Otávio corrigir antes da edição.
- **Áudio dos cortes (Otávio, 23/11: "às vezes no final ficou repetindo a letra S, ou cortando a palavra no final, no começo"):** o corte pelo tempo do Whisper deixava sobra de palavra cortada e comia sílaba. Agora todo corte cai em silêncio medido, vício colado fica inteiro (sai só da legenda), e o áudio cortado é transcrito de novo e comparado palavra por palavra antes de seguir (Revisão do áudio, etapa 3).
- **Segunda rodada (Otávio, 23/11: "o 'isso' corta", "21% caram até mais caros"):** dois furos que a transcrição não pegou, porque o Whisper "completa" a palavra comida no texto.
  - **Emenda de takes:** o take 2 entrava no meio do "isso". Ao juntar takes, transcreve cada take inteiro e corta só em silêncio, nunca no meio de palavra; se não houver silêncio, entra antes da palavra e com fade de 10 a 15 ms (sem estalo).
  - **Consoante surda (f, s, x, ch):** no volume total ela parece silêncio. O "fi" de "ficaram" caía fora do corte. Agora a pausa só conta como silêncio onde grave, médio e agudo estão no piso, e som colado na palavra (até 60 ms) nunca sai.
  - A revisão do áudio ganhou a checagem acústica: o que ficou de fora logo antes e depois de cada corte, no áudio original, tem de ser silêncio nas três faixas.

## 6c. Lições da revisão final de 27/11/2026 (reels WhatsApp e Fevereiro, nota 5 e 4 do revisor)

- **Nada de cinza, nem em rótulo pequeno.** Rótulo, mês, horário de mensagem, "ILUSTRAÇÃO": preto no fundo claro, lima no fundo escuro. Item apagado é lima (ou preto) com opacidade, nunca cinza.
- **Legenda nunca sobre a boca, inclusive na tela dividida.** Na dividida, a legenda vai para a metade da cena (`legenda_y` na cena), abaixo do gráfico; suba o gráfico se precisar.
- **Fala e tela dizem a mesma coisa no mesmo instante.** O gráfico entra já no valor da fala (FEV baixa quando ele diz "fevereiro"). Balão ou mensagem digitada escreve as palavras dele ("Ei, Fulano", não "Oi, Fulano"). Quando o balão mostra a fala, a legenda daquele trecho some (`"oculta": true` na palavra do `03_cortes.json`).
- **Legenda não junta duas frases.** Use `"quebra": true` na primeira palavra da frase nova ("MAIS BARATO" / "E FALA ASSIM").
- **Transição sem sujeira.** Texto da cena que sai some antes da fusão; nada translúcido passa sobre o rosto. Na dúvida, corte seco.
- **Sem 2 s parados.** Se a fala ainda não chegou na ideia da cena, a cena "pensa" (reticências, título grande que depois vira rótulo), mas não fica vazia.
- **O mesmo truque no máximo 2 vezes** (ex.: título em pílula com subtítulo preto sobre a pessoa).
- **Sempre cartela final** (~2,5 s, fundo escuro, rótulo + frase principal + pílula "Seguir") depois da última palavra, com o som ambiente da gravação. Nos últimos segundos com a pessoa, só a pílula "Seguir" no topo, como na referência. A chamada principal (mandar, salvar, seguir) é o maior texto da cartela.
- **Lapso que confunde a ideia sai no corte** ("fevereiro, que é o início do mês") quando há pausa dos dois lados.
- **Corte no quadro exato** (o `cortar.py` já faz): vídeo e áudio de cada trecho com o mesmo número de quadros; tempo arredondado em 3 casas pulava quadro e adiantava a voz.
- **Escala do disfarce de salto em 1,05**; 1,08 já amolece o rosto.
- **Todo item do `07_audio.json` leva `explicacao`** com a medição (piso da sala, emenda ou não, leitura do Whisper). Item sem explicação limita o Áudio a 5 na revisão.
- **Legenda contínua na troca de cena** (o `montar.py` não esconde mais a legenda antes do corte).
- **Balão de pensamento:** fundo #F2F2ED com rabinho, no máximo em 2 blocos do vídeo, com as palavras dele; a legenda daquele trecho some (`oculta`).

## 6d. Mapa de emoção (28/11/2026)

Antes do storyboard, leia `roteiro.batidas` no registro e `docs/ROTEIRO.md` → "Edição para a emoção". O vídeo tem **um pico**, na virada: hit seco ou entrada da trilha, punch-in e a frase em destaque, de preferência com meio segundo de silêncio antes. O gancho entra no quadro 0. Cena e tensão têm algo novo a cada 1,5 a 2 s. O princípio é respiro. A trilha (só com licença) fica 18 dB abaixo da voz e só sobe na virada e na cartela.

## 6e. Lições das revisões de 28–29/11/2026 (reels do concorrente e dos clientes de 6 meses)

- **Gancho entende sem som.** O texto do quadro 0 tem sujeito e conflito ("CONCORRENTE / PIOR QUE VOCÊ / MAIS CARO"), no máximo 6 palavras. Nem o gancho fica parado 2 s: um leve avanço de zoom e um detalhe que entra na palavra (sublinhado, pílula nova).
- **Rosto baixo no quadro:** a legenda das cenas com ele vai para a parede, acima da cabeça (`legenda_y` e `legenda_tam` na cena). Abaixo do queixo só quando cabe dentro dos 340 px de baixo.
- **Tela dividida mostra a cabeça inteira:** `rosto_pos` na cena (0,55 desce o recorte; o padrão 0,40 cortava a testa).
- **Um pico só, no tempo da palavra:** hit, palavra grande e punch-in juntos no começo medido da palavra da virada. Whoosh e pop no resto do vídeo ficam baixos; nada de whoosh em toda troca de cena.
- **Pausa entre frases é real:** quando duas frases do bruto ficariam coladas, a emenda entra no silêncio antes da palavra (ex.: 0,17 s antes de "Quer") ou um trecho de som de sala do próprio bruto entra como pausa, sob tela cheia em motion. Nunca começar o trecho na cauda da palavra anterior: meça o médio (300–3000 Hz) e entre só quando ele estiver abaixo de -40 dB.
- **Nada de fala inventada na tela.** Balão, mensagem e título usam as palavras dele. Exemplo de cliente ("Faz um descontinho?") que ele não disse reprova.
- **Legenda:** palavra que não está no áudio cortado sai (`oculta`); legenda escondida no fim de uma cena não vaza para a seguinte; a legenda entra no começo medido da fala; quando a cena já escreve a frase, a legenda some; quando a legenda encolhe para caber, quebre em dois blocos (`quebra`).
- **Não alternar pessoa / tela preta em loop.** Depois de duas cenas cheias escuras, a próxima ideia vai para outra família (dividida clara, pessoa no canto).
- **Mensagem digitada acompanha a fala** com quadros-chave por frase (cada frase termina de aparecer quando ele termina de dizê-la), não em velocidade constante.
- **A cena seguinte limpa a anterior:** o que sai some antes do que entra (sem rótulo sobreposto a título novo).
- **Depois da virada, respiro:** a palavra do pico fica sozinha na tela de 1,3 a 1,6 s, com 0,5 a 0,7 s de sala da mesma tomada antes da chamada.
- **A frase que fecha um bloco aparece na tela** ("você já tem a resposta"): se a legenda está oculta, a cena escreve a frase no tempo da fala.
- **Hit que não come a consoante:** quando a palavra depois do pico começa com consoante fraca ("te"), o impacto entra uns 40 ms antes e dura pouco (`cauda` no evento do `som.py`), já mais de 10 dB abaixo quando a consoante começa. Meça na mixagem final, não só na voz.
- **Zoom fixo numa cena** (tirar um ponto de LED na borda, por exemplo) começa antes do corte (`de` um pouco antes da cena), senão o primeiro quadro sai sem zoom e vira um tranco.
- **Recorte à mão (`recortar_base.py`):** rode o kit inteiro com `VIDEO_FPS=24` exportado (montar e som também; sem isso sai em 30 fps). Depois de restaurar o `03_cortes.json` remapeado, grave nele os `segmentos` novos: o `montar.py` usa as bordas dos trechos para a troca de escala.

- **Começo do corte também é emenda (criação, 16/12, recorte do E19):** o `checar.py` só mede emendas internas, e o recorte abriu com a sílaba "pal" de "principal". Transcreva os 3 primeiros segundos com 0,5 s de silêncio colado antes: é assim que a sobra aparece. Se as duas palavras foram ditas coladas, comece na frase seguinte.

- **Recorte pode mudar a ordem (criação, 18/12, 2º recorte do E19):** abrir na solução ("antes de qualquer reunião, pergunta…") reprovou na copy, porque a dica acabava no 1º terço. Com a fala do cliente primeiro e a pergunta depois, passou. Antes de montar, marque onde a pessoa já poderia parar satisfeita.
- **Camada de motion sobre vídeo:** intermediário em `.mkv` arredonda o tempo em milésimos e repete 1 em cada 3 quadros do motion. Use `.mp4` com `-video_track_timescale 24000` e confira que a animação avança em todos os quadros.
- **Sobra de legenda do reel de origem:** confira quadro a quadro os 5 primeiros e os 5 últimos quadros de cada trecho; a legenda gravada troca até 0,3 s fora da palavra.

## 7. Aprender com as métricas (a edição evolui)

Cada reel é um experimento. A esteira guarda **como** ele foi editado e, depois, **como** ele performou. Com o tempo, ela descobre o formato que mais segura e espalha, e o mapeamento de edição (etapa 4) passa a partir dele.

**Ficha de edição.** Toda edição grava no `registro.json`, dentro da peça, o campo `edicao`:
```json
"edicao": {
  "gancho": {"tipo": "pergunta | número | afirmação contraintuitiva | cena | provocação", "texto_tela": "...", "primeira_frase": "...", "visual": "zoom | texto atrás | recorte | corte seco | b-roll", "duracao_s": 1.8},
  "duracao_s": 38, "cortes_por_min": 24, "novidades_por_10s": 5,
  "tecnicas": ["texto atrás", "recorte", "rastreio", "tela dividida"],
  "legenda": "palavra a palavra, destaque lime",
  "cor": "natural cinematográfico", "som": {"efeitos": true, "musica": false},
  "cta": "comentário palavra-chave | seguir | salvar | enviar", "trial_reel": false,
  "variavel_testada": "gancho visual"
}
```

**Métricas que importam para a edição** (Parte B, todo dia, nos 30 dias de vida do reel):
- **Gancho:** taxa de pulo (quem passou direto nos primeiros segundos) e views. É a métrica do gancho.
- **Meio:** tempo médio assistido e porcentagem do vídeo assistida (tempo médio ÷ duração).
- **Fim:** replays, comentários e cliques no perfil.
- **Espalhar:** compartilhamentos, salvamentos, alcance de quem não segue e seguidores ganhos.

**Como testar sem se enganar:**
- **Mude uma coisa por vez.** Cada reel declara a `variavel_testada` (gancho visual, primeira frase, ritmo de corte, música, duração, CTA). O resto segue o melhor formato até ali.
- **Trial Reels para testar gancho:** o mesmo conteúdo com dois ganchos diferentes, mostrado só para quem não segue. É o teste mais limpo que existe.
- **Nada de conclusão com 1 vídeo.** Um padrão só vira regra com pelo menos 3 reels a favor e a diferença aparecendo nas métricas certas (por exemplo, gancho → taxa de pulo).
- **80/20:** 80% dos reels seguem o formato vencedor e 20% testam algo novo, para não estacionar.

**Ordem dos testes (regra do Otávio, 22/11/2026): gancho → miolo → CTA.**
1. **Fase 1 · Gancho.** Só o gancho varia: tipo, texto na tela, primeira frase, recurso visual, duração. Miolo e CTA seguem um padrão fixo. Métrica que decide: taxa de pulo (e views). O gancho é dado como acertado quando o vencedor se repete em pelo menos 3 reels e a taxa de pulo cai de forma consistente em relação à base (57,5% em 14/11).
2. **Fase 2 · Miolo.** Com o gancho vencedor travado, testa ritmo de corte, novidades a cada 10 s, técnicas, didático × explicativo, duração. Métricas: tempo médio assistido e porcentagem assistida.
3. **Fase 3 · CTA.** Com gancho e miolo travados, testa a chamada final (comentário com palavra-chave, seguir, salvar, enviar) e onde ela entra. Métricas: comentários, seguidores ganhos, compartilhamentos e salvamentos.
A fase atual fica escrita no topo da seção "Vídeo" de `data/aprendizados.md`. Só muda de fase quando a anterior estiver acertada.

**Onde o aprendizado fica:** na seção "Vídeo" de `data/aprendizados.md`, com o que funciona, o que não funciona, o teste em andamento e o placar de cada variável. A etapa 4 (mapeamento) lê essa seção antes de propor as opções, e a nota de potencial de retenção leva em conta o histórico.

## 8. Referências

- **Estética editorial (@arthurcbrooks, 8 reels, decupados em 12/12/2026):** rosto + inserts de arquivo que ilustram a palavra, tela de cor chapada como respiro, dois registros tipográficos, corte a cada ~2 s. Decupagem e tradução para a ID em `docs/referencias/estetica-editorial.md` Fontes do modo editorial (12/12): Inter na frase corrida, minúscula e pequena; **Covered By Your Grace** grande na palavra de ênfase e nas anotações; Mea Culpa opcional, no máximo 1 palavra-tese por vídeo. Vale para os reels de história; os outros seguem a legenda em caixa alta.
- **@fillrocha (anúncio "Possibilidades infinitas", nov/2026):** edição totalmente estilizada, com um sistema visual coerente. A decupagem do sistema dele (grade, tipografia, movimento, cor, som) entra aqui quando for feita.

## 9. Imagens: Pinterest é a fonte principal (12/12/2026)

Decisão do Otávio: as imagens dos vídeos e carrosséis vêm do Pinterest ("Lá teremos as imagens que procuramos e da melhor maneira possível"). Vale foto, propaganda antiga, filme, marca, cultura pop e pessoas. Ele foi avisado do risco de denúncia de direito autoral e decidiu assim.

- **Buscar em português e em inglês** e ficar com o que gera mais reconhecimento. Marca brasileira pede Brasil (ex.: "mulher comprando chinelo" no lugar de "woman shopping"); marca de fora pede o país dela.
- **Uma busca por fala do roteiro**, pensando no que a pessoa que assiste reconhece da própria vida (o notebook na mesa da janela para quem trabalha assim).
- Evitar imagem gerada por IA se passando por foto real (o Pinterest tem muitas): ficar com fotos reais e bem fotografadas.
- Não usar pobreza de pessoas reais como ilustração de "pobre": preferir o objeto (chinelo gasto) ou a época (rua em P&B).
- Como baixar: `engine/pinterest/baixar.py` (maior tamanho disponível, `.json` com o link do pin). As imagens vão para `otahstudio-brutos/imagens/<id-do-post>/<fala>/`, nunca para o repositório público.
- Servidor (painel): `docs/SERVIDOR-pinterest.md`.

### A imagem mostra a palavra (Otávio, 27/12/2026)

Retorno dele sobre a edição no estilo editorial: gostou do ritmo, "só precisa encaixar melhor as imagens, pq essas não teve nada haver".

- **Teste da imagem muda:** tire o som e a legenda. Se a imagem não disser a frase, troca. Objeto concreto ganha de conceito: "não tem como testar" pede uma caixa fechada; "nem te chama" pede um telefone parado; "pede desconto" pede a mão contando moeda.
- **Uma busca por frase no Pinterest**, em folha de contato, e a escolha é feita olhando 14 opções por frase. Imagem com cara de IA sai.
- **O que é do mundo dele se desenha:** perfil, feed e mensagem são telas feitas por nós, nunca foto genérica de celular.
- **Foto deitada entra em faixa** sobre preto, inteira. Cortar em pé costuma esconder o que ela mostra.
- **As fontes da edição ficam guardadas** no privado, em `edicoes/<data-nome>/` (roteiro de cenas, imagens com o link do pin e áudio). Sem isso a próxima correção obriga a montar tudo de novo.

## Regra de corte do Otávio (01/12)

A ideia completa fica. Corta erro, repetição e respiro; nunca a explicação que dá sentido. Começo, meio e fim têm que se entender sem o roteiro. Um reel mais longo com sentido vale mais que um curto "sem pé nem cabeça" (retorno dele nos testes 02 e 07).
