# Foto nos posts: o que a Walks faz e como a gente usa

## Regra do Otávio (03/12/2026): todo carrossel tem foto ou imagem real, no mínimo na capa

"Tá tudo perfeito, mas falta isso pra melhorar." Carrossel só com tipografia e ilustração chapada não prende no feed. A análise abaixo (29/11) já dizia isso e não foi aplicada nos carrosséis seguintes; agora vira regra com nota:

- **Capa:** foto (módulo X, T19, T20) ou print real reconhecível. Sem isso, o critério Capa do crivo fica no máximo com 6 e a peça não sai.
- **Dentro:** pelo menos mais 2 elementos que a pessoa reconhece na hora (print, objeto, interface, rosto). É o que gera identificação.
- **O que gera rapport é o que a pessoa já conhece (correção do Otávio, 03/12, 12h):** marca famosa, filme, série, gente conhecida, app que todo mundo usa. **Foto genérica de banco não vende** e não entra mais como capa (as 5 escolhidas em 03/12 foram descartadas).
- **Fontes, em ordem:** (1) print real de coisa conhecida: Google, Pix, Spotify, WhatsApp, iFood, notícia sobre marca famosa (com a fonte na tela); (2) o Otávio com o objeto conhecido na mão (a latinha, o celular com o app aberto); (3) foto do Otávio do banco `fotos/otavio/`; (4) banco licenciado só como fundo de tela interna, nunca como capa.
- **Caso de marca famosa** entra como comentário: print da matéria ou da campanha com a fonte escrita, como faz a Walks. A gente não recria nem desenha a campanha, a logo ou a pessoa.
- **Rosto de famoso em post que vende serviço** pode parecer endosso e gerar pedido de direito de imagem. Só como print de notícia, com fonte, e o Otávio decide caso a caso.
- **Frame de vídeo selfie não serve de capa** (testado em 03/12: rosto grande demais, expressão no meio da fala, cara de amador).
- **Nunca:** desenhar logo, capa de álbum, personagem ou interface de marca de terceiro. Marca só aparece dentro de um print real enviado pelo Otávio.
- **Sem foto, segura a peça** e pede ao Otávio (lista abaixo).
- **Como a esteira faz o print sem o Otávio (03/12):** abre a página no navegador do app do Otávio com a tela de celular emulada (375×812), tira o print, borra avatar e dado pessoal e monta o celular com `engine/ferramentas/celular.py` (moldura escura, 458 px de largura, à direita da capa, título na coluna da esquerda com `maxw` 470). Fonte = o próprio site no topo do print. Site que pede justificativa (ex.: Forbes) fica de fora: procura outra fonte.

### Sessão de fotos (pedido ao Otávio, 03/12)
20 minutos com o celular na vertical, luz de janela, de preferência alguém fotografando. Sempre deixar espaço vazio em cima ou embaixo para o título.
1. Retrato meio-corpo olhando para a câmera, sério, parede lisa atrás (capa padrão).
2. O mesmo, sorrindo de leve.
3. No notebook, de perfil, concentrado.
4. Celular na mão, olhando a tela (WhatsApp/Instagram), sem mostrar a tela.
5. Em reunião com o João ou o André, de costas ou de lado (se eles autorizarem).
6. Apontando para um quadro, papel ou tela.
7. Mãos escrevendo num caderno ou post-it.
8. Escritório à noite (luz da mesa), para os temas de rotina do dono.
9. De pé, braços cruzados, corpo inteiro (para capa com título grande em cima).
10. Rua em BH ou aeroporto, de passagem (temas de vida e viagem).


Análise pedida pelo Otávio em 29/11/2026. Ele mandou prints de 4 publicações recentes da @walksbr: o vídeo em formato de tweet sobre a Prada, o carrossel "As melhores campanhas de 2026", o carrossel "Sua marca é" e o carrossel "Roube nosso cérebro criativo". Pediu um mapa técnico para a gente também usar foto. Isto é análise de padrão: não copiamos imagem, texto nem layout de ninguém.

