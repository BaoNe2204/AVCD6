# -*- coding: utf-8 -*-
import json, re, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, 'enriched_questions_v2.json'), 'r', encoding='utf-8') as f:
    questions = json.load(f)

for q in questions:
    q['qNum'] = int(q.get('qNum', 1))
    q['exam'] = int(q.get('exam', 1))

questions.sort(key=lambda x: (x['exam'], x['qNum']))

json_data_str = json.dumps(questions, ensure_ascii=False)

import generate_tips_data
tips_data_str = generate_tips_data.tips_data_str

html_template = '''<!DOCTYPE html>
<html lang="vi" class="h-full">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <title>AVCD6 PASS MÔN - Ôn Thi Tiếng Anh & Mẹo 3S Điền Từ</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
            mono: ['"JetBrains Mono"', 'monospace'],
          },
          colors: {
            brand: {
              50: '#eef2ff',
              100: '#e0e7ff',
              200: '#c7d2fe',
              300: '#a5b4fc',
              400: '#818cf8',
              500: '#6366f1',
              600: '#4f46e5',
              700: '#4338ca',
              800: '#3730a3',
              900: '#312e81',
            }
          }
        }
      }
    }
  </script>
  <style>
    /* Custom scrollbars */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
    .dark ::-webkit-scrollbar-thumb { background: #334155; }
    
    .scrollbar-none::-webkit-scrollbar { display: none; }
    .scrollbar-none { -ms-overflow-style: none; scrollbar-width: none; }

    .glass {
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
    }
    .dark .glass {
      background: rgba(15, 23, 42, 0.95);
    }
    .badge-pill {
      font-size: 0.7rem;
      font-weight: 700;
      letter-spacing: 0.025em;
      text-transform: uppercase;
      padding: 0.2rem 0.55rem;
      border-radius: 9999px;
    }
    .active-tab {
      background: #4f46e5 !important;
      color: #ffffff !important;
      border-color: #4f46e5 !important;
      box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
    }
    .active-tip-cat {
      background: #f59e0b !important;
      color: #ffffff !important;
      border-color: #f59e0b !important;
      box-shadow: 0 4px 12px rgba(245, 158, 11, 0.3);
    }
    .active-passage-tab {
      background: #e11d48 !important;
      color: #ffffff !important;
      border-color: #e11d48 !important;
      box-shadow: 0 4px 12px rgba(225, 29, 72, 0.3);
    }
    /* Touch optimization */
    button, input, select, textarea {
      touch-action: manipulation;
      -webkit-tap-highlight-color: transparent;
    }
    .pb-safe {
      padding-bottom: env(safe-area-inset-bottom, 16px);
    }
  </style>
</head>
<body class="bg-slate-50 dark:bg-slate-950 text-slate-800 dark:text-slate-100 min-h-screen flex flex-col transition-colors duration-200 pb-20 lg:pb-0">

  <!-- TOP HEADER (Mobile friendly) -->
  <header class="sticky top-0 z-40 glass border-b border-slate-200 dark:border-slate-800 shadow-sm">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 py-2.5">
      <div class="flex items-center justify-between gap-2.5">
        
        <!-- Logo & Title -->
        <div class="flex items-center gap-2 sm:gap-3 cursor-pointer" onclick="setMode('study')">
          <div class="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center text-white shadow-md shadow-brand-500/20 font-black text-lg sm:text-xl flex-shrink-0">
            A6
          </div>
          <div>
            <div class="flex items-center gap-1.5">
              <h1 class="text-base sm:text-lg font-black tracking-tight text-slate-900 dark:text-white leading-tight">AVCD6 PASS</h1>
              <span class="badge-pill bg-emerald-100 text-emerald-800 dark:bg-emerald-900/60 dark:text-emerald-300 text-[10px]">5 ĐỀ</span>
            </div>
            <p class="text-[11px] text-slate-500 dark:text-slate-400 hidden sm:block">Ôn thi trên điện thoại • Tại sao sai • Mẹo 3s qua môn</p>
          </div>
        </div>

        <!-- Mode Selector on Header -->
        <div class="flex items-center bg-slate-100 dark:bg-slate-900 p-1 rounded-xl border border-slate-200 dark:border-slate-800 text-[11px] sm:text-xs font-bold overflow-x-auto scrollbar-none">
          <button id="modeStudyBtn" onclick="setMode('study')" class="px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 bg-white dark:bg-slate-800 text-brand-600 dark:text-brand-400 shadow-sm whitespace-nowrap">
            <span>📖</span> <span class="hidden xs:inline">Ôn Tập</span>
          </button>
          <button id="modeExamBtn" onclick="setMode('exam')" class="px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white whitespace-nowrap">
            <span>⏱️</span> <span class="hidden xs:inline">Thi Thử</span>
          </button>
          <button id="modeWrongBtn" onclick="setMode('wrong')" class="px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white whitespace-nowrap">
            <span>❌</span> <span id="wrongCountBadge">0</span>
          </button>
          <button id="modeTipsBtn" onclick="setMode('tips')" class="px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 text-amber-700 dark:text-amber-400 hover:text-amber-900 dark:hover:text-amber-200 bg-amber-50 dark:bg-amber-950/40 border border-amber-300 dark:border-amber-800/60 whitespace-nowrap" title="Bí kíp và mẹo 3s qua môn">
            <span class="text-amber-500 font-black">💡</span> <span class="font-bold">Mẹo 3S</span>
          </button>
        </div>

        <!-- Toggles & Tools -->
        <div class="flex items-center gap-1.5">
          <!-- Analytics / Mistakes Vault Button -->
          <button onclick="toggleAnalyticsModal(true)" class="px-2.5 py-1.5 rounded-xl border border-indigo-200 dark:border-indigo-800/70 bg-indigo-50 dark:bg-indigo-950/40 text-indigo-700 dark:text-indigo-300 hover:bg-indigo-100 dark:hover:bg-indigo-900/50 text-xs font-bold shadow-sm flex items-center gap-1.5 transition-all" title="Bảng theo dõi & Phân tích lỗi sai">
            <span class="text-sm">📊</span>
            <span class="hidden sm:inline text-[11px]">Sổ Lỗi Sai</span>
          </button>

          <!-- Shuffle Choices Button -->
          <button id="shuffleChoicesBtn" onclick="toggleShuffleChoices()" class="p-2 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 hover:bg-slate-100 dark:hover:bg-slate-800 text-xs font-semibold flex items-center gap-1 text-slate-700 dark:text-slate-300 shadow-sm" title="Đảo ngẫu nhiên vị trí các lựa chọn A, B, C, D">
            <span class="text-sm">🔀</span>
            <span id="shuffleChoicesStatus" class="w-2 h-2 rounded-full bg-emerald-500 inline-block"></span>
          </button>

          <!-- Admin Button -->
          <button onclick="toggleAdminModal()" class="p-2 rounded-xl border border-amber-300 dark:border-amber-700/50 bg-amber-50 dark:bg-amber-950/40 text-amber-700 dark:text-amber-400 hover:bg-amber-100 text-xs font-bold shadow-sm" title="Chế độ Admin">
            <span>⚙️</span>
          </button>

          <!-- Dark/Light Mode -->
          <button onclick="toggleDarkMode()" class="p-2 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 text-sm shadow-sm">
            <span id="themeIcon">🌙</span>
          </button>
        </div>

      </div>

      <!-- TIMER STRIP (Exam Mode) -->
      <div id="examBar" class="hidden mt-2 pt-2.5 border-t border-slate-200 dark:border-slate-800 flex flex-col gap-2.5">
        <div class="flex items-center justify-between flex-wrap gap-2">
          <!-- Timer & Status -->
          <div class="flex items-center gap-3">
            <div class="flex items-center gap-1.5 text-rose-600 dark:text-rose-400 font-mono font-bold text-base bg-rose-50 dark:bg-rose-950/40 px-3 py-1 rounded-xl border border-rose-200 dark:border-rose-900/50 shadow-sm">
              <span>⏳</span> <span id="timerText">60:00</span>
            </div>
            <div class="text-xs text-slate-600 dark:text-slate-300 font-semibold">
              Đã làm: <span id="examAnsweredCount" class="font-bold text-slate-900 dark:text-white">0</span>/<span id="examTotalCount">50</span> câu
            </div>
          </div>

          <!-- Actions -->
          <div class="flex items-center gap-2">
            <button onclick="restartCurrentExam()" class="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 font-bold text-xs rounded-xl transition-all flex items-center gap-1 shadow-sm active:scale-95" title="Xóa toàn bộ bài làm và làm lại đề thi này từ đầu không có đáp án sẵn">
              <span>🔄</span> Thi Lại Đề Này
            </button>
            <button onclick="submitExam()" class="px-4 py-1.5 bg-gradient-to-r from-emerald-600 to-teal-600 text-white font-bold text-xs rounded-xl shadow-md hover:from-emerald-700 hover:to-teal-700 transition-all flex items-center gap-1 active:scale-95">
              <span>🚀</span> Nộp Bài
            </button>
          </div>
        </div>

        <!-- Exam Target Selector Pills (Đề 1 -> Đề 5 & Đề Trộn Tổng Hợp) -->
        <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none py-0.5 -mx-1 px-1">
          <span class="text-[11px] font-bold text-slate-400 uppercase tracking-wider flex-shrink-0 mr-1 flex items-center gap-1">
            <span>📝</span> CHỌN ĐỀ THI:
          </span>
          <button onclick="switchExamTarget(1)" id="exam_tab_1" class="px-3 py-1 rounded-xl text-xs font-bold border transition-all flex-shrink-0">
            Đề 1
          </button>
          <button onclick="switchExamTarget(2)" id="exam_tab_2" class="px-3 py-1 rounded-xl text-xs font-bold border transition-all flex-shrink-0">
            Đề 2
          </button>
          <button onclick="switchExamTarget(3)" id="exam_tab_3" class="px-3 py-1 rounded-xl text-xs font-bold border transition-all flex-shrink-0">
            Đề 3
          </button>
          <button onclick="switchExamTarget(4)" id="exam_tab_4" class="px-3 py-1 rounded-xl text-xs font-bold border transition-all flex-shrink-0">
            Đề 4
          </button>
          <button onclick="switchExamTarget(5)" id="exam_tab_5" class="px-3 py-1 rounded-xl text-xs font-bold border transition-all flex-shrink-0">
            Đề 5
          </button>
          <button onclick="switchExamTarget('mixed')" id="exam_tab_mixed" class="px-3.5 py-1 rounded-xl text-xs font-black border transition-all flex-shrink-0 flex items-center gap-1 shadow-sm">
            <span>🎲</span> Đề Trộn Tổng Hợp (5 Đề)
          </button>
        </div>
      </div>

    </div>
  </header>

  <!-- NAVIGATION TABS: SWIPEABLE ON PHONE -->
  <div id="navTabsContainer" class="bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800 shadow-sm sticky top-[57px] sm:top-[61px] z-30">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 py-2.5 flex flex-col gap-2">
      
      <!-- ROW 1: LUYỆN THEO ĐỀ (Exam 1 -> 5) -->
      <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none py-0.5 flex-nowrap -mx-3 px-3 sm:mx-0 sm:px-0">
        <span class="text-[11px] font-bold text-slate-400 uppercase tracking-wider flex-shrink-0 mr-1 flex items-center gap-1">
          <span>📝</span> ĐỀ:
        </span>
        <button onclick="selectCategory('exam', 1)" id="tab_exam_1" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0 active-tab">
          Đề 1 (50 câu)
        </button>
        <button onclick="selectCategory('exam', 2)" id="tab_exam_2" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0">
          Đề 2 (50 câu)
        </button>
        <button onclick="selectCategory('exam', 3)" id="tab_exam_3" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0">
          Đề 3 (50 câu)
        </button>
        <button onclick="selectCategory('exam', 4)" id="tab_exam_4" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0">
          Đề 4 (50 câu)
        </button>
        <button onclick="selectCategory('exam', 5)" id="tab_exam_5" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0">
          Đề 5 (50 câu)
        </button>
        <button onclick="selectCategory('all', 'all')" id="tab_all_all" class="cat-tab px-3 py-1.5 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all flex-shrink-0">
          Tất cả 5 Đề (250 câu)
        </button>
      </div>

      <!-- ROW 2: CHUYÊN ĐỀ TỔNG HỢP CẢ 5 BÀI + QUICK TIPS BUTTON -->
      <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none py-0.5 flex-nowrap -mx-3 px-3 sm:mx-0 sm:px-0 pt-1.5 border-t border-slate-100 dark:border-slate-800/80">
        <span class="text-[11px] font-bold text-amber-600 dark:text-amber-400 uppercase tracking-wider flex-shrink-0 mr-1 flex items-center gap-1">
          <span>🎯</span> TỔNG HỢP:
        </span>
        <button onclick="selectCategory('part', 'CLOZE')" id="tab_part_CLOZE" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 flex items-center gap-1">
          <span>📕</span> Tổng Điền Từ (50 câu)
        </button>
        <button onclick="selectCategory('part', 'TRANSFORMATION')" id="tab_part_TRANSFORMATION" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 flex items-center gap-1">
          <span>📙</span> Tổng Viết Lại Câu (50 câu)
        </button>
        <button onclick="selectCategory('part', 'GRAMMAR')" id="tab_part_GRAMMAR" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 flex items-center gap-1">
          <span>📘</span> Tổng Ngữ Pháp (50 câu)
        </button>
        <button onclick="selectCategory('part', 'VOCABULARY')" id="tab_part_VOCABULARY" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 flex items-center gap-1">
          <span>📗</span> Tổng Từ Vựng (50 câu)
        </button>
        <button onclick="selectCategory('part', 'READING')" id="tab_part_READING" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 flex items-center gap-1">
          <span>📖</span> Tổng Đọc Hiểu (50 câu)
        </button>
        <button onclick="setMode('tips')" id="tab_quick_tips" class="cat-tab px-3 py-1 rounded-xl text-xs font-bold border border-amber-300 dark:border-amber-700/60 bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 hover:bg-amber-100 dark:hover:bg-amber-900/60 flex-shrink-0 flex items-center gap-1 shadow-sm">
          <span>⚡</span> Sổ Tay Bí Kíp Mẹo 3S
        </button>
      </div>

    </div>
  </div>

  <!-- MAIN CONTENT CONTAINER -->
  <main class="max-w-[1440px] mx-auto px-3 sm:px-6 lg:px-8 py-4 sm:py-6 flex-1 w-full flex flex-col lg:flex-row gap-5">

    <!-- DEDICATED TIPS & TRICKS VIEW CONTAINER -->
    <div id="tipsViewContainer" class="hidden flex-1 flex flex-col gap-4 sm:gap-5 w-full">
      <!-- TOP BANNER FOR TIPS -->
      <div class="bg-gradient-to-r from-amber-500 via-orange-500 to-amber-600 rounded-3xl p-4 sm:p-6 text-white shadow-lg flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="text-2xl">⚡</span>
            <span class="badge-pill bg-white/20 text-white font-mono text-[10px] tracking-wider">BẢN ĐỒ QUA MÔN 3S</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black tracking-tight">SỔ TAY BÍ KÍP & MẸO LÀM BÀI SIÊU TỐC</h2>
          <p class="text-xs sm:text-sm text-amber-100 mt-1 max-w-2xl leading-relaxed">
            Tổng hợp toàn bộ công thức vàng, dấu hiệu nhận biết 3s và bẫy thi thường gặp cho cả 5 phần thi AVCD6. Học nhanh - dễ nhớ - thi là qua!
          </p>
        </div>
        <div class="flex items-center gap-2 flex-shrink-0">
          <button onclick="setMode('study')" class="px-4 py-2.5 bg-white text-amber-900 rounded-2xl font-black text-xs shadow-md hover:bg-amber-50 active:scale-95 transition-all flex items-center gap-1.5">
            <span>📖</span> Làm Bài Ngay
          </button>
        </div>
      </div>

      <!-- SEARCH & FILTER TOOLBAR FOR TIPS -->
      <div class="bg-white dark:bg-slate-900 p-3.5 sm:p-4 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-sm flex flex-col gap-3">
        <!-- Live Search -->
        <div class="relative">
          <span class="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-sm">🔍</span>
          <input type="text" id="tipsSearchInput" oninput="filterTipsRealtime()" placeholder="Tìm nhanh công thức / từ khóa (VD: bị động, gián tiếp, if, unless, modal, since, make, cloze, scan, in on at...)" class="w-full pl-9 pr-4 py-2.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-xs sm:text-sm text-slate-800 dark:text-slate-100 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-amber-500">
        </div>

        <!-- Category Filter Pills -->
        <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none pb-1 -mx-2 px-2 sm:mx-0 sm:px-0">
          <button onclick="setTipsCategory('all')" id="tip_cat_all" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-amber-500 text-white shadow-sm flex-shrink-0">
            🌟 Tất cả (<span id="count_tip_all">21</span>)
          </button>
          <button onclick="setTipsCategory('cloze')" id="tip_cat_cloze" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0">
            📕 Điền Từ Cloze (<span id="count_tip_cloze">2</span>)
          </button>
          <button onclick="setTipsCategory('trans')" id="tip_cat_trans" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0">
            📙 Viết Lại Câu (<span id="count_tip_trans">7</span>)
          </button>
          <button onclick="setTipsCategory('gram')" id="tip_cat_gram" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0">
            📘 Ngữ Pháp 3s (<span id="count_tip_gram">5</span>)
          </button>
          <button onclick="setTipsCategory('vocab')" id="tip_cat_vocab" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0">
            📗 Từ Vựng & Cụm (<span id="count_tip_vocab">3</span>)
          </button>
          <button onclick="setTipsCategory('read')" id="tip_cat_read" class="tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0">
            📖 Đọc Hiểu (<span id="count_tip_read">4</span>)
          </button>
        </div>
      </div>

      <!-- TIPS CARDS GRID -->
      <div id="tipsCardsGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Rendered dynamically -->
      </div>
    </div>

    <!-- LEFT: QUESTION LIST (Shown on study, exam, wrong modes) -->
    <div id="questionListContainer" class="flex-1 min-w-0 flex flex-col gap-4 sm:gap-5">
      
      <!-- CURRENT VIEW BANNER -->
      <div id="viewBanner" class="bg-gradient-to-r from-brand-600 to-indigo-600 rounded-2xl p-3.5 sm:p-4 text-white shadow-sm flex items-center justify-between flex-wrap gap-2.5">
        <div>
          <div class="text-[10px] sm:text-[11px] font-bold uppercase tracking-wider text-indigo-200" id="viewSubTitle">CHẾ ĐỘ LUYỆN THEO ĐỀ</div>
          <h2 class="text-base sm:text-lg font-black leading-snug" id="viewMainTitle">ĐỀ ÔN TẬP 1 (50 CÂU CHUẨN ĐỀ THI)</h2>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          <div class="flex items-center gap-2.5 text-xs bg-white/10 px-3 py-1 rounded-xl border border-white/20">
            <div><strong id="statAnswered">0</strong>/<strong id="statTotal">50</strong></div>
            <div>•</div>
            <div class="text-emerald-300 font-bold">✔ <span id="statCorrect">0</span></div>
            <div>•</div>
            <div class="text-rose-300 font-bold">✖ <span id="statWrong">0</span></div>
          </div>
          <button id="resetViewBtn" onclick="resetCurrentViewQuestions()" class="px-3 py-1 bg-white/20 hover:bg-white/30 active:bg-white/40 text-white rounded-xl text-xs font-bold transition-all flex items-center gap-1 shadow-sm border border-white/30 flex-shrink-0" title="Xóa các đáp án đã chọn trong đề này để làm lại từ đầu không có đáp án sẵn">
            <span>🔄</span> Làm lại đề này (Xóa chọn)
          </button>
        </div>
      </div>

      <!-- EXAM RESULT BANNER -->
      <div id="examResultBanner" class="hidden bg-gradient-to-r from-brand-700 to-indigo-800 rounded-2xl p-5 text-white shadow-xl flex items-center justify-between flex-wrap gap-4">
        <div>
          <span class="badge-pill bg-white/20 text-white mb-2 inline-block">KẾT QUẢ THI THỬ</span>
          <h2 class="text-xl sm:text-2xl font-black" id="examResultTitle">Bạn đạt 8.5 / 10 điểm!</h2>
          <p class="text-xs sm:text-sm text-indigo-100 mt-1" id="examResultDesc">Số câu đúng: 42/50 • Tỷ lệ chính xác: 84% • KẾT QUẢ: ĐỖ QUA MÔN XUẤT SẮC!</p>
        </div>
        <div class="flex items-center gap-2.5">
          <button onclick="reviewMistakesAfterExam()" class="px-3.5 py-2 bg-white text-brand-700 font-bold text-xs rounded-xl shadow hover:bg-indigo-50 transition-all">
            Xem Câu Sai
          </button>
          <button onclick="setMode('study')" class="px-3.5 py-2 bg-indigo-900/60 text-white font-bold text-xs rounded-xl hover:bg-indigo-900 transition-all">
            Về Ôn Tập
          </button>
        </div>
      </div>

      <!-- DEDICATED GUIDE BOX FOR CLOZE TEST (Shown when on Tổng Điền Từ) -->
      <div id="clozeGuideBox" class="hidden bg-white dark:bg-slate-900 rounded-2xl border-2 border-rose-300 dark:border-rose-700/60 shadow-sm overflow-hidden">
        <button onclick="document.getElementById('clozeGuideContent').classList.toggle('hidden'); document.getElementById('clozeGuideArrow').classList.toggle('rotate-180')" class="w-full px-4 py-3 bg-gradient-to-r from-rose-50 to-orange-50 dark:from-rose-950/50 dark:to-orange-950/30 flex items-center justify-between text-left">
          <div class="flex items-center gap-2">
            <span class="text-lg">🧭</span>
            <div>
              <div class="text-xs sm:text-sm font-black text-rose-900 dark:text-rose-200 uppercase tracking-tight">BÍ KÍP ĐIỀN TỪ 3S: QUY TẮC "NHÌN TRƯỚC NGÓ SAU" CHỖ TRỐNG</div>
              <div class="text-[11px] text-rose-700 dark:text-rose-300 font-medium">Bấm để xem 6 dạng câu tủ xuất hiện trong cả 5 đề thi AVCD6</div>
            </div>
          </div>
          <span id="clozeGuideArrow" class="text-rose-700 dark:text-rose-300 font-bold text-sm transition-transform">▼</span>
        </button>
        <div id="clozeGuideContent" class="hidden p-4 border-t border-rose-200 dark:border-rose-800/50 text-xs text-slate-700 dark:text-slate-200 flex flex-col gap-3">
          <p class="leading-relaxed bg-amber-50 dark:bg-amber-950/40 p-2.5 rounded-xl border border-amber-200 dark:border-amber-900/50 text-amber-950 dark:text-amber-200 font-medium">
            💡 <strong>Nguyên tắc vàng:</strong> Đừng bao giờ ngồi đọc và dịch từ đầu đến cuối cả bài đọc dài! Hãy <strong>nhìn ngay từ đứng trước và từ đứng sau chỗ trống</strong> để xác định dạng câu tủ dưới đây:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5">
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">1. Cụm động từ cố định (Phrasal Verbs)</div>
              <div>• <strong>get away from the city:</strong> đi nghỉ ngơi rời xa thành phố.<br>• <strong>go on a trip:</strong> đi một chuyến du lịch (Rocky Mountains).<br>• <strong>take part in:</strong> tham gia vào dự án/hoạt động.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">2. Quy định cấm đoán & Khuyên bảo (Modal Verbs)</div>
              <div>• Thấy nội quy vườn quốc gia cấm xả rác (<em>rules / rubbish / litter</em>) → Chọn ngay <strong>mustn't</strong> (tuyệt đối không được phép).<br>• Lời khuyên an toàn đi rừng (mang la bàn/GPS) → Chọn <strong>should</strong>.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">3. Cấu trúc Go + V-ing & Động từ theo sau</div>
              <div>• Hoạt động dã ngoại ngoài trời: <strong>go hiking</strong> (đi bộ đường dài leo núi).<br>• Sau <em>avoid</em>: <strong>avoid using</strong> (+ V-ing).<br>• Sau <em>decide</em>: <strong>decided to take</strong> (+ to V).<br>• Sau <em>recommend</em>: <strong>recommend visiting / going</strong> (+ V-ing).</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">4. Từ vựng miêu tả trạng thái & cảnh quan</div>
              <div>• Leo dốc mệt / đi bộ nhiều giờ cần nghỉ (<em>needed to rest</em>) → Chọn <strong>exhausted</strong> (kiệt sức).<br>• Miêu tả cảnh quan đẹp (<em>pine trees / lakes / ocean</em>) → Chọn <strong>breathtaking / scenery</strong>.<br>• Nhóm lửa sưởi ấm vì nhiệt độ giảm → Chọn <strong>temperature was dropping</strong>.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">5. Câu điều kiện If loại 3 & loại 2</div>
              <div>• Vế sau có <em>would have + V3</em> (would have known / brought / lost) → Vế If chọn <strong>had + V3/ed</strong> (had checked, had brought).<br>• Vế sau có <em>would + V</em> (would be cleaner) → Vế If chọn <strong>quá khứ đơn</strong> (took part in).</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-rose-600 dark:text-rose-400 mb-1">6. Cụm danh từ Collocations ăn điểm</div>
              <div>• <strong>have an effect on:</strong> gây tác động lên ai/cái gì.<br>• <strong>keep raising awareness:</strong> tiếp tục nâng cao nhận thức.<br>• <strong>is home to:</strong> là nơi cư trú của động vật quý hiếm (chân lý).<br>• <strong>be covered with:</strong> ngập tràn/phủ kín bởi rác thải.</div>
            </div>
          </div>
        </div>
      </div>

      <!-- BEGINNER GUIDE FOR TRANSFORMATION (Shown on Tổng Viết Lại Câu) -->
      <div id="transformationGuideBox" class="hidden bg-white dark:bg-slate-900 rounded-2xl border-2 border-amber-300 dark:border-amber-700/60 shadow-sm overflow-hidden">
        <button onclick="document.getElementById('transformationGuideContent').classList.toggle('hidden'); document.getElementById('guideArrow').classList.toggle('rotate-180')" class="w-full px-4 py-3 bg-gradient-to-r from-amber-50 to-orange-50 dark:from-amber-950/50 dark:to-orange-950/30 flex items-center justify-between text-left">
          <div class="flex items-center gap-2">
            <span class="text-lg">🧭</span>
            <div>
              <div class="text-xs sm:text-sm font-black text-amber-900 dark:text-amber-200">HƯỚNG DẪN TỪ SỐ 0: CÁCH NHẬN BIẾT & LÀM DẠNG VIẾT LẠI CÂU</div>
              <div class="text-[11px] text-amber-700 dark:text-amber-300 font-medium">Bấm để mở bảng tổng hợp dấu hiệu nhận biết & công thức đổi câu (dành cho người mới)</div>
            </div>
          </div>
          <span id="guideArrow" class="text-amber-700 dark:text-amber-300 font-bold text-sm transition-transform">▼</span>
        </button>
        <div id="transformationGuideContent" class="hidden p-4 border-t border-amber-200 dark:border-amber-800/50 text-xs text-slate-700 dark:text-slate-200 flex flex-col gap-3">
          <p class="leading-relaxed bg-indigo-50 dark:bg-indigo-950/40 p-2.5 rounded-xl border border-indigo-200 dark:border-indigo-900/50 text-indigo-900 dark:text-indigo-200 font-medium">
            💡 <strong>Nguyên tắc vàng:</strong> Phần Viết lại câu yêu cầu tìm câu có <strong>nghĩa giống hệt câu gốc</strong> và <strong>đúng ngữ pháp</strong>. Đừng dịch từng chữ rời rạc — hãy nhìn <strong>DẤU HIỆU</strong> trong câu gốc để biết ngay nó thuộc dạng nào dưới đây:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5">
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">1. Câu bị động (Đảo tân ngữ lên đầu)</div>
              <div><strong>Dấu hiệu:</strong> Đáp án đưa vật/việc bị tác động lên đầu câu (VD: <em>They will release <u>the film</u></em> → <em><u>The film</u>...</em>).</div>
              <div><strong>Công thức:</strong> Phải có <strong>BE + V3/ed</strong> đúng thì:<br>• Hiện tại đơn: <strong>am/is/are + V3/ed</strong><br>• Hiện tại tiếp diễn: <strong>am/is/are + being + V3/ed</strong><br>• Hiện tại hoàn thành: <strong>have/has + been + V3/ed</strong><br>• Tương lai (will): <strong>will + be + V3/ed</strong></div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">2. Câu gián tiếp (Kể lại lời nói)</div>
              <div><strong>Dấu hiệu:</strong> Câu gốc có dấu ngoặc kép <strong>"..." said / asked</strong>.</div>
              <div><strong>3 bước làm:</strong><br>① <strong>Lùi thì</strong> (hiện tại → quá khứ; quá khứ / HTHT → had + V3)<br>② <strong>Đổi đại từ & thời gian</strong> (tomorrow → the following/next day; today → that day; tonight → that night; last night → the night before)<br>③ <strong>Nếu là câu hỏi:</strong> dùng <strong>if/whether</strong> (Yes/No) hoặc giữ từ để hỏi + <strong>S + V</strong> (KHÔNG đảo trợ động từ do/does/did ra trước S!).</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">3. Câu điều kiện (If loại 2 & loại 3)</div>
              <div><strong>Dấu hiệu:</strong> Câu gốc có <strong>so / because</strong> chỉ nguyên nhân - kết quả, đáp án bắt đầu bằng <strong>If</strong>.<br>• Nếu câu gốc ở <strong>HIỆN TẠI</strong> (don't/can't) → <strong>Loại 2</strong>: <em>If + S + V2/ed (were), S + would/could + V</em> (nhớ đổi ngược nghĩa: không có → nếu có).<br>• Nếu câu gốc ở <strong>QUÁ KHỨ</strong> (was/didn't/V2) → <strong>Loại 3</strong>: <em>If + S + had + V3/ed, S + would/could + have + V3/ed</em>.<br>• Thấy <strong>You should + V</strong> (khuyên) → <em>If I were you, I would + V</em>.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">4. Động từ khuyết thiếu (Modal Verbs)</div>
              <div>• <strong>It isn't necessary for sb to V</strong> (không cần thiết) = <strong>S + don't/doesn't have to + V</strong> (Cấm chọn <em>mustn't</em> vì mustn't là CẤM ĐOÁN!).<br>• <strong>I'm sure/certain ... isn't</strong> (chắc chắn không phải) = <strong>can't be</strong>.<br>• <strong>Perhaps</strong> (có lẽ) = <strong>might be</strong>.<br>• <strong>couldn't + V</strong> (quá khứ) = <strong>wasn't/weren't able to + V</strong>.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">5. Quá khứ đơn ↔ Hiện tại hoàn thành</div>
              <div><strong>Dấu hiệu:</strong> Thấy <strong>last + V2 ... + khoảng thời gian + ago</strong> (lần cuối làm gì cách đây bao lâu).<br><strong>Công thức:</strong> Đổi sang <strong>haven't/hasn't + V3/ed + for + khoảng thời gian</strong> (Lưu ý: <em>for</em> + khoảng thời gian như <em>four years</em>; KHÔNG dùng <em>since</em> với khoảng thời gian!).</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-brand-600 dark:text-brand-400 mb-1">6. Although ↔ In spite of / Despite & Các mẫu hay gặp</div>
              <div>• <strong>Although + S + V</strong> (mệnh đề) = <strong>In spite of / Despite + Cụm danh từ</strong> (bỏ chủ ngữ + động từ, gom thành cụm danh từ).<br>• Đồng tình khẳng định (<em>too</em>): <strong>So + trợ động từ (do/does/am/is) + S</strong>.<br>• <strong>prefer A to B</strong> = <strong>like A more than B</strong>.<br>• <strong>find it + adj + to V</strong> = <strong>It is + adj + for sb + to V</strong>.<br>• Hỏi miêu tả (<em>describe</em>): <strong>What is/are ... like?</strong></div>
            </div>
          </div>
        </div>
      </div>


      <!-- DEDICATED GUIDE BOX FOR READING (Shown on Tổng Đọc Hiểu) -->
      <div id="readingGuideBox" class="hidden bg-white dark:bg-slate-900 rounded-2xl border-2 border-indigo-300 dark:border-indigo-700/60 shadow-sm overflow-hidden">
        <button onclick="document.getElementById('readingGuideContent').classList.toggle('hidden'); document.getElementById('readingGuideArrow').classList.toggle('rotate-180')" class="w-full px-4 py-3 bg-gradient-to-r from-indigo-50 to-sky-50 dark:from-indigo-950/50 dark:to-sky-950/30 flex items-center justify-between text-left">
          <div class="flex items-center gap-2">
            <span class="text-lg">🧭</span>
            <div>
              <div class="text-xs sm:text-sm font-black text-indigo-950 dark:text-indigo-200 uppercase tracking-tight">BÍ KÍP ĐỌC HIỂU 3S: KHÔNG CẦN DỊCH HẾT CẢ BÀI VẪN ĐÚNG 10/10</div>
              <div class="text-[11px] text-indigo-700 dark:text-indigo-300 font-medium">Bấm để mở chiến thuật tìm đáp án theo từ khóa & dẫn chứng • Đã bật chế độ 2 cột (Bài đọc cố định bên trái)</div>
            </div>
          </div>
          <span id="readingGuideArrow" class="text-indigo-700 dark:text-indigo-300 font-bold text-sm transition-transform">▼</span>
        </button>
        <div id="readingGuideContent" class="hidden p-4 border-t border-indigo-200 dark:border-indigo-800/50 text-xs text-slate-700 dark:text-slate-200 flex flex-col gap-3">
          <p class="leading-relaxed bg-indigo-50 dark:bg-indigo-950/40 p-2.5 rounded-xl border border-indigo-200 dark:border-indigo-900/50 text-indigo-900 dark:text-indigo-200 font-medium">
            💡 <strong>Nguyên tắc vàng:</strong> Đừng đọc từ đầu tới cuối rồi mới làm! Hãy <strong>đọc câu hỏi trước → gạch chân TỪ KHÓA (số năm, tên riêng, động từ chính) → quét mắt tìm đúng câu chứa từ khóa trong đoạn văn</strong>! Trên máy tính bài đọc luôn ghim ở cột trái; trên điện thoại bấm <strong>"📖 Đọc đoạn văn"</strong> ngay tại câu đang làm!
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5">
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-indigo-600 dark:text-indigo-400 mb-1">1. Câu hỏi Ý chính (Main Idea / Purpose)</div>
              <div>• Thường là câu đầu tiên (Câu 41 hoặc 46).<br>• Đọc <strong>câu đầu đoạn 1 + câu đầu các đoạn sau + câu kết</strong> để nắm chủ đề chính.<br>• Loại ngay đáp án quá hẹp (chỉ là 1 chi tiết nhỏ) hoặc bịa thêm ý không có trong bài.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-indigo-600 dark:text-indigo-400 mb-1">2. Câu hỏi Chi tiết (When / Where / Why / How)</div>
              <div>• Bắt từ khóa: <em>When</em> (tìm năm/giờ), <em>How much</em> (tìm tiền $), <em>Why</em> (tìm chữ <em>because / so / to</em>).<br>• Đáp án đúng thường <strong>thay từ đồng nghĩa</strong> (VD: <em>like = appreciate</em>, <em>neighboring = adjacent</em>).</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-indigo-600 dark:text-indigo-400 mb-1">3. Câu hỏi Từ vựng (Closest in meaning)</div>
              <div>• Tìm từ trong ngoặc kép ở đúng đoạn được chỉ định (VD: <em>scheme</em>, <em>crucial</em>, <em>revenue</em>).<br>• Thay từng đáp án A, B, C, D vào câu đó xem từ nào hợp nghĩa tự nhiên nhất.</div>
            </div>
            <div class="p-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700">
              <div class="font-black text-indigo-600 dark:text-indigo-400 mb-1">4. Tránh bẫy thi kinh điển</div>
              <div>• Cẩn thận các từ cực đoan như <strong>only / never / always / every / all</strong> — trong bài thường nói <em>some / most / often</em>.<br>• Cẩn thận bẫy đổi con số (VD: <em>14 seats</em> vs <em>5 meters</em> vs <em>$300</em>).</div>
            </div>
          </div>
        </div>
      </div>

      <!-- PASSAGE SELECTOR SUB-BAR (Shown on Tổng Điền Từ & Tổng Đọc Hiểu) -->
      <div id="passageSelectorBar" class="hidden flex items-center gap-2 overflow-x-auto scrollbar-none py-1 bg-white dark:bg-slate-900 p-2 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-sm">
        <span class="text-[11px] font-black uppercase tracking-wider text-rose-600 dark:text-rose-400 flex items-center gap-1 flex-shrink-0 px-2">
          <span>📖</span> CHỌN BÀI:
        </span>
        <button onclick="setPassageIndex(1)" id="passage_subtab_1" class="px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 active-passage-tab">
          Bài 1 (Đề 1)
        </button>
        <button onclick="setPassageIndex(2)" id="passage_subtab_2" class="px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0">
          Bài 2 (Đề 2)
        </button>
        <button onclick="setPassageIndex(3)" id="passage_subtab_3" class="px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0">
          Bài 3 (Đề 3)
        </button>
        <button onclick="setPassageIndex(4)" id="passage_subtab_4" class="px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0">
          Bài 4 (Đề 4)
        </button>
        <button onclick="setPassageIndex(5)" id="passage_subtab_5" class="px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0">
          Bài 5 (Đề 5)
        </button>
      </div>

      <!-- QUESTIONS CONTAINER (Holds Passages + Question Cards) -->
      <div id="questionsContainer" class="flex flex-col gap-5 sm:gap-6">
        <!-- Rendered dynamically by JavaScript -->
      </div>

      <!-- PAGINATION -->
      <div id="paginationControls" class="flex items-center justify-between bg-white dark:bg-slate-900 p-3.5 rounded-2xl border border-slate-200 dark:border-slate-800 text-xs font-semibold">
        <button id="prevPageBtn" onclick="changePage(-1)" class="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 active:bg-slate-200">← Trang trước</button>
        <span id="pageInfo" class="text-slate-500 text-[11px] sm:text-xs">Trang 1 / 4</span>
        <button id="nextPageBtn" onclick="changePage(1)" class="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 active:bg-slate-200">Trang sau →</button>
      </div>

    </div>

    <!-- RIGHT: QUESTION PALETTE GRID (Visible on Desktop) -->
    <div id="paletteDesktopContainer" class="hidden lg:block w-72 flex-shrink-0">
      <div class="sticky top-[152px] bg-white dark:bg-slate-900 rounded-2xl p-4 border border-slate-200 dark:border-slate-800 shadow-sm flex flex-col gap-3.5 max-h-[calc(100vh-160px)] overflow-hidden">
        
        <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-2">
          <h3 class="font-black text-xs uppercase tracking-wider text-slate-700 dark:text-slate-300 flex items-center gap-1.5">
            <span>📑</span> BẢNG CÂU HỎI (<span id="paletteFilteredCount">0</span>)
          </h3>
          <span class="text-[10px] text-slate-400">1 - 50</span>
        </div>

        <!-- Legend -->
        <div class="flex items-center gap-2.5 text-[11px] text-slate-500 flex-wrap">
          <div class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-slate-200 dark:bg-slate-700 inline-block"></span> Chưa làm</div>
          <div class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-emerald-500 inline-block"></span> Đúng</div>
          <div class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-rose-500 inline-block"></span> Sai</div>
          <div class="flex items-center gap-1 text-rose-600 dark:text-rose-400 font-bold"><span class="w-2.5 h-2.5 rounded-full bg-amber-400 inline-block border border-rose-500"></span> 🚨 Sai ≥ 2 lần</div>
        </div>

        <!-- Palette Grid with Section Groups -->
        <div id="paletteGridDesktop" class="flex flex-col gap-3 overflow-y-auto pr-1 flex-1">
          <!-- Rendered dynamically -->
        </div>

        <!-- Shortcut Card to Tips -->
        <div class="bg-amber-50 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-900/40 rounded-xl p-3 text-[11px] text-amber-900 dark:text-amber-200 flex flex-col gap-1.5">
          <div class="font-bold flex items-center gap-1">
            <span>💡</span> BÍ QUYẾT QUA MÔN:
          </div>
          <p class="leading-relaxed">
            Xem trọn bộ <strong>21 công thức vàng & mẹo nhận diện 3s</strong> trong sổ tay!
          </p>
          <button onclick="setMode('tips')" class="mt-1 px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-white rounded-lg font-bold text-center transition-colors">
            Mở Sổ Tay Mẹo 3S ➔
          </button>
        </div>

      </div>
    </div>

  </main>

  <!-- MOBILE STICKY BOTTOM BAR -->
  <div id="mobileBottomBar" class="lg:hidden fixed bottom-0 left-0 right-0 z-40 bg-white/95 dark:bg-slate-900/95 backdrop-blur-md border-t border-slate-200 dark:border-slate-800 p-2.5 px-4 flex items-center justify-between shadow-xl pb-safe">
    <div class="flex items-center gap-2 text-xs font-bold text-slate-600 dark:text-slate-400">
      <span class="text-emerald-600 dark:text-emerald-400">✔ <span id="mobileStatCorrect">0</span></span>
      <span>•</span>
      <span class="text-rose-600 dark:text-rose-400">✖ <span id="mobileStatWrong">0</span></span>
    </div>

    <div class="flex items-center gap-2">
      <button onclick="toggleMobilePalette(true)" class="px-3.5 py-2 bg-brand-600 hover:bg-brand-700 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-md shadow-brand-500/25 active:scale-95 transition-transform">
        <span>📑</span> Bảng Câu (<span id="mobilePaletteBtnCount">50</span>)
      </button>
      <button onclick="setMode('tips')" class="px-2.5 py-2 bg-amber-500 hover:bg-amber-600 text-white rounded-xl text-xs font-bold flex items-center gap-1 active:scale-95 transition-transform" title="Sổ tay mẹo">
        <span>💡</span> Mẹo
      </button>
    </div>

    <button onclick="jumpToNextUnanswered()" class="px-3 py-2 bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-200 rounded-xl text-xs font-bold active:bg-slate-200 dark:active:bg-slate-700">
      Tiếp ➔
    </button>
  </div>

  <!-- MOBILE BOTTOM SHEET DRAWER FOR QUESTION PALETTE -->
  <div id="mobilePaletteDrawer" class="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm hidden flex flex-col justify-end transition-opacity">
    <div onclick="toggleMobilePalette(false)" class="flex-1"></div>
    <div class="bg-white dark:bg-slate-900 rounded-t-3xl max-h-[80vh] flex flex-col shadow-2xl border-t border-slate-200 dark:border-slate-800 overflow-hidden pb-safe">
      <div class="p-4 border-b border-slate-100 dark:border-slate-800 flex items-center justify-between">
        <div class="flex items-center gap-2">
          <div class="w-1 h-4 bg-brand-600 rounded-full"></div>
          <h3 class="font-black text-sm text-slate-900 dark:text-white uppercase tracking-wide">
            BẢNG CÂU HỎI (<span id="mobileDrawerCount">50</span> CÂU)
          </h3>
        </div>
        <button onclick="toggleMobilePalette(false)" class="w-8 h-8 rounded-full bg-slate-100 dark:bg-slate-800 text-slate-500 flex items-center justify-center text-sm font-bold">
          ✕
        </button>
      </div>
      <div id="paletteGridMobile" class="p-4 overflow-y-auto flex flex-col gap-3">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </div>

  <!-- QUICK PASSAGE PEEK MODAL (Zero-scroll passage viewer for Mobile & Evidence Highlight) -->
  <div id="quickPassageModal" class="fixed inset-0 z-50 bg-slate-900/70 backdrop-blur-sm hidden flex items-end sm:items-center justify-center sm:p-4">
    <div onclick="closeQuickPassageModal()" class="absolute inset-0"></div>
    <div class="relative z-10 bg-white dark:bg-slate-900 rounded-t-3xl sm:rounded-3xl max-w-3xl w-full max-h-[86vh] flex flex-col shadow-2xl border border-slate-200 dark:border-slate-800 overflow-hidden">
      <!-- Header -->
      <div class="px-4 sm:px-5 py-3.5 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-gradient-to-r from-indigo-50 to-slate-50 dark:from-indigo-950/50 dark:to-slate-900">
        <div class="flex items-center gap-2 min-w-0">
          <span class="text-xl flex-shrink-0">📖</span>
          <div class="min-w-0">
            <h3 id="quickPassageTitle" class="font-black text-xs sm:text-sm text-slate-900 dark:text-white truncate">ĐOẠN VĂN BÀI ĐỌC</h3>
            <p id="quickPassageSubtitle" class="text-[11px] text-slate-500 dark:text-slate-400 truncate">Xem nhanh không làm mất vị trí câu đang làm</p>
          </div>
        </div>
        <button onclick="closeQuickPassageModal()" class="w-8 h-8 rounded-full bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-300 flex items-center justify-center text-sm font-bold flex-shrink-0">✕</button>
      </div>

      <!-- Current Question Reminder Strip -->
      <div id="quickPassageQuestionBar" class="px-4 sm:px-5 py-2.5 bg-amber-50 dark:bg-amber-950/40 border-b border-amber-200 dark:border-amber-800/60 text-xs text-amber-950 dark:text-amber-100 font-semibold">
      </div>

      <!-- Scrollable Passage Body -->
      <div id="quickPassageBody" class="p-4 sm:p-6 overflow-y-auto flex-1 text-xs sm:text-sm text-slate-800 dark:text-slate-100 leading-loose font-sans">
      </div>

      <!-- Footer -->
      <div class="px-4 sm:px-5 py-3 border-t border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50 dark:bg-slate-950 pb-safe">
        <span id="quickPassageEvidenceHint" class="text-[11px] text-slate-500 dark:text-slate-400"></span>
        <button onclick="closeQuickPassageModal()" class="px-4 py-2 bg-brand-600 hover:bg-brand-700 text-white font-bold rounded-xl text-xs shadow-sm transition-all active:scale-95">
          Quay lại chọn đáp án ➔
        </button>
      </div>
    </div>
  </div>

  <!-- ANALYTICS & MISTAKES TRACKING MODAL -->
  <div id="analyticsModal" class="fixed inset-0 z-50 bg-slate-900/70 backdrop-blur-sm hidden flex items-center justify-center p-3 sm:p-4">
    <div class="bg-white dark:bg-slate-900 rounded-3xl max-w-3xl w-full max-h-[90vh] flex flex-col shadow-2xl border border-slate-200 dark:border-slate-800 overflow-hidden">
      
      <!-- Modal Header -->
      <div class="px-5 py-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-gradient-to-r from-indigo-50 to-slate-50 dark:from-indigo-950/40 dark:to-slate-900">
        <div class="flex items-center gap-2.5">
          <span class="text-2xl">📊</span>
          <div>
            <h3 class="font-black text-sm sm:text-base text-slate-900 dark:text-white flex items-center gap-2">
              SỔ THEO DÕI & PHÂN TÍCH LỖI SAI
              <span class="badge-pill bg-emerald-100 text-emerald-800 dark:bg-emerald-950/70 dark:text-emerald-300 text-[10px] font-mono">TỰ LƯU 100%</span>
            </h3>
            <p class="text-[11px] text-slate-500 dark:text-slate-400">Dữ liệu được lưu trực tiếp trên máy của bạn — Tải lại trang (F5) không bao giờ mất</p>
          </div>
        </div>
        <button onclick="toggleAnalyticsModal(false)" class="w-8 h-8 rounded-full bg-slate-200 dark:bg-slate-800 text-slate-500 hover:text-slate-800 dark:hover:text-white flex items-center justify-center text-sm font-bold transition-colors">✕</button>
      </div>

      <!-- Modal Body -->
      <div class="p-4 sm:p-6 overflow-y-auto flex-1 flex flex-col gap-5 text-xs">
        
        <!-- Stats Grid (4 Cards) -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
          <div class="p-3.5 bg-slate-50 dark:bg-slate-800/60 rounded-2xl border border-slate-200 dark:border-slate-700/80 flex flex-col">
            <span class="text-[11px] text-slate-500 font-semibold mb-1">Tổng câu đã làm</span>
            <div class="text-xl sm:text-2xl font-black text-slate-900 dark:text-white">
              <span id="modalStatAnswered">0</span><span class="text-xs text-slate-400 font-normal">/250</span>
            </div>
            <div class="text-[10px] text-brand-600 dark:text-brand-400 font-bold mt-1" id="modalStatPercent">0% hoàn thành</div>
          </div>

          <div class="p-3.5 bg-emerald-50 dark:bg-emerald-950/30 rounded-2xl border border-emerald-200 dark:border-emerald-800/60 flex flex-col">
            <span class="text-[11px] text-emerald-700 dark:text-emerald-400 font-semibold mb-1">Làm đúng ngay</span>
            <div class="text-xl sm:text-2xl font-black text-emerald-600 dark:text-emerald-400" id="modalStatCleanCorrect">
              0
            </div>
            <div class="text-[10px] text-emerald-600/80 dark:text-emerald-400/80 font-medium mt-1">Chưa từng sai lần nào</div>
          </div>

          <div class="p-3.5 bg-amber-50 dark:bg-amber-950/30 rounded-2xl border border-amber-200 dark:border-amber-800/60 flex flex-col">
            <span class="text-[11px] text-amber-700 dark:text-amber-400 font-semibold mb-1">Sai 1 lần</span>
            <div class="text-xl sm:text-2xl font-black text-amber-600 dark:text-amber-400" id="modalStatSingleWrong">
              0
            </div>
            <div class="text-[10px] text-amber-600/80 dark:text-amber-400/80 font-medium mt-1">Sơ suất / Cần lưu ý</div>
          </div>

          <div class="p-3.5 bg-rose-50 dark:bg-rose-950/30 rounded-2xl border border-rose-300 dark:border-rose-800/60 flex flex-col">
            <span class="text-[11px] text-rose-700 dark:text-rose-400 font-black mb-1 flex items-center gap-1">
              <span>🚨</span> BÁO ĐỘNG ĐỎ
            </span>
            <div class="text-xl sm:text-2xl font-black text-rose-600 dark:text-rose-400" id="modalStatHeavyWrong">
              0
            </div>
            <div class="text-[10px] text-rose-600/90 dark:text-rose-400/90 font-bold mt-1">Sai lặp lại ≥ 2 lần!</div>
          </div>
        </div>

        <!-- TOP REPEATED MISTAKES (CÂU HAY BỊ BẪY NHẤT) -->
        <div class="flex flex-col gap-2.5">
          <div class="flex items-center justify-between">
            <h4 class="font-black text-xs sm:text-sm text-slate-800 dark:text-slate-100 uppercase tracking-wide flex items-center gap-1.5">
              <span>🔥</span> TOP CÁC CÂU BẠN LÀM SAI NHIỀU NHẤT (CẦN ÔN NGAY)
            </h4>
            <span class="text-[11px] text-slate-400" id="modalTopCount">0 câu có tiền sử sai</span>
          </div>

          <div id="modalTopMistakesList" class="flex flex-col gap-2 max-h-60 overflow-y-auto pr-1">
            <!-- Rendered dynamically -->
          </div>
        </div>

        <!-- DATA MANAGEMENT & SYNC -->
        <div class="p-3.5 bg-slate-100 dark:bg-slate-800/80 rounded-2xl border border-slate-200 dark:border-slate-700 flex flex-col gap-2.5">
          <div class="font-bold text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
            <span>💾</span> QUẢN LÝ DỮ LIỆU & ĐỒNG BỘ TIẾN ĐỘ:
          </div>
          <p class="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
            Dữ liệu làm bài được lưu an toàn trên trình duyệt của máy bạn. Bạn có thể sao chép mã dữ liệu để đồng bộ sang điện thoại, hoặc xóa lịch sử nếu muốn cày lại từ đầu.
          </p>
          <div class="flex items-center gap-2 flex-wrap pt-1">
            <button onclick="exportUserData()" class="px-3 py-1.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-xs transition-colors shadow-sm flex items-center gap-1">
              <span>📋</span> Sao Chép Mã Tiến Độ
            </button>
            <button onclick="importUserData()" class="px-3 py-1.5 bg-slate-200 dark:bg-slate-700 hover:bg-slate-300 dark:hover:bg-slate-600 text-slate-800 dark:text-slate-200 font-bold rounded-xl text-xs transition-colors flex items-center gap-1">
              <span>📥</span> Nhập Mã Đồng Bộ
            </button>
            <button onclick="resetAllProgress()" class="ml-auto px-3 py-1.5 bg-rose-50 dark:bg-rose-950/40 text-rose-600 dark:text-rose-400 border border-rose-200 dark:border-rose-900/60 hover:bg-rose-100 font-bold rounded-xl text-xs transition-colors flex items-center gap-1">
              <span>🗑️</span> Xóa Tiến Độ (Làm lại từ 0)
            </button>
          </div>
        </div>

      </div>

      <!-- Modal Footer -->
      <div class="px-5 py-3 border-t border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50 dark:bg-slate-950">
        <button onclick="toggleAnalyticsModal(false); setMode('wrong')" class="px-3.5 py-2 bg-rose-600 hover:bg-rose-700 text-white font-bold rounded-xl text-xs shadow-md transition-all flex items-center gap-1.5">
          <span>❌</span> Mở Chế Độ Ôn Câu Hay Sai
        </button>
        <button onclick="toggleAnalyticsModal(false)" class="px-4 py-2 bg-slate-200 dark:bg-slate-800 hover:bg-slate-300 text-slate-700 dark:text-slate-300 font-bold rounded-xl text-xs transition-colors">
          Đóng
        </button>
      </div>

    </div>
  </div>

  <!-- ADMIN MANAGEMENT MODAL -->
  <div id="adminModal" class="fixed inset-0 z-50 bg-slate-900/70 backdrop-blur-sm hidden flex items-center justify-center p-3 sm:p-4">
    <div class="bg-white dark:bg-slate-900 rounded-3xl max-w-4xl w-full max-h-[90vh] flex flex-col shadow-2xl border border-slate-200 dark:border-slate-800 overflow-hidden">
      
      <div class="px-5 py-3.5 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between bg-slate-50 dark:bg-slate-950">
        <div class="flex items-center gap-2">
          <span class="text-xl">⚙️</span>
          <div>
            <h3 class="font-black text-sm sm:text-base text-slate-900 dark:text-white">BẢNG QUẢN TRỊ ADMIN</h3>
            <p class="text-[11px] text-slate-500">Chỉnh sửa câu hỏi, đáp án, dịch nghĩa, mẹo nhận biết</p>
          </div>
        </div>
        <button onclick="toggleAdminModal()" class="text-slate-400 hover:text-slate-600 dark:hover:text-white text-xl p-1">✕</button>
      </div>

      <div class="p-4 sm:p-6 overflow-y-auto flex-1 flex flex-col gap-5 text-xs">
        <div class="flex items-center justify-between gap-2.5 flex-wrap bg-slate-100 dark:bg-slate-800 p-3 rounded-2xl font-semibold">
          <div class="flex items-center gap-2">
            <button onclick="openAddQuestionForm()" class="px-3 py-1.5 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 font-bold flex items-center gap-1">
              <span>➕</span> Thêm câu
            </button>
            <button onclick="exportDataJSON()" class="px-3 py-1.5 bg-brand-600 text-white rounded-lg hover:bg-brand-700 flex items-center gap-1">
              <span>💾</span> Xuất JSON
            </button>
            <label class="px-3 py-1.5 bg-slate-200 dark:bg-slate-700 text-slate-700 dark:text-slate-200 rounded-lg cursor-pointer flex items-center gap-1">
              <span>📂</span> Nhập JSON
              <input type="file" id="importJsonInput" accept=".json" onchange="importDataJSON(event)" class="hidden">
            </label>
          </div>
          <button onclick="resetDefaultData()" class="px-2.5 py-1 text-rose-600 hover:bg-rose-50 dark:hover:bg-rose-950/40 rounded-lg">
            Khôi phục gốc
          </button>
        </div>

        <div class="flex flex-col gap-1.5">
          <label class="font-bold text-slate-700 dark:text-slate-300">Chọn câu hỏi cần chỉnh sửa:</label>
          <div class="flex items-center gap-2">
            <select id="adminQuestionSelect" onchange="loadQuestionToEdit(this.value)" class="flex-1 p-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 font-mono text-xs">
            </select>
            <button onclick="deleteSelectedQuestion()" class="px-3 py-2 bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300 rounded-xl font-bold hover:bg-rose-200">
              Xóa
            </button>
          </div>
        </div>

        <div id="adminEditForm" class="grid grid-cols-1 md:grid-cols-2 gap-3.5">
          <div class="flex flex-col gap-1 md:col-span-2">
            <label class="font-bold text-slate-700 dark:text-slate-300">Nội dung câu hỏi (Question Text):</label>
            <textarea id="editQuestionText" rows="2" class="p-2.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-900 dark:text-white font-medium"></textarea>
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-slate-700 dark:text-slate-300">Lựa chọn A:</label>
            <input type="text" id="editOptA" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800">
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-slate-700 dark:text-slate-300">Lựa chọn B:</label>
            <input type="text" id="editOptB" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800">
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-slate-700 dark:text-slate-300">Lựa chọn C:</label>
            <input type="text" id="editOptC" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800">
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-slate-700 dark:text-slate-300">Lựa chọn D:</label>
            <input type="text" id="editOptD" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800">
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-emerald-600 dark:text-emerald-400">Đáp án ĐÚNG (A, B, C, hoặc D):</label>
            <select id="editCorrectAnswer" class="p-2 rounded-lg border border-emerald-300 dark:border-emerald-700 bg-emerald-50 dark:bg-emerald-950/40 font-bold text-sm">
              <option value="A">A</option>
              <option value="B">B</option>
              <option value="C">C</option>
              <option value="D">D</option>
            </select>
          </div>
          <div class="flex flex-col gap-1">
            <label class="font-bold text-slate-700 dark:text-slate-300">Chủ điểm ngữ pháp / Từ vựng:</label>
            <input type="text" id="editTopic" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800">
          </div>
          <div class="flex flex-col gap-1 md:col-span-2">
            <label class="font-bold text-slate-700 dark:text-slate-300">Dịch nghĩa tiếng Việt nguyên câu:</label>
            <textarea id="editTrans" rows="2" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"></textarea>
          </div>
          <div class="flex flex-col gap-1 md:col-span-2">
            <label class="font-bold text-slate-700 dark:text-slate-300">Giải thích chi tiết TẠI SAO CHỌN:</label>
            <textarea id="editWhy" rows="2" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"></textarea>
          </div>
          <div class="flex flex-col gap-1 md:col-span-2">
            <label class="font-bold text-slate-700 dark:text-slate-300">Tại sao các đáp án khác SAI:</label>
            <textarea id="editWrong" rows="2" class="p-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"></textarea>
          </div>
          <div class="flex flex-col gap-1 md:col-span-2">
            <label class="font-bold text-amber-600 dark:text-amber-400">MẸO QUA MÔN 3s:</label>
            <textarea id="editTip" rows="2" class="p-2 rounded-lg border border-amber-300 dark:border-amber-700 bg-amber-50 dark:bg-amber-950/40 text-amber-900 dark:text-amber-200 font-semibold"></textarea>
          </div>
        </div>
      </div>

      <div class="px-5 py-3.5 border-t border-slate-200 dark:border-slate-800 flex items-center justify-end gap-2.5 bg-slate-50 dark:bg-slate-950">
        <button onclick="toggleAdminModal()" class="px-3.5 py-2 border border-slate-300 dark:border-slate-700 rounded-xl text-xs font-semibold text-slate-700 dark:text-slate-300">
          Đóng
        </button>
        <button onclick="saveAdminChanges()" class="px-4 py-2 bg-brand-600 hover:bg-brand-700 text-white rounded-xl text-xs font-bold shadow">
          Lưu Thay Đổi
        </button>
      </div>

    </div>
  </div>

  <!-- EMBEDDED JAVASCRIPT APP -->
  <script>
    const DEFAULT_DATA = ''' + json_data_str + ''';
    const ALL_TIPS = ''' + tips_data_str + ''';

    // Application State
    let questionsData = [];
    let userAnswers = {};
    let examAnswers = {}; // Independent session for Timed Exam (Never pre-filled)
    let currentExamTarget = 1; // 1, 2, 3, 4, 5, or 'mixed'
    let mixedExamQuestions = []; // Cached questions for Mixed Exam
    let questionStats = {}; // { [qId]: { wrongCount: 0, correctCount: 0, totalAttempts: 0, lastResult: 'correct'|'wrong', lastAnswered: string } }
    let mistakes = new Set();
    let currentMode = 'study'; // 'study' | 'exam' | 'wrong' | 'tips'
    let currentCatType = 'exam'; 
    let currentCatValue = 1;
    let searchQuery = '';
    let shuffleChoicesEnabled = true;
    let shuffledChoicesMap = {}; 
    let currentPage = 1;
    let examTimerInterval = null;
    let examSecondsRemaining = 60 * 60;
    let examSubmitted = false;

    // Wrong Mode Sub-filters
    let wrongSubFilter = 'all'; // 'all' (đang sai) | 'heavy' (sai >= 2 lần) | 'history' (tất cả từng sai) | 'fixed' (đã sửa đúng)
    let wrongSortOrder = 'most_wrong'; // 'most_wrong' | 'order'

    // Passage UX State (preserve sticky & scroll across re-renders)
    let pinnedPassageIds = new Set();
    let passageScrollTops = {};

    // Tips State
    let currentTipCategory = 'all';
    let tipsSearchQuery = '';

    function saveUserData() {
      try {
        localStorage.setItem('avcd6_user_answers', JSON.stringify(userAnswers));
        localStorage.setItem('avcd6_question_stats', JSON.stringify(questionStats));
        localStorage.setItem('avcd6_mistakes', JSON.stringify(Array.from(mistakes)));
      } catch(e) {
        console.error('Lỗi lưu LocalStorage:', e);
      }
    }

    function initApp() {
      // 1. Load Custom Questions or Default
      const stored = localStorage.getItem('avcd6_custom_data');
      if (stored) {
        try {
          questionsData = JSON.parse(stored);
        } catch(e) {
          questionsData = JSON.parse(JSON.stringify(DEFAULT_DATA));
        }
      } else {
        questionsData = JSON.parse(JSON.stringify(DEFAULT_DATA));
      }

      questionsData.forEach(q => {
        q.qNum = parseInt(q.qNum, 10);
        q.exam = parseInt(q.exam, 10);
      });

      questionsData.sort((a, b) => (a.exam - b.exam) || (a.qNum - b.qNum));

      // 2. Load User Answers (Persistent across reload / F5)
      const storedAnswers = localStorage.getItem('avcd6_user_answers');
      if (storedAnswers) {
        try {
          userAnswers = JSON.parse(storedAnswers);
        } catch(e) {
          userAnswers = {};
        }
      }

      // 3. Load Question Stats (Repeated mistake tracking)
      const storedStats = localStorage.getItem('avcd6_question_stats');
      if (storedStats) {
        try {
          questionStats = JSON.parse(storedStats);
        } catch(e) {
          questionStats = {};
        }
      }

      // 4. Load Active Mistakes
      const storedMistakes = localStorage.getItem('avcd6_mistakes');
      if (storedMistakes) {
        try {
          mistakes = new Set(JSON.parse(storedMistakes));
        } catch(e) {
          mistakes = new Set();
        }
      }

      // 5. Dark Mode
      if (localStorage.getItem('theme') === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
        document.documentElement.classList.add('dark');
        document.getElementById('themeIcon').textContent = '☀️';
      } else {
        document.documentElement.classList.remove('dark');
        document.getElementById('themeIcon').textContent = '🌙';
      }

      buildShuffledChoices();
      updateMistakesBadge();
      updateTipCategoryCounts();
      renderApp();
      populateAdminSelect();
    }

    function toggleDarkMode() {
      const isDark = document.documentElement.classList.toggle('dark');
      localStorage.setItem('theme', isDark ? 'dark' : 'light');
      document.getElementById('themeIcon').textContent = isDark ? '☀️' : '🌙';
    }

    function toggleMobilePalette(show) {
      const drawer = document.getElementById('mobilePaletteDrawer');
      if (show) {
        drawer.classList.remove('hidden');
      } else {
        drawer.classList.add('hidden');
      }
    }

    function escapeHtml(str) {
      if (!str) return '';
      return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    function formatReadingPassageHtml(passage, highlightEvidence = '') {
      if (!passage) return '';
      const paragraphs = passage.split(/\\n\\s*\\n/).map(p => p.trim()).filter(Boolean);
      const htmlParagraphs = paragraphs.map((para, idx) => {
        let paraHtml = escapeHtml(para);
        if (highlightEvidence && para.includes(highlightEvidence)) {
          const escapedEv = escapeHtml(highlightEvidence);
          paraHtml = paraHtml.replace(
            escapedEv,
            `<mark id="quickEvidenceMark" class="bg-amber-300 dark:bg-amber-400 text-slate-950 px-1.5 py-0.5 rounded-md font-bold ring-2 ring-amber-500 shadow-sm">${escapedEv}</mark>`
          );
        }
        return `
          <div class="mb-3 last:mb-0">
            <span class="inline-block mr-1.5 px-1.5 py-0.5 rounded-md bg-indigo-100 dark:bg-indigo-950 text-indigo-700 dark:text-indigo-300 font-bold text-[10px] font-mono align-middle">Đoạn ${idx + 1}</span>
            <span>${paraHtml}</span>
          </div>
        `;
      });
      return htmlParagraphs.join('');
    }

    function togglePassageSticky(passageId) {
      if (pinnedPassageIds.has(passageId)) {
        pinnedPassageIds.delete(passageId);
      } else {
        pinnedPassageIds.add(passageId);
      }
      const box = document.getElementById(`passageBox_${passageId}`);
      const btn = document.getElementById(`stickyBtn_${passageId}`);
      if (!box || !btn) return;

      const isSticky = pinnedPassageIds.has(passageId);
      box.classList.toggle('sticky', isSticky);
      box.classList.toggle('top-[128px]', isSticky);
      box.classList.toggle('z-20', isSticky);
      box.classList.toggle('max-h-[34vh]', isSticky);
      box.classList.toggle('overflow-y-auto', isSticky);
      box.classList.toggle('shadow-xl', isSticky);
      box.classList.toggle('border-amber-400', isSticky);

      btn.textContent = isSticky ? '📌 Đang ghim (Bấm tháo)' : '📌 Ghim lên trên';
      btn.className = isSticky
        ? 'md:hidden px-2.5 py-1 rounded-lg border border-amber-400 bg-amber-500 text-white font-bold text-[11px] shadow-sm'
        : 'md:hidden px-2.5 py-1 rounded-lg border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors';
    }

    function openQuickPassageModal(qId, forceHighlight = false) {
      const q = questionsData.find(item => item.id === qId) || (currentExamTarget === 'mixed' ? mixedExamQuestions.find(item => item.id === qId) : null);
      if (!q || !q.passage) return;

      const userChoice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
      const hasAnswered = !!userChoice;
      const canShowEvidence = forceHighlight || ((currentMode === 'study' || currentMode === 'wrong') && hasAnswered) || (currentMode === 'exam' && examSubmitted);

      const isCloze = q.part === 'CLOZE' || (q.qNum >= 31 && q.qNum <= 40);
      document.getElementById('quickPassageTitle').textContent = isCloze
        ? `ĐOẠN VĂN ĐIỀN TỪ • Đề ${q.exam} (Câu ${q.qNum})`
        : `BÀI ĐỌC HIỂU • Đề ${q.exam} (Đang xem Câu ${q.qNum})`;
      document.getElementById('quickPassageSubtitle').textContent = canShowEvidence && q.explanation?.evidence
        ? 'Đã tô sáng dẫn chứng trả lời trực tiếp trong bài!'
        : 'Đọc xong bấm Đóng để quay lại ngay câu đang làm';

      document.getElementById('quickPassageQuestionBar').innerHTML = isCloze
        ? `❓ Đang làm vị trí <strong>(${q.qNum})</strong>: Chọn từ điền vào chỗ trống tương ứng.`
        : `❓ Câu ${q.qNum}: <span class="font-bold">${escapeHtml(q.question)}</span>` + (q.explanation?.translation && canShowEvidence ? `<div class="text-[11px] text-amber-800 dark:text-amber-300 mt-0.5 font-normal">🇻🇳 ${escapeHtml(q.explanation.translation)}</div>` : '');

      const bodyEl = document.getElementById('quickPassageBody');
      if (isCloze) {
        const sameGroupQs = questionsData.filter(item => item.exam === q.exam && item.passage === q.passage);
        bodyEl.innerHTML = `<div class="whitespace-pre-line leading-loose">${formatInteractivePassage(q.passage, sameGroupQs)}</div>`;
      } else {
        const ev = (canShowEvidence && q.explanation?.evidence) ? q.explanation.evidence : '';
        bodyEl.innerHTML = formatReadingPassageHtml(q.passage, ev);
      }

      const hintEl = document.getElementById('quickPassageEvidenceHint');
      if (hintEl) {
        hintEl.textContent = (canShowEvidence && q.explanation?.evidence)
          ? '✨ Phần tô vàng chính là dẫn chứng trong bài!'
          : '💡 Mẹo: Quét từ khóa chính trong câu hỏi';
      }

      document.getElementById('quickPassageModal').classList.remove('hidden');

      if (canShowEvidence && q.explanation?.evidence) {
        setTimeout(() => {
          const mark = document.getElementById('quickEvidenceMark');
          if (mark) mark.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }, 80);
      } else {
        bodyEl.scrollTop = 0;
      }
    }

    function closeQuickPassageModal() {
      document.getElementById('quickPassageModal').classList.add('hidden');
    }

    function extractFocusSentence(passage, qNum) {
      if (!passage) return "";
      const regex = new RegExp(`([^.!?\\n]*\\(${qNum}\\)[^.!?\\n]*[.!?]?)`, 'i');
      const m = passage.match(regex);
      if (m) return m[1].trim();
      return "";
    }

    function formatInteractivePassage(passage, groupQuestions) {
      if (!passage) return "";
      let formatted = passage;

      groupQuestions.forEach(q => {
        const userChoice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
        let buttonHtml = "";

        if (!userChoice) {
          buttonHtml = `
            <button type="button" onclick="scrollToQuestion('${q.id}')" class="inline-flex items-center gap-1 mx-1 px-2.5 py-0.5 rounded-xl font-mono text-xs font-bold border border-amber-300 dark:border-amber-700/80 bg-amber-100 dark:bg-amber-950/70 text-amber-900 dark:text-amber-200 hover:scale-105 active:scale-95 cursor-pointer shadow-sm">
              <span>👉</span> (${q.qNum}) [ ... ? ... ]
            </button>
          `;
        } else {
          const chosenText = q.options[userChoice] || userChoice;
          if (currentMode === 'study' || (currentMode === 'exam' && examSubmitted)) {
            if (userChoice === q.correctAnswer) {
              buttonHtml = `
                <button type="button" onclick="scrollToQuestion('${q.id}')" class="inline-flex items-center gap-1 mx-1 px-2.5 py-0.5 rounded-xl font-mono text-xs font-black border border-emerald-500 bg-emerald-100 dark:bg-emerald-950/80 text-emerald-900 dark:text-emerald-200 hover:scale-105 active:scale-95 cursor-pointer shadow-sm">
                  <span>✔</span> (${q.qNum}) ${chosenText}
                </button>
              `;
            } else {
              buttonHtml = `
                <button type="button" onclick="scrollToQuestion('${q.id}')" class="inline-flex items-center gap-1 mx-1 px-2.5 py-0.5 rounded-xl font-mono text-xs font-black border border-rose-500 bg-rose-100 dark:bg-rose-950/80 text-rose-900 dark:text-rose-200 hover:scale-105 active:scale-95 cursor-pointer shadow-sm">
                  <span>✖</span> (${q.qNum}) ${chosenText}
                </button>
              `;
            }
          } else {
            buttonHtml = `
              <button type="button" onclick="scrollToQuestion('${q.id}')" class="inline-flex items-center gap-1 mx-1 px-2.5 py-0.5 rounded-xl font-mono text-xs font-black border border-brand-500 bg-brand-100 dark:bg-brand-950/80 text-brand-900 dark:text-brand-200 hover:scale-105 active:scale-95 cursor-pointer shadow-sm">
                (${q.qNum}) ${chosenText}
              </button>
            `;
          }
        }

        const blankRegex = new RegExp(`\\(${q.qNum}\\)\\s*_{2,}`, 'g');
        formatted = formatted.replace(blankRegex, buttonHtml);
      });

      // Cleanup remaining blanks if any
      formatted = formatted.replace(/\\((\\d+)\\)\\s*_{2,}/g, '<span class="opacity-60 bg-slate-200 dark:bg-slate-800 text-slate-700 dark:text-slate-300 px-1.5 py-0.5 rounded text-[11px] font-mono font-bold">($1) ___</span>');
      return formatted;
    }

    function setMode(mode) {
      currentMode = mode;
      
      const studyBtn = document.getElementById('modeStudyBtn');
      const examBtn = document.getElementById('modeExamBtn');
      const wrongBtn = document.getElementById('modeWrongBtn');
      const tipsBtn = document.getElementById('modeTipsBtn');
      const examBar = document.getElementById('examBar');
      const examResultBanner = document.getElementById('examResultBanner');
      
      const navTabs = document.getElementById('navTabsContainer');
      const viewBanner = document.getElementById('viewBanner');
      const questionList = document.getElementById('questionListContainer');
      const desktopPalette = document.getElementById('paletteDesktopContainer');
      const tipsContainer = document.getElementById('tipsViewContainer');
      const clozeGuide = document.getElementById('clozeGuideBox');
      const transGuide = document.getElementById('transformationGuideBox');
      const readingGuide = document.getElementById('readingGuideBox');
      const passageBar = document.getElementById('passageSelectorBar');

      [studyBtn, examBtn, wrongBtn, tipsBtn].forEach(b => {
        if (b) {
          b.className = 'px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white whitespace-nowrap';
        }
      });

      if (mode === 'tips') {
        tipsBtn.className = 'px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 bg-amber-500 text-white shadow-sm font-bold whitespace-nowrap';
        examBar.classList.add('hidden');
        examResultBanner.classList.add('hidden');
        clearInterval(examTimerInterval);

        if (navTabs) navTabs.classList.add('hidden');
        if (questionList) questionList.classList.add('hidden');
        if (desktopPalette) desktopPalette.classList.add('hidden');
        if (clozeGuide) clozeGuide.classList.add('hidden');
        if (transGuide) transGuide.classList.add('hidden');
        if (readingGuide) readingGuide.classList.add('hidden');
        if (passageBar) passageBar.classList.add('hidden');
        if (tipsContainer) {
          tipsContainer.classList.remove('hidden');
          renderTips();
        }
        window.scrollTo({ top: 0, behavior: 'smooth' });
        return;
      }

      if (tipsContainer) tipsContainer.classList.add('hidden');
      if (questionList) questionList.classList.remove('hidden');
      if (desktopPalette) desktopPalette.classList.remove('hidden');

      if (mode === 'study') {
        studyBtn.className = 'px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 bg-white dark:bg-slate-800 text-brand-600 dark:text-brand-400 shadow-sm font-bold whitespace-nowrap';
        if (navTabs) navTabs.classList.remove('hidden');
        examBar.classList.add('hidden');
        examResultBanner.classList.add('hidden');
        clearInterval(examTimerInterval);
      } else if (mode === 'exam') {
        examBtn.className = 'px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 bg-white dark:bg-slate-800 text-brand-600 dark:text-brand-400 shadow-sm font-bold whitespace-nowrap';
        if (navTabs) navTabs.classList.add('hidden');
        examBar.classList.remove('hidden');
        startExam();
        return;
      } else if (mode === 'wrong') {
        wrongBtn.className = 'px-2.5 sm:px-3 py-1.5 rounded-lg transition-all flex items-center gap-1 bg-white dark:bg-slate-800 text-brand-600 dark:text-brand-400 shadow-sm font-bold whitespace-nowrap';
        if (navTabs) navTabs.classList.remove('hidden');
        examBar.classList.add('hidden');
        examResultBanner.classList.add('hidden');
        clearInterval(examTimerInterval);
        // Default to showing mistakes across ALL 5 exams unless user filters
        currentCatType = 'all';
        currentCatValue = 'all';
        document.querySelectorAll('.cat-tab').forEach(el => el.classList.remove('active-tab'));
        const allTab = document.getElementById('tab_all_all');
        if (allTab) allTab.classList.add('active-tab');
      }

      currentPage = 1;
      renderApp();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function startExam() {
      examSubmitted = false;
      examAnswers = {}; // Fresh session, 0 pre-filled answers
      examSecondsRemaining = 60 * 60;
      currentPage = 1;
      document.getElementById('examResultBanner').classList.add('hidden');
      clearInterval(examTimerInterval);

      if (currentExamTarget === 'mixed') {
        mixedExamQuestions = generateRandomMixedExam();
      }

      // Update exam selector pill styles
      for (let i = 1; i <= 5; i++) {
        const btn = document.getElementById(`exam_tab_${i}`);
        if (btn) {
          if (currentExamTarget === i) {
            btn.className = 'px-3 py-1 rounded-xl text-xs font-bold border border-brand-600 bg-brand-600 text-white shadow-sm flex-shrink-0';
          } else {
            btn.className = 'px-3 py-1 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 flex-shrink-0';
          }
        }
      }
      const mixedBtn = document.getElementById('exam_tab_mixed');
      if (mixedBtn) {
        if (currentExamTarget === 'mixed') {
          mixedBtn.className = 'px-3.5 py-1 rounded-xl text-xs font-black border border-purple-600 bg-gradient-to-r from-purple-600 to-indigo-600 text-white shadow-md flex-shrink-0 flex items-center gap-1';
        } else {
          mixedBtn.className = 'px-3.5 py-1 rounded-xl text-xs font-black border border-purple-300 dark:border-purple-800 bg-purple-50 dark:bg-purple-950/40 text-purple-700 dark:text-purple-300 hover:bg-purple-100 dark:hover:bg-purple-900/40 flex-shrink-0 flex items-center gap-1';
        }
      }

      examTimerInterval = setInterval(() => {
        examSecondsRemaining--;
        if (examSecondsRemaining <= 0) {
          clearInterval(examTimerInterval);
          submitExam(true);
        } else {
          const mins = Math.floor(examSecondsRemaining / 60);
          const secs = examSecondsRemaining % 60;
          document.getElementById('timerText').textContent = 
            `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
        }
      }, 1000);

      renderApp();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function submitExam(forceAutoSubmit = false) {
      if (examSubmitted) return;

      const filtered = getFilteredQuestions();
      const answeredCount = filtered.filter(q => !!examAnswers[q.id]).length;

      if (!forceAutoSubmit && examSecondsRemaining > 0) {
        if (answeredCount === 0) {
          if (!confirm('Bạn chưa chọn đáp án nào cả! Bạn vẫn muốn nộp bài với 0 điểm chứ?')) return;
        } else if (answeredCount < filtered.length) {
          if (!confirm(`Bạn mới làm ${answeredCount}/${filtered.length} câu. Các câu bỏ trống sẽ tính 0 điểm.\nBạn có chắc chắn muốn nộp bài ngay bây giờ không?`)) return;
        }
      }

      examSubmitted = true;
      clearInterval(examTimerInterval);

      let correct = 0;
      filtered.forEach(q => {
        const chosen = examAnswers[q.id];
        if (!chosen) return; // Unanswered doesn't pollute mistake history

        if (!questionStats[q.id]) {
          questionStats[q.id] = { wrongCount: 0, correctCount: 0, totalAttempts: 0 };
        }
        questionStats[q.id].totalAttempts = (questionStats[q.id].totalAttempts || 0) + 1;
        questionStats[q.id].lastAnswered = new Date().toISOString();

        if (chosen === q.correctAnswer) {
          correct++;
          questionStats[q.id].correctCount = (questionStats[q.id].correctCount || 0) + 1;
          questionStats[q.id].lastResult = 'correct';
          mistakes.delete(q.id);
        } else {
          mistakes.add(q.id);
          questionStats[q.id].wrongCount = (questionStats[q.id].wrongCount || 0) + 1;
          questionStats[q.id].lastResult = 'wrong';
        }
      });
      saveUserData();
      updateMistakesBadge();

      const total = filtered.length;
      const score = (correct / total) * 10;
      const percentage = Math.round((correct / total) * 100);

      const banner = document.getElementById('examResultBanner');
      banner.classList.remove('hidden');
      document.getElementById('examResultTitle').textContent = `Bạn đạt ${score.toFixed(1)} / 10 điểm!`;
      
      let passText = score >= 5.0 ? "ĐỖ QUA MÔN XUẤT SẮC! 🎉" : "CẦN ÔN LẠI ĐỂ QUA MÔN! 💪";
      document.getElementById('examResultDesc').textContent = 
        `Số câu đúng: ${correct}/${total} • Tỷ lệ chính xác: ${percentage}% • KẾT QUẢ: ${passText}`;

      renderApp();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function reviewMistakesAfterExam() {
      setMode('wrong');
    }

    function toggleShuffleChoices() {
      shuffleChoicesEnabled = !shuffleChoicesEnabled;
      const dot = document.getElementById('shuffleChoicesStatus');
      dot.className = shuffleChoicesEnabled ? 'w-2 h-2 rounded-full bg-emerald-500 inline-block' : 'w-2 h-2 rounded-full bg-slate-300 dark:bg-slate-700 inline-block';
      buildShuffledChoices();
      renderApp();
    }

    function buildShuffledChoices() {
      shuffledChoicesMap = {};
      questionsData.forEach(q => {
        const originalKeys = ['A', 'B', 'C', 'D'];
        let keysToUse = [...originalKeys];
        
        if (shuffleChoicesEnabled) {
          for (let i = keysToUse.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [keysToUse[i], keysToUse[j]] = [keysToUse[j], keysToUse[i]];
          }
        }

        shuffledChoicesMap[q.id] = keysToUse.map((origKey, idx) => ({
          displayKey: ['A', 'B', 'C', 'D'][idx],
          originalKey: origKey,
          text: q.options[origKey],
          meaning: q.choice_breakdown ? q.choice_breakdown[origKey] : ''
        }));
      });
    }

    function selectCategory(type, val) {
      currentCatType = type;
      currentCatValue = val;
      currentPage = 1;

      document.querySelectorAll('.cat-tab').forEach(el => el.classList.remove('active-tab'));

      const activeBtnId = type === 'exam' ? `tab_exam_${val}` : (type === 'part' ? `tab_part_${val}` : `tab_all_all`);
      const activeBtn = document.getElementById(activeBtnId);
      if (activeBtn) activeBtn.classList.add('active-tab');

      if (currentMode === 'tips') {
        setMode('study');
      } else {
        renderApp();
      }
    }

    function setPassageIndex(pageIndex) {
      currentPage = pageIndex;
      renderApp();
      window.scrollTo({ top: 120, behavior: 'smooth' });
    }

    
    // ==========================================
    // EXAM MODE & MIXED EXAM GENERATOR
    // ==========================================
    function generateRandomMixedExam() {
      // Helper to pick N random items from an array
      function pickRandomN(array, n) {
        const shuffled = [...array].sort(() => 0.5 - Math.random());
        return shuffled.slice(0, n);
      }

      const vocabPool = questionsData.filter(q => q.part === 'VOCABULARY');
      const grammarPool = questionsData.filter(q => q.part === 'GRAMMAR');
      const transPool = questionsData.filter(q => q.part === 'TRANSFORMATION');

      const chosenVocab = pickRandomN(vocabPool, 10);
      const chosenGrammar = pickRandomN(grammarPool, 10);
      const chosenTrans = pickRandomN(transPool, 10);

      // Pick 1 random exam (1 to 5) for Cloze Test intact
      const randomClozeExam = Math.floor(Math.random() * 5) + 1;
      const chosenCloze = questionsData.filter(q => q.exam === randomClozeExam && q.part === 'CLOZE');
      chosenCloze.sort((a, b) => a.qNum - b.qNum);

      // Pick 1 random exam (1 to 5) for Reading Comprehension intact
      const randomReadingExam = Math.floor(Math.random() * 5) + 1;
      const chosenReading = questionsData.filter(q => q.exam === randomReadingExam && q.part === 'READING');
      chosenReading.sort((a, b) => a.qNum - b.qNum);

      const mixedList = [];

      // Q1 - 10: Từ Vựng
      chosenVocab.forEach((q, idx) => {
        mixedList.push({
          ...q,
          displayNum: idx + 1,
          partName: "Từ Vựng (Tổng hợp 5 đề)"
        });
      });

      // Q11 - 20: Ngữ Pháp
      chosenGrammar.forEach((q, idx) => {
        mixedList.push({
          ...q,
          displayNum: 10 + idx + 1,
          partName: "Ngữ Pháp (Tổng hợp 5 đề)"
        });
      });

      // Q21 - 30: Viết Lại Câu
      chosenTrans.forEach((q, idx) => {
        mixedList.push({
          ...q,
          displayNum: 20 + idx + 1,
          partName: "Viết Lại Câu (Tổng hợp 5 đề)"
        });
      });

      // Q31 - 40: Điền Từ (Trọn vẹn 1 bài đọc của 1 đề)
      chosenCloze.forEach((q, idx) => {
        mixedList.push({
          ...q,
          displayNum: 30 + idx + 1,
          partName: `Điền Từ (Trọn vẹn Bài đọc Đề ${randomClozeExam})`
        });
      });

      // Q41 - 50: Đọc Hiểu (Trọn vẹn 1 bài đọc của 1 đề)
      chosenReading.forEach((q, idx) => {
        mixedList.push({
          ...q,
          displayNum: 40 + idx + 1,
          partName: `Đọc Hiểu (Trọn vẹn Bài đọc Đề ${randomReadingExam})`
        });
      });

      return mixedList;
    }

    function resetCurrentViewQuestions() {
      const filtered = getFilteredQuestions();
      if (filtered.length === 0) return;

      let targetName = currentCatType === 'exam' ? `Đề ${currentCatValue}` : 'danh sách này';
      if (!confirm(`Bạn có muốn xóa toàn bộ đáp án đã chọn của ${targetName} (${filtered.length} câu) để làm lại từ đầu không có đáp án sẵn không?\n(Số lần sai tích lũy trong Sổ Lỗi Sai vẫn được giữ nguyên an toàn).`)) {
        return;
      }

      filtered.forEach(q => {
        delete userAnswers[q.id];
      });
      saveUserData();
      currentPage = 1;
      renderApp();
      alert(`Đã làm mới ${filtered.length} câu của ${targetName}! Bây giờ bạn có thể làm lại mà không có đáp án sẵn.`);
    }

    function switchExamTarget(target) {
      if (currentMode === 'exam' && !examSubmitted && Object.keys(examAnswers).length > 0) {
        if (!confirm('Bạn đang làm bài thi. Bạn có muốn đổi sang đề khác và làm lại từ đầu không?')) {
          return;
        }
      }
      currentExamTarget = target;
      startExam();
    }

    function restartCurrentExam() {
      if (confirm(`Bạn có chắc chắn muốn làm lại đề thi này từ đầu không?\nToàn bộ đáp án đã chọn sẽ được làm mới và đồng hồ đếm ngược sẽ quay lại 60:00.`)) {
        startExam();
      }
    }

    function getFilteredQuestions() {
      if (currentMode === 'exam') {
        if (currentExamTarget === 'mixed') {
          return mixedExamQuestions;
        } else {
          const examNum = parseInt(currentExamTarget, 10) || 1;
          const list = questionsData.filter(q => q.exam === examNum);
          list.sort((a, b) => a.qNum - b.qNum);
          return list;
        }
      }

      let list = [...questionsData];

      if (currentMode === 'wrong') {
        if (wrongSubFilter === 'heavy') {
          // Báo động: Sai từ 2 lần trở lên
          list = list.filter(q => (questionStats[q.id]?.wrongCount || 0) >= 2);
        } else if (wrongSubFilter === 'fixed') {
          // Từng sai nhưng hiện tại đã sửa đúng
          list = list.filter(q => (questionStats[q.id]?.wrongCount || 0) > 0 && userAnswers[q.id] === q.correctAnswer);
        } else if (wrongSubFilter === 'history') {
          // Mọi câu từng sai trong lịch sử
          list = list.filter(q => (questionStats[q.id]?.wrongCount || 0) > 0);
        } else {
          // Mặc định: các câu đang sai (chưa sửa đúng)
          list = list.filter(q => mistakes.has(q.id) || (userAnswers[q.id] && userAnswers[q.id] !== q.correctAnswer));
        }

        if (wrongSortOrder === 'most_wrong') {
          list.sort((a, b) => {
            const wA = questionStats[a.id]?.wrongCount || 0;
            const wB = questionStats[b.id]?.wrongCount || 0;
            if (wB !== wA) return wB - wA;
            return (a.exam - b.exam) || (a.qNum - b.qNum);
          });
          return list;
        }
      }

      if (currentCatType === 'exam') {
        list = list.filter(q => q.exam === parseInt(currentCatValue, 10));
      } else if (currentCatType === 'part') {
        list = list.filter(q => q.part === currentCatValue);
      }

      if (searchQuery.trim() !== '') {
        const q = searchQuery.toLowerCase();
        list = list.filter(item => 
          item.question.toLowerCase().includes(q) ||
          item.options.A.toLowerCase().includes(q) ||
          item.options.B.toLowerCase().includes(q) ||
          item.options.C.toLowerCase().includes(q) ||
          item.options.D.toLowerCase().includes(q) ||
          (item.explanation?.translation && item.explanation.translation.toLowerCase().includes(q))
        );
      }

      list.sort((a, b) => (a.exam - b.exam) || (a.qNum - b.qNum));
      return list;
    }

    function getWrongReason(q, chosenOrigKey, displayKey) {
      const shownKey = displayKey || chosenOrigKey;
      if (q.choice_breakdown && q.choice_breakdown[chosenOrigKey]) {
        return `Lựa chọn '${shownKey}' (${q.options[chosenOrigKey]}): ${q.choice_breakdown[chosenOrigKey]}`;
      }
      if (q.explanation?.wrong) {
        return q.explanation.wrong;
      }
      return `Lựa chọn '${shownKey}' (${q.options[chosenOrigKey]}) không đúng ngữ cảnh câu, sai thì động từ hoặc sai cấu trúc so với đáp án chính xác.`;
    }

    function selectAnswer(qId, chosenOriginalKey) {
      if (currentMode === 'exam') {
        if (examSubmitted) return;
        examAnswers[qId] = chosenOriginalKey;
        renderApp();
        return;
      }

      userAnswers[qId] = chosenOriginalKey;
      const q = questionsData.find(item => item.id === qId);

      if (q) {
        if (!questionStats[qId]) {
          questionStats[qId] = { wrongCount: 0, correctCount: 0, totalAttempts: 0 };
        }
        const stat = questionStats[qId];
        stat.totalAttempts = (stat.totalAttempts || 0) + 1;
        stat.lastAnswered = new Date().toISOString();

        if (chosenOriginalKey !== q.correctAnswer) {
          stat.wrongCount = (stat.wrongCount || 0) + 1;
          stat.lastResult = 'wrong';
          mistakes.add(qId);
        } else {
          stat.correctCount = (stat.correctCount || 0) + 1;
          stat.lastResult = 'correct';
          mistakes.delete(qId);
        }

        saveUserData();
        updateMistakesBadge();
      }

      renderApp();

      if (currentMode === 'study' || currentMode === 'wrong') {
        setTimeout(() => {
          const banner = document.getElementById(`feedback_${qId}`);
          if (banner) {
            banner.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
          }
        }, 50);
      }
    }

    function retrySingleQuestion(qId) {
      if (userAnswers[qId]) {
        delete userAnswers[qId];
        saveUserData();
        renderApp();
        setTimeout(() => {
          const el = document.getElementById(`card_${qId}`);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }, 50);
      }
    }

    function retryAllWrongQuestions() {
      const filtered = getFilteredQuestions();
      if (filtered.length === 0) {
        alert('Không có câu nào trong danh sách hiện tại để làm lại!');
        return;
      }
      if (!confirm(`Bạn có muốn làm lại ${filtered.length} câu trong danh sách này không?\n(Đáp án đã chọn của các câu này sẽ được mở lại để bạn chọn lại từ đầu, số lần sai tích luỹ vẫn được lưu để tiếp tục theo dõi).`)) {
        return;
      }
      filtered.forEach(q => {
        delete userAnswers[q.id];
      });
      saveUserData();
      currentPage = 1;
      renderApp();
      alert(`Đã mở lại ${filtered.length} câu hỏi. Hãy bắt đầu chọn lại đáp án!`);
    }

    function setWrongSubFilter(filterVal) {
      wrongSubFilter = filterVal;
      currentPage = 1;
      renderApp();
    }

    function setWrongSortOrder(sortVal) {
      wrongSortOrder = sortVal;
      currentPage = 1;
      renderApp();
    }

    function saveMistakes() {
      saveUserData();
    }

    function updateMistakesBadge() {
      const badge = document.getElementById('wrongCountBadge');
      if (badge) badge.textContent = mistakes.size;
    }

    function getPageSize() {
      const isPassageSection = currentCatType === 'part' && (currentCatValue === 'CLOZE' || currentCatValue === 'READING');
      return (isPassageSection || currentMode === 'exam') ? 10 : 15;
    }

    function scrollToQuestion(qId) {
      toggleMobilePalette(false);

      const filtered = getFilteredQuestions();
      const pageSize = getPageSize();

      const idx = filtered.findIndex(q => q.id === qId);
      if (idx !== -1) {
        const targetPage = Math.floor(idx / pageSize) + 1;
        if (targetPage !== currentPage) {
          currentPage = targetPage;
          renderApp();
        }
        setTimeout(() => {
          const el = document.getElementById(`card_${qId}`);
          if (el) {
            el.scrollIntoView({ behavior: 'smooth', block: 'center' });
            el.classList.add('ring-2', 'ring-brand-500');
            setTimeout(() => el.classList.remove('ring-2', 'ring-brand-500'), 1500);
          }
        }, 120);
      }
    }

    function jumpToNextUnanswered() {
      const filtered = getFilteredQuestions();
      const nextQ = filtered.find(q => {
        const ch = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
        return !ch;
      });
      if (nextQ) {
        scrollToQuestion(nextQ.id);
      } else {
        alert('Chúc mừng! Bạn đã hoàn thành tất cả câu hỏi trong mục này!');
      }
    }

    function changePage(delta) {
      const filtered = getFilteredQuestions();
      const pageSize = getPageSize();
      const totalPages = Math.ceil(filtered.length / pageSize) || 1;
      currentPage = Math.max(1, Math.min(totalPages, currentPage + delta));
      renderApp();
      window.scrollTo({ top: 100, behavior: 'smooth' });
    }

    // ==========================================
    // GROUPING QUESTIONS BY PASSAGE
    // ==========================================
    function groupQuestionsForDisplay(questionsList) {
      const result = [];
      let currentPassageGroup = null;

      for (const q of questionsList) {
        const hasPassage = !!q.passage && q.passage.trim().length > 0;
        
        if (hasPassage) {
          if (currentPassageGroup && 
              currentPassageGroup.exam === q.exam && 
              currentPassageGroup.part === q.part && 
              currentPassageGroup.passage === q.passage) {
            currentPassageGroup.questions.push(q);
          } else {
            currentPassageGroup = {
              isPassage: true,
              id: `passage_${q.exam}_${q.part}_${q.qNum}`,
              exam: q.exam,
              part: q.part,
              partName: q.partName || (q.part === 'CLOZE' ? 'Điền từ (Cloze Test)' : 'Đọc hiểu (Reading)'),
              passage: q.passage,
              questions: [q]
            };
            result.push(currentPassageGroup);
          }
        } else {
          currentPassageGroup = null;
          result.push({
            isPassage: false,
            question: q
          });
        }
      }

      return result;
    }

    function renderSingleQuestionCard(q, isInsidePassageBlock) {
      const userChoice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
      const hasAnswered = !!userChoice;
      const isCorrect = userChoice === q.correctAnswer;
      const choices = shuffledChoicesMap[q.id] || [];

      const showAnswerDetail = (currentMode === 'study' && hasAnswered) || (currentMode === 'wrong' && hasAnswered) || (currentMode === 'exam' && examSubmitted);
      const chosenObj = userChoice ? choices.find(c => c.originalKey === userChoice) : null;
      const correctObj = choices.find(c => c.originalKey === q.correctAnswer);
      const displayUserKey = chosenObj ? chosenObj.displayKey : userChoice;
      const displayCorrectKey = correctObj ? correctObj.displayKey : q.correctAnswer;

      const correctText = q.options[q.correctAnswer] || '';
      const userChoiceText = userChoice ? (q.options[userChoice] || '') : '';
      const specificWrongReason = userChoice ? getWrongReason(q, userChoice, displayUserKey) : '';

      const isCloze = q.part === 'CLOZE' || (q.qNum >= 31 && q.qNum <= 40);
      const focusSentence = isCloze ? extractFocusSentence(q.passage, q.qNum) : "";
      const isMixedExam = currentMode === 'exam' && currentExamTarget === 'mixed';
      const shownQNum = (isMixedExam && q.displayNum) ? q.displayNum : q.qNum;

      // Repeat Mistake Tracking Badge
      const stat = questionStats[q.id] || { wrongCount: 0, correctCount: 0, totalAttempts: 0 };
      let mistakeBadgeHtml = "";

      if (stat.wrongCount >= 2) {
        if (!userChoice || userChoice !== q.correctAnswer) {
          mistakeBadgeHtml = `<span class="badge-pill bg-rose-600 text-white font-black animate-pulse shadow-sm flex items-center gap-1"><span>🚨</span> BÁO ĐỘNG: ĐÃ SAI ${stat.wrongCount} LẦN!</span>`;
        } else {
          mistakeBadgeHtml = `<span class="badge-pill bg-emerald-600 text-white font-bold shadow-sm flex items-center gap-1"><span>🎉</span> ĐÃ SỬA ĐÚNG! (Từng sai ${stat.wrongCount} lần)</span>`;
        }
      } else if (stat.wrongCount === 1) {
        if (!userChoice || userChoice !== q.correctAnswer) {
          mistakeBadgeHtml = `<span class="badge-pill bg-amber-500 text-white font-bold shadow-sm flex items-center gap-1"><span>⚠️</span> Đã sai 1 lần</span>`;
        } else {
          mistakeBadgeHtml = `<span class="badge-pill bg-teal-600 text-white font-bold shadow-sm flex items-center gap-1"><span>✔</span> Đã sửa đúng (Từng sai 1 lần)</span>`;
        }
      } else if (userChoice && userChoice === q.correctAnswer) {
        mistakeBadgeHtml = `<span class="badge-pill bg-emerald-100 text-emerald-800 dark:bg-emerald-950/70 dark:text-emerald-300 font-bold">✔ Đã làm đúng</span>`;
      }

      return `
        <div id="card_${q.id}" class="bg-white dark:bg-slate-900 rounded-2xl p-4 sm:p-5 border ${isInsidePassageBlock ? 'border-slate-200/90 dark:border-slate-800' : 'border-slate-200/90 dark:border-slate-800'} shadow-sm transition-all flex flex-col">
          
          <!-- Header info -->
          <div class="flex items-center justify-between gap-2 mb-2.5 flex-wrap">
            <div class="flex items-center gap-2 flex-wrap">
              <span class="w-7 h-7 rounded-lg bg-brand-50 dark:bg-brand-950/70 border border-brand-200 dark:border-brand-800 flex items-center justify-center font-mono font-bold text-brand-600 dark:text-brand-400 text-xs">
                ${shownQNum}
              </span>
              <span class="badge-pill bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">
                ${isMixedExam ? `Nguồn: Đề ${q.exam} (Câu ${q.qNum}) • ${q.partName}` : `Đề ${q.exam} • ${q.partName || q.part}`}
              </span>
              ${mistakeBadgeHtml}
            </div>
            <div class="flex items-center gap-1.5 flex-wrap">
              ${isInsidePassageBlock ? `
                <button type="button" onclick="openQuickPassageModal('${q.id}')" class="px-2.5 py-1 rounded-lg bg-indigo-50 hover:bg-indigo-100 dark:bg-indigo-950/70 dark:hover:bg-indigo-900/70 border border-indigo-200 dark:border-indigo-800 text-indigo-700 dark:text-indigo-300 text-[11px] font-bold flex items-center gap-1 shadow-sm active:scale-95 transition-all" title="Mở nhanh đoạn văn ngay tại đây (không cần lướt lên)">
                  <span>📖</span> <span>Đọc đoạn văn</span>
                </button>
              ` : ''}
              ${q.explanation?.topic ? `
                <span class="text-[10px] font-bold text-brand-700 dark:text-brand-300 bg-brand-50 dark:bg-brand-950/60 px-2.5 py-1 rounded-lg border border-brand-200/80 dark:border-brand-800">
                  ${q.explanation.topic}
                </span>
              ` : ''}
            </div>
          </div>

          <!-- FOCUS SENTENCE BANNER: Shown for Cloze questions (NHÌN TRƯỚC NGÓ SAU 3S) -->
          ${focusSentence ? `
            <div class="mb-3.5 p-3 bg-gradient-to-r from-amber-50 to-orange-50 dark:from-amber-950/40 dark:to-orange-950/30 border-2 border-amber-300 dark:border-amber-700/80 rounded-2xl shadow-sm flex flex-col gap-1.5">
              <div class="flex items-center justify-between">
                <div class="text-[10px] sm:text-[11px] font-black uppercase tracking-wider text-amber-900 dark:text-amber-300 flex items-center gap-1.5">
                  <span class="text-sm">🎯</span> CÂU CHỨA CHỖ TRỐNG CẦN ĐIỀN:
                </div>
                <span class="badge-pill bg-amber-200 text-amber-900 dark:bg-amber-800 dark:text-amber-100 text-[9px] font-mono font-bold">Vị trí (${q.qNum})</span>
              </div>
              <div class="text-xs sm:text-sm font-semibold text-slate-900 dark:text-slate-100 leading-relaxed font-sans pl-1">
                "${focusSentence.replace(new RegExp(`\\(${q.qNum}\\)\\s*_{2,}`, 'g'), `<mark class="bg-amber-400 text-amber-950 px-2 py-0.5 rounded-lg font-black shadow-sm ring-2 ring-amber-500 inline-block my-0.5">👉 (${q.qNum}) [ _____ ? _____ ] 👈</mark>`)}"
              </div>
            </div>
          ` : ''}

          <!-- Question prompt text -->
          <h4 class="text-sm font-semibold text-slate-900 dark:text-white leading-relaxed mb-3.5">
            ${isCloze ? `Chọn từ thích hợp điền vào vị trí <strong class="text-amber-600 dark:text-amber-400 font-mono text-base font-black">(${q.qNum})</strong>:` : q.question}
          </h4>

          <!-- Options Grid (Clean, Touch-Friendly) -->
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 sm:gap-2.5">
            ${choices.map(c => {
              let btnStyle = "border-slate-200 dark:border-slate-800 hover:border-brand-400 dark:hover:border-brand-600 bg-slate-50/70 dark:bg-slate-950/50 text-slate-700 dark:text-slate-200 active:bg-slate-100 dark:active:bg-slate-800";
              let badgeStyle = "bg-white dark:bg-slate-800 border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300";
              let statusTag = "";

              if (hasAnswered) {
                if (currentMode === 'study' || (currentMode === 'exam' && examSubmitted)) {
                  if (c.originalKey === q.correctAnswer) {
                    btnStyle = "border-emerald-500 bg-emerald-50 dark:bg-emerald-950/40 text-emerald-900 dark:text-emerald-200 font-bold ring-2 ring-emerald-500 shadow-sm";
                    badgeStyle = "bg-emerald-600 text-white border-emerald-600";
                    statusTag = `<span class="badge-pill bg-emerald-200 text-emerald-900 dark:bg-emerald-800 dark:text-emerald-100 text-[10px] ml-auto">✔ ĐÚNG</span>`;
                  } else if (userChoice === c.originalKey && !isCorrect) {
                    btnStyle = "border-rose-500 bg-rose-50 dark:bg-rose-950/40 text-rose-900 dark:text-rose-200 ring-2 ring-rose-500 shadow-sm";
                    badgeStyle = "bg-rose-600 text-white border-rose-600";
                    statusTag = `<span class="badge-pill bg-rose-200 text-rose-900 dark:bg-rose-800 dark:text-rose-100 text-[10px] ml-auto">❌ ĐÃ CHỌN</span>`;
                  }
                } else if (currentMode === 'exam' && !examSubmitted) {
                  if (userChoice === c.originalKey) {
                    btnStyle = "border-brand-500 bg-brand-50 dark:bg-brand-950/40 text-brand-900 dark:text-brand-200 font-bold ring-2 ring-brand-500";
                    badgeStyle = "bg-brand-600 text-white border-brand-600";
                  }
                }
              }

              return `
                <button onclick="selectAnswer('${q.id}', '${c.originalKey}')" class="w-full text-left p-3 rounded-xl border text-xs transition-all flex items-start gap-2.5 min-h-[46px] ${btnStyle}">
                  <span class="w-5 h-5 rounded-md border flex items-center justify-center font-bold font-mono text-[11px] flex-shrink-0 ${badgeStyle}">
                    ${c.displayKey}
                  </span>
                  <span class="flex-1 leading-snug pt-0.5 font-medium">${c.text}</span>
                  ${statusTag}
                </button>
              `;
            }).join('')}
          </div>

          <!-- INSTANT FEEDBACK BANNER (WHY WRONG / WHY RIGHT) -->
          ${showAnswerDetail ? `
            <div id="feedback_${q.id}" class="mt-3.5">
              ${!isCorrect ? `
                <div class="p-3.5 bg-rose-50/95 dark:bg-rose-950/50 border-2 border-rose-400 dark:border-rose-800 rounded-2xl shadow-sm flex flex-col gap-2">
                  <div class="flex items-center gap-1.5 text-rose-700 dark:text-rose-300 font-black text-xs uppercase tracking-wide">
                    <span class="text-sm">❌</span> BẠN VỪA CHỌN: [${displayUserKey}] "${userChoiceText}" — TẠI SAO SAI?
                  </div>
                  <p class="text-xs text-rose-900 dark:text-rose-200 font-semibold leading-relaxed pl-5 border-l-2 border-rose-300 dark:border-rose-700 ml-1 whitespace-pre-line">
                    ${specificWrongReason}
                  </p>
                  <div class="mt-0.5 pt-2 border-t border-rose-200/80 dark:border-rose-900/60 flex items-start gap-1.5 text-xs font-bold text-emerald-800 dark:text-emerald-300 pl-1">
                    <span class="text-sm">👉</span>
                    <div>
                      <span>ĐÁP ÁN ĐÚNG PHẢI LÀ: </span>
                      <span class="underline decoration-2">[${displayCorrectKey}] "${correctText}"</span>
                      <span class="font-normal text-slate-600 dark:text-slate-300"> — ${q.explanation?.why || ''}</span>
                    </div>
                  </div>
                </div>
              ` : `
                <div class="p-3.5 bg-emerald-50/95 dark:bg-emerald-950/50 border-2 border-emerald-400 dark:border-emerald-800 rounded-2xl shadow-sm flex flex-col gap-1.5">
                  <div class="flex items-center gap-1.5 text-emerald-700 dark:text-emerald-300 font-black text-xs uppercase tracking-wide">
                    <span class="text-sm">🎉</span> CHÍNH XÁC! BẠN ĐÃ CHỌN ĐÚNG: [${displayCorrectKey}] "${correctText}"
                  </div>
                  <p class="text-xs text-emerald-900 dark:text-emerald-200 font-medium leading-relaxed pl-5">
                    ${q.explanation?.why || 'Lựa chọn hoàn toàn chính xác.'}
                  </p>
                </div>
              `}
            </div>

            <!-- RETRY BUTTON & ATTEMPTS COUNTER -->
            <div class="mt-2.5 flex items-center justify-between gap-2 flex-wrap">
              <div class="text-[11px] text-slate-500 dark:text-slate-400">
                ${stat.totalAttempts > 0 ? `Lịch sử làm câu này: <strong class="text-emerald-600">${stat.correctCount || 0} lần đúng</strong> • <strong class="text-rose-600">${stat.wrongCount || 0} lần sai</strong>` : ''}
              </div>
              ${currentMode !== 'exam' ? `
                <button type="button" onclick="retrySingleQuestion('${q.id}')" class="px-3 py-1.5 rounded-xl border border-amber-300 dark:border-amber-700 bg-amber-50 hover:bg-amber-100 dark:bg-amber-950/50 dark:hover:bg-amber-900/50 text-amber-900 dark:text-amber-200 text-xs font-bold transition-all shadow-sm flex items-center gap-1.5 active:scale-95 ml-auto">
                  <span>🔄</span> Làm lại câu này (Chọn lại)
                </button>
              ` : ''}
            </div>

            <!-- COMPREHENSIVE STUDY BOX (Sentence Translation + Choice Breakdown + 3s Pass Tip) -->
            <div class="mt-3.5 pt-3.5 border-t border-slate-100 dark:border-slate-800 flex flex-col gap-3">
              
              ${q.explanation?.evidence ? `
              <!-- 0. DẪN CHỨNG TRỰC TIẾP TRONG BÀI ĐỌC (READING EVIDENCE) -->
              <div class="bg-emerald-50/85 dark:bg-emerald-950/35 border border-emerald-200 dark:border-emerald-800/70 rounded-xl p-3 text-xs shadow-sm flex flex-col gap-1.5">
                <div class="flex items-center justify-between gap-2 flex-wrap">
                  <div class="font-bold text-emerald-900 dark:text-emerald-200 flex items-center gap-1">
                    <span>📌</span> DẪN CHỨNG TRONG BÀI ĐỌC:
                  </div>
                  <button type="button" onclick="openQuickPassageModal('${q.id}', true)" class="px-2.5 py-0.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[10px] font-bold shadow-sm transition-all active:scale-95">
                    🔍 Soi vị trí trong bài
                  </button>
                </div>
                <p class="text-emerald-950 dark:text-emerald-100 italic font-medium leading-relaxed bg-white/80 dark:bg-slate-900/60 p-2 rounded-lg border border-emerald-200/70 dark:border-emerald-800/50">
                  "${q.explanation.evidence}"
                </p>
              </div>
              ` : ''}

              <!-- 1. DỊCH NGUYÊN VĂN CẢ CÂU HOÀN CHỈNH -->
              <div class="bg-indigo-50/80 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-900/60 rounded-xl p-3 text-xs shadow-sm">
                <div class="font-bold text-indigo-950 dark:text-indigo-200 flex items-center gap-1 mb-1 text-[12px]">
                  <span>🇻🇳</span> ${isCloze ? 'DỊCH NGHĨA CÂU VĂN CHỨA CHỖ TRỐNG:' : (q.part === 'READING' ? 'DỊCH NGHĨA CÂU HỎI:' : 'DỊCH NGUYÊN VĂN TOÀN BỘ CÂU:')}
                </div>
                <p class="text-indigo-900 dark:text-indigo-100 leading-relaxed font-semibold text-xs">
                  "${q.explanation?.translation || 'Bản dịch đang được cập nhật.'}"
                </p>
              </div>

              <!-- 2. NGHĨA CỦA CẢ 4 PHƯƠNG ÁN A, B, C, D -->
              <div class="bg-slate-50 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-800 rounded-xl p-3 text-xs">
                <div class="font-bold text-slate-800 dark:text-slate-200 flex items-center gap-1 mb-2">
                  <span>📚</span> ${(q.part === 'TRANSFORMATION' || q.part === 'READING') ? 'DỊCH & GIẢI THÍCH TỪNG ĐÁP ÁN A, B, C, D:' : 'NGHĨA CHI TIẾT CỦA CẢ 4 ĐÁP ÁN:'}
                </div>
                <div class="grid grid-cols-1 ${(q.part === 'TRANSFORMATION' || q.part === 'READING') ? '' : 'sm:grid-cols-2'} gap-1.5 text-xs">
                  ${choices.map(c => {
                    const isAns = c.originalKey === q.correctAnswer;
                    const boxBorder = isAns
                      ? 'border-emerald-300 dark:border-emerald-800 bg-emerald-50/60 dark:bg-emerald-950/20'
                      : 'border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800';
                    return `
                      <div class="${boxBorder} p-2.5 rounded-lg border">
                        <strong class="font-mono ${isAns ? 'text-emerald-700 dark:text-emerald-400' : 'text-brand-600 dark:text-brand-400'}">${c.displayKey}. ${c.text}:</strong>
                        <span class="text-slate-700 dark:text-slate-300 ml-1 font-medium">${q.choice_breakdown?.[c.originalKey] || ''}</span>
                      </div>
                    `;
                  }).join('')}
                </div>
              </div>

              <!-- 3. MẸO 3S QUA MÔN (DẤU HIỆU NHẬN BIẾT NHANH) -->
              <div class="bg-amber-50 dark:bg-amber-950/40 border border-amber-300 dark:border-amber-700/60 rounded-xl p-3 text-xs shadow-sm">
                <div class="font-black text-amber-900 dark:text-amber-200 flex items-center gap-1.5 mb-1 tracking-wide">
                  <span class="text-sm">⚡</span> MẸO QUA MÔN 3S (DẤU HIỆU VÀNG):
                </div>
                <p class="text-amber-900 dark:text-amber-100 font-bold leading-relaxed whitespace-pre-line">
                  ${q.explanation?.tip || 'Xác định từ khóa trước và sau chỗ trống để chọn nhanh!'}
                </p>
              </div>

            </div>
          ` : ''}

        </div>
      `;
    }

    // ==========================================
    // RENDER QUESTIONS & PALETTES
    // ==========================================
    function renderApp() {
      if (currentMode === 'tips') {
        renderTips();
        return;
      }

      const filtered = getFilteredQuestions();
      const totalQuestions = filtered.length;

      const isPassageSection = currentCatType === 'part' && (currentCatValue === 'CLOZE' || currentCatValue === 'READING');
      const pageSize = getPageSize();
      const totalPages = Math.ceil(totalQuestions / pageSize) || 1;
      if (currentPage > totalPages) currentPage = totalPages;

      const startIndex = (currentPage - 1) * pageSize;
      const endIndex = Math.min(startIndex + pageSize, totalQuestions);
      const pageQuestions = filtered.slice(startIndex, endIndex);

      let answeredCount = 0;
      let correctCount = 0;
      let wrongCount = 0;
      filtered.forEach(q => {
        const choice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
        if (choice) {
          answeredCount++;
          if (choice === q.correctAnswer) correctCount++;
          else wrongCount++;
        }
      });

      // Update Exam Bar counters
      const examAnsweredEl = document.getElementById('examAnsweredCount');
      if (examAnsweredEl) examAnsweredEl.textContent = currentMode === 'exam' ? Object.keys(examAnswers).length : answeredCount;
      const examTotalEl = document.getElementById('examTotalCount');
      if (examTotalEl) examTotalEl.textContent = totalQuestions;

      document.getElementById('statAnswered').textContent = answeredCount;
      document.getElementById('statTotal').textContent = totalQuestions;
      document.getElementById('statCorrect').textContent = correctCount;
      document.getElementById('statWrong').textContent = wrongCount;

      document.getElementById('mobileStatCorrect').textContent = correctCount;
      document.getElementById('mobileStatWrong').textContent = wrongCount;
      document.getElementById('mobilePaletteBtnCount').textContent = `${answeredCount}/${totalQuestions}`;

      // View Banner Info
      let subTitle = "CHẾ ĐỘ LUYỆN THEO ĐỀ";
      let mainTitle = `ĐỀ ÔN TẬP ${currentCatValue} (50 CÂU CHUẨN ĐỀ THI)`;

      if (currentMode === 'exam') {
        subTitle = "CHẾ ĐỘ THI THỬ (TÍNH GIỜ 60 PHÚT)";
        if (currentExamTarget === 'mixed') {
          mainTitle = "ĐỀ THI TRỘN TỔNG HỢP CẢ 5 ĐỀ (50 CÂU NGẪU NHIÊN)";
        } else {
          mainTitle = `ĐỀ THI THỬ ${currentExamTarget} (50 CÂU CHUẨN ĐỀ THI)`;
        }
      } else if (currentMode === 'wrong') {
        subTitle = "SỔ TAY CÂU HAY SAI & PHÂN TÍCH BẪY THI";
        mainTitle = `TẬP HỢP ${filtered.length} CÂU CẦN ÔN LUYỆN`;
      } else if (currentCatType === 'part') {
        subTitle = "CHUYÊN ĐỀ TỔNG HỢP CẢ 5 BÀI";
        const mapNames = {
          'GRAMMAR': 'TỔNG HỢP NGỮ PHÁP (50 CÂU)',
          'VOCABULARY': 'TỔNG HỢP TỪ VỰNG (50 CÂU)',
          'TRANSFORMATION': 'TỔNG HỢP VIẾT LẠI CÂU (50 CÂU)',
          'CLOZE': 'TỔNG HỢP ĐIỀN TỪ ĐOẠN VĂN (50 CÂU)',
          'READING': 'TỔNG HỢP ĐỌC HIỂU (50 CÂU)'
        };
        mainTitle = mapNames[currentCatValue] || currentCatValue;
      } else if (currentCatType === 'all') {
        subTitle = "TOÀN BỘ DỮ LIỆU";
        mainTitle = "TẤT CẢ 5 ĐỀ (250 CÂU HỎI ĐẦY ĐỦ)";
      }

      document.getElementById('viewSubTitle').textContent = subTitle;
      document.getElementById('viewMainTitle').textContent = mainTitle;

      const resetViewBtn = document.getElementById('resetViewBtn');
      if (resetViewBtn) {
        if (currentMode === 'exam' || currentMode === 'wrong') {
          resetViewBtn.classList.add('hidden');
        } else {
          resetViewBtn.classList.remove('hidden');
        }
      }

      // Handle Guide Boxes visibility
      const clozeGuide = document.getElementById('clozeGuideBox');
      if (clozeGuide) {
        if (currentCatType === 'part' && currentCatValue === 'CLOZE' && currentMode !== 'wrong') {
          clozeGuide.classList.remove('hidden');
        } else {
          clozeGuide.classList.add('hidden');
        }
      }

      const transGuide = document.getElementById('transformationGuideBox');
      if (transGuide) {
        if (currentCatType === 'part' && currentCatValue === 'TRANSFORMATION' && currentMode !== 'wrong') {
          transGuide.classList.remove('hidden');
        } else {
          transGuide.classList.add('hidden');
        }
      }

      const readingGuide = document.getElementById('readingGuideBox');
      if (readingGuide) {
        if (currentCatType === 'part' && currentCatValue === 'READING' && currentMode !== 'wrong') {
          readingGuide.classList.remove('hidden');
        } else {
          readingGuide.classList.add('hidden');
        }
      }

      // Handle Passage Selector Bar visibility
      const passageBar = document.getElementById('passageSelectorBar');
      if (passageBar) {
        if (isPassageSection && currentMode !== 'wrong') {
          passageBar.classList.remove('hidden');
          // Highlight current passage tab
          for (let i = 1; i <= 5; i++) {
            const btn = document.getElementById(`passage_subtab_${i}`);
            if (btn) {
              if (i === currentPage) {
                btn.className = 'px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-rose-600 bg-rose-600 text-white shadow-sm flex-shrink-0 active-passage-tab';
              } else {
                btn.className = 'px-3 py-1.5 rounded-xl text-xs font-bold transition-all border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex-shrink-0 hover:bg-slate-100 dark:hover:bg-slate-700';
              }
            }
          }
        } else {
          passageBar.classList.add('hidden');
        }
      }

      // Save scrollTop of any currently visible passageBoxes before re-rendering
      document.querySelectorAll('[id^="passageBox_"]').forEach(el => {
        passageScrollTops[el.id] = el.scrollTop;
      });

      // Render Questions Container with Grouped Passages
      const container = document.getElementById('questionsContainer');

      // Wrong Mode Controls Bar HTML
      let wrongControlsHtml = "";
      if (currentMode === 'wrong') {
        let activeMistakesCount = 0;
        let heavyMistakesCount = 0;
        let allHistoryCount = 0;
        let fixedCount = 0;

        questionsData.forEach(q => {
          const s = questionStats[q.id];
          if (s && s.wrongCount > 0) {
            allHistoryCount++;
            if (s.wrongCount >= 2) heavyMistakesCount++;
            if (userAnswers[q.id] === q.correctAnswer) fixedCount++;
          }
          if (mistakes.has(q.id) || (userAnswers[q.id] && userAnswers[q.id] !== q.correctAnswer)) {
            activeMistakesCount++;
          }
        });

        wrongControlsHtml = `
          <div class="p-4 bg-gradient-to-r from-rose-500/10 via-amber-500/10 to-rose-500/10 border-2 border-rose-300 dark:border-rose-700/80 rounded-2xl flex flex-col gap-3 shadow-sm mb-2">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <div class="flex items-center gap-2">
                <span class="text-xl">🎯</span>
                <div>
                  <h3 class="font-black text-xs sm:text-sm text-rose-900 dark:text-rose-200 uppercase tracking-tight flex items-center gap-2">
                    BỘ LỌC ÔN CÂU SAI & BẪY THI THƯỜNG GẶP
                    <span class="badge-pill bg-rose-600 text-white font-mono text-[10px]">${filtered.length} CÂU</span>
                  </h3>
                  <p class="text-[11px] text-rose-700 dark:text-rose-300">
                    Lọc và làm lại nhiều lần cho đến khi thành thạo để không bao giờ mất điểm
                  </p>
                </div>
              </div>
              
              <div class="flex items-center gap-2 flex-wrap">
                <button onclick="retryAllWrongQuestions()" class="px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-white font-bold rounded-xl text-xs shadow transition-all flex items-center gap-1 active:scale-95" title="Mở lại các câu đang lọc để chọn lại đáp án">
                  <span>🔄</span> Làm lại các câu này
                </button>
                <button onclick="toggleAnalyticsModal(true)" class="px-3 py-1.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-xs shadow transition-all flex items-center gap-1" title="Xem bảng phân tích chi tiết">
                  <span>📊</span> Sổ Lỗi Sai
                </button>
              </div>
            </div>

            <!-- Sub-filter Pills & Sort -->
            <div class="flex items-center justify-between flex-wrap gap-2 pt-2 border-t border-rose-200/60 dark:border-rose-800/60">
              <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none py-0.5">
                <button onclick="setWrongSubFilter('all')" class="px-2.5 py-1 rounded-lg text-xs font-bold transition-all ${wrongSubFilter === 'all' ? 'bg-rose-600 text-white shadow-sm' : 'bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 border border-slate-200 dark:border-slate-700'}">
                  Tất cả đang sai (${activeMistakesCount})
                </button>
                <button onclick="setWrongSubFilter('heavy')" class="px-2.5 py-1 rounded-lg text-xs font-bold transition-all ${wrongSubFilter === 'heavy' ? 'bg-rose-600 text-white shadow-sm' : 'bg-white dark:bg-slate-800 text-rose-600 dark:text-rose-400 border border-rose-300 dark:border-rose-800'}">
                  🚨 Sai ≥ 2 lần (${heavyMistakesCount})
                </button>
                <button onclick="setWrongSubFilter('history')" class="px-2.5 py-1 rounded-lg text-xs font-bold transition-all ${wrongSubFilter === 'history' ? 'bg-rose-600 text-white shadow-sm' : 'bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 border border-slate-200 dark:border-slate-700'}">
                  📜 Mọi câu từng sai (${allHistoryCount})
                </button>
                <button onclick="setWrongSubFilter('fixed')" class="px-2.5 py-1 rounded-lg text-xs font-bold transition-all ${wrongSubFilter === 'fixed' ? 'bg-emerald-600 text-white shadow-sm' : 'bg-white dark:bg-slate-800 text-emerald-600 dark:text-emerald-400 border border-emerald-300 dark:border-emerald-800'}">
                  🏆 Đã sửa đúng (${fixedCount})
                </button>
              </div>

              <div class="flex items-center gap-1.5 ml-auto text-xs">
                <span class="text-slate-500 text-[11px] font-semibold">Sắp xếp:</span>
                <select onchange="setWrongSortOrder(this.value)" class="px-2 py-1 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-lg text-xs font-bold text-slate-800 dark:text-slate-200 focus:outline-none">
                  <option value="most_wrong" ${wrongSortOrder === 'most_wrong' ? 'selected' : ''}>🔥 Sai nhiều nhất lên đầu</option>
                  <option value="order" ${wrongSortOrder === 'order' ? 'selected' : ''}>📝 Theo thứ tự đề thi</option>
                </select>
              </div>
            </div>
          </div>
        `;
      }

      if (pageQuestions.length === 0) {
        container.innerHTML = wrongControlsHtml + `
          <div class="bg-white dark:bg-slate-900 rounded-2xl p-8 text-center border border-slate-200 dark:border-slate-800">
            <span class="text-4xl mb-3 block">🎉</span>
            <h3 class="text-base font-bold text-slate-800 dark:text-slate-100">Không có câu hỏi nào trong danh sách này!</h3>
            <p class="text-xs text-slate-500 mt-1">Nếu đang ở mục 'Câu sai', bạn đã làm đúng hết hoặc chưa có câu sai nào trong mục này.</p>
          </div>
        `;
      } else {
        const displayGroups = groupQuestionsForDisplay(pageQuestions);

        container.innerHTML = wrongControlsHtml + displayGroups.map(item => {
          if (!item.isPassage) {
            return renderSingleQuestionCard(item.question, false);
          }

          // Passage Group: Split-View on Desktop (Sticky Passage on Left, Questions on Right) + Quick Peek on Mobile!
          const group = item;
          const isCloze = group.part === 'CLOZE';
          let groupAnswered = 0;
          group.questions.forEach(q => {
            const ch = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
            if (ch) groupAnswered++;
          });
          const isPinnedMobile = pinnedPassageIds.has(group.id);
          const mobilePinClasses = isPinnedMobile
            ? 'sticky top-[128px] z-20 max-h-[34vh] overflow-y-auto shadow-xl border-amber-400'
            : '';

          return `
            <div class="passage-block bg-white dark:bg-slate-900 rounded-3xl p-4 sm:p-5 border-2 border-brand-200 dark:border-brand-900/70 shadow-sm flex flex-col gap-4">
              
              <!-- Header of the passage block -->
              <div class="flex items-center justify-between flex-wrap gap-2.5 pb-3 border-b border-slate-100 dark:border-slate-800">
                <div class="flex items-center gap-2.5">
                  <div class="w-10 h-10 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center text-white text-lg font-black shadow-md shadow-brand-500/20">
                    ${isCloze ? '📕' : '📖'}
                  </div>
                  <div>
                    <span class="badge-pill bg-brand-100 dark:bg-brand-950 text-brand-700 dark:text-brand-300 font-bold text-[10px]">
                      ĐỀ ${group.exam} • ${isCloze ? 'ĐIỀN TỪ (CLOZE TEST)' : 'ĐỌC HIỂU (READING)'}
                    </span>
                    <h3 class="text-base sm:text-lg font-black text-slate-900 dark:text-white mt-0.5">
                      ${isCloze ? `Đoạn Văn Điền Từ: Câu ${group.questions[0].qNum} - ${group.questions[group.questions.length-1].qNum} (Đề ${group.exam})` : `Đoạn Văn Đọc Hiểu: Câu ${group.questions[0].qNum} - ${group.questions[group.questions.length-1].qNum} (Đề ${group.exam})`}
                    </h3>
                  </div>
                </div>
                
                <div class="flex items-center gap-2 flex-wrap">
                  <span class="text-xs font-semibold text-slate-500">
                    Đã làm: <strong class="text-brand-600 dark:text-brand-400 font-bold">${groupAnswered}/${group.questions.length}</strong> câu
                  </span>
                  <span class="hidden md:inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-50 dark:bg-emerald-950/50 text-emerald-700 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800 text-[11px] font-bold">
                    📌 Đang chia 2 cột (Không cần cuộn lên)
                  </span>
                  <button onclick="togglePassageSticky('${group.id}')" id="stickyBtn_${group.id}" class="${isPinnedMobile ? 'md:hidden px-2.5 py-1 rounded-lg border border-amber-400 bg-amber-500 text-white font-bold text-[11px] shadow-sm' : 'md:hidden px-2.5 py-1 rounded-lg border border-slate-200 dark:border-slate-700 text-[11px] font-bold text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors'}" title="Ghim bài đọc ở đầu màn hình điện thoại">
                    ${isPinnedMobile ? '📌 Đang ghim (Bấm tháo)' : '📌 Ghim lên trên'}
                  </button>
                </div>
              </div>

              <!-- Quick jump pill row to all questions in this passage -->
              <div class="flex items-center gap-1.5 overflow-x-auto scrollbar-none py-1 -mx-2 px-2 sm:mx-0 sm:px-0">
                <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider flex-shrink-0 mr-1">Nhảy tới câu:</span>
                ${group.questions.map(q => {
                  const userChoice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
                  let pillStyle = "bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 border-slate-200 dark:border-slate-700";
                  if (userChoice) {
                    if (currentMode === 'study' || (currentMode === 'exam' && examSubmitted)) {
                      pillStyle = userChoice === q.correctAnswer ? "bg-emerald-500 text-white font-bold border-emerald-600 shadow-sm" : "bg-rose-500 text-white font-bold border-rose-600 shadow-sm";
                    } else {
                      pillStyle = "bg-brand-600 text-white font-bold border-brand-700 shadow-sm";
                    }
                  }
                  return `
                    <button onclick="scrollToQuestion('${q.id}')" class="px-2.5 py-1 rounded-xl border text-xs font-mono font-bold transition-all flex-shrink-0 hover:scale-105 active:scale-95 ${pillStyle}">
                      Câu ${q.qNum}
                    </button>
                  `;
                }).join('')}
              </div>

              <!-- SPLIT VIEW CONTAINER: Side-by-side on Desktop (md:flex-row), Stacked + Quick Modal on Mobile -->
              <div class="flex flex-col md:flex-row gap-4 lg:gap-5 items-start">

                <!-- LEFT: STICKY PASSAGE PANEL (Always visible beside questions on Desktop/Tablet!) -->
                <div id="passageBox_${group.id}" class="w-full md:w-[44%] lg:w-[43%] md:sticky md:top-[152px] md:max-h-[calc(100vh-170px)] md:overflow-y-auto bg-slate-50/95 dark:bg-slate-950/85 p-4 sm:p-5 rounded-2xl border border-slate-200/90 dark:border-slate-800 text-xs sm:text-sm text-slate-800 dark:text-slate-100 leading-loose font-sans transition-all shadow-sm ${mobilePinClasses}">
                  <div class="flex items-center justify-between mb-2.5 pb-2 border-b border-slate-200/60 dark:border-slate-800/80 text-[11px] font-bold text-slate-500 dark:text-slate-400 gap-2 flex-wrap">
                    <span>${isCloze ? '📄 ĐOẠN VĂN BÀI ĐỌC (Bấm số để nhảy tới câu):' : '📄 BÀI ĐỌC HIỂU:'}</span>
                    <span class="text-[10px] text-brand-600 dark:text-brand-400 font-semibold">${isCloze ? '💡 Chỗ trống tự điền đáp án!' : '💡 Ghim sẵn bên cạnh câu hỏi'}</span>
                  </div>
                  ${isCloze
                    ? `<div class="whitespace-pre-line text-xs sm:text-sm leading-loose">${formatInteractivePassage(group.passage, group.questions)}</div>`
                    : `<div class="text-xs sm:text-sm leading-relaxed">${formatReadingPassageHtml(group.passage)}</div>`
                  }
                </div>

                <!-- RIGHT: ALL QUESTIONS LIST -->
                <div class="w-full md:w-[56%] lg:w-[57%] flex flex-col gap-4">
                  <div class="flex items-center justify-between px-1">
                    <span class="text-xs font-black uppercase tracking-wider text-slate-700 dark:text-slate-300 flex items-center gap-1.5">
                      <span>✏️</span> ${group.questions.length} CÂU HỎI CỦA BÀI ĐỌC NÀY:
                    </span>
                    <span class="text-[11px] text-slate-400 hidden sm:inline">Nhìn đoạn văn bên trái ⬅️</span>
                    <span class="text-[11px] text-indigo-500 font-semibold sm:hidden">Bấm "📖 Đọc đoạn văn" ở từng câu</span>
                  </div>

                  ${group.questions.map(q => renderSingleQuestionCard(q, true)).join('')}
                </div>

              </div>

            </div>
          `;
        }).join('');

        // Restore scrollTop on sticky passage boxes so selecting an answer never jumps the passage back to top!
        Object.entries(passageScrollTops).forEach(([boxId, topVal]) => {
          const el = document.getElementById(boxId);
          if (el) el.scrollTop = topVal;
        });
      }

      // Pagination update
      const pageInfoText = isPassageSection ? `Bài đọc ${currentPage} / ${totalPages} (Đề ${currentPage})` : `Trang ${currentPage} / ${totalPages}`;
      document.getElementById('pageInfo').textContent = pageInfoText;
      document.getElementById('prevPageBtn').disabled = currentPage <= 1;
      document.getElementById('nextPageBtn').disabled = currentPage >= totalPages;

      renderGroupedPalette(filtered);
    }

    function renderGroupedPalette(filtered) {
      document.getElementById('paletteFilteredCount').textContent = filtered.length;
      document.getElementById('mobileDrawerCount').textContent = filtered.length;

      let groups = {};

      const isMixedExam = currentMode === 'exam' && currentExamTarget === 'mixed';
      const getNum = q => (isMixedExam && q.displayNum) ? q.displayNum : q.qNum;

      if (currentMode === 'exam' || currentCatType === 'exam') {
        groups = {
          'I. Từ vựng (Câu 1 - 10)': filtered.filter(q => getNum(q) >= 1 && getNum(q) <= 10),
          'II. Ngữ pháp (Câu 11 - 20)': filtered.filter(q => getNum(q) >= 11 && getNum(q) <= 20),
          'III. Viết lại câu (Câu 21 - 30)': filtered.filter(q => getNum(q) >= 21 && getNum(q) <= 30),
          'IV. Điền từ (Câu 31 - 40)': filtered.filter(q => getNum(q) >= 31 && getNum(q) <= 40),
          'V. Đọc hiểu (Câu 41 - 50)': filtered.filter(q => getNum(q) >= 41 && getNum(q) <= 50)
        };
      } else if (currentCatType === 'part') {
        groups = {
          'Đề 1': filtered.filter(q => q.exam === 1),
          'Đề 2': filtered.filter(q => q.exam === 2),
          'Đề 3': filtered.filter(q => q.exam === 3),
          'Đề 4': filtered.filter(q => q.exam === 4),
          'Đề 5': filtered.filter(q => q.exam === 5)
        };
      } else {
        groups = {
          'Đề 1 (50 câu)': filtered.filter(q => q.exam === 1),
          'Đề 2 (50 câu)': filtered.filter(q => q.exam === 2),
          'Đề 3 (50 câu)': filtered.filter(q => q.exam === 3),
          'Đề 4 (50 câu)': filtered.filter(q => q.exam === 4),
          'Đề 5 (50 câu)': filtered.filter(q => q.exam === 5)
        };
      }

      const html = Object.entries(groups).map(([groupTitle, groupQuestions]) => {
        if (groupQuestions.length === 0) return '';
        groupQuestions.sort((a, b) => getNum(a) - getNum(b));

        return `
          <div class="bg-slate-50/80 dark:bg-slate-950/50 p-2.5 rounded-xl border border-slate-200/80 dark:border-slate-800">
            <div class="text-[10px] font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-2 flex items-center justify-between">
              <span>${groupTitle}</span>
              <span class="font-normal text-[9px] text-slate-400">${groupQuestions.length} câu</span>
            </div>
            <div class="grid grid-cols-5 gap-1.5">
              ${groupQuestions.map(q => {
                const userChoice = currentMode === 'exam' ? examAnswers[q.id] : userAnswers[q.id];
                let colorClass = "bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 border-slate-200 dark:border-slate-700 hover:border-brand-500";
                
                if (userChoice) {
                  if (currentMode === 'study' || (currentMode === 'exam' && examSubmitted)) {
                    if (userChoice === q.correctAnswer) {
                      colorClass = "bg-emerald-500 text-white border-emerald-600 font-bold shadow-sm";
                    } else {
                      colorClass = "bg-rose-500 text-white border-rose-600 font-bold shadow-sm";
                    }
                  } else if (currentMode === 'exam' && !examSubmitted) {
                    colorClass = "bg-brand-600 text-white border-brand-700 font-bold shadow-sm";
                  }
                }

                const stat = questionStats[q.id] || { wrongCount: 0, correctCount: 0 };
                const isHeavyMistake = stat.wrongCount >= 2;
                let alertIndicator = '';
                if (isHeavyMistake) {
                  alertIndicator = `
                    <span class="absolute -top-1 -right-1 w-3.5 h-3.5 bg-amber-400 text-slate-900 text-[8px] font-black rounded-full flex items-center justify-center border border-white dark:border-slate-900 shadow-sm" title="Báo động: Đã sai ${stat.wrongCount} lần!">
                      !
                    </span>
                  `;
                }

                return `
                  <button onclick="scrollToQuestion('${q.id}')" class="relative h-8 rounded-lg border text-xs font-mono font-bold flex items-center justify-center transition-all ${colorClass}">
                    ${getNum(q)}
                    ${alertIndicator}
                  </button>
                `;
              }).join('')}
            </div>
          </div>
        `;
      }).join('');

      const desktopEl = document.getElementById('paletteGridDesktop');
      if (desktopEl) desktopEl.innerHTML = html;

      const mobileEl = document.getElementById('paletteGridMobile');
      if (mobileEl) mobileEl.innerHTML = html;
    }

    // ==========================================
    // TIPS & SHORTCUTS HUB (21 MẸO VÀNG QUA MÔN)
    // ==========================================
    function updateTipCategoryCounts() {
      document.getElementById('count_tip_all').textContent = ALL_TIPS.length;
      document.getElementById('count_tip_trans').textContent = ALL_TIPS.filter(t => t.category === 'trans').length;
      document.getElementById('count_tip_gram').textContent = ALL_TIPS.filter(t => t.category === 'gram').length;
      document.getElementById('count_tip_vocab').textContent = ALL_TIPS.filter(t => t.category === 'vocab').length;
      document.getElementById('count_tip_cloze').textContent = ALL_TIPS.filter(t => t.category === 'cloze').length;
      document.getElementById('count_tip_read').textContent = ALL_TIPS.filter(t => t.category === 'read').length;
    }

    function setTipsCategory(cat) {
      currentTipCategory = cat;
      document.querySelectorAll('.tip-cat-btn').forEach(b => {
        b.className = 'tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700 flex-shrink-0';
      });

      const activeBtn = document.getElementById(`tip_cat_${cat}`);
      if (activeBtn) {
        activeBtn.className = 'tip-cat-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-amber-500 text-white shadow-sm flex-shrink-0 active-tip-cat';
      }

      renderTips();
    }

    function filterTipsRealtime() {
      tipsSearchQuery = document.getElementById('tipsSearchInput').value.trim().toLowerCase();
      renderTips();
    }

    function getFilteredTips() {
      let list = [...ALL_TIPS];

      if (currentTipCategory !== 'all') {
        list = list.filter(t => t.category === currentTipCategory);
      }

      if (tipsSearchQuery !== '') {
        list = list.filter(t => 
          t.title.toLowerCase().includes(tipsSearchQuery) ||
          t.signal.toLowerCase().includes(tipsSearchQuery) ||
          t.formula.toLowerCase().includes(tipsSearchQuery) ||
          t.trap.toLowerCase().includes(tipsSearchQuery) ||
          t.example.toLowerCase().includes(tipsSearchQuery) ||
          t.badge.toLowerCase().includes(tipsSearchQuery)
        );
      }

      return list;
    }

    function renderTips() {
      const container = document.getElementById('tipsCardsGrid');
      if (!container) return;

      const list = getFilteredTips();

      if (list.length === 0) {
        container.innerHTML = `
          <div class="col-span-full bg-white dark:bg-slate-900 rounded-3xl p-8 text-center border border-slate-200 dark:border-slate-800">
            <span class="text-4xl mb-2 block">🔍</span>
            <h3 class="text-base font-bold text-slate-800 dark:text-white">Không tìm thấy mẹo nào khớp với từ khóa "${tipsSearchQuery}"!</h3>
            <p class="text-xs text-slate-500 mt-1">Thử tìm các từ như: bị động, gián tiếp, if, modal, since, make, cloze, scan, in on at...</p>
          </div>
        `;
        return;
      }

      container.innerHTML = list.map(t => {
        return `
          <div class="bg-white dark:bg-slate-900 rounded-3xl border-2 border-slate-200/90 dark:border-slate-800 p-4 sm:p-5 shadow-sm hover:shadow-md transition-all flex flex-col gap-3">
            
            <!-- Card Header -->
            <div class="flex items-start justify-between gap-2 border-b border-slate-100 dark:border-slate-800/80 pb-3">
              <div class="flex items-center gap-2.5">
                <span class="text-2xl">${t.icon}</span>
                <div>
                  <span class="badge-pill bg-amber-100 dark:bg-amber-950/60 text-amber-800 dark:text-amber-300 text-[10px] font-black tracking-wider">
                    ${t.badge}
                  </span>
                  <h3 class="text-sm sm:text-base font-black text-slate-900 dark:text-white leading-snug mt-0.5">
                    ${t.title}
                  </h3>
                </div>
              </div>
            </div>

            <!-- Signal: Dấu hiệu nhận biết 3s -->
            <div class="bg-amber-50/80 dark:bg-amber-950/30 border border-amber-200/90 dark:border-amber-900/40 rounded-2xl p-3 text-xs">
              <div class="font-black text-amber-900 dark:text-amber-300 flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wide">
                <span>⚡</span> DẤU HIỆU NHẬN BIẾT 3S:
              </div>
              <div class="text-amber-950 dark:text-amber-100 leading-relaxed font-medium">
                ${t.signal}
              </div>
            </div>

            <!-- Formula: Công thức & các bước làm -->
            <div class="bg-indigo-50/80 dark:bg-indigo-950/30 border border-indigo-200/90 dark:border-indigo-900/40 rounded-2xl p-3 text-xs">
              <div class="font-black text-indigo-900 dark:text-indigo-300 flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wide">
                <span>📐</span> CÔNG THỨC & CÁCH LÀM:
              </div>
              <div class="text-indigo-950 dark:text-indigo-100 leading-relaxed font-sans">
                ${t.formula}
              </div>
            </div>

            <!-- Trap: Bẫy thi cần chú ý -->
            <div class="bg-rose-50/80 dark:bg-rose-950/30 border border-rose-200/90 dark:border-rose-900/40 rounded-2xl p-3 text-xs text-rose-950 dark:text-rose-100 leading-relaxed">
              ${t.trap}
            </div>

            <!-- Example: Ví dụ thực tế -->
            <div class="bg-slate-50 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700/80 rounded-2xl p-3 text-xs flex flex-col gap-1.5">
              <div class="font-bold text-slate-700 dark:text-slate-300 flex items-center gap-1 text-[11px]">
                <span>📝</span> VÍ DỤ MINH HỌA THỰC CHIẾN:
              </div>
              <div class="font-mono text-slate-800 dark:text-slate-200 text-[11px] leading-relaxed bg-white dark:bg-slate-900 p-2.5 rounded-xl border border-slate-200 dark:border-slate-700">
                ${t.example}
              </div>
              <div class="text-slate-600 dark:text-slate-400 italic text-[11px] pl-1">
                ↳ Dịch: "${t.exampleTrans}"
              </div>
            </div>

            <!-- Card Bottom Action Button -->
            <div class="pt-1 mt-auto flex justify-end">
              <button onclick="jumpToPracticeFromTip('${t.category}')" class="px-3.5 py-1.5 bg-brand-50 hover:bg-brand-100 dark:bg-brand-950/50 dark:hover:bg-brand-900/50 text-brand-700 dark:text-brand-300 border border-brand-200 dark:border-brand-800 rounded-xl font-bold text-xs flex items-center gap-1 active:scale-95 transition-all">
                <span>🎯</span> Luyện tập phần này ngay →
              </button>
            </div>

          </div>
        `;
      }).join('');
    }

    function jumpToPracticeFromTip(cat) {
      setMode('study');
      if (cat === 'trans') {
        selectCategory('part', 'TRANSFORMATION');
      } else if (cat === 'gram') {
        selectCategory('part', 'GRAMMAR');
      } else if (cat === 'vocab') {
        selectCategory('part', 'VOCABULARY');
      } else if (cat === 'cloze') {
        selectCategory('part', 'CLOZE');
      } else if (cat === 'read') {
        selectCategory('part', 'READING');
      } else {
        selectCategory('all', 'all');
      }
    }

    // ==================== ADMIN FUNCTIONS ====================
    function toggleAdminModal() {
      const modal = document.getElementById('adminModal');
      const isHidden = modal.classList.toggle('hidden');
      if (!isHidden) {
        populateAdminSelect();
        const firstId = questionsData[0]?.id;
        if (firstId) loadQuestionToEdit(firstId);
      }
    }

    function populateAdminSelect() {
      const sel = document.getElementById('adminQuestionSelect');
      sel.innerHTML = questionsData.map(q => `
        <option value="${q.id}">Đề ${q.exam} - Câu ${q.qNum} (${q.part}): ${q.question.slice(0, 50)}...</option>
      `).join('');
    }

    function loadQuestionToEdit(qId) {
      const q = questionsData.find(item => item.id === qId);
      if (!q) return;

      document.getElementById('editQuestionText').value = q.question;
      document.getElementById('editOptA').value = q.options.A;
      document.getElementById('editOptB').value = q.options.B;
      document.getElementById('editOptC').value = q.options.C;
      document.getElementById('editOptD').value = q.options.D;
      document.getElementById('editCorrectAnswer').value = q.correctAnswer;
      document.getElementById('editTopic').value = q.explanation?.topic || '';
      document.getElementById('editTrans').value = q.explanation?.translation || '';
      document.getElementById('editWhy').value = q.explanation?.why || '';
      document.getElementById('editWrong').value = q.explanation?.wrong || '';
      document.getElementById('editTip').value = q.explanation?.tip || '';
    }

    function saveAdminChanges() {
      const sel = document.getElementById('adminQuestionSelect');
      const qId = sel.value;
      const q = questionsData.find(item => item.id === qId);
      if (!q) return;

      q.question = document.getElementById('editQuestionText').value;
      q.options.A = document.getElementById('editOptA').value;
      q.options.B = document.getElementById('editOptB').value;
      q.options.C = document.getElementById('editOptC').value;
      q.options.D = document.getElementById('editOptD').value;
      q.correctAnswer = document.getElementById('editCorrectAnswer').value;

      if (!q.explanation) q.explanation = {};
      q.explanation.topic = document.getElementById('editTopic').value;
      q.explanation.translation = document.getElementById('editTrans').value;
      q.explanation.why = document.getElementById('editWhy').value;
      q.explanation.wrong = document.getElementById('editWrong').value;
      q.explanation.tip = document.getElementById('editTip').value;

      localStorage.setItem('avcd6_custom_data', JSON.stringify(questionsData));
      buildShuffledChoices();
      renderApp();
      alert(`Đã lưu thay đổi cho câu ${qId} thành công!`);
    }

    function deleteSelectedQuestion() {
      const qId = document.getElementById('adminQuestionSelect').value;
      if (confirm(`Bạn có chắc muốn xóa câu hỏi ${qId} này không?`)) {
        questionsData = questionsData.filter(q => q.id !== qId);
        localStorage.setItem('avcd6_custom_data', JSON.stringify(questionsData));
        buildShuffledChoices();
        populateAdminSelect();
        if (questionsData.length > 0) loadQuestionToEdit(questionsData[0].id);
        renderApp();
        alert('Đã xóa câu hỏi thành công!');
      }
    }

    function openAddQuestionForm() {
      const newId = 'custom_' + Date.now();
      const newQ = {
        id: newId,
        exam: 1,
        qNum: questionsData.length + 1,
        part: 'VOCABULARY',
        partName: 'Từ vựng (Vocabulary)',
        question: 'Câu hỏi mới tạo...',
        options: { A: 'Đáp án A', B: 'Đáp án B', C: 'Đáp án C', D: 'Đáp án D' },
        correctAnswer: 'A',
        passage: '',
        explanation: {
          translation: 'Dịch nghĩa câu hỏi mới...',
          why: 'Giải thích tại sao chọn đáp án này...',
          wrong: 'Giải thích tại sao các câu khác sai...',
          tip: 'MẸO QUA MÔN: Dấu hiệu nhận biết nhanh...',
          topic: 'Từ vựng'
        }
      };

      questionsData.push(newQ);
      localStorage.setItem('avcd6_custom_data', JSON.stringify(questionsData));
      buildShuffledChoices();
      populateAdminSelect();
      document.getElementById('adminQuestionSelect').value = newId;
      loadQuestionToEdit(newId);
      renderApp();
      alert('Đã thêm 1 câu hỏi mới vào cuối danh sách!');
    }

    function exportDataJSON() {
      const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(questionsData, null, 2));
      const downloadAnchor = document.createElement('a');
      downloadAnchor.setAttribute("href", dataStr);
      downloadAnchor.setAttribute("download", "avcd6_custom_questions.json");
      document.body.appendChild(downloadAnchor);
      downloadAnchor.click();
      downloadAnchor.remove();
    }

    function importDataJSON(event) {
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function(e) {
        try {
          const parsed = JSON.parse(e.target.result);
          if (Array.isArray(parsed)) {
            questionsData = parsed;
            localStorage.setItem('avcd6_custom_data', JSON.stringify(questionsData));
            buildShuffledChoices();
            populateAdminSelect();
            renderApp();
            alert(`Đã nhập thành công ${parsed.length} câu hỏi!`);
          } else {
            alert('File JSON không đúng định dạng!');
          }
        } catch(err) {
          alert('Lỗi đọc file JSON: ' + err.message);
        }
      };
      reader.readAsText(file);
    }

    function resetDefaultData() {
      if (confirm('Khôi phục toàn bộ 250 câu hỏi về dữ liệu gốc?')) {
        localStorage.removeItem('avcd6_custom_data');
        questionsData = JSON.parse(JSON.stringify(DEFAULT_DATA));
        buildShuffledChoices();
        populateAdminSelect();
        renderApp();
        alert('Đã khôi phục dữ liệu gốc chuẩn 5 đề!');
      }
    }

    
    // ==========================================
    // ANALYTICS & MISTAKES TRACKING MODAL
    // ==========================================
    function toggleAnalyticsModal(show) {
      const modal = document.getElementById('analyticsModal');
      if (!modal) return;
      if (show) {
        renderAnalyticsModal();
        modal.classList.remove('hidden');
      } else {
        modal.classList.add('hidden');
      }
    }

    function renderAnalyticsModal() {
      const total = questionsData.length || 250;
      let answered = 0;
      let cleanCorrect = 0;
      let singleWrong = 0;
      let heavyWrong = 0;

      const mistakesList = [];

      questionsData.forEach(q => {
        const stat = questionStats[q.id];
        if (stat && stat.totalAttempts > 0) {
          answered++;
          if (stat.wrongCount === 0) {
            cleanCorrect++;
          } else if (stat.wrongCount === 1) {
            singleWrong++;
          } else if (stat.wrongCount >= 2) {
            heavyWrong++;
          }

          if (stat.wrongCount > 0) {
            mistakesList.push({
              q: q,
              wrongCount: stat.wrongCount,
              correctCount: stat.correctCount || 0,
              totalAttempts: stat.totalAttempts || 0,
              currentChoice: userAnswers[q.id],
              isResolved: userAnswers[q.id] === q.correctAnswer
            });
          }
        }
      });

      const percent = Math.round((answered / total) * 100);
      const ansEl = document.getElementById('modalStatAnswered');
      if (ansEl) ansEl.textContent = answered;
      const pctEl = document.getElementById('modalStatPercent');
      if (pctEl) pctEl.textContent = `${percent}% hoàn thành`;
      const cleanEl = document.getElementById('modalStatCleanCorrect');
      if (cleanEl) cleanEl.textContent = cleanCorrect;
      const snglEl = document.getElementById('modalStatSingleWrong');
      if (snglEl) snglEl.textContent = singleWrong;
      const hvyEl = document.getElementById('modalStatHeavyWrong');
      if (hvyEl) hvyEl.textContent = heavyWrong;
      const topCountEl = document.getElementById('modalTopCount');
      if (topCountEl) topCountEl.textContent = `${mistakesList.length} câu có tiền sử sai`;

      // Sort mistakesList: highest wrongCount first
      mistakesList.sort((a, b) => b.wrongCount - a.wrongCount);

      const topListEl = document.getElementById('modalTopMistakesList');
      if (topListEl) {
        if (mistakesList.length === 0) {
          topListEl.innerHTML = `
            <div class="p-6 bg-slate-50 dark:bg-slate-800/50 rounded-2xl text-center text-slate-500">
              <span class="text-3xl block mb-2">🎉</span>
              <div class="font-bold text-slate-700 dark:text-slate-300">Chưa có câu nào bị làm sai!</div>
              <div class="text-[11px] mt-1">Hãy tiếp tục làm bài ôn tập để hệ thống tự động ghi nhận và phát hiện bẫy sai cho bạn.</div>
            </div>
          `;
        } else {
          topListEl.innerHTML = mistakesList.slice(0, 15).map((item, idx) => {
            const q = item.q;
            const isHeavy = item.wrongCount >= 2;
            return `
              <div class="p-3 rounded-xl border ${isHeavy ? 'border-rose-300 dark:border-rose-800/80 bg-rose-50/60 dark:bg-rose-950/20' : 'border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-800/60'} flex items-center justify-between gap-3">
                <div class="flex items-center gap-2.5 min-w-0">
                  <span class="w-6 h-6 rounded-lg ${isHeavy ? 'bg-rose-600 text-white' : 'bg-slate-200 dark:bg-slate-700 text-slate-700 dark:text-slate-200'} font-bold font-mono text-xs flex items-center justify-center flex-shrink-0">
                    #${idx + 1}
                  </span>
                  <div class="min-w-0">
                    <div class="flex items-center gap-2">
                      <span class="font-bold text-slate-900 dark:text-white">Đề ${q.exam} • Câu ${q.qNum}</span>
                      <span class="badge-pill ${isHeavy ? 'bg-rose-200 text-rose-900 dark:bg-rose-900 dark:text-rose-100 font-black' : 'bg-amber-100 text-amber-800 dark:bg-amber-900 dark:text-amber-200 font-bold'} text-[10px]">
                        ❌ Sai ${item.wrongCount} lần
                      </span>
                      ${item.isResolved ? `<span class="badge-pill bg-emerald-100 text-emerald-800 dark:bg-emerald-900 dark:text-emerald-200 text-[10px] font-bold">✔ Đã sửa</span>` : ''}
                    </div>
                    <p class="text-[11px] text-slate-600 dark:text-slate-300 truncate mt-0.5">
                      ${q.question || q.passage?.slice(0, 80) || ''}
                    </p>
                  </div>
                </div>
                <button onclick="toggleAnalyticsModal(false); jumpToQuestionFromModal('${q.id}', ${q.exam})" class="px-3 py-1.5 bg-brand-600 hover:bg-brand-700 text-white rounded-xl text-xs font-bold transition-all shadow-sm flex items-center gap-1 flex-shrink-0">
                  <span>🎯</span> Làm ngay
                </button>
              </div>
            `;
          }).join('');
        }
      }
    }

    function jumpToQuestionFromModal(qId, examNum) {
      if (currentMode !== 'study') {
        setMode('study');
      }
      selectCategory('exam', examNum);
      setTimeout(() => {
        scrollToQuestion(qId);
      }, 120);
    }

    function exportUserData() {
      const exportPayload = {
        userAnswers: userAnswers,
        questionStats: questionStats,
        mistakes: Array.from(mistakes),
        exportedAt: new Date().toISOString()
      };
      const jsonStr = JSON.stringify(exportPayload);
      navigator.clipboard.writeText(jsonStr).then(() => {
        alert(`Đã sao chép toàn bộ mã tiến độ vào bộ nhớ tạm (Clipboard)!\nBạn có thể dán (Paste) mã này vào mục \"Nhập Mã Đồng Bộ\" trên điện thoại để tiếp tục học.`);
      }).catch(() => {
        prompt('Sao chép chuỗi mã này để chuyển thiết bị:', jsonStr);
      });
    }

    function importUserData() {
      const input = prompt('Dán chuỗi mã tiến độ bạn đã sao chép vào đây:');
      if (!input) return;
      try {
        const parsed = JSON.parse(input);
        if (parsed.userAnswers) userAnswers = parsed.userAnswers;
        if (parsed.questionStats) questionStats = parsed.questionStats;
        if (parsed.mistakes) mistakes = new Set(parsed.mistakes);
        saveUserData();
        updateMistakesBadge();
        renderApp();
        renderAnalyticsModal();
        alert('Đồng bộ dữ liệu thành công!');
      } catch(e) {
        alert('Mã dữ liệu không hợp lệ. Vui lòng kiểm tra lại!');
      }
    }

    function resetAllProgress() {
      if (confirm('CẢNH BÁO: Bạn có chắc chắn muốn xóa TOÀN BỘ tiến độ, đáp án đã chọn và lịch sử số lần sai để làm lại từ đầu không?')) {
        userAnswers = {};
        questionStats = {};
        mistakes = new Set();
        localStorage.removeItem('avcd6_user_answers');
        localStorage.removeItem('avcd6_question_stats');
        localStorage.removeItem('avcd6_mistakes');
        updateMistakesBadge();
        renderApp();
        renderAnalyticsModal();
        alert('Đã xóa sạch tiến độ làm bài. Bạn có thể bắt đầu lại từ con số 0!');
      }
    }

    window.addEventListener('DOMContentLoaded', initApp);
  </script>

</body>
</html>
'''

out_html_path = os.path.join(BASE_DIR, 'index.html')
with open(out_html_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print('Updated index.html with GROUPED PASSAGE VIEW! Size:', os.path.getsize(out_html_path))
