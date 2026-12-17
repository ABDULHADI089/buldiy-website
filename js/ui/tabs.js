// ui/tabs.js - v4.1.0 - 2026-12-17
// CRM module tabs (ported from v3): arrows, Home and End; the workflow nodes light one by one.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

export function initTabs() {
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  // On the full tier at 1024 and up the CRM theatre (motion/inner.js) replaces the tabs.
  const theatre = window.b4 && window.b4.tier === 'full' && matchMedia('(min-width: 1024px)').matches;
  if (theatre) return;
  $$('[data-tabs]').forEach((mod) => {
    const list = $('.modules__tabs', mod);
    const tabs = $$('.modules__tab', mod);
    if (!list || !tabs.length) return;
    const sec = mod.closest('section');
    const heading = sec ? $('h2', sec) : null;
    const bar = document.createElement('span');
    bar.className = 'modules__bar';
    bar.setAttribute('aria-hidden', 'true');
    list.appendChild(bar);
    list.setAttribute('role', 'tablist');
    if (heading && heading.id) list.setAttribute('aria-labelledby', heading.id);

    const panels = tabs.map((tab) => {
      const key = tab.getAttribute('data-key');
      const panel = document.getElementById('panel-' + key);
      if (!panel) return null;
      tab.id = 'tab-' + key;
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', 'panel-' + key);
      tab.setAttribute('aria-selected', 'false');
      tab.tabIndex = -1;
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', tab.id);
      panel.tabIndex = 0;
      return panel;
    }).filter(Boolean);
    if (panels.length !== tabs.length) return;   // markup mismatch: leave the panels as they are
    let current = 0;

    function moveBar(i, instant) {
      if (instant) bar.style.transition = 'none';
      bar.style.transform = 'translateX(' + tabs[i].offsetLeft + 'px) scaleX(' + tabs[i].offsetWidth + ')';
      if (instant) { void bar.offsetWidth; bar.style.transition = ''; }
    }
    function lightWorkflow(panel, instant) {
      $$('.flow__node', panel).forEach((node, j) => {
        node.classList.remove('is-lit');
        if (reduce() || instant) node.classList.add('is-lit');
        else setTimeout(() => node.classList.add('is-lit'), 90 * j);
      });
    }
    function select(i, focus, first) {
      current = i;
      tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === i ? 'true' : 'false'); t.tabIndex = j === i ? 0 : -1; });
      panels.forEach((p, j) => { p.hidden = j !== i; });
      moveBar(i, first);
      const panel = panels[i];
      if (!reduce() && !first) { panel.classList.remove('is-entering'); void panel.offsetWidth; panel.classList.add('is-entering'); }
      if ($('.flow__node', panel)) lightWorkflow(panel, first);
      if (focus) { tabs[i].focus(); tabs[i].scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
    }

    tabs.forEach((tab, i) => tab.addEventListener('click', () => select(i, false)));
    list.addEventListener('keydown', (e) => {
      const i = tabs.indexOf(document.activeElement);
      const n = tabs.length;
      let j = -1;
      if (i < 0) return;
      if (e.key === 'ArrowRight') j = (i + 1) % n;
      else if (e.key === 'ArrowLeft') j = (i - 1 + n) % n;
      else if (e.key === 'Home') j = 0;
      else if (e.key === 'End') j = n - 1;
      if (j >= 0) { e.preventDefault(); select(j, true); }
    });
    window.addEventListener('resize', () => moveBar(current), { passive: true });
    if (document.fonts) document.fonts.ready.then(() => moveBar(current, true));
    select(0, false, true);
  });
}
