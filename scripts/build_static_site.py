#!/usr/bin/env python3
"""
GELOLOGY_LAB V1.0 — Dual-Mode Static Site Generator
1) Book Reader Mode (Default Landing): Paper-book serif UI (#FAF7F2 / #1C1B18),
   5-stage narrative chapters, Tufte-style sidenotes, TOC drawer, reading progress bar.
2) Archive Mode: Full 302-entity SSOT DB explorer, filters, 10-vol outlines, 30-day packets, Idea Inbox.
"""

import json
import sqlite3
from pathlib import Path

from book_content import BOOK_CHAPTERS, BOOK_TOC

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
<title>GELOLOGY_LAB — 웃음학 에세이 &amp; 연구 아카이브</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Noto+Serif+KR:wght@400;600;700&display=swap" rel="stylesheet" />
<style>
  :root {
    --paper-bg: #FAF7F2; --paper-surface: #FFFFFF; --paper-ink: #23211E; --paper-muted: #6E675F;
    --paper-border: #E5DFD3; --paper-accent: #8B3A2B; --paper-accent-soft: #F5EBE6;
    --db-bg: #f6f4ef; --db-surface: #ffffff; --db-ink: #1e242b; --db-muted: #5b6572;
    --db-border: #ddd8ce; --db-accent: #1d4e89; --db-accent-soft: #eaf1f8;
    --warn: #b45309; --ok: #15803d;
  }
  body.dark-paper {
    --paper-bg: #1C1B18; --paper-surface: #252420; --paper-ink: #E8E3D9; --paper-muted: #A69F93;
    --paper-border: #36342E; --paper-accent: #D98A76; --paper-accent-soft: #2E2421;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans KR", sans-serif; background: var(--paper-bg); color: var(--paper-ink); transition: background .2s, color .2s; }

  /* Top Progress Bar */
  #progress-wrap { position: fixed; top: 0; left: 0; width: 100%; height: 3px; background: transparent; z-index: 1000; }
  #progress-bar { height: 100%; width: 0%; background: var(--paper-accent); transition: width .1s; }

  /* Global Header */
  header.site-header {
    position: sticky; top: 0; z-index: 900; background: var(--paper-surface); border-bottom: 1px solid var(--paper-border);
    padding: 10px 20px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  }
  .header-left { display: flex; align-items: center; gap: 10px; }
  .header-title { font-family: "Noto Serif KR", "Gowun Batang", serif; font-weight: 700; font-size: 16px; color: var(--paper-ink); }
  .icon-btn { background: transparent; border: 1px solid var(--paper-border); color: var(--paper-ink); padding: 6px 10px; border-radius: 6px; cursor: pointer; font-size: 13px; }
  .icon-btn:hover { border-color: var(--paper-accent); }
  .mode-switch { display: inline-flex; background: var(--paper-bg); border: 1px solid var(--paper-border); border-radius: 8px; padding: 3px; gap: 3px; }
  .mode-switch button { border: none; background: transparent; color: var(--paper-muted); padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 600; }
  .mode-switch button.active { background: var(--paper-accent); color: #fff; }
  .header-right { display: flex; align-items: center; gap: 8px; }

  /* Book Reader Layout */
  #book-shell { display: flex; min-height: calc(100vh - 56px); }
  #toc-drawer {
    width: 300px; flex-shrink: 0; background: var(--paper-surface); border-right: 1px solid var(--paper-border);
    padding: 20px 16px; position: sticky; top: 53px; height: calc(100vh - 53px); overflow-y: auto; transition: margin-left .2s;
  }
  #toc-drawer.collapsed { margin-left: -300px; }
  .toc-part { font-size: 11px; font-weight: 700; color: var(--paper-accent); text-transform: uppercase; letter-spacing: .5px; margin: 16px 0 6px; }
  .toc-item {
    display: block; width: 100%; text-align: left; background: transparent; border: none; padding: 8px 10px;
    border-radius: 6px; cursor: pointer; color: var(--paper-ink); font-size: 13px; line-height: 1.45; margin-bottom: 2px;
  }
  .toc-item:hover { background: var(--paper-accent-soft); }
  .toc-item.active { background: var(--paper-accent-soft); color: var(--paper-accent); font-weight: 700; }
  .toc-meta { display: block; font-size: 11px; color: var(--paper-muted); margin-top: 2px; }

  #book-main { flex: 1; padding: 40px 24px 90px; display: flex; justify-content: center; overflow-x: hidden; }
  article.book-article {
    width: 100%; max-width: 680px; font-family: "Noto Serif KR", "Gowun Batang", Georgia, serif;
    font-size: 17.5px; line-height: 1.9; color: var(--paper-ink); position: relative;
  }
  .ch-kicker { font-family: sans-serif; font-size: 12px; font-weight: 700; color: var(--paper-accent); letter-spacing: 1px; margin-bottom: 8px; }
  .ch-title { font-size: 30px; line-height: 1.35; margin: 0 0 10px; font-weight: 700; }
  .ch-sub { font-size: 16px; color: var(--paper-muted); margin: 0 0 16px; font-weight: 400; }
  .ch-info { font-family: sans-serif; font-size: 12px; color: var(--paper-muted); padding-bottom: 20px; border-bottom: 1px solid var(--paper-border); margin-bottom: 28px; display: flex; gap: 12px; align-items: center; }
  .stage-pill { display: inline-block; font-family: sans-serif; font-size: 11px; font-weight: 700; color: var(--paper-accent); background: var(--paper-accent-soft); padding: 2px 8px; border-radius: 4px; margin-bottom: 6px; }
  .sec-title { font-size: 20px; margin: 4px 0 14px; line-height: 1.45; font-weight: 700; }
  .sec-block { margin-bottom: 34px; position: relative; }
  .sec-block p { margin: 0 0 18px; text-align: justify; word-break: keep-all; }

  /* Tufte Sidenotes */
  sup.sn-ref {
    font-family: sans-serif; font-size: 11px; font-weight: 700; color: var(--paper-accent);
    cursor: pointer; padding: 0 3px; background: var(--paper-accent-soft); border-radius: 3px; margin-left: 2px;
  }
  .sidenote-box {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans KR", sans-serif;
    font-size: 12.5px; line-height: 1.55; color: var(--paper-muted);
    background: var(--paper-surface); border: 1px solid var(--paper-border); border-left: 3px solid var(--paper-accent);
    border-radius: 6px; padding: 10px 12px; margin: 10px 0 16px;
  }
  .sn-head { font-weight: 700; color: var(--paper-ink); margin-bottom: 4px; display: flex; justify-content: space-between; gap: 6px; align-items: center; flex-wrap: wrap; }
  .sn-db-btn { font-size: 11px; color: var(--paper-accent); background: var(--paper-accent-soft); border: none; padding: 2px 7px; border-radius: 4px; cursor: pointer; font-weight: 600; }
  .sn-db-btn:hover { text-decoration: underline; }

  @media (min-width: 1160px) {
    #book-main { padding-right: 320px; }
    .sidenotes-margin { position: absolute; right: -310px; top: 32px; width: 270px; }
    .sidenote-box { margin: 0 0 12px; box-shadow: 0 1px 4px rgba(0,0,0,0.04); }
  }
  @media (max-width: 1159px) {
    .sidenote-box { display: none; }
    .sidenote-box.open { display: block; }
  }
  @media (max-width: 820px) {
    #toc-drawer { position: fixed; left: 0; top: 53px; z-index: 850; box-shadow: 4px 0 18px rgba(0,0,0,0.12); }
    .ch-title { font-size: 24px; }
    article.book-article { font-size: 16.5px; }
  }

  .ch-nav-footer {
    margin-top: 48px; padding-top: 24px; border-top: 1px solid var(--paper-border);
    display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; font-family: sans-serif;
  }
  .next-btn {
    background: var(--paper-accent); color: #fff; border: none; padding: 12px 20px;
    border-radius: 8px; cursor: pointer; font-size: 14px; font-weight: 700;
  }
  .prev-btn {
    background: var(--paper-surface); color: var(--paper-ink); border: 1px solid var(--paper-border);
    padding: 12px 18px; border-radius: 8px; cursor: pointer; font-size: 14px;
  }

  /* Archive Mode Layout (Original Research Lab UI) */
  #archive-shell { display: none; min-height: calc(100vh - 56px); background: var(--db-bg); color: var(--db-ink); }
  #archive-shell.active { display: flex; }
  #book-shell.hidden { display: none; }
  nav.db-nav { width: 260px; background: #182028; color: #e5e9f0; padding: 18px 14px; flex-shrink: 0; display: flex; flex-direction: column; gap: 4px; position: sticky; top: 53px; height: calc(100vh - 53px); overflow-y: auto; }
  nav.db-nav h2 { font-size: 14px; margin: 0 0 10px; color: #fff; }
  nav.db-nav button { text-align: left; background: transparent; border: none; color: #cbd5e1; padding: 8px 10px; border-radius: 6px; cursor: pointer; font-size: 13px; }
  nav.db-nav button:hover, nav.db-nav button.active { background: #2b3744; color: #fff; font-weight: 600; }
  main.db-main { flex: 1; padding: 24px 32px; max-width: 1280px; min-width: 0; }
  .topbar { display: flex; gap: 10px; margin-bottom: 20px; align-items: center; }
  .topbar input { flex: 1; padding: 10px 14px; border: 1px solid var(--db-border); border-radius: 8px; font-size: 14px; background: var(--db-surface); }
  .topbar button { padding: 10px 16px; background: var(--db-accent); color: #fff; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 12px; margin-bottom: 24px; }
  .card { background: var(--db-surface); border: 1px solid var(--db-border); border-radius: 10px; padding: 14px 16px; cursor: pointer; }
  .card:hover { border-color: var(--db-accent); }
  .card .num { font-size: 26px; font-weight: 700; color: var(--db-accent); }
  .card .lbl { font-size: 12px; color: var(--db-muted); margin-top: 4px; }
  table { width: 100%; border-collapse: collapse; background: var(--db-surface); border: 1px solid var(--db-border); border-radius: 8px; overflow: hidden; margin: 10px 0; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--db-border); font-size: 13px; vertical-align: top; }
  th { background: #efece4; font-weight: 600; }
  .tag { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; background: var(--db-accent-soft); color: var(--db-accent); margin: 2px 2px 2px 0; font-weight: 600; }
  .tag.ok { background: #dcfce7; color: var(--ok); }
  .tag.warn { background: #fef3c7; color: var(--warn); }
  .link-id { color: var(--db-accent); font-weight: 600; cursor: pointer; text-decoration: underline; }
  .detail-box { background: var(--db-surface); border: 1px solid var(--db-border); border-radius: 10px; padding: 22px 26px; margin-top: 12px; }
  .filters { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; align-items: center; }
  .filters select { padding: 7px 10px; border-radius: 6px; border: 1px solid var(--db-border); background: var(--db-surface); font-size: 13px; }
  .md-render { line-height: 1.68; font-size: 14.5px; }
  .md-render h1 { font-size: 22px; border-bottom: 2px solid var(--db-border); padding-bottom: 6px; }
  .md-render h2 { font-size: 17px; color: var(--db-accent); margin-top: 20px; border-bottom: 1px solid #eee; padding-bottom: 4px; }
  .md-render blockquote { border-left: 4px solid var(--db-accent); margin: 12px 0; padding: 8px 14px; background: var(--db-accent-soft); }
  .md-render code { background: #f3f1ea; padding: 2px 5px; border-radius: 4px; font-size: 12.5px; }
  .md-render details { background: #fffbeb; border: 1px solid #fcd34d; border-radius: 8px; padding: 10px 14px; margin-top: 16px; }
  .md-render summary { cursor: pointer; font-weight: 700; color: var(--warn); }
  .back-btn { padding: 6px 12px; background: #efece4; border: 1px solid var(--db-border); border-radius: 6px; cursor: pointer; font-size: 12px; margin-bottom: 10px; }
  @media (max-width: 820px) { #archive-shell.active { flex-direction: column; } nav.db-nav { width: 100%; height: auto; position: static; } }
</style>
</head>
<body>
<div id="progress-wrap"><div id="progress-bar"></div></div>

<header class="site-header">
  <div class="header-left">
    <button class="icon-btn" id="toc-toggle-btn" onclick="toggleToc()">☰ 목차</button>
    <span class="header-title">GELOLOGY LAB · 웃음학 에디션</span>
  </div>
  <div class="mode-switch">
    <button id="btn-mode-book" class="active" onclick="setMode('book')">📖 책으로 읽기</button>
    <button id="btn-mode-db" onclick="setMode('archive')">🔬 연구 DB로 보기</button>
  </div>
  <div class="header-right">
    <button class="icon-btn" id="theme-btn" onclick="togglePaperTheme()">🌙 야간 독서</button>
  </div>
</header>

<!-- BOOK READER MODE (DEFAULT LANDING) -->
<div id="book-shell">
  <aside id="toc-drawer"></aside>
  <main id="book-main">
    <article class="book-article" id="book-article">불러오는 중...</article>
  </main>
</div>

<!-- ARCHIVE MODE (RESEARCH DB) -->
<div id="archive-shell">
  <nav class="db-nav" id="db-nav">
    <h2>연구 DB 아카이브 (302)</h2>
    <button class="active" onclick="showView('home', this)">① 대시보드 홈 &amp; 통계</button>
    <button onclick="showView('fields', this)">② 7계열·36분과 학문 지도</button>
    <button onclick="showView('study', this)">③ 30일 학습 &amp; 구술시험장</button>
    <button onclick="showView('papers', this)">④ 논문·문헌 도서관 (38)</button>
    <button onclick="showView('concepts', this)">⑤ 20대 근본 개념 사전</button>
    <button onclick="showView('patterns', this)">⑥ 7직교 패턴 사전 (20)</button>
    <button onclick="showView('animals', this)">⑦ 비교동물 아카이브 (20)</button>
    <button onclick="showView('history', this)">⑧ 세계 역사·고고 사료관 (12)</button>
    <button onclick="showView('languages', this)">⑨ 다국어·5단계 번역실 (24)</button>
    <button onclick="showView('figures', this)">⑩ 글로벌 인물·사례 부검 (35)</button>
    <button onclick="showView('hypotheses', this)">⑪ 가설·실험·주장·증거·반례</button>
    <button onclick="showView('books', this)">⑫ 10권 연구총서 목차</button>
    <button onclick="showView('ideas', this)">⑭ 아이디어함 (로컬 저장/내보내기)</button>
    <button onclick="showView('docs', this)">⑬ 헌장·로드맵·전체 제어문서</button>
  </nav>
  <main class="db-main">
    <div class="topbar">
      <input id="searchBox" placeholder="통합 전문 검색 (제목, ID, DOI, 한국어/영어 키워드...)" onkeydown="if(event.key==='Enter') runSearch()" />
      <button onclick="runSearch()">검색</button>
    </div>
    <div id="content">불러오는 중...</div>
  </main>
</div>

<script>
const DATA = __GELOLOGY_DATA_JSON__;
const BOOK_TOC = __BOOK_TOC_JSON__;
const BOOK_CHAPTERS = __BOOK_CHAPTERS_JSON__;

let currentMode = 'book';
let currentChapterId = 'CH-00';
const contentEl = document.getElementById('content');
let lastViewFn = () => loadHome();

function esc(s){ return String(s??'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

function setMode(mode){
  currentMode = mode;
  document.getElementById('btn-mode-book').classList.toggle('active', mode==='book');
  document.getElementById('btn-mode-db').classList.toggle('active', mode==='archive');
  document.getElementById('book-shell').classList.toggle('hidden', mode!=='book');
  document.getElementById('archive-shell').classList.toggle('active', mode==='archive');
  document.getElementById('toc-toggle-btn').style.display = mode==='book' ? 'inline-block' : 'none';
  document.getElementById('theme-btn').style.display = mode==='book' ? 'inline-block' : 'none';
  document.getElementById('progress-wrap').style.display = mode==='book' ? 'block' : 'none';
  if(mode==='archive' && contentEl.innerHTML==='불러오는 중...') loadHome();
}

function toggleToc(){
  document.getElementById('toc-drawer').classList.toggle('collapsed');
}

function togglePaperTheme(){
  const isDark = document.body.classList.toggle('dark-paper');
  document.getElementById('theme-btn').textContent = isDark ? '☀️ 종이 독서' : '🌙 야간 독서';
}

window.addEventListener('scroll', ()=>{
  if(currentMode !== 'book') return;
  const h = document.documentElement.scrollHeight - window.innerHeight;
  const pct = h > 0 ? Math.min(100, Math.max(0, (window.scrollY / h) * 100)) : 0;
  document.getElementById('progress-bar').style.width = pct.toFixed(1) + '%';
});

function renderToc(){
  let html = '';
  BOOK_TOC.forEach(part => {
    html += `<div class="toc-part">${esc(part.part_title)}</div>`;
    part.chapters.forEach(ch => {
      const act = ch.id === currentChapterId ? 'active' : '';
      const badge = ch.status === 'published' ? esc(ch.read_time) : '집필 예정 · DB 바로가기';
      html += `<button class="toc-item ${act}" onclick="openChapter('${esc(ch.id)}')">
        <span><b>${esc(ch.num)}.</b> ${esc(ch.title)}</span>
        <span class="toc-meta">${badge}</span>
      </button>`;
    });
  });
  document.getElementById('toc-drawer').innerHTML = html;
}

function openChapter(chId){
  currentChapterId = chId;
  renderToc();
  const art = document.getElementById('book-article');
  const ch = BOOK_CHAPTERS[chId];
  if(!ch){
    // Outline chapter from Part II~V
    let found = null, partTitle = '';
    BOOK_TOC.forEach(p => p.chapters.forEach(c => { if(c.id===chId){ found=c; partTitle=p.part_title; } }));
    const entBtns = (found?.entities || []).map(eid =>
      `<button class="sn-db-btn" style="padding:6px 10px;font-size:12px;margin:4px;" onclick="jumpToDbEntity('${esc(eid)}')">${esc(eid)} 연구 DB 열기 →</button>`
    ).join('');
    art.innerHTML = `<div class="ch-kicker">${esc(partTitle)}</div>
      <h1 class="ch-title">${esc(found?.num || '')}. ${esc(found?.title || '')}</h1>
      <p class="ch-sub">이 장은 현재 제2~5부 집필 대기 중입니다. 아래 연결된 1차 연구 DB 엔티티에서 실제 논문, 사료, 패턴 데이터를 바로 열람하실 수 있습니다.</p>
      <div style="margin:24px 0;">${entBtns}</div>
      <div class="ch-nav-footer"><button class="prev-btn" onclick="openChapter('CH-03')">← 제1부 제3장으로 돌아가기</button></div>`;
    window.scrollTo(0,0);
    return;
  }

  let sectionsHtml = ch.sections.map((sec, sIdx) => {
    let snRefs = '';
    let snBoxes = '';
    if(sec.sidenotes && sec.sidenotes.length){
      snRefs = sec.sidenotes.map(sn =>
        `<sup class="sn-ref" onclick="toggleMobileSidenote('sn-${chId}-${sIdx}-${sn.num}')" title="${esc(sn.label)}">[${sn.num}]</sup>`
      ).join('');
      snBoxes = `<div class="sidenotes-margin">` + sec.sidenotes.map(sn => `
        <div class="sidenote-box" id="sn-${chId}-${sIdx}-${sn.num}">
          <div class="sn-head">
            <span>[${sn.num}] ${esc(sn.label)}</span>
            <button class="sn-db-btn" onclick="jumpToDbEntity('${esc(sn.id)}')">${esc(sn.id)} 원문 ↗</button>
          </div>
          <div>${esc(sn.text)}</div>
        </div>
      `).join('') + `</div>`;
    }

    const parasHtml = sec.paragraphs.map((p, pIdx) => {
      const refTag = (pIdx === sec.paragraphs.length - 1) ? snRefs : '';
      return `<p>${esc(p)}${refTag}</p>`;
    }).join('');

    return `<section class="sec-block">
      <span class="stage-pill">${esc(sec.stage)}</span>
      <h2 class="sec-title">${esc(sec.title)}</h2>
      ${parasHtml}
      ${snBoxes}
    </section>`;
  }).join('');

  const prevBtn = ch.prev_id ? `<button class="prev-btn" onclick="openChapter('${esc(ch.prev_id)}')">← 이전 챕터</button>` : `<span></span>`;
  const nextBtn = ch.next_id ? `<button class="next-btn" onclick="openChapter('${esc(ch.next_id)}')">다음 챕터 읽기 →</button>`
    : `<button class="next-btn" onclick="setMode('archive')">🔬 연구 DB 아카이브에서 전체 데이터 보기 →</button>`;

  art.innerHTML = `<div class="ch-kicker">${esc(ch.part)}</div>
    <h1 class="ch-title">${esc(ch.title)}</h1>
    <p class="ch-sub">${esc(ch.subtitle)}</p>
    <div class="ch-info"><span>📖 ${esc(ch.num)}</span><span>⏱ ${esc(ch.read_time)}</span><span>각주 번호 [1] 클릭/우측 여백에서 1차 DB 연결</span></div>
    ${sectionsHtml}
    <div class="ch-nav-footer">${prevBtn}${nextBtn}</div>`;
  window.scrollTo(0,0);
}

function toggleMobileSidenote(domId){
  const el = document.getElementById(domId);
  if(el) el.classList.toggle('open');
}

function jumpToDbEntity(id){
  setMode('archive');
  openEntity(id);
}

/* ==================== ARCHIVE MODE FUNCTIONS ==================== */
function stripFrontmatter(md){
  if(md.startsWith('---')){
    const parts = md.split('---');
    if(parts.length >= 3) return parts.slice(2).join('---').trim();
  }
  return md;
}

function linkifyIds(htmlStr){
  return htmlStr.replace(/\b(G\d{2}|(?:SRC|CON|CLM|EVD|CEX|PAT|SPC|ANI|LNG|CUL|TRN|HIS|FIG|CAS|HY|EXP|RQ)-\d{4}|EDU-DAY\d{2})\b/g, (m)=>{
    if(DATA.entities[m]) return `<span class="link-id" onclick="openEntity('${m}')">${m}</span>`;
    return m;
  });
}

function inlineMd(s){
  return esc(s)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>')
    .replace(/\*([^*]+)\*/g, '<i>$1</i>');
}

function mdToHtml(rawMd){
  let md = stripFrontmatter(rawMd);
  const detailsBlocks = [];
  md = md.replace(/<details>[\s\S]*?<\/details>/g, (m)=>{ detailsBlocks.push(m); return `@@DETAILS_${detailsBlocks.length-1}@@`; });
  const lines = md.split('\n');
  let out = [];
  let inTable = false, inList = false;
  for(let i=0; i<lines.length; i++){
    let line = lines[i];
    if(line.trim().startsWith('|') && line.trim().endsWith('|')){
      if(inList){ out.push('</ul>'); inList=false; }
      const cells = line.trim().slice(1,-1).split('|').map(c=>c.trim());
      if(cells.every(c=>/^[:\-\s]+$/.test(c))) continue;
      if(!inTable){ out.push('<table><thead><tr>'+cells.map(c=>`<th>${inlineMd(c)}</th>`).join('')+'</tr></thead><tbody>'); inTable=true; }
      else { out.push('<tr>'+cells.map(c=>`<td>${inlineMd(c)}</td>`).join('')+'</tr>'); }
      continue;
    } else if(inTable){ out.push('</tbody></table>'); inTable=false; }
    if(/^[-*]\s+/.test(line.trim())){
      if(!inList){ out.push('<ul>'); inList=true; }
      out.push('<li>'+inlineMd(line.trim().replace(/^[-*]\s+/,''))+'</li>');
      continue;
    } else if(inList){ out.push('</ul>'); inList=false; }
    if(/^###\s+/.test(line)) out.push('<h3>'+inlineMd(line.replace(/^###\s+/,''))+'</h3>');
    else if(/^##\s+/.test(line)) out.push('<h2>'+inlineMd(line.replace(/^##\s+/,''))+'</h2>');
    else if(/^#\s+/.test(line)) out.push('<h1>'+inlineMd(line.replace(/^#\s+/,''))+'</h1>');
    else if(/^>\s+/.test(line)) out.push('<blockquote>'+inlineMd(line.replace(/^>\s+/,''))+'</blockquote>');
    else if(/^---+$/.test(line.trim())) out.push('<hr>');
    else if(line.trim()==='') out.push('');
    else out.push('<p>'+inlineMd(line)+'</p>');
  }
  if(inTable) out.push('</tbody></table>');
  if(inList) out.push('</ul>');
  let res = out.join('\n');
  detailsBlocks.forEach((b, idx)=>{ res = res.replace(`@@DETAILS_${idx}@@`, b); });
  return linkifyIds(res);
}

function showView(view, btn){
  if(btn){ document.querySelectorAll('#db-nav button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
  if(view==='home') { lastViewFn=loadHome; loadHome(); }
  else if(view==='fields') { lastViewFn=loadFields; loadFields(); }
  else if(view==='study') { lastViewFn=loadStudy; loadStudy(); }
  else if(view==='papers') { lastViewFn=()=>loadPapers(''); loadPapers(''); }
  else if(view==='concepts') { lastViewFn=()=>loadList('concept','⑤ 20대 근본 개념 사전'); loadList('concept','⑤ 20대 근본 개념 사전'); }
  else if(view==='patterns') { lastViewFn=()=>loadPatterns(''); loadPatterns(''); }
  else if(view==='animals') { lastViewFn=()=>loadMulti(['species','animal_behavior'],'⑦ 비교동물 유희 아카이브'); loadMulti(['species','animal_behavior'],'⑦ 비교동물 유희 아카이브'); }
  else if(view==='history') { lastViewFn=()=>loadList('history','⑧ 세계 역사·고고 사료관'); loadList('history','⑧ 세계 역사·고고 사료관'); }
  else if(view==='languages') { lastViewFn=()=>loadMulti(['language','culture','translation'],'⑨ 다국어·문화권·5단계 번역 실험실'); loadMulti(['language','culture','translation'],'⑨ 다국어·문화권·5단계 번역 실험실'); }
  else if(view==='figures') { lastViewFn=()=>loadMulti(['figure','case'],'⑩ 글로벌 인물·사례 미시 부검실'); loadMulti(['figure','case'],'⑩ 글로벌 인물·사례 미시 부검실'); }
  else if(view==='hypotheses') { lastViewFn=()=>loadMulti(['hypothesis','experiment','claim','evidence','counterexample'],'⑪ 가설·실험·주장·증거·반례 레지스트리'); loadMulti(['hypothesis','experiment','claim','evidence','counterexample'],'⑪ 가설·실험·주장·증거·반례 레지스트리'); }
  else if(view==='books') { lastViewFn=loadBooks; loadBooks(); }
  else if(view==='ideas') { lastViewFn=loadIdeas; loadIdeas(); }
  else if(view==='docs') { lastViewFn=loadDocs; loadDocs(); }
}

function statusBadge(st){
  const map = { 'ready': '학습 준비 완료 (클릭해 열람)', 'active': '구축 완료 (active)', 'verified': '검증 완료', 'open': '탐구 중' };
  const label = map[st] || st;
  const cls = (st==='ready'||st==='active'||st==='verified') ? 'ok' : '';
  return `<span class="tag ${cls}">${esc(label)}</span>`;
}

function loadHome(){
  const s = DATA.stats;
  let cards = `<div class="card" onclick="showView('fields')"><div class="num">${s.total_entities}</div><div class="lbl">전체 SSOT 엔티티</div></div>
    <div class="card"><div class="num">${s.total_links}</div><div class="lbl">다대다 엔티티 링크</div></div>
    <div class="card" onclick="showView('patterns')"><div class="num">${s.total_orthogonal}</div><div class="lbl">7직교 층위 태그</div></div>
    <div class="card"><div class="num">${s.integrity_issues}</div><div class="lbl">참조 무결성 오류</div></div>`;
  for(const [k,v] of Object.entries(s.by_type)){
    cards += `<div class="card"><div class="num">${v}</div><div class="lbl">${esc(k)}</div></div>`;
  }
  const scopes = Object.entries(s.paper_scopes).map(([k,v])=>`<span class="tag ${k==='full_text_verified'?'ok':'warn'}">${esc(k)}: ${v}편</span>`).join(' ');
  contentEl.innerHTML = `<h2>① 대시보드 홈 (실시간 SSOT 전체 번들)</h2><div class="grid">${cards}</div>
    <div class="detail-box"><h3>문헌 검증 범위 분포 (헌장 제14조)</h3><p>${scopes}</p></div>`;
}

function loadFields(){
  let trs = DATA.fields.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.code)}')">${esc(r.code)}</span></td>
    <td>${esc(r.division)} ${esc(r.division_name)}</td><td><b>${esc(r.name_ko)}</b><br><small>${esc(r.name_en)}</small></td>
    <td>${r.is_new_v2?'<span class="tag ok">V2.0 신설</span>':'<span class="tag">V1.0</span>'}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>② 7계열·36분과 학문 지도</h2><table><thead><tr><th>코드</th><th>계열</th><th>분과명</th><th>구분</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadStudy(){
  const pkts = Object.values(DATA.entities).filter(e=>e.entity_type==='daily_packet').sort((a,b)=>a.id.localeCompare(b.id));
  let trs = pkts.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td><td>${statusBadge(r.status)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>③ 30일 집중 학습 &amp; 블라인드 구술시험장 (${pkts.length}일)</h2>
    <table><thead><tr><th>패킷 ID</th><th>학습 주제</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadIdeas(){
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  let cards = local.length ? local.map(i=>`<div class="detail-box">
    <span class="tag ok">${esc(i.id)}</span> <span class="tag">${esc(i.ts)}</span>
    <p style="margin:8px 0 4px">${esc(i.raw_text)}</p>
    ${i.core_question ? `<div style="font-size:13px;color:var(--db-accent)"><b>핵심 연구 질문:</b> ${esc(i.core_question)}</div>` : ''}
  </div>`).join('') : '<p style="color:var(--db-muted)">아직 브라우저에 저장된 아이디어가 없습니다.</p>';
  contentEl.innerHTML = `<h2>⑭ 연구소장 아이디어함 (GitHub Pages 브라우저 저장 + JSON 내보내기)</h2>
    <div class="detail-box">
      <textarea id="idea-raw" rows="3" style="width:100%;padding:8px;margin:6px 0;" placeholder="떠오른 의문, 일상 관찰, 가설을 원문 그대로 입력하세요..."></textarea>
      <input id="idea-q" style="width:100%;padding:8px;margin:6px 0;" placeholder="핵심 연구 질문 (선택)" />
      <button onclick="submitIdea()" style="padding:8px 14px;background:var(--db-accent);color:#fff;border:none;border-radius:6px;cursor:pointer;">아이디어 등록</button>
      <button onclick="exportLocalIdeas()" style="padding:8px 14px;background:#efece4;border:1px solid var(--db-border);border-radius:6px;cursor:pointer;margin-left:8px;">브라우저 저장 아이디어 JSON 내보내기</button>
    </div>${cards}`;
}
function submitIdea(){
  const raw_text = document.getElementById('idea-raw').value.trim();
  const core_question = document.getElementById('idea-q').value.trim();
  if(!raw_text) return alert('내용을 입력하세요.');
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  const id = 'IDA-LOCAL-' + String(local.length + 1).padStart(4, '0');
  local.unshift({id, ts: new Date().toISOString().slice(0,16).replace('T',' '), raw_text, core_question});
  localStorage.setItem('gelology_ideas', JSON.stringify(local));
  loadIdeas();
}
function exportLocalIdeas(){
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  if(!local.length) return alert('브라우저에 저장된 로컬 아이디어가 없습니다.');
  const blob = new Blob([JSON.stringify(local, null, 2)], {type:'application/json;charset=utf-8'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'gelology_local_ideas.json'; a.click(); URL.revokeObjectURL(a.href);
}

function loadPapers(scope){
  let rows = Object.values(DATA.entities).filter(e=>e.entity_type==='paper').sort((a,b)=>a.id.localeCompare(b.id));
  if(scope) rows = rows.filter(r=>r.verification_scope===scope);
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td>${esc(r.title)}</td><td><span class="tag ${r.verification_scope==='full_text_verified'?'ok':'warn'}">${esc(r.verification_scope)}</span></td><td>${esc(r.updated_at)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>④ 논문·문헌 도서관 (${rows.length}건)</h2>
    <div class="filters"><span>검증 범위 필터:</span>
      <select onchange="loadPapers(this.value)">
        <option value="">전체 (38)</option>
        <option value="full_text_verified" ${scope==='full_text_verified'?'selected':''}>full_text_verified</option>
        <option value="abstract_only" ${scope==='abstract_only'?'selected':''}>abstract_only</option>
        <option value="metadata_only" ${scope==='metadata_only'?'selected':''}>metadata_only</option>
      </select>
    </div>
    <table><thead><tr><th>ID</th><th>제목</th><th>verification_scope</th><th>갱신일</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadList(type, heading){
  const rows = Object.values(DATA.entities).filter(e=>e.entity_type===type).sort((a,b)=>a.id.localeCompare(b.id));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td>${esc(r.title)}</td><td>${statusBadge(r.status)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>${esc(heading)} (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadMulti(types, heading){
  const rows = Object.values(DATA.entities).filter(e=>types.includes(e.entity_type)).sort((a,b)=>a.id.localeCompare(b.id));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td><td>${statusBadge(r.status)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>${esc(heading)} (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>유형</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadPatterns(layer){
  const rows = Object.values(DATA.entities).filter(e=>e.entity_type==='pattern').sort((a,b)=>a.id.localeCompare(b.id));
  let trs = rows.map(r=>{
    const tags = (DATA.orthogonal[r.id]||[]).filter(t=>!layer || t.startsWith(layer+':'));
    return `<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
      <td>${esc(r.title)}</td><td>${tags.map(l=>`<span class="tag">${esc(l)}</span>`).join('')}</td></tr>`;
  }).join('');
  contentEl.innerHTML = `<h2>⑥ 7직교 층위 패턴 사전 (${rows.length}건)</h2>
    <div class="filters"><span>층위 필터:</span>
      <select onchange="loadPatterns(this.value)">
        <option value="">전체 층위</option>
        <option value="L1_physio_acoustic" ${layer==='L1_physio_acoustic'?'selected':''}>L1 생리음향</option>
        <option value="L2_modality_channel" ${layer==='L2_modality_channel'?'selected':''}>L2 매체채널</option>
        <option value="L3_cognitive_mechanism" ${layer==='L3_cognitive_mechanism'?'selected':''}>L3 인지기제</option>
        <option value="L4_temporal_delivery" ${layer==='L4_temporal_delivery'?'selected':''}>L4 시간전달</option>
        <option value="L5_linguistic_semiotic" ${layer==='L5_linguistic_semiotic'?'selected':''}>L5 언어기호</option>
        <option value="L6_social_function" ${layer==='L6_social_function'?'selected':''}>L6 사회기능</option>
        <option value="L7_genre_register" ${layer==='L7_genre_register'?'selected':''}>L7 장르어역</option>
      </select>
    </div>
    <table><thead><tr><th>ID</th><th>패턴명</th><th>직교 태그</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadBooks(){
  let html = `<h2>⑫ 10권 연구총서 목차 (${DATA.books.length}권)</h2>`;
  DATA.books.forEach(b=>{ html += `<div class="detail-box"><div class="md-render">${mdToHtml(b.content)}</div></div>`; });
  contentEl.innerHTML = html;
}

function loadDocs(){
  let html = `<h2>⑬ 핵심 제어 문서 · 헌장 · 로그</h2>`;
  DATA.control_docs.forEach(d=>{ html += `<div class="detail-box"><h3>${esc(d.name)}</h3><div class="md-render">${mdToHtml(d.content)}</div></div>`; });
  contentEl.innerHTML = html;
}

function openEntity(id){
  const e = DATA.entities[id];
  if(!e){ contentEl.innerHTML = `<p>Not found: ${esc(id)}</p>`; return; }
  const outLinks = (e.outgoing||[]).map(l=>`<span class="tag">${esc(l.relation_type)} → <span class="link-id" onclick="openEntity('${esc(l.target_id)}')">${esc(l.target_id)}</span></span>`).join(' ');
  const inLinks = (e.incoming||[]).map(l=>`<span class="tag"><span class="link-id" onclick="openEntity('${esc(l.source_id)}')">${esc(l.source_id)}</span> → ${esc(l.relation_type)}</span>`).join(' ');
  contentEl.innerHTML = `<button class="back-btn" onclick="lastViewFn()">← 목록으로 돌아가기</button>
    <div class="detail-box">
      <h2>${esc(e.id)} — ${esc(e.title)}</h2>
      <p><span class="tag">${esc(e.entity_type)}</span> ${statusBadge(e.status)}
        ${e.verification_scope?`<span class="tag ${e.verification_scope==='full_text_verified'?'ok':'warn'}">${esc(e.verification_scope)}</span>`:''}
        <small>${esc(e.file_path)}</small></p>
      <p><b>나가는 링크 (${(e.outgoing||[]).length}):</b> ${outLinks || '없음'}</p>
      <p><b>들어오는 링크 (${(e.incoming||[]).length}):</b> ${inLinks || '없음'}</p>
      <hr>
      <div class="md-render">${mdToHtml(e.markdown)}</div>
    </div>`;
  window.scrollTo(0,0);
}

function runSearch(){
  const q = document.getElementById('searchBox').value.trim().toLowerCase();
  if(!q) return;
  const hits = [];
  for(const e of Object.values(DATA.entities)){
    if(e.id.toLowerCase().includes(q) || (e.title||'').toLowerCase().includes(q) || e.markdown.toLowerCase().includes(q)){
      const idx = e.markdown.toLowerCase().indexOf(q);
      const snip = idx >= 0 ? e.markdown.slice(Math.max(0, idx-35), idx+110).replace(/\n/g,' ') : '';
      hits.push({id: e.id, entity_type: e.entity_type, title: e.title, snippet: snip});
    }
  }
  let trs = hits.slice(0,80).map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td><td>${esc(r.snippet)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>통합 검색 결과: "${esc(q)}" (${hits.length}건)</h2><table><thead><tr><th>ID</th><th>유형</th><th>제목</th><th>발췌</th></tr></thead><tbody>${trs}</tbody></table>`;
}

// Default Landing: Book Reader Mode (CH-00 Prologue)
renderToc();
openChapter('CH-00');
setMode('book');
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
        "RESEARCH_CONSTITUTION.md",
        "MASTER_ROADMAP.md",
        "RESEARCH_FIELDS.md",
        "DATA_SCHEMA.md",
        "SOURCE_POLICY.md",
        "RESEARCH_METHODS.md",
        "HYPOTHESIS_REGISTRY.md",
        "SEARCH_LOG.md",
        "IDEA_INBOX.md",
        "CURRENT_STATE.md",
        "NEXT_ACTIONS.md",
        "DECISION_LOG.md",
        "CHANGELOG.md",
        "LEARNING_PROGRESS.md",
    ]
    control_docs = [
        {"name": name, "content": (ROOT_DIR / name).read_text(encoding="utf-8")}
        for name in control_names
        if (ROOT_DIR / name).exists()
    ]

    bundle = {
        "stats": {
            "total_entities": total_entities,
            "total_links": total_links,
            "total_orthogonal": total_ortho,
            "integrity_issues": integrity_issues,
            "by_type": by_type,
            "paper_scopes": paper_scopes,
        },
        "fields": fields,
        "entities": entities,
        "orthogonal": orthogonal,
        "books": books,
        "control_docs": control_docs,
    }

    json_str = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")
    toc_str = json.dumps(BOOK_TOC, ensure_ascii=False).replace("</", "<\\/")
    chapters_str = json.dumps(BOOK_CHAPTERS, ensure_ascii=False).replace("</", "<\\/")

    html_out = (
        HTML_TEMPLATE.replace("__GELOLOGY_DATA_JSON__", json_str)
        .replace("__BOOK_TOC_JSON__", toc_str)
        .replace("__BOOK_CHAPTERS_JSON__", chapters_str)
    )
    OUT_DASH.write_text(html_out, encoding="utf-8")
    OUT_ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    OUT_ARTIFACT.write_text(html_out, encoding="utf-8")
    print(f"Built dual-mode site: {OUT_DASH} ({len(html_out):,} bytes)")
    print(f"Built artifact      : {OUT_ARTIFACT} ({len(html_out):,} bytes)")


if __name__ == "__main__":
    main()
