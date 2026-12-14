/* ==========================================================================
   TAPAK Cibaduyut — app
   Katalog, filter, modal, promo, jam toko, dan seluruh interaksi.
   ========================================================================== */

(() => {
  'use strict';

  const $ = (selector, context = document) => context.querySelector(selector);
  const $$ = (selector, context = document) => [...context.querySelectorAll(selector)];
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  const rupiah = new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    minimumFractionDigits: 0,
    maximumFractionDigits: 0
  });

  const formatIDR = (value) => rupiah.format(value).replace(/\u00a0/g, ' ');
  const pad = (value) => String(value).padStart(2, '0');
  const earlyBirdEnd = new Date(STORE.promoEndsAt).getTime();
  const isEarlyBirdActive = () => Date.now() < earlyBirdEnd;

  const state = {
    filter: 'all',
    search: '',
    sort: 'featured',
    product: null,
    size: null
  };

  /* ------------------------------------------------------------------------
     Harga & promo
     ------------------------------------------------------------------------ */
  function pricingFor(product) {
    const promo = product.promo;
    let percent = 0;
    let label = '';
    let kind = '';

    if (promo && promo.type === 'earlybird' && isEarlyBirdActive()) {
      percent = promo.percent;
      label = promo.label;
      kind = 'earlybird';
    }
    if (promo && promo.type === 'clearance') {
      percent = promo.percent;
      label = promo.label;
      kind = 'clearance';
    }

    const final = percent ? Math.round(product.price * (100 - percent) / 100) : product.price;
    return {
      percent,
      label,
      kind,
      final,
      save: product.price - final,
      active: percent > 0
    };
  }

  const promoEndShort = new Intl.DateTimeFormat('id-ID', {
    day: 'numeric',
    month: 'short',
    timeZone: 'Asia/Jakarta'
  }).format(new Date(earlyBirdEnd));

  function promoNote(product) {
    const price = pricingFor(product);
    if (price.kind === 'earlybird') return `Early Bird · s/d ${promoEndShort}`;
    if (price.kind === 'clearance') return `Sisa stok · uk. ${product.promo.sizes.join(' & ')}`;
    if (product.promo && product.promo.type === 'earlybird' && !isEarlyBirdActive()) return 'Early Bird telah berakhir';
    return product.material;
  }

  function sizeRange(product) {
    return `${Math.min(...product.sizes)}–${Math.max(...product.sizes)}`;
  }

  /* ------------------------------------------------------------------------
     Filter + katalog
     ------------------------------------------------------------------------ */
  const grid = $('#product-grid');
  const chipsBox = $('#filter-chips');
  const emptyBox = $('#catalog-empty');
  const resultCount = $('#result-count');
  const searchInput = $('#product-search');
  const sortSelect = $('#product-sort');

  function categoryCount(id) {
    if (id === 'all') return PRODUCTS.length;
    if (id === 'promo') return PRODUCTS.filter((p) => pricingFor(p).active).length;
    return PRODUCTS.filter((p) => p.categories.includes(id)).length;
  }

  function renderFilters() {
    chipsBox.innerHTML = CATEGORIES.map((category) => {
      const active = state.filter === category.id;
      return `<button class="filter-chip${active ? ' is-active' : ''}" type="button"
        data-filter="${category.id}" aria-pressed="${active}">${category.label}
        <span>${categoryCount(category.id)}</span></button>`;
    }).join('');
  }

  function matchesFilter(product) {
    if (state.filter === 'all') return true;
    if (state.filter === 'promo') return pricingFor(product).active;
    return product.categories.includes(state.filter);
  }

  function matchesSearch(product) {
    const query = state.search.trim().toLowerCase();
    if (!query) return true;
    const haystack = [
      product.name,
      product.type,
      product.color,
      product.material,
      product.desc,
      product.keywords
    ].join(' ').toLowerCase();
    return haystack.includes(query);
  }

  function sortedProducts(list) {
    const copy = [...list];
    if (state.sort === 'price-asc') return copy.sort((a, b) => pricingFor(a).final - pricingFor(b).final);
    if (state.sort === 'price-desc') return copy.sort((a, b) => pricingFor(b).final - pricingFor(a).final);
    if (state.sort === 'name') return copy.sort((a, b) => a.name.localeCompare(b.name, 'id'));
    return copy;
  }

  function cardTemplate(product, index) {
    const price = pricingFor(product);
    const badge = product.badge
      ? `<span class="card-badge">${product.badge}</span>`
      : '';
    const promoBadge = price.active
      ? `<span class="card-promo">−${price.percent}%</span>`
      : '';
    const priceBlock = price.active
      ? `<div class="card-price">
           <span class="now">${formatIDR(price.final)}</span>
           <s>${formatIDR(product.price)}</s>
           <span class="save">Hemat ${price.percent}%</span>
         </div>
         <p class="card-promo-note">${promoNote(product)}</p>`
      : `<div class="card-price">
           <span class="now">${formatIDR(product.price)}</span>
         </div>
         <p class="card-promo-note neutral">${promoNote(product)}</p>`;

    return `<article class="product-card" style="--i:${index}">
      <button class="card-media" type="button" data-open="${product.id}" aria-label="Lihat detail ${product.name}">
        <img src="${product.img}" alt="${product.alt}" width="900" height="1100" loading="lazy">
        ${badge}
        ${promoBadge}
        <span class="card-hover">Lihat detail <span>↗</span></span>
      </button>
      <div class="card-body">
        <div class="card-title-row">
          <h3>${product.name}</h3>
          <span class="card-code">${product.code}</span>
        </div>
        <p class="card-type">${product.type} · ${product.color}</p>
        ${priceBlock}
        <div class="card-foot">
          <span class="card-sizes">UK ${sizeRange(product)}</span>
          <button class="card-detail" type="button" data-open="${product.id}">Detail <span>↗</span></button>
        </div>
      </div>
    </article>`;
  }

  function renderProducts() {
    const filtered = sortedProducts(
      PRODUCTS.filter((product) => matchesFilter(product) && matchesSearch(product))
    );

    grid.innerHTML = filtered.map(cardTemplate).join('');
    resultCount.textContent = filtered.length;
    emptyBox.hidden = filtered.length > 0;
    grid.hidden = filtered.length === 0;
  }

  function applyFilter(id, scrollAfter = false) {
    state.filter = id;
    renderFilters();
    renderProducts();
    if (scrollAfter) {
      const target = $('#koleksi');
      target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
    }
  }

  chipsBox.addEventListener('click', (event) => {
    const button = event.target.closest('[data-filter]');
    if (!button) return;
    applyFilter(button.dataset.filter);
  });

  let searchTimer;
  searchInput.addEventListener('input', (event) => {
    state.search = event.target.value;
    window.clearTimeout(searchTimer);
    searchTimer = window.setTimeout(renderProducts, 80);
  });

  sortSelect.addEventListener('change', (event) => {
    state.sort = event.target.value;
    renderProducts();
  });

  $('#reset-filters').addEventListener('click', () => {
    state.filter = 'all';
    state.search = '';
    state.sort = 'featured';
    searchInput.value = '';
    sortSelect.value = 'featured';
    renderFilters();
    renderProducts();
  });

  $('#promo-jump').addEventListener('click', (event) => {
    event.preventDefault();
    applyFilter('promo', true);
  });

  grid.addEventListener('click', (event) => {
    const trigger = event.target.closest('[data-open]');
    if (trigger) openModal(trigger.dataset.open, trigger);
  });

  /* ------------------------------------------------------------------------
     Modal produk
     ------------------------------------------------------------------------ */
  const modal = $('#product-modal');
  const modalPanel = $('.modal-panel', modal);
  const modalClose = $('.modal-close', modal);
  const modalImg = $('#modal-img');
  const modalCode = $('#modal-code');
  const modalType = $('#modal-type');
  const modalTitle = $('#modal-title');
  const modalPrice = $('#modal-price');
  const modalDesc = $('#modal-desc');
  const modalBadge = $('#modal-badge');
  const modalSpecs = $('#modal-specs');
  const modalNote = $('#modal-note');
  const sizeOptions = $('#size-options');
  const sizeError = $('#size-error');
  const modalWa = $('#modal-wa');
  const modalShopee = $('#modal-shopee');
  let lastTrigger = null;

  function waLink(message) {
    return `https://wa.me/${STORE.whatsapp}?text=${encodeURIComponent(message)}`;
  }

  function updateModalLinks() {
    const product = state.product;
    if (!product) return;
    const price = pricingFor(product);
    const sizeText = state.size ? `Ukuran ${state.size}` : 'Ukuran belum dipilih';
    const lines = [
      'Halo TAPAK Cibaduyut, saya mau tanya/beli:',
      '',
      `• ${product.name} (${product.code})`,
      `• Warna: ${product.color}`,
      `• ${sizeText}`,
      `• Harga: ${formatIDR(price.final)}${price.active ? ` (${price.label} −${price.percent}%)` : ''}`,
      '',
      'Apakah stoknya tersedia? Terima kasih.'
    ];
    modalWa.href = waLink(lines.join('\n'));
  }

  function openModal(id, trigger) {
    const product = PRODUCTS.find((item) => item.id === id);
    if (!product) return;

    state.product = product;
    state.size = null;
    lastTrigger = trigger || null;

    const price = pricingFor(product);
    modalImg.src = product.img;
    modalImg.alt = product.alt;
    modalCode.textContent = product.code;
    modalType.textContent = `${product.type} · ${product.color}`;
    modalTitle.textContent = product.name;
    modalDesc.textContent = product.desc;

    modalPrice.innerHTML = price.active
      ? `<strong>${formatIDR(price.final)}</strong>
         <s>${formatIDR(product.price)}</s>
         <span class="modal-save">Hemat ${price.percent}% · ${price.label}</span>`
      : `<strong>${formatIDR(product.price)}</strong>`;

    const tags = [];
    if (product.badge) tags.push(product.badge);
    tags.push(product.height);
    tags.push(product.color);
    tags.push('Dibuat di Cibaduyut');
    modalBadge.innerHTML = tags.map((tag) => `<span>${tag}</span>`).join('');

    sizeOptions.innerHTML = product.sizes.map((size) => {
      const soldOut = product.soldOutSizes.includes(size);
      return `<button class="size-btn" type="button" data-size="${size}"
        aria-pressed="false" ${soldOut ? 'disabled aria-label="Ukuran ' + size + ' habis"' : ''}>${size}</button>`;
    }).join('');
    sizeError.hidden = true;

    const specs = [
      ['Bahan', product.material],
      ['Sol', product.sole],
      ['Tinggi', product.height],
      ['Lining', product.lining],
      ['Ukuran', `${sizeRange(product)} · stok terbatas`],
      ['Perawatan', product.care]
    ];
    modalSpecs.innerHTML = specs.map(([term, value]) => `
      <div><dt>${term}</dt><dd>${value}</dd></div>
    `).join('');

    if (price.kind === 'clearance') {
      modalNote.textContent = `Harga khusus sisa stok, hanya ukuran ${product.promo.sizes.join(' & ')}. Stok dikonfirmasi saat chat.`;
    } else if (price.kind === 'earlybird') {
      modalNote.textContent = `Harga Early Bird −${price.percent}% berlaku sampai ${promoEndLong} pukul ${promoEndTime} WIB. Stok dikonfirmasi saat chat.`;
    } else {
      modalNote.textContent = 'Harga dan stok dikonfirmasi saat chat. Pembelian diproses di Shopee atau WhatsApp, bukan di situs ini.';
    }

    modalShopee.href = STORE.shopeeUrl;
    updateModalLinks();

    modal.hidden = false;
    document.body.classList.add('modal-open');
    requestAnimationFrame(() => modalClose.focus({ preventScroll: true }));
  }

  function closeModal() {
    if (modal.hidden) return;
    modal.hidden = true;
    document.body.classList.remove('modal-open');
    state.product = null;
    state.size = null;
    if (lastTrigger) lastTrigger.focus({ preventScroll: true });
  }

  sizeOptions.addEventListener('click', (event) => {
    const button = event.target.closest('[data-size]');
    if (!button || button.disabled) return;
    state.size = Number(button.dataset.size);
    $$('.size-btn', sizeOptions).forEach((item) => {
      const active = item === button;
      item.classList.toggle('is-active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    sizeError.hidden = true;
    updateModalLinks();
  });

  modal.addEventListener('click', (event) => {
    if (event.target.closest('[data-close-modal]')) closeModal();
  });

  document.addEventListener('keydown', (event) => {
    if (modal.hidden) return;
    if (event.key === 'Escape') {
      closeModal();
      return;
    }
    if (event.key !== 'Tab') return;

    const focusable = $$(
      'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), [tabindex]:not([tabindex="-1"])',
      modalPanel
    ).filter((element) => element.offsetParent !== null);
    if (!focusable.length) return;

    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  /* ------------------------------------------------------------------------
     Promo early bird + countdown
     ------------------------------------------------------------------------ */
  const promoCard = $('#promo-featured');
  const countdown = $('#countdown');
  const countdownNote = $('#countdown-note');
  const promoJump = $('#promo-jump');
  const heroPromoTag = $('.hanging-tag');
  const heroProduct = PRODUCTS.find((product) => product.id === 'priangan-low');
  let promoWasActive = isEarlyBirdActive();

  function syncHeroTag() {
    if (!heroPromoTag || !heroProduct) return;
    const price = pricingFor(heroProduct);
    if (!price.active) {
      heroPromoTag.hidden = true;
      return;
    }
    const label = $('[data-hero-label]', heroPromoTag);
    const finalPrice = $('[data-hero-final]', heroPromoTag);
    const normalPrice = $('[data-hero-was]', heroPromoTag);
    if (label) label.textContent = `${price.label.toUpperCase()} −${price.percent}%`;
    if (finalPrice) finalPrice.textContent = formatIDR(price.final);
    if (normalPrice) normalPrice.textContent = formatIDR(heroProduct.price);
  }

  syncHeroTag();

  const promoEndLong = new Intl.DateTimeFormat('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'Asia/Jakarta'
  }).format(new Date(earlyBirdEnd));
  const promoEndTime = new Intl.DateTimeFormat('id-ID', {
    hour: '2-digit',
    minute: '2-digit',
    hour12: false,
    timeZone: 'Asia/Jakarta'
  }).format(new Date(earlyBirdEnd)).replace(':', '.');

  if (countdownNote && promoWasActive) {
    countdownNote.textContent = `${promoEndLong} · ${promoEndTime} WIB`;
  }

  function setCountdown(days, hours, minutes, seconds) {
    const map = { days, hours, minutes, seconds };
    Object.entries(map).forEach(([key, value]) => {
      const element = $(`[data-cd="${key}"]`, countdown);
      if (element) element.textContent = pad(value);
    });
  }

  function markPromoEnded() {
    promoCard.classList.add('is-ended');
    setCountdown(0, 0, 0, 0);
    countdownNote.textContent = 'Promo early bird telah berakhir.';
    promoJump.innerHTML = 'Lihat promo yang masih aktif <span class="arrow">↓</span>';
    if (heroPromoTag) heroPromoTag.hidden = true;
  }

  function updateCountdown() {
    const diff = earlyBirdEnd - Date.now();
    const active = diff > 0;

    if (!active) {
      if (promoWasActive) {
        promoWasActive = false;
        markPromoEnded();
        renderFilters();
        renderProducts();
      }
      return;
    }

    const days = Math.floor(diff / 86400000);
    const hours = Math.floor((diff % 86400000) / 3600000);
    const minutes = Math.floor((diff % 3600000) / 60000);
    const seconds = Math.floor((diff % 60000) / 1000);
    setCountdown(days, hours, minutes, seconds);
  }

  if (isEarlyBirdActive()) {
    updateCountdown();
    window.setInterval(updateCountdown, 1000);
  } else {
    markPromoEnded();
  }

  /* ------------------------------------------------------------------------
     Copy kode promo
     ------------------------------------------------------------------------ */
  const toast = $('#toast');
  let toastTimer;

  function showToast(message) {
    toast.textContent = message;
    toast.hidden = false;
    requestAnimationFrame(() => toast.classList.add('is-visible'));
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toast.classList.remove('is-visible');
      window.setTimeout(() => { toast.hidden = true; }, 300);
    }, 2200);
  }

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
    } catch (error) {
      const textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand('copy');
      textarea.remove();
    }
    showToast(`Kode ${text} disalin.`);
  }

  $$('[data-copy]').forEach((button) => {
    button.addEventListener('click', () => copyText(button.dataset.copy));
  });

  /* ------------------------------------------------------------------------
     Data toko + link
     ------------------------------------------------------------------------ */
  function initStore() {
    $$('[data-store-address]').forEach((element) => {
      element.textContent = STORE.address;
    });

    $$('[data-wa]').forEach((element) => {
      const message = element.dataset.waMessage
        || 'Halo TAPAK Cibaduyut, saya ingin bertanya tentang sepatu.';
      element.href = waLink(message);
      element.target = '_blank';
      element.rel = 'noopener';
    });

    $$('[data-shopee]').forEach((element) => {
      element.href = STORE.shopeeUrl;
    });

    $$('[data-instagram]').forEach((element) => {
      element.href = STORE.instagramUrl;
    });

    $$('[data-tiktok]').forEach((element) => {
      element.href = STORE.tiktokUrl;
    });

    $$('[data-maps]').forEach((element) => {
      element.href = STORE.mapsUrl;
    });

    $$('[data-phone-display]').forEach((element) => {
      element.textContent = STORE.phoneDisplay;
      if (!element.hasAttribute('data-wa')) {
        element.href = `tel:${STORE.whatsapp}`;
      }
    });

    $$('[data-email]').forEach((element) => {
      element.textContent = STORE.email;
      element.href = `mailto:${STORE.email}`;
    });

    $$('[data-shopee-label]').forEach((element) => {
      element.textContent = STORE.shopeeLabel;
    });

    $$('[data-instagram-label]').forEach((element) => {
      element.textContent = STORE.instagramLabel;
    });
  }

  /* ------------------------------------------------------------------------
     Jam buka (WIB)
     ------------------------------------------------------------------------ */
  const DAY_NAMES = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];

  function wibNow() {
    const now = new Date();
    return new Date(now.getTime() + (now.getTimezoneOffset() + 420) * 60000);
  }

  function hoursLabel(minutes) {
    return `${pad(Math.floor(minutes / 60))}.${pad(minutes % 60)}`;
  }

  function updateOpenStatus() {
    const now = wibNow();
    const day = now.getDay();
    const minutes = now.getHours() * 60 + now.getMinutes();
    const [open, close] = STORE.hours[day];
    const statusEl = $('#open-status');
    const statusText = $('#open-status-text');
    const announceLink = $('.announce-link');

    const isOpen = minutes >= open && minutes < close;
    if (isOpen) {
      statusEl.classList.remove('is-closed');
      statusText.textContent = `Buka sekarang · tutup ${hoursLabel(close)}`;
      if (announceLink) announceLink.textContent = `Buka · s/d ${hoursLabel(close)}`;
      return;
    }

    statusEl.classList.add('is-closed');
    let label = '';
    let nextOpen = open;
    for (let offset = 0; offset <= 7; offset += 1) {
      const nextDay = (day + offset) % 7;
      const [nextStart] = STORE.hours[nextDay];
      if (offset === 0 && minutes < nextStart) {
        label = 'hari ini';
        nextOpen = nextStart;
        break;
      }
      if (offset > 0) {
        label = offset === 1 ? 'besok' : DAY_NAMES[nextDay];
        nextOpen = nextStart;
        break;
      }
    }
    statusText.textContent = `Tutup · buka ${label} ${hoursLabel(nextOpen)}`;
    if (announceLink) announceLink.textContent = `Tutup · buka ${label} ${hoursLabel(nextOpen)}`;
  }

  /* ------------------------------------------------------------------------
     Header, menu, navigasi aktif, floating CTA
     ------------------------------------------------------------------------ */
  const header = $('#site-header');
  const navToggle = $('.nav-toggle');
  const navLinks = $$('.site-nav a');
  const floatingWa = $('.floating-wa');
  const navSections = navLinks
    .map((link) => ({ link, section: $(link.getAttribute('href')) }))
    .filter((item) => item.section);

  let scrollTicking = false;

  function onScroll() {
    const y = window.scrollY;
    header.classList.toggle('is-scrolled', y > 8);
    floatingWa.classList.toggle('is-visible', y > 520);

    let current = null;
    navSections.forEach((item) => {
      if (item.section.offsetTop - 150 <= y) current = item;
    });
    navLinks.forEach((link) => {
      link.classList.remove('is-active');
      link.removeAttribute('aria-current');
    });
    if (current) {
      current.link.classList.add('is-active');
      current.link.setAttribute('aria-current', 'location');
    }

    scrollTicking = false;
  }

  window.addEventListener('scroll', () => {
    if (!scrollTicking) {
      requestAnimationFrame(onScroll);
      scrollTicking = true;
    }
  }, { passive: true });

  function closeMenu() {
    header.classList.remove('is-open');
    document.body.classList.remove('menu-open');
    navToggle.setAttribute('aria-expanded', 'false');
    navToggle.setAttribute('aria-label', 'Buka menu');
  }

  navToggle.addEventListener('click', () => {
    const isOpen = header.classList.toggle('is-open');
    document.body.classList.toggle('menu-open', isOpen);
    navToggle.setAttribute('aria-expanded', String(isOpen));
    navToggle.setAttribute('aria-label', isOpen ? 'Tutup menu' : 'Buka menu');
  });

  header.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));

  document.addEventListener('click', (event) => {
    if (header.classList.contains('is-open') && !event.target.closest('.site-header')) {
      closeMenu();
    }
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth > 960) closeMenu();
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && header.classList.contains('is-open')) closeMenu();
  });

  /* ------------------------------------------------------------------------
     Reveal on scroll
     ------------------------------------------------------------------------ */
  function setupReveal() {
    if (reduceMotion.matches || !('IntersectionObserver' in window)) return;
    const targets = $$([
      '.section-head',
      '.craft-copy',
      '.craft-facts',
      '.tag-stage',
      '.promo-featured',
      '.promo-grid',
      '.howto-steps',
      '.howto-note',
      '.store-grid',
      '.catalog-foot',
      '.contact-top',
      '.contact-meta',
      '.contact-disclaimer',
      '.footer-cols'
    ].join(','));
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px 0px' });

    targets.forEach((target) => {
      target.classList.add('reveal');
      observer.observe(target);
    });
  }

  /* ------------------------------------------------------------------------
     Init
     ------------------------------------------------------------------------ */
  initStore();
  renderFilters();
  renderProducts();
  updateOpenStatus();
  window.setInterval(updateOpenStatus, 60000);
  setupReveal();
  onScroll();

  // Refresh jam toko saat tab kembali aktif.
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) {
      updateOpenStatus();
      updateCountdown();
    }
  });
})();
