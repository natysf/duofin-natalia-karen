DUOFIN_HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR" class="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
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
    html, body {
      height: 100%;
      width: 100%;
      margin: 0;
      padding: 0;
      overflow: hidden;
      -webkit-tap-highlight-color: transparent;
    }

    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 9999px; }
    .dark ::-webkit-scrollbar-thumb { background: #334155; }

    .duofin-gradient {
      background: linear-gradient(135deg, #7C3AED 0%, #EC4899 52%, #F97316 100%);
    }

    .duofin-soft-banner {
      background: linear-gradient(135deg, rgba(124,58,237,0.08) 0%, rgba(236,72,153,0.09) 52%, rgba(249,115,22,0.09) 100%);
    }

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
      background: radial-gradient(circle at 28% 18%, rgba(255,255,255,0.18) 0%, rgba(255,255,255,0) 55%);
      pointer-events: none;
    }

    .tab-fade { animation: fadeIn 0.18s ease-out; }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }
  </style>
</head>
<body class="bg-[#FDF8FC] dark:bg-slate-950 text-slate-900 dark:text-slate-100 antialiased flex flex-col h-full">

  <!-- TOP HEADER -->
  <header class="shrink-0 z-20 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-b border-pink-100 dark:border-slate-800 px-3 sm:px-6 py-2">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
      <div class="flex items-center justify-between gap-2">
        <div class="flex items-center gap-2.5 min-w-0">
          <div id="couple-avatar-slot" class="w-9 h-9 rounded-full overflow-hidden ring-2 ring-pink-500 shrink-0 shadow-sm"></div>
          <div class="min-w-0">
            <div class="flex items-center gap-1.5">
              <h1 id="header-page-title" class="font-display font-bold text-base sm:text-lg text-slate-900 dark:text-white leading-tight truncate">Início</h1>
              <span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-gradient-to-r from-purple-100 via-pink-100 to-orange-100 dark:from-purple-950 dark:via-pink-950 dark:to-orange-950 text-pink-700 dark:text-pink-300 shrink-0">Natália & Karen</span>
            </div>
            <p class="hidden sm:block text-[11px] text-slate-500 dark:text-slate-400 truncate" id="header-subtitle">DuoFin • Natália & Karen</p>
          </div>
        </div>

        <div class="flex items-center gap-1.5 sm:hidden">
          <button onclick="toggleDarkMode()" class="p-2 rounded-xl bg-pink-50 dark:bg-slate-800 text-pink-600 dark:text-pink-300" title="Tema">
            <i id="theme-icon-mobile" data-lucide="moon" class="w-4 h-4"></i>
          </button>
          <button onclick="openTransactionModal()" class="flex items-center gap-1 duofin-gradient active:scale-95 text-white text-xs font-bold px-3 py-2 rounded-xl shadow-sm shadow-pink-500/25">
            <i data-lucide="plus" class="w-4 h-4"></i>
            <span>Lançar</span>
          </button>
        </div>
      </div>

      <div class="flex items-center justify-between sm:justify-end gap-1.5 sm:gap-2">
        <select id="year-filter-select" onchange="setYearFilter(this.value)" class="bg-slate-100 dark:bg-slate-800 border border-purple-200/60 dark:border-slate-700 text-slate-800 dark:text-slate-100 text-xs font-semibold rounded-xl px-2.5 py-1.5 focus:outline-none focus:ring-2 focus:ring-purple-500" title="Ano"></select>

        <select id="month-filter-select" onchange="setMonthFilter(this.value)" class="flex-1 sm:flex-initial bg-slate-100 dark:bg-slate-800 border border-pink-200/60 dark:border-slate-700 text-slate-800 dark:text-slate-100 text-xs font-semibold rounded-xl px-2.5 py-1.5 focus:outline-none focus:ring-2 focus:ring-pink-500" title="Mês"></select>

        <select id="view-filter-select" onchange="setViewFilter(this.value)" class="bg-slate-100 dark:bg-slate-800 border border-orange-200/60 dark:border-slate-700 text-slate-800 dark:text-slate-100 text-xs font-semibold rounded-xl px-2.5 py-1.5 focus:outline-none focus:ring-2 focus:ring-orange-500" title="Visão">
          <option value="couple">Casal</option>
          <option value="p1">Natália</option>
          <option value="p2">Karen</option>
        </select>

        <button onclick="toggleDarkMode()" class="hidden sm:inline-flex p-2 rounded-xl bg-pink-50 dark:bg-slate-800 border border-pink-200/60 dark:border-slate-700 text-pink-600 dark:text-pink-300 hover:bg-pink-100 transition" title="Alternar tema">
          <i id="theme-icon" data-lucide="moon" class="w-4 h-4"></i>
        </button>

        <button onclick="openTransactionModal()" class="hidden sm:inline-flex items-center gap-1.5 duofin-gradient hover:opacity-95 text-white text-xs sm:text-sm font-semibold px-3.5 py-2 rounded-xl shadow-sm shadow-pink-500/25 transition">
          <i data-lucide="plus" class="w-4 h-4"></i>
          <span>Nova Transação</span>
        </button>
      </div>
    </div>
  </header>

  <!-- MAIN CONTENT -->
  <main id="main-content" class="flex-1 overflow-y-auto overscroll-contain max-w-7xl w-full mx-auto px-3 sm:px-6 lg:px-8 py-4"></main>

  <!-- BOTTOM NAVIGATION BAR -->
  <nav class="shrink-0 w-full bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-t border-pink-100 dark:border-slate-800 z-40 px-1.5 py-1.5 shadow-[0_-4px_16px_rgba(236,72,153,0.08)]" id="bottom-nav"></nav>

  <!-- OVERLAY DE SALVAMENTO -->
  <div id="saving-overlay" class="fixed inset-0 z-50 hidden items-center justify-center bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 px-6 py-4 rounded-2xl shadow-xl flex items-center gap-3">
      <div class="w-5 h-5 border-2 border-pink-500 border-t-transparent rounded-full animate-spin"></div>
      <span class="text-sm font-semibold text-slate-800 dark:text-slate-100">Salvando e atualizando...</span>
    </div>
  </div>

  <!-- MODAL: EDITAR DESPESA FIXA A PARTIR DE UM MÊS -->
  <div id="modal-edit-fixed" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-lg max-h-[88vh] overflow-y-auto tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800 sticky top-0 bg-white dark:bg-slate-900 z-10">
        <h3 class="font-display font-bold text-base sm:text-lg text-slate-900 dark:text-white">Editar Gasto Fixo</h3>
        <button onclick="closeModal('modal-edit-fixed')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <form onsubmit="handleUpdateFixedExpense(event)" class="p-5 space-y-3.5">
        <input type="hidden" id="edit-fix-idx" />

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">A partir de qual mês (AAAA-MM)</label>
            <input type="text" required id="edit-fix-start-month" placeholder="2027-02" pattern="\d{4}-\d{2}" class="w-full px-3 py-2 rounded-xl bg-purple-50/70 dark:bg-slate-800 border border-purple-200 dark:border-slate-700 text-sm font-bold text-purple-900 dark:text-purple-200" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor (R$)</label>
            <input type="number" step="any" min="0.01" required id="edit-fix-amount" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
        </div>

        <p class="text-[11px] text-slate-500 dark:text-slate-400 bg-slate-50 dark:bg-slate-800/70 p-2.5 rounded-xl border border-slate-200/70 dark:border-slate-700">
          Os meses anteriores a este mês continuam com a regra antiga no histórico. A partir do mês informado, passa a valer a nova configuração.
        </p>

        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Descrição</label>
          <input type="text" required id="edit-fix-desc" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Categoria</label>
            <select id="edit-fix-category" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm"></select>
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Cartão / Débito / Pix</label>
            <select id="edit-fix-source" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm"></select>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-2">
          <div>
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Divisão</label>
            <select id="edit-fix-division" class="w-full px-2 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold">
              <option value="Proporcional (60/40)">60/40</option>
              <option value="Igual (50/50)">50/50</option>
              <option value="Individual - Natália">Natália</option>
              <option value="Individual - Karen">Karen</option>
            </select>
          </div>
          <div>
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Pagador</label>
            <select id="edit-fix-paidby" class="w-full px-2 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold">
              <option value="Natália">Natália</option>
              <option value="Karen">Karen</option>
              <option value="Casal">Casal</option>
            </select>
          </div>
          <div>
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Dia do mês</label>
            <input type="number" min="1" max="31" step="1" required id="edit-fix-day" class="w-full px-2.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold" />
          </div>
        </div>

        <div class="pt-2 flex justify-end gap-2 border-t border-slate-100 dark:border-slate-800">
          <button type="button" onclick="closeModal('modal-edit-fixed')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold duofin-gradient text-white">Salvar Regra</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: EXCLUIR LANÇAMENTO -->
  <div id="modal-delete-tx" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-md tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Excluir Lançamento</h3>
        <button onclick="closeModal('modal-delete-tx')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <div class="p-5 space-y-4">
        <p id="delete-tx-summary" class="text-xs sm:text-sm text-slate-600 dark:text-slate-300"></p>
        <div class="flex flex-col gap-2">
          <button id="btn-delete-single" type="button" class="w-full py-2.5 px-4 rounded-xl bg-rose-50 hover:bg-rose-100 text-rose-700 font-bold text-xs sm:text-sm text-left flex items-center justify-between">
            <span>Excluir somente esta parcela</span>
            <span class="text-[11px] font-semibold">1 item</span>
          </button>
          <button id="btn-delete-all" type="button" class="w-full py-2.5 px-4 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs sm:text-sm text-left flex items-center justify-between shadow-sm">
            <span>Excluir lançamento inteiro (todas as parcelas)</span>
            <span id="delete-all-badge" class="text-[11px] bg-white/20 px-2 py-0.5 rounded-full">Tudo</span>
          </button>
        </div>
        <div class="flex justify-end pt-1">
          <button type="button" onclick="closeModal('modal-delete-tx')" class="px-4 py-1.5 rounded-xl text-xs font-semibold text-slate-500">Cancelar</button>
        </div>
      </div>
    </div>
  </div>

  <!-- MODAL: NOVA TRANSAÇÃO -->
  <div id="modal-transaction" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-lg max-h-[88vh] overflow-y-auto tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800 sticky top-0 bg-white dark:bg-slate-900 z-10">
        <h3 class="font-display font-bold text-base sm:text-lg text-slate-900 dark:text-white">Nova Transação</h3>
        <button onclick="closeModal('modal-transaction')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>
      <form id="form-transaction" onsubmit="handleSaveTransaction(event)" class="p-5 space-y-3.5">
        <div class="grid grid-cols-2 gap-2 p-1 bg-slate-100 dark:bg-slate-800 rounded-xl">
          <button type="button" id="btn-type-expense" onclick="setTxType('expense')" class="py-2 rounded-lg text-sm font-semibold transition bg-gradient-to-r from-pink-600 to-orange-500 text-white shadow-sm">Despesa</button>
          <button type="button" id="btn-type-income" onclick="setTxType('income')" class="py-2 rounded-lg text-sm font-semibold transition text-slate-600 dark:text-slate-300">Receita</button>
        </div>
        <input type="hidden" id="tx-type" value="expense" />

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor Total (R$)</label>
            <input type="number" step="any" min="0.01" required id="tx-amount" placeholder="0,00" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white font-semibold text-sm" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Data</label>
            <input type="date" required id="tx-date" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm" />
          </div>
        </div>

        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Descrição</label>
          <input type="text" required id="tx-desc" placeholder="Ex: Supermercado, Pix jantar, Salário..." class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Categoria / Origem</label>
            <select id="tx-category" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm"></select>
          </div>
          <div id="tx-source-wrapper">
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Cartão / Débito / Pix</label>
            <select id="tx-source" onchange="syncPaymentStatusUI()" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-sm"></select>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-2">
          <div id="tx-division-wrapper">
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Divisão</label>
            <select id="tx-division" class="w-full px-2 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold">
              <option value="Proporcional (60/40)">60/40</option>
              <option value="Igual (50/50)">50/50</option>
              <option value="Individual - Natália">Natália</option>
              <option value="Individual - Karen">Karen</option>
            </select>
          </div>
          <div>
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Pagou/Recebeu</label>
            <select id="tx-paidby" class="w-full px-2 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold">
              <option value="Natália">Natália</option>
              <option value="Karen">Karen</option>
              <option value="Casal">Casal</option>
            </select>
          </div>
          <div id="tx-installments-wrapper">
            <label class="block text-[11px] font-semibold text-slate-600 dark:text-slate-400 mb-1">Parcelas</label>
            <input type="number" min="1" max="60" step="1" value="1" id="tx-installments" class="w-full px-2.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white text-xs font-semibold" />
          </div>
        </div>

        <div id="tx-debit-pix-payment-box" class="hidden space-y-2 p-3 rounded-xl bg-teal-50/70 dark:bg-teal-950/30 border border-teal-200/70 dark:border-teal-900/40">
          <label class="flex items-center gap-2 cursor-pointer">
            <input type="checkbox" id="tx-paid" onchange="togglePaidDateInput()" class="w-4 h-4 rounded text-emerald-600" />
            <span class="text-xs font-bold text-teal-950 dark:text-teal-200">Pago (Débito / Pix)</span>
          </label>
          <div id="tx-paid-date-wrap" class="hidden">
            <label class="block text-[11px] font-semibold text-teal-900 dark:text-teal-200 mb-1">Data em que foi pago</label>
            <input type="date" id="tx-paid-date" class="w-full px-3 py-1.5 rounded-xl bg-white dark:bg-slate-800 border border-teal-200 dark:border-slate-700 text-xs font-semibold" />
          </div>
        </div>

        <div id="tx-card-payment-notice" class="hidden p-2.5 rounded-xl bg-amber-50/80 dark:bg-amber-950/30 border border-amber-200/70 dark:border-amber-900/40 text-[11px] font-medium text-amber-900 dark:text-amber-200">
          Lançamento de cartão fica como <strong>Pendente</strong> até você marcar a fatura como paga na aba <strong>Cartões</strong>.
        </div>

        <label class="flex items-center gap-2.5 p-2.5 rounded-xl bg-gradient-to-r from-purple-50/80 via-pink-50/80 to-orange-50/80 dark:from-purple-950/30 dark:via-pink-950/30 dark:to-orange-950/30 border border-pink-200/60 dark:border-pink-900/40 cursor-pointer">
          <input type="checkbox" id="tx-fixed" class="w-4 h-4 rounded text-pink-600" />
          <span class="text-xs font-semibold text-slate-800 dark:text-slate-200">Fixo mensal (projeta automaticamente todos os meses)</span>
        </label>

        <div class="pt-2 flex justify-end gap-2 border-t border-slate-100 dark:border-slate-800">
          <button type="button" onclick="closeModal('modal-transaction')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600 dark:text-slate-300 hover:bg-slate-100">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold duofin-gradient text-white shadow-sm">Salvar</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: EDITAR LANÇAMENTO -->
  <div id="modal-edit-tx" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-lg max-h-[88vh] overflow-y-auto tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800 sticky top-0 bg-white dark:bg-slate-900 z-10">
        <h3 class="font-display font-bold text-base sm:text-lg text-slate-900 dark:text-white">Editar Lançamento</h3>
        <button onclick="closeModal('modal-edit-tx')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <form onsubmit="handleUpdateTransaction(event)" class="p-5 space-y-3.5">
        <input type="hidden" id="edit-tx-type" />
        <input type="hidden" id="edit-tx-row" />

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor (R$)</label>
            <input type="number" step="any" min="0.01" required id="edit-tx-amount" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Data (DD/MM/AAAA)</label>
            <input type="text" required id="edit-tx-date" placeholder="30/11/2026" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
          </div>
        </div>

        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Descrição</label>
          <input type="text" required id="edit-tx-desc" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Categoria / Origem</label>
            <select id="edit-tx-category" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm"></select>
          </div>
          <div id="edit-tx-source-wrap">
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Cartão / Débito / Pix</label>
            <select id="edit-tx-source" onchange="syncEditPaymentStatusUI()" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm"></select>
          </div>
        </div>

        <div id="edit-tx-expense-fields" class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Divisão</label>
            <select id="edit-tx-division" class="w-full px-2.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold">
              <option value="Proporcional (60/40)">60/40</option>
              <option value="Igual (50/50)">50/50</option>
              <option value="Individual - Natália">Natália</option>
              <option value="Individual - Karen">Karen</option>
            </select>
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Pagador</label>
            <select id="edit-tx-paidby" class="w-full px-2.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold">
              <option value="Natália">Natália</option>
              <option value="Karen">Karen</option>
              <option value="Casal">Casal</option>
            </select>
          </div>
        </div>

        <div id="edit-tx-income-fields" class="hidden">
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Quem Recebeu</label>
          <select id="edit-tx-quem" class="w-full px-2.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-semibold">
            <option value="Natália">Natália</option>
            <option value="Karen">Karen</option>
            <option value="Conjunto">Conjunto</option>
          </select>
        </div>

        <div id="edit-tx-debit-pix-box" class="hidden space-y-2 p-3 rounded-xl bg-teal-50/70 dark:bg-teal-950/30 border border-teal-200/70">
          <label class="flex items-center gap-2 cursor-pointer">
            <input type="checkbox" id="edit-tx-paid" onchange="toggleEditPaidDateInput()" class="w-4 h-4 rounded text-emerald-600" />
            <span class="text-xs font-bold text-teal-950 dark:text-teal-200">Pago (Débito / Pix)</span>
          </label>
          <div id="edit-tx-paid-date-wrap" class="hidden">
            <label class="block text-[11px] font-semibold text-teal-900 dark:text-teal-200 mb-1">Data em que foi pago (DD/MM/AAAA)</label>
            <input type="text" id="edit-tx-paid-date" placeholder="30/11/2026" class="w-full px-3 py-1.5 rounded-xl bg-white dark:bg-slate-800 border border-teal-200 text-xs font-semibold" />
          </div>
        </div>

        <div class="pt-2 flex justify-end gap-2 border-t border-slate-100 dark:border-slate-800">
          <button type="button" onclick="closeModal('modal-edit-tx')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold duofin-gradient text-white">Salvar Alteração</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: INCLUIR / EDITAR CARTÃO -->
  <div id="modal-card" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-md max-h-[88vh] overflow-y-auto tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800 sticky top-0 bg-white dark:bg-slate-900 z-10">
        <h3 id="modal-card-title" class="font-display font-bold text-base sm:text-lg text-slate-900 dark:text-white">Novo Cartão</h3>
        <button onclick="closeModal('modal-card')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <form onsubmit="handleSaveCard(event)" class="p-5 space-y-3.5">
        <input type="hidden" id="card-edit-id" value="" />
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Nome / Banco</label>
            <input type="text" required id="card-name" placeholder="Ex: Nubank, Sicredi..." class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Titular</label>
            <select id="card-holder" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold">
              <option value="Natália">Natália</option>
              <option value="Karen">Karen</option>
              <option value="Casal">Casal</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-2.5">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Limite (R$)</label>
            <input type="number" step="any" min="0" required id="card-limit" value="0" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Fechamento</label>
            <input type="number" min="1" max="31" step="1" required id="card-closing" value="20" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Vencimento</label>
            <input type="number" min="1" max="31" step="1" required id="card-due" value="28" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
        </div>

        <label class="flex items-center gap-2.5 p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200/70 dark:border-slate-700 cursor-pointer">
          <input type="checkbox" id="card-next-month" class="w-4 h-4 rounded text-pink-600" />
          <span class="text-xs font-semibold text-slate-700 dark:text-slate-200">Fatura vence no mês seguinte ao fechamento</span>
        </label>

        <div class="pt-2 flex justify-end gap-2 border-t border-slate-100 dark:border-slate-800">
          <button type="button" onclick="closeModal('modal-card')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold duofin-gradient text-white">Salvar Cartão</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: NOVA META -->
  <div id="modal-goal" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-md tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Nova Meta do Casal</h3>
        <button onclick="closeModal('modal-goal')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <form onsubmit="handleSaveGoal(event)" class="p-5 space-y-3.5">
        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Nome da Meta</label>
          <input type="text" required id="goal-name" placeholder="Ex: Reserva de emergência, Viagem..." class="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm" />
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor Alvo (R$)</label>
            <input type="number" step="any" min="0.01" required id="goal-target" placeholder="2000" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Já Guardado (R$)</label>
            <input type="number" step="any" min="0" required id="goal-current" value="0" class="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-sm font-semibold" />
          </div>
        </div>
        <div class="flex justify-end gap-2 pt-2">
          <button type="button" onclick="closeModal('modal-goal')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold duofin-gradient text-white">Criar Meta</button>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: APORTAR NA META -->
  <div id="modal-contribute" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-slate-900/60 backdrop-blur-sm">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-t-2xl sm:rounded-2xl shadow-2xl w-full max-w-sm tab-fade">
      <div class="flex items-center justify-between px-5 py-3.5 border-b border-slate-100 dark:border-slate-800">
        <h3 class="font-display font-bold text-base text-slate-900 dark:text-white">Aportar na Meta</h3>
        <button onclick="closeModal('modal-contribute')" class="p-1.5 rounded-lg text-slate-400 hover:bg-slate-100"><i data-lucide="x" class="w-5 h-5"></i></button>
      </div>
      <form onsubmit="handleContributeGoal(event)" class="p-5 space-y-3.5">
        <input type="hidden" id="contrib-goal-idx" />
        <p class="text-xs text-slate-600 dark:text-slate-300">Quanto aportar em <strong id="contrib-goal-name" class="text-pink-600"></strong>?</p>
        <div>
          <label class="block text-xs font-semibold text-slate-600 dark:text-slate-400 mb-1">Valor (R$)</label>
          <input type="number" step="any" min="0.01" required id="contrib-amount" placeholder="500,00" class="w-full px-3.5 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-base font-bold" />
        </div>
        <div class="flex justify-end gap-2 pt-2">
          <button type="button" onclick="closeModal('modal-contribute')" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600">Cancelar</button>
          <button type="submit" class="px-5 py-2 rounded-xl text-xs font-bold bg-emerald-600 text-white">Confirmar</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    const INITIAL_DATA = __INITIAL_DATA_JSON__;

    const NOMES_MESES = {
      '01': 'Jan', '02': 'Fev', '03': 'Mar', '04': 'Abr',
      '05': 'Mai', '06': 'Jun', '07': 'Jul', '08': 'Ago',
      '09': 'Set', '10': 'Out', '11': 'Nov', '12': 'Dez'
    };

    function formatarMesBonito(ym) {
      if (!ym || ym === 'all') return 'Todos os meses';
      const [ano, mes] = ym.split('-');
      return `${NOMES_MESES[mes] || mes}/${ano}`;
    }

    function syncIframeHeight() {
      try {
        const parentWin = window.parent;
        if (parentWin && parentWin.document) {
          const vh = parentWin.innerHeight || window.innerHeight;
          const targetH = Math.max(520, vh - 36);
          const iframes = parentWin.document.querySelectorAll('iframe');
          iframes.forEach(fr => {
            if (fr.contentWindow === window) {
              fr.style.height = targetH + 'px';
              fr.style.maxHeight = targetH + 'px';
            }
          });
        }
      } catch (err) {}
    }
    window.addEventListener('resize', syncIframeHeight);

    const BANK_LOGOS = {
      pix: (size = 34) => `
        <svg width="${size}" height="${size}" viewBox="0 0 40 40" fill="none" class="shrink-0">
          <rect width="40" height="40" rx="10" fill="#E6FAF7"/>
          <path d="M25.6 14.4L21.4 18.6C20.6 19.4 19.4 19.4 18.6 18.6L14.4 14.4M25.6 25.6L21.4 21.4C20.6 20.6 19.4 20.6 18.6 21.4L14.4 25.6" stroke="#32BCAD" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
          <rect x="11.5" y="11.5" width="17" height="17" rx="4.5" transform="rotate(45 20 20)" stroke="#32BCAD" stroke-width="2"/>
        </svg>`,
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

    const initMonth = INITIAL_DATA.initialMonth || 'all';
    const initYear = initMonth !== 'all' && initMonth.includes('-') ? initMonth.split('-')[0] : 'all';

    const appState = {
      activeTab: INITIAL_DATA.initialTab || 'dashboard',
      yearFilter: initYear,
      monthFilter: initMonth,
      viewFilter: 'couple',
      cardHolderFilter: 'Todos',
      incomePersonFilter: 'Todos',
      onlyPixFilter: false,
      selectedCardId: INITIAL_DATA.cards[0]?.id || '',
      bankInvoiceReal: null,
      ...INITIAL_DATA
    };

    let barChartInstance = null;
    let donutChartInstance = null;

    const formatBRL = (val) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(val || 0);

    function isDebitOrPixSource(sourceLabel) {
      const s = (sourceLabel || '').toLowerCase();
      return s.includes('pix') || s.includes('débito') || s.includes('debito');
    }

    function isPixTx(tx) {
      const combo = `${tx.source || ''} ${tx.desc || ''}`.toLowerCase();
      return combo.includes('pix');
    }

    function isPaidTx(tx) {
      return Boolean(tx.isPaid);
    }

    function getCoupleShare(tx) {
      if (tx.type === 'income') {
        return tx.quemRecebeu === 'Conjunto' ? (tx.amount || 0) : 0;
      }
      const div = (tx.divisao || '').toLowerCase();
      if (div.includes('casal') || tx.pagador === 'Casal') {
        return tx.amount || 0;
      }
      const nat = tx.parteNatalia || 0;
      const kar = tx.parteKaren || 0;
      return (nat > 0 && kar > 0) ? (tx.amount || 0) : 0;
    }

    function renderCoupleAvatar() {
      const slot = document.getElementById('couple-avatar-slot');
      if (!slot) return;
      if (appState.couplePhotoB64) {
        slot.innerHTML = `<img src="data:image/jpeg;base64,${appState.couplePhotoB64}" alt="Natália e Karen" class="w-full h-full object-cover object-top" />`;
      } else {
        slot.className = "w-9 h-9 rounded-full duofin-gradient text-white text-xs font-extrabold flex items-center justify-center shrink-0 shadow-sm";
        slot.textContent = "N&K";
      }
    }

    function detectBankIcon(label, forcePix = false) {
      const s = (label || '').toLowerCase();
      if (forcePix || s.trim() === 'pix') return BANK_LOGOS.pix;
      if (s.includes('nubank')) return BANK_LOGOS.nubank;
      if (s.includes('sicredi')) return BANK_LOGOS.sicredi;
      if (s.includes('mercado pago')) return BANK_LOGOS.mercadopago;
      if (s.includes('latam')) return BANK_LOGOS.latam;
      if (s.includes('pão') || s.includes('pao')) return BANK_LOGOS.paodeacucar;
      if (s.includes('carrefour')) return BANK_LOGOS.carrefour;
      if (s.includes('pix')) return BANK_LOGOS.pix;
      return BANK_LOGOS.itau;
    }

    function getActiveReferenceMonth() {
      if (appState.monthFilter !== 'all') return appState.monthFilter;
      const yearMonths = appState.yearFilter !== 'all'
        ? appState.months.filter(m => m.startsWith(appState.yearFilter + '-'))
        : appState.months;
      return yearMonths[0] || appState.months[0] || '';
    }

    function getFilteredTransactions() {
      return appState.transactions.filter(tx => {
        if (appState.yearFilter !== 'all' && !tx.month.startsWith(appState.yearFilter + '-')) return false;
        if (appState.monthFilter !== 'all' && tx.month !== appState.monthFilter) return false;
        if (appState.onlyPixFilter && !isPixTx(tx)) return false;
        if (appState.viewFilter === 'p1') return tx.parteNatalia > 0 || tx.quemRecebeu === 'Natália' || tx.quemRecebeu === 'Conjunto';
        if (appState.viewFilter === 'p2') return tx.parteKaren > 0 || tx.quemRecebeu === 'Karen' || tx.quemRecebeu === 'Conjunto';
        return true;
      });
    }

    const NAV_ITEMS = [
      { id: 'dashboard', label: 'Início', icon: 'layout-dashboard', subtitle: 'Resumo financeiro — Natália & Karen' },
      { id: 'cards', label: 'Cartões', icon: 'credit-card', subtitle: 'Limites, fechamento e pagamento de fatura' },
      { id: 'expenses', label: 'Extrato', icon: 'receipt', subtitle: 'Despesas, Pix, status de pago e receitas' },
      { id: 'recurring', label: 'Fixos', icon: 'repeat', subtitle: 'Receitas e despesas fixas mensais' },
      { id: 'goals', label: 'Metas', icon: 'target', subtitle: 'Reservas e objetivos compartilhados' }
    ];

    function renderNavigation() {
      const bottomNav = document.getElementById('bottom-nav');
      bottomNav.innerHTML = `<div class="max-w-3xl mx-auto grid grid-cols-5 gap-1">` + NAV_ITEMS.map(item => {
        const active = appState.activeTab === item.id;
        return `
          <button onclick="switchTab('${item.id}')" class="flex flex-col items-center justify-center py-1 rounded-xl transition ${
            active
              ? 'text-pink-600 dark:text-pink-400 bg-gradient-to-r from-purple-50 via-pink-50 to-orange-50 dark:from-purple-950/50 dark:to-orange-950/40'
              : 'text-slate-500 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-100'
          }">
            <i data-lucide="${item.icon}" class="w-4 h-4 sm:w-5 sm:h-5 mb-0.5"></i>
            <span class="text-[10px] sm:text-[11px] font-bold">${item.label}</span>
          </button>`;
      }).join('') + `</div>`;

      const cur = NAV_ITEMS.find(n => n.id === appState.activeTab);
      document.getElementById('header-page-title').textContent = cur.label;
      document.getElementById('header-subtitle').textContent = cur.subtitle;

      const years = [...new Set(appState.months.map(m => m.split('-')[0]))].sort();
      const yearSel = document.getElementById('year-filter-select');
      yearSel.innerHTML = `<option value="all" ${appState.yearFilter === 'all' ? 'selected' : ''}>Todos anos</option>` +
        years.map(y => `<option value="${y}" ${appState.yearFilter === y ? 'selected' : ''}>${y}</option>`).join('');

      const monthsForYear = appState.yearFilter === 'all'
        ? appState.months
        : appState.months.filter(m => m.startsWith(appState.yearFilter + '-'));

      const monthSel = document.getElementById('month-filter-select');
      monthSel.innerHTML = `<option value="all" ${appState.monthFilter === 'all' ? 'selected' : ''}>Todos os meses</option>` +
        monthsForYear.map(m => `<option value="${m}" ${appState.monthFilter === m ? 'selected' : ''}>${formatarMesBonito(m)}</option>`).join('');
    }

    function switchTab(id) {
      appState.activeTab = id;
      renderAll();
    }

    function setYearFilter(val) {
      appState.yearFilter = val;
      if (val !== 'all' && appState.monthFilter !== 'all' && !appState.monthFilter.startsWith(val + '-')) {
        appState.monthFilter = 'all';
      }
      appState.bankInvoiceReal = null;
      renderAll();
    }

    function setMonthFilter(val) {
      appState.monthFilter = val;
      if (val !== 'all' && val.includes('-')) {
        appState.yearFilter = val.split('-')[0];
      }
      appState.bankInvoiceReal = null;
      renderAll();
    }

    function setViewFilter(val) {
      appState.viewFilter = val;
      renderAll();
    }

    function toggleOnlyPixFilter() {
      appState.onlyPixFilter = !appState.onlyPixFilter;
      renderAll();
    }

    function toggleDarkMode() {
      const isDark = document.documentElement.classList.toggle('dark');
      ['theme-icon', 'theme-icon-mobile'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.setAttribute('data-lucide', isDark ? 'sun' : 'moon');
      });
      lucide.createIcons();
      if (appState.activeTab === 'dashboard') renderDashboardCharts();
    }

    function renderTransactionRow(tx) {
      const isIncome = tx.type === 'income';
      const pixFlag = isPixTx(tx);
      const paidFlag = isPaidTx(tx);
      const canManualToggle = !isIncome && tx.rowIndex !== undefined && isDebitOrPixSource(tx.source);
      const iconFn = detectBankIcon(tx.source, pixFlag && !isIncome);
      const casalVal = !isIncome ? getCoupleShare(tx) : 0;
      const temDetalhePartes = !isIncome && ((tx.parteNatalia || 0) > 0 || (tx.parteKaren || 0) > 0 || casalVal > 0);

      const badgeColor = isIncome
        ? 'bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400'
        : tx.divisao && tx.divisao.includes('Karen')
          ? 'bg-pink-50 dark:bg-pink-950/60 text-pink-600 dark:text-pink-400'
          : tx.divisao && tx.divisao.includes('Natália')
            ? 'bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400'
            : 'bg-orange-50 dark:bg-orange-950/60 text-orange-600 dark:text-orange-400';

      const pagoLabel = paidFlag
        ? (tx.paidDate ? `✓ Pago (${tx.paidDate})` : '✓ Pago')
        : 'Pendente';

      return `
        <div class="flex items-start sm:items-center justify-between gap-2.5 px-4 sm:px-5 py-3 hover:bg-pink-50/40 dark:hover:bg-slate-800/40 transition">
          <div class="flex items-start sm:items-center gap-3 min-w-0">
            ${iconFn(34)}
            <div class="min-w-0">
              <div class="flex items-center gap-1.5 flex-wrap">
                <p class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-100 truncate">${tx.desc}</p>
                ${pixFlag ? `<span class="px-1.5 py-0.5 rounded bg-teal-50 dark:bg-teal-950 text-[10px] font-bold text-teal-700 dark:text-teal-300">Pix</span>` : ''}
                ${tx.isFixed ? `<span class="px-1.5 py-0.5 rounded bg-purple-50 dark:bg-purple-950 text-[10px] font-bold text-purple-600 dark:text-purple-300">Fixo</span>` : ''}
                ${tx.parcela && tx.parcela !== '1/1' && tx.parcela !== 'Recorrente' ? `<span class="px-1.5 py-0.5 rounded bg-orange-50 dark:bg-orange-950 text-[10px] font-bold text-orange-600 dark:text-orange-300">${tx.parcela}</span>` : ''}
              </div>
              <div class="flex items-center gap-1.5 text-[11px] text-slate-500 dark:text-slate-400 mt-0.5 flex-wrap">
                <span class="font-medium text-slate-600 dark:text-slate-300">${tx.source}</span>
                <span>•</span>
                <span>${tx.date}</span>
                <span>•</span>
                <span>${tx.category}</span>
              </div>
              ${temDetalhePartes ? `
                <div class="flex items-center gap-2 text-[10px] font-semibold mt-1 flex-wrap text-slate-600 dark:text-slate-300">
                  <span class="px-1.5 py-0.5 rounded bg-purple-50 dark:bg-purple-950/60 text-purple-700 dark:text-purple-300">Natália: ${formatBRL(tx.parteNatalia || 0)}</span>
                  <span class="px-1.5 py-0.5 rounded bg-pink-50 dark:bg-pink-950/60 text-pink-700 dark:text-pink-300">Karen: ${formatBRL(tx.parteKaren || 0)}</span>
                  <span class="px-1.5 py-0.5 rounded bg-orange-50 dark:bg-orange-950/60 text-orange-700 dark:text-orange-300">Casal: ${formatBRL(casalVal)}</span>
                </div>
              ` : ''}
            </div>
          </div>

          <div class="flex items-center gap-1.5 shrink-0">
            ${!isIncome ? (
              canManualToggle
                ? `<button onclick="togglePaidRow(${tx.rowIndex}, ${!paidFlag})" class="px-2 py-1 rounded-lg text-[10px] font-bold border transition ${
                    paidFlag
                      ? 'bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-950/60 dark:text-emerald-300'
                      : 'bg-amber-50 text-amber-700 border-amber-200 dark:bg-amber-950/60 dark:text-amber-300'
                  }" title="Alternar pago / data de pagamento">${pagoLabel}</button>`
                : `<span class="px-2 py-1 rounded-lg text-[10px] font-bold border ${
                    paidFlag
                      ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                      : 'bg-amber-50 text-amber-700 border-amber-200'
                  }">${pagoLabel}</span>`
            ) : ''}

            <div class="text-right mx-1">
              <span class="block text-[9px] font-bold uppercase text-slate-400">Total</span>
              <p class="font-display font-bold text-xs sm:text-sm ${isIncome ? 'text-emerald-600 dark:text-emerald-400' : 'text-slate-900 dark:text-white'}">
                ${isIncome ? '+' : '-'} ${formatBRL(tx.amount)}
              </p>
              <span class="inline-block text-[10px] font-semibold px-2 py-0.5 rounded-full mt-0.5 ${badgeColor}">
                ${isIncome ? (tx.quemRecebeu || 'Receita') : (tx.divisao || 'Casal')}
              </span>
            </div>

            ${tx.rowIndex !== undefined ? `
              <button onclick="openEditTransactionModal('${tx.type}', ${tx.rowIndex})" class="p-1.5 rounded-lg text-slate-400 hover:text-pink-600 hover:bg-pink-50 transition" title="Editar">
                <i data-lucide="pencil" class="w-4 h-4"></i>
              </button>
              <button onclick="requestDeleteRow('${tx.type}', ${tx.rowIndex})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500 hover:bg-rose-50 transition" title="Excluir">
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
      const paidExpense = expenses.filter(isPaidTx).reduce((s, t) => s + t.amount, 0);
      const pendingExpense = totalExpense - paidExpense;
      const pixTotal = expenses.filter(isPixTx).reduce((s, t) => s + t.amount, 0);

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

      const sharedExpenses = expenses.filter(e => {
        const div = (e.divisao || '').toLowerCase();
        const isShared = div.includes('60/40') || div.includes('50/50') || div.includes('proporcional') || div.includes('igual');
        return isShared && (e.pagador === 'Natália' || e.pagador === 'Karen');
      });

      const natPaidForKar = sharedExpenses
        .filter(e => e.pagador === 'Natália')
        .reduce((s, e) => s + (e.parteKaren || 0), 0);

      const karPaidForNat = sharedExpenses
        .filter(e => e.pagador === 'Karen')
        .reduce((s, e) => s + (e.parteNatalia || 0), 0);

      const netSettlement = Number((karPaidForNat - natPaidForKar).toFixed(2));

      let acertoHtml = `<span class="text-emerald-600 dark:text-emerald-400 font-semibold">Tudo empatado (R$ 0,00) neste período!</span>`;
      if (netSettlement > 0.01) {
        acertoHtml = `<strong>Karen</strong> deve <strong class="text-pink-600 dark:text-pink-400">${formatBRL(netSettlement)}</strong> para <strong>Natália</strong>`;
      } else if (netSettlement < -0.01) {
        acertoHtml = `<strong>Natália</strong> deve <strong class="text-purple-600 dark:text-purple-400">${formatBRL(Math.abs(netSettlement))}</strong> para <strong>Karen</strong>`;
      }

      const recentTxs = [...txs].slice(-8).reverse();

      return `
        <div class="space-y-4 tab-fade">
          <div class="duofin-soft-banner rounded-2xl p-3.5 border border-pink-200/70 dark:border-slate-800 flex flex-wrap items-center justify-between gap-2">
            <div class="flex flex-wrap items-center gap-3 text-xs">
              <span class="font-bold text-emerald-700 dark:text-emerald-300">✓ Pago: ${formatBRL(paidExpense)}</span>
              <span class="font-bold text-orange-600 dark:text-orange-300">• Pendente: ${formatBRL(pendingExpense)}</span>
              <span class="font-bold text-teal-700 dark:text-teal-300">• Pix: ${formatBRL(pixTotal)}</span>
            </div>
            <button onclick="toggleOnlyPixFilter()" class="px-2.5 py-1 rounded-xl text-[11px] font-bold transition ${
              appState.onlyPixFilter ? 'bg-teal-600 text-white' : 'bg-white dark:bg-slate-800 text-teal-700 dark:text-teal-300 border border-teal-200'
            }">
              ${appState.onlyPixFilter ? 'Filtro Pix: ATIVO' : 'Filtrar só Pix'}
            </button>
          </div>

          <div class="grid grid-cols-2 xl:grid-cols-4 gap-3">
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-purple-100 dark:border-slate-800 shadow-sm">
              <span class="text-[11px] font-semibold text-purple-600 uppercase">Saldo</span>
              <p class="font-display text-lg sm:text-2xl font-extrabold text-slate-900 dark:text-white mt-1">${formatBRL(netBalance)}</p>
              <p class="text-[11px] text-slate-400 mt-0.5">Receitas − Despesas</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-emerald-100 dark:border-slate-800 shadow-sm cursor-pointer" onclick="switchTab('expenses')">
              <span class="text-[11px] font-semibold text-emerald-600 uppercase">Receitas</span>
              <p class="font-display text-lg sm:text-2xl font-extrabold text-emerald-600 dark:text-emerald-400 mt-1">${formatBRL(totalIncome)}</p>
              <p class="text-[11px] text-emerald-600 font-semibold mt-0.5">${incomes.length} entrada(s) &rarr;</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-pink-100 dark:border-slate-800 shadow-sm">
              <span class="text-[11px] font-semibold text-pink-600 uppercase">Despesas</span>
              <p class="font-display text-lg sm:text-2xl font-extrabold text-pink-600 dark:text-pink-400 mt-1">${formatBRL(totalExpense)}</p>
              <p class="text-[11px] text-slate-400 mt-0.5">${expenses.length} lançamento(s)</p>
            </div>

            <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-orange-100 dark:border-slate-800 shadow-sm cursor-pointer" onclick="switchTab('goals')">
              <span class="text-[11px] font-semibold text-orange-600 uppercase">Metas</span>
              <p class="font-display text-lg sm:text-2xl font-extrabold text-slate-900 dark:text-white mt-1">${formatBRL(appState.totalSavedGoals)}</p>
              <p class="text-[11px] text-orange-600 font-semibold mt-0.5">Ver metas &rarr;</p>
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-800 shadow-sm">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
              <div class="p-3.5 rounded-xl bg-purple-50/70 dark:bg-purple-950/30 border border-purple-100 dark:border-purple-900/40">
                <span class="text-[11px] font-bold text-purple-700 dark:text-purple-300 uppercase">Balanço — Natália</span>
                <p class="font-display font-extrabold text-lg text-slate-900 dark:text-white mt-0.5">${formatBRL(balNat)}</p>
                <p class="text-[11px] text-slate-500 mt-0.5">Rec: ${formatBRL(recNat)} • Desp: ${formatBRL(despNat)}</p>
              </div>

              <div class="p-3.5 rounded-xl bg-pink-50/70 dark:bg-pink-950/30 border border-pink-100 dark:border-pink-900/40">
                <span class="text-[11px] font-bold text-pink-700 dark:text-pink-300 uppercase">Balanço — Karen</span>
                <p class="font-display font-extrabold text-lg text-slate-900 dark:text-white mt-0.5">${formatBRL(balKar)}</p>
                <p class="text-[11px] text-slate-500 mt-0.5">Rec: ${formatBRL(recKar)} • Desp: ${formatBRL(despKar)}</p>
              </div>

              <div class="p-3.5 rounded-xl bg-orange-50/60 dark:bg-slate-800/70 border border-orange-100 dark:border-slate-700">
                <span class="text-[11px] font-bold text-orange-600 dark:text-orange-300 uppercase">Acerto do Período</span>
                <p class="text-xs sm:text-sm text-slate-800 dark:text-slate-100 mt-1.5">${acertoHtml}</p>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-1 lg:grid-cols-12 gap-4">
            <div class="lg:col-span-7 bg-white dark:bg-slate-900 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white mb-2">Despesas por Cartão / Meio / Pix</h3>
              <div class="h-56 relative"><canvas id="chart-bar-sources"></canvas></div>
            </div>

            <div class="lg:col-span-5 bg-white dark:bg-slate-900 rounded-2xl p-4 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white mb-2">Gastos por Categoria</h3>
              <div class="h-56 relative"><canvas id="chart-donut-categories"></canvas></div>
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-4 sm:px-5 py-3.5 border-b border-slate-100 dark:border-slate-800">
              <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Últimos Lançamentos</h3>
              <button onclick="switchTab('expenses')" class="text-xs font-semibold text-pink-600 dark:text-pink-400 hover:underline">Ver tudo &rarr;</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${recentTxs.length === 0 ? `<p class="p-6 text-center text-xs text-slate-400">Nenhum lançamento encontrado.</p>` : recentTxs.map(renderTransactionRow).join('')}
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
              backgroundColor: ['#7C3AED', '#EC4899', '#F97316', '#32BCAD', '#1F7A36'],
              borderRadius: 8
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false }, tooltip: { callbacks: { label: (c) => formatBRL(c.raw) } } },
            scales: {
              x: { grid: { display: false }, ticks: { color: textColor, font: { size: 10 } } },
              y: { grid: { color: gridColor }, ticks: { color: textColor, font: { size: 10 }, callback: (v) => 'R$ ' + v } }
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
              backgroundColor: ['#7C3AED', '#EC4899', '#F97316', '#A855F7', '#F43F5E', '#FB923C', '#32BCAD'],
              borderWidth: 0
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
              legend: { position: 'bottom', labels: { color: textColor, boxWidth: 10, font: { size: 10 } } },
              tooltip: { callbacks: { label: (c) => `${c.label}: ${formatBRL(c.raw)}` } }
            }
          }
        });
      }
    }

    function openNewCardModal() {
      document.getElementById('modal-card-title').textContent = 'Novo Cartão';
      document.getElementById('card-edit-id').value = '';
      document.getElementById('card-name').value = '';
      document.getElementById('card-holder').value = 'Natália';
      document.getElementById('card-limit').value = 0;
      document.getElementById('card-closing').value = 20;
      document.getElementById('card-due').value = 28;
      document.getElementById('card-next-month').checked = false;
      openModal('modal-card');
    }

    function openEditCardModal(cardId) {
      const c = appState.cards.find(item => item.id === cardId);
      if (!c) return;
      document.getElementById('modal-card-title').textContent = `Editar — ${c.label}`;
      document.getElementById('card-edit-id').value = c.id;
      document.getElementById('card-name').value = c.name;
      document.getElementById('card-holder').value = c.holder;
      document.getElementById('card-limit').value = c.limit || 0;
      document.getElementById('card-closing').value = c.closingDay;
      document.getElementById('card-due').value = c.dueDay;
      document.getElementById('card-next-month').checked = Boolean(c.nextMonth);
      openModal('modal-card');
    }

    function handleSaveCard(e) {
      e.preventDefault();
      const editId = document.getElementById('card-edit-id').value;
      sendActionToStreamlit({
        action: editId ? 'update_card' : 'add_card',
        cardId: editId,
        name: document.getElementById('card-name').value.trim(),
        holder: document.getElementById('card-holder').value,
        limit: parseFloat(document.getElementById('card-limit').value) || 0,
        closingDay: parseInt(document.getElementById('card-closing').value, 10) || 20,
        dueDay: parseInt(document.getElementById('card-due').value, 10) || 28,
        nextMonth: document.getElementById('card-next-month').checked
      });
    }

    function deleteCard(cardId) {
      sendActionToStreamlit({ action: 'delete_card', cardId });
    }

    function payCardInvoice(cardLabel, monthRef, markAsPaid = true) {
      sendActionToStreamlit({
        action: 'pay_card_invoice',
        cardLabel,
        month: monthRef || '',
        isPaid: markAsPaid
      });
    }

    function renderCards() {
      const holders = ['Todos', ...new Set(appState.cards.map(c => c.holder))];
      const visibleCards = appState.cards.filter(c => appState.cardHolderFilter === 'Todos' || c.holder === appState.cardHolderFilter);
      const selectedCard = appState.cards.find(c => c.id === appState.selectedCardId) || visibleCards[0] || appState.cards[0];

      const monthFilter = getActiveReferenceMonth();
      const cardTxs = selectedCard
        ? appState.transactions.filter(t => t.type === 'expense' && t.source === selectedCard.label && (!monthFilter || t.month === monthFilter))
        : [];
      const calcTotal = cardTxs.reduce((s, t) => s + t.amount, 0);
      const allCardPaid = cardTxs.length > 0 && cardTxs.every(isPaidTx);
      const realVal = appState.bankInvoiceReal !== null ? appState.bankInvoiceReal : calcTotal;
      const diff = Number((realVal - calcTotal).toFixed(2));

      return `
        <div class="space-y-4 tab-fade">
          <div class="bg-white dark:bg-slate-900 rounded-2xl p-3.5 border border-pink-100 dark:border-slate-800 shadow-sm flex flex-wrap items-center justify-between gap-2">
            <div class="flex flex-wrap items-center gap-1.5">
              <span class="text-xs font-bold uppercase text-pink-600 mr-1">Titular:</span>
              ${holders.map(h => `
                <button onclick="setCardHolderFilter('${h}')" class="px-3 py-1 rounded-xl text-xs font-semibold transition ${
                  appState.cardHolderFilter === h
                    ? 'duofin-gradient text-white shadow-sm'
                    : 'bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300'
                }">${h}</button>
              `).join('')}
            </div>

            <button onclick="openNewCardModal()" class="px-3 py-1.5 rounded-xl duofin-gradient text-white text-xs font-bold">+ Incluir Cartão</button>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-3.5">
            ${visibleCards.map(card => {
              const isSel = selectedCard && card.id === selectedCard.id;
              const cTxs = appState.transactions.filter(t => t.type === 'expense' && t.source === card.label && (!monthFilter || t.month === monthFilter));
              const sumCard = cTxs.reduce((s, t) => s + t.amount, 0);
              const fatPaga = cTxs.length > 0 && cTxs.every(isPaidTx);
              const lim = parseFloat(card.limit || 0);
              const pctLim = lim > 0 ? Math.min(100, Math.round((sumCard / lim) * 100)) : 0;
              const dispLim = lim > 0 ? Math.max(0, lim - sumCard) : 0;
              const bLogo = detectBankIcon(card.name)(26);
              const nLogo = card.network === 'visa' ? NETWORK_LOGOS.visa(18) : NETWORK_LOGOS.mastercard(20);

              return `
                <div class="rounded-2xl p-4 text-white card-sheen transition ${
                  isSel ? 'ring-4 ring-pink-500/60 shadow-xl' : 'opacity-95 shadow-md'
                }" style="background: ${card.gradient};">
                  <div onclick="selectCard('${card.id}')" class="cursor-pointer">
                    <div class="flex items-center justify-between mb-3">
                      <div class="flex items-center gap-2">
                        ${bLogo}
                        <div>
                          <span class="font-display font-bold text-sm block leading-tight">${card.name}</span>
                          <span class="text-[11px] text-white/80">${card.holder}</span>
                        </div>
                      </div>
                      ${nLogo}
                    </div>
                    <div class="flex items-center justify-between my-2.5">
                      <div class="flex items-center gap-2">${CHIP_SVG}${CONTACTLESS_SVG}</div>
                      <span class="text-[11px] font-medium bg-white/15 px-2 py-0.5 rounded-full">Fecha ${card.closingDay} • Vence ${card.dueDay}</span>
                    </div>
                    <div class="flex items-end justify-between mt-2">
                      <div>
                        <span class="block text-[10px] uppercase text-white/75">Fatura ${formatarMesBonito(monthFilter)}</span>
                        <span class="font-display font-extrabold text-base sm:text-lg">${formatBRL(sumCard)}</span>
                      </div>
                      <span class="text-xs font-bold px-2 py-0.5 rounded-full ${fatPaga ? 'bg-emerald-400/30 text-white' : 'bg-black/25 text-amber-200'}">
                        ${cTxs.length === 0 ? 'Sem fatura' : (fatPaga ? '✓ Fatura Paga' : 'Fatura Pendente')}
                      </span>
                    </div>

                    ${lim > 0 ? `
                      <div class="mt-3 pt-2.5 border-t border-white/15">
                        <div class="flex justify-between text-[11px] font-semibold mb-1">
                          <span>Disp: ${formatBRL(dispLim)}</span>
                          <span>Limite: ${formatBRL(lim)} (${pctLim}%)</span>
                        </div>
                        <div class="w-full h-2 bg-black/25 rounded-full overflow-hidden">
                          <div class="h-full ${pctLim >= 90 ? 'bg-amber-300' : 'bg-white'} rounded-full" style="width:${pctLim}%"></div>
                        </div>
                      </div>
                    ` : `
                      <div class="mt-3 pt-2 border-t border-white/15 text-[11px] text-white/75">
                        Limite não configurado (clique em Editar)
                      </div>
                    `}
                  </div>

                  <div class="mt-3 pt-2 border-t border-white/15 flex items-center justify-end gap-2">
                    <button onclick="openEditCardModal('${card.id}')" class="px-2.5 py-1 rounded-lg bg-white/15 hover:bg-white/25 text-[11px] font-bold">Editar</button>
                    <button onclick="deleteCard('${card.id}')" class="px-2.5 py-1 rounded-lg bg-black/25 hover:bg-black/40 text-[11px] font-bold">Excluir</button>
                  </div>
                </div>
              `;
            }).join('')}
          </div>

          ${selectedCard ? `
            <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
              <div class="p-4 border-b border-slate-100 dark:border-slate-800 flex flex-wrap items-center justify-between gap-3">
                <div>
                  <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Fatura — ${selectedCard.label}</h3>
                  <p class="text-xs text-slate-500">Fechamento dia ${selectedCard.closingDay} • Vencimento dia ${selectedCard.dueDay} • Mês: ${formatarMesBonito(monthFilter)}</p>
                </div>
                <div class="flex flex-wrap items-center gap-2">
                  ${cardTxs.length > 0 ? `
                    <button onclick="payCardInvoice('${selectedCard.label.replace(/'/g, "\\'")}', '${monthFilter}', ${!allCardPaid})" class="px-3 py-1.5 rounded-xl text-xs font-bold transition ${
                      allCardPaid
                        ? 'bg-amber-100 text-amber-800 hover:bg-amber-200'
                        : 'bg-emerald-600 text-white hover:bg-emerald-700'
                    }">
                      ${allCardPaid ? 'Reabrir Fatura (Pendente)' : '✓ Marcar Fatura como Paga'}
                    </button>
                  ` : ''}
                  <label class="text-xs font-semibold text-slate-500">Real (R$):</label>
                  <input type="number" step="any" value="${realVal.toFixed(2)}" onchange="setBankInvoiceReal(this.value)" class="w-28 px-2.5 py-1.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 text-xs font-bold" />
                </div>
              </div>

              <div class="grid grid-cols-3 gap-2 p-4 bg-slate-50/70 dark:bg-slate-800/30 border-b border-slate-100 dark:border-slate-800">
                <div>
                  <span class="text-[10px] font-semibold text-slate-500 uppercase">Calculado</span>
                  <p class="font-display font-extrabold text-sm sm:text-lg text-slate-900 dark:text-white">${formatBRL(calcTotal)}</p>
                </div>
                <div>
                  <span class="text-[10px] font-semibold text-slate-500 uppercase">Informado</span>
                  <p class="font-display font-extrabold text-sm sm:text-lg text-pink-600">${formatBRL(realVal)}</p>
                </div>
                <div>
                  <span class="text-[10px] font-semibold text-slate-500 uppercase">Diferença</span>
                  <p class="font-display font-extrabold text-sm sm:text-lg ${Math.abs(diff) < 0.01 ? 'text-emerald-600' : 'text-orange-600'}">${formatBRL(diff)}</p>
                </div>
              </div>

              <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
                ${cardTxs.length === 0 ? `<p class="p-6 text-center text-xs text-slate-400">Nenhum lançamento para este cartão no período.</p>` : cardTxs.map(renderTransactionRow).join('')}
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

    function setIncomePersonFilter(p) {
      appState.incomePersonFilter = p;
      renderAll();
    }

    function renderExpenses() {
      const filteredBase = getFilteredTransactions();
      const expensesOnly = filteredBase.filter(t => t.type === 'expense');
      const totalExpenseAll = expensesOnly.reduce((s, t) => s + t.amount, 0);
      const totalNatPart = expensesOnly.reduce((s, t) => s + (t.parteNatalia || 0), 0);
      const totalKarPart = expensesOnly.reduce((s, t) => s + (t.parteKaren || 0), 0);
      const totalCasalShare = expensesOnly.reduce((s, t) => s + getCoupleShare(t), 0);

      const allIncomes = filteredBase.filter(t => t.type === 'income');
      const incomesFiltered = allIncomes.filter(r =>
        appState.incomePersonFilter === 'Todos' || r.quemRecebeu === appState.incomePersonFilter
      );
      const totalIncomeFiltered = incomesFiltered.reduce((s, r) => s + r.amount, 0);
      const allTxs = [...filteredBase].reverse();

      return `
        <div class="space-y-5 tab-fade">
          <div class="grid grid-cols-2 lg:grid-cols-4 gap-3">
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-3.5 border border-slate-200/80 dark:border-slate-800 shadow-sm">
              <span class="text-[10px] font-bold uppercase text-slate-500">Valor Total (Despesas)</span>
              <p class="font-display font-extrabold text-base sm:text-lg text-slate-900 dark:text-white mt-0.5">${formatBRL(totalExpenseAll)}</p>
            </div>
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-3.5 border border-purple-100 dark:border-slate-800 shadow-sm">
              <span class="text-[10px] font-bold uppercase text-purple-600">Minha Parte (Natália)</span>
              <p class="font-display font-extrabold text-base sm:text-lg text-purple-700 dark:text-purple-300 mt-0.5">${formatBRL(totalNatPart)}</p>
            </div>
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-3.5 border border-pink-100 dark:border-slate-800 shadow-sm">
              <span class="text-[10px] font-bold uppercase text-pink-600">Parte da Karen</span>
              <p class="font-display font-extrabold text-base sm:text-lg text-pink-600 dark:text-pink-400 mt-0.5">${formatBRL(totalKarPart)}</p>
            </div>
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-3.5 border border-orange-100 dark:border-slate-800 shadow-sm">
              <span class="text-[10px] font-bold uppercase text-orange-600">No Casal (Compartilhado)</span>
              <p class="font-display font-extrabold text-base sm:text-lg text-orange-600 dark:text-orange-400 mt-0.5">${formatBRL(totalCasalShare)}</p>
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-emerald-200/80 dark:border-emerald-900/50 shadow-sm overflow-hidden">
            <div class="p-4 border-b border-emerald-100 dark:border-emerald-900/40 bg-emerald-50/40 dark:bg-emerald-950/20 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Todas as Receitas (${formatBRL(totalIncomeFiltered)})</h3>
                <p class="text-xs text-slate-500">Pontuais + receitas fixas/salários • ${incomesFiltered.length} entrada(s)</p>
              </div>
              <div class="flex flex-wrap items-center gap-1.5">
                ${['Todos', 'Natália', 'Karen', 'Conjunto'].map(p => `
                  <button onclick="setIncomePersonFilter('${p}')" class="px-2.5 py-1 rounded-xl text-xs font-semibold transition ${
                    appState.incomePersonFilter === p
                      ? 'bg-emerald-600 text-white shadow-sm'
                      : 'bg-white dark:bg-slate-800 text-slate-600 dark:text-slate-300 border border-slate-200 dark:border-slate-700'
                  }">${p}</button>
                `).join('')}
                <button onclick="openTransactionModal('income')" class="px-3 py-1 rounded-xl bg-emerald-700 text-white text-xs font-bold">+ Receita</button>
              </div>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${incomesFiltered.length === 0 ? `<p class="p-5 text-center text-xs text-slate-400">Nenhuma receita encontrada para o filtro selecionado.</p>` : [...incomesFiltered].reverse().map(renderTransactionRow).join('')}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 px-4 sm:px-5 py-3.5 border-b border-slate-100 dark:border-slate-800">
              <div>
                <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Extrato Completo</h3>
                <p class="text-xs text-slate-500">${allTxs.length} registro(s) • Valor total + partes da Natália, Karen e Casal</p>
              </div>
              <div class="flex items-center gap-2">
                <button onclick="toggleOnlyPixFilter()" class="px-2.5 py-1.5 rounded-xl text-xs font-bold transition ${
                  appState.onlyPixFilter ? 'bg-teal-600 text-white' : 'bg-teal-50 text-teal-700 border border-teal-200'
                }">
                  ${appState.onlyPixFilter ? 'Pix: ATIVO' : 'Só Pix'}
                </button>
                <button onclick="openTransactionModal('expense')" class="px-3 py-1.5 rounded-xl duofin-gradient text-white text-xs font-bold">+ Lançar</button>
              </div>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${allTxs.length === 0 ? `<p class="p-6 text-center text-xs text-slate-400">Nenhum lançamento encontrado.</p>` : allTxs.map(renderTransactionRow).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function openEditFixedModal(idx) {
      const r = appState.recurring[idx];
      if (!r) return;
      const defaultStart = getActiveReferenceMonth() || r.inicio_mes || new Date().toISOString().slice(0, 7);
      document.getElementById('edit-fix-idx').value = idx;
      document.getElementById('edit-fix-start-month').value = defaultStart;
      document.getElementById('edit-fix-amount').value = r.valor;
      document.getElementById('edit-fix-desc').value = r.descricao;
      document.getElementById('edit-fix-day').value = r.dia_mes || 10;

      const catSel = document.getElementById('edit-fix-category');
      catSel.innerHTML = appState.categories.map(c => `<option value="${c}" ${c === r.categoria ? 'selected' : ''}>${c}</option>`).join('');

      const srcSel = document.getElementById('edit-fix-source');
      const srcList = [...new Set([...appState.cards.map(c => c.label), 'Pix', r.meio].filter(Boolean))];
      srcSel.innerHTML = srcList.map(s => `<option value="${s}" ${s === r.meio ? 'selected' : ''}>${s}</option>`).join('');

      document.getElementById('edit-fix-division').value = r.divisao || 'Proporcional (60/40)';
      document.getElementById('edit-fix-paidby').value = r.pagador || 'Natália';
      openModal('modal-edit-fixed');
    }

    function handleUpdateFixedExpense(e) {
      e.preventDefault();
      sendActionToStreamlit({
        action: 'update_fixed_expense',
        idx: parseInt(document.getElementById('edit-fix-idx').value, 10),
        startMonth: document.getElementById('edit-fix-start-month').value.trim(),
        amount: parseFloat(document.getElementById('edit-fix-amount').value) || 0,
        desc: document.getElementById('edit-fix-desc').value.trim(),
        category: document.getElementById('edit-fix-category').value,
        source: document.getElementById('edit-fix-source').value,
        division: document.getElementById('edit-fix-division').value,
        paidBy: document.getElementById('edit-fix-paidby').value,
        dayOfMonth: parseInt(document.getElementById('edit-fix-day').value, 10) || 10
      });
    }

    function renderRecurring() {
      const mesRef = getActiveReferenceMonth();
      const paidMap = (appState.paidFixedByMonth && appState.paidFixedByMonth[mesRef]) || {};

      return `
        <div class="space-y-4 tab-fade">
          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-4 py-3.5 border-b border-slate-100 dark:border-slate-800">
              <div>
                <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Receitas Fixas (Salários)</h3>
                <p class="text-[11px] text-slate-500">Projetadas automaticamente em todos os meses</p>
              </div>
              <button onclick="openTransactionModal('income')" class="px-3 py-1.5 rounded-xl bg-emerald-600 text-white text-xs font-bold">+ Receita Fixa</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${appState.fixedIncomes.length === 0 ? `<p class="p-6 text-center text-xs text-slate-400">Nenhuma receita fixa cadastrada.</p>` : appState.fixedIncomes.map((r, idx) => `
                <div class="flex items-center justify-between px-4 py-3">
                  <div>
                    <p class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-100">${r.descricao} <span class="text-xs font-normal text-slate-400">(Dia ${r.dia_mes})</span></p>
                    <p class="text-[11px] text-slate-500">${r.origem} • <strong>${r.quem_recebeu}</strong></p>
                  </div>
                  <div class="flex items-center gap-2">
                    <span class="font-display font-bold text-xs sm:text-sm text-emerald-600">+ ${formatBRL(r.valor)}</span>
                    <button onclick="deleteFixedIncome(${idx})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
                  </div>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-sm overflow-hidden">
            <div class="flex items-center justify-between px-4 py-3.5 border-b border-slate-100 dark:border-slate-800">
              <div>
                <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Despesas Fixas Mensais (${formatarMesBonito(mesRef)})</h3>
                <p class="text-[11px] text-slate-500">Edite uma regra a partir de um mês mantendo o histórico anterior intacto</p>
              </div>
              <button onclick="openTransactionModal('expense')" class="px-3 py-1.5 rounded-xl duofin-gradient text-white text-xs font-bold">+ Despesa Fixa</button>
            </div>
            <div class="divide-y divide-slate-100 dark:divide-slate-800/80">
              ${appState.recurring.length === 0 ? `<p class="p-6 text-center text-xs text-slate-400">Nenhuma despesa fixa cadastrada.</p>` : appState.recurring.map((r, idx) => {
                const chaveFix = `${r.descricao}|${r.meio}`;
                const estaPago = Boolean(paidMap[chaveFix]);
                const podeMarcar = isDebitOrPixSource(r.meio);
                const ehPix = `${r.meio} ${r.descricao}`.toLowerCase().includes('pix');
                const vigTxt = r.inicio_mes
                  ? (r.fim_mes ? `${r.inicio_mes} até ${r.fim_mes}` : `A partir de ${r.inicio_mes}`)
                  : 'Todo o histórico';
                return `
                  <div class="flex items-center justify-between gap-2 px-4 py-3">
                    <div class="flex items-center gap-2.5 min-w-0">
                      ${podeMarcar
                        ? `<button onclick="toggleFixedPaid('${mesRef}', '${encodeURIComponent(chaveFix)}', ${!estaPago})" class="px-2 py-1 rounded-lg text-[10px] font-bold border shrink-0 ${
                            estaPago
                              ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                              : 'bg-orange-50 text-orange-700 border-orange-200'
                          }">${estaPago ? '✓ Pago' : 'Pendente'}</button>`
                        : `<span class="px-2 py-1 rounded-lg text-[10px] font-bold border shrink-0 bg-amber-50 text-amber-800 border-amber-200">Fatura</span>`
                      }
                      <div class="min-w-0">
                        <div class="flex items-center gap-1.5 flex-wrap">
                          <p class="text-xs sm:text-sm font-semibold text-slate-800 dark:text-slate-100 truncate">${r.descricao} <span class="text-xs font-normal text-slate-400">(Dia ${r.dia_mes})</span></p>
                          ${ehPix ? `<span class="px-1.5 py-0.5 rounded bg-teal-50 text-[10px] font-bold text-teal-700">Pix</span>` : ''}
                          <span class="px-1.5 py-0.5 rounded bg-purple-50 text-[10px] font-semibold text-purple-700">${vigTxt}</span>
                        </div>
                        <p class="text-[11px] text-slate-500">${r.categoria} • ${r.divisao} • ${r.meio}</p>
                      </div>
                    </div>
                    <div class="flex items-center gap-1.5 shrink-0">
                      <span class="font-display font-bold text-xs sm:text-sm text-slate-900 dark:text-white mr-1">- ${formatBRL(r.valor)}</span>
                      <button onclick="openEditFixedModal(${idx})" class="p-1.5 rounded-lg text-slate-400 hover:text-pink-600 hover:bg-pink-50" title="Editar regra a partir de um mês"><i data-lucide="pencil" class="w-4 h-4"></i></button>
                      <button onclick="deleteFixedExpense(${idx})" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-500" title="Excluir"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
                    </div>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function renderGoals() {
      return `
        <div class="space-y-4 tab-fade">
          <div class="flex justify-between items-center">
            <div>
              <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">Reservas & Metas do Casal</h3>
              <p class="text-xs text-slate-500">Objetivos compartilhados</p>
            </div>
            <button onclick="openModal('modal-goal')" class="px-3 py-1.5 rounded-xl duofin-gradient text-white text-xs font-bold">+ Nova Meta</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            ${appState.goals.length === 0 ? `<p class="text-xs text-slate-400">Nenhuma meta cadastrada ainda.</p>` : appState.goals.map((g, idx) => {
              const alvo = Math.max(g.alvo || 1, 0.01);
              const guard = g.guardado || 0;
              const pct = Math.min(100, Math.round((guard / alvo) * 100));
              return `
                <div class="bg-white dark:bg-slate-900 rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 shadow-sm space-y-3">
                  <div class="flex items-center justify-between">
                    <h3 class="font-display font-bold text-sm sm:text-base text-slate-900 dark:text-white">${g.nome}</h3>
                    <button onclick="openContributeModal(${idx}, '${g.nome.replace(/'/g, "\\'")}')" class="px-3 py-1 rounded-xl bg-emerald-50 text-emerald-700 text-xs font-bold">+ Aportar</button>
                  </div>
                  <div class="flex justify-between text-xs sm:text-sm font-bold">
                    <span>${formatBRL(guard)}</span>
                    <span class="text-slate-400">Alvo: ${formatBRL(alvo)} (${pct}%)</span>
                  </div>
                  <div class="w-full h-2.5 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                    <div class="h-full duofin-gradient rounded-full" style="width:${pct}%"></div>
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

    function togglePaidDateInput() {
      const isPaid = document.getElementById('tx-paid').checked;
      const wrap = document.getElementById('tx-paid-date-wrap');
      const dtInput = document.getElementById('tx-paid-date');
      if (isPaid) {
        wrap.classList.remove('hidden');
        if (!dtInput.value) dtInput.value = document.getElementById('tx-date').value || new Date().toISOString().slice(0, 10);
      } else {
        wrap.classList.add('hidden');
      }
    }

    function syncPaymentStatusUI() {
      const txType = document.getElementById('tx-type').value;
      const srcVal = document.getElementById('tx-source').value;
      const boxDebitPix = document.getElementById('tx-debit-pix-payment-box');
      const noticeCard = document.getElementById('tx-card-payment-notice');
      const paidChk = document.getElementById('tx-paid');

      if (txType !== 'expense') {
        boxDebitPix.classList.add('hidden');
        noticeCard.classList.add('hidden');
        return;
      }

      if (isDebitOrPixSource(srcVal)) {
        boxDebitPix.classList.remove('hidden');
        noticeCard.classList.add('hidden');
        togglePaidDateInput();
      } else {
        boxDebitPix.classList.add('hidden');
        noticeCard.classList.remove('hidden');
        paidChk.checked = false;
        document.getElementById('tx-paid-date-wrap').classList.add('hidden');
      }
    }

    function openTransactionModal(defaultType = 'expense') {
      document.getElementById('form-transaction').reset();
      setTxType(defaultType);
      const hojeIso = new Date().toISOString().slice(0, 10);
      document.getElementById('tx-date').value = hojeIso;
      document.getElementById('tx-paid-date').value = hojeIso;
      const srcSel = document.getElementById('tx-source');
      const opts = appState.cards.map(c => `<option value="${c.label}">${c.label}</option>`);
      if (!opts.some(o => o.toLowerCase().includes('pix'))) {
        opts.unshift(`<option value="Pix">Pix</option>`);
      }
      srcSel.innerHTML = opts.join('');
      document.getElementById('tx-paid').checked = false;
      if (appState.activeTab === 'recurring') {
        document.getElementById('tx-fixed').checked = true;
      }
      syncPaymentStatusUI();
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
        bExp.className = 'py-2 rounded-lg text-sm font-semibold transition bg-gradient-to-r from-pink-600 to-orange-500 text-white shadow-sm';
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
      syncPaymentStatusUI();
    }

    function toggleEditPaidDateInput() {
      const paid = document.getElementById('edit-tx-paid').checked;
      const wrap = document.getElementById('edit-tx-paid-date-wrap');
      const dtInput = document.getElementById('edit-tx-paid-date');
      if (paid) {
        wrap.classList.remove('hidden');
        if (!dtInput.value) dtInput.value = document.getElementById('edit-tx-date').value || '';
      } else {
        wrap.classList.add('hidden');
      }
    }

    function syncEditPaymentStatusUI() {
      const txType = document.getElementById('edit-tx-type').value;
      const srcVal = document.getElementById('edit-tx-source').value;
      const box = document.getElementById('edit-tx-debit-pix-box');
      if (txType === 'expense' && isDebitOrPixSource(srcVal)) {
        box.classList.remove('hidden');
        toggleEditPaidDateInput();
      } else {
        box.classList.add('hidden');
      }
    }

    function openEditTransactionModal(txType, rowIndex) {
      const tx = appState.transactions.find(item => item.type === txType && item.rowIndex === rowIndex);
      if (!tx) return;

      document.getElementById('edit-tx-type').value = txType;
      document.getElementById('edit-tx-row').value = rowIndex;
      document.getElementById('edit-tx-amount').value = tx.amount;
      document.getElementById('edit-tx-date').value = tx.date;
      document.getElementById('edit-tx-desc').value = tx.desc;
      document.getElementById('edit-tx-paid').checked = Boolean(tx.isPaid);
      document.getElementById('edit-tx-paid-date').value = tx.paidDate || tx.date;

      const catSel = document.getElementById('edit-tx-category');
      const srcSel = document.getElementById('edit-tx-source');
      const expFields = document.getElementById('edit-tx-expense-fields');
      const srcWrap = document.getElementById('edit-tx-source-wrap');
      const incFields = document.getElementById('edit-tx-income-fields');

      if (txType === 'expense') {
        catSel.innerHTML = appState.categories.map(c => `<option value="${c}" ${c === tx.category ? 'selected' : ''}>${c}</option>`).join('');
        const srcList = [...new Set([...appState.cards.map(c => c.label), 'Pix', tx.source].filter(Boolean))];
        srcSel.innerHTML = srcList.map(s => `<option value="${s}" ${s === tx.source ? 'selected' : ''}>${s}</option>`).join('');
        document.getElementById('edit-tx-division').value = tx.divisao || 'Proporcional (60/40)';
        document.getElementById('edit-tx-paidby').value = tx.pagador || 'Natália';
        expFields.classList.remove('hidden');
        srcWrap.classList.remove('hidden');
        incFields.classList.add('hidden');
      } else {
        catSel.innerHTML = appState.incomeTypes.map(c => `<option value="${c}" ${c === tx.category ? 'selected' : ''}>${c}</option>`).join('');
        document.getElementById('edit-tx-quem').value = tx.quemRecebeu || 'Conjunto';
        expFields.classList.add('hidden');
        srcWrap.classList.add('hidden');
        incFields.classList.remove('hidden');
      }

      syncEditPaymentStatusUI();
      openModal('modal-edit-tx');
    }

    function sendActionToStreamlit(payload) {
      openModal('saving-overlay');
      payload.tab = appState.activeTab;
      payload.nonce = Date.now();
      const encoded = btoa(unescape(encodeURIComponent(JSON.stringify(payload))));
      try {
        const topLoc = window.top.location;
        window.top.location.assign(`${topLoc.origin}${topLoc.pathname}?duofin_cmd=${encodeURIComponent(encoded)}`);
      } catch (e) {
        const curLoc = window.location;
        window.location.assign(`${curLoc.origin}${curLoc.pathname}?duofin_cmd=${encodeURIComponent(encoded)}`);
      }
    }

    function handleSaveTransaction(e) {
      e.preventDefault();
      const srcVal = document.getElementById('tx-source').value;
      const ehCartao = !isDebitOrPixSource(srcVal);
      const isPaid = ehCartao ? false : document.getElementById('tx-paid').checked;
      sendActionToStreamlit({
        action: 'add_transaction',
        tx_type: document.getElementById('tx-type').value,
        amount: parseFloat(document.getElementById('tx-amount').value),
        date: document.getElementById('tx-date').value,
        desc: document.getElementById('tx-desc').value.trim(),
        category: document.getElementById('tx-category').value,
        source: srcVal,
        division: document.getElementById('tx-division').value,
        paidBy: document.getElementById('tx-paidby').value,
        installments: parseInt(document.getElementById('tx-installments').value, 10) || 1,
        isPaid,
        paidDate: isPaid ? document.getElementById('tx-paid-date').value : '',
        isFixed: document.getElementById('tx-fixed').checked
      });
    }

    function handleUpdateTransaction(e) {
      e.preventDefault();
      const srcVal = document.getElementById('edit-tx-source').value;
      const ehCartao = !isDebitOrPixSource(srcVal);
      const isPaid = ehCartao ? false : document.getElementById('edit-tx-paid').checked;
      sendActionToStreamlit({
        action: 'edit_row',
        tx_type: document.getElementById('edit-tx-type').value,
        rowIndex: parseInt(document.getElementById('edit-tx-row').value, 10),
        amount: parseFloat(document.getElementById('edit-tx-amount').value) || 0,
        date: document.getElementById('edit-tx-date').value.trim(),
        desc: document.getElementById('edit-tx-desc').value.trim(),
        category: document.getElementById('edit-tx-category').value,
        source: srcVal,
        division: document.getElementById('edit-tx-division').value,
        paidBy: document.getElementById('edit-tx-paidby').value,
        quemRecebeu: document.getElementById('edit-tx-quem').value,
        isPaid,
        paidDate: isPaid ? document.getElementById('edit-tx-paid-date').value.trim() : ''
      });
    }

    function togglePaidRow(rowIndex, paidVal) {
      const hojeBr = new Date().toLocaleDateString('pt-BR');
      sendActionToStreamlit({
        action: 'toggle_paid_row',
        rowIndex,
        isPaid: paidVal,
        paidDate: paidVal ? hojeBr : ''
      });
    }

    function toggleFixedPaid(monthRef, encodedKey, paidVal) {
      sendActionToStreamlit({
        action: 'toggle_fixed_paid',
        month: monthRef || getActiveReferenceMonth(),
        fixedKey: decodeURIComponent(encodedKey),
        isPaid: paidVal
      });
    }

    function requestDeleteRow(txType, rowIndex) {
      const tx = appState.transactions.find(item => item.type === txType && item.rowIndex === rowIndex);
      if (!tx || txType === 'income' || !tx.parcela || tx.parcela === '1/1' || !tx.parcela.includes('/')) {
        sendActionToStreamlit({ action: 'delete_row', tx_type: txType, rowIndex, deleteAllInstallments: false });
        return;
      }

      const totalParc = tx.parcela.split('/')[1] || '';
      document.getElementById('delete-tx-summary').innerHTML =
        `O lançamento <strong>${tx.desc}</strong> (${tx.source}) é parcelado em <strong>${tx.parcela}</strong>. Deseja excluir apenas esta parcela ou todo o parcelamento?`;
      document.getElementById('delete-all-badge').textContent = `${totalParc} parcelas`;

      document.getElementById('btn-delete-single').onclick = () => {
        closeModal('modal-delete-tx');
        sendActionToStreamlit({ action: 'delete_row', tx_type: txType, rowIndex, deleteAllInstallments: false });
      };
      document.getElementById('btn-delete-all').onclick = () => {
        closeModal('modal-delete-tx');
        sendActionToStreamlit({ action: 'delete_row', tx_type: txType, rowIndex, deleteAllInstallments: true });
      };

      openModal('modal-delete-tx');
    }

    function deleteFixedIncome(idx) {
      sendActionToStreamlit({ action: 'delete_fixed_income', idx });
    }

    function deleteFixedExpense(idx) {
      sendActionToStreamlit({ action: 'delete_fixed_expense', idx });
    }

    function handleSaveGoal(e) {
      e.preventDefault();
      sendActionToStreamlit({
        action: 'create_goal',
        name: document.getElementById('goal-name').value.trim(),
        target: parseFloat(document.getElementById('goal-target').value) || 0,
        current: parseFloat(document.getElementById('goal-current').value) || 0
      });
    }

    function openContributeModal(idx, name) {
      document.getElementById('contrib-goal-idx').value = idx;
      document.getElementById('contrib-goal-name').textContent = name;
      document.getElementById('contrib-amount').value = '';
      openModal('modal-contribute');
    }

    function handleContributeGoal(e) {
      e.preventDefault();
      sendActionToStreamlit({
        action: 'contribute_goal',
        goalIdx: parseInt(document.getElementById('contrib-goal-idx').value, 10),
        amount: parseFloat(document.getElementById('contrib-amount').value) || 0
      });
    }

    function renderAll() {
      syncIframeHeight();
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

    window.addEventListener('DOMContentLoaded', () => {
      syncIframeHeight();
      renderAll();
    });
  </script>
</body>
</html>
"""