(() => {
  'use strict';
  const cfg = window.ROTA_CONFIG || {};
  const url = cfg.affiliateUrl || 'https://pay.kiwify.com.br/YBdgM7i?afid=r3U8lYiE';
  const incoming = new URLSearchParams(location.search).get('origem') || 'site';
  const source = (cfg.checkoutSourcePrefix || 'rd') + '_' + incoming.toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 24);
  let destination = url;
  try {
    const parsed = new URL(url);
    if (parsed.hostname !== 'pay.kiwify.com.br' || parsed.searchParams.get('afid') !== 'r3U8lYiE') {
      throw new Error('URL de afiliado inesperada');
    }
    parsed.searchParams.set('src', source);
    destination = parsed.href;
  } catch (e) { console.warn('Mantendo link de afiliado original:', e.message); }
  document.querySelectorAll('a.affiliate-link').forEach(a => {
    a.href = destination;
    a.addEventListener('click', () => {
      // Analytics opcional: envia apenas tipo de evento, sem coletar dados de visitantes.
      if (!cfg.trackingEndpoint || !/^https:\/\//.test(cfg.trackingEndpoint)) return;
      try { navigator.sendBeacon(cfg.trackingEndpoint, new Blob([JSON.stringify({evento: 'clique_checkout', origem: source, momento: new Date().toISOString()})], { type: 'text/plain' })); } catch (_) {}
    });
  });
  let choice = '';
  const start = document.getElementById('quiz-start');
  const step2 = document.getElementById('quiz-step2');
  const result = document.getElementById('quiz-result');
  document.querySelectorAll('[data-choice]').forEach(btn => btn.addEventListener('click', () => {
    choice = btn.dataset.choice;
    start.hidden = true;
    step2.hidden = false;
  }));
  const recommendations = {
    digital: ['Produtos digitais', 'Comece estudando como identificar um público, avaliar ofertas digitais e comunicar benefícios sem fazer promessas de renda.'],
    fisico: ['Produtos físicos', 'Comece pelo básico: escolha de nicho, fornecedores, margem de contribuição, logística e atendimento ao cliente.'],
    servico: ['Serviços online', 'Comece mapeando uma habilidade que você possa oferecer, criando exemplos de trabalho e entendendo como prospectar clientes com respeito.']
  };
  document.querySelectorAll('[data-level]').forEach(btn => btn.addEventListener('click', () => {
    const data = recommendations[choice] || recommendations.digital;
    const context = btn.dataset.level === 'inicio' ? ' Como você está começando, priorize fundamentos e exemplos simples.' : ' Como você já conhece um pouco, compare processos e coloque o aprendizado em prática.';
    document.getElementById('result-title').textContent = data[0] + ' pode ser seu primeiro tema.';
    document.getElementById('result-description').textContent = data[1] + context;
    step2.hidden = true;
    result.hidden = false;
  }));
  const back = document.getElementById('quiz-back');
  const restart = document.getElementById('quiz-restart');
  back.addEventListener('click', () => { step2.hidden = true; start.hidden = false; });
  restart.addEventListener('click', () => { result.hidden = true; start.hidden = false; });
})();
