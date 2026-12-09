'use strict';
const get = (id) => document.getElementById(id);
const flash = document.querySelector('.flash');
const key = 'garage26-demo-v1';
const currency = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' });
let timer = 0;
function say(message) {
  flash.textContent = message;
  clearTimeout(timer);
  timer = setTimeout(() => { flash.textContent = ''; }, 4500);
}
function initFilters() {
  const query = get('query'), kind = get('kind'), grade = get('grade');
  if (!query) return;
  const preset = new URLSearchParams(location.hash.slice(1)).get('xe');
  if ([...kind.options].some((o) => o.value === preset)) kind.value = preset;
  const cards = [...document.querySelectorAll('[data-kind]')];
  const norm = (x) => x.normalize('NFD').replace(/\p{Diacritic}/gu, '').toLowerCase().replaceAll('đ','d').trim();
  const apply = () => {
    let count = 0;
    for (const card of cards) {
      card.hidden = !norm(card.textContent).includes(norm(query.value))
        || Boolean(kind.value && card.dataset.kind !== kind.value)
        || Boolean(grade.value && card.dataset.grade !== grade.value);
      if (!card.hidden) count++;
    }
    get('results').textContent = count + ' sản phẩm';
    get('empty').hidden = count > 0;
  };
  query.addEventListener('input', apply);
  kind.addEventListener('change', apply);
  grade.addEventListener('change', apply);
  get('reset').addEventListener('click', () => {
    query.value = kind.value = grade.value = '';
    if (location.hash) history.replaceState(null, '', location.pathname);
    apply();
    query.focus();
  });
  apply();
}
initFilters();

async function initCart() {
  const url = new URL('products.json', document.currentScript?.src || new URL('assets/shop.js', location.href));
  const response = await fetch(url);
  if (!response.ok) throw new Error('Catalog unavailable');
  const products = await response.json();
  const options = new Map(products.flatMap(p => p.variants.map(v => [p.id + ':' + v.id, {p, v}])));
  function read() {
    try {
      const data = JSON.parse(localStorage.getItem(key) || '{}');
      return Object.fromEntries(Object.entries(data || {}).filter(([id, qty]) => options.has(id) && Number.isInteger(qty) && qty > 0 && qty <= 99));
    } catch { return {}; }
  }
  function write(cart) {
    try { localStorage.setItem(key, JSON.stringify(cart)); return true; }
    catch { say('Trình duyệt không cho lưu giỏ demo.'); return false; }
  }
  const sum = (cart) => Object.values(cart).reduce((a,b) => a + b, 0);
  function count(cart) {
    document.querySelectorAll('[data-count]').forEach(node => { node.textContent = sum(cart); });
  }
  const current = document.querySelector('[data-product]');
  if (current) {
    const size = get('size');
    const id = () => current.dataset.product + ':' + size.value;
    const price = () => {
      const option = options.get(id());
      if (option) get('variant-price').textContent = currency.format(option.v.price);
    };
    const add = get('add');
    add.disabled = false;
    size.addEventListener('change', price);
    price();
    add.addEventListener('click', () => {
      const cart = read(), item = options.get(id());
      if (!item) return;
      if (cart[id()] === 99) { say('Tối đa 99 chai cho dung tích này.'); return; }
      cart[id()] = (cart[id()] || 0) + 1;
      if (write(cart)) {
        count(cart);
        say('Đã thêm ' + item.p.name + ' (' + item.v.size + ') vào giỏ.');
      }
    });
  }

  const lines = get('lines');
  function render() {
    const cart = read();
    count(cart);
    if (!lines) return;
    get('cart-empty').hidden = sum(cart) > 0;
    get('cart-grid').hidden = sum(cart) === 0;
    get('confirmation').textContent = '';
    let total = 0;
    lines.replaceChildren();
    for (const [id, qty] of Object.entries(cart)) {
      const {p,v} = options.get(id);
      total += v.price * qty;
      const row = document.createElement('article');
      row.className = 'line';
      const pic = Object.assign(document.createElement('img'), {src:'assets/images/' + p.id + '.svg',alt:'',width:420,height:360,loading:'lazy'});
      const copy = document.createElement('div');
      const link = Object.assign(document.createElement('a'), {href:'sp-' + p.id + '.html',textContent:p.name});
      const cost = Object.assign(document.createElement('p'), {className:'muted',textContent:v.size + ' · ' + currency.format(v.price) + '/chai'});
      const remove = Object.assign(document.createElement('button'), {className:'remove',type:'button',textContent:'Xóa'});
      remove.setAttribute('aria-label','Xóa '+p.name+' '+v.size);
      remove.addEventListener('click', () => {
        const latest = read();
        delete latest[id];
        if (write(latest)) {
          render();
          const next = lines.querySelector('a') || document.querySelector('#main a');
          next?.focus();
          say('Đã xóa ' + p.name + ' khỏi giỏ.');
        }
      });
      copy.append(link,cost,remove);
      const input = Object.assign(document.createElement('input'), {className:'qty',type:'number',min:'1',max:'99',step:'1',value:String(qty)});
      input.setAttribute('aria-label','Số lượng '+p.name+' '+v.size);
      input.addEventListener('change', () => {
        const latest = read(), n = input.valueAsNumber;
        if (!Number.isInteger(n) || n < 1 || n > 99 || !Object.hasOwn(latest,id)) {
          input.value = String(latest[id] || qty);
          say('Nhập một số nguyên từ 1 đến 99.');
          return;
        }
        latest[id] = n;
        if (!write(latest)) { input.value = String(qty); return; }
        count(latest);
        updateTotal(latest);
        get('confirmation').textContent = '';
      });
      row.append(pic,copy,input);
      lines.append(row);
    }
    get('total').textContent = currency.format(total);
  }
  function updateTotal(cart) {
    get('total').textContent = currency.format(Object.entries(cart).reduce((t,[id,qty]) => t + options.get(id).v.price * qty, 0));
  }
  get('demo-checkout')?.addEventListener('click', () => {
    if (sum(read())) get('confirmation').textContent = 'Đã thử xác nhận. Đây là demo, không có đơn nào được gửi và không thu tiền.';
  });
  window.addEventListener('storage', (event) => { if (event.key === key || event.key === null) render(); });
  render();
}
initCart().catch(() => {
  if (get('lines') || get('add')) say('Chưa tải được dữ liệu giỏ demo. Mở mẫu qua HTTP và thử tải lại.');
});
