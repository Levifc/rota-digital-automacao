# 02. Instagram e YouTube sem pagar

## Ideia mais prática: agendar os conteúdos já produzidos

**Instagram + Facebook**
1. Tenha uma conta Instagram profissional conectada a uma Página do Facebook, com permissões para publicar.
2. Entre em https://business.facebook.com/ (Meta Business Suite é gratuito).
3. Abra **Planner / Planejador**, clique em criar conteúdo (Reel) e envie o vídeo do dia.
4. Copie a legenda correspondente em `conteudos/legendas_30_dias.txt`; mantenha a divulgação do link de afiliado e o aviso de publicidade.
5. Escolha **Programar** e selecione data/horário para os dias seguintes.
6. Depois de agendar, confira no calendário que os conteúdos aparecem em 'Programados'.

**YouTube Shorts**
1. Entre em https://studio.youtube.com/ e selecione **Criar → Enviar vídeos**.
2. Envie um arquivo `dia_XX.mp4` vertical. Se a sua conta permitir, é possível selecionar vários de uma vez (YouTube informa até 15 por upload).
3. Inclua título e descrição; na descrição, informe que contém indicação por link de afiliado. Complete as opções necessárias sobre conteúdo sintético, público infantil e outros campos aplicáveis.
4. Em **Visibilidade → Programar**, escolha data, hora e fuso. Depois, confirme se o vídeo aparece como agendado.

**Não é preciso assinar agendadores.** As próprias plataformas fazem o disparo na data programada; você realiza a configuração inicial de cada publicação.

## Produção de novos vídeos sem API paga

No computador (Python 3.11+):

- Instale FFmpeg e eSpeak NG no seu sistema; instale Pillow com `pip install -r automacao/requirements.txt`.
- `python automacao/marketing_bot.py --dia 8` cria roteiro em JSON, arquivo de legenda e vídeo do oitavo dia.
- `python automacao/marketing_bot.py --todos` renderiza os 30 dias. Leva tempo e usa processamento do PC.
- `python automacao/marketing_bot.py --diario` escolhe dia do ciclo pelo `START_DATE`.
- O gerador usa eSpeak NG ou Piper TTS local se instalado. A voz eSpeak é mais robótica, porém não exige internet nem compra.

**Importante:** geração automática ≠ publicação automática. O script gera os arquivos; quem publica é você pelo agendamento nativo ou por integração com API autorizada. Veja o GitHub Actions para gerar sem manter seu PC ligado.

Referências: https://pt-br.facebook.com/business/learn/lessons/introduction-meta-business-suite e https://support.google.com/youtube/answer/1270709
