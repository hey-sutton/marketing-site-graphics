"""Wholesale distributors card 1: Ship what you have, buy the rest. One wholesale sales order with a line that has no stock:
the lines on hand ship in one shipment, the order becomes Partially Fulfilled with the rest still open on the same order,
and Convert to purchase order makes the vendor's Draft purchase order from it, inside the app shell.
Start: Shipping, Sales orders, Not Shipped tab. Walkthrough: Open SO-10482 (Pick tab: 40 + 25 cs picked, the 6 ea of MB-26
have no inventory), Auto-ship (Shipment 1, 2 packages, 65 cs), Ship 2 packages (SO-10482 is Partially Fulfilled, 6 ea
left), open SO-10482 (3 lines, 71 units, $2,031.75), Convert to purchase order (PO-2296 Draft, 6 ea at $48.50 = $291.00).
Labels follow the product: the Shipping tabs Pick, Pack and Ship, the buttons Auto-ship and Ship 2 packages, the Item
availability chips, and the order actions menu. Sums in numbers_check.py."""
SUMMARY = 'Ship what you have, buy the rest (ship the lines on hand, keep the order open, then Convert to purchase order)'
ARIA = 'Interactive product screen: ship the two lines on hand from SO-10482, see Partially Fulfilled, then convert the order to a purchase order'
STEPS = 5
STUDIO = dict(lede='A typical partial shipment and purchase order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Ship complete flag', 'Vendor by item rule', 'Open lines by rep', 'Partial ship alert'],
              built_on='Sales orders, shipments and purchase orders', change='Adds the flag, rule or report you describe')
STORY = [('Pick', 'shp', 'row button', 'center'), ('Shipment', 'shp', 'header button', 'top right'),
         ('Shipping orders', 'shp', 'primary button', 'bottom right'), ('Sales order', 'sal', 'link', 'center left'),
         ('Purchase order', 'pur', 'menu item', 'top right')]

