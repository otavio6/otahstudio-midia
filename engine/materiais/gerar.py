import html, json, asyncio, os, sys
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'docs/materiais')
SO=sys.argv[2:]  # opcional: gerar só estes números (ex.: 15 16)
E=html.escape
L=lambda n=1: '<div class="ln"></div>'*n
M=[
dict(n='01-MARCA_checklist_de_5_perguntas',kw='MARCA',t='Checklist de 5 perguntas para saber se a sua marca tem *posicionamento*',intro='Responda com sinceridade, uma por uma. Anote a sua resposta em cada pergunta.',
 b=[('q',q,None,2) for q in ['Se eu tirar o seu logo, alguém lembra de você?','Por que o cliente pagaria mais por você do que pelo concorrente?','O que você faz que o concorrente não consegue copiar em uma semana?','Em uma frase, o que você vende: produto ou resultado?','Quem é o cliente exato que você quer atrair?']]+[('box','<b>Como ler o resultado:</b> se você travou em alguma pergunta, não é logo que falta. É posicionamento. Anote em qual pergunta você travou e comece por ela.')]),
dict(n='02-PRECO_modelo_de_mensagem_com_2_opcoes',kw='PREÇO',t='Modelo de mensagem com *2 opções*',intro='Nunca mande preço único. Com duas opções, o cliente escolhe entre as duas, e não entre comprar ou não comprar.',
 b=[('h','O modelo · copie e preencha'),('card',[('Para quem',''),('Serviço ou produto',''),('Básica · R$',''),('Inclui',''),('Completa · R$',''),('Inclui','+ acompanhamento e suporte')],'Oi! Temos 2 opções para você. Qual das duas faz mais sentido para você?'),
 ('h','A regra'),('p','A opção básica resolve. A opção completa resolve com acompanhamento. Quando o cliente disser que achou caro, lembre: ele está comparando um arquivo com uma marca, e ninguém explicou a diferença para ele.'),
 ('h','O que está dentro do seu preço'),('p','Liste 3 itens que o seu preço cobre:'),('nlines',3)]),
dict(n='03-POSICIONAMENTO_checklist_das_3_perguntas',kw='POSICIONAMENTO',t='Checklist completo das *3 perguntas*',intro='Responda as 3 perguntas e anote a sua resposta em cada uma. Posicionamento é um motivo específico, que só você entrega.',
 b=[('q','Se eu tirar o seu logo, alguém lembra de você?','Se a resposta é não, você tem um desenho bonito, não uma marca. Marca é o que fica na cabeça do cliente quando o logo some.',2),
 ('q','Por que o cliente pagaria mais por você do que pelo concorrente?','Se a resposta for “qualidade” ou “atendimento”, não é posicionamento: todo mundo diz isso. Posicionamento é um motivo específico, que só você entrega.',2),
 ('q','O que você faz que o concorrente não consegue copiar em uma semana?','Se tudo o que você faz pode ser copiado em uma semana, você compete por preço. Posicionamento é o que não se copia rápido: método, reputação, relação, sistema.',2),
 ('box','<b>Travou em alguma?</b> Anote qual foi e comece por ela.')]),
dict(n='04-CASO_checklist_para_julgar_qualquer_rebrand',kw='CASO',t='Checklist de 3 perguntas para julgar qualquer *rebrand*',intro='Vale para uma marca famosa, para a sua marca e para a do concorrente. Aplique em uma marca que você conhece e anote o resultado.',
 b=[('q','Quanto custou, e o que o preço cobre?','Pesquisa, estratégia, sistema, implantação? Ou só um desenho? Um arquivo custa pouco. Uma marca que vende custa o que está dentro do preço.',2,'Minha análise'),
 ('q','O que mudou de verdade, e o que foi mantido?','O que foi mantido é tão importante quanto o que mudou: ainda parece a mesma marca? O cliente antigo reconhece? O novo público entende?',2,'Minha análise'),
 ('q','O que faltou de estratégia?','Foi direto para o visual sem passar por posicionamento, público e promessa? Se sim, o rebrand é maquiagem, e maquiagem não segura preço.',2,'Minha análise'),
 ('box','<b>Para fechar:</b> que nota você daria a esse rebrand, de 0 a 10, e por quê? Anote e compare com a sua própria marca.'),('nlines',1)]),
dict(n='06-VERDADES_as_10_verdades_duras_sobre_marca',kw='VERDADES',t='As 10 verdades duras sobre *marca*',intro='As mesmas verdades do carrossel, para você salvar e mandar para o sócio.',
 b=[('ol',['Marca sem posicionamento acaba brigando por preço. Se ninguém sabe por que escolher você, ele manda o seu orçamento e o do concorrente pro sócio e pergunta qual é mais barato.','Tapa o logo do seu último post. O cliente ainda saberia que é seu? Se não saberia, o seu post parece o de todo mundo, e ele lembra de quem aparece primeiro.','Antes de pagar um logo novo, responde: pra quem é o seu negócio e por que alguém te escolhe?','Se a marca não ajuda a vender, ela vira enfeite. Antes de postar, pergunta: isso ajuda a vender? Post de “bom dia” com foto de café não responde.','A primeira frase do seu post fala de você ou do problema do cliente? Abre pelo que pesa pra ele hoje; o que você faz entra depois, como a saída.','Pergunta pro seu último cliente por que ele te escolheu. Se ele não souber dizer, na próxima ele escolhe pelo preço. Coloca essa resposta na bio e na primeira frase dos seus posts.','Se você some do feed, menos gente te vê. Na minha conta, em 13 dias, os dias com reel novo alcançaram 3 vezes mais gente que os dias sem. E quem não te vê não lembra de você na hora de comprar.','Desconto toda semana ensina o cliente a esperar o próximo. Se for dar, dá com motivo, data e fim.','O cliente quer ver avaliação recente: 74% procuram avaliações dos últimos 3 meses (BrightLocal, 2026, EUA). Pede avaliação pros clientes deste mês.','Marca forte cobra mais pelo mesmo trabalho.']),
 ('fields',[('Qual delas doeu mais aí? Anote o número','')])]),
dict(n='06b-VERDADES_pagina2_preco',kw='VERDADES',t='As 10 verdades duras sobre *preço*',intro='As mesmas do carrossel de 16/12, pra você salvar e mandar pro sócio.',
 b=[('ol',['Subir preço sem parar tem limite. O cliente avisa indo embora. Nos EUA, a dona do Doritos passou anos subindo preço e, em 2026, anunciou corte de até 15% pra parar de perder cliente (Marketeer, InvestNews/Bloomberg e CBS News, 03/02/2026).','Piorar o produto às escondidas parece mais injusto que subir o preço. Num estudo com mais de 17 mil participantes, 68,3% acharam injusto piorar a qualidade pra não subir; só 29% acharam injusto subir (Journal of Consumer Research/Esade, via La República, 31/08/2026).','Vai mexer no que você entrega? Avisa antes de ele descobrir. No mesmo estudo, com a piora avisada na embalagem, quem achava injusto caiu de 66,9% pra 21% num dos testes.','Faz meses que ninguém reclama do seu preço? Você tá cobrando pouco. Um “tá caro” de vez em quando é sinal de que o preço tá no lugar.','Antes de baixar porque acharam caro, olha quem achou. É o cliente que você quer atender? Se não for, antes de mexer no preço, muda pra quem você tá vendendo.','Falou o número, para de falar. Quem explica demais depois do preço parece que tá pedindo desculpa, e aí ele pede desconto.','Três anos sem reajuste viram um aumento grande de uma vez. Um pouco todo ano, avisado antes, assusta menos.','Urgência tem preço. Em vez de encaixar o pedido pra amanhã de graça, cobra a taxa de urgência.','Antes do número, ele já decidiu quanto você vale. Você respondeu 2 dias depois, por áudio de 4 minutos, com o orçamento numa foto torta, e o preço chega já parecendo caro.','Antes de dar desconto, oferece um brinde que custa pouco pra você: uma revisão em 30 dias, prioridade na agenda de janeiro.']),
 ('fields',[('Qual delas doeu no seu último orçamento? Anote o número','')])]),
dict(n='07-HACK_modelo_da_pasta_das_10_marcas',kw='HACK',t='Modelo da pasta das *10 marcas*',intro='O hack de 30 segundos: crie uma pasta no Instagram, salve 10 marcas que você admira e descubra o que elas têm em comum. Não é o logo. É a promessa, o tom e o público.',
 b=[('h','Passo a passo'),('ol',['Crie uma pasta no Instagram chamada “Marcas que admiro”.','Salve 10 marcas que você admira, grandes ou pequenas, do seu segmento ou não.','Para cada uma, responda: o que ela promete? Qual é o tom dela? Quem é o público dela?','Depois responda: o que as 10 têm em comum?']),
 ('p','Se as suas 10 marcas não têm nada em comum, você também não tem posicionamento. E é por aí que se começa.'),
 ('table',['Marca','Promete','Tom','Público'],[[str(i)+'.','','',''] for i in range(1,11)],'compact'),('fields',[('O que elas têm em comum','')])]),
dict(n='08-DOR_3_sinais_de_que_voce_esta_sendo_pago_como_quem_posta',kw='DOR',t='3 sinais de que você está sendo pago como *quem posta*',intro='Dor de quem constrói marca geralmente é a mesma. Veja se você se reconhece nestes 3 sinais.',
 b=[('qx','Te pedem preço antes de perguntar quem você é.','O cliente compara você com qualquer um, porque nada na sua marca diz por que você vale mais.'),
 ('qx','Te chamam de “quem faz post”.','Você faz posicionamento, preço, reputação e funil, e a empresa vê só “post bonitinho”.'),
 ('qx','Você vende, mas vive em guerra de preço.','Cada venda é uma negociação, porque a marca não está fazendo o trabalho de justificar o valor antes de você falar.'),
 ('fields',[('Quantos sinais você marcou? (de 3)','')]),('box','Se marcou 2 ou 3, não é talento que falta. É posicionamento.'),
 ('fields',[('Para começar: o que você vende',''),('Onde você mais perde: no preço, na reputação ou na presença','')])]),
dict(n='09-MARGEM_a_conta_da_margem',kw='MARGEM',t='A conta da *margem*, para copiar',intro='Faça essa conta com os seus números reais antes de dar desconto. Vende muito e não vê dinheiro? Comece por aqui.',
 b=[('h','Exemplo'),('table',['Item','Valor'],[['Preço do serviço ou produto','R$ 300'],['Custo direto','R$ 90'],['Taxa, imposto e comissão','R$ 45'],['Custo fixo por venda','R$ 60'],['<b>Lucro:</b> 300 − 90 − 45 − 60','<b>R$ 105</b>'],['<b>Margem:</b> 105 ÷ 300','<b class="hl">35%</b>']]),
 ('h','Agora com os seus números'),('table',['Item','Seu valor'],[['Preço','R$'],['Custo direto','R$'],['Taxa, imposto e comissão','R$'],['Custo fixo por venda','R$'],['<b>Lucro:</b> preço − custos','R$'],['<b>Margem:</b> lucro ÷ preço','%']]),
 ('box','<b>Leitura:</b> se a margem for menor que 20%, o problema pode não ser falta de cliente. É preço. Revise o preço antes de dar desconto.')]),
dict(n='10-HORA_teste_de_2_janelas_por_4_semanas',kw='HORA',t='Teste de *2 janelas* por 4 semanas',intro='Teste, não adivinhe, e compare tempo médio de exibição, não alcance total. Não existe hora mágica: existe a rotina do seu cliente.',
 b=[('h','As 2 janelas'),('two',[('Semanas 1 e 2 · janela A',[('Dia',''),('Horário','12h')]),('Semanas 3 e 4 · janela B',[('Dia',''),('Horário','18h')])]),
 ('h','Anote por post'),('table',['Medida','Post 1','Post 2'],[[m,'',''] for m in ['Data e hora','Alcance','Tempo médio de exibição','Curtidas / alcance','Envios / alcance','Salvamentos / alcance']]),
 ('box','<b>Regra de leitura:</b> às 10h o cliente está trabalhando; no almoço, no fim do dia e no domingo à noite ele está no celular. Se o tempo de exibição cair nas duas janelas por 3 a 4 posts seguidos, revise gancho e tema, não o horário.')]),
dict(n='11-AVALIACAO_modelo_para_pedir_avaliacao',kw='AVALIAÇÃO',t='Modelo para pedir *avaliação*',intro='Peça na hora certa, para quem saiu feliz: logo após a entrega, com o link pronto e a frase pronta.',
 b=[('h','O modelo · copie e preencha'),('card',[('Para quem',''),('Link da avaliação','')],'Oi! Foi um prazer te atender hoje. Você pode deixar sua avaliação no link acima? É rapidinho. Ela ajuda outras pessoas a encontrarem a gente com confiança. Muito obrigado!'),
 ('h','Para responder uma avaliação, em até 24 horas'),('card',[],'Obrigado! Ficamos muito felizes com seu retorno. Qualquer dúvida, estamos por aqui. — Equipe ____________'),
 ('h','Regras'),('ul',['Não peça para qualquer um, nem no mesmo dia de uma reclamação. Peça para quem saiu feliz.','Responda toda avaliação em 24 horas: avaliação sem resposta é vitrine apagada.'])]),
dict(n='12-PENSAR_3_perguntas_para_descobrir_a_objecao',kw='PENSAR',t='3 perguntas para descobrir a *objeção*',intro='Quando o cliente disser “vou pensar”, não diga “qualquer coisa me chama”. Pergunte, e depois chame no dia e na hora combinados.',
 b=[('ol',['<b>“O que ficou em dúvida, o preço, o prazo ou o serviço?”</b>','<b>“O que precisaria acontecer para você se sentir seguro para fechar hoje?”</b>','<b>“Posso te chamar [dia], às [hora], para a gente decidir juntos? Pode ser?”</b>']),
 ('box','<b>Depois:</b> chame no dia e na hora combinados. Follow-up é o serviço que você prometeu quando ele entrou em contato.'),
 ('h','Anote o combinado'),('fields',[('Dia e hora combinados',''),('O que ficou em dúvida','')])]),
dict(n='13-CAMPANHA_3_ideias_de_campanha',kw='CAMPANHA',t='3 ideias de campanha para a sua marca *ainda este mês*',intro='Três ideias simples, sem prometer benefício que você não possa cumprir. Escolha uma, execute e meça o retorno.',
 b=[('qx','Indicação de quem já é cliente','Liste quem comprou e saiu feliz nos últimos 30 dias. Envie uma mensagem agradecendo e pedindo uma indicação, sem prometer benefício que não possa cumprir.'),
 ('qx','Follow-up de quem pediu preço e não fechou','Liste quem pediu preço e sumiu. Envie o follow-up de 5 dias, adaptado para esse caso. Meça quantos retornaram.'),
 ('qx','Bastidor da sua semana','Mostre nos Stories como você trabalha: reunião, análise de marca, leitura, decisão de preço. Bastidor gera confiança, e confiança vende antes do preço.'),
 ('fields',[('Qual ideia você vai executar primeiro',''),('Quando','')])]),
dict(n='14-FOLLOW-UP_follow-up_de_5_dias',kw='FOLLOW-UP',t='Follow-up de *5 dias*',intro='Para quem pediu preço e sumiu. Não mande outro preço, nem desconto. Um modelo por dia, na ordem.',
 b=[('fields',[('Para quem','')]),
 ('day','Dia 1','Lembrete curto','Oi! Conseguiu ver a proposta que te passei?'),('day','Dia 2','Novidade, não cobrança','Oi! Chegou um horário novo nesta semana: ______ às ______. Quer que eu reserve para você?'),
 ('day','Dia 3','Pausa','Não envie nada neste dia.'),('day','Dia 4','Pergunta, não desconto','Oi! Só para te ajudar a decidir: o que ficou em dúvida, o preço ou o prazo?'),
 ('day','Dia 5','Encerramento com porta aberta','Oi! Vou fechar sua proposta por aqui. Se quiser retomar, é só chamar. Estamos à disposição.')]),
dict(n='15-SINAIS_10_sinais_de_marca_invisivel',kw='SINAIS',t='10 sinais de que a sua marca é *invisível*',intro='Marque cada sinal que acontece com você hoje. Se marcou 3 ou mais, não é falta de cliente: é falta de marca.',
 b=[('check',['Pedem preço antes de perguntar quem você é.','Te chamam de “quem faz post”.','Seu Instagram parece o do concorrente.','Ninguém lembra de você sem o logo.','Você vive dando desconto para fechar.','O cliente some depois de pedir preço.','Você posta e ninguém comenta.','Te indicam, mas ninguém te procura no Google.','Você vende, mas o preço é sempre negociado.','Se você sumir 30 dias, ninguém sente falta.']),
 ('fields',[('Quantos você marcou? (de 10)','')]),('box','<b>Por onde começar:</b> escolha o sinal que mais pesa no seu dia a dia e resolva só ele neste mês. Marca se constrói um sinal de cada vez.'),
 ('fields',[('O sinal que eu vou atacar primeiro','')])]),
dict(n='16-BIO_teste_de_bio_em_10_segundos',kw='BIO',t='Teste de bio em *10 segundos*',intro='Leia a sua bio por 10 segundos, como um estranho leria. Depois responda as 3 perguntas. Se alguma ficar em branco, a sua bio está ocupando espaço em vez de vender.',
 b=[('q','O que você faz?',None,2),('q','Para quem você faz?',None,2),('q','O que a pessoa ganha seguindo você?',None,2),
 ('h','Agora reescreva a sua bio · até 150 caracteres'),('nlines',3),('box','Bio não é frase bonita. É a primeira venda do seu perfil.')]),
]
def hl(t): 
    import re; return re.sub(r'\*(.+?)\*',r'<span class="hl">\1</span>',t)
