const assert=require('node:assert/strict'),fs=require('node:fs'),n=require('./notebook-browser.js');
const base=()=>structuredClone(n.example);let checks=0;
function check(fn){fn();checks++;}
check(()=>assert.equal(n.validate(base()).observations.length,2));
for(const mutate of [d=>d.mode='unknown',d=>d.edition='2026-02-30',d=>d.edition='0000-01-01',d=>d.extra=1,d=>d.observations[0].attempt=true,d=>d.observations[0].attempt=0,d=>d.observations[1].attempt=1,d=>d.observations[0].stated='x'.repeat(301),d=>d.reflection='x'.repeat(801),d=>d.reflection='\0',d=>delete d.observations[0].unresolved])check(()=>{const d=base();mutate(d);assert.throws(()=>n.validate(d));});
check(()=>{const d=base();d.edition='2028-02-29';n.validate(d);});
check(()=>{const d=base();d.reflection='😀'.repeat(800);n.validate(d);});
check(()=>{const d=base();d.observations[0].stated='<script>alert("x")</script>';const out=n.render(d);assert(!out.includes('<script>'));assert(out.includes('&lt;script&gt;'));});
check(()=>{const out=n.render(base());for(const t of ['<script','<img','<iframe','<form','<link','href='])assert(!out.includes(t));});
check(()=>{const d=base();d.observations=[];assert(n.render(d).includes('No observations recorded.'));});
check(()=>{const page=fs.readFileSync('index.html','utf8');assert(page.includes('sandbox=""'));assert(!/fetch\(|XMLHttpRequest|sendBeacon/.test(page));assert(page.includes('https://brellick.com/how-to-play'));});
console.log('PASS: '+checks+' browser-module cases, including Unicode, boundaries, escaping and inert export.');
