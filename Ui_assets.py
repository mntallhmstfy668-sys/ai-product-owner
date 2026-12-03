# Visual layer injected by the gateway into every n8n page (no workflow change needed).

CSS = r"""
<style id="po-skin">
:root{--navy:#1f3864;--blue:#2563eb;--bg:#eef2f8;--ok:#15803d;--warn:#b45309;--bad:#b91c1c}
body{background:var(--bg)!important;font-family:'Segoe UI',Arial,sans-serif!important;color:#1f2937}
main{max-width:1100px!important;border-radius:16px!important;box-shadow:0 6px 24px rgba(31,56,100,.10)!important;padding:30px 38px!important;margin:28px auto!important}
h1{font-size:26px!important;color:var(--navy)!important}h2{font-size:18px!important;border-bottom:2px solid #e5e9f2!important;padding-bottom:6px!important;margin-top:28px!important}
button,.btn,a.b{background:var(--navy)!important;border-radius:10px!important;padding:11px 20px!important;font-weight:600!important;transition:.15s;box-shadow:0 2px 6px rgba(31,56,100,.2)}
a.btn,a.b{color:#fff!important;text-decoration:none!important;display:inline-block}
button:hover,.btn:hover,a.b:hover{filter:brightness(1.15);transform:translateY(-1px)}
button.ok{background:var(--ok)!important}button.alt{background:var(--warn)!important}button.danger{background:var(--bad)!important}button:disabled{opacity:.45;cursor:not-allowed}
input[type=text],input[type=password],textarea,select{border-radius:10px!important;border:1px solid #cbd5e1!important;padding:11px!important}
input:focus,textarea:focus,select:focus{outline:2px solid #93c5fd;border-color:var(--blue)!important}
.box{border-radius:12px!important}table{border-radius:12px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.08)}
th{background:var(--navy)!important}tr:nth-child(even) td{background:#f8fafc}
.tag{font-weight:700!important;padding:3px 11px!important;border-radius:999px!important}
.tag.s-ok{background:#dcfce7!important;color:#166534!important}.tag.s-wait{background:#ffedd5!important;color:#9a3412!important}
.tag.s-run{background:#dbeafe!important;color:#1e40af!important}.tag.s-bad{background:#fee2e2!important;color:#991b1b!important}.tag.s-end{background:#e5e7eb!important;color:#374151!important}
.po-nav{background:linear-gradient(90deg,#16294d,#1f3864 60%,#2b4f93);color:#fff;padding:13px 26px;font:14px 'Segoe UI',Arial;display:flex;gap:20px;align-items:center;box-shadow:0 2px 8px rgba(0,0,0,.2)}
.po-nav a{color:#dbe7ff;text-decoration:none;font-weight:600}.po-nav a:hover{color:#fff}.po-nav b{color:#fff;margin-right:auto;font-size:15px}
.po-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:12px;margin:18px 0}
.po-card{background:#fff;border:1px solid #e5e9f2;border-radius:14px;padding:16px 18px;box-shadow:0 2px 8px rgba(31,56,100,.07)}
.po-card .n{font-size:30px;font-weight:800;color:var(--navy)}.po-card .l{font-size:13px;color:#6b7280;margin-top:2px}
.po-card.hot{border-color:#fdba74;background:#fff7ed}.po-card.hot .n{color:#c2410c}
.po-steps{display:flex;gap:6px;margin:18px 0 8px;flex-wrap:wrap}
.po-step{flex:1;min-width:92px;text-align:center;font-size:12px;font-weight:600;color:#6b7280}
.po-step i{display:block;width:30px;height:30px;line-height:30px;margin:0 auto 6px;border-radius:50%;background:#e5e7eb;color:#6b7280;font-style:normal;font-size:14px}
.po-step.done i{background:var(--ok);color:#fff}.po-step.cur i{background:var(--blue);color:#fff;box-shadow:0 0 0 5px #dbeafe}
.po-step.hum i{background:#f97316;color:#fff;box-shadow:0 0 0 5px #ffedd5}.po-step.bad i{background:var(--bad);color:#fff;box-shadow:0 0 0 5px #fee2e2}
.po-now{background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;padding:12px 16px;margin:10px 0 18px;font-size:15px}
.po-now.hum{background:#fff7ed;border-color:#fed7aa}.po-now.bad{background:#fef2f2;border-color:#fecaca}.po-now.ok{background:#f0fdf4;border-color:#bbf7d0}
.po-hero{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-top:20px}
.po-big{display:block;background:#fff;border:1px solid #e5e9f2;border-radius:16px;padding:26px;text-decoration:none;color:#1f2937;box-shadow:0 2px 10px rgba(31,56,100,.08);transition:.15s}
.po-big:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(31,56,100,.15)}.po-big h3{margin:0 0 8px;color:var(--navy);font-size:20px}.po-big p{margin:0;color:#6b7280;font-size:14px}
.po-row{display:flex;gap:14px;align-items:center;justify-content:space-between;background:#f8fafc;border:1px solid #e5e9f2;border-radius:12px;padding:12px 16px;margin:8px 0;flex-wrap:wrap}
.po-filter{width:100%;box-sizing:border-box;margin:6px 0 10px}

/* ---- dashboard polish ---- */
main table{width:100%;border-collapse:separate!important;border-spacing:0;font-size:14px;border:1px solid #e5e9f2}
main table th{padding:12px 14px!important;text-align:left;font-size:12px;letter-spacing:.04em;text-transform:uppercase;border:0!important;position:sticky;top:0}
main table td{padding:13px 14px!important;border:0!important;border-bottom:1px solid #eef1f6!important;vertical-align:middle!important}
main table tbody tr:hover td,main table tr:hover td{background:#eef4ff!important}
main table td a{color:var(--blue);font-weight:600;text-decoration:none}main table td a:hover{text-decoration:underline}
main table td a.btn,main table td a.b{color:#fff!important;padding:7px 14px!important;font-size:13px;border-radius:8px!important}
.po-nav a.act{color:#fff;border-bottom:2px solid #93c5fd;padding-bottom:2px}
.po-cards{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))!important;gap:14px!important}
.po-card{position:relative;overflow:hidden;padding:18px 20px!important;border-left:5px solid #cbd5e1!important}
.po-card .ic{position:absolute;right:14px;top:12px;font-size:22px;opacity:.55}
.po-card.c-blue{border-left-color:#2563eb!important}.po-card.c-green{border-left-color:#15803d!important}.po-card.c-gray{border-left-color:#64748b!important}
.po-card.hot{border-left-color:#ea580c!important}.po-card.red{border-left-color:#b91c1c!important;background:#fef2f2!important;border-color:#fecaca}.po-card.red .n{color:#b91c1c!important}
.po-card.click{cursor:pointer;transition:.15s}.po-card.click:hover{transform:translateY(-2px);box-shadow:0 6px 16px rgba(31,56,100,.14)}
.po-toolbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0 14px}
.po-chip{border:1px solid #cbd5e1;background:#fff;color:#334155!important;border-radius:999px!important;padding:6px 14px!important;font-size:13px;font-weight:600;box-shadow:none!important}
.po-chip.on{background:var(--navy)!important;color:#fff!important;border-color:var(--navy)}
.po-toolbar .po-filter{flex:1;min-width:220px;width:auto;margin:0}
.po-empty{text-align:center;color:#6b7280;padding:26px;font-size:14px}
.po-meta{font-size:12px;color:#6b7280;margin:0 0 6px}
@media(max-width:700px){main{padding:18px 14px!important;margin:12px 8px!important}main table{display:block;overflow-x:auto;white-space:nowrap}}

/* ---- v3: livelier look ---- */
body{background:radial-gradient(1200px 500px at 10% -10%,#dbe8ff 0,transparent 60%),radial-gradient(900px 400px at 100% 0,#e9ddff 0,transparent 55%),#eef2f8!important;background-attachment:fixed!important}
main{animation:poIn .35s ease both}@keyframes poIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
button,.btn,a.b{background:linear-gradient(135deg,#1f3864,#2b5fc2)!important}
button.ok{background:linear-gradient(135deg,#15803d,#22c55e)!important}button.alt{background:linear-gradient(135deg,#b45309,#f59e0b)!important}button.danger{background:linear-gradient(135deg,#b91c1c,#ef4444)!important}
.po-nav{backdrop-filter:blur(6px);position:sticky;top:0;z-index:20}
.po-nav b::before{content:'\25C6';color:#93c5fd;margin-right:8px}
.po-ico{display:inline-flex;width:52px;height:52px;border-radius:14px;align-items:center;justify-content:center;font-size:26px;margin-bottom:12px;background:linear-gradient(135deg,#dbeafe,#c7d2fe)}
.po-ico.pm{background:linear-gradient(135deg,#fde68a,#fdba74)}
.po-how{margin:6px 0 0;padding-left:20px;color:#4b5563;font-size:14px;line-height:1.9}
.po-big{border-top:4px solid #2563eb}.po-big:nth-child(2){border-top-color:#f59e0b}
/* dashboard banner */
.po-banner{display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;color:#fff;border-radius:18px;padding:22px 26px;margin:4px 0 20px;background:linear-gradient(120deg,#16294d 0,#2b5fc2 60%,#7c3aed 120%);box-shadow:0 10px 26px rgba(43,95,194,.30)}
.po-banner h2{color:#fff!important;border:0!important;margin:0!important;padding:0!important;font-size:22px!important}
.po-banner p{margin:4px 0 0;color:#dbe7ff;font-size:14px}
.po-banner .pill{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:8px 16px;font-weight:700;font-size:14px;cursor:pointer;transition:.15s}
.po-banner .pill:hover{background:rgba(255,255,255,.28)}
.po-banner .pill.alert{background:#f97316;border-color:#fdba74;animation:poPulse 1.8s infinite}
@keyframes poPulse{0%{box-shadow:0 0 0 0 rgba(249,115,22,.55)}70%{box-shadow:0 0 0 12px rgba(249,115,22,0)}100%{box-shadow:0 0 0 0 rgba(249,115,22,0)}}
.po-card{background:#fff!important;border-radius:16px!important;border-top:0!important}
.po-card .ic{display:flex;width:40px;height:40px;border-radius:12px;align-items:center;justify-content:center;font-size:20px;opacity:1!important;top:14px!important;right:14px!important;background:#f1f5f9}
.po-card.c-blue .ic{background:#dbeafe}.po-card.c-green .ic{background:#dcfce7}.po-card.hot .ic{background:#ffedd5}.po-card.red .ic{background:#fee2e2}
.po-card .n{font-size:34px!important}
/* table rows */
main table{border-radius:14px!important;box-shadow:0 4px 16px rgba(31,56,100,.08)!important}
main table th{background:linear-gradient(90deg,#16294d,#2b4f93)!important}
tr.r-review td:first-child{box-shadow:inset 5px 0 0 #f97316}tr.r-bad td:first-child{box-shadow:inset 5px 0 0 #ef4444}tr.r-done td:first-child{box-shadow:inset 5px 0 0 #22c55e}tr.r-wait td:first-child{box-shadow:inset 5px 0 0 #3b82f6}tr.r-run td:first-child{box-shadow:inset 5px 0 0 #a5b4fc}
tr.r-review td{background:#fffaf5!important}tr.r-bad td{background:#fff7f7!important}
.tag::before{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:currentColor;margin-right:6px;vertical-align:1px}
.po-bar{height:5px;border-radius:99px;background:#e5e9f2;margin-top:8px;min-width:90px;overflow:hidden}.po-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#2563eb,#7c3aed)}
.po-bar.ok i{background:linear-gradient(90deg,#16a34a,#4ade80)}

/* ---- floating dashboard button ---- */
.po-fab{position:fixed;right:22px;bottom:22px;z-index:50;display:flex;align-items:center;gap:8px;color:#fff!important;text-decoration:none!important;font:700 14px 'Segoe UI',Arial;padding:13px 20px;border-radius:999px;background:linear-gradient(135deg,#1f3864,#7c3aed);box-shadow:0 8px 24px rgba(31,56,100,.35);transition:.15s}
.po-fab:hover{transform:translateY(-3px);filter:brightness(1.12)}
@media(max-width:600px){.po-fab{right:14px;bottom:14px;padding:12px 16px}}
</style>
"""

