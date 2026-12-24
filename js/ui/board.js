// ui/board.js - v4.5.0 - 2026-12-18
// Live deal board (ported from v3): click or drag a deal to the next stage; the demo moves one deal once.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
const CHEV = '<svg class="deal__go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
  'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';

export function initBoards() {
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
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
      const doMove = () => { list.appendChild(item); describe(deal); if (done) done(); };
      if (document.startViewTransition && !reduce()) {
        deal.style.viewTransitionName = 'b4-' + deal.id;
        const vt = document.startViewTransition(doMove);
        vt.finished.then(() => { deal.style.viewTransitionName = ''; });
      } else {
        doMove();
      }
    }
    function move(deal, col) {
      relocate(deal, col, () => deal.focus({ preventScroll: true }));
      if (status) status.textContent = $('.deal__name', deal).textContent + ': ' + headOf(col).textContent;
    }

    const deals = $$('.deal', board);
    deals.forEach((deal) => {
      describe(deal);
      deal.addEventListener('click', () => move(deal, cols[(cols.indexOf(colOf(deal)) + 1) % cols.length]));
    });

    if (board.hasAttribute('data-board-demo') && !reduce()) {
      let demoOn = true;
      const cancel = () => { demoOn = false; };
      ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach((t) => document.addEventListener(t, cancel, { passive: true, once: true }));
      board.addEventListener('focusin', cancel, { once: true });
      setTimeout(() => {
        const deal = $('#deal-1', board);
        if (!demoOn || colOf(deal) !== cols[0]) return;
        demoOn = false;
        relocate(deal, cols[1]);
      }, 2600);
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
