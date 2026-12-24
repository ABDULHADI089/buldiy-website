// ui/pricing.js - v5.0.0 - 2026-12-24 (calm replaces reduced motion)
// CRM pricing toggles: EUR/USD and monthly/yearly (ported from v3). Values come from data attributes only.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

export function initPricing() {
  const pricing = document.getElementById('pricing');
  if (!pricing) return;
  const reduce = () => document.documentElement.classList.contains('calm');
  let currency = 'eur';
  let billing = 'm';
  const currencyBtns = $$('[data-currency]', pricing);
  const billingBtns = $$('[data-billing]', pricing);
  const priceEls = $$('[data-price]', pricing);
  const statusEl = document.getElementById('pricing-status');

  const setPressed = (btns, attr, value) => {
    btns.forEach((btn) => btn.setAttribute('aria-pressed', btn.getAttribute(attr) === value ? 'true' : 'false'));
  };
  function render() {
    const sym = currency === 'eur' ? '€' : '$';
    const period = billing === 'm' ? '/month' : '/year';
    priceEls.forEach((el) => {
      const value = el.getAttribute('data-' + currency + '-' + billing);
      if (value !== null) el.textContent = value;
      if (!reduce()) { el.classList.remove('is-swap'); void el.offsetWidth; el.classList.add('is-swap'); }
    });
    $$('[data-symbol]', pricing).forEach((el) => { el.textContent = sym; });
    $$('[data-period]', pricing).forEach((el) => { el.textContent = period; });
    if (statusEl) {
      statusEl.textContent = $$('.plan', pricing).map((plan) =>
        $('.plan__name', plan).textContent + ' ' + sym + $('[data-price]', plan).textContent + period).join('. ') + '.';
    }
  }
  currencyBtns.forEach((btn) => btn.addEventListener('click', () => {
    currency = btn.getAttribute('data-currency');
    setPressed(currencyBtns, 'data-currency', currency);
    render();
  }));
  billingBtns.forEach((btn) => btn.addEventListener('click', () => {
    billing = btn.getAttribute('data-billing');
    setPressed(billingBtns, 'data-billing', billing);
    render();
  }));
}
