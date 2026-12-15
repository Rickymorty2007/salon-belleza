/* Huella Urbana — selector de variantes y añadir a la cesta sin recargar.
   Si JavaScript falla, los formularios siguen funcionando de forma nativa. */
(function () {
  'use strict';

  var strings = window.themeStrings || {};
  var routes = window.themeRoutes || { cartAdd: '/cart/add', cart: '/cart' };

  function updateCartCount(count) {
    document.querySelectorAll('[data-cart-count]').forEach(function (el) {
      el.textContent = count;
      el.hidden = count === 0;
    });
  }

  function initProductForm(form) {
    var variantSelect = form.querySelector('[data-variant-select]');
    var optionSelects = form.querySelectorAll('[data-option-index]');
    var button = form.querySelector('[data-add-button]');
    var errorBox = form.querySelector('[data-form-error]');
    var section = form.closest('.product');
    var priceWrapper = section ? section.querySelector('[data-price-wrapper] .price') : null;

    function selectedOptions() {
      return Array.prototype.map.call(optionSelects, function (s) { return s.value; });
    }

    function setButton(available, exists) {
      if (!button) return;
      button.disabled = !available;
      button.textContent = available ? strings.addToCart : (exists ? strings.soldOut : strings.unavailable);
    }

    function onOptionChange() {
      var wanted = selectedOptions().join('||');
      var match = null;
      Array.prototype.forEach.call(variantSelect.options, function (opt) {
        if (opt.getAttribute('data-options') === wanted) match = opt;
      });
      if (!match) { setButton(false, false); return; }
      variantSelect.value = match.value;
      setButton(match.getAttribute('data-available') === 'true', true);

      if (priceWrapper) {
        var current = priceWrapper.querySelector('.price__current');
        var compare = priceWrapper.querySelector('.price__compare');
        if (current) current.textContent = match.getAttribute('data-price');
        var compareValue = match.getAttribute('data-compare');
        priceWrapper.classList.toggle('price--sale', !!compareValue);
        if (compare) {
          compare.hidden = !compareValue;
          if (compareValue) compare.lastChild.textContent = ' ' + compareValue;
        }
      }

      var url = new URL(window.location.href);
      url.searchParams.set('variant', match.value);
      window.history.replaceState({}, '', url.toString());
    }

    optionSelects.forEach(function (s) { s.addEventListener('change', onOptionChange); });

    form.addEventListener('submit', function (event) {
      if (!window.fetch || !window.FormData) return; // envío normal
      event.preventDefault();
      if (errorBox) errorBox.hidden = true;
      if (button) { button.disabled = true; button.textContent = strings.adding; }

      fetch(routes.cartAdd + '.js', {
        method: 'POST',
        headers: { 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
        body: new FormData(form)
      })
        .then(function (res) {
          return res.json().then(function (data) { return { ok: res.ok, data: data }; });
        })
        .then(function (result) {
          if (!result.ok) throw new Error(result.data.description || strings.error);
          if (button) button.textContent = strings.added;
          return fetch(routes.cart + '.js', { headers: { 'Accept': 'application/json' } })
            .then(function (r) { return r.json(); })
            .then(function (cart) { updateCartCount(cart.item_count); });
        })
        .catch(function (err) {
          if (errorBox) { errorBox.textContent = err.message || strings.error; errorBox.hidden = false; }
        })
        .finally(function () {
          window.setTimeout(function () {
            if (!button) return;
            button.disabled = false;
            button.textContent = strings.addToCart;
          }, 1500);
        });
    });
  }

  document.querySelectorAll('[data-product-form]').forEach(initProductForm);

  // Cerrar el menú móvil con Escape.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('details.menu-drawer[open]').forEach(function (d) {
      d.removeAttribute('open');
      d.querySelector('summary').focus();
    });
  });
})();
