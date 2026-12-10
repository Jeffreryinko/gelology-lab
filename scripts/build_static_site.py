#!/usr/bin/env python3
"""
GELOLOGY_LAB V1.0 — Self-Contained Static Site Generator
Bundles all 302 SQLite SSOT entities, links, orthogonal tags, 10-volume books,
and control documents into a single interactive HTML site with Markdown rendering
and bidirectional entity navigation.
"""

import json
import sqlite3
from pathlib import Path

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
<title>GELOLOGY_LAB V1.0 — 통합 학술 연구소 포털</title>
<style>
  :root {
    --bg: #f6f4ef; --surface: #ffffff; --ink: #1e242b; --muted: #5b6572;
    --border: #ddd8ce; --accent: #1d4e89; --accent-soft: #eaf1f8;
    --warn: #b45309; --ok: #15803d; --code-bg: #f3f1ea;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans KR", sans-serif; background: var(--bg); color: var(--ink); display: flex; min-height: 100vh; }
  nav { width: 270px; background: #182028; color: #e5e9f0; padding: 18px 14px; flex-shrink: 0; display: flex; flex-direction: column; gap: 4px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }
  nav h1 { font-size: 16px; margin: 0 0 2px; color: #fff; letter-spacing: 0.5px; }
  nav .sub { font-size: 11px; color: #9aa5b1; margin-bottom: 12px; }
  nav button { text-align: left; background: transparent; border: none; color: #cbd5e1; padding: 8px 10px; border-radius: 6px; cursor: pointer; font-size: 13px; }
  nav button:hover, nav button.active { background: #2b3744; color: #fff; font-weight: 600; }
  main { flex: 1; padding: 24px 32px; max-width: 1280px; min-width: 0; }
  .topbar { display: flex; gap: 10px; margin-bottom: 20px; align-items: center; }
  .topbar input { flex: 1; padding: 10px 14px; border: 1px solid var(--border); border-radius: 8px; font-size: 14px; background: var(--surface); }
  .topbar button { padding: 10px 16px; background: var(--accent); color: #fff; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 12px; margin-bottom: 24px; }
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; cursor: pointer; transition: border-color .15s; }
  .card:hover { border-color: var(--accent); }
  .card .num { font-size: 26px; font-weight: 700; color: var(--accent); }
  .card .lbl { font-size: 12px; color: var(--muted); margin-top: 4px; }
  table { width: 100%; border-collapse: collapse; background: var(--surface); border: 1px solid var(--border); border-radius: 8px; overflow: hidden; margin: 10px 0; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); font-size: 13px; vertical-align: top; }
  th { background: #efece4; font-weight: 600; }
  tr:hover td { background: #faf9f6; }
  .tag { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; background: var(--accent-soft); color: var(--accent); margin: 2px 2px 2px 0; font-weight: 600; }
  .tag.ok { background: #dcfce7; color: var(--ok); }
  .tag.warn { background: #fef3c7; color: var(--warn); }
  .link-id { color: var(--accent); font-weight: 600; cursor: pointer; text-decoration: underline; }
  .detail-box { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 22px 26px; margin-top: 12px; }
  .filters { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; align-items: center; }
  .filters select { padding: 7px 10px; border-radius: 6px; border: 1px solid var(--border); background: var(--surface); font-size: 13px; }
  .md-render { line-height: 1.68; font-size: 14.5px; }
  .md-render h1 { font-size: 22px; border-bottom: 2px solid var(--border); padding-bottom: 6px; margin-top: 18px; }
  .md-render h2 { font-size: 17px; color: var(--accent); margin-top: 20px; border-bottom: 1px solid #eee; padding-bottom: 4px; }
  .md-render h3 { font-size: 15px; margin-top: 14px; }
  .md-render blockquote { border-left: 4px solid var(--accent); margin: 12px 0; padding: 8px 14px; background: var(--accent-soft); border-radius: 0 6px 6px 0; }
  .md-render code { background: var(--code-bg); padding: 2px 5px; border-radius: 4px; font-family: "SFMono-Regular", Consolas, monospace; font-size: 12.5px; }
  .md-render pre { background: #1e242b; color: #e5e9f0; padding: 12px; border-radius: 8px; overflow-x: auto; font-size: 12.5px; }
  .md-render details { background: #fffbeb; border: 1px solid #fcd34d; border-radius: 8px; padding: 10px 14px; margin-top: 16px; }
  .md-render summary { cursor: pointer; font-weight: 700; color: var(--warn); }
  .back-btn { padding: 6px 12px; background: #efece4; border: 1px solid var(--border); border-radius: 6px; cursor: pointer; font-size: 12px; margin-bottom: 10px; }
  @media (max-width: 820px) { body { flex-direction: column; } nav { width: 100%; height: auto; position: static; } }
</style>
</head>
<body>
<nav>
  <h1>GELOLOGY_LAB V1.0</h1>
  <div class="sub">302 엔티티 · 36 분과 · 단방향 SSOT</div>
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
  <button onclick="showView('books', this)">⑫ 10권 연구총서 뷰어</button>
  <button onclick="showView('ideas', this)">⑭ 아이디어함 (로컬 저장/내보내기)</button>
  <button onclick="showView('docs', this)">⑬ 헌장·로드맵·전체 제어문서</button>
</nav>
<main>
  <div class="topbar">
    <input id="searchBox" placeholder="통합 전문 검색 (제목, ID, DOI, 한국어/영어 키워드...)" onkeydown="if(event.key==='Enter') runSearch()" />
    <button onclick="runSearch()">검색</button>
  </div>
  <div id="content">불러오는 중...</div>
</main>
<script>
const DATA = __GELOLOGY_DATA_JSON__;
const contentEl = document.getElementById('content');
let lastViewFn = () => loadHome();

function esc(s){ return String(s||'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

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

function mdToHtml(rawMd){
  let md = stripFrontmatter(rawMd);
  // Preserve <details> blocks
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
  detailsBlocks.forEach((b, idx)=>{
    res = res.replace(`@@DETAILS_${idx}@@`, b);
  });
  return linkifyIds(res);
}

function inlineMd(s){
  return esc(s)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>')
    .replace(/\*([^*]+)\*/g, '<i>$1</i>');
}

function showView(view, btn){
  if(btn){ document.querySelectorAll('nav button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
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
    <div class="detail-box"><h3>문헌 검증 범위 분포 (헌장 제14조)</h3><p>${scopes}</p>
    <p><small>좌측 메뉴에서 36개 분과, 30일 학습 패킷, 38편 논문, 20대 개념, 20개 7직교 패턴, 10권 연구총서까지 모든 내용을 클릭하여 열람할 수 있습니다.</small></p></div>`;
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
    <p><small>각 패킷 ID를 클릭하면 15개 교육 섹션과 하단 <code>&lt;details&gt;</code> 채점 루브릭이 열립니다.</small></p>
    <table><thead><tr><th>패킷 ID</th><th>학습 주제</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadIdeas(){
  const local = JSON.parse(localStorage.getItem('gelology_ideas') || '[]');
  let cards = local.length ? local.map(i=>`<div class="detail-box">
    <span class="tag ok">${esc(i.id)}</span> <span class="tag">${esc(i.ts)}</span>
    <p style="margin:8px 0 4px">${esc(i.raw_text)}</p>
    ${i.core_question ? `<div style="font-size:13px;color:var(--accent)"><b>핵심 연구 질문:</b> ${esc(i.core_question)}</div>` : ''}
  </div>`).join('') : '<p style="color:var(--muted)">아직 브라우저에 저장된 아이디어가 없습니다.</p>';
  contentEl.innerHTML = `<h2>⑭ 연구소장 아이디어함 (GitHub Pages 브라우저 저장 + JSON 내보내기)</h2>
    <div class="detail-box">
      <p><small>※ 정적 GitHub Pages 환경에서는 등록한 아이디어가 현재 브라우저(localStorage)에 보존됩니다. 영구 DB 반영 시 JSON 내보내기 버튼으로 저장하세요.</small></p>
      <textarea id="idea-raw" rows="3" style="width:100%;padding:8px;margin:6px 0;" placeholder="떠오른 의문, 일상 관찰, 가설을 원문 그대로 입력하세요..."></textarea>
      <input id="idea-q" style="width:100%;padding:8px;margin:6px 0;" placeholder="핵심 연구 질문 (선택)" />
      <button onclick="submitIdea()" style="padding:8px 14px;background:var(--accent);color:#fff;border:none;border-radius:6px;cursor:pointer;">아이디어 등록</button>
      <button onclick="exportLocalIdeas()" style="padding:8px 14px;background:#efece4;border:1px solid var(--border);border-radius:6px;cursor:pointer;margin-left:8px;">브라우저 저장 아이디어 JSON 내보내기</button>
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
    <td>${esc(r.title)}</td><td><span class="tag">${esc(r.status)}</span></td></tr>`).join('');
  contentEl.innerHTML = `<h2>${esc(heading)} (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

function loadMulti(types, heading){
  const rows = Object.values(DATA.entities).filter(e=>types.includes(e.entity_type)).sort((a,b)=>a.id.localeCompare(b.id));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td><td>${esc(r.status)}</td></tr>`).join('');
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
  let html = `<h2>⑫ 10권 연구총서 뷰어 (${DATA.books.length}권)</h2>`;
  DATA.books.forEach(b=>{
    html += `<div class="detail-box"><div class="md-render">${mdToHtml(b.content)}</div></div>`;
  });
  contentEl.innerHTML = html;
}

function loadDocs(){
  let html = `<h2>⑬ 핵심 제어 문서 · 헌장 · 로그</h2>`;
  DATA.control_docs.forEach(d=>{
    html += `<div class="detail-box"><h3>${esc(d.name)}</h3><div class="md-render">${mdToHtml(d.content)}</div></div>`;
  });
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
      <p><span class="tag">${esc(e.entity_type)}</span> <span class="tag">${esc(e.status)}</span>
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

loadHome();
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
    html_out = HTML_TEMPLATE.replace("__GELOLOGY_DATA_JSON__", json_str)
    OUT_DASH.write_text(html_out, encoding="utf-8")
    OUT_ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    OUT_ARTIFACT.write_text(html_out, encoding="utf-8")
    print(f"Built static site: {OUT_DASH} ({len(html_out):,} bytes)")
    print(f"Built artifact   : {OUT_ARTIFACT} ({len(html_out):,} bytes)")


if __name__ == "__main__":
    main()
