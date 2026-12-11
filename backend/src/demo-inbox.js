'use strict';

/**
 * Demo inbox (demo mode only). Instead of sending, form emails are kept in memory and
 * shown at /demo-inbox exactly as the founders would receive them. Nothing leaves the
 * computer, and everything is forgotten when the server stops.
 */

const path = require('path');
const express = require('express');
const config = require('./config');

// Payment screenshots are kept too, so the demo inbox holds a limited number of emails.
const MAX_EMAILS = 40;
const emails = [];
let nextId = 1;

function record(entry) {
  emails.unshift({ id: nextId++, time: new Date().toISOString(), ...entry });
  emails.length = Math.min(emails.length, MAX_EMAILS);
}

const router = express.Router();

router.get('/emails', (req, res) => res.json(emails));
router.delete('/emails', (req, res) => {
  emails.length = 0;
  res.json({ ok: true });
});
router.get('/logo.png', (req, res) => res.sendFile(path.join(__dirname, '..', 'assets', 'email-logo.png')));
const escHtml = (v) => String(v).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

router.get('/', (req, res) => {
  const live = Boolean(config.smtp.host);
  const mode = live
    ? `<span class="demo live" id="mode">Demo mode · each email is also sent to ${escHtml(config.mailTo)}</span>`
    : '<span class="demo" id="mode">Demo mode · emails are shown here only, not sent</span>';
  res.type('html').send(
    PAGE.replace('<span class="who" id="who"></span>', `<span class="who" id="who">${escHtml(config.mailTo)}</span>`)
      .replace('<span class="demo" id="mode"></span>', mode)
  );
});

