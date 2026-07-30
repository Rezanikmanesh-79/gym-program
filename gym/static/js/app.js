/* ==========================================================================
   FORGE — UI Interaction Layer (Vanilla JS)
   --------------------------------------------------------------------------
   No dependencies. No framework. Progressively enhances the Django templates.
   Every module below checks for its target elements before doing anything,
   so this file is safe to include on every page regardless of what's on it.
   ========================================================================== */

(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    initNavbar();
    initMobileMenu();
    initButtonRipple();
    initModals();
    initTabs();
    initWorkoutDayPills();
    initTableSearch();
    initProgressRings();
    initValidation();
    initToasts();
  });

  /* ------------------------------------------------------------------
     Navbar — blur intensifies on scroll
  ------------------------------------------------------------------ */
  function initNavbar() {
    var nav = document.querySelector('.navbar');
    if (!nav) return;

    function onScroll() {
      nav.classList.toggle('is-scrolled', window.scrollY > 12);
    }
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ------------------------------------------------------------------
     Mobile menu toggle
  ------------------------------------------------------------------ */
  function initMobileMenu() {
    var toggle = document.querySelector('.navbar__menu-toggle');
    var panel = document.querySelector('.navbar__mobile-panel');
    if (!toggle || !panel) return;

    toggle.addEventListener('click', function () {
      var isOpen = panel.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    panel.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        panel.classList.remove('is-open');
        document.body.style.overflow = '';
      });
    });
  }

  /* ------------------------------------------------------------------
     Button ripple effect
  ------------------------------------------------------------------ */
  function initButtonRipple() {
    document.querySelectorAll('.btn').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        if (btn.classList.contains('is-disabled') || btn.disabled) return;

        var rect = btn.getBoundingClientRect();
        var size = Math.max(rect.width, rect.height);
        var ripple = document.createElement('span');
        ripple.className = 'btn__ripple';
        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = (e.clientX - rect.left - size / 2) + 'px';
        ripple.style.top = (e.clientY - rect.top - size / 2) + 'px';

        btn.appendChild(ripple);
        window.setTimeout(function () { ripple.remove(); }, 650);
      });
    });
  }

  /* Helper other scripts/templates can call to show a spinner during
     async form submissions: FORGE.setButtonLoading(btnEl, true|false) */
  function setButtonLoading(btn, isLoading) {
    if (!btn) return;
    btn.classList.toggle('is-loading', !!isLoading);
    btn.disabled = !!isLoading;
  }

  /* ------------------------------------------------------------------
     Modals — data-modal-target / data-modal-close
  ------------------------------------------------------------------ */
  function initModals() {
    var backdrop = document.querySelector('.modal-backdrop');

    document.querySelectorAll('[data-modal-open]').forEach(function (trigger) {
      trigger.addEventListener('click', function () {
        var id = trigger.getAttribute('data-modal-open');
        var modal = document.getElementById(id);
        if (!modal) return;
        openModal(modal, backdrop);
      });
    });

    document.querySelectorAll('[data-modal-close]').forEach(function (closer) {
      closer.addEventListener('click', function () {
        var modal = closer.closest('.modal');
        closeModal(modal, backdrop);
      });
    });

    if (backdrop) {
      backdrop.addEventListener('click', function () {
        document.querySelectorAll('.modal.is-open').forEach(function (modal) {
          closeModal(modal, backdrop);
        });
      });
    }

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        document.querySelectorAll('.modal.is-open').forEach(function (modal) {
          closeModal(modal, backdrop);
        });
      }
    });
  }

  function openModal(modal, backdrop) {
    modal.classList.add('is-open');
    if (backdrop) backdrop.classList.add('is-open');
    document.body.style.overflow = 'hidden';
    var focusable = modal.querySelector('input, textarea, select, button');
    if (focusable) focusable.focus();
  }

  function closeModal(modal, backdrop) {
    if (!modal) return;
    modal.classList.remove('is-open');
    if (backdrop) backdrop.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  /* ------------------------------------------------------------------
     Generic tabs — .day-details-tabs__tab with data-tab-target
  ------------------------------------------------------------------ */
  function initTabs() {
    document.querySelectorAll('[data-tabs]').forEach(function (group) {
      var tabs = group.querySelectorAll('[data-tab-target]');
      tabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
          var targetSelector = tab.getAttribute('data-tab-target');

          tabs.forEach(function (t) { t.classList.remove('is-active'); });
          tab.classList.add('is-active');

          var panels = document.querySelectorAll('[data-tab-panel]');
          panels.forEach(function (panel) {
            panel.hidden = panel.getAttribute('data-tab-panel') !== targetSelector;
          });
        });
      });
    });
  }

  /* ------------------------------------------------------------------
     Workout day pills — single-select highlight
  ------------------------------------------------------------------ */
  function initWorkoutDayPills() {
    document.querySelectorAll('.workout-days').forEach(function (group) {
      var pills = group.querySelectorAll('.workout-day-pill');
      pills.forEach(function (pill) {
        pill.addEventListener('click', function () {
          pills.forEach(function (p) { p.classList.remove('is-active'); });
          pill.classList.add('is-active');
          var event = new CustomEvent('workoutdaychange', {
            detail: { day: pill.getAttribute('data-day') || pill.textContent.trim() }
          });
          group.dispatchEvent(event);
        });
      });
    });
  }

  /* ------------------------------------------------------------------
     Table search — data-table-search input filters rows in nearest
     .table-wrap by visible text content
  ------------------------------------------------------------------ */
  function initTableSearch() {
    document.querySelectorAll('[data-table-search]').forEach(function (input) {
      var wrap = document.querySelector(input.getAttribute('data-table-search'));
      if (!wrap) return;
      var rows = wrap.querySelectorAll('tbody tr');

      input.addEventListener('input', function () {
        var query = input.value.trim().toLowerCase();
        rows.forEach(function (row) {
          var text = row.textContent.toLowerCase();
          row.style.display = text.indexOf(query) !== -1 ? '' : 'none';
        });
      });
    });
  }

  /* ------------------------------------------------------------------
     Progress rings — reads data-value (0-100) and animates the stroke
  ------------------------------------------------------------------ */
  function initProgressRings() {
    document.querySelectorAll('.progress-ring').forEach(function (ring) {
      var circle = ring.querySelector('circle.value');
      var label = ring.querySelector('.progress-ring__label');
      if (!circle) return;

      var value = parseFloat(ring.getAttribute('data-value') || '0');
      var radius = circle.r.baseVal.value;
      var circumference = 2 * Math.PI * radius;

      circle.style.strokeDasharray = circumference + ' ' + circumference;
      circle.style.strokeDashoffset = circumference;

      window.requestAnimationFrame(function () {
        var offset = circumference - (value / 100) * circumference;
        circle.style.strokeDashoffset = offset;
      });

      if (label) label.textContent = Math.round(value) + '%';
    });
  }

  /* ------------------------------------------------------------------
     Lightweight inline validation
     Add data-validate to a <form>; each .field with a required input
     gets is-valid / is-invalid on blur, and a .field__error message
     is shown from the input's data-error attribute (or a default).
  ------------------------------------------------------------------ */
  function initValidation() {
    document.querySelectorAll('form[data-validate]').forEach(function (form) {
      form.querySelectorAll('.field').forEach(function (field) {
        var control = field.querySelector('.input, .select, .textarea');
        if (!control) return;

        control.addEventListener('blur', function () {
          validateField(field, control);
        });

        control.addEventListener('input', function () {
          if (field.classList.contains('is-invalid')) {
            validateField(field, control);
          }
        });
      });

      form.addEventListener('submit', function (e) {
        var invalid = false;
        form.querySelectorAll('.field').forEach(function (field) {
          var control = field.querySelector('.input, .select, .textarea');
          if (!control) return;
          if (!validateField(field, control)) invalid = true;
        });
        if (invalid) e.preventDefault();
      });
    });
  }

  function validateField(field, control) {
    var isRequired = control.hasAttribute('required');
    var isValid = !isRequired || control.value.trim().length > 0;

    if (control.type === 'email' && control.value) {
      isValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(control.value);
    }

    field.classList.toggle('is-invalid', !isValid);
    field.classList.toggle('is-valid', isValid && control.value.trim().length > 0);

    var errorEl = field.querySelector('.field__error');
    if (errorEl) {
      errorEl.hidden = isValid;
    }

    return isValid;
  }

  /* ------------------------------------------------------------------
     Toasts — FORGE.toast('Message', 'success' | 'danger' | 'warning')
     Requires a #toast-region container (position: fixed) somewhere
     in the base template; creates one automatically if missing.
  ------------------------------------------------------------------ */
  var toastRegion;

  function initToasts() {
    toastRegion = document.getElementById('toast-region');
    if (!toastRegion) {
      toastRegion = document.createElement('div');
      toastRegion.id = 'toast-region';
      toastRegion.style.position = 'fixed';
      toastRegion.style.top = '20px';
      toastRegion.style.right = '20px';
      toastRegion.style.zIndex = '400';
      toastRegion.style.display = 'flex';
      toastRegion.style.flexDirection = 'column';
      toastRegion.style.gap = '10px';
      document.body.appendChild(toastRegion);
    }
  }

  function toast(message, variant) {
    if (!toastRegion) initToasts();
    variant = variant || 'info';

    var el = document.createElement('div');
    el.className = 'alert alert--' + variant + ' animate-slide-up';
    el.style.minWidth = '260px';
    el.style.boxShadow = '0 16px 40px rgba(0,0,0,0.4)';
    el.innerHTML = '<div class="alert__body">' + message + '</div>';

    toastRegion.appendChild(el);

    window.setTimeout(function () {
      el.style.transition = 'opacity 200ms ease, transform 200ms ease';
      el.style.opacity = '0';
      el.style.transform = 'translateY(-8px)';
      window.setTimeout(function () { el.remove(); }, 220);
    }, 3800);
  }

  /* ------------------------------------------------------------------
     Public API
  ------------------------------------------------------------------ */
  window.FORGE = {
    toast: toast,
    setButtonLoading: setButtonLoading,
    openModal: function (id) {
      var modal = document.getElementById(id);
      var backdrop = document.querySelector('.modal-backdrop');
      openModal(modal, backdrop);
    },
    closeModal: function (id) {
      var modal = document.getElementById(id);
      var backdrop = document.querySelector('.modal-backdrop');
      closeModal(modal, backdrop);
    }
  };
})();