def blk(b,qn):
    k=b[0]
    if k=='q':
        lab=b[4] if len(b)>4 else 'Minha resposta'
        qn[0]+=1; ex=f'<div class="ex">{b[2]}</div>' if b[2] else ''
        return f'<div class="q"><div class="qt"><span class="num">{qn[0]:02d}</span>{b[1]}</div>{ex}<div class="lab">{lab}</div>{L(b[3])}</div>'
    if k=='qx':
        qn[0]+=1; return f'<div class="q"><div class="qt"><span class="num">{qn[0]:02d}</span>{b[1]}</div><div class="ex">{b[2]}</div></div>'
    if k=='p': return f'<p>{b[1]}</p>'
    if k=='h': return f'<h3>{b[1]}</h3>'
    if k=='box': return f'<div class="box">{b[1]}</div>'
    if k=='nlines': return ''.join(f'<div class="nl"><span class="num">{i+1:02d}</span><div class="ln"></div></div>' for i in range(b[1]))
    if k=='ol': return '<ol>'+''.join(f'<li><span class="num">{i+1:02d}</span><span>{x}</span></li>' for i,x in enumerate(b[1]))+'</ol>'
    if k=='check': return '<ul class="chk">'+''.join(f'<li><span class="sq"></span><span>{x}</span></li>' for x in b[1])+'</ul>'
    if k=='ul': return '<ul>'+''.join(f'<li><span class="dot"></span><span>{x}</span></li>' for x in b[1])+'</ul>'
    if k=='fields': return ''.join(f'<div class="field"><span>{a}</span><div class="ln">{v}</div></div>' for a,v in b[1])
    if k=='card':
        fs=''.join(f'<div class="field"><span>{a}</span><div class="ln">{v}</div></div>' for a,v in b[1])
        return f'<div class="card">{fs}<div class="msg">{b[2]}</div></div>'
    if k=='table':
        cls=b[3] if len(b)>3 else ''
        th=''.join(f'<th>{h}</th>' for h in b[1]); tr=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in b[2])
        return f'<table class="{cls}"><tr>{th}</tr>{tr}</table>'
    if k=='two':
        return '<div class="two">'+''.join(f'<div class="card"><div class="ct">{t}</div>'+''.join(f'<div class="field"><span>{a}</span><div class="ln">{v}</div></div>' for a,v in fs)+'</div>' for t,fs in b[1])+'</div>'
    if k=='day': return f'<div class="day"><div class="dn">{b[1]}</div><div><div class="dt">{b[2]}</div><div class="msg">{b[3]}</div></div></div>'