const PAGE = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Demo inbox — Gysta website forms</title>
<style>
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;font:14px/1.45 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#1f2937;background:#f3f4f6;display:flex;flex-direction:column}
.top{display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:12px 20px;background:#fff;border-bottom:1px solid #e5e7eb}
.top b{font-size:16px}.who{color:#6b7280}
.demo{font-size:12px;color:#92400e;background:#fef3c7;border:1px solid #fde68a;padding:4px 10px;border-radius:999px}
.demo.live{color:#065f46;background:#d1fae5;border-color:#a7f3d0}
.dl-sent{color:#047857;font-weight:700}.dl-failed{color:#b91c1c;font-weight:700}.dl-demo{color:#6b7280}
.actions{margin-left:auto;display:flex;gap:8px}
.actions a,.actions button{font:600 13px/1 inherit;font-family:inherit;padding:8px 12px;border-radius:8px;border:1px solid #d1d5db;background:#fff;color:#111827;cursor:pointer;text-decoration:none}
.actions a.primary{background:#0A1628;border-color:#0A1628;color:#fff}
.wrap{flex:1;display:grid;grid-template-columns:380px 1fr;min-height:0}
.list{background:#fff;border-right:1px solid #e5e7eb;overflow:auto}
.list h3{margin:0;padding:14px 18px 8px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#6b7280}
.item{padding:13px 18px 13px 22px;border-top:1px solid #f1f5f9;cursor:pointer;position:relative}
.item.unread::before{content:"";position:absolute;left:9px;top:20px;width:7px;height:7px;border-radius:50%;background:#2563eb}
.item:hover{background:#f9fafb}.item.on{background:#eef2ff}
.f{display:flex;justify-content:space-between;gap:8px;font-weight:700}.t{color:#6b7280;font-weight:400;font-size:12px;white-space:nowrap}
.s{margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#374151}
.tag{display:inline-block;margin-top:6px;font-size:11px;font-weight:700;padding:2px 8px;border-radius:4px}
.tag.contact{background:#d1fae5;color:#065f46}.tag.campaign{background:#fef3c7;color:#92400e}.tag.payment{background:#dbeafe;color:#1e40af}
.att a{color:#1d4ed8;font-weight:600}
.view{display:flex;flex-direction:column;min-height:0}
.hdr{background:#fff;padding:16px 22px;border-bottom:1px solid #e5e7eb}
.subj{font-size:18px;font-weight:700;margin-bottom:10px}
.hdr table{border-collapse:collapse;font-size:13px}.hdr td{padding:2px 12px 2px 0;vertical-align:top}.hdr td:first-child{color:#6b7280;width:72px}
iframe{flex:1;border:0;width:100%;background:#eef1f6}
.empty{padding:40px;color:#6b7280;max-width:520px}
.empty b{color:#111827}
@media (max-width:800px){.wrap{grid-template-columns:1fr;grid-template-rows:auto 1fr}.list{max-height:40vh;border-right:0;border-bottom:1px solid #e5e7eb}}
</style></head><body>
<div class="top"><b>Inbox</b><span class="who" id="who"></span>
<span class="demo" id="mode"></span>
<div class="actions"><a class="primary" href="/contact.html" target="_blank">Open Contact Us form</a><a href="/campaigns.html#campaign-enquiry" target="_blank">Open Acquire Campaign form</a><a href="/payments.html" target="_blank">Open payment page</a><button id="clear" type="button">Clear inbox</button></div></div>
<div class="wrap"><div class="list" id="list"></div><div class="view" id="view"></div></div>
<script>
var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
var mails=[], selected=null, seen={};
try{seen=JSON.parse(sessionStorage.getItem('gysta-demo-seen')||'{}');}catch(e){}
function saveSeen(){try{sessionStorage.setItem('gysta-demo-seen',JSON.stringify(seen));}catch(e){}}
function nameOf(a){var m=String(a).match(/^"?([^"<]*)"?\\s*</);return m?m[1].trim():a;}
function timeOf(iso){return new Date(iso).toLocaleString('en-IN',{timeZone:'Asia/Kolkata',hour:'numeric',minute:'2-digit',day:'numeric',month:'short'});}
function renderList(){
  var list=document.getElementById('list');
  list.innerHTML='<h3>Messages ('+mails.length+')</h3>'+mails.map(function(m){
    return '<div class="item'+(seen[m.id]?'':' unread')+(m.id===selected?' on':'')+'" data-id="'+m.id+'"><div class="f"><span>'+esc(nameOf(m.from))+'</span><span class="t">'+esc(timeOf(m.time))+'</span></div>'+
      '<div class="s">'+esc(m.subject)+'</div><span class="tag '+m.form+'">'+esc(m.tag)+'</span></div>';}).join('');
  Array.prototype.forEach.call(list.querySelectorAll('.item'),function(el){el.onclick=function(){show(+el.getAttribute('data-id'));};});
}
function emptyView(){
  document.getElementById('view').innerHTML='<div class="empty">'+(mails.length?'Select a message.':'<b>No messages yet.</b><br><br>Fill in the Contact Us or Acquire Campaign form on the website and press send. The email the founders would receive appears here within a few seconds.')+'</div>';
}
function deliveryHtml(d){
  if(!d) return '';
  if(d.status==='sent') return '<span class="dl-sent">&#10003; Also sent to '+esc(d.to)+'</span>';
  if(d.status==='failed') return '<span class="dl-failed">&#10007; Not delivered: '+esc(d.error)+'</span>';
  return '<span class="dl-demo">Shown here only (real sending is off)</span>';
}
function show(id){
  var m=mails.filter(function(x){return x.id===id;})[0]; if(!m) return;
  selected=id; seen[id]=1; saveSeen(); renderList();
  document.getElementById('view').innerHTML='<div class="hdr"><div class="subj">'+esc(m.subject)+'</div><table>'+
    '<tr><td>From</td><td>'+esc(m.from)+'</td></tr><tr><td>Reply-To</td><td><b>'+esc(m.replyTo)+'</b></td></tr><tr><td>To</td><td>'+esc(m.to)+'</td></tr>'+
    '<tr><td>Received</td><td>'+esc(timeOf(m.time))+' IST</td></tr><tr><td>Delivery</td><td>'+deliveryHtml(m.delivery)+'</td></tr>'+
    ((m.attachments||[]).length?'<tr><td>Attached</td><td class="att">'+m.attachments.map(function(a){return '<a download="'+esc(a.filename)+'" href="'+a.href+'">'+esc(a.filename)+'</a> ('+esc(a.size)+')';}).join(', ')+'</td></tr>':'')+
    '</table></div><iframe id="body" title="Email"></iframe>';
  document.getElementById('body').srcdoc=m.html;
}
function load(){
  fetch('/demo-inbox/emails').then(function(r){return r.json();}).then(function(data){
    var changed=data.length!==mails.length||(data[0]&&mails[0]&&data[0].id!==mails[0].id);
    mails=data;
    if(changed||!document.querySelector('.item')) renderList();
    if(selected===null||!mails.some(function(m){return m.id===selected;})){ selected=null; emptyView(); }
  }).catch(function(){});
}
document.getElementById('clear').onclick=function(){fetch('/demo-inbox/emails',{method:'DELETE'}).then(function(){mails=[];selected=null;renderList();emptyView();});};
load(); setInterval(load,2500);
</script></body></html>`;

module.exports = { router, record };