NAV_CLIENT = "<div class='po-nav'><b>AI Product Owner</b><a href='/client/'>&#127968; Dashboard</a><a href='/client/po-intake'>+ New brief</a><a href='/'>Home</a></div>"
NAV_PM = "<div class='po-nav'><b>AI Product Owner &middot; Product Manager</b><a href='/pm/po-dashboard'>&#127968; Dashboard</a><a href='/'>Home</a><a href='/logout'>Log out</a></div>"

# ---- shared: status -> css class / stepper
JS_COMMON = r"""
<script>
var PO={cls:function(s){
 if(/FAILED|ERROR|REJECTED|BLOCKED/.test(s))return 's-bad';
 if(/WAITING|READY_FOR_REVIEW|PENDING_APPROVAL|TRANSCRIPT_REVIEW|PARTIALLY/.test(s))return 's-wait';
 if(/PUBLISHED$/.test(s)&&!/PARTIALLY/.test(s))return 's-ok';
 if(/APPROVED$/.test(s))return 's-ok';
 if(/^[A-Z_]+$/.test(s))return 's-run';return 's-end';}};
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.po-nav a').forEach(function(a){if(a.getAttribute('href')&&a.pathname===location.pathname)a.classList.add('act');});var P=location.pathname,tg=null;if(P.indexOf('/pm/')===0)tg=['/pm/po-dashboard','Dashboard'];else if(P.indexOf('/client/')===0)tg=['/client/','Dashboard'];
if(tg&&P!==tg[0]){var fb=document.createElement('a');fb.className='po-fab';fb.href=tg[0];fb.innerHTML='&#127968; '+tg[1];document.body.appendChild(fb);}
document.querySelectorAll('.tag').forEach(function(t){t.classList.add(PO.cls(t.textContent.trim()));});});
</script>
"""

