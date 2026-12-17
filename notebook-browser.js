(function(root){
 'use strict';
 const keys=(x,k)=>x&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).sort().join('|')===k.slice().sort().join('|');
 const text=(x,n)=>{if(typeof x!=='string'||Array.from(x).length>n||x.includes('\0'))throw Error('Text has the wrong type, exceeds its limit, or contains NUL.');};
 function validate(d){
  if(!keys(d,['edition','mode','observations','reflection']))throw Error('Expected exactly edition, mode, observations and reflection.');
  text(d.edition,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(d.edition)||d.edition.startsWith('0000')||!Number.isFinite(Date.parse(d.edition+'T00:00:00Z'))||new Date(d.edition+'T00:00:00Z').toISOString().slice(0,10)!==d.edition)throw Error('Use a valid YYYY-MM-DD calendar label.');
  if(!['daily','practice'].includes(d.mode))throw Error('Mode must be daily or practice.');
  if(!Array.isArray(d.observations)||d.observations.length>6)throw Error('Provide at most six rows.');
  let previous=0;
  for(const r of d.observations){
   if(!keys(r,['attempt','stated','inferred','unresolved']))throw Error('Row keys must be attempt, stated, inferred and unresolved.');
   if(!Number.isInteger(r.attempt)||r.attempt<=previous||r.attempt>6)throw Error('Use distinct increasing integer attempt labels from1to6.');
   previous=r.attempt;for(const f of ['stated','inferred','unresolved'])text(r[f],300);
  }
  text(d.reflection,800);return d;
 }
 const escape=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])).replace(/\n/g,'<br>');
 function render(d){validate(d);const rows=d.observations.map(r=>'<tr><th scope="row">'+r.attempt+'</th>'+['stated','inferred','unresolved'].map(k=>'<td>'+escape(r[k])+'</td>').join('')+'</tr>').join('')||'<tr><td colspan="4">No observations recorded.</td></tr>';
  return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Local evidence notebook</title><style>body{font:17px/1.5 system-ui;max-width:1000px;margin:2rem auto;padding:0 1rem}table{border-collapse:collapse;width:100%;table-layout:fixed}td,th{border:1px solid #789;padding:.7rem;vertical-align:top;overflow-wrap:anywhere}th:first-child{width:4rem}@media print{body{font-size:11pt}tr{break-inside:avoid}}</style><h1>Local evidence notebook</h1><p>Completed notes may contain spoilers. Review before sharing.</p><p>Edition label: '+escape(d.edition)+' | Mode: '+escape(d.mode)+'</p><table><thead><tr><th>Attempt</th><th>Stated</th><th>Inferred</th><th>Unresolved</th></tr></thead><tbody>'+rows+'</tbody></table><h2>Reflection</h2><p>'+escape(d.reflection)+'</p><footer>This exported file makes no network requests and does not read or change a game.</footer></html>';
 }
 const example={edition:'2026-01-01',mode:'practice',observations:[{attempt:1,stated:'Fictional example: a player changed schools.',inferred:'A possible reason was playing time; that is an assumption.',unresolved:'Position and draft round were not supplied.'},{attempt:3,stated:'No additional fictional observation is supplied here.',inferred:'An omitted fact is not automatically a negative fact.',unresolved:'Keep the unresolved fields open.'}],reflection:'Invented teaching data, not a real edition or player. Attempt two was omitted rather than fabricated.'};
 const api={validate,render,example};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.NotebookBrowser=api;
})(typeof globalThis!=='undefined'?globalThis:this);
