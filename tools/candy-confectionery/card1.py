"""Candy and confectionery card 1: Layered Formulas & Costing. A BOM tree on the left (assortment, truffle, shell and
ganache with its three inputs) and the scaled quantities and cost on the right, inside the app shell.
Start: the tree at the 100.0 kg base, quantities only, no cost. The scale field is prefilled with 300.0 kg and read
only; the reader only clicks the button beside it. Walkthrough: open the ganache (its own BOM), Scale batch (every
quantity triples and the cost shows), Raise chocolate price ($9.20 to $10.20 per kg), Save as v5 (v4 stays on file).
Weights are held in tenths of a kg and money in cents, so every sum is exact. Numbers are asserted in numbers_check.py."""
SUMMARY = 'Layered Formulas and Costing (a truffle assortment BOM with the ganache as its own BOM, scaled from 100.0 to 300.0 kg with the cost rolled up, the chocolate price raised, then saved as a new version)'
ARIA = 'Interactive product screen: open the ganache BOM inside the Valentine’s Truffle Assortment, scale the batch to 300.0 kg for a cost of $2,397.00, raise the chocolate price to $10.20 per kg for $2,622.00, then save the BOM as v5'
STEPS = 4
STUDIO = dict(lede='A typical layered BOM with costing, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a coating layer', 'Show cost per piece', 'Alert on a price jump', 'Add a sample size'],
              built_on='Items, BOMs, prices and versions', change='Layers, fields and cost rules')
# storyboard: screen where the target sits, module, target type, position (the variety test reads this)
STORY = [('BOM tree', 'pro', 'tree row', 'center left'), ('BOM tree', 'pro', 'field button', 'top'),
         ('Batch cost', 'pro', 'price link', 'right'), ('Batch cost', 'pro', 'primary button', 'bottom right')]

