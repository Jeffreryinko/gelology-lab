#!/usr/bin/env python3
"""
GELOLOGY_LAB V1.0 — Local Unidirectional SSOT Research Dashboard
Pure Python stdlib + sqlite3. Zero hardcoded stats; queries db/gelology.db & Markdown SSOT live.
"""

import argparse
import datetime as dt
import html
import json
import sqlite3
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "db" / "gelology.db"
BOOKS_DIR = ROOT_DIR / "books_10vol"
IDEA_INBOX = ROOT_DIR / "IDEA_INBOX.md"
LEARNING_PROGRESS = ROOT_DIR / "LEARNING_PROGRESS.md"


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


HTML_PAGE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>GELOLOGY_LAB V1.0 — 학술 연구소 SSOT 대시보드</title>
<style>
  :root {
    --bg: #f6f4ef; --surface: #ffffff; --ink: #1e242b; --muted: #5b6572;
    --border: #ddd8ce; --accent: #1d4e89; --accent-soft: #eaf1f8;
    --warn: #b45309; --ok: #15803d;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans KR", sans-serif; background: var(--bg); color: var(--ink); display: flex; min-height: 100vh; }
  nav { width: 260px; background: #182028; color: #e5e9f0; padding: 18px 14px; flex-shrink: 0; display: flex; flex-direction: column; gap: 4px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }
  nav h1 { font-size: 16px; margin: 0 0 4px; color: #fff; letter-spacing: 0.5px; }
  nav .sub { font-size: 11px; color: #9aa5b1; margin-bottom: 12px; }
  nav button { text-align: left; background: transparent; border: none; color: #cbd5e1; padding: 8px 10px; border-radius: 6px; cursor: pointer; font-size: 13px; }
  nav button:hover, nav button.active { background: #2b3744; color: #fff; font-weight: 600; }
  main { flex: 1; padding: 24px 32px; max-width: 1280px; }
  .topbar { display: flex; gap: 10px; margin-bottom: 20px; align-items: center; }
  .topbar input { flex: 1; padding: 10px 14px; border: 1px solid var(--border); border-radius: 8px; font-size: 14px; background: var(--surface); }
  .topbar button { padding: 10px 16px; background: var(--accent); color: #fff; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(175px, 1fr)); gap: 12px; margin-bottom: 24px; }
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }
  .card .num { font-size: 26px; font-weight: 700; color: var(--accent); }
  .card .lbl { font-size: 12px; color: var(--muted); margin-top: 4px; }
  table { width: 100%; border-collapse: collapse; background: var(--surface); border: 1px solid var(--border); border-radius: 8px; overflow: hidden; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); font-size: 13px; vertical-align: top; }
  th { background: #efece4; font-weight: 600; }
  tr:hover td { background: #faf9f6; }
  .tag { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; background: var(--accent-soft); color: var(--accent); margin: 2px 2px 2px 0; font-weight: 600; }
  .tag.ok { background: #dcfce7; color: var(--ok); }
  .tag.warn { background: #fef3c7; color: var(--warn); }
  .link-id { color: var(--accent); font-weight: 600; cursor: pointer; text-decoration: underline; }
  .detail-box { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 20px; margin-top: 12px; }
  pre.md { white-space: pre-wrap; font-family: "SFMono-Regular", Consolas, monospace; font-size: 13px; line-height: 1.55; background: #faf9f5; padding: 16px; border-radius: 8px; border: 1px solid var(--border); max-height: 600px; overflow-y: auto; }
  .filters { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; align-items: center; }
  .filters select { padding: 7px 10px; border-radius: 6px; border: 1px solid var(--border); background: var(--surface); font-size: 13px; }
  .form-box { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 16px; margin-bottom: 16px; }
  .form-box input, .form-box textarea, .form-box select { width: 100%; padding: 8px; margin: 6px 0 10px; border: 1px solid var(--border); border-radius: 6px; font-size: 13px; }
  .form-box button { padding: 8px 14px; background: var(--accent); color: #fff; border: none; border-radius: 6px; cursor: pointer; }
</style>
</head>
<body>
<nav>
  <h1>GELOLOGY_LAB V1.0</h1>
  <div class="sub">단방향 SSOT 학술 연구소</div>
  <button class="active" onclick="showView('home', this)">① 대시보드 홈 &amp; 통계</button>
  <button onclick="showView('fields', this)">② 7계열·36분과 학문 지도</button>
  <button onclick="showView('study', this)">③ 30일 학습 &amp; 구술시험장</button>
  <button onclick="showView('papers', this)">④ 논문·문헌 도서관</button>
  <button onclick="showView('concepts', this)">⑤ 20대 근본 개념 사전</button>
  <button onclick="showView('patterns', this)">⑥ 7직교 패턴 사전</button>
  <button onclick="showView('animals', this)">⑦ 비교동물 아카이브</button>
  <button onclick="showView('history', this)">⑧ 세계 역사·고고 사료관</button>
  <button onclick="showView('languages', this)">⑨ 다국어·5단계 번역실</button>
  <button onclick="showView('figures', this)">⑩ 글로벌 인물·사례 부검</button>
  <button onclick="showView('hypotheses', this)">⑪ 가설·반례·실험·증거</button>
  <button onclick="showView('books', this)">⑫ 10권 연구총서 뷰어</button>
</nav>
<main>
  <div class="topbar">
    <input id="searchBox" placeholder="통합 전문 검색 (제목, ID, 본문 키워드...)" onkeydown="if(event.key==='Enter') runSearch()" />
    <button onclick="runSearch()">검색</button>
  </div>
  <div id="content">불러오는 중...</div>
</main>
<script>
const contentEl = document.getElementById('content');
function esc(s){ return String(s||'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
async function api(url, opts){ const r = await fetch(url, opts); return await r.json(); }

function showView(view, btn){
  if(btn){ document.querySelectorAll('nav button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
  if(view==='home') loadHome();
  else if(view==='fields') loadFields();
  else if(view==='study') loadStudy();
  else if(view==='papers') loadPapers();
  else if(view==='concepts') loadList('concept', '⑤ 20대 근본 개념 사전');
  else if(view==='patterns') loadPatterns();
  else if(view==='animals') loadMulti(['species','animal_behavior'], '⑦ 비교동물 유희 아카이브');
  else if(view==='history') loadList('history', '⑧ 세계 역사·고고 사료관');
  else if(view==='languages') loadMulti(['language','culture','translation'], '⑨ 다국어·문화권·5단계 번역 실험실');
  else if(view==='figures') loadMulti(['figure','case'], '⑩ 글로벌 인물·사례 미시 부검실');
  else if(view==='hypotheses') loadMulti(['hypothesis','experiment','claim','evidence','counterexample'], '⑪ 가설·실험·주장·증거·반례 레지스트리');
  else if(view==='books') loadBooks();
}

async function loadHome(){
  const s = await api('/api/stats');
  let cards = `<div class="card"><div class="num">${s.total_entities}</div><div class="lbl">전체 SSOT 엔티티</div></div>
    <div class="card"><div class="num">${s.total_links}</div><div class="lbl">다대다 엔티티 링크</div></div>
    <div class="card"><div class="num">${s.total_orthogonal}</div><div class="lbl">7직교 층위 태그</div></div>
    <div class="card"><div class="num">${s.integrity_issues}</div><div class="lbl">참조 무결성 오류</div></div>`;
  for(const [k,v] of Object.entries(s.by_type)){
    cards += `<div class="card"><div class="num">${v}</div><div class="lbl">${esc(k)}</div></div>`;
  }
  let scopes = Object.entries(s.paper_scopes).map(([k,v])=>`<span class="tag">${esc(k)}: ${v}</span>`).join(' ');
  contentEl.innerHTML = `<h2>① 대시보드 홈 (실시간 SQLite SSOT)</h2><div class="grid">${cards}</div>
    <div class="detail-box"><h3>문헌 검증 범위 분포 (헌장 제14조)</h3><p>${scopes}</p></div>`;
}

async function loadFields(){
  const rows = await api('/api/fields');
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.code)}')">${esc(r.code)}</span></td>
    <td>${esc(r.division)} ${esc(r.division_name)}</td><td><b>${esc(r.name_ko)}</b><br><small>${esc(r.name_en)}</small></td>
    <td>${r.is_new_v2?'<span class="tag ok">V2.0 신설</span>':'<span class="tag">V1.0</span>'}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>② 7계열·36분과 학문 지도</h2><table><thead><tr><th>코드</th><th>계열</th><th>분과명</th><th>구분</th></tr></thead><tbody>${trs}</tbody></table>`;
}

async function loadPapers(scope=''){
  const rows = await api('/api/entities?type=paper' + (scope ? '&scope='+encodeURIComponent(scope) : ''));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td>${esc(r.title)}</td><td><span class="tag ${r.verification_scope==='full_text_verified'?'ok':'warn'}">${esc(r.verification_scope)}</span></td><td>${esc(r.updated_at)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>④ 논문·문헌 도서관 (${rows.length}건)</h2>
    <div class="filters"><span>검증 범위 필터:</span>
      <select onchange="loadPapers(this.value)">
        <option value="">전체</option>
        <option value="full_text_verified" ${scope==='full_text_verified'?'selected':''}>full_text_verified</option>
        <option value="abstract_only" ${scope==='abstract_only'?'selected':''}>abstract_only</option>
        <option value="metadata_only" ${scope==='metadata_only'?'selected':''}>metadata_only</option>
      </select>
    </div>
    <table><thead><tr><th>ID</th><th>제목</th><th>verification_scope</th><th>갱신일</th></tr></thead><tbody>${trs}</tbody></table>`;
}

async function loadList(type, heading){
  const rows = await api('/api/entities?type='+encodeURIComponent(type));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td>${esc(r.title)}</td><td><span class="tag">${esc(r.status)}</span></td></tr>`).join('');
  contentEl.innerHTML = `<h2>${esc(heading)} (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

async function loadMulti(types, heading){
  const rows = await api('/api/entities?types='+encodeURIComponent(types.join(',')));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td><td>${esc(r.status)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>${esc(heading)} (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>유형</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

async function loadPatterns(layer=''){
  const rows = await api('/api/patterns' + (layer?'?layer='+encodeURIComponent(layer):''));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td>${esc(r.title)}</td><td>${r.layers.map(l=>`<span class="tag">${esc(l)}</span>`).join('')}</td></tr>`).join('');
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

async function loadStudy(){
  const pkts = await api('/api/entities?type=daily_packet');
  let trs = pkts.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td><td>${esc(r.title)}</td><td>${esc(r.status)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>③ 30일 집중 학습 &amp; 블라인드 구술시험장</h2>
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
      <div class="form-box">
        <h3>연구소장 아이디어 즉시 등록 (IDEA_INBOX.md)</h3>
        <textarea id="ideaTxt" rows="3" placeholder="일상 관찰, 반례 착상, 분과 수정 원문 메모 입력..."></textarea>
        <button onclick="submitIdea()">원문 영구 저장</button><span id="ideaMsg" style="margin-left:8px;font-size:12px;"></span>
      </div>
      <div class="form-box">
        <h3>숙련도(L0~L7) 기록 (LEARNING_PROGRESS.md)</h3>
        <input id="lrnConcept" placeholder="개념/분과 ID (예: CON-0001)" />
        <select id="lrnLevel"><option>L1</option><option>L2</option><option>L3</option><option>L4</option><option>L5</option><option>L6</option><option>L7</option></select>
        <input id="lrnNote" placeholder="취약점/피드백 메모" />
        <button onclick="submitProgress()">숙련도 기록</button><span id="lrnMsg" style="margin-left:8px;font-size:12px;"></span>
      </div>
    </div>
    <table><thead><tr><th>패킷 ID</th><th>제목</th><th>상태</th></tr></thead><tbody>${trs}</tbody></table>`;
}

async function submitIdea(){
  const text = document.getElementById('ideaTxt').value.trim();
  if(!text) return;
  const r = await api('/api/idea', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({text})});
  document.getElementById('ideaMsg').textContent = r.ok ? '저장 완료 ('+r.id+')' : '오류';
  document.getElementById('ideaTxt').value = '';
}
async function submitProgress(){
  const concept = document.getElementById('lrnConcept').value.trim();
  const level = document.getElementById('lrnLevel').value;
  const note = document.getElementById('lrnNote').value.trim();
  if(!concept) return;
  const r = await api('/api/progress', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({concept, level, note})});
  document.getElementById('lrnMsg').textContent = r.ok ? '기록 완료' : '오류';
}

async function loadBooks(){
  const books = await api('/api/books');
  let list = books.map(b=>`<div class="detail-box"><h3>${esc(b.name)}</h3><pre class="md">${esc(b.content)}</pre></div>`).join('');
  contentEl.innerHTML = `<h2>⑫ 10권 연구총서 뷰어 (${books.length}권)</h2>${list}`;
}

async function openEntity(id){
  const d = await api('/api/entity/'+encodeURIComponent(id));
  if(d.error){ contentEl.innerHTML = `<p>Not found: ${esc(id)}</p>`; return; }
  const outLinks = d.outgoing.map(l=>`<span class="tag">${esc(l.relation_type)} → <span class="link-id" onclick="openEntity('${esc(l.target_id)}')">${esc(l.target_id)}</span></span>`).join(' ');
  const inLinks = d.incoming.map(l=>`<span class="tag"><span class="link-id" onclick="openEntity('${esc(l.source_id)}')">${esc(l.source_id)}</span> → ${esc(l.relation_type)}</span>`).join(' ');
  contentEl.innerHTML = `<div class="detail-box">
    <h2>${esc(d.entity.id)} — ${esc(d.entity.title)}</h2>
    <p><span class="tag">${esc(d.entity.entity_type)}</span> <span class="tag">${esc(d.entity.status)}</span>
      ${d.entity.verification_scope?`<span class="tag ok">${esc(d.entity.verification_scope)}</span>`:''}
      <small>${esc(d.entity.file_path)}</small></p>
    <p><b>나가는 링크:</b> ${outLinks || '없음'}</p>
    <p><b>들어오는 링크:</b> ${inLinks || '없음'}</p>
    <pre class="md">${esc(d.markdown)}</pre>
  </div>`;
}

async function runSearch(){
  const q = document.getElementById('searchBox').value.trim();
  if(!q) return;
  const rows = await api('/api/search?q='+encodeURIComponent(q));
  let trs = rows.map(r=>`<tr><td><span class="link-id" onclick="openEntity('${esc(r.id)}')">${esc(r.id)}</span></td>
    <td><span class="tag">${esc(r.entity_type)}</span></td><td>${esc(r.title)}</td><td>${esc(r.snippet)}</td></tr>`).join('');
  contentEl.innerHTML = `<h2>통합 검색 결과: "${esc(q)}" (${rows.length}건)</h2><table><thead><tr><th>ID</th><th>유형</th><th>제목</th><th>발췌</th></tr></thead><tbody>${trs}</tbody></table>`;
}

loadHome();
</script>
</body>
</html>
"""


class DashboardHandler(BaseHTTPRequestHandler):
    def _send_json(self, data: Any, status: int = 200) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, body_str: str) -> None:
        body = body_str.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        path = parsed.path

        if path == "/":
            self._send_html(HTML_PAGE)
            return

        conn = get_conn()
        try:
            if path == "/api/stats":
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
                self._send_json(
                    {
                        "total_entities": total_entities,
                        "total_links": total_links,
                        "total_orthogonal": total_ortho,
                        "integrity_issues": integrity_issues,
                        "by_type": by_type,
                        "paper_scopes": paper_scopes,
                    }
                )
            elif path == "/api/fields":
                rows = [
                    dict(r)
                    for r in conn.execute("SELECT * FROM fields ORDER BY division, code").fetchall()
                ]
                self._send_json(rows)
            elif path == "/api/entities":
                etype = qs.get("type", [None])[0]
                etypes = qs.get("types", [None])[0]
                scope = qs.get("scope", [None])[0]
                sql = "SELECT id, entity_type, title, status, verification_scope, file_path, updated_at FROM entities WHERE 1=1"
                params: List[Any] = []
                if etype:
                    sql += " AND entity_type = ?"
                    params.append(etype)
                elif etypes:
                    tlist = [t.strip() for t in etypes.split(",") if t.strip()]
                    placeholders = ",".join("?" for _ in tlist)
                    sql += f" AND entity_type IN ({placeholders})"
                    params.extend(tlist)
                if scope:
                    sql += " AND verification_scope = ?"
                    params.append(scope)
                sql += " ORDER BY id"
                rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
                self._send_json(rows)
            elif path == "/api/patterns":
                layer = qs.get("layer", [None])[0]
                rows = conn.execute(
                    "SELECT id, title FROM entities WHERE entity_type='pattern' ORDER BY id"
                ).fetchall()
                out = []
                for r in rows:
                    if layer:
                        lrows = conn.execute(
                            "SELECT layer_key || ':' || layer_value FROM orthogonal_layers WHERE entity_id=? AND layer_key=?",
                            (r["id"], layer),
                        ).fetchall()
                    else:
                        lrows = conn.execute(
                            "SELECT layer_key || ':' || layer_value FROM orthogonal_layers WHERE entity_id=?",
                            (r["id"],),
                        ).fetchall()
                    out.append({"id": r["id"], "title": r["title"], "layers": [x[0] for x in lrows]})
                self._send_json(out)
            elif path.startswith("/api/entity/"):
                eid = urllib.parse.unquote(path[len("/api/entity/") :])
                row = conn.execute("SELECT * FROM entities WHERE id=?", (eid,)).fetchone()
                if not row:
                    self._send_json({"error": "not_found"}, 404)
                    return
                outgoing = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT target_id, relation_type FROM entity_links WHERE source_id=?", (eid,)
                    ).fetchall()
                ]
                incoming = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT source_id, relation_type FROM entity_links WHERE target_id=?", (eid,)
                    ).fetchall()
                ]
                md_path = ROOT_DIR / row["file_path"]
                md_text = md_path.read_text(encoding="utf-8") if md_path.exists() else ""
                self._send_json(
                    {"entity": dict(row), "outgoing": outgoing, "incoming": incoming, "markdown": md_text}
                )
            elif path == "/api/books":
                books = []
                for p in sorted(BOOKS_DIR.glob("VOL_*.md")):
                    books.append({"name": p.name, "content": p.read_text(encoding="utf-8")})
                self._send_json(books)
            elif path == "/api/search":
                q = (qs.get("q", [""])[0] or "").lower()
                hits = []
                if q:
                    for r in conn.execute("SELECT id, entity_type, title, file_path FROM entities ORDER BY id"):
                        md_path = ROOT_DIR / r["file_path"]
                        txt = md_path.read_text(encoding="utf-8") if md_path.exists() else ""
                        if q in r["id"].lower() or q in (r["title"] or "").lower() or q in txt.lower():
                            idx = txt.lower().find(q)
                            snippet = txt[max(0, idx - 40) : idx + 120].replace("\n", " ") if idx >= 0 else ""
                            hits.append(
                                {
                                    "id": r["id"],
                                    "entity_type": r["entity_type"],
                                    "title": r["title"],
                                    "snippet": snippet,
                                }
                            )
                self._send_json(hits[:60])
            else:
                self._send_json({"error": "unknown_endpoint"}, 404)
        finally:
            conn.close()

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", "0"))
        payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        if self.path == "/api/idea":
            text = (payload.get("text") or "").strip()
            if not text:
                self._send_json({"ok": False}, 400)
                return
            ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
            existing = IDEA_INBOX.read_text(encoding="utf-8")
            num = existing.count("### [IDA-") + 1
            ida_id = f"IDA-{num:04d}"
            IDEA_INBOX.write_text(
                existing + f"\n### [{ida_id}] {ts}\n- **원문 메모:** {text}\n", encoding="utf-8"
            )
            self._send_json({"ok": True, "id": ida_id})
        elif self.path == "/api/progress":
            concept = (payload.get("concept") or "").strip()
            level = (payload.get("level") or "L1").strip()
            note = (payload.get("note") or "").strip()
            today = dt.datetime.now().strftime("%Y-%m-%d")
            next_d = (dt.datetime.now() + dt.timedelta(days=1)).strftime("%Y-%m-%d")
            existing = LEARNING_PROGRESS.read_text(encoding="utf-8")
            num = existing.count("| `LRN-") + 1
            lrn_id = f"LRN-{num:04d}"
            LEARNING_PROGRESS.write_text(
                existing + f"\n| `{lrn_id}` | `{concept}` | {concept} | `{level}` | {today} | {next_d} | {note} |\n",
                encoding="utf-8",
            )
            self._send_json({"ok": True, "id": lrn_id})
        else:
            self._send_json({"ok": False}, 404)


def main() -> None:
    parser = argparse.ArgumentParser(description="GELOLOGY_LAB Local Dashboard")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), DashboardHandler)
    print(f"GELOLOGY_LAB Dashboard running on http://{args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