CSS = (
 '.otabs,.mt{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.mt span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on,.mt span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.mt{padding:0 0 0 2px;margin:0 0 2px}.mt .bt{align-self:center;height:26px;padding:0 12px;font-size:10px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:34px}.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:176px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08);display:flex;flex-direction:column}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;height:26px;padding:0 8px;border-radius:5px;cursor:pointer}.amn button:hover,.amn button.fakehover{background:#F4F4F5}.amn button.dl{color:#B91C1C}.amn hr{border:0;border-top:1px solid #E4E4E7;margin:3px 0}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .act .bt{height:42px}.shot.ph .dp{display:none}.shot.ph .amn button{height:42px;font-size:11px}.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var CAR='Kettle Ridge Freight',WH='Main warehouse',CP='HPF-7731',RD='R. Delgado',N30='Net 30',HPF='Harbor Point Facilities',D5='Dec 5',D4='Dec 4';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .mt>*,.pg .amn>*,.pg .lk';
var L=[['MB-26','Mop bucket, 26 qt, with wringer',6,0,'ea',7900],['DS-24L','Dish soap, lime, 24 oz, case of 12',40,40,'cs',2160],['PT-6R','Paper towels, 6 roll case',25,25,'cs',2775]];
var ORD=[['SO-10476','Corwin Street Deli','Dec 3','F'],['SO-10479','Westfall Clinic Group',D5,'F'],['SO-10482',HPF,D5,'P'],['SO-10485','Alder Point Schools','Dec 8','U'],['SO-10487','Bayline Property Group',D4,'F'],['SO-10491','Lakeshore Dental Group','Dec 9','F'],['SO-10493','Pinecrest Senior Living','Dec 9','P'],['SO-10496','Northgate Elementary','Dec 10','F'],['SO-10498','Cedar Hollow Cafe','Dec 10','F'],['SO-10500','Riverbend Rehab Center','Dec 11','U'],['SO-10503','Summit Ridge Inn','Dec 12','F'],['SO-10506','Granite Peak Lodge','Dec 12','F']];
var PART=[['SO-10482',HPF,'U',1,D5],['SO-10455','Bayline Property Group','F',2,'Dec 6'],['SO-10422','Corwin Street Deli','P',1,'Dec 8'],['SO-10437','Alder Point Schools','F',1,'Dec 8'],['SO-10446','Westfall Clinic Group','U',1,'Dec 9']];
var DSC=4850,PKG=2;
var S,WO={0:[['Currency','USD'],['Tax','Exempt'],['Order type','Wholesale'],['Price list','Facilities A'],['Entered by','M. Ortiz'],['Overdue','SO-10476'],['Carrier',CAR],['Ship from',WH],['Sales rep',RD]],1:[['Entered','Dec 2'],['Payment terms',N30],['Sales rep',RD],['Order type','Wholesale'],['Customer PO #',CP],['Ship by',D5],['Ship from',WH],['Carrier',CAR]],2:[['Tax','Exempt'],['Sales rep',RD],['Shipment type','Carrier'],['Carrier',CAR],['Ship from',WH],['Customer PO #',CP]],3:[['Payment terms',N30],['Customer PO #',CP],['Entered by','M. Ortiz'],['Item availability','1 Unavailable'],['Shipments','SO-10482, 1'],['Carrier',CAR],['Ship from',WH],['Sales rep',RD]],4:[['Tax','Exempt'],['Entered','Dec 2'],['Customer PO #',CP],['Ship by',D5],['Payment terms',N30],['Sales rep',RD]],5:[['Order type','Wholesale'],['Price list','Facilities A'],['Created by','M. Ortiz'],['Source order','SO-10482'],['Ship by','Dec 11'],['Payment terms',N30],['Buyer','M. Ortiz']]};
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function av(t){return cs(t==='F'?'c-ok':t==='U'?'c-bad':'c-warn',{F:'Fully available',P:'Partially available',U:'Unavailable'}[t]);}
function ost(t){return cs(t==='Unfulfilled'?'c-info':t==='Fulfilled'?'c-ok':'c-warn',t);}
function units(){return L.reduce(function(a,x){return a+x[2];},0);}
function tot(){return L.reduce(function(a,x){return a+x[2]*x[5];},0);}
function shipc(){return L.slice(1).reduce(function(a,x){return a+Math.min(x[2],x[3]);},0);}
function left(){return L.reduce(function(a,x){return a+x[2]-Math.min(x[2],x[3]);},0);}
function tabs(on){return '<div class="otabs">'+['All','Not Shipped','Unfulfilled','Partially Fulfilled','Fulfilled'].map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function mt(on){return '<div class="mt">'+['Pick','Pack','Ship'].map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'<span class="grow"></span>'+(on==='Pick'?'<button type="button" class="bt pri" id="b-as">Auto-ship</button>':'')+'</div>';}
function fs(){return '<div class="fs">'+[['Customer',HPF],['Ship to','Drop ship, 1180 Dockside Rd'],['Ship by',D5],['Customer PO #',CP]].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===3){var z=k===3;setNav({m:'shp',bc:['Shipping','Sales orders'],t:'Shipping',chip:null,scr:'Shipping orders'});
  if(P)h=vl((z?PART:ORD).slice(0,4).map(function(o){var me=o[0]==='SO-10482';return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',(z?ost('Partially fulfilled'):av(o[3]))+(me?'<button type="button" class="bt" id="'+(z?'l-so':'o-82')+'">Open</button>':'')];}))+(z?act('Shipment 1 shipped. <b id="sp-c">'+shipc()+'</b> cs out, <b id="sp-l">'+left()+'</b> ea left.','','ok'):'')+xw([]);
  else{if(z)h=act('Shipment 1 shipped: '+PKG+' packages, <b id="sp-c">'+shipc()+'</b> cs. <b id="sp-l">'+left()+'</b> ea of MB-26 are still to ship on SO-10482.','','ok');
   h+='<div class="cd tb" style="--g:70px 1fr 90px 104px '+(z?'74px':'')+' 48px'+(z?'':' 48px')+'">'+tabs(z?'Partially Fulfilled':'Not Shipped')+
    '<div class="row h"><span>Order #</span><span>Customer</span><span>Order status</span><span>Item availability</span>'+(z?'<span># of shipments</span>':'')+'<span>Ship by</span>'+(z?'':'<span></span>')+'</div>'+
    (z?PART.map(function(o,i){return '<div class="row'+(i?'':' new')+'"><span>'+(i?mo(o[0]):'<button type="button" class="lk" id="l-so">'+o[0]+'</button>')+'</span><span>'+o[1]+'</span><span>'+ost('Partially fulfilled')+'</span><span>'+av(o[2])+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span></div>';}).join('')
     :ORD.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+ost('Unfulfilled')+'</span><span>'+av(o[3])+'</span><span>'+mo(o[2],o[2]==='Dec 3'?'red':'')+'</span><span><button type="button" class="bt"'+(o[0]==='SO-10482'?' id="o-82"':'')+'>Open</button></span></div>';}).join(''))+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+(z?PART.length:ORD.length)+' of '+(z?PART.length:ORD.length)+'</span></div></div>';}}
 else if(k===1){setNav({m:'shp',bc:['Shipping',['Sales orders','cb-or'],'SO-10482','Pick'],t:'SO-10482',chip:['c-info','Unfulfilled'],scr:'Pick',back:1});
  if(P)h=vl(L.map(function(x,i){return [x[0],'<span id="q-'+i+'">'+x[2]+' '+x[4]+'</span> <small>left <b id="lp-'+i+'">'+(x[2]-Math.min(x[2],x[3]))+'</b></small>',i?'ok':'hot'];}))+act('','<button type="button" class="bt pri" id="b-as">Auto-ship</button>')+xw([]);
  else h=mt('Pick')+tbl({t:'Left to pick',sub:'SO-10482, ship by Dec 5',g:'1fr 98px 64px 92px 74px',head:['Item','Location','Qty on SO','Already processed','Left to pick'],rows:L.map(function(x,i){var p=Math.min(x[2],x[3]);return [mo(x[0])+' '+x[1],i?WH:'<span class="red">No inventory</span>','<span class="mono" id="q-'+i+'">'+x[2]+' '+x[4]+'</span>',mo(p+' '+x[4]),'<span class="mono" id="lp-'+i+'">'+(x[2]-p)+' '+x[4]+'</span>',{c:i?'':'hot'}];})})+
   tbl({t:'Picked items',sub:'Oldest label first',g:'86px 1fr 70px 70px',head:['Label #','Item','Qty','Picked'],rows:[[mo('LB-50342'),'DS-24L, dish soap, lime, 24 oz',mo('40 cs'),mo(D4)],[mo('LB-50377'),'PT-6R, paper towels, 6 roll case',mo('25 cs'),mo(D4)]]})+
   act('Two lines are picked. The 6 mop buckets have no inventory.','');}
 else if(k===2){setNav({m:'shp',bc:['Shipping',['Sales orders','cb-or'],'SO-10482','Ship'],t:'SO-10482',chip:['c-info','Unfulfilled'],scr:'Shipment',back:1});
  if(P)h=vl([['Shipment type','Carrier'],['Carrier',CAR],['DS-24L','As is, 40 cs'],['PT-6R','As is, 25 cs'],['Total','<b id="sh-c">'+shipc()+' cs</b>','tot']])+act('','<button type="button" class="bt pri" id="b-ship">Ship '+PKG+' packages</button>')+xw([]);
  else h=mt('Ship')+'<div class="two">'+kvc('Shipment 1',[['Shipment type','Carrier'],['Carrier',CAR],['Ship to','Drop ship, 1180 Dockside Rd'],['Ship from',WH]])+
   tbl({t:'Containers',sub:'Packed as is',g:'60px 1fr 60px',head:['Type','Item','Qty'],rows:[['As is',mo('DS-24L'),'<span class="mono">40 cs</span>',{c:'new'}],['As is',mo('PT-6R'),'<span class="mono">25 cs</span>',{c:'new'}],['Total','','<span class="mono" id="sh-c">'+shipc()+' cs</span>',{c:'tot'}]]})+'</div>'+
   act('Awaiting shipment: '+PKG+' packages, as is.','<button type="button" class="bt pri" id="b-ship">Ship '+PKG+' packages</button>');}
 else if(k===4){setNav({m:'sal',bc:['Sales',['Sales orders','cb-or'],'Sales order SO-10482'],t:'Sales order SO-10482',chip:['c-warn','Partially fulfilled'],scr:'Sales order',back:1});
  var mn='<div class="mw"><div class="amn" role="menu"><button type="button" class="dp">Duplicate</button><button type="button" id="m-po">Convert to purchase order</button><button type="button">Open in shipping</button><hr class="dp"><button type="button" class="dl dp">Delete order</button></div></div>';
  if(P)h=vl(L.map(function(x,i){return [x[0],'<span id="q-'+i+'">'+x[2]+' '+x[4]+'</span> <small>'+cc(x[2]*x[5])+'</small>',''];}).concat([['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']]))+mn+xw([]);
  else h=fs()+mn+tbl({t:'Items',sub:'Price list Facilities A',g:'1fr 62px 72px 84px',head:['Item','Quantity','Unit price','Total'],rows:L.map(function(x,i){return [mo(x[0])+' '+x[1],'<span class="mono" id="q-'+i+'">'+x[2]+' '+x[4]+'</span>',mo(cc(x[5])),mo(cc(x[2]*x[5]))];}).concat([['Total','<span class="mono" id="t-u">'+units()+'</span>','','<span class="mono" id="t-tot">'+cc(tot())+'</span>',{c:'tot'}]])})+
   '<div class="two">'+kvc('Shipping & delivery',[['Carrier',CAR],['Ship by',D5],['Shipping terms','Prepaid']])+kvc('Payment',[['Payment terms',N30],['Total',cc(tot())]])+'</div>';}
 else{setNav({m:'pur',bc:['Purchasing',['Purchase Orders','cb-po'],'Purchase order PO-2296'],t:'PO-2296',chip:['c-idle','Draft'],scr:'Purchase order',back:1});
  var amt=L[0][2]*DSC;
  if(P)h=vl([['Vendor','Tallis Works'],['Source order','SO-10482'],['MB-26','<span id="po-q">'+L[0][2]+' ea</span> at '+cc(DSC)],['Total','<b id="po-t">'+cc(amt)+'</b>','tot']])+act('','<button type="button" class="bt pri">Save & send</button>')+xw([]);
  else h='<div><button type="button" class="lk">View source order SO-10482</button></div><div class="two">'+kvc('Vendor',[['Vendor','Tallis Works Janitorial'],['Payment terms',N30],['Vendor reference',CP]])+kvc('Bill & ship to',[['Ship to','Marlow Creek Supply, Main warehouse'],['Bill to','Same as ship to'],['Ship by','Dec 11']])+'</div>'+
   tbl({t:'Items',sub:'From SO-10482',g:'1fr 74px 70px 80px',head:['Item','Qty ordered','Unit cost','Total'],rows:[[mo('MB-26')+' '+L[0][1],'<span class="mono" id="po-q">'+L[0][2]+' ea</span>',mo(cc(DSC)),mo(cc(amt)),{c:'new'}],['Subtotal','','','<span class="mono" id="po-s">'+cc(amt)+'</span>',{c:'tot'}],['Total','','','<span class="mono" id="po-t">'+cc(amt)+'</span>',{c:'tot'}]]})+
   act('Draft, nothing is sent yet. Only the 6 mop buckets are on it.','<button type="button" class="bt">Save as draft</button><button type="button" class="bt pri">Save & send</button>');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('o-82');},prompt:'Open the order',where:'below',run:function(){S.k=1;render();},
 after:['One order, part of it on hand','SO-10482: 40 + 25 cases are picked. The 6 mop buckets have no inventory.'],pc:'65 cs picked, 6 ea short'},
{id:'as',target:function(){return $('b-as');},prompt:'Auto-ship what is picked',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Ship what is on hand','Two as is containers: 40 + 25 = 65 cases go out on shipment 1.'],pc:'2 packages, 65 cs'},
{id:'ship',target:function(){return $('b-ship');},prompt:'Ship the 2 packages',where:'above',run:function(){S.k=3;render();},
 after:['The rest stays open on the same order','SO-10482 is Partially Fulfilled. 6 ea of MB-26 are still to ship.'],pc:'Partially Fulfilled, 6 ea left'},
{id:'so',target:function(){return $('l-so');},prompt:'Open the order',where:function(){return ph()?'above':'right';},run:function(){S.k=4;render();},
 after:['Back on the same order','SO-10482 is Partially Fulfilled: 3 lines, 71 units, $2,031.75.'],pc:'SO-10482, $2,031.75'},
{id:'po',target:function(){return $('m-po');},prompt:'Convert to purchase order',where:function(){return ph()?'above':'end';},run:function(){S.k=5;render();},
 after:['Buy the rest from the vendor','PO-2296 is a Draft for Tallis Works Janitorial: 6 ea of MB-26 at $48.50, $291.00.'],pc:'PO-2296 Draft, $291.00'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
