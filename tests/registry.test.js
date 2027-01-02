// Standalone DOM contract tests, no network.
'use strict';
const fs = require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../sites/blockchainapi.one/hashburst/index.php'),'utf8');
const start=html.lastIndexOf('(function () {',html.indexOf("const panel = document.getElementById('tep-directory')"));
const end=html.indexOf('async function loadTEPDetail()',start);
assert.ok(start>0 && end>start);
const script=html.slice(start,end);
class Item{
  constructor(){this.items=[];this.textContent='';this.classList={contains:()=>true}}
  append(...xs){for(const x of xs)this.items.push(...(x.fragment?x.items:[x]))}
  replaceChildren(...xs){this.items=[];this.append(...xs)}
}
const label=new Item(),note=new Item(),counts=new Item(),rows=new Item(),tab=new Item();
const panel={querySelector:q=>({'[data-state]':label,'[data-note]':note,'[data-counts]':counts,'[data-rows]':rows}[q])};
let expiry,refresh,mode='ok';
const fake={
  document:{getElementById:id=>id==='tep-directory'?panel:tab,createElement:()=>new Item(),createDocumentFragment:()=>Object.assign(new Item(),{fragment:true}),addEventListener(){}},
  MutationObserver:class {observe(){}},AbortSignal:{timeout(){return null}},
  setInterval:fn=>{refresh=fn},setTimeout:fn=>{expiry=fn;return 1},clearTimeout(){},
  fetch:async(url,params)=>{
    assert.equal(url,'/api/hashburst/tep/registry');assert.equal(params.credentials,'omit');
    const ts=Math.floor(Date.now()/1000)-(mode==='stale'?31:0),len=mode==='grow'?12:5;
    const source=mode==='test'?'tep_ledger_test':mode==='static'?'static':'tep_ledger_live';
    return {ok:mode!=='fail',json:async()=>({dns_source:source,observed_at:ts,expires_at:ts+30,registered:len,confirmed:mode==='count'?3:2,
      checkpoint_id:'a'.repeat(64),network_id:mode==='foreign'?'b'.repeat(64):'e7e05608618c0825af3ab3f92b329d6fce0c083d2c39825025467439f36ff12e',
      genesis_id:mode==='wrongGenesis'?'c'.repeat(64):'d92f2415c63da988bd8f721e82b9b82c98bdcbcfdaeb6aa4c2090f22408262e7',
      finalized_count:mode==='zero'?0:42,validator_set_version:mode==='rotation'?3:1,members:Array.from({length:len},(_,i)=>({address:(mode==='duplicate'?1:i+1).toString(16).padStart(64,'0'),confirmed:i<2}))})};
  }};
vm.runInNewContext(script,fake);
(async()=>{
  for(mode of ['ok','grow','foreign','wrongGenesis','zero','rotation','duplicate','fail','stale','count','test','static','ok']){
    await refresh();
    assert.equal(rows.items.length,['ok','rotation'].includes(mode)?5:mode==='grow'?12:0);
    if(rows.items.length)assert.equal(rows.items.filter(e=>e.items[1].textContent==='Confirmed').length,2);
  }
  expiry();assert.equal(rows.items.length,0);
  console.log('WEB JS DOM simulated. Dynamic 5 to 12, stale, duplicate, inconsistent, error, test, static, expiry and recovery PASS');
})().catch(err=>{console.error(err);process.exitCode=1;});