JS_CLIENT = r"""
<script>
(function(){
var KEY='po_projects';
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
function save(o){try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
function remember(pid,t,name){if(!pid||!t)return;var o=load();o[pid]={pid:pid,t:t,name:name||(o[pid]&&o[pid].name)||pid,ts:(o[pid]&&o[pid].ts)||Date.now()};save(o);}
document.addEventListener('DOMContentLoaded',function(){
 var q=new URLSearchParams(location.search);
 if(q.get('pid')&&q.get('t')){var nm=document.querySelector('.box b');remember(q.get('pid'),q.get('t'),nm&&/status/.test(document.title)?nm.textContent:null);}
 document.querySelectorAll('a[href*="po-status?pid="]').forEach(function(a){var u=new URL(a.href,location.href);remember(u.searchParams.get('pid'),u.searchParams.get('t'));});
 // ---- status page: stepper + auto refresh
 if(/Project status/.test(document.title)){
  var tag=document.querySelector('.tag');if(!tag)return;var st=tag.textContent.trim();
  var steps=['Submitted','Analysis','Questions','Documents','Validation','Review','Backlog','Jira'];
  var map={SUBMITTED:0,TRANSCRIPT_REVIEW:0,TRANSCRIPTION_FAILED:0,INPUT_REJECTED:0,ANALYZING:1,ANALYSIS_FAILED:1,CLARIFICATION_RECEIVED:1,WAITING_CLARIFICATION:2,REQUIREMENTS_READY:3,GENERATING:3,GENERATION_FAILED:3,VALIDATING:4,REVISING:4,READY_FOR_REVIEW:5,APPROVED:6,BACKLOG_GENERATING:6,BACKLOG_PENDING_APPROVAL:6,BACKLOG_FAILED:6,BACKLOG_APPROVED:7,PUBLISHING:7,PARTIALLY_PUBLISHED:7,PUBLISH_FAILED:7,PUBLISHED:8};
  var human={WAITING_CLARIFICATION:1,READY_FOR_REVIEW:1,BACKLOG_PENDING_APPROVAL:1,TRANSCRIPT_REVIEW:1};
  var bad=/FAILED|ERROR|REJECTED/.test(st);var cur=(st in map)?map[st]:1;
  var txt={SUBMITTED:'Your brief was received.',ANALYZING:'The AI is analysing your brief...',WAITING_CLARIFICATION:'Waiting for YOUR answers - click "Answer the clarification questions" below.',CLARIFICATION_RECEIVED:'Thanks! Re-analysing with your answers...',REQUIREMENTS_READY:'Requirements are ready. Writing the documents...',GENERATING:'Writing the SRS/SDD and diagrams...',VALIDATING:'Checking the draft for gaps and contradictions...',REVISING:'Fixing issues found by the checks...',READY_FOR_REVIEW:'Draft ready - waiting for the Product Manager to review it.',APPROVED:'Approved. Creating the backlog...',BACKLOG_GENERATING:'Creating the backlog...',BACKLOG_PENDING_APPROVAL:'Backlog ready - waiting for the Product Manager.',BACKLOG_APPROVED:'Backlog approved. Publishing to Jira...',PUBLISHING:'Publishing to Jira...',PUBLISHED:'Done! All items were created in Jira.',PARTIALLY_PUBLISHED:'Some Jira items failed - the Product Manager can retry.',REJECTED:'The project was stopped by the reviewer.',TRANSCRIPT_REVIEW:'Please review your voice transcript.'};
  var h='<div class="po-steps">';
  steps.forEach(function(s,i){var c=i<cur?'done':(i===cur?(bad?'bad':(human[st]?'hum':'cur')):'');if(cur>=8)c='done';h+='<div class="po-step '+c+'"><i>'+(c==='done'?'&#10003;':(i+1))+'</i>'+s+'</div>';});
  h+='</div><div class="po-now '+(bad?'bad':(st==='PUBLISHED'?'ok':(human[st]?'hum':'')))+'"><b>Now:</b> '+(txt[st]||st)+'</div>';
  var main=document.querySelector('main');var first=main.querySelector('.box');if(first)first.insertAdjacentHTML('afterend',h);
  var running=!bad&&!human[st]&&!/PUBLISHED$|REJECTED|INPUT_REJECTED/.test(st);
  if(running)setTimeout(function(){location.reload()},10000);
 }
 // ---- client home: my projects
 var box=document.getElementById('po-mine');
 if(box){var o=load();var list=Object.values(o).sort(function(a,b){return b.ts-a.ts});
  if(!list.length){box.innerHTML='<p class="m">No projects yet. Submit your first brief.</p>';return;}
  box.innerHTML='';
  list.forEach(function(p){var row=document.createElement('div');row.className='po-row';row.innerHTML='<div><b>'+p.name+'</b><br><span class="m">'+p.pid+'</span></div><div class="st">checking...</div>';box.appendChild(row);
   fetch('/client/po-status?pid='+encodeURIComponent(p.pid)+'&t='+encodeURIComponent(p.t)).then(function(r){return r.text()}).then(function(html){
    var d=new DOMParser().parseFromString(html,'text/html');var t=d.querySelector('.tag');var b=d.querySelector('.box b');
    var s=t?t.textContent.trim():'unavailable';if(b&&p.name===p.pid){row.querySelector('b').textContent=b.textContent;}
    var act=s==='WAITING_CLARIFICATION'?' <a class="btn" style="padding:6px 12px!important" href="/client/po-clarify?pid='+encodeURIComponent(p.pid)+'&t='+encodeURIComponent(p.t)+'">Answer questions</a>':'';
    row.querySelector('.st').innerHTML='<span class="tag '+PO.cls(s)+'">'+s+'</span>'+act+' <a href="/client/po-status?pid='+encodeURIComponent(p.pid)+'&t='+encodeURIComponent(p.t)+'">details</a>';
   }).catch(function(){row.querySelector('.st').textContent='unavailable';});});
 }
});})();
</script>
"""

