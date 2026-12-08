"""Import and export card 2: Stock on the water. One item's open purchase orders by expected date against the sales
orders already committed, a short day found before the next container lands, the PO it waits on, the order that ships
first, and its Ship By moved to the day after the arrival, inside the app shell.
Start: Incoming, field prefilled CP-24E (read only). Walkthrough: Show Incoming (On Hand 62, Committed 40 + 60 + 60 =
160, Incoming 120 + 100 + 80 = 300; running balance 22, 38 short on Dec 16, then 82, 182, 122, 202), Open PO-5114 (Shipped,
expected Dec 18, 120 + 80 + 60 = 260 cartons), SO-2236 (60 cartons, Ship By Dec 16, 22 free), Edit Ship By (Dec 16 to
Dec 19), Save (22, 142, 82, 182, 122, 202: never below zero). Sums in numbers_check.py."""
SUMMARY = 'Stock on the water (open purchase orders by expected date against committed sales orders, a short day before the next container lands, and a Ship By moved past the arrival)'
ARIA = 'Interactive product screen: show the stockpot CP-24E by expected date, open PO-5114 that lands Dec 18, open SO-2236 that ships Dec 16, and move its Ship By to Dec 19 so no order ships before its stock'
STEPS = 5
STUDIO = dict(lede='A typical incoming stock screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Arrival calendar view', 'Short before arrival alert', 'Ship By change note to the customer', 'Incoming by vendor report'],
              built_on='Items, purchase orders and sales orders', change='Adds the view, alert or report you describe')