CSS = (
 '.bw{display:grid;grid-template-columns:1fr 206px;gap:10px}.bw>.cd{display:flex;flex-direction:column}'
 '.tr{display:grid;grid-template-columns:1fr 66px 70px;align-items:center;min-height:29px;padding:0 11px;border-top:1px solid #F0F0F1;gap:6px;font-size:10px;white-space:nowrap}.tr.h{min-height:23px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:500;border-top:0}'
 '.tr>span:nth-child(n+2){text-align:right;font-family:var(--mn)}.tr .nmc{display:flex;align-items:center;gap:5px;overflow:hidden}.tr .cv{width:12px;height:12px;flex:none;display:grid;place-items:center;color:#52525B;transition:transform .25s}.tr.op .cv{transform:rotate(90deg)}.tr .lf{width:12px;flex:none}'
 '.tr .bm{font-size:7.8px;font-weight:600;color:#1E3A8A;background:#E8EEFC;border-radius:3px;padding:1px 4px;font-family:var(--mn)}.tr.l0{font-weight:600}.tr.l1{font-weight:500}'
 'button.tr{width:100%;border-left:0;border-right:0;border-bottom:0;background:#fff;text-align:left;cursor:pointer;font:inherit;font-size:10px;color:#18181B;transition:background-color .2s}button.tr:hover,button.tr.fakehover{background:#F4F4F5}button.tr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.tr.new,.sec.new,.row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.tr .q.up,.cl .up{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.cp .sec{padding:7px 11px 8px;border-top:1px solid #F0F0F1}.cp .sec:first-of-type{border-top:0}.cp .sh{font-size:8.8px;font-weight:600;color:#71717A;margin-bottom:3px;display:flex;justify-content:space-between}'
 '.cl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.7;white-space:nowrap}.cl span:last-child{font-family:var(--mn)}.cl.tot{font-weight:600;border-top:1px dashed #E4E4E7;margin-top:3px;padding-top:3px}.cl.tot span:last-child{font-size:11px}'
 '.ly{display:flex;align-items:center;gap:7px;font-size:9.8px;line-height:1.9;white-space:nowrap}.ly i{width:7px;height:7px;border-radius:2px;background:#D4D4D8;flex:none}.ly .bm{margin-left:auto;font-family:var(--mn);font-size:8.6px;color:#52525B}'
 '.hl{color:#A1A1AA;font-size:9.2px;line-height:1.5;white-space:normal}'
 '.lk{display:flex;width:100%;justify-content:space-between;align-items:center;margin-top:5px;height:28px;padding:0 9px;border:1px solid #18181B;border-radius:6px;background:#fff;font-size:9.6px;font-weight:500;cursor:pointer;transition:background-color .2s}.lk:hover,.lk.fakehover{background:#F4F4F5}.lk:focus-visible{outline:2px solid #18181B;outline-offset:1px}.lk span:last-child{font-family:var(--mn)}'
 '.cp .sv{margin-top:auto;padding:8px 11px;border-top:1px solid #F0F0F1}.cp .sv .bt{width:100%;height:30px;font-size:10.2px}'
 '.vr .row,.us .row{grid-template-columns:84px 1fr 120px;font-size:9.8px;min-height:28px;white-space:nowrap}.vr .row>span:last-child,.us .row>span:last-child{text-align:right;color:#71717A}'
 '.ptop{display:flex;justify-content:space-between;align-items:baseline;font-size:10.4px;padding:0 2px}.ptop b{font-family:var(--mn);font-size:15px}.ptop small{color:#71717A;font-size:9.6px}'
 '.shot.ph .tr{grid-template-columns:1fr 70px;min-height:22px;padding:0 9px;font-size:10.4px}.shot.ph .tr>span:nth-child(3){display:none}.shot.ph .tr.c>span:nth-child(2){display:none}.shot.ph .tr.c>span:nth-child(3){display:block}.shot.ph button.tr{min-height:40px}'
 '.shot.ph .lk{height:40px;font-size:10.8px}.shot.ph .bt.big{width:100%;height:40px;font-size:11px}.shot.ph .vr .row{grid-template-columns:52px 1fr;min-height:26px;font-size:10.2px}.shot.ph .vr .row>span:last-child{display:none}'
 '.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .tr,.pg .ct,.pg .sec,.pg .row,.pg .ptop,.pg .xw,.pg .sv';
var SHELL=450,GAN=550,BASE=1000,GN=[['Cream',200,310],['Dark chocolate',300,920],['Flavor',50,940]];
var S;
function kg(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' kg';}
function c(v){return m2(v/100);}
function cp(){return S.cp;}
function pr(i){return i===1?cp():GN[i][2];}
function q(t){return t*S.k;}
function gl(i){return q(GN[i][1])*pr(i)/10;}
function gan(){return gl(0)+gl(1)+gl(2);}
function shell(){return q(SHELL)*cp()/10;}
function batch(){return shell()+gan();}
function perkg(){return Math.round(batch()*10/q(BASE));}
function chocKg(){return q(SHELL)+q(GN[1][1]);}
var CV='<span class="cv"><svg width="9" height="9" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M3.5 2l3 3-3 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>';
function tr(o){var pad='padding-left:'+(11+o.l*15)+'px',inner='<span class="nmc">'+(o.btn||o.open?CV:'<span class="lf"></span>')+'<span>'+o.n+'</span>'+(o.bm?'<span class="bm">'+o.bm+'</span>':'')+'</span><span class="q'+(S.k>1?' up':'')+'">'+kg(q(o.q))+'</span><span'+(o.id?' id="'+o.id+'"':'')+'>'+(S.k>1&&o.v!==undefined?c(o.v):'')+'</span>';
 var cls='tr l'+o.l+(o.open?' op':'')+(o.anim?' new':'')+(o.cls?' '+o.cls:'');
 return o.btn?'<button type="button" class="'+cls+'" id="'+o.btn+'" style="'+pad+'" aria-expanded="false">'+inner+'</button>':'<div class="'+cls+'" style="'+pad+'">'+inner+'</div>';}
function tree(P){var h='';
 if(!P)h+=tr({l:0,n:'Valentine’s Truffle Assortment',q:BASE,v:batch(),id:'t-a'});
 h+=tr({l:P?0:1,n:'Truffle mass',bm:'TR-14',q:BASE,v:batch(),open:1});
 h+=tr({l:P?1:2,n:'Shell chocolate',q:SHELL,v:shell(),id:'t-sh'});
 if(!S.op)h+=tr({l:P?1:2,n:'Ganache',bm:'GN-07',q:GAN,btn:'r-gn'});
 else{h+=tr({l:P?1:2,n:'Ganache',bm:'GN-07',q:GAN,v:gan(),open:1,id:'t-gn'});
  GN.forEach(function(g,i){h+=tr({l:P?2:3,n:g[0],q:g[1],v:gl(i),anim:S.anim===1,id:'t-g'+i});});}
 return h;}
function line(a,b,t,id,up){return '<div class="cl'+(t?' tot':'')+'"><span>'+a+'</span><span'+(id?' id="'+id+'"':'')+(up?' class="up"':'')+'>'+b+'</span></div>';}
function costLines(){var up=S.cp>920;return line('Shell chocolate, '+kg(q(SHELL)),c(shell()),0,'p-sh',up)+line('Ganache, '+kg(q(GAN)),c(gan()),0,'p-gn',up)+line('Batch cost',c(batch()),1,'p-bt',up)+line('Per kg',c(perkg()),0,'p-kg',up);}
function priceSec(){var up=S.cp>920;return '<div class="sec'+(S.anim===3?' new':'')+'"><div class="sh"><span>Dark chocolate</span><span>'+kg(chocKg())+'</span></div>'+line('Price per kg',c(cp()),0,'p-cp',up)+
 (up?line('Change on '+kg(chocKg()),'+'+c(chocKg()*100/10),0,'p-dl',1):'<button type="button" class="lk" id="b-price"><span>Raise chocolate price</span><span>+$1.00</span></button>')+'</div>';}
function saveSec(){return S.cp>920?'<div class="sv">'+(S.v5?'<button type="button" class="bt done big" disabled>Saved as v5</button>':'<button type="button" class="bt pri big" id="b-save">Save as v5</button>')+'</div>':'';}
function panel(){var h='<div class="ct">'+(S.k>1?'Batch cost, '+kg(q(BASE)):'BOM v4 layers')+'<span class="mut" style="font-weight:500">'+(S.k>1?'USD':'Truffle mass')+'</span></div>';
 if(S.k===1){h+='<div class="sec">'+[['Assortment','VTA-24'],['Truffle mass','TR-14'],['Shell chocolate','Item'],['Ganache','GN-07']].map(function(x){return '<div class="ly"><i></i><span>'+x[0]+'</span><span class="bm">'+x[1]+'</span></div>';}).join('')+'</div><div class="sec"><div class="hl">Quantities are for the base batch. Scale the batch to see every layer recalculate and the cost roll up.</div></div>';return h;}
 h+='<div class="sec'+(S.anim===2?' new':'')+'">'+costLines()+'</div>'+priceSec()+saveSec();return h;}
var VERS=[['v4','Ganache on cream, dark chocolate 30.0 kg','Nov 18'],['v3','Shell chocolate 45.0 kg, ganache 55.0 kg','Oct 2'],['v2','First Valentine’s assortment','Jan 6']];
function vers(n){var rows=(S.v5?[['v5','Chocolate at $10.20 per kg','Today',1]]:[]).concat(VERS).slice(0,n);
 return rows.map(function(x,i){return '<div class="row'+(x[3]?' new':'')+'"><span><span class="ch '+(i===0?'c-ok':'c-idle')+'">'+x[0]+(i===0?' current':'')+'</span></span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span></div>';}).join('');}
function field(){return fb({lab:'Scale to',id:'iq',v:'300.0',u:'kg',b:'b-scale',bt:'Scale batch',done:S.k>1?'Scaled':'',ctx:'Valentine’s Truffle Assortment, BOM v4'});}
function render(){var P=ph(),h='',bc=['Production',['BOMs','cb-b']];
 var scr=S.v5?'BOM versions':S.k>1?'Batch cost':'BOM tree';
 setNav({m:'pro',bc:bc.concat(S.v5?['VTA-24',['Batch 300.0 kg','cb-k'],'v5']:S.k>1?['VTA-24','Batch 300.0 kg']:['VTA-24']),t:P&&S.k>1?(S.v5?'BOM versions':'Batch cost'):'Valentine’s Truffle Assortment',chip:['c-info',S.v5?'BOM v5':'BOM v4'],scr:scr,back:P&&S.k>1?1:0});
 if(P){if(S.k===1){h=field()+'<div class="cd">'+tree(1)+'</div>';if(!S.op)h+=xw([['BOM version','v4'],['Base batch',kg(BASE)],['Layers','Truffle, shell, ganache']]);}
  else if(!S.v5){h='<div class="ptop"><span><b id="p-bt">'+c(batch())+'</b> <small>for '+kg(q(BASE))+'</small></span><small>Per kg <b style="font-size:12px" id="p-kg">'+c(perkg())+'</b></small></div><div class="cd cp">'+priceSec()+'</div>'+
   (S.cp>920?saveSec().replace('class="sv"','class="sv" style="padding:0"'):'')+'<div class="cd">'+tr({l:0,n:'Shell chocolate',q:q(SHELL),v:shell(),cls:'c'})+tr({l:0,n:'Ganache',q:q(GAN),v:gan(),cls:'c'})+'</div>'+(S.cp>920?'':xw([['Shell chocolate',kg(q(SHELL))],['Ganache',kg(q(GAN))]]));}
  else{h='<div class="cd vr">'+vers(4)+'</div>'+xw([['Batch cost on v5',c(batch())],['Per kg',c(perkg())],['Dark chocolate',c(cp())+' per kg']]);}}
 else{h=field()+'<div class="bw"><div class="cd"><div class="ct">BOM<span class="mut" style="font-weight:500">'+(S.k>1?'Scaled from '+kg(BASE):'Base batch')+'</span></div><div class="tr h"><span>Item</span><span>Quantity</span><span>Cost</span></div>'+tree(0)+'</div><div class="cd cp">'+panel()+'</div></div>';
  h+='<div class="cd vr"><div class="ct">BOM versions<span class="mut" style="font-weight:500">Every version stays on file</span></div>'+vers(3)+'</div>';
  h+='<div class="cd us"><div class="ct">Truffle mass TR-14 is used in<span class="mut" style="font-weight:500">Finished items</span></div>'+[['VTA-24','Valentine\u2019s Truffle Assortment','Gift box'],['HRT-DK','Dark heart box','Gift box'],['TIN-MX','Mixed truffle tin','Tin']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span>'+x[2]+'</span></div>';}).join('')+'</div>';}
 $('pg').innerHTML=h;}
function resetState(){S={k:1,cp:920,op:false,v5:false,anim:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('r-gn');},prompt:'Open the ganache',where:'below',run:function(){S.op=true;S.anim=1;render();},
 after:['Every layer is its own BOM','The ganache is BOM GN-07: cream 20.0 kg, dark chocolate 30.0 kg and flavor 5.0 kg in every 55.0 kg.'],pc:'Layered BOMs'},
{id:'scale',target:function(){return $('b-scale');},prompt:'Scale the batch to 300.0 kg',where:'below',run:function(){S.k=3;S.anim=2;render();},
 after:['Scale from sample to kettle','From 100.0 to 300.0 kg: shell 135.0 kg, ganache 165.0 kg. The batch costs $2,397.00, $7.99 per kg.'],pc:'One click to scale'},
{id:'price',target:function(){return $('b-price');},prompt:'Raise the chocolate price',where:function(){return ph()?'below':'above';},run:function(){S.cp=1020;S.anim=3;render();},
 after:['Cost follows the cocoa price','Chocolate up $1.00 to $10.20 per kg on 225.0 kg: +$225.00. The batch is $2,622.00, $8.74 per kg.'],pc:'Cost follows price'},
{id:'save',target:function(){return $('b-save');},prompt:'Save as v5',where:'above',run:function(){S.v5=true;S.anim=4;render();},
 after:['Old versions stay on file','v5 is current with chocolate at $10.20 per kg. v4 stays in the history next to v3 and v2.'],pc:'Versions kept'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