JS_PM = r"""
<script>
document.addEventListener('DOMContentLoaded',function(){
 if(!/Reviewer dashboard/.test(document.title))return;
 var tbl=document.querySelector('main table');if(!tbl)return;
 var rows=[].slice.call(tbl.querySelectorAll('tr')).slice(1);
 var st=rows.map(function(r){var t=r.querySelector('.tag');return t?t.textContent.trim():''});
 function n(re){return st.filter(function(s){return re.test(s)}).length}
 var RUN=/^(SUBMITTED|ANALYZING|CLARIFICATION_RECEIVED|REQUIREMENTS_READY|GENERATING|VALIDATING|REVISING|APPROVED|BACKLOG_GENERATING|BACKLOG_APPROVED|PUBLISHING)$/;
 var F={all:/./,review:/READY_FOR_REVIEW|BACKLOG_PENDING_APPROVAL/,wait:/WAITING_CLARIFICATION|TRANSCRIPT_REVIEW/,run:RUN,done:/^PUBLISHED$/,bad:/FAILED|ERROR|PARTIALLY|REJECTED/};
 var cards=[['all','Projects',rows.length,'c-gray','&#128193;'],['review','Needs your review',n(F.review),'hot','&#9998;'],['wait','Waiting for client',n(F.wait),'c-blue','&#8987;'],
  ['run','In progress',n(F.run),'c-blue','&#9881;'],['done','Published to Jira',n(F.done),'c-green','&#10003;'],['bad','Failed / retry',n(F.bad),n(F.bad)?'red':'c-gray','&#9888;']];
 var h='<p class="po-meta">Auto-refreshes every 20 s &middot; click a card to filter</p><div class="po-cards">'+cards.map(function(c){return '<div class="po-card click '+c[3]+(c[2]&&c[0]==='review'?' hot':'')+'" data-f="'+c[0]+'"><span class="ic">'+c[4]+'</span><div class="n">'+c[2]+'</div><div class="l">'+c[1]+'</div></div>'}).join('')+'</div>'
  +'<div class="po-toolbar"><button type="button" class="po-chip on" data-f="all">All</button><button type="button" class="po-chip" data-f="review">To review</button><button type="button" class="po-chip" data-f="wait">Waiting</button><button type="button" class="po-chip" data-f="run">In progress</button><button type="button" class="po-chip" data-f="done">Published</button><button type="button" class="po-chip" data-f="bad">Failed</button><input class="po-filter" placeholder="Search name, id or status..." id="pf"></div>';
 var hot=n(F.review),bad=n(F.bad);var hr=new Date().getHours();var greet=hr<12?'Good morning':(hr<18?'Good afternoon':'Good evening');
 var banner='<div class="po-banner"><div><h2>'+greet+', Product Manager</h2><p>'+(hot?hot+' item(s) are waiting for your decision.':'Nothing is waiting for you right now.')+(bad?' '+bad+' failed - check them.':'')+'</p></div><div style="display:flex;gap:10px;flex-wrap:wrap">'+(hot?'<span class="pill alert" data-f="review">&#9998; Review now ('+hot+')</span>':'')+(bad?'<span class="pill" data-f="bad">&#9888; Failed ('+bad+')</span>':'')+'<span class="pill" onclick="location.reload()">&#8635; Refresh</span></div></div>';
 tbl.insertAdjacentHTML('beforebegin',banner+h);
 var STEP={SUBMITTED:1,TRANSCRIPT_REVIEW:1,ANALYZING:2,CLARIFICATION_RECEIVED:2,WAITING_CLARIFICATION:3,REQUIREMENTS_READY:4,GENERATING:4,VALIDATING:5,REVISING:5,READY_FOR_REVIEW:6,APPROVED:7,BACKLOG_GENERATING:7,BACKLOG_PENDING_APPROVAL:8,BACKLOG_APPROVED:9,PUBLISHING:9,PARTIALLY_PUBLISHED:9,PUBLISHED:10};
 rows.forEach(function(r,i){var s=st[i];r.classList.add(F.review.test(s)?'r-review':F.bad.test(s)?'r-bad':F.done.test(s)?'r-done':F.wait.test(s)?'r-wait':'r-run');
  var t=r.querySelector('.tag');if(t&&t.parentNode&&!t.parentNode.querySelector('.po-bar')){var p=Math.round(((STEP[s]||2)/10)*100);t.insertAdjacentHTML('afterend','<div class="po-bar'+(s==='PUBLISHED'?' ok':'')+'"><i style="width:'+p+'%"></i></div>');}});
 var empty=document.createElement('div');empty.className='po-empty';empty.style.display='none';empty.textContent='No projects match this filter.';tbl.insertAdjacentElement('afterend',empty);
 var cur='all',f=document.getElementById('pf');
 function apply(){var q=(f.value||'').toLowerCase(),shown=0;rows.forEach(function(r,i){var ok=F[cur].test(st[i])&&r.textContent.toLowerCase().indexOf(q)>-1;r.style.display=ok?'':'none';if(ok)shown++});empty.style.display=shown?'none':'block';
  document.querySelectorAll('.po-chip').forEach(function(c){c.classList.toggle('on',c.getAttribute('data-f')===cur)});try{sessionStorage.setItem('po_pm_f',cur)}catch(e){}}
 document.querySelectorAll('[data-f]').forEach(function(el){el.addEventListener('click',function(){cur=el.getAttribute('data-f');apply()})});
 f.oninput=apply;
 try{var sv=sessionStorage.getItem('po_pm_f');if(sv&&F[sv])cur=sv}catch(e){}
 apply();
 
 setTimeout(function(){if(!f.value)location.reload()},20000);
});
</script>
"""