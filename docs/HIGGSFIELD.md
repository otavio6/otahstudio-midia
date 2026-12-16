# Higgsfield · Virality Predictor (previsão antes de postar)

Pedido do Otávio (11-12/12/2026): prever o quanto um reel vai viralizar antes de postar, com o Virality Predictor da Higgsfield. Conector oficial ligado pelo Otávio em 12/12/2026, 13h41 (Claude → Personalizar → Conectores → "Higgsfield", `https://mcp.higgsfield.ai/mcp`).

## Regras do Otávio (valem sempre)

- Nunca pedir senha, chave ou código no chat. Login só pela tela do Higgsfield.
- **Conferir o custo antes da primeira análise** e dizer ao Otávio. Pela página oficial, o Virality Predictor é dos planos pagos e não gasta créditos; tem limite diário que não sobe com o plano; está em beta. Testado em 12/12/2026: no plano gratuito o Predictor recusa ("Requires basic plan or higher"); o Otávio assinou o **Starter** às 13h47 e o Predictor rodou o teste (job 70f60ebf…, vídeo de 4 s, ficou ~20 min na fila) e não descontou crédito (210 antes e depois). O "teste grátis de 3 dias" do conector vira assinatura Ultra (US$ 79 e depois US$ 129/mês) se não for cancelado: não usar.
- **Regra fixa desde 12/12/2026, 20h49 ("Sempre usar o virality predictor nos vídeos, ok?"):** todo vídeo passa pelo Predictor, nas tomadas de gancho (etapa 3) e no corte final (etapa 7), sem pedir ok a cada vez (`docs/EDICAO.md`, etapa 0). Lote de outra coisa que gaste crédito continua precisando do ok dele.
- Pagamento e assinatura são com ele.
- A nota é uma estimativa da ferramenta, não garantia. Quem fez o vídeo não dá nota ao vídeo (CLAUDE.md); a nota do Predictor é da ferramenta e é reportada como dela.

## Uso principal: escolher o gancho

Cada roteiro é gravado com 3 ganchos. Para cada tomada:

1. Cortar os **primeiros 15 s** (limite da ferramenta; até 200 MB) do bruto, sem perda de qualidade:
   `ffmpeg -ss 0 -i <bruto> -t 15 -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k <saida>_15s.mp4`
2. Rodar o Virality Predictor (ferramenta do conector; na CLI seria `higgsfield generate create brain_activity --video <clipe> --wait`).
3. Tabela por roteiro: tomada · nota de viralização (0-100) · nota do gancho · retenção (hold rate) · onde o mapa de calor cai · qual gancho usar.
4. Registrar em `otahstudio-brutos/previsoes-virais.md`: data, post, tomada, as três notas, gancho escolhido e, depois de publicado, as visualizações reais em 24 h e 7 dias (lembrar o Otávio de anotar), para ver se a ferramenta acerta.

## Onde estão os brutos

Repositório privado `otavio6/otahstudio-brutos` (`brutos/<data>-<nome>/`). Os 7 roteiros G3 (`posts/2026-12-g3-*` no repo público) estavam previstos para 12/12/2026 e **não foram gravados**: 0 brutos novos desde 30/11 no painel (corrigido pelo Guardião em 16/12; o texto dizia "lote gravado").
