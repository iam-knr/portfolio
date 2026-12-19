/* The KNR terminal, carried over from the current site, plus a `tools` command */
window.KNRTERM = function (box, input, onPlay) {
  function line(t, cls) { var p = document.createElement('p'); if (cls) p.className = cls; p.textContent = t; box.appendChild(p); box.scrollTop = box.scrollHeight; }
  function link(t, h) { var p = document.createElement('p'), a = document.createElement('a'); a.href = h; a.textContent = t; a.target = '_blank'; a.rel = 'noopener'; p.appendChild(a); box.appendChild(p); }
  var C = {
    help: function () { line('Try: whoami, tools, work, stack, book, hire, play, clear'); },
    whoami: function () { line('Kailas Nath R. Most people say KNR.'); line('Agentic AI Consultant. Digital Marketing Consultant. Advertising Trainer.'); line('I run ads for brands, build AI agents for marketing teams, and teach both.'); },
    tools: function () { line('adcheck      Firefox + Edge extension · Meta ad rejection checker'); line('backstep     WordPress plugin · rolls back bad updates'); line('bigseo       WordPress plugin · programmatic SEO, 100+ installs'); line('shika        Desktop app · offline voice typing'); },
    work: function () { line('Ads Mentor         Co-founder'); line('Dealfox AI CRM     Deal Ka Jaadugar'); line('Big Stone Agency   Digital Marketing & Agentic AI Consultant'); line('4000+ marketers trained so far.'); },
    stack: function () { line('code     TypeScript, PHP, Python'); line('ads      Meta, Google, LinkedIn, DV360'); line('agents   Claude, MCP, n8n'); link('github.com/iam-knr', 'https://github.com/iam-knr/'); },
    book: function () { line('The Ad Account Nobody Shows You. 160+ screenshots, 75 SOPs.'); link('Open the book page', 'https://books.iamknr.in/'); },
    hire: function () { line('1. Agentic AI Consultant  2. Digital Marketing Consultant  3. Advertising Trainer'); link('Book a free call', 'https://topmate.io/iamknr'); },
    play: function () { line('Starting lead_catcher.exe ...'); if (onPlay) onPlay(); },
    clear: function () { box.textContent = ''; },
    'sudo hire kailas': function () { line('Permission granted. Good choice.'); link('Finish the job here', 'https://topmate.io/iamknr'); },
    ls: function () { line('ads/  agents/  classes/  plugins/  book.pdf  coffee.log'); },
    'cat coffee.log': function () { line('Too many entries to print.'); },
    jaadu: function () { line('Abracadabra. Your leads have been followed up.'); }
  };
  function run(raw) { var c = raw.trim().toLowerCase(); if (!c) return; line('knr ~ $ ' + c, 'cmd'); (C[c] || function () { line('Not found. Type help.'); })(); }
  if (input) input.form.addEventListener('submit', function (e) { e.preventDefault(); run(input.value); input.value = ''; });
  return run;
};
/* lead_catcher: catch [lead], dodge {bot} */
window.LEADGAME = function (cv) {
  var x = KNR.fit(cv), W = cv.clientWidth, H = cv.clientHeight, g = { px: W / 2, items: [], score: 0 };
  cv.addEventListener('pointermove', function (e) { var r = cv.getBoundingClientRect(); g.px = e.clientX - r.left; });
  return function (t) {
    if (Math.random() < 0.05) g.items.push({ x: 20 + Math.random() * (W - 40), y: -10, bot: Math.random() < 0.28 });
    if (window.__freeze) { g.px = W / 2 + Math.sin(t * 1.3) * W * 0.3; }
    x.clearRect(0, 0, W, H); x.font = '700 13px Mono'; x.textAlign = 'center';
    g.items.forEach(function (it) { it.y += 2.2; x.fillStyle = it.bot ? '#ff3b2e' : '#ebe7df'; x.fillText(it.bot ? '{bot}' : '[lead]', it.x, it.y);
      if (it.y > H - 40 && it.y < H - 20 && Math.abs(it.x - g.px) < 40) { it.hit = true; g.score += it.bot ? -2 : 1; } });
    g.items = g.items.filter(function (it) { return !it.hit && it.y < H; });
    x.fillStyle = '#ebe7df'; x.fillRect(g.px - 36, H - 30, 72, 14);
    x.textAlign = 'left'; x.font = '600 11px Mono'; x.fillStyle = 'rgba(235,231,223,.6)'; x.fillText('LEADS ' + Math.max(0, g.score) + '   · catch [lead], dodge {bot}', 12, 18);
  };
};
