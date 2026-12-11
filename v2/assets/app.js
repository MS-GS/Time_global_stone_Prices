// Time Global Stone — homepage behaviour: menu, quote lines, quantity calculator, WhatsApp hand-off.
(() => {
  const D = window.TGS;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
  const fmt = (n, digits = 1) => new Intl.NumberFormat(D.locale, { maximumFractionDigits: digits }).format(n);

  // Mobile menu
  const menuBtn = $('#menuBtn');
  const nav = $('#nav');
  menuBtn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });
  $$('#nav a').forEach((a) => a.addEventListener('click', () => { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }));

  // Contact page form → ready-to-send WhatsApp message
  const contact = $('#contactForm');
  if (contact) contact.addEventListener('submit', (e) => {
    e.preventDefault();
    if (contact.website.value || !contact.reportValidity()) return;
    const v = (n) => contact[n].value.trim();
    const line = (label, n) => (v(n) ? `${label}: ${v(n)}` : null);
    const text = [D.t.msgHello, '', v('message'), '', line(D.t.fName, 'name'), line(D.t.fCompany, 'company'),
      line(D.t.fPhone, 'phone'), line(D.t.fEmail, 'email'), line(D.t.fCountry, 'country')].filter((r) => r !== null).join('\n');
    window.open(`https://wa.me/${D.whatsapp}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
  });

  // Everything below is the homepage quote area; product pages stop here.
  if (!$('#quoteForm')) return;

  // Quote lines (one or more products in one request)
  const lines = $('#lines');
  const tpl = $('#lineTpl');
  const fillSizes = (line) => {
    const product = D.products.find((p) => p.id === $('[name="product"]', line).value);
    const sizeSel = $('[name="size"]', line);
    const current = sizeSel.value;
    sizeSel.innerHTML = (product ? product.sizes : D.sizes).map((s) => `<option value="${s}">${s} cm</option>`).join('');
    if ([...sizeSel.options].some((o) => o.value === current)) sizeSel.value = current;
  };
  const renumber = () => $$('.line', lines).forEach((line, i) => {
    $$('[data-for]', line).forEach((label) => {
      const field = $(`[name="${label.dataset.for}"]`, line);
      field.id = `${label.dataset.for}-${i}`;
      label.htmlFor = field.id;
    });
    $('.line-remove', line).hidden = $$('.line', lines).length === 1;
  });
  const addLine = (values = {}) => {
    const line = tpl.content.firstElementChild.cloneNode(true);
    $('[name="product"]', line).addEventListener('change', () => fillSizes(line));
    $('.line-remove', line).addEventListener('click', () => { line.remove(); renumber(); });
    lines.append(line);
    if (values.product) $('[name="product"]', line).value = values.product;
    fillSizes(line);
    if (values.tonnes) $('[name="tonnes"]', line).value = values.tonnes;
    renumber();
    return line;
  };
  // A product page's quote button opens the homepage with ?product=<id>
  const wanted = new URLSearchParams(location.search).get('product');
  addLine(D.products.some((p) => p.id === wanted) ? { product: wanted } : {});
  $('#addLine').addEventListener('click', () => $('[name="product"]', addLine()).focus());

  // Quantity calculator: area (m²) × depth (m) × bulk density (t/m³)
  const calc = $('#calcForm');
  const result = $('#calcResult');
  let lastTonnes = 0;
  const runCalc = () => {
    const area = parseFloat(calc.area.value);
    const depth = parseFloat(calc.depth.value);
    const product = D.products.find((p) => p.id === calc.stone.value);
    if (!(area > 0) || !(depth > 0) || !product) { result.hidden = true; lastTonnes = 0; return; }
    const tonnes = area * (depth / 100) * product.density;
    lastTonnes = Math.ceil(tonnes * 10) / 10;
    $('strong', result).textContent = D.t.calcTonnes.replace('{t}', fmt(tonnes, 1));
    $('span', result).textContent = D.t.calcKg.replace('{kg}', fmt(Math.round(tonnes * 1000), 0));
    result.hidden = false;
  };
  calc.addEventListener('input', runCalc);
  calc.addEventListener('submit', (e) => {
    e.preventDefault();
    runCalc();
    if (!lastTonnes) return;
    const free = $$('.line', lines).find((l) => !$('[name="tonnes"]', l).value) || addLine();
    $('[name="product"]', free).value = calc.stone.value;
    fillSizes(free);
    $('[name="tonnes"]', free).value = lastTonnes;
    $('#quote').scrollIntoView();
    $('[name="name"]', $('#quoteForm')).focus({ preventScroll: true });
  });

  // Quote form → ready-to-send WhatsApp message
  const form = $('#quoteForm');
  const error = $('#formError');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    error.hidden = true;
    if (form.website.value) return; // spam trap
    const items = $$('.line', lines).map((l) => ({
      product: D.products.find((p) => p.id === $('[name="product"]', l).value)?.name || '',
      size: $('[name="size"]', l).value,
      packing: $('[name="packing"]', l).selectedOptions[0]?.textContent || '',
      tonnes: $('[name="tonnes"]', l).value,
    })).filter((i) => i.product);
    if (!form.reportValidity()) return;
    if (!items.length || items.some((i) => !i.tonnes)) { error.textContent = D.t.needQty; error.hidden = false; return; }
    const v = (n) => form[n].value.trim();
    const opt = (label, n) => (v(n) ? `${label}: ${v(n)}` : null);
    const rows = [
      D.t.msgHello,
      '',
      ...items.map((i, n) => `${n + 1}) ${i.product} · ${i.size} cm · ${i.packing} · ${i.tonnes} t`),
      '',
      opt(D.t.fName, 'name'),
      opt(D.t.fCompany, 'company'),
      opt(D.t.fPhone, 'phone'),
      opt(D.t.fEmail, 'email'),
      opt(D.t.fCountry, 'country'),
      opt(D.t.fDelivery, 'delivery'),
      opt(D.t.fNotes, 'notes'),
    ].filter((r) => r !== null);
    const text = rows.join('\n');
    window.open(`https://wa.me/${D.whatsapp}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
  });
})();
