# Pedido de mudança no servidor: Pinterest no painel

Para quem mexe no servidor do Instagram (MCP `Instagram OTAHSTUDIO`, painel ig.otahstudio.com.br) na VPS do Otávio. Pedido do Otávio em 12/12/2026: usar o Pinterest para achar fotos com estética certa para reels e carrosséis, "dentro do painel".

## Para que serve (e o limite)

O Otávio quer **baixar as imagens do Pinterest para usar nos carrosséis e vídeos** ("Quero as imagens de lá", 12/12, 12h29). O Pinterest não dá direito de uso sobre as imagens: a maioria dos pins é repostagem de foto de terceiros. Então cada imagem baixada recebe um **selo de licença** a partir da origem do pin, e o Otávio decide o que entra no post sabendo o risco (denúncia de direito autoral → post removido e aviso na conta; anúncio pago reprovado).

Decisão do Otávio (12/12, 12h30): **a imagem vem do próprio Pinterest**, sem trocar por outro banco ("Quero do Pinterest, nem quero dos outros"). Ele foi avisado do risco (denúncia de direito autoral → post removido e aviso na conta; anúncio pago com imagem de terceiro costuma ser reprovado). O `.json` de cada imagem guarda o link do pin e a origem, para dar crédito quando der e para trocar a imagem rápido se vier denúncia.

## Por que a API oficial (e não os MCPs do GitHub)

- O MCP oficial do Pinterest (developer.pinterest.com/about-pinterest-mcp) ainda não foi lançado (12/12/2026). Quando sair, avaliar trocar este módulo por ele.
- Os MCPs não oficiais raspam a API interna do site, às vezes com o cookie da sessão: contra os termos do Pinterest e com risco de bloquear a conta. Não usar.
- A API v5 oficial **não busca no Pinterest inteiro**: `GET /v5/search/pins` só procura nos pins da própria conta. O que ela faz bem é ler as pastas do Otávio, e é isso que este pedido usa.

## 1. Conexão (OAuth, sem chave no chat)

1. O Otávio cria o app em https://developers.pinterest.com/apps/ (o app pode passar por análise do Pinterest).
   - Redirect URI: `https://ig.otahstudio.com.br/pinterest/callback`
   - Escopos: `boards:read`, `pins:read` (e `boards:write`, `pins:write` só se ele quiser que o sistema salve pins por ele).
2. **App ID e App secret vão direto no `.env` da VPS** (`PINTEREST_APP_ID`, `PINTEREST_APP_SECRET`), digitados pelo Otávio. Nunca no chat, nunca no repositório.
3. No painel, um botão **Conectar Pinterest** abre o OAuth do Pinterest; o callback troca o código pelo token e guarda `access_token` + `refresh_token` cifrados na VPS. Renovar o token sozinho antes de vencer; se falhar, o painel mostra "Reconectar Pinterest".

## 2. Ferramentas MCP novas

| Ferramenta | O que faz | API |
|---|---|---|
| `pinterest_pastas` | Lista as pastas do Otávio (id, nome, nº de pins) | `GET /v5/boards` |
| `pinterest_pins` | Pins de uma pasta (ou seção): id, título, descrição, link de origem, URL da imagem no maior tamanho, data em que foi salvo. Paginado | `GET /v5/boards/{id}/pins` |
| `pinterest_buscar_meus` | Busca por palavra nos pins do próprio Otávio | `GET /v5/search/pins` |
| `pinterest_baixar` | Baixa a imagem de um pin no maior tamanho do Pinterest (originals → 1200x → 736x, como `engine/pinterest/baixar.py`) para `otahstudio-brutos/imagens/<id-do-post>/` (repositório **privado**) com um `.json` ao lado: link do pin, link de origem, autor e data | `GET /v5/pins/{id}` + `link` de origem + download |

Regras:
- Só leitura por padrão. Criar pasta ou salvar pin só com os escopos de escrita e com pedido do Otávio.
- Nada do Pinterest vai para o repositório público `otahstudio-midia` antes de virar post aprovado; o arquivo do post leva o crédito do `.json`.
- Respeitar o limite de chamadas da API (esperar e repetir quando vier 429).

## 3. Painel

- Aba **Referências**: as pastas do Otávio e os pins de cada uma, em grade.
- Em cada pin, um botão **Usar em…** que liga o pin a um post do registro (grava em `data/registro.json` → `referencias_visuais: [{pin_id, link}]` do post). O roteirista e o editor leem esse campo para montar o painel de referência da peça.
- Pasta sugerida: **OTAH · referências**, com seções por uso (reel, carrossel, telas de respiro, ilustração de traço).

## Como testar antes de valer

1. Conectar a conta, listar as pastas e ler 10 pins de uma pasta.
2. Rodar `pinterest_baixar` em dois pins e conferir a imagem no tamanho original e o `.json` e conferir que o arquivo caiu no repositório privado, com o `.json`.
3. Ligar um pin a um post de teste pelo botão **Usar em…** e conferir o campo no registro.

## Como usar hoje (antes do servidor)

Testado em 12/12/2026: a busca do Pinterest abre no Chrome do Otávio (mesmo sem login, os resultados carregam atrás do aviso de login) e o workspace baixa direto de `i.pinimg.com` no tamanho original.

1. Buscar no Pinterest pelo Chrome (filtro **Menos IA** ligado: muitos resultados de "aesthetic" são imagem gerada por IA).
2. Ler os `<img>` da página e pegar o caminho (`/236x/ab/cd/ef/<hash>.jpg`).
3. `python3 engine/pinterest/baixar.py <otahstudio-brutos>/imagens/<id-do-post> <caminhos...>`
4. Para ler as **pastas** do Otávio pelo Chrome, ele precisa estar logado no Pinterest nesse Chrome (o login é ele quem faz).
