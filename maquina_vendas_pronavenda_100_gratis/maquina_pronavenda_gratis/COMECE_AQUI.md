# Rota Digital — projeto gratuito para divulgar a Formação Pronavenda

**Atualizado em 29/12/2026.** Conteúdo educativo e independente com indicação por link de afiliado. **Não é um site oficial do produtor.**

## O que foi feito

- Site responsivo pronto, em `site/`, com aviso explícito de afiliado e link `https://pay.kiwify.com.br/YBdgM7i?afid=r3U8lYiE`.
- Todos os **30 roteiros completos**, legendas e calendário editorial em `conteudos/`.
- Gerador em Python com imagens originais, FFmpeg e voz local gratuita (`automacao/marketing_bot.py`), sem assinatura ou chave de API paga.
- Alguns vídeos com narração de demonstração em `demonstracoes/`. Áudio feito por sintetizador local; pode soar robótico.
- Exemplo de **GitHub Actions** para renderizar um vídeo por dia, guardar como artefato e permitir baixar sem contratar servidor.
- Exemplo OPCIONAL de webhook Kiwify para Google Sheets via Apps Script gratuito, que precisa de testes e configuração.

## O que ainda NÃO está ativado

- A conta Cloudflare não foi conectada. O site ainda não foi publicado.
- Os vídeos não foram enviados para redes sociais. Agendar no Instagram/YouTube exige acesso às suas contas; a geração por GitHub Actions não publica automaticamente.
- Um bot de WhatsApp não está ativo; não há envio de mensagens para contatos sem consentimento.
- O webhook Kiwify/Google Sheets é exemplo de integração, não foi conectado nem validado com seu painel.
- Comissão, preço do checkout e regras específicas da afiliação ainda precisam ser conferidos.

## Ferramentas sem mensalidade

- **Cloudflare Pages Free:** hospedagem de site HTML/CSS/JS com endereço `*.pages.dev`. Não use Github Pages para esta landing page comercial.
- **Meta Business Suite:** agendamento gratuito de posts e Reels, com sua conta elegível.
- **YouTube Studio:** publicação programada gratuita.
- **GitHub Actions:** execução de rotina de vídeo em repositório PÚBLICO com runner padrão, sujeita às políticas e limites do GitHub.
- **Python, Pillow, FFmpeg, eSpeak NG:** ferramentas abertas, sem APIs com cobrança.
- **Piper TTS (opcional):** voz neural pt_BR, modelo a baixar gratuitamente, dependente de instalação e disponibilidade do arquivo.
- **Cloudflare Web Analytics:** métricas agregadas gratuitas do site (ativar no painel).

## Por onde começar: quatro passos

1. Envie o arquivo separado `site_cloudflare_100_gratis.zip` para Cloudflare Pages (instruções `docs/01_PUBLICAR_CLOUDFLARE.md`).
2. Abra o novo endereço `.pages.dev`, teste o quiz e os botões; verifique o identificador `afid` no checkout.
3. Publique e agende os vídeos disponíveis em Instagram e YouTube (`docs/02_PUBLICAR_VIDEOS_GRATIS.md`).
4. Se quiser geração agendada de um vídeo por dia, configure o repositório com GitHub Actions (`docs/03_GITHUB_ACTIONS.md`).

### Sobre a promessa de automação

**Custo de assinatura R$ 0 não significa publicação 100% autônoma.** A automatização total das duas redes exige credenciais, aprovações e configuração das APIs, que não estão conectadas. A estratégia simples, gratuita e confiável é gerar os arquivos automaticamente e programar as publicações nas ferramentas nativas. Mesmo assim você precisa monitorar falhas, comentários e resultados. Sem venda garantida.

### Referências oficiais

- Cloudflare Pages Direct Upload: https://developers.cloudflare.com/pages/get-started/direct-upload/
- Cloudflare Web Analytics: https://developers.cloudflare.com/pages/how-to/web-analytics/
- GitHub Actions Free: https://docs.github.com/en/actions/concepts/billing-and-usage
- Meta Business Suite: https://pt-br.facebook.com/business/learn/lessons/introduction-meta-business-suite
- YouTube programação: https://support.google.com/youtube/answer/1270709
- Kiwify webhooks afiliados: https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-webhooks-2ydtgl/
