DUOFIN_HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR" class="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DuoFin — Natália & Karen</title>

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />

  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
            display: ['Plus Jakarta Sans', 'Inter', 'sans-serif'],
          }
        }
      }
    };
  </script>

  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <script src="https://unpkg.com/lucide@latest"></script>

  <style>
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 9999px; }
    .dark ::-webkit-scrollbar-thumb { background: #334155; }

    .card-sheen {
      position: relative;
      overflow: hidden;
    }
    .card-sheen::after {
      content: '';
      position: absolute;
      top: -50%;
      left: -50%;
      width: 200%;
      height: 200%;
      background: radial-gradient(circle at 28% 18%, rgba(255,255,255,0.16) 0%, rgba(255,255,255,0) 55%);
      pointer-events: none;
    }

    .tab-fade { animation: fadeIn 0.2s ease-out; }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(5px); }
      to { opacity: 1; transform: translateY(0); }
    }
  </style>
</head>
<body class="bg-[#F8FAFC] dark:bg-slate-950 text-slate-900 dark:text-slate-100 antialiased h-screen overflow-hidden flex flex-col">

  <!-- TOP HEADER COM FOTO DO CASAL -->
  <header class="shrink-0 z-20 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-b border-slate-200 dark:border-slate-800 px-3 sm:px-6 lg:px-8 py-2.5">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-2.5">
      <div class="flex items-center gap-3 min-w-0">
        <div id="couple-avatar-slot" class="w-10 h-10 rounded-full overflow-hidden ring-2 ring-indigo-500/40 shrink-0 shadow-sm"></div>
        <div class="min-w-0">
          <div class="flex items-center gap-2">
            <h1 id="header-page-title" class="font-display font-bold text-base sm:text-xl text-slate-900 dark:text-white leading-tight truncate">Início</h1>
            <span class="hidden md:inline-block text-[11px] font-bold px-2 py-0.5 rounded-full bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-300">Natália & Karen</span>
          </div>
          <p class="hidden sm:block text-xs text-slate-500 dark:text-slate-400 truncate" id="header-subtitle">DuoFin • Natália & Karen</p>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-1.5 sm:gap-2.5">
        <select id="month-filter-select" onchange="setMonthFilter(this.value)" class="bg-slate-100 dark:bg-slate-800 border border-slate-200/70 dark:border-slate-700 text-slate-800 dark:text-slate-100 text-xs sm:text-sm font-semibold rounded-xl px-2.5 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500 cursor-pointer"></select>

        <select id="view-filter-select" onchange="setViewFilter(this.value)" class="bg-slate-100 dark:bg-slate-800 border border-slate-200/70 dark:border-slate-700 text-slate-800 dark:text-slate-100 text-xs sm:text-sm font-semibold rounded-xl px-2.5 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500 cursor-pointer">
          <option value="couple">Casal</option>
          <option value="p1">Natália</option>
          <option value="p2">Karen</option>
        </select>

        <button onclick="toggleDarkMode()" class="p-2 rounded-xl bg-slate-100 dark:bg-slate-800 border border-slate-200/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 transition" title="Alternar tema">
          <i id="theme-icon" data-lucide="moon" class="w-4 h-4"></i>
        </button>

        <button onclick="openTransactionModal()" class="flex items-center gap-1 bg-indigo-600 hover:bg-indigo-700 active:scale-[0.98] text-white text-xs sm:text-sm font-semibold px-3 py-2 rounded-xl shadow-sm shadow-indigo-500/25 transition">
          <i data-lucide="plus" class="w-4 h-4"></i>
          <span class="hidden sm:inline">Nova Transação</span>
          <span class="sm:hidden">Lançar</span>
        </button>
      </div>
    </div>
  </header>

  <!-- MAIN CONTENT (ROLAGEM INTERNA PARA MANTER O MENU INFERIOR VISÍVEL) -->
  <main id="main-content" class="flex-1 overflow-y-auto max-w-7xl w-full mx-auto px-3 sm:px-6 lg:px-8 py-5 pb-6"></main>

  <!-- BOTTOM NAVIGATION BAR (SEMPRE VISÍVEL NA TELA) -->
  <nav class="shrink-0 w-full bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-t border-slate-200 dark:border-slate-800 z-40 px-2 py-2 shadow-[0_-4px_20px_rgba(15,23,42,0.08)]" id="bottom-nav"></nav>

  <!-- MODAL: NOVA TRANSAÇÃO -->
  <div id="modal-transaction" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl shadow-2xl w-full max-w-lg max-h-[90vh] overflow-y-auto tab-fade">
      <div class="flex items-center justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-lg text-slate-900 dark:text-white">Nova Transação</h3>
        <button onclick="closeModal('modal-transaction')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>
      <form id="form-transaction" onsubmit="handleSaveTransaction(event)" class="p-6 space-y-4">
        <div class="grid grid-cols-2 gap-2 p-1 bg-slate-100 dark:bg-slate-800 rounded-xl">
          <button type="button" id="btn-type-expense" onclick="setTxType('expense')" class="py-2 rounded-lg text-sm font-semibold transition bg-rose-500 text-white shadow-sm">Despesa</button>
          <button type="button" id="btn-type-income" onclick="setTxType('income')" class="py-2 rounded-lg text-sm font-semibold transition text-slate-600 dark:text-slate-300">Receita</button>
        </div>
        <input type="hidden" id="tx-type" value="expense" />

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Valor Total (R$)</label>
            <input type="number" step="0.01" min="0.01" required id="tx-amount" placeholder="0,00" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white font-semibold" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Data</label>
            <input type="date" required id="tx-date" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm" />
          </div>
        </div>

        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Descrição</label>
          <input type="text" required id="tx-desc" placeholder="Ex: Supermercado, Aluguel, Salário..." class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Categoria / Origem</label>
            <select id="tx-category" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm"></select>
          </div>
          <div id="tx-source-wrapper">
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Cartão / Meio de Pagamento</label>
            <select id="tx-source" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm"></select>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
          <div id="tx-division-wrapper">
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Divisão</label>
            <select id="tx-division" class="w-full px-3 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold">
              <option value="Proporcional (60/40)">Proporcional (60/40)</option>
              <option value="Igual (50/50)">Igual (50/50)</option>
              <option value="Individual - Natália">Individual - Natália</option>
              <option value="Individual - Karen">Individual - Karen</option>
            </select>
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Quem pagou/recebeu</label>
            <select id="tx-paidby" class="w-full px-3 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold">
              <option value="Natália">Natália</option>
              <option value="Karen">Karen</option>
              <option value="Casal">Casal / Conjunto</option>
            </select>
          </div>
          <div id="tx-installments-wrapper">
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1.5">Parcelas</label>
            <input type="number" min="1" max="60" value="1" id="tx-installments" class="w-full px-3 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold" />
          </div>
        </div>

        <label class="flex items-center gap-2.5 p-3 rounded-xl bg-indigo-50/70 dark:bg-indigo-950/30 border border-indigo-100 dark:border-indigo-900/50 cursor-pointer">
          <input type="checkbox" id="tx-fixed" class="w-4 h-4 rounded text-indigo-600" />
          <span class="text-xs font-semibold text-indigo-900 dark:text-indigo-200">Lançamento fixo mensal (repete automaticamente todos os meses, ex: Salário, Aluguel, Internet)</span>
        </label>

        <div class="pt-3 flex justify-end gap-2.5 border-t border-slate-100 dark:border-slate-800">
          <button type="button" onclick="closeModal('modal-transaction')" class="px-4 py-2.5 rounded-xl text-sm font-semibold text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800">Cancelar</button>
          <button type="submit" class="px-5 py-2.5 rounded-xl text-sm font-semibold bg-indigo-600 hover:bg-indigo-700 text-white shadow-sm">Salvar Lançamento</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: NOVA META -->
  <div id="modal-goal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl shadow-2xl w-full max-w-md tab-fade">
      <div class="flex items-center justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-lg text-slate-900 dark:text-white">Nova Meta do Casal</h3>
        <button onclick="closeModal('modal-goal')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>
      <form onsubmit="handleSaveGoal(event)" class="p-6 space-y-4">
        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Nome da Meta</label>
          <input type="text" required id="goal-name" placeholder="Ex: Reserva de Emergência, Viagem..." class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor Alvo (R$)</label>
            <input type="number" step="100" min="1" required id="goal-target" placeholder="20000" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Já Guardado (R$)</label>
            <input type="number" step="50" min="0" required id="goal-current" value="0" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
          </div>
        </div>
        <div class="flex justify-end gap-2.5 pt-2">
          <button type="button" onclick="closeModal('modal-goal')" class="px-4 py-2 rounded-xl text-sm font-semibold text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-sm font-semibold bg-indigo-600 hover:bg-indigo-700 text-white">Criar Meta</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: APORTAR NA META -->
  <div id="modal-contribute" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-2xl shadow-2xl w-full max-w-sm tab-fade">
      <div class="flex items-center justify-between px-6 py-4 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-lg text-slate-900 dark:text-white">Aportar na Meta</h3>
        <button onclick="closeModal('modal-contribute')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>
      <form onsubmit="handleContributeGoal(event)" class="p-6 space-y-4">
        <input type="hidden" id="contrib-goal-idx" />
        <p class="text-sm text-slate-600 dark:text-slate-300">Quanto vocês desejam aportar em <strong id="contrib-goal-name" class="text-indigo-600 dark:text-indigo-400"></strong>?</p>
        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor do Aporte (R$)</label>
          <input type="number" step="10" min="1" required id="contrib-amount" placeholder="500,00" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-lg font-bold" />
        </div>
        <div class="flex justify-end gap-2.5 pt-2">
          <button type="button" onclick="closeModal('modal-contribute')" class="px-4 py-2 rounded-xl text-sm font-semibold text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-sm font-semibold bg-emerald-600 hover:bg-emerald-700 text-white">Confirmar Aporte</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    const INITIAL_DATA = __INITIAL_DATA_JSON__;

    const BANK_LOGOS = {
      nubank: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#820AD1"/>
          <path d="M9.5 26.5V17.2C9.5 14.1 11.7 12.5 14.2 12.5C16.7 12.5 18.7 14.1 18.7 17.2V26.5" stroke="white" stroke-width="2.7" stroke-linecap="round"/>
          <path d="M21.3 13.5V22.8C21.3 25.9 23.3 27.5 25.8 27.5C28.3 27.5 30.5 25.9 30.5 22.8V13.5" stroke="white" stroke-width="2.7" stroke-linecap="round"/>
        </svg>`,
      sicredi: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#1F7A36"/>
          <g transform="translate(20,20)">
            <path d="M0 -11 L3.4 -3.4 L11 0 L3.4 3.4 L0 11 L-3.4 3.4 L-11 0 L-3.4 -3.4 Z" fill="white"/>
            <circle cx="0" cy="0" r="2.8" fill="#1F7A36"/>
          </g>
        </svg>`,
      mercadopago: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#1E242B"/>
          <ellipse cx="20" cy="20" rx="12" ry="8" stroke="white" stroke-width="2.2"/>
          <path d="M13 20C16 17.5 19 17.5 21 20C23 22 25 21.5 27 19.5" stroke="white" stroke-width="2.2" stroke-linecap="round"/>
        </svg>`,
      latam: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#9E003F"/>
          <path d="M11 26L19 12H25L17 26H11Z" fill="white"/>
          <path d="M21 26L26 17H30L25 26H21Z" fill="#F472B6"/>
        </svg>`,
      paodeacucar: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#0B240E"/>
          <path d="M8 26C10 16 17 13 22 21C24 24 25 26 25 26" stroke="white" stroke-width="2.2" stroke-linecap="round"/>
          <path d="M18 26C21 19 27 18 32 26" stroke="#86EFAC" stroke-width="2.2" stroke-linecap="round"/>
        </svg>`,
      carrefour: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#0099B8"/>
          <path d="M16 12L9 20L16 28V23L13.5 20L16 17V12Z" fill="white"/>
          <path d="M24 12L31 20L24 28V23L26.5 20L24 17V12Z" fill="white"/>
        </svg>`,
      itau: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#EC7000"/>
          <rect x="4" y="4" width="32" height="32" rx="7" fill="#003399"/>
          <text x="20" y="25" text-anchor="middle" fill="#FFDE00" font-family="Plus Jakarta Sans, Inter, sans-serif" font-weight="800" font-size="13">Itaú</text>
        </svg>`
    };

    const NETWORK_LOGOS = {
      mastercard: (h = 22) => `
        <svg height="${h}" viewBox="0 0 42 26" fill="none">
          <circle cx="15" cy="13" r="10" fill="#EB001B"/>
          <circle cx="27" cy="13" r="10" fill="#F79E1B" fill-opacity="0.92"/>
          <path d="M21 5.15C23.4 7 25 9.8 25 13C25 16.2 23.4 19 21 20.85C18.6 19 17 16.2 17 13C17 9.8 18.6 7 21 5.15Z" fill="#FF5F00"/>
        </svg>`,
      visa: (h = 20) => `
        <svg height="${h}" viewBox="0 0 56 20" fill="none">
          <text x="2" y="16" fill="white" font-family="Plus Jakarta Sans, Inter, sans-serif" font-weight="800" font-style="italic" font-size="17">VISA</text>
        </svg>`
    };

    const CHIP_SVG = `
      <svg width="34" height="24" viewBox="0 0 36 26" fill="none">
        <rect x="0.5" y="0.5" width="35" height="25" rx="5" fill="url(#chipGrad)" stroke="#CBD5E1" stroke-opacity="0.8"/>
        <path d="M12 1V25M24 1V25M1 9H12M24 9H35M1 17H12M24 17H35M12 13H24" stroke="#64748B" stroke-width="0.9" stroke-opacity="0.75"/>
        <defs>
          <linearGradient id="chipGrad" x1="0" y1="0" x2="36" y2="26" gradientUnits="userSpaceOnUse">
            <stop stop-color="#F1F5F9"/><stop offset="0.5" stop-color="#CBD5E1"/><stop offset="1" stop-color="#E2E8F0"/>
          </linearGradient>
        </defs>
      </svg>`;

    const CONTACTLESS_SVG = `
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,0.85)" stroke-width="2.2" stroke-linecap="round">
        <path d="M8.5 14.5a3.5 3.5 0 0 0 0-5"/><path d="M12 17a7 7 0 0 0 0-10"/><path d="M15.5 19.5a10.5 10.5 0 0 0 0-15"/>
      </svg>`;

    const appState = {
      activeTab: 'dashboard',
      monthFilter: 'all',
      viewFilter: 'couple',
      cardHolderFilter: 'Todos',
      selectedCardId: INITIAL_DATA.cards[0]?.id || '',
      bankInvoiceReal: null,
      ...INITIAL_DATA
    };

    let barChartInstance = null;
    let donutChartInstance = null;

    const formatBRL = (val) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(val || 0);

    function renderCoupleAvatar() {
      const slot = document.getElementById('couple-avatar-slot');
      if (!slot) return;
      if (appState.couplePhotoB64) {
        slot.innerHTML = `<img src="data:image/jpeg;base64,${appState.couplePhotoB64}" alt="Natália e Karen" class="w-full h-full object-cover object-top" />`;
      } else {
        slot.className = "w-10 h-10 rounded-full bg-gradient-to-br from-indigo-600 via-pink-500 to-orange-400 text-white text-xs font-extrabold flex items-center justify-center shrink-0 shadow-sm";
        slot.textContent = "N&K";
      }
    }

    function detectBankIcon(label) {
      const s = (label || '').toLowerCase();
      if (s.includes('nubank')) return BANK_LOGOS.nubank;
      if (s.includes('sicredi')) return BANK_LOGOS.sicredi;
      if (s.includes('mercado pago')) return BANK_LOGOS.mercadopago;
      if (s.includes('latam')) return BANK_LOGOS.latam;
      if (s.includes('pão') || s.includes('pao')) return BANK_LOGOS.paodeacucar;
      if (s.includes('carrefour')) return BANK_LOGOS.carrefour;
      return BANK_LOGOS.itau;
    }

    function getFilteredTransactions() {
      return appState.transactions.filter(tx => {
        if (appState.monthFilter !== 'all' && tx.month !== appState.monthFilter) return false;
        if (appState.viewFilter === 'p1') return tx.parteNatalia > 0 || tx.quemRecebeu === 'Natália' || tx.quemRecebeu === 'Conjunto';
        if (appState.viewFilter === 'p2') return tx.parteKaren > 0 || tx.quemRecebeu === 'Karen' || tx.quemRecebeu === 'Conjunto';
        return true;
      });
    }

    const NAV_ITEMS = [
      { id: 'dashboard', label: 'Início', icon: 'layout-dashboard', subtitle: 'Resumo financeiro — Natália & Karen' },
      { id: 'cards', label: 'Cartões', icon: 'credit-card', subtitle: 'Cartões de Natália e Karen + conferência de fatura' },
      { id: 'expenses', label: 'Extrato', icon: 'receipt', subtitle: 'Despesas, recorrentes e receitas do casal' },
      { id: 'recurring', label: 'Fixos', icon: 'repeat', subtitle: 'Receitas e despesas fixas automáticas todos os meses' },
      { id: 'goals', label: 'Metas', icon: 'target', subtitle: 'Reservas e objetivos compartilhados' }
    ];

    function renderNavigation() {
      const bottomNav = document.getElementById('bottom-nav');
      bottomNav.innerHTML = `<div class="max-w-3xl mx-auto grid grid-cols-5 gap-1">` + NAV_ITEMS.map(item => {
        const active = appState.activeTab === item.id;
        return `
          <button onclick="switchTab('${item.id}')" class="flex flex-col items-center justify-center py-1.5 rounded-xl transition ${
            active
              ? 'text-indigo-600 dark:text-indigo-400 bg-indigo-50/80 dark:bg-indigo-950/50'
              : 'text-slate-500 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-100'
          }">
            <i data-lucide="${item.icon}" class="w-5 h-5 mb-0.5"></i>
            <span class="text-[11px] font-bold">${item.label}</span>
          </button>`;
      }).join('') + `</div>`;

      const cur = NAV_ITEMS.find(n => n.id === appState.activeTab);
      document.getElementById('header-page-title').textContent = cur.label;
      document.getElementById('header-subtitle').textContent = cur.subtitle;

      const monthSel = document.getElementById('month-filter-select');
      monthSel.innerHTML = `<option value="all" ${appState.monthFilter === 'all' ? 'selected' : ''}>Todos os meses</option>` +
        appState.months.map(m => `<option value="${m}" ${appState.monthFilter === m ? 'selected' : ''}>${m}</option>`).join('');
    }

    function switchTab(id) {
      appState.activeTab = id;
      renderAll();
    }

    function setMonthFilter(val) {
      appState.monthFilter = val;
      renderAll();
    }

    function setViewFilter(val) {
      appState.viewFilter = val;
      renderAll();
    }

    function toggleDarkMode() {
      const isDark = document.documentElement.classList.toggle('dark');
      document.getElementById('theme-icon').setAttribute('data-lucide', isDark ? 'sun' : 'moon');
      lucide.createIcons();
      if (appState.activeTab === 'dashboard') renderDashboardCharts();
    }

    function renderTransactionRow(tx) {
      const isIncome = tx.type === 'income';
      const iconFn = detectBankIcon(tx.source);
      const badgeColor = isIncome
        ? 'bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400'
        : tx.divisao && tx.divisao.includes('Karen')
          ? 'bg-rose-50 dark:bg-rose-950/60 text-rose-600 dark:text-rose-400'
          : tx.divisao && tx.divisao.includes('Natália')
            ? 'bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400'
            : 'bg-violet-50 dark:bg-violet-950/60 text-violet-600 dark:text-violet-400';

      return `
        <div class="flex items-center justify-between gap-3 px-5 py-3.5 hover:bg-slate-50 dark:hover:bg-slate-800/40 transition">
          <div class="flex items-center gap-3.5 min-w-0">
            ${iconFn(36)}
            <div class="min-w-0">
              <div class="flex items-center gap-2 flex-wrap">
                <p class="text-sm font-semibold text-slate-800 dark:text-slate-100 truncate">${tx.desc}</p>
                ${tx.isFixed ? `<span class="px-1.5 py-0.5 rounded bg-indigo-50 dark:bg-indigo-950 text-[10px] font-bold text-indigo-600 dark:text-indigo-300">Fixo</span>` : ''}
                ${tx.parcela && tx.parcela !== '1/1' && tx.parcela !== 'Recorrente' ? `<span class="px-1.5 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-[10px] font-bold text-slate-600 dark:text-slate-300">${tx.parcela}</span>` : ''}
              </div>
              <div class="flex items-center gap-2 text-xs text-slate-500 dark:text-slate-400 mt-0.5 flex-wrap">
                <span class="font-medium text-slate-600 dark:text-slate-300">${tx.source}</span>
                <span>•</span>
                <span>${tx.date}</span>
                <span>•</span>
                <span>${tx.category}</span>
              </div>
            </div>
          </div>

          <div class="flex items-center gap-3 shrink-0">
            <div class="text-right">
              <p class="font-display font-bold text-sm ${isIncome ? 'text-emerald-600 dark:text-emerald-400' : 'text-slate-900 dark:text-white'}">
                ${isIncome ? '+' : '-'} ${formatBRL(tx.amount)}
              </p>
              <span class="inline-block text-[10px] font-semibold px-2 py-0.5 rounded-full mt-0.5 ${badgeColor}">
                ${isIncome ? (tx.quemRecebeu || 'Receita') : (tx.divisao || 'Casal')}
              </span>
            </div>
            ${tx.rowIndex !== undefined ? `
              <button onclick="requestDeleteRow(${tx.rowIndex})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500 hover:bg-rose-50 dark:hover:bg-rose-950/50 transition" title="Excluir lançamento">
                <i data-lucide="trash-2" class="w-4 h-4"></i>
              </button>
            ` : ''}
          </div>
        </div>
      `;
    }

    function renderDashboard() {
      const txs = getFilteredTransactions();
      const expenses = txs.filter(t => t.type === 'expense');
      const incomes = txs.filter(t => t.type === 'income');

      const totalIncome = incomes.reduce((s, t) => s + t.amount, 0);
      const totalExpense = expenses.reduce((s, t) => s + t.amount, 0);
      const netBalance = totalIncome - totalExpense;

      const despNat = expenses.reduce((s, t) => s + (t.parteNatalia || 0), 0);
      const despKar = expenses.reduce((s, t) => s + (t.parteKaren || 0), 0);

      let recNat = 0, recKar = 0;
      incomes.forEach(r => {
        if (r.quemRecebeu === 'Natália') recNat += r.amount;
        else if (r.quemRecebeu === 'Karen') recKar += r.amount;
        else { recNat += r.amount / 2; recKar += r.amount / 2; }
      });

      const balNat = recNat - despNat;
      const balKar = recKar - despKar;

      const paidKar = expenses.filter(e => e.pagador === 'Karen').reduce((s, e) => s + e.amount, 0);
      const saldoKar = paidKar - despKar;
      let acertoHtml = `<span class="text-emerald-600 dark:text-emerald-400 font-semibold">Tudo empatado (R$ 0,00) neste período!</span>`;
      if (saldoKar > 0.01) {
        acertoHtml = `<strong>Natália</strong> deve <strong class="text-indigo-600 dark:text-indigo-400">${formatBRL(saldoKar)}</strong> para <strong>Karen</strong>`;
      } else if (saldoKar < -0.01) {
        acertoHtml = `<strong>Karen</strong> deve <strong class="text-rose-600 dark:text-rose-400">${formatBRL(Math.abs(saldoKar))}</strong> para <strong>Natália</strong>`;
      }

      const recentTxs = [...txs].slice(-6).reverse();

      return `
        <div class="space-y-5 tab-fade">
          <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-semibold text-slate-500 uppercase tracking-wider">Saldo do Período</span>
                <div class="w-9 h-9 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 flex items-center justify-center"><i data-lucide="wallet" class="w-5 h-5"></i></div>
              </div>
              <p class="font-display text-2xl font-extrabold text-slate-900 dark:text-white">${formatBRL(netBalance)}</p>
              <p class="text-xs text-slate-400 mt-1">Receitas − Despesas (incl. fixos)</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-semibold text-slate-500 uppercase tracking-wider">Receitas</span>
                <div class="w-9 h-9 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 flex items-center justify-center"><i data-lucide="arrow-down-left" class="w-5 h-5"></i></div>
              </div>
              <p class="font-display text-2xl font-extrabold text-emerald-600 dark:text-emerald-400">${formatBRL(totalIncome)}</p>
              <p class="text-xs text-slate-400 mt-1">${incomes.length} entrada(s) (incl. fixas)</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-semibold text-slate-500 uppercase tracking-wider">Despesas</span>
                <div class="w-9 h-9 rounded-xl bg-rose-50 dark:bg-rose-950/60 text-rose-500 flex items-center justify-center"><i data-lucide="arrow-up-right" class="w-5 h-5"></i></div>
              </div>
              <p class="font-display text-2xl font-extrabold text-rose-600 dark:text-rose-400">${formatBRL(totalExpense)}</p>
              <p class="text-xs text-slate-400 mt-1">${expenses.length} lançamento(s)</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm cursor-pointer hover:border-indigo-300 transition" onclick="switchTab('goals')">
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-semibold text-slate-500 uppercase tracking-wider">Reservas & Metas</span>
                <div class="w-9 h-9 rounded-xl bg-violet-50 dark:bg-violet-950/60 text-violet-600 flex items-center justify-center"><i data-lucide="target" class="w-5 h-5"></i></div>
              </div>
              <p class="font-display text-2xl font-extrabold text-slate-900 dark:text-white">${formatBRL(appState.totalSavedGoals)}</p>
              <p class="text-xs text-indigo-600 dark:text-indigo-400 font-semibold mt-1">Ver metas &rarr;</p>
            </div>
          </div>

          <!-- BALANÇOS INDIVIDUAIS + ACERTO -->
          <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 sm:p-6 border border-slate-200/80 dark:border-slate-800 shadow-sm">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div class="p-4 rounded-xl bg-indigo-50/70 dark:bg-indigo-950/30 border border-indigo-100 dark:border-indigo-900/40">
                <span class="text-xs font-bold text-indigo-700 dark:text-indigo-300 uppercase">Balanço — Somente Natália</span>
                <p class="font-display font-extrabold text-xl text-slate-900 dark:text-white mt-1">${formatBRL(balNat)}</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">Receitas: ${formatBRL(recNat)} • Despesas: ${formatBRL(despNat)}</p>
              </div>

              <div class="p-4 rounded-xl bg-rose-50/70 dark:bg-rose-950/30 border border-rose-100 dark:border-rose-900/40">
                <span class="text-xs font-bold text-rose-700 dark:text-rose-300 uppercase">Balanço — Somente Karen</span>
                <p class="font-display font-extrabold text-xl text-slate-900 dark:text-white mt-1">${formatBRL(balKar)}</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">Receitas: ${formatBRL(recKar)} • Despesas: ${formatBRL(despKar)}</p>
              </div>

              <div class="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
                <span class="text-xs font-bold text-slate-400 uppercase">Acerto do Período</span>
                <p class="text-sm text-slate-800 dark:text-slate-100 mt-2">${acertoHtml}</p>
              </div>
            </div>
          </div>

          <!-- GRÁFICOS -->
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
            <div class="lg:col-span-7 bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <h3 class="font-display font-bold text-base text-slate-900 dark:text-white mb-1">Despesas por Cartão / Meio</h3>
              <p class="text-xs text-slate-500 dark:text-slate-400 mb-4">Distribuição por cartão e meio de pagamento</p>
              <div class="h-64 relative"><canvas id="chart-bar-sources"></canvas></div>
            </div>

            <div class="lg:col-span-5 bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <h3 class="font-display font-bold text-base text-slate-900 dark:text-white mb-1">Gastos por Categoria</h3>
              <p class="text-xs text-slate-500 dark:text-slate-400 mb-4">Categorias no período selecionado</p>
              <div class="h-64 relative"><canvas id="chart-donut-categories"></canvas></div>
            </div>
          </div>

          <!-- ÚLTIMOS LANÇAMENTOS -->
          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-5 py-4 border-b border-slate-100 dark:border-slate-800">
              <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Últimos Lançamentos</h3>
              <button onclick="switchTab('expenses')" class="text-xs font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">Ver extrato completo &rarr;</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${recentTxs.length === 0 ? `<p class="p-8 text-center text-sm text-slate-400">Nenhum lançamento encontrado.</p>` : recentTxs.map(renderTransactionRow).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function renderDashboardCharts() {
      const isDark = document.documentElement.classList.contains('dark');
      const textColor = isDark ? '#94A3B8' : '#64748B';
      const gridColor = isDark ? 'rgba(148,163,184,0.12)' : 'rgba(148,163,184,0.2)';
      const expenses = getFilteredTransactions().filter(t => t.type === 'expense');

      const barEl = document.getElementById('chart-bar-sources');
      if (barEl) {
        if (barChartInstance) barChartInstance.destroy();
        const bySrc = {};
        expenses.forEach(e => { bySrc[e.source] = (bySrc[e.source] || 0) + e.amount; });
        const entries = Object.entries(bySrc).sort((a, b) => b[1] - a[1]);

        barChartInstance = new Chart(barEl, {
          type: 'bar',
          data: {
            labels: entries.map(([k]) => k),
            datasets: [{
              label: 'Total',
              data: entries.map(([, v]) => v),
              backgroundColor: ['#820AD1', '#1F7A36', '#9E003F', '#0099B8', '#1E242B'],
              borderRadius: 8
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false }, tooltip: { callbacks: { label: (c) => formatBRL(c.raw) } } },
            scales: {
              x: { grid: { display: false }, ticks: { color: textColor } },
              y: { grid: { color: gridColor }, ticks: { color: textColor, callback: (v) => 'R$ ' + v } }
            }
          }
        });
      }

      const donutEl = document.getElementById('chart-donut-categories');
      if (donutEl) {
        if (donutChartInstance) donutChartInstance.destroy();
        const byCat = {};
        expenses.forEach(e => { byCat[e.category] = (byCat[e.category] || 0) + e.amount; });
        const entries = Object.entries(byCat).sort((a, b) => b[1] - a[1]);

        donutChartInstance = new Chart(donutEl, {
          type: 'doughnut',
          data: {
            labels: entries.map(([k]) => k),
            datasets: [{
              data: entries.length ? entries.map(([, v]) => v) : [1],
              backgroundColor: ['#4F46E5', '#EC4899', '#F97316', '#8B5CF6', '#10B981', '#0EA5E9', '#F43F5E'],
              borderWidth: 0
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '68%',
            plugins: {
              legend: { position: 'bottom', labels: { color: textColor, boxWidth: 10, font: { size: 11 } } },
              tooltip: { callbacks: { label: (c) => `${c.label}: ${formatBRL(c.raw)}` } }
            }
          }
        });
      }
    }

    function renderCards() {
      const holders = ['Todos', ...new Set(appState.cards.map(c => c.holder))];
      const visibleCards = appState.cards.filter(c => appState.cardHolderFilter === 'Todos' || c.holder === appState.cardHolderFilter);
      const selectedCard = appState.cards.find(c => c.id === appState.selectedCardId) || visibleCards[0] || appState.cards[0];

      const monthFilter = appState.monthFilter !== 'all' ? appState.monthFilter : (appState.months[0] || '');
      const cardTxs = selectedCard
        ? appState.transactions.filter(t => t.type === 'expense' && t.source === selectedCard.label && (!monthFilter || t.month === monthFilter))
        : [];
      const calcTotal = cardTxs.reduce((s, t) => s + t.amount, 0);
      const realVal = appState.bankInvoiceReal !== null ? appState.bankInvoiceReal : calcTotal;
      const diff = Number((realVal - calcTotal).toFixed(2));

      return `
        <div class="space-y-6 tab-fade">
          <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-800 shadow-sm flex flex-wrap items-center justify-between gap-3">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-indigo-600 dark:text-indigo-400">Seleção por Titular</span>
              <p class="text-xs text-slate-500 dark:text-slate-400">Filtre por titular quando você e a Karen tiverem cartões iguais</p>
            </div>
            <div class="flex flex-wrap gap-1.5">
              ${holders.map(h => `
                <button onclick="setCardHolderFilter('${h}')" class="px-3 py-1.5 rounded-xl text-xs font-semibold transition ${
                  appState.cardHolderFilter === h
                    ? 'bg-indigo-600 text-white shadow-sm'
                    : 'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200'
                }">${h}</button>
              `).join('')}
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4">
            ${visibleCards.map(card => {
              const isSel = selectedCard && card.id === selectedCard.id;
              const sumCard = appState.transactions
                .filter(t => t.type === 'expense' && t.source === card.label && (!monthFilter || t.month === monthFilter))
                .reduce((s, t) => s + t.amount, 0);
              const bLogo = detectBankIcon(card.name)(28);
              const nLogo = card.network === 'visa' ? NETWORK_LOGOS.visa(20) : NETWORK_LOGOS.mastercard(22);

              return `
                <div onclick="selectCard('${card.id}')" class="cursor-pointer rounded-2xl p-5 text-white card-sheen transition ${
                  isSel ? 'ring-4 ring-indigo-500/60 scale-[1.01] shadow-xl' : 'opacity-95 hover:opacity-100 shadow-md'
                }" style="background: ${card.gradient};">
                  <div class="flex items-center justify-between mb-4">
                    <div class="flex items-center gap-2.5">
                      ${bLogo}
                      <div>
                        <span class="font-display font-bold text-sm block leading-tight">${card.name}</span>
                        <span class="text-[11px] text-white/80">${card.holder}</span>
                      </div>
                    </div>
                    ${nLogo}
                  </div>
                  <div class="flex items-center justify-between my-3">
                    <div class="flex items-center gap-2">
                      ${CHIP_SVG}
                      ${CONTACTLESS_SVG}
                    </div>
                    <span class="text-xs font-medium bg-white/15 px-2.5 py-1 rounded-full">Fecha ${card.closingDay} • Vence ${card.dueDay}</span>
                  </div>
                  <div class="flex items-end justify-between mt-3">
                    <div>
                      <span class="block text-[10px] uppercase tracking-wider text-white/75">Total ${monthFilter || 'Geral'}</span>
                      <span class="font-display font-extrabold text-lg">${formatBRL(sumCard)}</span>
                    </div>
                    <span class="text-xs font-semibold underline">${isSel ? 'Selecionado' : 'Conferir'}</span>
                  </div>
                </div>
              `;
            }).join('')}
          </div>

          ${selectedCard ? `
            <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
              <div class="p-5 border-b border-slate-100 dark:border-slate-800 flex flex-wrap items-center justify-between gap-4">
                <div>
                  <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Conferir Fatura — ${selectedCard.label}</h3>
                  <p class="text-xs text-slate-500 dark:text-slate-400">Mês: ${monthFilter || 'Todos'} • Inclui despesas fixas</p>
                </div>
                <div class="flex items-center gap-2">
                  <label class="text-xs font-semibold text-slate-500">Fatura Real (R$):</label>
                  <input type="number" step="1" value="${realVal.toFixed(2)}" onchange="setBankInvoiceReal(this.value)" class="w-32 px-3 py-1.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-bold" />
                </div>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 p-5 bg-slate-50/70 dark:bg-slate-800/30 border-b border-slate-100 dark:border-slate-800">
                <div>
                  <span class="text-xs font-semibold text-slate-500 uppercase">Calculado no App</span>
                  <p class="font-display font-extrabold text-xl text-slate-900 dark:text-white mt-0.5">${formatBRL(calcTotal)}</p>
                </div>
                <div>
                  <span class="text-xs font-semibold text-slate-500 uppercase">Fatura Informada</span>
                  <p class="font-display font-extrabold text-xl text-indigo-600 dark:text-indigo-400 mt-0.5">${formatBRL(realVal)}</p>
                </div>
                <div>
                  <span class="text-xs font-semibold text-slate-500 uppercase">Diferença</span>
                  <p class="font-display font-extrabold text-xl ${Math.abs(diff) < 0.01 ? 'text-emerald-600' : 'text-rose-600'} mt-0.5">${formatBRL(diff)}</p>
                </div>
              </div>

              <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
                ${cardTxs.length === 0 ? `<p class="p-6 text-center text-sm text-slate-400">Nenhum lançamento para este cartão no período.</p>` : cardTxs.map(renderTransactionRow).join('')}
              </div>
            </div>
          ` : ''}
        </div>
      `;
    }

    function setCardHolderFilter(h) {
      appState.cardHolderFilter = h;
      appState.bankInvoiceReal = null;
      renderAll();
    }

    function selectCard(id) {
      appState.selectedCardId = id;
      appState.bankInvoiceReal = null;
      renderAll();
    }

    function setBankInvoiceReal(val) {
      appState.bankInvoiceReal = parseFloat(val) || 0;
      renderAll();
    }

    function renderExpenses() {
      const txs = [...getFilteredTransactions()].reverse();
      return `
        <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden tab-fade">
          <div class="flex items-center justify-between px-5 py-4 border-b border-slate-100 dark:border-slate-800">
            <div>
              <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Extrato de Lançamentos</h3>
              <p class="text-xs text-slate-500 dark:text-slate-400">${txs.length} registro(s) exibido(s)</p>
            </div>
            <button onclick="openTransactionModal()" class="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-semibold">+ Novo Gasto / Receita</button>
          </div>
          <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
            ${txs.length === 0 ? `<p class="p-8 text-center text-sm text-slate-400">Nenhum lançamento encontrado.</p>` : txs.map(renderTransactionRow).join('')}
          </div>
        </div>
      `;
    }

    function renderRecurring() {
      return `
        <div class="space-y-6 tab-fade">
          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-5 py-4 border-b border-slate-100 dark:border-slate-800">
              <div>
                <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Receitas Fixas Mensais (Salários)</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Entram automaticamente todos os meses sem precisar relançar</p>
              </div>
              <button onclick="openTransactionModal('income')" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold">+ Receita Fixa</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${appState.fixedIncomes.length === 0 ? `<p class="p-6 text-center text-sm text-slate-400">Nenhuma receita fixa cadastrada ainda.</p>` : appState.fixedIncomes.map((r, idx) => `
                <div class="flex items-center justify-between px-5 py-3.5">
                  <div>
                    <p class="text-sm font-semibold text-slate-800 dark:text-slate-100">${r.descricao} <span class="text-xs font-normal text-slate-400">(Dia ${r.dia_mes})</span></p>
                    <p class="text-xs text-slate-500">${r.origem} • Recebido por: <strong>${r.quem_recebeu}</strong></p>
                  </div>
                  <div class="flex items-center gap-3">
                    <span class="font-display font-bold text-sm text-emerald-600 dark:text-emerald-400">+ ${formatBRL(r.valor)}</span>
                    <button onclick="deleteFixedIncome(${idx})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
                  </div>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-5 py-4 border-b border-slate-100 dark:border-slate-800">
              <div>
                <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Despesas Fixas Mensais</h3>
                <p class="text-xs text-slate-500 dark:text-slate-400">Contas recorrentes incluídas automaticamente em todos os meses</p>
              </div>
              <button onclick="openTransactionModal('expense')" class="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-semibold">+ Despesa Fixa</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${appState.recurring.length === 0 ? `<p class="p-6 text-center text-sm text-slate-400">Nenhuma despesa fixa cadastrada.</p>` : appState.recurring.map((r, idx) => `
                <div class="flex items-center justify-between px-5 py-3.5">
                  <div>
                    <p class="text-sm font-semibold text-slate-800 dark:text-slate-100">${r.descricao} <span class="text-xs font-normal text-slate-400">(Dia ${r.dia_mes})</span></p>
                    <p class="text-xs text-slate-500">${r.categoria} • ${r.divisao} • ${r.meio}</p>
                  </div>
                  <div class="flex items-center gap-3">
                    <span class="font-display font-bold text-sm text-slate-900 dark:text-white">- ${formatBRL(r.valor)}</span>
                    <button onclick="deleteFixedExpense(${idx})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
                  </div>
                </div>
              `).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function renderGoals() {
      return `
        <div class="space-y-5 tab-fade">
          <div class="flex justify-between items-center">
            <div>
              <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Reservas & Metas do Casal</h3>
              <p class="text-xs text-slate-500">Acompanhe os objetivos financeiros compartilhados</p>
            </div>
            <button onclick="openModal('modal-goal')" class="px-3.5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-semibold">+ Nova Meta</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            ${appState.goals.length === 0 ? `<p class="text-sm text-slate-400">Nenhuma meta cadastrada ainda.</p>` : appState.goals.map((g, idx) => {
              const alvo = Math.max(g.alvo || 1, 0.01);
              const guard = g.guardado || 0;
              const pct = Math.min(100, Math.round((guard / alvo) * 100));
              return `
                <div class="bg-white dark:bg-slate-900 rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800 shadow-sm space-y-4">
                  <div class="flex items-center justify-between">
                    <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">${g.nome}</h3>
                    <button onclick="openContributeModal(${idx}, '${g.nome.replace(/'/g, "\\'")}')" class="px-3 py-1.5 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-400 text-xs font-bold hover:bg-emerald-100 transition">+ Aportar</button>
                  </div>
                  <div class="flex justify-between text-sm font-bold">
                    <span>${formatBRL(guard)}</span>
                    <span class="text-slate-400">Alvo: ${formatBRL(alvo)} (${pct}%)</span>
                  </div>
                  <div class="w-full h-2.5 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                    <div class="h-full bg-indigo-600 rounded-full" style="width:${pct}%"></div>
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        </div>
      `;
    }

    function openModal(id) {
      const el = document.getElementById(id);
      el.classList.remove('hidden');
      el.classList.add('flex');
      lucide.createIcons();
    }

    function closeModal(id) {
      const el = document.getElementById(id);
      el.classList.add('hidden');
      el.classList.remove('flex');
    }

    function openTransactionModal(defaultType = 'expense') {
      document.getElementById('form-transaction').reset();
      setTxType(defaultType);
      document.getElementById('tx-date').value = new Date().toISOString().slice(0, 10);
      document.getElementById('tx-source').innerHTML = appState.cards.map(c => `<option value="${c.label}">${c.label}</option>`).join('');
      if (appState.activeTab === 'recurring') {
        document.getElementById('tx-fixed').checked = true;
      }
      openModal('modal-transaction');
    }

    function setTxType(type) {
      document.getElementById('tx-type').value = type;
      const bExp = document.getElementById('btn-type-expense');
      const bInc = document.getElementById('btn-type-income');
      const catSel = document.getElementById('tx-category');
      const divWrap = document.getElementById('tx-division-wrapper');
      const srcWrap = document.getElementById('tx-source-wrapper');
      const instWrap = document.getElementById('tx-installments-wrapper');

      if (type === 'expense') {
        bExp.className = 'py-2 rounded-lg text-sm font-semibold transition bg-rose-500 text-white shadow-sm';
        bInc.className = 'py-2 rounded-lg text-sm font-semibold transition text-slate-600 dark:text-slate-300';
        catSel.innerHTML = appState.categories.map(c => `<option value="${c}">${c}</option>`).join('');
        divWrap.classList.remove('hidden');
        srcWrap.classList.remove('hidden');
        instWrap.classList.remove('hidden');
      } else {
        bInc.className = 'py-2 rounded-lg text-sm font-semibold transition bg-emerald-600 text-white shadow-sm';
        bExp.className = 'py-2 rounded-lg text-sm font-semibold transition text-slate-600 dark:text-slate-300';
        catSel.innerHTML = appState.incomeTypes.map(c => `<option value="${c}">${c}</option>`).join('');
        divWrap.classList.add('hidden');
        srcWrap.classList.add('hidden');
        instWrap.classList.add('hidden');
      }
    }

    function postToPython(payload) {
      window.parent.postMessage({ isStreamlitMessage: true, type: 'streamlit:setComponentValue', value: payload }, '*');
    }

    function handleSaveTransaction(e) {
      e.preventDefault();
      postToPython({
        action: 'add_transaction',
        tx_type: document.getElementById('tx-type').value,
        amount: parseFloat(document.getElementById('tx-amount').value),
        date: document.getElementById('tx-date').value,
        desc: document.getElementById('tx-desc').value.trim(),
        category: document.getElementById('tx-category').value,
        source: document.getElementById('tx-source').value,
        division: document.getElementById('tx-division').value,
        paidBy: document.getElementById('tx-paidby').value,
        installments: parseInt(document.getElementById('tx-installments').value, 10) || 1,
        isFixed: document.getElementById('tx-fixed').checked,
        nonce: Date.now()
      });
      closeModal('modal-transaction');
    }

    function requestDeleteRow(rowIndex) {
      postToPython({ action: 'delete_expense_row', rowIndex, nonce: Date.now() });
    }

    function deleteFixedIncome(idx) {
      postToPython({ action: 'delete_fixed_income', idx, nonce: Date.now() });
    }

    function deleteFixedExpense(idx) {
      postToPython({ action: 'delete_fixed_expense', idx, nonce: Date.now() });
    }

    function handleSaveGoal(e) {
      e.preventDefault();
      postToPython({
        action: 'create_goal',
        name: document.getElementById('goal-name').value.trim(),
        target: parseFloat(document.getElementById('goal-target').value) || 0,
        current: parseFloat(document.getElementById('goal-current').value) || 0,
        nonce: Date.now()
      });
      closeModal('modal-goal');
    }

    function openContributeModal(idx, name) {
      document.getElementById('contrib-goal-idx').value = idx;
      document.getElementById('contrib-goal-name').textContent = name;
      document.getElementById('contrib-amount').value = '';
      openModal('modal-contribute');
    }

    function handleContributeGoal(e) {
      e.preventDefault();
      postToPython({
        action: 'contribute_goal',
        goalIdx: parseInt(document.getElementById('contrib-goal-idx').value, 10),
        amount: parseFloat(document.getElementById('contrib-amount').value) || 0,
        nonce: Date.now()
      });
      closeModal('modal-contribute');
    }

    function renderAll() {
      renderCoupleAvatar();
      renderNavigation();
      const main = document.getElementById('main-content');
      if (appState.activeTab === 'dashboard') {
        main.innerHTML = renderDashboard();
        lucide.createIcons();
        renderDashboardCharts();
      } else if (appState.activeTab === 'cards') {
        main.innerHTML = renderCards();
        lucide.createIcons();
      } else if (appState.activeTab === 'expenses') {
        main.innerHTML = renderExpenses();
        lucide.createIcons();
      } else if (appState.activeTab === 'recurring') {
        main.innerHTML = renderRecurring();
        lucide.createIcons();
      } else if (appState.activeTab === 'goals') {
        main.innerHTML = renderGoals();
        lucide.createIcons();
      }
    }

    window.addEventListener('DOMContentLoaded', renderAll);
  </script>
</body>
</html>
"""