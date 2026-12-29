# 03. Gerar vídeo diariamente sem pagar hospedagem de tarefas

GitHub Actions executa o gerador em runner padrão no repositório público, gratuitamente nos termos vigentes. Não use runners premium. Isso produz um arquivo para download; NÃO publica sozinho no Instagram/YouTube.

1. Crie uma conta gratuita em https://github.com/ ou entre na sua.
2. Crie um repositório **Public** chamado, por exemplo, `rota-digital-automacao`. O repositório é público: não publique senhas, dados pessoais, listas de contatos ou tokens.
3. Adicione **a estrutura do projeto** incluindo as pastas `.github`, `automacao` e `conteudos`. A raiz precisa ter `.github/workflows/gerar-videos-gratis.yml` e `automacao/marketing_bot.py`.
4. Abra **Actions** no repositório e permita que os workflows sejam executados, se o GitHub solicitar.
5. Escolha **Gerar videos - 100 por cento gratis → Run workflow → modo = dia → dia = 1** para um teste.
6. Ao concluir, abra o run e clique no artefato `videos-...` para baixar o MP4 e a legenda. Um log de sucesso não significa que o vídeo foi publicado.
7. A rotina programada roda perto de 09h (horário do RN), mas agendamentos do GitHub podem atrasar ou falhar; verifique a aba Actions.
8. Altere `START_DATE` na variável do workflow para a data de início do seu calendário. Depois de 30 dias, o projeto repete os mesmos roteiros até que você os renove; evite publicar conteúdo repetitivo sem revisão.

**Para todos os vídeos:** execute manualmente o workflow com `modo = todos`. O pacote da execução conterá os 30 arquivos se a rotina terminar antes do limite. Essa tarefa utiliza CPU e pode levar vários minutos.

**Narração Piper**: o workflow tenta instalar Piper TTS de fonte pública e utilizar voz pt_BR, mas se não estiver disponível recorre ao `espeak-ng` instalado automaticamente. A rotina básica funciona sem chave de API de IA. Se houver falhas de instalação por rede ou pacote, confira os logs e ajuste a dependência.

**Segurança e custos:** GitHub Actions com runners padrão é gratuito para repositórios públicos, sujeito a políticas e possíveis mudanças de limites; não habilite serviços pagos nem forneça forma de cobrança desnecessária. Não hospede a página comercial no GitHub Pages: sua regra restringe sites voltados principalmente a transações comerciais.

Fontes: https://docs.github.com/en/actions/concepts/billing-and-usage e https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
