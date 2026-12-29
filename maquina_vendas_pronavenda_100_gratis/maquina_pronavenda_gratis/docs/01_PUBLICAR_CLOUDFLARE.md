# 01. Hospedagem gratuita: Cloudflare Pages

**Custo de assinatura: R$ 0. Sem domínio comprado. Sem cartão necessário para a página estática, se a conta Free estiver disponível.**

1. Crie ou entre numa conta gratuita em https://dash.cloudflare.com/ .
2. Abra o menu **Workers & Pages**.
3. Vá em **Create application → Get started → Drag and drop your files** (o nome pode variar um pouco na versão do painel).
4. Dê um nome único ao projeto, por exemplo `rota-digital-ofertas` (se estiver disponível).
5. Arraste o arquivo `site_cloudflare_100_gratis.zip` que vem separado do pacote. Esse ZIP tem `index.html` e `privacidade.html` na raiz.
6. Confirme **Deploy site**, e depois **Save and Deploy** se solicitado.
7. A Cloudflare mostrará um endereço parecido com `https://rota-digital-ofertas.pages.dev`. O endereço exato só existe quando a sua conta cria o projeto.
8. Abra esse endereço pelo celular e no computador, veja se estilos e diagnóstico carregam e clique no botão da formação.
9. Antes de divulgar, confira se o checkout ainda tem `afid=r3U8lYiE` e se a sua afiliação está ativa.
10. Para métricas do site, abra **Workers & Pages → seu projeto → Metrics → Enable** no Web Analytics. Pode ser necessário novo deploy para a coleta começar.

**Atenção:** não cole tokens, senhas, credenciais ou dados pessoais dentro da pasta `site`. Este projeto estático não coleta nomes, emails nem telefones. A plataforma de checkout é externa e responsável pelos pagamentos.

A própria documentação da Cloudflare confirma que o Direct Upload aceita ZIP ou pasta via arrastar/soltar e publica num subdomínio `.pages.dev`.
https://developers.cloudflare.com/pages/get-started/direct-upload/