STORY = [('Incoming', 'pur', 'field button', 'top'), ('Incoming', 'pur', 'row button', 'center'),
         ('Purchase order', 'pur', 'link', 'center left'), ('Sales order', 'sal', 'inline button', 'top right'),
         ('Edit Ship By', 'sal', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.dlg{border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.14);padding-bottom:10px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:8px 11px 0}.dlg .ft .bt{height:30px;font-size:10.2px}'
 '.dlg .nv{display:flex;align-items:center;gap:8px;padding:4px 11px}.dlg .nv small{font-size:9px;color:#71717A;width:64px}.dlg .nv span{font-family:var(--mn);font-size:11px;height:30px;line-height:30px;padding:0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;width:120px}'
 '.dlg .hp{font-size:9.6px;color:#52525B;padding:2px 11px}.dim{opacity:.45}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph .dlg .ft .bt{height:40px;flex:1}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .dlg .ft>*,.pg .nv,.pg .hp';
var OH=62;
var EV=[['Dec 10','SO-2231','Linden Gate Kitchen Supply',-40],['Dec 16','SO-2236','Wrenfield Home Stores',-60],['Dec 18','PO-5114','Orvane Enamel Works, Shipped',120],['Jan 6','PO-5127','Orvane Enamel Works, Shipped',100],['Jan 12','SO-2240','Ashgrove Cookshop',-60],['Feb 2','PO-5133','Orvane Enamel Works, Awaiting Shipment',80]];
var S,WO={0:[['Buyer','M. Ferreira'],['Vendors','4'],['Next expected','PO-5114, Dec 18'],['Receiving In Progress','PO-5120'],['Lead times','60 to 75 days'],['Units','Cartons']],1:[['Item','Enamel stockpot, 24 cm'],['Per carton','4'],['Vendor','Orvane Enamel Works'],['Lead time','60 days'],['Bin','R-06-1'],['Min Stock Level','80']],2:[['Vendor Ref','OEW-5531'],['Container','40 ft, one PO'],['Lead time','60 days'],['Buyer','M. Ferreira'],['Terms','Net 60'],['Ship To','Main warehouse']],3:[['Customer PO #','WHS-40712'],['Rep','A. Brandt'],['Ship To','Wrenfield, Store 12'],['Entered','Dec 1'],['Carrier','Customer pick up'],['Terms','Net 30']],4:[['Customer PO #','WHS-40712'],['Was','Dec 16'],['PO-5114','Dec 18'],['Rep','A. Brandt'],['Entered','Dec 1'],['Terms','Net 30']],5:[['Ship By','Dec 19'],['Waits on','PO-5114'],['Lowest balance','22'],['Rep','A. Brandt'],['Customer PO #','WHS-40712'],['Terms','Net 30']]};
(function(){var x=[['Warehouse','Main warehouse'],['Today','Dec 8'],['Stock UoM','ctn']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function moved(){return S.k>4;}
function evs(){if(!moved())return EV;var e=EV.slice();var so=e.splice(1,1)[0];e.splice(2,0,['Dec 19',so[1],so[2],so[3]]);return e;}
function bals(){var b=OH;return evs().map(function(e){b+=e[3];return b;});}
function cm(){return -EV.reduce(function(a,e){return a+(e[3]<0?e[3]:0);},0);}
function inc(){return EV.reduce(function(a,e){return a+(e[3]>0?e[3]:0);},0);}
function low(){return Math.min.apply(null,bals());}
function sg(n){return n>0?n+' in':(-n)+' out';}
function bv(n){return n<0?(-n)+' short':n;}
function f1(){return fb({lab:'Item',id:'iq',v:'CP-24E',b:'b-sh',bt:'Show Incoming',done:S.k>0?'Shown':'',ctx:'Enamel stockpot, 24 cm, 4 per carton'});}
function fs(r){return '<div class="fs">'+r.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function balTbl(t,sub,btn){var b=bals();return tbl({t:t,sub:sub,cl:'l3',g:'52px 66px 1fr 52px 58px 56px',head:['Date','Document','From or to','In or Out','Balance',''],rows:[[mo('Today'),'On Hand','Main warehouse','',mo(OH),'']].concat(evs().map(function(e,i){var po=e[1]==='PO-5114';return [mo(e[0]),mo(e[1]),e[2],mo(sg(e[3])),'<span class="mono" id="bal-'+i+'">'+bv(b[i])+'</span>',b[i]<0?cs('c-bad','Short'):btn&&po?'<button type="button" class="bt" id="b-po">Open</button>':'',{c:b[i]<0?'hot':(moved()&&e[1]==='SO-2236'?'new':'')}];}))});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Incoming'],t:'Incoming',chip:null,scr:'Incoming'});
  var po=[['PO-5114','Orvane Enamel Works','Dec 18',260,'Shipped'],['PO-5127','Orvane Enamel Works','Jan 6',230,'Shipped'],['PO-5129','Tessaro Glass Works','Jan 20',220,'Awaiting Shipment'],['PO-5133','Orvane Enamel Works','Feb 2',150,'Awaiting Shipment'],['PO-5136','Pellwood Bamboo Goods','Feb 10',300,'Awaiting Shipment']];
  var tt=[['Open POs','6'],['Shipped','2'],['Awaiting Shipment','3'],['Receiving In Progress','1']];
  if(P)h=f1()+g2(tt)+vl(po.slice(0,2).map(function(p){return [p[0]+' <span class="mut">'+p[2]+'</span>',p[4]];}))+xw([]);
  else h=f1()+tl(tt)+tbl({t:'Open POs by Expected',g:'70px 1fr 56px 56px 110px',head:['PO','Vendor','Expected','Cartons','Receiving'],rows:po.map(function(p){return [mo(p[0]),p[1],mo(p[2]),mo(p[3]),cs(p[4]==='Shipped'?'c-info':'c-idle',p[4])];}).concat([[mo('PO-5120'),'Brightfold Ceramics Co.',mo('Dec 8'),mo(164),cs('c-warn','Receiving In Progress')]])})+
   tbl({t:'Committed orders by Ship By',g:'70px 1fr 56px 60px',head:['Order','Customer','Ship By','Lines'],rows:[[mo('SO-2231'),'Linden Gate Kitchen Supply',mo('Dec 10'),mo(4)],[mo('SO-2238'),'Ashgrove Cookshop',mo('Dec 12'),mo(2)]]})+
   '<div class="two">'+kvc('Buyer',[['Name','M. Ferreira'],['Vendors','4']])+kvc('Receiving',[['Dock','Door 2'],['Next expected','Dec 18']])+'</div>';}
 else if(k===1){setNav({m:'pur',bc:['Purchasing',['Incoming','cb-ic'],'CP-24E'],t:'CP-24E by expected date',chip:['c-warn','Short'],scr:'Incoming',back:1});
  var tt=[['On Hand','<span id="t-oh">'+OH+'</span>'],['Committed','<span id="t-cm">'+cm()+'</span>'],['Incoming','<span id="t-in">'+inc()+'</span>'],['Short Dec 16','<span id="t-sh">'+(-low())+'</span>','bad']];
  if(P){var b=bals();h=g2(tt)+vl(evs().slice(0,3).map(function(e,i){return [e[0]+' '+e[1],sg(e[3])+', <span id="bal-'+i+'">'+bv(b[i])+'</span>'+(b[i]<0?' '+cs('c-bad','Short'):'')+(e[1]==='PO-5114'?'<button type="button" class="bt" id="b-po">Open</button>':''),b[i]<0?'hot':''];}))+xw([]);}
  else h=tl(tt)+balTbl('By expected date','Open POs and committed orders',1)+
   act('SO-2236 ships Dec 16, but PO-5114 is expected Dec 18. CP-24E is 38 cartons short for two days.','','bad');}
 else if(k===2){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-5114'],t:'PO-5114',chip:['c-info','Open'],scr:'Purchase order',back:1});
  var ln='<button type="button" class="lk" id="l-so">SO-2236</button>',li=[['CP-24E','Enamel stockpot, 24 cm',120],['FP-28E','Enamel frying pan, 28 cm',80],['CS-3E','Enamel casserole, 3 qt',60]];
  if(P)h=vl([['Receiving','Shipped'],['Expected','Dec 18'],['Cartons','<b id="p-tot">260</b>'],['Waiting',ln+' Dec 16','hot']])+xw([]);
  else h=fs([['Vendor','Orvane Enamel Works'],['Vendor Ref','OEW-5531'],['Ordered','Oct 19'],['Expected','Dec 18']])+tl([['Receiving','Shipped'],['Lines','3'],['Cartons','<span id="p-tot">260</span>'],['Lead time','60 days']])+
   tbl({t:'Lines',g:'64px 1fr 60px 70px',head:['SKU','Item','Qty','Expected'],rows:li.map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo('Dec 18')];}).concat([['Total','',mo(260),'',{c:'tot'}]])})+
   tbl({t:'Waiting on this PO',g:'70px 1fr 64px 60px',head:['Order','Customer','CP-24E','Ship By'],rows:[[ln,'Wrenfield Home Stores',mo('60 ctn'),mo('Dec 16','red'),{c:'hot'}],[mo('SO-2240'),'Ashgrove Cookshop',mo('60 ctn'),mo('Jan 12')]]});}
 else{var mv=moved(),sb=mv?'Dec 19':'Dec 16';setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-2236'].concat(k===4?['Ship By']:[]),t:k===4?'Edit Ship By':'SO-2236',chip:['c-warn','Unfulfilled'],scr:k===4?'Edit Ship By':'Sales order',back:1,pa:k===3&&!P?'<button type="button" class="bt" id="b-ed">Edit Ship By</button>':''});
  var li=[['CP-24E','Enamel stockpot, 24 cm',60,'Short'],['FP-28E','Enamel frying pan, 28 cm',30,'In Stock'],['KT-2E','Enamel kettle, 2 qt',24,'In Stock']];
  var dlg='<div class="cd dlg"><div class="ct">Edit Ship By<span class="mut">SO-2236</span></div><div class="nv"><small>Ship By</small><span>Dec 16</span></div><div class="nv"><small>New Ship By</small><span id="d-new">Dec 19</span></div><div class="hp">PO-5114 is expected Dec 18 with 120 cartons of CP-24E.</div><div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-sv">Save</button></div></div>';
  if(k===4)h=dlg+(P?'':'<div class="dim">'+fs([['Customer','Wrenfield Home Stores'],['Ship By','Dec 16'],['Customer PO #','WHS-40712']])+tbl({t:'Lines',g:'64px 1fr 60px 76px',head:['SKU','Item','Qty','Stock'],rows:li.map(function(x){return [mo(x[0]),x[1],mo(x[2]+' ctn'),cs(x[3]==='Short'?'c-warn':'c-ok',x[3])];})})+'</div>');
  else if(P){if(mv){var b=bals();h=vl([['Ship By','<b id="t-sb">'+sb+'</b>','ok'],['Lowest balance','<b id="t-low">'+low()+'</b>','ok']].concat(evs().slice(1,3).map(function(e,i){return [e[0]+' '+e[1],sg(e[3])+', <span id="bal-'+(i+1)+'">'+b[i+1]+'</span>'];})))+xw([]);}
   else h=vl(li.map(function(x){return [x[0],x[2]+' ctn '+cs(x[3]==='Short'?'c-warn':'c-ok',x[3]),x[3]==='Short'?'hot':''];}).concat([['Ship By','Dec 16','hot']]))+act('','<button type="button" class="bt" id="b-ed">Edit Ship By</button>')+xw([]);}
  else{h=fs([['Customer','Wrenfield Home Stores'],['Ship To','Store 12'],['Ship By','<span id="t-sb"'+(mv?'':' class="red"')+'>'+sb+'</span>'],['Customer PO #','WHS-40712']]);
   if(mv)h+=tl([['Ship By',sb,'ok'],['Lowest balance','<span id="t-low">'+low()+'</span>','ok'],['Short','0','ok'],['PO-5114','Dec 18']])+balTbl('CP-24E by expected date','Ship By moved to Dec 19',0)+
    tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Ship By moved from Dec 16 to Dec 19, waits on PO-5114',mo('M. Ferreira','mut'),{c:'new'}]]});
   else h+=tl([['Lines','3'],['Units','114'],['CP-24E free','22','hl'],['PO-5114','Dec 18']])+
    tbl({t:'Lines',g:'64px 1fr 60px 76px',head:['SKU','Item','Qty','Stock'],rows:li.map(function(x){return [mo(x[0]),x[1],mo(x[2]+' ctn'),cs(x[3]==='Short'?'c-warn':'c-ok',x[3]),{c:x[3]==='Short'?'hot':''}];})})+
    act('CP-24E has 22 cartons free after SO-2231. PO-5114 brings 120 more on Dec 18.','')+
    tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 1'),'Order entered, Ship By Dec 16',mo('A. Brandt','mut')],[mo('Dec 2'),'Customer PO # WHS-40712 added',mo('A. Brandt','mut')]]});}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sh',target:function(){return $('b-sh');},prompt:'Show what is on the water',where:'below',run:function(){S.k=1;render();},
 after:['What lands against what is sold','62 on hand, 160 committed, 300 incoming. On Dec 16 it is 38 cartons short.'],pc:'Short 38 cartons on Dec 16'},
{id:'po',target:function(){return $('b-po');},prompt:'Open the next container PO',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Expected Dec 18','PO-5114 is Shipped, 260 cartons, expected Dec 18. SO-2236 waits on it.'],pc:'Shipped, expected Dec 18'},
{id:'so',target:function(){return $('l-so');},prompt:'Open the order that ships first',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The order that ships first','SO-2236 needs 60 cartons on Dec 16. Only 22 are free until PO-5114 lands.'],pc:'Needs 60, 22 free'},
{id:'ed',target:function(){return $('b-ed');},prompt:'Edit the Ship By date',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Move the date past the arrival','Ship By Dec 16 becomes Dec 19, the day after PO-5114 is expected.'],pc:'Dec 16 to Dec 19'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save the new date',where:'above',run:function(){S.k=5;render();},
 after:['No order ships before its stock','The balance stays at 22 or more: 22, 142, 82, 182, 122, 202.'],pc:'Never below 22 cartons'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
