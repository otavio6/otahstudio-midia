# Pedido 3 ao servidor: entrega automática do material da palavra-comentário

Pedido do Otávio em 05/12/2026, 22h53: quando alguém comentar (ou mandar no direct) a palavra-chave de um post, o sistema responde e manda o material sozinho, e o painel mostra tudo, "para não ter BO". Isto muda a regra antiga de que o sistema não responde comentário nem direct: **vale só para palavra-chave**, nada mais.

## Configuração (já está no repositório)

`data/palavras-chave.json`: para cada palavra, as variações aceitas, se está ativa, o PDF (`url` pública no GitHub), a resposta pública e a mensagem do direct (`{nome}` = primeiro nome do perfil; `{link}` = link do PDF). O servidor lê esse arquivo a cada 10 min. Os PDFs ficam em `docs/materiais/`.

## Fluxo

1. **Webhook** da Meta assinado nos campos `comments` e `messages` da conta @otaviohenriqve.
2. **Comentário novo** num post nosso: normalizar o texto (maiúsculas, sem acento, sem pontuação) e procurar uma palavra ativa como palavra inteira. Achou e a pessoa ainda não recebeu essa palavra:
   - **resposta privada** ao comentário (`POST /{ig-user-id}/messages` com `recipient: {"comment_id": ...}`) com a mensagem `dm` do arquivo e o link;
   - **resposta pública** no comentário (`POST /{comment-id}/replies`) com `resposta_publica`;
   - registra a entrega.
3. **Mensagem no direct** com a palavra: responde na mesma conversa (dentro da janela de 24 h aberta pela pessoa) com a mesma `dm`.
4. **Uma entrega por pessoa e por palavra.** Se a pessoa comentar de novo, não manda de novo. Comentário do próprio @otaviohenriqve não dispara.
5. **Limites:** no máximo 1 envio a cada 3 s e 200 por hora (a Meta derruba conta que dispara rápido demais). Resposta privada só vale para comentário de até 7 dias e uma vez por comentário: fora disso, vai para a fila manual.
6. **Falhou** (permissão, janela fechada, erro da API): não tenta em loop. Marca como "falhou" com o motivo e põe na fila manual do painel, com a mensagem pronta para o Otávio mandar no app.

## Painel: aba "Palavras"

- Lista do dia: post, @ da pessoa, comentário, palavra, status (enviado, falhou, manual) e hora.
- Contadores por palavra e por post: comentaram, receberam, falharam.
- Botão "Mandar agora" nos itens da fila manual (copia a mensagem e abre o direct).
- Chave liga/desliga por palavra e uma chave geral "Pausar entregas".
- A análise da noite lê esses números (`painel_palavras`, ferramenta nova no MCP, só leitura) e grava em `data/performance/`.

## Permissões da Meta

Precisa de `instagram_business_manage_messages` e `instagram_business_manage_comments` (ou as equivalentes do login do Facebook) e do webhook verificado. Como a conta é do dono do app, o acesso padrão basta. **Não trocar o token atual**: só acrescentar as permissões se faltarem.

## Como testar antes de ligar

1. Com a chave geral desligada, comentar MARCA de uma conta de teste num post: o painel deve mostrar o item como "seria enviado".
2. Ligar só a palavra MARCA, comentar de novo de outra conta de teste: conferir resposta pública, direct com o link e o registro.
3. Comentar MARCA de novo da mesma conta: não pode mandar outra vez.
4. Só depois ligar as outras palavras.