CSS='''@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}
@font-face{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}
@font-face{font-family:D;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Regular.otf)}
@font-face{font-family:M;src:url(file:///usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf)}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#0B0B0C}
.pg{width:210mm;height:297mm;padding:15mm 16mm 13mm;background:#0B0B0C;color:#F4F4F1;font-family:I;font-size:10.5pt;line-height:1.45;display:flex;flex-direction:column;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid #2A2B2E;padding-bottom:8px}
.who{font-weight:600;font-size:9pt;letter-spacing:.04em}.who span{color:#8C8F94;font-weight:400}
.mono{font-family:M;font-size:7.5pt;color:#8C8F94;letter-spacing:.08em}
.kw{display:inline-block;margin-top:18px;background:#D4FF3A;color:#0B0B0C;font-family:M;font-size:8pt;font-weight:700;letter-spacing:.1em;padding:4px 9px;border-radius:3px}
h1{font-family:D;font-weight:400;font-size:27pt;line-height:1.08;letter-spacing:-.02em;margin:12px 0 8px}
.hl{color:#D4FF3A}.intro{color:#8C8F94;font-size:10.5pt;margin-bottom:10px}
h3{font-family:M;font-size:8pt;color:#D4FF3A;letter-spacing:.1em;text-transform:uppercase;margin:14px 0 6px}
p{margin:4px 0}
.q{margin:10px 0}.qt{font-weight:600;font-size:11pt;display:flex;gap:10px}.ex{color:#B9BBBE;margin:3px 0 0 30px;font-size:10pt}
.num{font-family:M;color:#D4FF3A;font-size:9pt;min-width:20px;padding-top:2px}
.lab{font-family:M;font-size:7pt;color:#8C8F94;letter-spacing:.08em;text-transform:uppercase;margin:6px 0 0 30px}
.q .ln{margin-left:30px}
.ln{border-bottom:1px solid #3A3B3F;height:22px;color:#8C8F94;font-size:9pt;display:flex;align-items:flex-end;padding-bottom:2px;flex:1}
.nl{display:flex;gap:10px;align-items:flex-end;margin:4px 0}
.box{border-left:3px solid #D4FF3A;background:#16171A;padding:10px 14px;margin:12px 0;border-radius:0 6px 6px 0}
ol,ul{list-style:none;margin:6px 0}li{display:flex;gap:10px;padding:5px 0;border-bottom:1px solid #1E1F22}
.sq{width:14px;height:14px;border:1.5px solid #D4FF3A;border-radius:3px;margin-top:3px;flex:none}.dot{width:6px;height:6px;border-radius:50%;background:#D4FF3A;margin-top:7px;flex:none}
.field{display:flex;gap:10px;align-items:flex-end;margin:8px 0}.field>span{white-space:nowrap;color:#B9BBBE;font-size:9.5pt}
.card{background:#16171A;border:1px solid #26272B;border-radius:8px;padding:10px 14px;margin:6px 0}
.card .msg,.day .msg{color:#F4F4F1;margin-top:6px;font-size:10.5pt}
.ct{font-weight:600;margin-bottom:2px}.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
table{width:100%;border-collapse:collapse;margin:4px 0;font-size:9.5pt}th{text-align:left;font-family:M;font-size:7pt;color:#8C8F94;letter-spacing:.08em;text-transform:uppercase;padding:5px 6px;border-bottom:1px solid #3A3B3F}
td{padding:6px 6px;border-bottom:1px solid #26272B;height:24px}table.compact td{height:22px;padding:3px 6px}
.day{display:flex;gap:14px;padding:9px 0;border-bottom:1px solid #1E1F22}.dn{font-family:M;color:#D4FF3A;font-size:8.5pt;min-width:44px;padding-top:2px}.dt{font-weight:600}
.body{flex:1;position:relative;overflow:hidden}.inner{transform-origin:top left}
.foot{border-top:1px solid #2A2B2E;padding-top:9px;display:flex;justify-content:space-between;align-items:flex-end}
.foot b{color:#D4FF3A;font-weight:600;font-size:10pt}.foot small{display:block;color:#8C8F94;font-size:7.5pt;margin-top:2px}'''
def page(m):
    qn=[0]; body=''.join(blk(b,qn) for b in m['b'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pg">
<div class="top"><div class="who">OTÁVIO HENRIQUE <span>· MARKETING &amp; BRANDING</span></div><div class="mono">@OTAVIOHENRIQVE</div></div>
<div><span class="kw">PALAVRA-CHAVE · {m["kw"]}</span></div><h1>{hl(m["t"])}</h1><div class="intro">{m["intro"]}</div>
<div class="body"><div class="inner">{body}</div></div>
<div class="foot"><div><b>Me segue no @otaviohenriqve: toda semana sai material novo</b><small>Branding é fazer o cliente lembrar de você antes do concorrente, e pagar mais por isso.</small></div><div class="mono">MATERIAL {m["n"][:2]}</div></div>
</div></body></html>'''
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page()
        for m in M:
            if SO and m['n'][:2] not in SO: continue
            h=os.path.join(OUT,m['n']+'.html'); open(h,'w').write(page(m))
            await pg.goto('file://'+h); await pg.evaluate('document.fonts.ready.then(()=>1)'); await pg.wait_for_timeout(300)
            ov=await pg.evaluate('''(()=>{const b=document.querySelector('.body'),i=b.querySelector('.inner');
              const av=b.clientHeight; let s=1.42;
              while(s>0.6){ i.style.width=(100/s)+'%'; i.style.transform='scale('+s+')'; if(i.scrollHeight*s<=av*0.98) break; s-=0.02; }
              return Math.round(s*100)})()''')
            await pg.pdf(path=os.path.join(OUT,m['n']+'.pdf'),format='A4',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
            os.remove(h); print(m['n'][:12],'escala',ov)
        await br.close()
    # VERDADES: a página 2 (preço) entra no mesmo PDF da palavra, depois das 10 de marca
    a=os.path.join(OUT,'06-VERDADES_as_10_verdades_duras_sobre_marca.pdf'); b2=os.path.join(OUT,'06b-VERDADES_pagina2_preco.pdf')
    if os.path.exists(a) and os.path.exists(b2):
        from pypdf import PdfWriter
        w=PdfWriter(); w.append(a); w.append(b2); w.write(a+'.tmp'); os.replace(a+'.tmp',a); os.remove(b2)
asyncio.run(main())