## 1. O que eles fazem, peça por peça

### Vídeo "tweet + vídeo" (Prada)
- **Molde:** o print de um post do X no modo escuro, com o vídeo por baixo do texto. Ocupa a tela toda do reel.
- **Texto em 3 tempos:**
  1. tese contraintuitiva: "se qualquer marca consegue parecer premium com IA, parecer premium deixou de ser diferencial";
  2. o caso: "a Prada respondeu com um comercial feito a mão";
  3. loop aberto com tom de conversa: "e o resultado ficou f#*a".
- **Imagem:** o próprio filme da campanha. Para nós não serve: filme de marca tem direito autoral e pode ser bloqueado. O nosso equivalente é o Otávio com o objeto na mão, ou um print da matéria com a fonte.
- **Prova social na moldura:** números de visualização aparecem no print. Para nós, só número real.

### Carrossel "As melhores campanhas de 2026" (capa)
- **Foto da campanha em tela cheia:** rosto de celebridade num cenário surreal (a cabeça saindo de uma toca).
- **Título enorme em branco**, grotesca de espaço apertado, com textos pequenos encaixados nos buracos entre as palavras: "EDIÇÃO HOLIDAY / 2026", "DIOR, PRADA, GUCCI E +14", "ARRASTE PRO LADO". Cria cara de revista.
- **Moldura fixa de 4 cantos:** símbolo no canto superior esquerdo, nome no superior direito, @ no inferior esquerdo, ano no inferior direito.
- **Música em alta no carrossel**, posta no app.

### Carrossel "Sua marca é" (8 telas)
- **Capa:** foto macro de textura (grama ou pelo em ondas, feita com IA), monocromática verde-escura. O título fica incompleto ("Sua marca é") e obriga a arrastar. Embaixo, "ARRASTE PRO LADO →" com letras bem espaçadas.
- **Tela 2:** degradê verde → preto com uma lista de 5 palavras grandes. Cada uma tem um texto pequeno com tom de conversa ("Prazer em te conhecer", "Isso (não) é o fim", "Tchau"). O alinhamento alterna esquerda e direita, em zigue-zague, com linhas finas separando as palavras.
- **Tela 3: respiro.** Fundo branco com as colunas da grade aparecendo (linhas verticais finas). Texto em azul-marinho bem escuro, quase preto. Frase principal à esquerda e explicação menor à direita.
- **Telas 4 e 6:** paisagem (morro de grama, céu azul) com **uma pessoa minúscula** para dar escala e emoção. O título fica no céu, que é o espaço vazio da foto. O texto de apoio, à direita, varia a opacidade das palavras: a ênfase vem da luz, não do negrito.
- **Ritmo:** foto escura → tela lisa clara → foto clara. Nunca duas telas iguais seguidas.

### Carrossel "Roube nosso cérebro criativo" (10 telas)
- **Capa:** fundo branco com grade. A foto (vista aérea de plantação) fica num cartão de cantos arredondados, com o título em branco por cima. Embaixo, título grande com parte colorida ("7 seções." em verde, o resto em marinho). Texto pequeno à direita, com uma palavra sublinhada.
- **Textura de dados:** caracteres soltos (X, 1, 0, $, >) em cinza e verde-claro, como ruído digital. Dá um ar "tech" sem precisar de ícone.
- **Telas de conteúdo:** foto de paisagem no fundo com um **cartão branco de interface** por cima: etiquetas em pílula verde, lista "REGRA 01…04" em fonte mono, passo a passo 01→04 com bolinhas ligadas por linha. A informação densa vai no cartão e a foto fica de atmosfera.
- **Última tela:** degradê verde desfocado com a textura de dados, texto centralizado e chamada em pílula preta "● Comenta CÉREBRO". É a chamada por palavra no comentário, e deu 21 comentários.
- **A estrutura de texto deles**, mostrada na tela 9: curiosidade → história → camada → reflexão. É o mesmo esqueleto das nossas batidas em `docs/ROTEIRO.md`.

