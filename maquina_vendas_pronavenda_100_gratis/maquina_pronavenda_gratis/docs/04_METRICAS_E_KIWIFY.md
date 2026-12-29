# 04. Métricas e vendas sem mensalidade

### Métricas gratuitas do site

Na Cloudflare Pages, habilite **Metrics → Web Analytics → Enable**. Veja visualizações, origens e países agregados; não precisa contratar Google Analytics nem configurar cookies invasivos.

### Vendas

No painel da Kiwify verifique a **situação da afiliação, as vendas atribuídas ao seu link e as comissões realmente aprovadas**. O checkout é gerenciado pela Kiwify; não colocamos formulário de cartão na página.

### Planilha opcional com webhook gratuito

O arquivo `webhook_google_sheets/Code.gs` é exemplo de Google Apps Script que registra apenas data, tipo de evento e identificador de transação. Não guarda telefone, email ou nome de compradores. Ele **não é um certificado contábil**: valide as entradas com as vendas mostradas no painel da Kiwify.

Configuração:
1. Crie uma planilha Google, copie o ID a partir da URL, entre em **Extensões → Apps Script** e cole o arquivo `Code.gs`.
2. Defina duas **Propriedades do script**: `SHEET_ID` (ID da planilha) e `WEBHOOK_TOKEN` (código longo aleatório que só você guarda).
3. Publique como **Aplicativo da Web**, executando **como você**, e permitindo acesso por qualquer pessoa com o link, pois a Kiwify precisa enviar POST. A URL será pública; guarde o token em segredo.
4. Na Kiwify vá em **Apps → Webhooks → Criar Webhook**, selecione o produto e eventos. Utilize a URL da implantação acrescida de `?token=SEU_TOKEN`.
5. Use a opção **Testar Webhook** da Kiwify, confira logs no painel Kiwify e veja se apareceu linha na planilha.
6. Se o formato do JSON mudar, adapte os campos do script antes de confiar nos números. O produtor pode bloquear dados pessoais de afiliados; o script não depende desses dados.

A validação por token na URL limita disparos casuais, mas não prova criptograficamente que o pedido realmente veio da Kiwify. **Nunca trate a planilha como comprovante financeiro**; somente o painel de vendas da plataforma é a referência operacional. Revogue e troque o token se ele vazar. Serviços gratuitos têm cotas.

Fontes: https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-webhooks-2ydtgl/ ; https://developers.google.com/apps-script/guides/web ; https://developers.google.com/apps-script/guides/services/quotas
