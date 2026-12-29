#!/usr/bin/env python3
"""Gera, SEM APIS, uma fila editorial original de 30 roteiros em pt-BR."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
base=json.loads((ROOT/'roteiros_7_dias.json').read_text(encoding='utf-8'))
# Cada entrada: titulo, gancho, 5 cenas (titulo, texto explicativo), narracao completa.
content={
8:("Nicho: por que escolher um foco?", "Falar com todo mundo pode deixar sua mensagem vaga.", [
("Nicho é recorte", "Defina um grupo e um problema que você entende."),
("Observe dúvidas", "Procure perguntas repetidas e situações concretas."),
("Confira interesse", "Veja se existem pessoas buscando ajuda."),
("Teste um conteúdo", "Publique uma explicação útil e observe reações."),
("Ajuste com dados", "Não precisa acertar o nicho para sempre.")],
"Um nicho é um recorte de público com necessidades parecidas. Isso facilita criar uma mensagem clara, mas não precisa ser uma escolha definitiva. Comece por um problema que você entende. Observe perguntas feitas por pessoas reais. Veja quais tipos de solução já existem e quais dúvidas ainda ficam abertas. Produza um conteúdo educativo e analise o interesse sem depender só de curtidas. Depois, ajuste o foco de acordo com as respostas. Na bio há uma formação para conhecer; o link é de afiliado."),
9:("Como comparar duas ofertas de afiliado", "A maior comissão nem sempre significa a melhor indicação.",[
("Olhe o público", "A oferta serve para quem acompanha seu conteúdo?"),
("Leia a promessa", "Desconfie de promessas de lucro fácil."),
("Entenda o preço", "Confira valor, pagamento e reembolso."),
("Teste os links", "Cheque se o destino corresponde ao divulgado."),
("Prefira transparência", "Deixe claro que há comissão por indicação.")],
"Antes de divulgar um produto como afiliado, compare mais do que a porcentagem de comissão. Veja se a oferta combina com seu público e se as informações estão claras. Confira o conteúdo, o preço atualizado, a política de reembolso e o suporte oferecido pelo produtor. Teste o link para saber se leva à página correta. Evite afirmar que alguém ficará rico com um treinamento. Uma recomendação responsável ajuda o público a tomar uma decisão informada. Nosso link de indicação fica na bio, identificado como afiliado."),
10:("Margem de lucro sem complicação", "Receber por uma venda não significa que tudo virou lucro.",[
("Receita", "É o valor recebido pela atividade."),
("Custos", "Incluem ferramentas, taxas e materiais."),
("Lucro", "É o que sobra após descontar os custos."),
("Margem", "Compare o lucro ao valor da receita."),
("Anote tudo", "Pequenos custos mudam o resultado final.")],
"Quando uma pessoa começa a vender na internet, é comum olhar apenas para quanto recebeu. Só que receita não é lucro. Há custos possíveis, como ferramentas, taxas da plataforma, materiais e impostos. O lucro é o que sobra depois desses custos. A margem ajuda a comparar esse lucro com a receita e entender melhor a atividade. O hábito mais importante é registrar os números e conferir os dados reais. Para conhecer uma formação sobre modelos de venda online, consulte o link de afiliado na bio."),
11:("5 perguntas antes de indicar algo", "Uma boa indicação começa com pesquisa, não com pressa.",[
("O que resolve?", "Defina o problema que a oferta aborda."),
("Para quem serve?", "Observe perfil e nível de experiência."),
("O que entrega?", "Confira conteúdo e condições atuais."),
("Quais limites?", "Não prometa resultados individuais."),
("Por que indicar?", "Explique sua relação de afiliado.")],
"Antes de indicar qualquer oferta, vale responder cinco perguntas. Qual problema ela pretende resolver? Para qual público foi pensada? O que a pessoa realmente recebe? Quais limites ou condições precisam ser conhecidos? E qual é a sua relação com essa recomendação? Essas respostas ajudam a criar conteúdo menos exagerado e mais útil. Não é necessário convencer todo mundo; o objetivo é informar quem realmente tem interesse. Na bio existe uma sugestão de formação, divulgada por meio de link de afiliado."),
12:("Vídeo de 30 segundos: estrutura simples", "Um vídeo curto precisa de uma ideia, não de dez.",[
("Gancho", "Abra com uma pergunta ou problema específico."),
("Contexto", "Explique rapidamente por que importa."),
("Dica prática", "Mostre uma ação que a pessoa possa testar."),
("Resumo", "Repita o aprendizado em uma frase."),
("Convite", "Ofereça um próximo passo sem pressionar.")],
"Quer explicar um assunto em um vídeo curto? Comece com uma pergunta que a pessoa reconheça. Depois, dê contexto em uma frase. Apresente uma dica prática e fácil de experimentar. No final, resuma o principal ponto e sugira um próximo passo coerente com o tema. Cortes, imagens e legendas ajudam, mas não substituem clareza. Melhor ensinar uma coisa útil do que empilhar promessas. Se quiser conhecer mais temas ligados às vendas online, há um link de afiliado na descrição do perfil."),
13:("O que é uma página de vendas?", "Uma página boa ajuda a entender antes de decidir.",[
("Problema", "Explique o assunto em linguagem direta."),
("Proposta", "Mostre para quem a solução foi pensada."),
("Detalhes", "Inclua informações verificáveis e atuais."),
("Dúvidas", "Responda perguntas comuns sem inventar dados."),
("Ação", "Use botão claro e informe links de afiliado.")],
"Uma página de vendas é uma apresentação organizada de uma oferta. Ela deve explicar o assunto, mostrar para quem faz sentido e deixar as condições fáceis de conferir. Informações como conteúdo, preço e garantia precisam ser verificadas na fonte oficial. Uma seção de dúvidas pode evitar mal-entendidos. O botão final deve levar ao destino correto e informar quando existe uma comissão por indicação. Na nossa página independente, você pode comparar caminhos de vendas online antes de conhecer a formação indicada."),
14:("3 maneiras de entender seu público", "Antes de produzir conteúdo, tente ouvir as perguntas.",[
("Comentários", "Observe dúvidas em posts sobre o tema."),
("Pesquisas", "Compare perguntas comuns e palavras usadas."),
("Conversas", "Ouça interessados que procurarem você."),
("Agrupe temas", "Separe curiosidade, objeções e dificuldades."),
("Responda primeiro", "Transforme a dúvida em explicação clara.")],
"Entender o público não exige adivinhar a mente de ninguém. Você pode observar perguntas feitas em comentários públicos, pesquisar temas recorrentes e conversar com pessoas que voluntariamente procuram seu conteúdo. Agrupe as dúvidas em categorias, como primeiros passos, erros e comparação de opções. Depois, produza materiais que respondam essas perguntas com exemplos simples. O objetivo é ser útil, não coletar dados pessoais sem necessidade. Para mais temas de vendas pela internet, confira a formação indicada pelo link de afiliado na bio."),
15:("Por que atendimento faz diferença?", "Uma resposta clara pode valer mais que uma frase de impacto.",[
("Escute", "Entenda exatamente o que a pessoa perguntou."),
("Responda", "Use informações verificadas sobre o produto."),
("Não pressione", "Permita que ela avalie suas opções."),
("Seja honesto", "Admita quando você não souber algo."),
("Respeite limites", "Contato apenas quando houver permissão.")],
"No atendimento online, nem toda conversa precisa terminar em venda. Primeiro, tente entender a dúvida. Responda com informações verificadas, evitando prometer resultados ou prazos que não controla. Quando não souber um detalhe, encaminhe a pessoa para o canal oficial do produtor. Respeite a decisão de quem prefere não comprar e não envie mensagens insistentes. Um bom atendimento é parte da experiência de qualquer negócio. Nosso perfil reúne explicações sobre vendas e uma formação indicada com transparência por link de afiliado."),
16:("O que é tráfego orgânico?", "Você pode atrair visitas sem comprar anúncios.",[
("Conteúdo útil", "Explique dúvidas que já existem no mercado."),
("Busca", "Use títulos que descrevem o assunto com clareza."),
("Consistência", "Publique de forma sustentável para você."),
("Medição", "Compare visitas, cliques e interesse real."),
("Sem mágica", "Orgânico também exige trabalho e testes.")],
"Tráfego orgânico são visitas que chegam sem impulsionamento pago, por exemplo por pesquisas, compartilhamentos ou recomendações. Para começar, escolha um tema específico e responda dúvidas com clareza. Títulos descritivos ajudam as pessoas a entender o conteúdo. Publique em um ritmo que consiga manter e acompanhe mais do que o número de visualizações. Visitas interessadas importam mais que números vazios. O crescimento não é automático, mas pode ser testado sem comprar anúncios. Veja na bio uma formação sobre vendas online por link de afiliado."),
17:("Como observar concorrentes com ética", "Pesquisar o mercado é diferente de copiar conteúdo.",[
("Mapeie temas", "Veja quais dúvidas aparecem com frequência."),
("Entenda formatos", "Observe vídeos, textos e exemplos usados."),
("Procure lacunas", "Note perguntas que ficaram sem resposta."),
("Crie sua versão", "Use linguagem, exemplos e estrutura próprios."),
("Respeite autoria", "Não reutilize imagens ou falas sem permissão.")],
"Estudar conteúdos publicados por outras pessoas pode mostrar quais assuntos interessam ao público. Observe os temas mais discutidos e as dúvidas frequentes. Repare também nos formatos, como tutoriais e comparações. Depois, procure um ponto que possa explicar melhor, com seus próprios exemplos. Não copie roteiros, artes ou depoimentos de terceiros e nunca se apresente como autor do trabalho alheio. A comparação serve para aprender sobre o mercado, não para imitar. Na bio, há uma formação indicada por link de afiliado."),
18:("Depoimento real x depoimento inventado", "Uma história de resultado precisa ser verdadeira e contextualizada.",[
("Verifique a fonte", "Procure relatos realmente publicados pela pessoa."),
("Peça autorização", "Não use nomes e fotos sem permissão."),
("Dê contexto", "Resultado individual não é regra geral."),
("Evite montagem", "Nunca invente prints de conversas ou pagamentos."),
("Diga a verdade", "Sem prova, prefira conteúdo educativo.")],
"Depoimentos podem ser úteis quando são reais, autorizados e apresentados com contexto. Não é correto inventar mensagens, fotos ou comprovantes para convencer alguém a comprar. Mesmo quando uma pessoa teve um bom resultado, isso não significa que todos terão a mesma experiência. Quem divulga uma oferta precisa diferenciar opinião, informação comprovada e publicidade. Se não houver dados confiáveis, é melhor ensinar algo útil. Nossa recomendação de formação aparece no perfil com aviso claro de link de afiliado e sem promessas financeiras."),
19:("Portfólio simples para vender serviços", "Mostrar o que você sabe fazer pode ajudar a explicar seu trabalho.",[
("Escolha uma habilidade", "Defina um serviço que consegue executar."),
("Faça um exemplo", "Crie uma demonstração com dados fictícios."),
("Explique a entrega", "Mostre o processo e o resultado esperado."),
("Organize", "Use página simples com exemplos claros."),
("Seja transparente", "Diferencie projetos reais de exercícios.")],
"Se você pretende oferecer serviços online, um portfólio pode apresentar suas habilidades. Não é necessário inventar clientes: crie um exercício com dados fictícios e identifique como demonstração. Explique o problema, as etapas do trabalho e o que seria entregue. Organize os exemplos em uma página simples, de fácil leitura. Procure melhorar a apresentação conforme adquire experiência verdadeira. Oferecer serviços é um dos modelos de venda pela internet abordados na formação que indicamos. O link na bio é de afiliado."),
20:("Funil de vendas explicado sem mistério", "Nem todo visitante está pronto para comprar.",[
("Descoberta", "A pessoa encontra uma explicação útil."),
("Interesse", "Ela quer entender opções e diferenças."),
("Avaliação", "Compara informações e condições."),
("Decisão", "Escolhe comprar ou não, com autonomia."),
("Pós-venda", "Suporte e entrega precisam ser respeitados.")],
"Um funil de vendas descreve etapas pelas quais uma pessoa pode passar antes de uma compra. Primeiro, descobre um assunto. Depois, busca informações e compara opções. Só então pode decidir se determinada oferta atende ao que precisa. Nem todos compram, e isso é normal. A função do conteúdo é ajudar em cada etapa sem pressionar nem esconder condições. Depois da compra, entrega e suporte dependem do vendedor responsável. Se quiser conhecer uma formação sobre esses temas, a indicação na bio usa link de afiliado."),
21:("3 mitos sobre trabalhar pela internet", "Vender pela internet não elimina planejamento nem riscos.",[
("Mito: é imediato", "Aprendizado e construção levam tempo."),
("Mito: é sem custo", "Podem existir ferramentas, taxas e impostos."),
("Mito: todo mundo vende", "Resultado depende de múltiplos fatores."),
("Realidade", "Teste, estude e registre o que acontece."),
("Próximo passo", "Compare modelos antes de investir.")],
"Quando alguém fala em vender pela internet, aparecem alguns mitos. O primeiro é achar que qualquer pessoa terá resultados imediatos. O segundo é imaginar que nunca haverá custos. O terceiro é acreditar que basta publicar um link para vender. Na prática, diferentes modelos exigem habilidades, pesquisa, atendimento e acompanhamento de resultados. Antes de investir dinheiro ou tempo, compare opções e veja o que combina com sua realidade. Na bio, você encontra uma formação indicada por link de afiliado, sem promessa de renda."),
22:("FAQ: dúvidas que uma página precisa responder", "Perguntas frequentes são parte da decisão informada.",[
("Para quem?", "Explique o perfil indicado para a oferta."),
("O que inclui?", "Mostre exatamente o que é entregue."),
("Quanto custa?", "Direcione para valor atualizado da fonte."),
("Como funciona?", "Deixe pagamento e acesso transparentes."),
("E as condições?", "Mostre garantia e suporte, se confirmados.")],
"Uma seção de perguntas frequentes pode evitar frustrações antes da compra. As dúvidas mais importantes costumam ser: para quem a oferta serve, o que será entregue, quanto custa, como ocorre o acesso e quais são as condições. Sempre confira esses dados no site oficial do responsável, porque valores e regras podem mudar. Evite respostas vagas e não invente garantias para deixar a oferta mais atrativa. Nossa página reúne informações educativas e redireciona ao checkout pelo link de afiliado identificado."),
23:("Um erro comum ao precificar serviços", "Cobrar pelo serviço exige considerar mais do que horas de execução.",[
("Tempo real", "Conte reunião, produção e revisões previstas."),
("Despesas", "Considere ferramentas e custos operacionais."),
("Escopo", "Defina o que está incluído no serviço."),
("Margem", "Reserve espaço para despesas e imprevistos."),
("Comunique", "Apresente proposta e prazos realistas.")],
"Ao definir o preço de um serviço, um erro comum é calcular apenas o tempo de execução. Também podem existir reuniões, revisões, ferramentas, impostos e outras despesas. Para evitar confusões, descreva o escopo, as entregas e o prazo antes de aceitar o projeto. Faça contas com base na sua realidade e explique o que pode gerar custo adicional. Nenhuma fórmula única serve para todo profissional. Entre os modelos de vendas online, a prestação de serviços é uma opção para estudar. O link na bio é de afiliado."),
24:("O que acompanhar no primeiro mês?", "Números ajudam a decidir o que melhorar, mesmo sem vender.",[
("Alcance", "Quantas pessoas encontraram seu conteúdo?"),
("Visitas", "Quantas abriram sua página explicativa?"),
("Cliques", "Quantas demonstraram interesse no checkout?"),
("Compras", "Valide as vendas na plataforma oficial."),
("Aprendizado", "Repita temas úteis e ajuste os fracos.")],
"No primeiro mês, vale acompanhar indicadores simples. Observe o alcance dos vídeos, as visitas à página, os cliques no link e as vendas efetivamente confirmadas na plataforma. Muitos acessos sem interesse podem indicar mensagem vaga. Poucas visitas podem pedir melhoria no tema ou no formato. Não tire grandes conclusões de um único dia. Compare conteúdos e mudanças ao longo do tempo, sem fabricar números ou depoimentos. Na bio, há uma formação sobre vendas online que recomendamos por meio de link de afiliado."),
25:("Como usar IA sem perder a responsabilidade", "Uma ferramenta de IA pode acelerar tarefas, mas não confirma tudo sozinha.",[
("Ideias", "Use IA para levantar perguntas sobre o tema."),
("Roteiros", "Esboce conteúdo claro e educativo."),
("Revisão", "Confira afirmações, links e condições."),
("Direitos", "Não copie imagem ou áudio sem licença."),
("Transparência", "Identifique publicidade e recomendações.")],
"A inteligência artificial ajuda a transformar ideias em roteiros, títulos e materiais visuais. Isso não elimina a necessidade de revisar fatos. Antes de publicar, confira se o conteúdo não inventa garantias, valores, depoimentos ou características do produto. Use imagens, vozes e trilhas com direitos apropriados. Quando houver indicação comercial, explique claramente a relação de afiliado. A IA é uma ferramenta, não uma garantia de resultado. Para conhecer modalidades de vendas online, veja a indicação na bio; o link é de afiliado."),
26:("Como divulgar com transparência", "Uma boa divulgação deixa clara a relação comercial.",[
("Identifique", "Mostre que se trata de publicidade de afiliado."),
("Explique", "Diga por que a oferta pode interessar."),
("Verifique", "Confira informações antes de publicar."),
("Evite pressão", "Não use escassez ou urgência inventada."),
("Respeite", "A decisão de compra pertence ao público.")],
"Quem recomenda um produto por comissão deve deixar essa relação visível. Isso ajuda as pessoas a avaliar a indicação sabendo que existe um interesse comercial. Explique o tema de forma honesta, verifique as informações e direcione para as condições oficiais. Não invente escassez, depoimentos ou valores para pressionar alguém. É possível produzir conteúdo útil e recomendar uma oferta ao mesmo tempo. Esta publicação divulga uma formação relacionada a vendas online; o link no nosso perfil é de afiliado."),
27:("Quando vale mudar de estratégia?", "Uma semana ruim não prova que tudo está errado.",[
("Defina hipótese", "O que você tentou alcançar com o conteúdo?"),
("Observe dados", "Compare retenção, visitas e cliques reais."),
("Mude uma coisa", "Teste tema, gancho ou formato separadamente."),
("Dê contexto", "Compare amostras e períodos similares."),
("Documente", "Anote o que funcionou ou precisa melhorar.")],
"Alterar sua estratégia a cada vídeo pode dificultar o aprendizado. Primeiro, defina o que pretende testar: tema, título, formato ou chamada. Observe os dados disponíveis e compare conteúdos semelhantes. Faça uma mudança por vez, quando possível, e registre as conclusões. Nem todo resultado ruim exige abandonar o projeto; às vezes o conteúdo não estava claro ou alcançou um público diferente do esperado. Se você quer estudar os modelos de vendas digitais, há uma formação indicada na bio por link de afiliado."),
28:("Como escolher o próximo conteúdo?", "As perguntas do público podem orientar seus próximos vídeos.",[
("Liste dúvidas", "Anote comentários e perguntas voluntárias."),
("Agrupe", "Separe temas repetidos em categorias."),
("Priorize", "Escolha as dúvidas mais úteis para responder."),
("Varie", "Teste exemplos, perguntas e comparações."),
("Revise", "Não repita vídeos iguais apenas por volume.")],
"Quando chega a hora de pensar no próximo vídeo, você pode começar pelas dúvidas que já aparecem. Leia comentários públicos e perguntas recebidas de pessoas interessadas. Agrupe os assuntos, escolha uma pergunta importante e tente explicá-la com um exemplo simples. Varie o formato para descobrir qual ajuda mais o público, sem publicar cópias quase iguais só para manter frequência. Bons conteúdos são resultado de observação e revisão. No nosso perfil também há uma formação sobre vendas online, indicada por link de afiliado."),
29:("O que avaliar antes de comprar uma formação?", "Nem todo curso é a melhor escolha para toda pessoa.",[
("Objetivo", "Qual habilidade você deseja desenvolver?"),
("Conteúdo", "A grade aborda o que precisa aprender?"),
("Produtor", "Verifique quem oferece e responde pelo curso."),
("Condições", "Confira preço, acesso e suporte atualizados."),
("Decisão", "Compare com opções e materiais gratuitos.")],
"Antes de comprar uma formação online, tente definir qual habilidade deseja desenvolver. Leia a proposta e a grade apresentada pelo produtor. Confira quem é responsável pelo curso, qual é o valor atualizado e como funcionam o acesso, o suporte e as condições de compra. Compare também materiais gratuitos e outras formas de estudo. A compra só faz sentido se combinar com seus objetivos e orçamento. Na bio, deixamos uma indicação de formação sobre modalidades de vendas online. O link é de afiliado."),
30:("3 caminhos para estudar vendas online", "Depois de um mês de conteúdo, vale comparar os modelos.",[
("Produtos digitais", "Conteúdo acessado e entregue pela internet."),
("Produtos físicos", "Vendas com estoque ou logística de entrega."),
("Serviços online", "Atividades realizadas para clientes."),
("Exigências", "Cada modelo tem habilidades e custos próprios."),
("Comece pelo básico", "Escolha um assunto e continue aprendendo.")],
"Ao longo desta série, vimos que existem vários caminhos de vendas pela internet. Produtos digitais podem incluir cursos e materiais; produtos físicos exigem atenção à entrega e ao atendimento; serviços online envolvem oferecer uma habilidade a um cliente. Cada modelo tem exigências diferentes, e nenhum garante resultados. O passo inicial é estudar, comparar possibilidades e aprender com testes responsáveis. Se quiser conhecer uma formação que aborda essas modalidades, visite a página indicada no perfil. É uma recomendação independente com link de afiliado."),
}
for day in range(8,31):
    title,hook,scenes,narration=content[day]
    assert len(scenes)==5,day
    caption=(f"{hook}\n\nHoje: {title}. No vídeo, apresentamos pontos para estudar o assunto sem promessas de ganhos. "
             "Salve para consultar depois e, se fizer sentido, conheça a formação indicada no link da bio.\n\n"
             "🔎 Divulgação com link de afiliado: podemos receber comissão em compras elegíveis. "
             "Conteúdo informativo; resultados dependem de diversos fatores.\n\n"
             "#vendasonline #marketingdigital #empreendedorismo #publicidade")
    base.append(dict(dia=day,slug=f'dia_{day:02d}',title=title,hook=hook,narration=narration,
                     scenes=[dict(headline=h,body=b) for h,b in scenes],caption=caption))
assert len(base)==30
for a in base:
    assert len(a['scenes'])==5,a['dia']
    for scene in a['scenes']:
        assert len(scene['headline'])<75,a['dia']
        assert len(scene['body'])<135,a['dia']
(ROOT/'roteiros_30_dias.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(ROOT/'legendas_30_dias.txt').write_text('\n\n'.join(f"DIA {i+1:02d} — {v['title']}\n\n{v['caption']}" for i,v in enumerate(base))+'\n',encoding='utf-8')
print('30 roteiros completos e 30 legendas gerados.')
