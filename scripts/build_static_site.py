#!/usr/bin/env python3
"""
GELOTOLOGY LAB V5.0 — World Encyclopedia of Laughter & Knowledge Exploration Platform
Default Landing: Editorial Reading & Exploration Mode (10 distinct menus, 12-volume shelf,
3 reading depths, Light/Sepia/Dark themes, Tufte sidenotes, SVG anatomy diagrams, My Library).
Manager Mode: Full 302-entity SSOT DB Explorer preserved 100% intact.
"""

import json
import sqlite3
from pathlib import Path

from v5_content import (
    V5_ALL_CHAPTERS,
    V5_12_VOLUMES,
    V5_ANATOMY_CASES,
    V5_CURIOSITY,
    V5_EXPERIMENTS,
    V5_QUICK_SUMMARIES,
)
from v5_languages import V5_LANGUAGE_PROFILES

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "db" / "gelology.db"
OUT_DASH = ROOT_DIR / "dashboard" / "static_site.html"
OUT_ARTIFACT = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/f0c314fd-345b-4b67-8226-9608600e9fe9/gelology_lab_site.html"
)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>우리는 도대체 왜 웃는가 — 세계 웃음학 전집 &amp; 지식 탐험</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Noto+Serif+KR:wght@400;600;700&display=swap" rel="stylesheet" />
<style>
  :root {
    --bg: #FAF7F2; --surface: #FFFFFF; --ink: #23211E; --muted: #6E675F;
    --border: #E5DFD3; --accent: #8B3A2B; --accent-soft: #F5EBE6;
    --db-bg: #f6f4ef; --db-surface: #ffffff; --db-ink: #1e242b; --db-muted: #5b6572;
    --db-border: #ddd8ce; --db-accent: #1d4e89; --db-accent-soft: #eaf1f8;
    --ok: #15803d; --warn: #b45309;
    --reader-font-size: 18px;
    --reader-line-height: 1.88;
  }
  body.theme-sepia {
    --bg: #F3EAD8; --surface: #FAF4E8; --ink: #3B2E22; --muted: #786652;
    --border: #DFD2BA; --accent: #7C3AED; --accent-soft: #EDE5D5;
  }
  body.theme-dark {
    --bg: #1C1B18; --surface: #252420; --ink: #E8E3D9; --muted: #A69F93;
    --border: #36342E; --accent: #D98A76; --accent-soft: #2E2421;
  }
  body.theme-eink {
    --bg: #FFFFFF; --surface: #FFFFFF; --ink: #000000; --muted: #1F1F1F;
    --border: #000000; --accent: #000000; --accent-soft: #EAEAEA;
    --db-bg: #FFFFFF; --db-surface: #FFFFFF; --db-ink: #000000; --db-muted: #1F1F1F;
    --db-border: #000000; --db-accent: #000000; --db-accent-soft: #EAEAEA;
  }
  body.theme-eink *, body.theme-eink *::before, body.theme-eink *::after {
    transition: none !important; animation: none !important; box-shadow: none !important;
  }
  body.theme-eink .editorial-card:hover, body.theme-eink .book-cover:hover { transform: none !important; }
  body.theme-eink .editorial-card, body.theme-eink .box-panel, body.theme-eink .pill-btn, body.theme-eink .opt-btn {
    border: 1.5px solid #000000 !important;
  }
  body.theme-eink .book-cover {
    background: #FFFFFF !important; color: #000000 !important; border: 2px solid #000000 !important;
  }
  body.theme-eink .pill-btn.active, body.theme-eink .depth-bar button.active, body.theme-eink .cta-btn, body.theme-eink .mgr-btn {
    background: #000000 !important; color: #FFFFFF !important;
  }
  body.theme-eink nav.reader-tabs button.active {
    border-bottom: 3px solid #000000 !important; color: #000000 !important;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans KR", sans-serif; background: var(--bg); color: var(--ink); transition: background .2s, color .2s; }

  #progress-wrap { position: fixed; top: 0; left: 0; width: 100%; height: 3px; background: transparent; z-index: 1000; }
  #progress-bar { height: 100%; width: 0%; background: var(--accent); transition: width .1s; }

  /* Header & Reader Nav */
  header.site-header {
    position: sticky; top: 0; z-index: 900; background: var(--surface); border-bottom: 1px solid var(--border);
    padding: 10px 20px; display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
  }
  .brand { font-family: "Noto Serif KR", "Gowun Batang", serif; font-weight: 700; font-size: 17px; cursor: pointer; color: var(--ink); }
  .header-tools { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .pill-btn { background: transparent; border: 1px solid var(--border); color: var(--ink); padding: 6px 10px; border-radius: 6px; cursor: pointer; font-size: 12px; min-height: 34px; }
  .pill-btn:hover, .pill-btn.active { border-color: var(--accent); background: var(--accent-soft); color: var(--accent); font-weight: 600; }
  .mgr-btn { background: #1e293b; color: #f8fafc; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 600; min-height: 34px; }

  nav.reader-tabs {
    background: var(--surface); border-bottom: 1px solid var(--border); padding: 0 20px;
    display: flex; gap: 4px; overflow-x: auto; scrollbar-width: none; -webkit-overflow-scrolling: touch;
  }
  nav.reader-tabs::-webkit-scrollbar { display: none; }
  nav.reader-tabs button {
    background: transparent; border: none; border-bottom: 2px solid transparent; color: var(--muted);
    padding: 10px 12px; cursor: pointer; font-size: 13px; white-space: nowrap; font-weight: 500; min-height: 42px;
  }
  nav.reader-tabs button:hover { color: var(--ink); }
  nav.reader-tabs button.active { color: var(--accent); border-bottom-color: var(--accent); font-weight: 700; }

  /* Editorial Home */
  .container { max-width: 1120px; margin: 0 auto; padding: 28px 20px 80px; }
  .hero {
    padding: 44px 28px; border-radius: 14px; background: var(--surface); border: 1px solid var(--border);
    margin-bottom: 32px; text-align: center;
  }
  .hero h1 { font-family: "Noto Serif KR", "Gowun Batang", serif; font-size: 36px; line-height: 1.3; margin: 0 0 14px; }
  .hero p { font-size: 16px; color: var(--muted); max-width: 660px; margin: 0 auto 24px; line-height: 1.7; }
  .cta-btn { background: var(--accent); color: #fff; border: none; padding: 12px 24px; border-radius: 8px; font-size: 15px; font-weight: 700; cursor: pointer; min-height: 44px; }
  .home-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 18px; margin-bottom: 36px; }
  .editorial-card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 20px; cursor: pointer; transition: transform .15s, border-color .15s; }
  .editorial-card:hover { border-color: var(--accent); transform: translateY(-2px); }
  .kicker { font-size: 11px; font-weight: 700; color: var(--accent); letter-spacing: .6px; margin-bottom: 6px; text-transform: uppercase; }
  .editorial-card h3 { font-family: "Noto Serif KR", serif; font-size: 19px; margin: 0 0 8px; line-height: 1.4; }
  .editorial-card p { font-size: 14px; color: var(--muted); margin: 0; line-height: 1.65; }

  /* 12-Volume Book Shelf */
  .shelf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 16px; margin-top: 16px; }
  .book-cover {
    border-radius: 6px 10px 10px 6px; padding: 18px 14px; color: #fff; min-height: 215px;
    display: flex; flex-direction: column; justify-content: space-between; cursor: pointer;
    box-shadow: 4px 6px 14px rgba(0,0,0,0.12); transition: transform .15s;
  }
  .book-cover:hover { transform: translateY(-4px); }
  .book-cover .b-num { font-size: 11px; opacity: .85; font-weight: 700; }
  .book-cover .b-title { font-family: "Noto Serif KR", serif; font-size: 16px; font-weight: 700; line-height: 1.35; margin: 8px 0; }
  .book-cover .b-sub { font-size: 11.5px; opacity: .88; line-height: 1.4; }

  /* Paper Book Reader */
  .reader-wrap { display: flex; min-height: calc(100vh - 100px); }
  .toc-drawer {
    width: 290px; flex-shrink: 0; background: var(--surface); border-right: 1px solid var(--border);
    padding: 18px 14px; position: sticky; top: 96px; height: calc(100vh - 96px); overflow-y: auto;
  }
  .toc-drawer.collapsed { display: none; }
  .toc-part { font-size: 11px; font-weight: 700; color: var(--accent); margin: 14px 0 6px; }
  .toc-item { display: block; width: 100%; text-align: left; background: transparent; border: none; padding: 8px 9px; border-radius: 6px; cursor: pointer; color: var(--ink); font-size: 12.5px; line-height: 1.4; min-height: 36px; }
  .toc-item:hover, .toc-item.active { background: var(--accent-soft); color: var(--accent); font-weight: 700; }
  .reader-main { flex: 1; padding: 36px 24px 90px; display: flex; justify-content: center; overflow-x: hidden; }
  article.book-article { width: 100%; max-width: 720px; font-family: "Noto Serif KR", "Gowun Batang", Georgia, serif; font-size: var(--reader-font-size); line-height: var(--reader-line-height); position: relative; }
  .depth-bar { display: inline-flex; flex-wrap: wrap; gap: 4px; background: var(--surface); border: 1px solid var(--border); padding: 4px; border-radius: 8px; margin-bottom: 18px; font-family: sans-serif; }
  .depth-bar button { border: none; background: transparent; color: var(--muted); padding: 7px 12px; border-radius: 6px; cursor: pointer; font-size: 12.5px; font-weight: 600; min-height: 36px; }
  .depth-bar button.active { background: var(--accent); color: #fff; }
  .ch-title { font-size: 30px; line-height: 1.35; margin: 0 0 8px; }
  .sec-block { margin-bottom: 32px; position: relative; }
  .sec-block p { margin: 0 0 18px; word-break: keep-all; }
  sup.sn-ref { font-family: sans-serif; font-size: 11px; font-weight: 700; color: var(--accent); cursor: pointer; padding: 0 5px; background: var(--accent-soft); border-radius: 3px; margin-left: 2px; }
  .sidenote-box { font-family: sans-serif; font-size: 12.5px; line-height: 1.55; color: var(--muted); background: var(--surface); border: 1px solid var(--border); border-left: 3px solid var(--accent); border-radius: 6px; padding: 10px 12px; margin: 10px 0 16px; }
  @media (min-width: 1180px) {
    .reader-main { padding-right: 320px; }
    .sidenotes-margin { position: absolute; right: -305px; top: 30px; width: 265px; }
  }
  @media (max-width: 1179px) { .sidenote-box { display: none; } .sidenote-box.open { display: block; } }
  /* Galaxy Z Fold 6 Unfolded & Onyx Boox Go 7 (600px ~ 960px) */
  @media (min-width: 580px) and (max-width: 960px) {
    .container { padding: 20px 18px 72px; }
    .home-grid { grid-template-columns: repeat(2, 1fr); gap: 14px; }
    .shelf-grid { grid-template-columns: repeat(3, 1fr); gap: 12px; }
    .reader-main { padding: 26px 20px 80px; }
    article.book-article { max-width: 680px; }
  }
  @media (max-width: 820px) {
    .toc-drawer { position: fixed; left: 0; top: 96px; z-index: 850; box-shadow: 4px 0 18px rgba(0,0,0,0.15); width: 82vw; max-width: 310px; }
    .hero h1 { font-size: 26px; }
  }
  /* Galaxy Z Fold 6 Cover Screen & Small Phones (<= 460px) */
  @media (max-width: 460px) {
    header.site-header { padding: 8px 12px; gap: 6px; }
    .brand { font-size: 14.5px; }
    .header-tools { width: 100%; justify-content: flex-start; gap: 4px; }
    .pill-btn { padding: 5px 8px; font-size: 11.5px; }
    .mgr-btn { padding: 5px 9px; font-size: 11.5px; }
    nav.reader-tabs { padding: 0 10px; }
    nav.reader-tabs button { padding: 9px 10px; font-size: 12.5px; }
    .container { padding: 16px 12px 68px; }
    .hero { padding: 28px 16px; }
    .hero h1 { font-size: 23px; }
    .home-grid { grid-template-columns: 1fr; gap: 12px; }
    .shelf-grid { grid-template-columns: repeat(2, 1fr); gap: 10px; }
    .book-cover { min-height: 175px; padding: 14px 12px; }
    .reader-main { padding: 18px 14px 72px; }
    .ch-title { font-size: 24px; }
  }

  /* Interactive Modules */
  .box-panel { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 22px; margin-bottom: 20px; }
  .hidden { display: none !important; }
  .opt-btn { display: block; width: 100%; text-align: left; padding: 12px 14px; margin: 8px 0; background: var(--bg); border: 1px solid var(--border); border-radius: 8px; cursor: pointer; font-size: 14px; color: var(--ink); }
  .opt-btn:hover { border-color: var(--accent); background: var(--accent-soft); }
  .feedback-box { background: var(--accent-soft); border-left: 4px solid var(--accent); padding: 12px 16px; border-radius: 0 8px 8px 0; margin-top: 10px; font-size: 14px; }

  /* Manager Mode (Archive DB) */
  #manager-shell { display: none; background: var(--db-bg); color: var(--db-ink); min-height: calc(100vh - 54px); }
  #manager-shell.active { display: flex; }
  nav.db-nav { width: 260px; background: #182028; color: #e5e9f0; padding: 18px 14px; flex-shrink: 0; display: flex; flex-direction: column; gap: 4px; position: sticky; top: 53px; height: calc(100vh - 53px); overflow-y: auto; }
  nav.db-nav button { text-align: left; background: transparent; border: none; color: #cbd5e1; padding: 8px 10px; border-radius: 6px; cursor: pointer; font-size: 13px; }
  nav.db-nav button:hover, nav.db-nav button.active { background: #2b3744; color: #fff; font-weight: 600; }
  main.db-main { flex: 1; padding: 24px 32px; max-width: 1280px; min-width: 0; }
  .db-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 12px; margin-bottom: 24px; }
  .db-card { background: var(--db-surface); border: 1px solid var(--db-border); border-radius: 10px; padding: 14px 16px; cursor: pointer; }
  .db-card .num { font-size: 26px; font-weight: 700; color: var(--db-accent); }
  table { width: 100%; border-collapse: collapse; background: var(--db-surface); border: 1px solid var(--db-border); border-radius: 8px; overflow: hidden; margin: 10px 0; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--db-border); font-size: 13px; vertical-align: top; }
  th { background: #efece4; font-weight: 600; }
  .tag { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; background: var(--db-accent-soft); color: var(--db-accent); margin: 2px 2px 2px 0; font-weight: 600; }
  .tag.ok { background: #dcfce7; color: var(--ok); }
  .tag.warn { background: #fef3c7; color: var(--warn); }
  .link-id { color: var(--db-accent); font-weight: 600; cursor: pointer; text-decoration: underline; }
  .md-render { line-height: 1.68; font-size: 14.5px; }
  .md-render details { background: #fffbeb; border: 1px solid #fcd34d; border-radius: 8px; padding: 10px 14px; margin-top: 16px; }
  .md-render summary { cursor: pointer; font-weight: 700; color: var(--warn); }
  @media (max-width: 820px) { #manager-shell.active { flex-direction: column; } nav.db-nav { width: 100%; height: auto; position: static; } }
</style>
</head>
<body>
<div id="progress-wrap"><div id="progress-bar"></div></div>

<header class="site-header">
  <div class="brand" onclick="switchToReader('home')">우리는 도대체 왜 웃는가 · GELOLOGY</div>
  <div class="header-tools">
    <button class="pill-btn" id="btn-theme-light" onclick="setTheme('light')">☀️ 밝음</button>
    <button class="pill-btn" id="btn-theme-sepia" onclick="setTheme('sepia')">📜 세피아</button>
    <button class="pill-btn" id="btn-theme-dark" onclick="setTheme('dark')">🌙 다크</button>
    <button class="pill-btn" id="btn-theme-eink" onclick="setTheme('eink')">📖 E-Ink (Go 7)</button>
    <button class="pill-btn" onclick="adjFont(-1)">A-</button>
    <button class="pill-btn" onclick="adjFont(1)">A+</button>
    <button class="pill-btn" onclick="exportAllDataJson()" title="전체 연구 데이터·전집·인물·언어 JSON 다운로드">📥 전체 JSON</button>
    <button class="mgr-btn" id="mgr-toggle-btn" onclick="toggleManagerMode()">🔬 연구소 관리자 모드</button>
  </div>
</header>

<!-- READER NAVIGATION -->
<nav class="reader-tabs" id="reader-tabs">
  <button class="active" onclick="openReaderTab('home', this)">🏠 홈</button>
  <button onclick="openReaderTab('books', this)">📚 웃음학 전집 (12권)</button>
  <button onclick="openReaderTab('curiosity', this)">🧭 호기심 탐험 (16)</button>
  <button onclick="openReaderTab('anatomy', this)">🔍 유머 해부학</button>
  <button onclick="openReaderTab('figures', this)">🎭 인류를 웃긴 사람들</button>
  <button onclick="openReaderTab('world', this)">🌍 세계 웃음 여행</button>
  <button onclick="openReaderTab('animals', this)">🐾 인간만 웃는가</button>
  <button onclick="openReaderTab('patterns', this)">🧩 웃음의 기술</button>
  <button onclick="openReaderTab('experiments', this)">🧪 직접 실험하기</button>
  <button onclick="openReaderTab('library', this)">🔖 나의 서재</button>
</nav>

<!-- READER SHELL -->
<div id="reader-shell"></div>

<!-- MANAGER MODE SHELL (ORIGINAL 302-ENTITY ARCHIVE DB) -->
<div id="manager-shell">
  <nav class="db-nav" id="db-nav">
    <button class="active" onclick="showDbView('home', this)">① 대시보드 홈 &amp; 통계</button>
    <button onclick="showDbView('fields', this)">② 7계열·36분과 학문 지도</button>
    <button onclick="showDbView('study', this)">③ 30일 학습 &amp; 구술시험장</button>
    <button onclick="showDbView('papers', this)">④ 논문·문헌 도서관 (38)</button>
    <button onclick="showDbView('concepts', this)">⑤ 20대 근본 개념 사전</button>
    <button onclick="showDbView('patterns', this)">⑥ 7직교 패턴 사전 (20)</button>
    <button onclick="showDbView('animals', this)">⑦ 비교동물 아카이브 (20)</button>
    <button onclick="showDbView('history', this)">⑧ 세계 역사·고고 사료관 (12)</button>
    <button onclick="showDbView('languages', this)">⑨ 다국어·5단계 번역실 (24)</button>
    <button onclick="showDbView('figures', this)">⑩ 글로벌 인물·사례 부검 (35)</button>
    <button onclick="showDbView('hypotheses', this)">⑪ 가설·실험·주장·증거·반례</button>
    <button onclick="showDbView('books', this)">⑫ 10권 연구총서 아카이브</button>
    <button onclick="showDbView('ideas', this)">⑭ 아이디어함 (로컬 저장/내보내기)</button>
    <button onclick="showDbView('docs', this)">⑬ 헌장·로드맵·전체 제어문서</button>
  </nav>
  <main class="db-main">
    <div style="display:flex;gap:10px;margin-bottom:20px;">
      <input id="searchBox" style="flex:1;padding:10px;border:1px solid var(--db-border);border-radius:8px;" placeholder="연구 DB 통합 검색 (ID, 제목, DOI, 본문...)" onkeydown="if(event.key==='Enter') runDbSearch()" />
      <button onclick="runDbSearch()" style="padding:10px 16px;background:var(--db-accent);color:#fff;border:none;border-radius:8px;cursor:pointer;">검색</button>
    </div>
    <div id="db-content">불러오는 중...</div>
  </main>
</div>

<script>
const DATA = __GELOLOGY_DATA_JSON__;
const VOLUMES = __V5_VOLUMES_JSON__;
const CHAPTERS = __V5_CHAPTERS_JSON__;
const QUICK = __V5_QUICK_JSON__;
const CURIOSITY = __V5_CURIOSITY_JSON__;
const ANATOMY = __V5_ANATOMY_JSON__;
const EXPERIMENTS = __V5_EXPERIMENTS_JSON__;
const LANG_PROFILES = __V5_LANG_PROFILES_JSON__;

let isManager = false;
let currentReaderTab = 'home';
let currentChapter = localStorage.getItem('gel_last_ch') || 'CH-00';
let currentDepth = 'book';
let fontSize = 18;
const readerShell = document.getElementById('reader-shell');
const dbContent = document.getElementById('db-content');
let lastDbFn = () => loadDbHome();

function esc(s){ return String(s??'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

function setTheme(t){
  document.body.classList.remove('theme-sepia','theme-dark','theme-eink');
  if(t==='sepia') document.body.classList.add('theme-sepia');
  if(t==='dark') document.body.classList.add('theme-dark');
  if(t==='eink') document.body.classList.add('theme-eink');
  ['light','sepia','dark','eink'].forEach(k=>{
    const b = document.getElementById('btn-theme-'+k);
    if(b) b.classList.toggle('active', k===t);
  });
  try { localStorage.setItem('gel_theme', t); } catch(e){}
}
function adjFont(delta){
  fontSize = Math.min(24, Math.max(15, fontSize + delta));
  document.documentElement.style.setProperty('--reader-font-size', fontSize + 'px');
  try { localStorage.setItem('gel_font_size', String(fontSize)); } catch(e){}
}
(function initPrefs(){
  try {
    const savedTheme = localStorage.getItem('gel_theme') || 'light';
    setTheme(savedTheme);
    const savedFont = parseInt(localStorage.getItem('gel_font_size')||'18', 10);
    if(savedFont >= 15 && savedFont <= 24){
      fontSize = savedFont;
      document.documentElement.style.setProperty('--reader-font-size', fontSize + 'px');
    }
  } catch(e){}
})();

function toggleManagerMode(){
  isManager = !isManager;
  document.getElementById('reader-shell').classList.toggle('hidden', isManager);
  document.getElementById('reader-tabs').classList.toggle('hidden', isManager);
  document.getElementById('manager-shell').classList.toggle('active', isManager);
  document.getElementById('progress-wrap').style.display = isManager ? 'none' : 'block';
  document.getElementById('mgr-toggle-btn').textContent = isManager ? '📖 독서 모드로 돌아가기' : '🔬 연구소 관리자 모드';
  if(isManager && dbContent.innerHTML==='불러오는 중...') loadDbHome();
}

function switchToReader(tab){
  if(isManager) toggleManagerMode();
  openReaderTab(tab);
}

function jumpToDbEntity(id){
  if(!isManager) toggleManagerMode();
  openDbEntity(id);
}

window.addEventListener('scroll', ()=>{
  if(isManager) return;
  const h = document.documentElement.scrollHeight - window.innerHeight;
  const pct = h > 0 ? Math.min(100, Math.max(0, (window.scrollY / h) * 100)) : 0;
  document.getElementById('progress-bar').style.width = pct.toFixed(1) + '%';
});

function openReaderTab(tab, btn){
  currentReaderTab = tab;
  if(btn){ document.querySelectorAll('#reader-tabs button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
  if(tab==='home') renderHome();
  else if(tab==='books') renderBookReader(currentChapter);
  else if(tab==='curiosity') renderCuriosity();
  else if(tab==='anatomy') renderAnatomy();
  else if(tab==='figures') renderFigures();
  else if(tab==='world') renderWorld();
  else if(tab==='animals') renderAnimals();
  else if(tab==='patterns') renderPatterns();
  else if(tab==='experiments') renderExperiments();
  else if(tab==='library') renderMyLibrary();
  window.scrollTo(0,0);
}

/* ==================== A~H EDITORIAL HOME ==================== */
function renderHome(){
  const lastCh = CHAPTERS[currentChapter] || CHAPTERS['CH-00'];
  const readList = JSON.parse(localStorage.getItem('gel_read_chs') || '[]');
  const shelf = VOLUMES.map(v => `
    <div class="book-cover" style="background:${v.color}" onclick="openVolumeFromHome('${v.vol_id}')">
      <div><div class="b-num">${esc(v.num)}</div><div class="b-title">${esc(v.title)}</div></div>
      <div class="b-sub">${esc(v.subtitle)}</div>
    </div>`).join('');

  readerShell.innerHTML = `<div class="container">
    <section class="hero">
      <div class="kicker">GELOTOLOGY LAB V5.0 · 세계 웃음학 전집</div>
      <h1>우리는 도대체 왜 웃는가.</h1>
      <p>고대 인류의 농담부터 동물의 장난, 현대 인터넷 유머, 인공지능까지. 웃음이라는 현상에 관한 세계적인 지적 탐험.</p>
      <button class="cta-btn" onclick="openChapterInReader('CH-00')">📖 프롤로그부터 읽기 시작하기</button>
    </section>

    <div class="home-grid">
      <div class="editorial-card" onclick="openChapterInReader('${esc(lastCh.id)}')">
        <div class="kicker">H · 이어서 읽기 (${readList.length}/4장 완독)</div>
        <h3>${esc(lastCh.num)}. ${esc(lastCh.title)}</h3>
        <p>${esc(lastCh.subtitle)}</p>
      </div>
      <div class="editorial-card" onclick="openChapterInReader('CH-01')">
        <div class="kicker">B · 오늘의 읽을거리</div>
        <h3>엘리베이터 안의 0.3초: 진짜 웃음과 가면</h3>
        <p>눈가는 웃지 않고 입꼬리만 올라간 가짜 웃음을, 우리 뇌의 측두엽(STG/STS)은 어떻게 0.3초 만에 감별할까?</p>
      </div>
      <div class="editorial-card" onclick="openChapterInReader('CH-02')">
        <div class="kicker">C · 오늘의 기묘한 발견</div>
        <h3>유령의 집 비명 1초 뒤에 터지는 폭소</h3>
        <p>공포와 유머는 정반대가 아니다. 위협과 안전이 동시에 충돌할 때 뇌의 안전 스위치가 켜진다.</p>
      </div>
      <div class="editorial-card" onclick="openReaderTab('anatomy')">
        <div class="kicker">D · 오늘의 유머 해부</div>
        <h3>말뚝이는 왜 벼슬을 읊다가 개다리소반을 꺼냈을까</h3>
        <p>분석 결과를 먼저 숨긴 채 장면을 읽고, 기대-충돌-재해석의 구조를 직접 해부해 보세요.</p>
      </div>
      <div class="editorial-card" onclick="openReaderTab('figures')">
        <div class="kicker">F · 인류를 웃긴 사람들</div>
        <h3>탁재훈과 빌 버, 이수지와 셰인 길리스까지 37인</h3>
        <p>현대 예능·유튜브·글로벌 스탠드업 22인과 고전 거장 15인의 웃기는 기술과 BVT 경계선을 심층 해부합니다.</p>
      </div>
      <div class="editorial-card" onclick="openReaderTab('curiosity')">
        <div class="kicker">G · 아직 풀리지 않은 질문</div>
        <h3>왜 웃으면 안 되는 곳에서 더 웃긴가?</h3>
        <p>장례식장의 실소부터 원숭이의 장난, AI의 유머 한계까지 16가지 미스터리를 탐험합니다.</p>
      </div>
    </div>

    <div class="kicker">E · 세계 웃음학 12권 전집</div>
    <h2 style="font-family:'Noto Serif KR',serif;margin:4px 0 8px;">12권의 책으로 만나는 웃음의 모든 것</h2>
    <p style="color:var(--muted);font-size:14px;margin-bottom:16px;">12권 전집 총 49개 장 전편이 집필 완료되어 3가지 깊이(빠르게 · 책처럼 · 학술적으로)로 읽을 수 있습니다.</p>
    <div class="shelf-grid">${shelf}</div>
  </div>`;
}

function openVolumeFromHome(volId){
  const v = VOLUMES.find(x=>x.vol_id===volId);
  if(v && v.chapters.length){
    currentChapter = v.chapters[0].id;
    openReaderTab('books');
  }
}
function openChapterInReader(chId){
  currentChapter = chId;
  openReaderTab('books');
}

/* ==================== 01. 12-VOLUME BOOK READER ==================== */
function renderBookReader(chId){
  currentChapter = chId;
  localStorage.setItem('gel_last_ch', chId);
  let tocHtml = `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
    <b style="font-size:13px;">📚 12권 전집 목차</b>
    <button class="pill-btn" onclick="document.getElementById('v5-toc').classList.toggle('collapsed')">접기</button>
  </div>`;
  VOLUMES.forEach(v => {
    tocHtml += `<div class="toc-part">${esc(v.num)}. ${esc(v.title)}</div>`;
    v.chapters.forEach(c => {
      const act = c.id === chId ? 'active' : '';
      const tag = c.status === 'published' ? c.read_time : '연구 예정';
      tocHtml += `<button class="toc-item ${act}" onclick="renderBookReader('${esc(c.id)}')">${esc(c.num)}. ${esc(c.title)} <span style="font-size:10px;opacity:.7;">(${esc(tag)})</span></button>`;
    });
  });

  const ch = CHAPTERS[chId];
  let articleHtml = '';
  if(!ch){
    let found = null, volName = '';
    VOLUMES.forEach(v => v.chapters.forEach(c => { if(c.id===chId){ found=c; volName=v.num+' '+v.title; } }));
    const entBtns = (found?.entities||[]).map(eid =>
      `<button class="pill-btn" style="margin:4px;" onclick="jumpToDbEntity('${esc(eid)}')">🔬 ${esc(eid)} 근거 데이터 보기</button>`
    ).join('');
    articleHtml = `<div class="kicker">${esc(volName)}</div>
      <h1 class="ch-title">${esc(found?.num||'')} ${esc(found?.title||'')}</h1>
      <div class="box-panel" style="margin-top:20px;">
        <p>이 챕터는 현재 <b>연구 예정(기초 데이터 축적 단계)</b>입니다. 연구되지 않은 내용을 완성된 책처럼 꾸며내지 않고, 아래 연결된 실제 DB 근거 자료만 먼저 공개합니다.</p>
        <div>${entBtns}</div>
      </div>
      <button class="cta-btn" onclick="renderBookReader('CH-00')">📖 완성된 제1권 프롤로그 읽기</button>`;
  } else {
    const readList = JSON.parse(localStorage.getItem('gel_read_chs') || '[]');
    const isRead = readList.includes(chId);
    const bms = JSON.parse(localStorage.getItem('gel_bookmarks') || '[]');
    const isBm = bms.includes(chId);

    const depthBar = `<div class="depth-bar">
      <button class="${currentDepth==='quick'?'active':''}" onclick="setDepth('quick')">⚡ 빠르게 읽기 (1~3분)</button>
      <button class="${currentDepth==='book'?'active':''}" onclick="setDepth('book')">📖 책처럼 읽기 (기본)</button>
      <button class="${currentDepth==='deep'?'active':''}" onclick="setDepth('deep')">🔬 학술적으로 깊게</button>
    </div>`;

    let bodyHtml = '';
    if(currentDepth === 'quick'){
      const q = QUICK[chId];
      const ents = (q?.entities||[]).map(eid=>`<button class="pill-btn" style="margin:3px;" onclick="jumpToDbEntity('${esc(eid)}')">${esc(eid)}</button>`).join('');
      bodyHtml = `<div class="box-panel">
        <div class="kicker">⚡ 1~3분 핵심 요약</div>
        <p><b>핵심 발견:</b> ${esc(q?.hook)}</p>
        <p><b>기억할 한 줄:</b> ${esc(q?.takeaway)}</p>
        <div>${ents}</div>
      </div>`;
    } else if(currentDepth === 'deep'){
      const ids = [];
      ch.sections.forEach(s => (s.sidenotes||[]).forEach(sn => { if(!ids.includes(sn.id)) ids.push(sn.id); }));
      bodyHtml = `<p style="font-family:sans-serif;font-size:14px;color:var(--muted);">이 장의 서사를 뒷받침하는 실제 원문·개념·가설·반례 DB 레코드입니다. 클릭하면 전체 25항목/9축 평가를 확인할 수 있습니다.</p>` +
        ids.map(eid => {
          const e = DATA.entities[eid];
          if(!e) return '';
          return `<div class="box-panel">
            <div class="kicker">${esc(e.entity_type)} · ${esc(e.id)} ${e.verification_scope?`· ${esc(e.verification_scope)}`:''}</div>
            <h3 style="margin:4px 0 8px;">${esc(e.title)}</h3>
            <p style="font-size:13.5px;color:var(--muted);">${esc(e.markdown.slice(0, 320).replace(/\n/g,' '))}...</p>
            <button class="pill-btn" onclick="jumpToDbEntity('${esc(e.id)}')">🔬 연구소 DB에서 전문 열기 →</button>
          </div>`;
        }).join('');
    } else {
      bodyHtml = ch.sections.map((sec, sIdx) => {
        let snRefs = '', snBoxes = '';
        if(sec.sidenotes && sec.sidenotes.length){
          snRefs = sec.sidenotes.map(sn => `<sup class="sn-ref" onclick="document.getElementById('sn-${chId}-${sIdx}-${sn.num}').classList.toggle('open')">[${sn.num}]</sup>`).join('');
          snBoxes = `<div class="sidenotes-margin">` + sec.sidenotes.map(sn => `
            <div class="sidenote-box" id="sn-${chId}-${sIdx}-${sn.num}">
              <div style="font-weight:700;color:var(--ink);margin-bottom:4px;display:flex;justify-content:space-between;">
                <span>[${sn.num}] ${esc(sn.label)}</span>
                <button class="pill-btn" style="padding:1px 6px;font-size:11px;" onclick="jumpToDbEntity('${esc(sn.id)}')">${esc(sn.id)} ↗</button>
              </div>
              <div>${esc(sn.text)}</div>
            </div>`).join('') + `</div>`;
        }
        const paras = sec.paragraphs.map((p, pIdx) => `<p>${esc(p)}${pIdx===sec.paragraphs.length-1?snRefs:''}</p>`).join('');
        return `<section class="sec-block"><div class="kicker">${esc(sec.stage)}</div><h2 style="font-size:21px;margin:2px 0 12px;">${esc(sec.title)}</h2>${paras}${snBoxes}</section>`;
      }).join('');
    }

    const nextBtn = ch.next_id ? `<button class="cta-btn" onclick="renderBookReader('${esc(ch.next_id)}')">다음 챕터 읽기 →</button>`
      : `<button class="cta-btn" onclick="openReaderTab('curiosity')">🧭 호기심 탐험으로 이어가기 →</button>`;

    articleHtml = `<div class="kicker">${esc(ch.part)}</div>
      <h1 class="ch-title">${esc(ch.title)}</h1>
      <p style="color:var(--muted);margin:0 0 14px;">${esc(ch.subtitle)}</p>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:18px;font-family:sans-serif;font-size:12px;">
        <span>⏱ ${esc(ch.read_time)}</span>
        <button class="pill-btn ${isRead?'active':''}" onclick="toggleRead('${esc(ch.id)}')">${isRead?'✓ 완독함':'완독 표시'}</button>
        <button class="pill-btn ${isBm?'active':''}" onclick="toggleBookmark('${esc(ch.id)}')">${isBm?'🔖 북마크됨':'북마크'}</button>
        <button class="pill-btn" onclick="document.getElementById('v5-toc').classList.toggle('collapsed')">☰ 목차</button>
      </div>
      ${depthBar}
      ${bodyHtml}
      <div style="margin-top:40px;padding-top:20px;border-top:1px solid var(--border);display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-family:sans-serif;">
        ${ch.prev_id ? `<button class="pill-btn" style="padding:10px 16px;" onclick="renderBookReader('${esc(ch.prev_id)}')">← 이전 챕터</button>` : '<span></span>'}
        ${nextBtn}
      </div>`;
  }

  readerShell.innerHTML = `<div class="reader-wrap">
    <aside class="toc-drawer" id="v5-toc">${tocHtml}</aside>
    <main class="reader-main"><article class="book-article">${articleHtml}</article></main>
  </div>`;
  window.scrollTo(0,0);
}

function setDepth(d){ currentDepth = d; renderBookReader(currentChapter); }
function toggleRead(id){
  let list = JSON.parse(localStorage.getItem('gel_read_chs') || '[]');
  list = list.includes(id) ? list.filter(x=>x!==id) : [...list, id];
  localStorage.setItem('gel_read_chs', JSON.stringify(list));
  renderBookReader(id);
}
function toggleBookmark(id){
  let list = JSON.parse(localStorage.getItem('gel_bookmarks') || '[]');
  list = list.includes(id) ? list.filter(x=>x!==id) : [...list, id];
  localStorage.setItem('gel_bookmarks', JSON.stringify(list));
  renderBookReader(id);
}

/* ==================== 02. CURIOSITY EXPLORER ==================== */
function renderCuriosity(){
  const items = CURIOSITY.map((c, idx) => `
    <div class="box-panel">
      <div class="kicker">미스터리 ${idx+1}</div>
      <h3 style="font-family:'Noto Serif KR',serif;margin:4px 0 8px;">${esc(c.q)}</h3>
      <p style="color:var(--muted);font-size:14.5px;line-height:1.65;">${esc(c.hook)}</p>
      <div style="margin-top:10px;">${c.entities.map(eid=>`<button class="pill-btn" style="margin:2px;" onclick="jumpToDbEntity('${esc(eid)}')">${esc(eid)} ↗</button>`).join('')}</div>
    </div>`).join('');
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">02 · 호기심 탐험</div>
    <h1 style="font-family:'Noto Serif KR',serif;">질문으로 열어보는 웃음의 세계</h1>
    <p style="color:var(--muted);margin-bottom:24px;">16개의 미스터리 질문을 따라가며 관련 논문·사례·가설로 바로 연결할 수 있습니다.</p>
    <div class="home-grid">${items}</div>
  </div>`;
}

/* ==================== 03. HUMOR ANATOMY (INTERACTIVE + SVG DIAGRAM) ==================== */
function renderAnatomy(){
  const cards = ANATOMY.map((a, idx) => {
    const [v1, v2, v3, v4] = a.diagram_vals;
    const svg = `<svg viewBox="0 0 360 110" style="width:100%;max-width:420px;background:var(--bg);border:1px solid var(--border);border-radius:8px;margin:10px 0;">
      <polyline fill="none" stroke="var(--accent)" stroke-width="3" points="20,${100-v1} 120,${100-v2} 230,${100-v3} 340,${100-v4}" />
      <circle cx="20" cy="${100-v1}" r="5" fill="var(--accent)" /><text x="12" y="105" font-size="10" fill="currentColor">기대형성</text>
      <circle cx="120" cy="${100-v2}" r="5" fill="var(--accent)" /><text x="100" y="105" font-size="10" fill="currentColor">위반충돌</text>
      <circle cx="230" cy="${100-v3}" r="5" fill="var(--accent)" /><text x="210" y="105" font-size="10" fill="currentColor">재해석</text>
      <circle cx="340" cy="${100-v4}" r="5" fill="var(--accent)" /><text x="310" y="105" font-size="10" fill="currentColor">웃음반응</text>
    </svg><div style="font-size:11px;color:var(--muted);">※ 구조 설명용 개념 모형 (실측 시계열 데이터 아님)</div>`;

    return `<div class="box-panel">
      <div class="kicker">해부 사례 ${idx+1} · ${esc(a.id)}</div>
      <h2 style="font-family:'Noto Serif KR',serif;margin:4px 0 8px;">${esc(a.title)}</h2>
      <p style="font-size:12.5px;color:var(--muted);">출처: ${esc(a.source_ref)}</p>
      <blockquote style="border-left:3px solid var(--accent);padding:10px 14px;background:var(--accent-soft);margin:12px 0;font-family:'Noto Serif KR',serif;line-height:1.75;">${esc(a.scene_context)}</blockquote>
      <p><b>🤔 먼저 생각해 보기:</b> ${esc(a.think_prompt)}</p>
      <textarea rows="2" style="width:100%;padding:8px;border:1px solid var(--border);border-radius:6px;margin-bottom:10px;background:var(--bg);color:var(--ink);" placeholder="왜 웃긴지(또는 왜 실패했는지) 내 생각을 먼저 적어보세요..."></textarea>
      <button class="cta-btn" style="padding:8px 16px;font-size:13px;" onclick="document.getElementById('anat-${idx}').classList.toggle('hidden')">유머 구조 단계별 해부 열기 / 닫기</button>
      <div id="anat-${idx}" class="hidden" style="margin-top:16px;padding-top:14px;border-top:1px dashed var(--border);">
        ${a.steps.map(s=>`<p style="margin:6px 0;"><b>${esc(s.label)}:</b> ${esc(s.text)}</p>`).join('')}
        ${svg}
        <div style="margin-top:10px;">${a.entities.map(eid=>`<button class="pill-btn" style="margin:2px;" onclick="jumpToDbEntity('${esc(eid)}')">🔬 ${esc(eid)} 상세</button>`).join('')}</div>
      </div>
    </div>`;
  }).join('');
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">03 · 유머 해부학</div>
    <h1 style="font-family:'Noto Serif KR',serif;">장면을 먼저 느끼고, 구조를 해부하다</h1>
    <p style="color:var(--muted);margin-bottom:24px;">분석 결과는 처음에 숨겨져 있습니다. 먼저 장면을 읽고 스스로 원인을 추론한 뒤 해부 버튼을 눌러 확인하세요.</p>
    ${cards}
  </div>`;
}

/* ==================== 04~07 SPECIALIZED EXPLORERS ==================== */
let figFilter = 'all';
function renderFigures(filter){
  if(filter) figFilter = filter;
  const allFigs = Object.values(DATA.entities).filter(e=>e.entity_type==='figure').sort((a,b)=>{
    const aMod = parseInt(a.id.slice(4),10) >= 16 ? 0 : 1;
    const bMod = parseInt(b.id.slice(4),10) >= 16 ? 0 : 1;
    if(aMod !== bMod) return aMod - bMod;
    return a.id.localeCompare(b.id);
  });
  const figs = allFigs.filter(f=>{
    const num = parseInt(f.id.slice(4),10);
    if(figFilter==='modern') return num >= 16;
    if(figFilter==='korean') return num >= 16 && (f.markdown.includes('대한민국') || f.id==='FIG-0012');
    if(figFilter==='standup') return num >= 16 && !f.markdown.includes('대한민국');
    if(figFilter==='classic') return num < 16;
    return true;
  });
  const modCount = allFigs.filter(f=>parseInt(f.id.slice(4),10)>=16).length;
  const clsCount = allFigs.length - modCount;
  const fBtn = (k, lbl) => `<button class="pill-btn ${figFilter===k?'active':''}" onclick="renderFigures('${k}')">${lbl}</button>`;
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">04 · 인류를 웃긴 사람들 (${allFigs.length}인)</div>
    <h1 style="font-family:'Noto Serif KR',serif;">탁재훈·빌 버·최양락부터 현대 ${modCount}인 &amp; 고전 거장 ${clsCount}인</h1>
    <div class="box-panel">
      <div class="kicker">비교 스포트라이트: 탁재훈(FIG-0016) vs 빌 버(FIG-0017) vs 최양락(FIG-0038)</div>
      <p><b>탁재훈</b>은 즉흥 역공과 능청으로 상대의 허세를 0.5초 만에 찌르고, <b>빌 버</b>는 통제된 분노(Mock Rage)를 자학으로 뒤집어 안전 스위치를 켜며, <b>최양락</b>은 충청도 사투리 뜸 들이기와 우회 풍자(네로 25시)로 한국 코미디 풍자의 계보를 세웠습니다.</p>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:18px;">
      ${fBtn('all', `전체 (${allFigs.length})`)}
      ${fBtn('modern', `🔥 현대·핫한 인물 (${modCount})`)}
      ${fBtn('korean', '🇰🇷 한국 예능·유튜브')}
      ${fBtn('standup', '🎙️ 글로벌 스탠드업·쇼')}
      ${fBtn('classic', `🏛️ 고전·역사 인물 (${clsCount})`)}
    </div>
    <div class="home-grid">${figs.map(f=>{
      const clean = stripFrontmatter(f.markdown).replace(/^#.*\n+/,'').replace(/[#*`]/g,'').replace(/\n+/g,' ').trim();
      const num = parseInt(f.id.slice(4),10);
      const tag = num >= 16 ? '🔥 현대 심층 분석' : '🏛️ 고전·역사';
      return `<div class="editorial-card" onclick="openFigureDetail('${esc(f.id)}')">
        <div class="kicker">${esc(f.id)} · ${tag}</div><h3>${esc(f.title)}</h3>
        <p>${esc(clean.slice(0,145))}...</p>
      </div>`;
    }).join('')}</div>
  </div>`;
}

function openFigureDetail(id){
  const f = DATA.entities[id];
  if(!f) return;
  const bodyHtml = mdToHtml(stripFrontmatter(f.markdown));
  readerShell.innerHTML = `<div class="reader-main" style="padding-right:24px;">
    <article class="book-article">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:18px;font-family:sans-serif;">
        <button class="pill-btn" onclick="renderFigures()">← 인물 목록으로</button>
        <button class="pill-btn" onclick="jumpToDbEntity('${esc(f.id)}')">🔬 연구 DB 원문·연결 보기</button>
      </div>
      <div class="kicker">${esc(f.id)} · 인물의 웃기는 기술 심층 해부</div>
      <div class="md-render" style="font-size:var(--reader-font-size);line-height:var(--reader-line-height);">${bodyHtml}</div>
      <div style="margin-top:32px;padding-top:16px;border-top:1px solid var(--border);display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font-family:sans-serif;">
        <button class="pill-btn" onclick="renderFigures()">← 인물 목록으로</button>
        <button class="pill-btn" onclick="jumpToDbEntity('${esc(f.id)}')">🔬 연구 DB 원문·연결 보기</button>
      </div>
    </article>
  </div>`;
  window.scrollTo({top:0, behavior:'instant'});
}

function renderWorld(){
  const cul = Object.values(DATA.entities).filter(e=>e.entity_type==='culture').sort((a,b)=>a.id.localeCompare(b.id));
  const trn = Object.values(DATA.entities).filter(e=>e.entity_type==='translation').sort((a,b)=>a.id.localeCompare(b.id));
  const badge = (v) => {
    const cls = (v==='최상'||v==='상') ? 'ok' : (v==='하'||v==='최하') ? 'warn' : '';
    return `<span class="tag ${cls}">${esc(v)}</span>`;
  };
  const matrixRows = LANG_PROFILES.map(lp=>`<tr style="cursor:pointer;" onclick="openLanguageDetail('${esc(lp.id)}')">
    <td><b>${esc(lp.name)}</b><br><span style="font-size:11.5px;color:var(--muted);">${esc(lp.family)}</span></td>
    <td>${badge(lp.ratings.phonetic)}</td>
    <td>${badge(lp.ratings.register)}</td>
    <td>${badge(lp.ratings.suspense)}</td>
    <td>${badge(lp.ratings.polysemy)}</td>
    <td>${badge(lp.ratings.compression)}</td>
    <td>${badge(lp.ratings.translatability)}</td>
  </tr>`).join('');

  readerShell.innerHTML = `<div class="container">
    <div class="kicker">05 · 세계 웃음 여행 &amp; 언어별 능력치</div>
    <h1 style="font-family:'Noto Serif KR',serif;">12개 언어의 유머 능력치와 구조적 한계치</h1>
    <p style="color:var(--muted);margin-bottom:20px;">언어는 단순한 번역 도구가 아니라 웃음의 무기이자 감옥입니다. 각 언어의 문법·음운·어역 구조가 만들어내는 <b>강점(능력치)</b>과 국경을 넘을 때 증발하는 <b>구조적 한계(병목)</b>를 비교합니다. (행 또는 카드를 누르면 심층 해부로 이동합니다.)</p>

    <div class="box-panel" style="overflow-x:auto;">
      <div class="kicker">언어 유형론 기반 6대 유머 능력치 비교표 (정성 구조 평가)</div>
      <table style="min-width:680px;">
        <thead><tr>
          <th>언어 / 유형</th>
          <th>성조·음운 말장난</th>
          <th>존칭·어역 낙차</th>
          <th>서술어 지연 서스펜스</th>
          <th>다의어·품사 전환</th>
          <th>문자·시각 압축</th>
          <th>직역 시 보존율</th>
        </tr></thead>
        <tbody>${matrixRows}</tbody>
      </table>
      <div style="font-size:12px;color:var(--muted);margin-top:8px;">※ 등급(최상·상·중·하·최하)은 각 언어의 문법·음운·어역 구조(LNG-0001~0012, TRN-0001~0006, SRC-0038)에 근거한 정성 비교이며 임의 실험 점수가 아닙니다.</div>
    </div>

    <h3 style="margin-top:28px;">12개 언어 심층 프로파일 (능력치 &amp; 한계치)</h3>
    <div class="home-grid">${LANG_PROFILES.map(lp=>`<div class="editorial-card" onclick="openLanguageDetail('${esc(lp.id)}')">
      <div class="kicker">${esc(lp.id)} · ${esc(lp.family)}</div>
      <h3>${esc(lp.name)}</h3>
      <p style="margin-bottom:8px;"><b>강점:</b> ${esc(lp.strengths[0])}</p>
      <p><b>한계:</b> ${esc(lp.limits[0])}</p>
    </div>`).join('')}</div>

    <h3 style="margin-top:28px;">5단계 번역 손실 실험 (${trn.length}건)</h3>
    <div class="home-grid">${trn.map(t=>{
      const clean = stripFrontmatter(t.markdown).replace(/^#.*\n+/,'').replace(/[#*`]/g,'').replace(/\n+/g,' ').trim();
      return `<div class="editorial-card" onclick="jumpToDbEntity('${esc(t.id)}')">
        <div class="kicker">${esc(t.id)}</div><h3>${esc(t.title)}</h3>
        <p>${esc(clean.slice(0,140))}...</p>
      </div>`;
    }).join('')}</div>

    <h3 style="margin-top:28px;">6대 문화권 (${cul.length})</h3>
    <div class="home-grid">${cul.map(c=>`<div class="editorial-card" onclick="jumpToDbEntity('${esc(c.id)}')"><div class="kicker">${esc(c.id)}</div><h3>${esc(c.title)}</h3></div>`).join('')}</div>
  </div>`;
}

function openLanguageDetail(id){
  const lp = LANG_PROFILES.find(x=>x.id===id);
  if(!lp) return;
  const rRow = (lbl, val) => `<tr><td><b>${lbl}</b></td><td><span class="tag">${esc(val)}</span></td></tr>`;
  readerShell.innerHTML = `<div class="reader-main" style="padding-right:24px;">
    <article class="book-article">
      <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:18px;font-family:sans-serif;">
        <button class="pill-btn" onclick="renderWorld()">← 12개 언어 목록으로</button>
        <button class="pill-btn" onclick="jumpToDbEntity('${esc(lp.id)}')">🔬 19요소 언어 DB 원문 보기</button>
      </div>
      <div class="kicker">${esc(lp.id)} · ${esc(lp.family)}</div>
      <h1 class="ch-title">${esc(lp.name)}</h1>
      <div class="box-panel" style="font-family:sans-serif;">
        <div class="kicker">6대 구조적 유머 능력치</div>
        <table>
          ${rRow('성조·음운 말장난', lp.ratings.phonetic)}
          ${rRow('존칭·어역(Register) 낙차', lp.ratings.register)}
          ${rRow('서술어 지연 서스펜스', lp.ratings.suspense)}
          ${rRow('다의어·품사 전환', lp.ratings.polysemy)}
          ${rRow('문자·시각 압축력', lp.ratings.compression)}
          ${rRow('타 언어 직역 시 보존율', lp.ratings.translatability)}
        </table>
      </div>
      <div class="sec-block">
        <h3>1. 이 언어만의 독보적 유머 무기 (능력치)</h3>
        ${lp.strengths.map(s=>`<p>${esc(s)}</p>`).join('')}
      </div>
      <div class="sec-block">
        <h3>2. 구조적 한계치 및 번역 병목 (증발 지점)</h3>
        ${lp.limits.map(l=>`<p>${esc(l)}</p>`).join('')}
      </div>
      <div class="box-panel">
        <div class="kicker">대표 유머 구조 / 사료</div>
        <p style="margin:0;">${esc(lp.signature_bit)}</p>
      </div>
      <div style="margin-top:28px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font-family:sans-serif;">
        <button class="pill-btn" onclick="renderWorld()">← 12개 언어 목록으로</button>
        <button class="pill-btn" onclick="jumpToDbEntity('${esc(lp.id)}')">🔬 19요소 언어 DB 원문 보기</button>
      </div>
    </article>
  </div>`;
  window.scrollTo({top:0, behavior:'instant'});
}

function renderAnimals(){
  const spc = Object.values(DATA.entities).filter(e=>e.entity_type==='species').sort((a,b)=>a.id.localeCompare(b.id));
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">06 · 인간만 웃는가</div>
    <h1 style="font-family:'Noto Serif KR',serif;">생명의 유희: 쥐의 초음파에서 침팬지의 장난까지</h1>
    <p style="color:var(--muted);">놀이·놀이 발성·웃음·유머 증거를 엄격히 분리하며, 주관적 의인화를 배제한 10종 비교동물 아카이브입니다.</p>
    <div class="home-grid">${spc.map(s=>`<div class="editorial-card" onclick="jumpToDbEntity('${esc(s.id)}')">
      <div class="kicker">${esc(s.id)}</div><h3>${esc(s.title)}</h3>
      <p>${esc(stripFrontmatter(s.markdown).slice(0,150).replace(/\n/g,' '))}...</p>
    </div>`).join('')}</div>
  </div>`;
}

function renderPatterns(){
  const pats = Object.values(DATA.entities).filter(e=>e.entity_type==='pattern').sort((a,b)=>a.id.localeCompare(b.id));
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">07 · 웃음의 기술</div>
    <h1 style="font-family:'Noto Serif KR',serif;">7개의 직교 층위로 분해한 20가지 유머 패턴</h1>
    <div class="home-grid">${pats.map(p=>`<div class="editorial-card" onclick="jumpToDbEntity('${esc(p.id)}')">
      <div class="kicker">${esc(p.id)}</div><h3>${esc(p.title)}</h3>
      <div style="margin-top:8px;">${(DATA.orthogonal[p.id]||[]).slice(0,4).map(t=>`<span class="pill-btn" style="font-size:10px;padding:2px 6px;margin:2px;">${esc(t)}</span>`).join('')}</div>
    </div>`).join('')}</div>
  </div>`;
}

/* ==================== 08. INTERACTIVE EXPERIMENTS ==================== */
function renderExperiments(){
  const blocks = EXPERIMENTS.map((ex, idx) => `
    <div class="box-panel">
      <div class="kicker">참여형 실험 · ${esc(ex.id)}</div>
      <h3 style="font-family:'Noto Serif KR',serif;margin:4px 0 8px;">${esc(ex.title)}</h3>
      <p>${esc(ex.prompt)}</p>
      ${ex.options.map((opt, oIdx) => `<button class="opt-btn" onclick="showExpFeedback(${idx}, ${oIdx})">${esc(opt.label)}</button>`).join('')}
      <div id="exp-fb-${idx}" class="feedback-box hidden"></div>
      <div style="font-size:11.5px;color:var(--muted);margin-top:8px;">${esc(ex.note)}</div>
    </div>`).join('');
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">08 · 직접 실험하기</div>
    <h1 style="font-family:'Noto Serif KR',serif;">선택해 보고, 이론과 대조해 보기</h1>
    <p style="color:var(--muted);margin-bottom:24px;">답을 고르기 전까지는 이론적 해설이 숨겨져 있습니다.</p>
    ${blocks}
  </div>`;
}
function showExpFeedback(eIdx, oIdx){
  const el = document.getElementById('exp-fb-' + eIdx);
  el.textContent = EXPERIMENTS[eIdx].options[oIdx].feedback;
  el.classList.remove('hidden');
}

/* ==================== 09. MY LIBRARY (localStorage) ==================== */
function renderMyLibrary(){
  const readList = JSON.parse(localStorage.getItem('gel_read_chs') || '[]');
  const bms = JSON.parse(localStorage.getItem('gel_bookmarks') || '[]');
  const notes = JSON.parse(localStorage.getItem('gel_notes') || '[]');
  readerShell.innerHTML = `<div class="container">
    <div class="kicker">09 · 나의 서재</div>
    <h1 style="font-family:'Noto Serif KR',serif;">독서 기록 · 북마크 · 개인 연구 메모</h1>
    <p style="color:var(--muted);font-size:13px;">※ 개인 기록은 현재 브라우저(localStorage)에 저장되며, 다른 기기로 자동 동기화되지 않습니다.</p>
    <div class="home-grid">
      <div class="box-panel"><div class="kicker">완독한 챕터</div><h2>${readList.length} / 4장</h2><p>${readList.map(x=>`<button class="pill-btn" onclick="openChapterInReader('${esc(x)}')">${esc(x)}</button>`).join(' ') || '아직 없음'}</p></div>
      <div class="box-panel"><div class="kicker">북마크</div><h2>${bms.length}건</h2><p>${bms.map(x=>`<button class="pill-btn" onclick="openChapterInReader('${esc(x)}')">${esc(x)}</button>`).join(' ') || '아직 없음'}</p></div>
    </div>
    <div class="box-panel">
      <div class="kicker">오늘 새롭게 알게 된 사실 &amp; 나만의 가설 메모</div>
      <textarea id="lib-note" rows="3" style="width:100%;padding:8px;border:1px solid var(--border);border-radius:6px;margin:8px 0;background:var(--bg);color:var(--ink);" placeholder="독서 중 떠오른 질문, 반례, 가설을 적어두세요..."></textarea>
      <button class="cta-btn" style="padding:8px 16px;font-size:13px;" onclick="saveLibNote()">메모 저장</button>
      <button class="pill-btn" style="margin-left:8px;padding:8px 14px;" onclick="exportLibJson()">내 서재 JSON 내보내기</button>
    </div>
    <div class="box-panel">
      <div class="kicker">전체 연구소 데이터 일괄 다운로드 (JSON)</div>
      <p style="font-size:13.5px;color:var(--muted);margin:6px 0 12px;">337개 SSOT 엔티티(36개 분과 · 38인 인물 · 24개 언어 · 38편 논문 · 20대 개념 · 20대 패턴 · 30일 학습 패킷 · 10권 총서)와 12권 전집 49개 장 전체를 단일 JSON 파일로 내려받습니다.</p>
      <button class="cta-btn" style="padding:10px 18px;font-size:13.5px;" onclick="exportAllDataJson()">📥 전체 데이터 JSON 다운로드 (gelology_lab_all_data.json)</button>
    </div>
    ${notes.map(n=>`<div class="box-panel"><div class="kicker">${esc(n.ts)}</div><p>${esc(n.text)}</p></div>`).join('')}
  </div>`;
}
function saveLibNote(){
  const txt = document.getElementById('lib-note').value.trim();
  if(!txt) return;
  const notes = JSON.parse(localStorage.getItem('gel_notes') || '[]');
  notes.unshift({ts: new Date().toISOString().slice(0,16).replace('T',' '), text: txt});
  localStorage.setItem('gel_notes', JSON.stringify(notes));
  renderMyLibrary();
}
function exportLibJson(){
  const out = {
    read: JSON.parse(localStorage.getItem('gel_read_chs')||'[]'),
    bookmarks: JSON.parse(localStorage.getItem('gel_bookmarks')||'[]'),
    notes: JSON.parse(localStorage.getItem('gel_notes')||'[]'),
    ideas: JSON.parse(localStorage.getItem('gelology_ideas')||'[]'),
  };
  const blob = new Blob([JSON.stringify(out, null, 2)], {type:'application/json'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'gelology_my_library.json'; a.click(); URL.revokeObjectURL(a.href);
}
function exportAllDataJson(){
  const fullBundle = {
    exported_at: new Date().toISOString(),
    stats: DATA.stats,
    fields: DATA.fields,
    entities: DATA.entities,
    orthogonal: DATA.orthogonal,
    books_10vol: DATA.books,
    control_docs: DATA.control_docs,
    v5_volumes: VOLUMES,
    v5_chapters: CHAPTERS,
    v5_quick_summaries: QUICK,
    v5_curiosity: CURIOSITY,
    v5_anatomy: ANATOMY,
    v5_experiments: EXPERIMENTS,
    v5_languages: LANG_PROFILES,
  };
  const blob = new Blob([JSON.stringify(fullBundle, null, 2)], {type:'application/json'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'gelology_lab_all_data.json';
  a.click();
  URL.revokeObjectURL(a.href);
}

/* ==================== 10. MANAGER MODE (ORIGINAL DB EXPLORER) ==================== */
function stripFrontmatter(md){
  if(md.startsWith('---')){ const p = md.split('---'); if(p.length>=3) return p.slice(2).join('---').trim(); }
  return md;
}
function linkifyIds(htmlStr){
  return htmlStr.replace(/\b(G\d{2}|(?:SRC|CON|CLM|EVD|CEX|PAT|SPC|ANI|LNG|CUL|TRN|HIS|FIG|CAS|HY|EXP|RQ)-\d{4}|EDU-DAY\d{2})\b/g, (m)=> DATA.entities[m] ? `<span class="link-id" onclick="openDbEntity('${m}')">${m}</span>` : m);
}
function inlineMd(s){ return esc(s).replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/\*([^*]+)\*/g,'<i>$1</i>'); }
function mdToHtml(rawMd){
  let md = stripFrontmatter(rawMd);
  const detailsBlocks = [];
  md = md.replace(/<details>[\s\S]*?<\/details>/g, (m)=>{ detailsBlocks.push(m); return `@@DETAILS_${detailsBlocks.length-1}@@`; });
  const lines = md.split('\n'); let out = [], inTable=false, inList=false;
  for(let i=0;i<lines.length;i++){
    let l = lines[i];
    if(l.trim().startsWith('|') && l.trim().endsWith('|')){
      if(inList){ out.push('</ul>'); inList=false; }
      const cells = l.trim().slice(1,-1).split('|').map(c=>c.trim());
      if(cells.every(c=>/^[:\-\s]+$/.test(c))) continue;
      if(!inTable){ out.push('<table><thead><tr>'+cells.map(c=>`<th>${inlineMd(c)}</th>`).join('')+'</tr></thead><tbody>'); inTable=true; }
      else out.push('<tr>'+cells.map(c=>`<td>${inlineMd(c)}</td>`).join('')+'</tr>');
      continue;
    } else if(inTable){ out.push('</tbody></table>'); inTable=false; }
    if(/^[-*]\s+/.test(l.trim())){ if(!inList){ out.push('<ul>'); inList=true; } out.push('<li>'+inlineMd(l.trim().replace(/^[-*]\s+/,''))+'</li>'); continue; }
    else if(inList){ out.push('</ul>'); inList=false; }
    if(/^###\s+/.test(l)) out.push('<h3>'+inlineMd(l.replace(/^###\s+/,''))+'</h3>');
    else if(/^##\s+/.test(l)) out.push('<h2>'+inlineMd(l.replace(/^##\s+/,''))+'</h2>');
    else if(/^#\s+/.test(l)) out.push('<h1>'+inlineMd(l.replace(/^#\s+/,''))+'</h1>');
    else if(/^>\s+/.test(l)) out.push('<blockquote>'+inlineMd(l.replace(/^>\s+/,''))+'</blockquote>');
    else if(/^---+$/.test(l.trim())) out.push('<hr>');
    else if(l.trim()==='') out.push('');
    else out.push('<p>'+inlineMd(l)+'</p>');
  }
  if(inTable) out.push('</tbody></table>'); if(inList) out.push('</ul>');
  let res = out.join('\n'); detailsBlocks.forEach((b,idx)=>{ res=res.replace(`@@DETAILS_${idx}@@`, b); });
  return linkifyIds(res);
}

function showDbView(view, btn){
  if(btn){ document.querySelectorAll('#db-nav button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
  if(view==='home'){ lastDbFn=loadDbHome; loadDbHome(); }
  else if(view==='fields'){ lastDbFn=loadDbFields; loadDbFields(); }
  else if(view==='study'){ lastDbFn=loadDbStudy; loadDbStudy(); }
  else if(view==='papers'){ lastDbFn=()=>loadDbPapers(''); loadDbPapers(''); }
  else if(view==='concepts'){ lastDbFn=()=>loadDbList('concept','⑤ 20대 근본 개념 사전'); loadDbList('concept','⑤ 20대 근본 개념 사전'); }
  else if(view==='patterns'){ lastDbFn=()=>loadDbPatterns(''); loadDbPatterns(''); }
  else if(view==='animals'){ lastDbFn=()=>loadDbMulti(['species','animal_behavior'],'⑦ 비교동물 아카이브'); loadDbMulti(['species','animal_behavior'],'⑦ 비교동물 아카이브'); }
  else if(view==='history'){ lastDbFn=()=>loadDbList('history','⑧ 세계 역사·고고 사료관'); loadDbList('history','⑧ 세계 역사·고고 사료관'); }
  else if(view==='languages'){ lastDbFn=()=>loadDbMulti(['language','culture','translation'],'⑨ 다국어·번역실'); loadDbMulti(['language','culture','translation'],'⑨ 다국어·번역실'); }
  else if(view==='figures'){ lastDbFn=()=>loadDbMulti(['figure','case'],'⑩ 인물·사례 부검'); loadDbMulti(['figure','case'],'⑩ 인물·사례 부검'); }
  else if(view==='hypotheses'){ lastDbFn=()=>loadDbMulti(['hypothesis','experiment','claim','evidence','counterexample'],'⑪ 가설·실험·증거·반례'); loadDbMulti(['hypothesis','experiment','claim','evidence','counterexample'],'⑪ 가설·실험·증거·반례'); }
  else if(view==='books'){ lastDbFn=loadDbBooks; loadDbBooks(); }
  else if(view==='ideas'){ lastDbFn=loadDbIdeas; loadDbIdeas(); }
  else if(view==='docs'){ lastDbFn=loadDbDocs; loadDbDocs(); }
}

function loadDbHome(){
  const s = DATA.stats;
  let cards = `<div class="db-card"><div class="num">${s.total_entities}</div><div>전체 엔티티</div></div>
    <div class="db-card"><div class="num">${s.total_links}</div><div>다대다 링크</div></div>
    <div class="db-card"><div class="num">${s.total_orthogonal}</div><div>7직교 태그</div></div>
    <div class="db-card"><div class="num">${s.integrity_issues}</div><div>무결성 오류</div></div>`;
  for(const [k,v] of Object.entries(s.by_type)) cards += `<div class="db-card"><div class="num">${v}</div><div>${esc(k)}</div></div>`;
  dbContent.innerHTML = `<h2>① 연구소 관리자 대시보드 (실시간 SSOT)</h2><div class="db-grid">${cards}</div>`;
}
function loadDbFields(){
  dbContent.innerHTML = `<h2>② 7계열·36분과</h2><table><thead><tr><th>코드</th><th>계열</th><th>분과명</th></tr></thead><tbody>` +
    DATA.fields.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.code)}')">${esc(r.code)}</span></td><td>${esc(r.division)}</td><td>${esc(r.name_ko)}</td></tr>`).join('') + `</tbody></table>`;
}
function loadDbStudy(){
  const pkts = Object.values(DATA.entities).filter(e=>e.entity_type==='daily_packet').sort((a,b)=>a.id.localeCompare(b.id));
  dbContent.innerHTML = `<h2>③ 30일 학습 패킷</h2><table><thead><tr><th>ID</th><th>제목</th><th>상태</th></tr></thead><tbody>` +
    pkts.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td><td><span class="tag ok">${esc(r.status)}</span></td></tr>`).join('') + `</tbody></table>`;
}
function loadDbPapers(scope){
  let rows = Object.values(DATA.entities).filter(e=>e.entity_type==='paper').sort((a,b)=>a.id.localeCompare(b.id));
  if(scope) rows = rows.filter(r=>r.verification_scope===scope);
  dbContent.innerHTML = `<h2>④ 문헌 도서관 (${rows.length})</h2><table><thead><tr><th>ID</th><th>제목</th><th>검증 범위</th></tr></thead><tbody>` +
    rows.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td><td><span class="tag">${esc(r.verification_scope)}</span></td></tr>`).join('') + `</tbody></table>`;
}
function loadDbList(t,h){
  const rows = Object.values(DATA.entities).filter(e=>e.entity_type===t).sort((a,b)=>a.id.localeCompare(b.id));
  dbContent.innerHTML = `<h2>${esc(h)}</h2><table><tbody>` + rows.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td></tr>`).join('') + `</tbody></table>`;
}
function loadDbMulti(ts,h){
  const rows = Object.values(DATA.entities).filter(e=>ts.includes(e.entity_type)).sort((a,b)=>a.id.localeCompare(b.id));
  dbContent.innerHTML = `<h2>${esc(h)}</h2><table><tbody>` + rows.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td></tr>`).join('') + `</tbody></table>`;
}
function loadDbPatterns(){
  const rows = Object.values(DATA.entities).filter(e=>e.entity_type==='pattern').sort((a,b)=>a.id.localeCompare(b.id));
  dbContent.innerHTML = `<h2>⑥ 7직교 패턴</h2><table><tbody>` + rows.map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td><td>${(DATA.orthogonal[r.id]||[]).map(t=>`<span class="tag">${esc(t)}</span>`).join('')}</td></tr>`).join('') + `</tbody></table>`;
}
function loadDbBooks(){
  dbContent.innerHTML = `<h2>⑫ 10권 연구총서</h2>` + DATA.books.map(b=>`<div class="db-card" style="cursor:default;margin-bottom:14px;"><div class="md-render">${mdToHtml(b.content)}</div></div>`).join('');
}
function loadDbDocs(){
  dbContent.innerHTML = `<h2>⑬ 전체 제어 문서</h2>` + DATA.control_docs.map(d=>`<div class="db-card" style="cursor:default;margin-bottom:14px;"><h3>${esc(d.name)}</h3><div class="md-render">${mdToHtml(d.content)}</div></div>`).join('');
}
function loadDbIdeas(){
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  dbContent.innerHTML = `<h2>⑭ 아이디어함</h2><div class="db-card" style="cursor:default;"><textarea id="idea-raw" rows="3" style="width:100%;" placeholder="원문 입력"></textarea><input id="idea-q" style="width:100%;margin:6px 0;" placeholder="핵심 연구 질문" /><button onclick="submitDbIdea()">등록</button></div>` +
    local.map(i=>`<div class="db-card" style="cursor:default;margin-top:8px;"><b>${esc(i.id)}</b><p>${esc(i.raw_text)}</p></div>`).join('');
}
function submitDbIdea(){
  const raw_text = document.getElementById('idea-raw').value.trim(); if(!raw_text) return;
  const core_question = document.getElementById('idea-q').value.trim();
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  local.unshift({id:'IDA-LOCAL-'+String(local.length+1).padStart(4,'0'), ts:new Date().toISOString().slice(0,16), raw_text, core_question});
  localStorage.setItem('gelology_ideas', JSON.stringify(local)); loadDbIdeas();
}
function openDbEntity(id){
  const e = DATA.entities[id]; if(!e){ dbContent.innerHTML=`<p>Not found: ${esc(id)}</p>`; return; }
  const outL = (e.outgoing||[]).map(l=>`<span class="tag">${esc(l.relation_type)} → <span class="link-id" onclick="openDbEntity('${esc(l.target_id)}')">${esc(l.target_id)}</span></span>`).join(' ');
  const inL = (e.incoming||[]).map(l=>`<span class="tag"><span class="link-id" onclick="openDbEntity('${esc(l.source_id)}')">${esc(l.source_id)}</span> → ${esc(l.relation_type)}</span>`).join(' ');
  dbContent.innerHTML = `<button onclick="lastDbFn()" style="margin-bottom:10px;">← 목록으로</button><div class="db-card" style="cursor:default;"><h2>${esc(e.id)} — ${esc(e.title)}</h2><p>나가는 링크: ${outL||'없음'}</p><p>들어오는 링크: ${inL||'없음'}</p><hr><div class="md-render">${mdToHtml(e.markdown)}</div></div>`;
  window.scrollTo(0,0);
}
function runDbSearch(){
  const q = document.getElementById('searchBox').value.trim().toLowerCase(); if(!q) return;
  const hits = Object.values(DATA.entities).filter(e=>e.id.toLowerCase().includes(q)||(e.title||'').toLowerCase().includes(q)||e.markdown.toLowerCase().includes(q));
  dbContent.innerHTML = `<h2>검색 결과 (${hits.length})</h2><table><tbody>` + hits.slice(0,60).map(r=>`<tr><td><span class="link-id" onclick="openDbEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td></tr>`).join('') + `</tbody></table>`;
}

// Default Landing: V5.0 Editorial Home
openReaderTab('home');
</script>
</body>
</html>
"""


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    total_entities = conn.execute("SELECT COUNT(*) FROM entities").fetchone()[0]
    total_links = conn.execute("SELECT COUNT(*) FROM entity_links").fetchone()[0]
    total_ortho = conn.execute("SELECT COUNT(*) FROM orthogonal_layers").fetchone()[0]
    integrity_issues = conn.execute("SELECT COUNT(*) FROM integrity_issues").fetchone()[0]
    by_type = dict(
        conn.execute(
            "SELECT entity_type, COUNT(*) FROM entities GROUP BY entity_type ORDER BY COUNT(*) DESC"
        ).fetchall()
    )
    paper_scopes = dict(
        conn.execute(
            "SELECT COALESCE(verification_scope, 'unspecified'), COUNT(*) FROM entities WHERE entity_type='paper' GROUP BY verification_scope"
        ).fetchall()
    )
    fields = [dict(r) for r in conn.execute("SELECT * FROM fields ORDER BY division, code").fetchall()]

    entities = {}
    for r in conn.execute("SELECT * FROM entities ORDER BY id").fetchall():
        eid = r["id"]
        outgoing = [
            dict(x)
            for x in conn.execute(
                "SELECT target_id, relation_type FROM entity_links WHERE source_id=?", (eid,)
            ).fetchall()
        ]
        incoming = [
            dict(x)
            for x in conn.execute(
                "SELECT source_id, relation_type FROM entity_links WHERE target_id=?", (eid,)
            ).fetchall()
        ]
        md_path = ROOT_DIR / r["file_path"]
        md_text = md_path.read_text(encoding="utf-8") if md_path.exists() else ""
        entities[eid] = {
            "id": eid,
            "entity_type": r["entity_type"],
            "title": r["title"],
            "status": r["status"],
            "verification_scope": r["verification_scope"],
            "file_path": r["file_path"],
            "updated_at": r["updated_at"],
            "outgoing": outgoing,
            "incoming": incoming,
            "markdown": md_text,
        }

    orthogonal = {}
    for r in conn.execute("SELECT entity_id, layer_key, layer_value FROM orthogonal_layers").fetchall():
        orthogonal.setdefault(r["entity_id"], []).append(f"{r['layer_key']}:{r['layer_value']}")

    conn.close()

    books = [
        {"name": p.name, "content": p.read_text(encoding="utf-8")}
        for p in sorted((ROOT_DIR / "books_10vol").glob("VOL_*.md"))
    ]

    control_names = [
        "RESEARCH_CONSTITUTION.md", "MASTER_ROADMAP.md", "RESEARCH_FIELDS.md",
        "DATA_SCHEMA.md", "SOURCE_POLICY.md", "RESEARCH_METHODS.md",
        "HYPOTHESIS_REGISTRY.md", "SEARCH_LOG.md", "IDEA_INBOX.md",
        "CURRENT_STATE.md", "NEXT_ACTIONS.md", "DECISION_LOG.md",
        "CHANGELOG.md", "LEARNING_PROGRESS.md",
    ]
    control_docs = [
        {"name": name, "content": (ROOT_DIR / name).read_text(encoding="utf-8")}
        for name in control_names
        if (ROOT_DIR / name).exists()
    ]

    bundle = {
        "stats": {
            "total_entities": total_entities, "total_links": total_links,
            "total_orthogonal": total_ortho, "integrity_issues": integrity_issues,
            "by_type": by_type, "paper_scopes": paper_scopes,
        },
        "fields": fields, "entities": entities, "orthogonal": orthogonal,
        "books": books, "control_docs": control_docs,
    }

    def safe_json(obj):
        return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

    html_out = (
        HTML_TEMPLATE.replace("__GELOLOGY_DATA_JSON__", safe_json(bundle))
        .replace("__V5_VOLUMES_JSON__", safe_json(V5_12_VOLUMES))
        .replace("__V5_CHAPTERS_JSON__", safe_json(V5_ALL_CHAPTERS))
        .replace("__V5_QUICK_JSON__", safe_json(V5_QUICK_SUMMARIES))
        .replace("__V5_CURIOSITY_JSON__", safe_json(V5_CURIOSITY))
        .replace("__V5_ANATOMY_JSON__", safe_json(V5_ANATOMY_CASES))
        .replace("__V5_EXPERIMENTS_JSON__", safe_json(V5_EXPERIMENTS))
        .replace("__V5_LANG_PROFILES_JSON__", safe_json(V5_LANGUAGE_PROFILES))
    )
    OUT_DASH.write_text(html_out, encoding="utf-8")
    OUT_ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    OUT_ARTIFACT.write_text(html_out, encoding="utf-8")

    full_json_bundle = {
        "stats": bundle["stats"],
        "fields": bundle["fields"],
        "entities": bundle["entities"],
        "orthogonal": bundle["orthogonal"],
        "books_10vol": bundle["books"],
        "control_docs": bundle["control_docs"],
        "v5_volumes": V5_12_VOLUMES,
        "v5_chapters": V5_ALL_CHAPTERS,
        "v5_quick_summaries": V5_QUICK_SUMMARIES,
        "v5_curiosity": V5_CURIOSITY,
        "v5_anatomy": V5_ANATOMY_CASES,
        "v5_experiments": V5_EXPERIMENTS,
        "v5_languages": V5_LANGUAGE_PROFILES,
    }
    json_text = json.dumps(full_json_bundle, ensure_ascii=False, indent=2)
    out_docs_json = ROOT_DIR / "docs" / "gelology_all_data.json"
    out_docs_json.parent.mkdir(parents=True, exist_ok=True)
    out_docs_json.write_text(json_text, encoding="utf-8")
    out_art_json = OUT_ARTIFACT.parent / "gelology_lab_all_data.json"
    out_art_json.write_text(json_text, encoding="utf-8")

    print(f"Built V5.0 dual-mode site: {OUT_DASH} ({len(html_out):,} bytes)")
    print(f"Built V5.0 artifact      : {OUT_ARTIFACT} ({len(html_out):,} bytes)")
    print(f"Exported all-data JSON   : {out_docs_json} ({len(json_text):,} bytes)")


if __name__ == "__main__":
    main()
