// ui/board.js - v5.0.0 - 2026-12-24
// Live deal board (ported from v3): click or drag a deal to the next stage.
// v5: moves are FLIP animations (element.animate, 600 ms, lifted 6 px); the home board runs itself every 2.8 s
// (data-board-auto: deal 1, 2, 3 in turn). The first click, drag, focus or key on the board stops the auto-moves.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
const CHEV = '<svg class="deal__go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
  'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
const calm = () => document.documentElement.classList.contains('calm');
const LIFT_SHADOW = '0 32px 64px -28px rgba(11,13,46,.30)';

// Moves an element to a new place in the DOM and animates it from where it was (FLIP).
function flip(item, mutate) {
  const first = item.getBoundingClientRect();
  mutate();
  const last = item.getBoundingClientRect();
  const dx = first.left - last.left, dy = first.top - last.top;
  if (calm() || !item.animate || (!dx && !dy)) return;
  item.animate([
    { transform: `translate(${dx}px, ${dy}px)` },
    { transform: 'translate(0, -6px)', boxShadow: LIFT_SHADOW, offset: 0.5 },
    { transform: 'translate(0, 0)', boxShadow: 'none' },
  ], { duration: 600, easing: 'cubic-bezier(.16,1,.3,1)' });
}

export function initBoards() {
  const hoverMq = matchMedia('(hover: hover) and (pointer: fine)');
  $$('[data-board]').forEach((board) => {
    if (board.hasAttribute('data-board-ready')) return;
    board.setAttribute('data-board-ready', '');
    const status = $('[data-board-status]', board);
    const cols = $$('.board__col', board);

    // Each static card becomes a button with the same id and children.
    $$('.deal', board).forEach((div) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'deal';
      btn.id = div.id;
      while (div.firstChild) btn.appendChild(div.firstChild);
      btn.insertAdjacentHTML('beforeend', CHEV);
      div.parentNode.replaceChild(btn, div);
    });

    const colOf = (deal) => deal.closest('.board__col');
    const headOf = (col) => $('.board__head', col);
    const describe = (deal) => deal.setAttribute('aria-describedby', headOf(colOf(deal)).id);

    function relocate(deal, col, done) {
      const item = deal.parentNode;
      const list = $('.board__list', col);
      flip(item, () => { list.appendChild(item); describe(deal); });
      if (done) done();
    }
    function move(deal, col) {
      relocate(deal, col, () => deal.focus({ preventScroll: true }));
      if (status) status.textContent = $('.deal__name', deal).textContent + ': ' + headOf(col).textContent;
    }

    const deals = $$('.deal', board);
    deals.forEach((deal) => {
      describe(deal);
      deal.addEventListener('click', () => { stopAuto(); move(deal, cols[(cols.indexOf(colOf(deal)) + 1) % cols.length]); });
    });

    // Self-running board (home): one deal moves to the next column every 2.8 s, only while it is on screen.
    let timer = 0, onScreen = false, tick = 0;
    const stopAuto = () => { if (!timer) return; clearInterval(timer); timer = 0; board.removeAttribute('data-board-auto-on'); };
    if (board.hasAttribute('data-board-auto') && !calm()) {
      const step = () => {
        if (document.hidden || !onScreen) return;
        const deal = $('#deal-' + ((tick % 3) + 1), board);
        tick += 1;
        if (deal) relocate(deal, cols[(cols.indexOf(colOf(deal)) + 1) % cols.length]);
      };
      const start = () => { if (!timer) { timer = setInterval(step, 2800); board.setAttribute('data-board-auto-on', ''); } };
      new IntersectionObserver((entries) => {
        onScreen = entries.some((e) => e.isIntersecting);
      }, { threshold: 0.3 }).observe(board);
      start();
      ['pointerdown', 'focusin', 'keydown', 'dragstart'].forEach((t) => board.addEventListener(t, stopAuto, { once: true }));
    }

    if (hoverMq.matches) {
      let dragging = null;
      deals.forEach((deal) => {
        deal.setAttribute('draggable', 'true');
        deal.addEventListener('dragstart', (e) => {
          dragging = deal;
          deal.classList.add('is-dragging');
          if (e.dataTransfer) { e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', deal.id); }
        });
        deal.addEventListener('dragend', () => { deal.classList.remove('is-dragging'); dragging = null; });
      });
      cols.forEach((col) => {
        const list = $('.board__list', col);
        list.addEventListener('dragover', (e) => { if (!dragging) return; e.preventDefault(); list.classList.add('is-over'); });
        list.addEventListener('dragleave', (e) => { if (!e.relatedTarget || !list.contains(e.relatedTarget)) list.classList.remove('is-over'); });
        list.addEventListener('drop', (e) => { e.preventDefault(); list.classList.remove('is-over'); if (dragging) move(dragging, col); });
      });
    }
  });
}