## 2. O tratamento da foto (por que "parece que não é IA")

Fotos que eles usam são quase sempre geradas, mas recebem tratamento de foto de verdade:

| Item | O que fazem | Valor de partida para nós |
|---|---|---|
| Contraste | Curva em S moderada, pretos firmes mas não esmagados | +15 a +20% |
| Saturação | **Seletiva:** só a cor dona da foto sobe (verde da grama, azul do céu). O resto fica neutro. | cor dona +15%, resto −20% |
| Profundidade | Neblina no horizonte e primeiro plano desfocado (profundidade de campo rasa) | névoa leve no fundo, desfoque no 1º plano |
| Escala | Uma pessoa minúscula ou um objeto pequeno no meio da paisagem | sujeito no terço de baixo |
| Grão | Grão fino de filme | 2 a 3%, nunca liso de plástico |
| Espaço do texto | A foto já é escolhida com um vazio grande (céu, textura, parede) | 40% da foto sem detalhe |
| Moldura | Nada de vinheta | igual à nossa regra |

O que denuncia IA e eles evitam: pele de plástico, simetria perfeita, saturação geral alta, brilho em tudo e mãos. Eles usam paisagem, textura e objeto, quase nunca gente de perto.

## 3. Como entra na identidade do Otávio

A Walks escreve em branco. **Nós continuamos só com preto #0B0B0C e lima #D4FF3A** (regra da marca). Para isso funcionar com foto:

1. **Foto escura** (textura, noite, paisagem fechada): título em lima. O tratamento é quase P&B frio, com **uma cor só** saturada: a cor do assunto. A latinha azul da Nivea fica azul e o resto cinza.
2. **Foto clara** (céu, parede, mesa clara): título em preto no espaço vazio.
3. **Informação densa:** cartão claro #F2F2EF com texto preto por cima da foto, cantos de 32 px. Etiquetas em pílula lima com texto preto. Rótulos tipo "REGRA 01" em fonte mono.
4. **Ritmo do carrossel:** alternar foto ↔ tela lisa (escura com grade ou clara com colunas). Nunca duas fotos seguidas sem um respiro.
5. **Capa:** foto + título incompleto ou caso concreto, com os 4 cantos da moldura (símbolo, OTAHSTUDIO, @otaviohenriqve, ano/número).
6. **Hierarquia por luz:** no texto de apoio, as palavras-chave em opacidade cheia e o resto a 60%. Sem negrito.
7. **Textura própria (não a de caracteres da Walks):** a grade sutil que já usamos, ou uma textura de linhas finas lima a 6%.

### De onde vem a foto (ordem)
1. Foto do Otávio: o produto de verdade, a mesa, a rua, o celular na mão (regra do caso de marca, `docs/ESTEIRA.md`).
2. Foto oficial de imprensa da marca, com crédito, quando o post é sobre aquela marca.
3. Banco de imagens com licença (Magnific Stock) para paisagem e textura.
4. Imagem gerada (Magnific) **só** de paisagem, textura ou objeto genérico, nunca imitando produto, logo ou pessoa real. Avisar na legenda quando parecer foto real.

### Tratamento padronizado
Toda foto passa pelo mesmo tratamento antes de entrar na arte: contraste, saturação seletiva da cor dona, grão e recorte no vazio para o texto. Assim as fotos de fontes diferentes ficam com a mesma cara. A ferramenta vai para `engine/foto.py` (a fazer), com a foto antes e depois na prévia para o revisor.

## 4. Formato novo para testar: "post do X" em reel
- Print de post do @otaviohenriqve no X (só se ele postar de verdade lá; nunca forjar), ou a mesma moldura no estilo da marca, sem fingir ser outra rede.
- Embaixo, o vídeo dele com o objeto, ou o print da matéria.
- O texto segue os 3 tempos: tese contraintuitiva + caso + loop aberto.
- Registrar como molde "testar" em `data/moldes.md`.
