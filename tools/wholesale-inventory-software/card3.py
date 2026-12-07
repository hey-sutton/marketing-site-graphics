"""Wholesale distributors card 3: Load check, the right pallets on the truck. A floor screen for one order: a lookalike
case label is blocked at the pick, the oldest label of the right item is picked, then the pallets scanned at the dock
door are checked against the shipment, an extra pallet from another order is flagged and pulled, and the packing slip
prints, inside the app shell.
Start: the pick list for SO-10487, the scan field prefilled with LB-50317 (read only). Walkthrough: Scan (LB-50317 is
DS-24V lavender, the line needs DS-24L lime: blocked), Pick 40 from LB-50288 (oldest first; all 6 lines picked, 289 cs),
Load tab (7 pallets scanned at Dock 3, 6 on the shipment, PLT-30398 belongs to SO-10476), Remove (6 of 6, 40 + 48 + 60 +
60 + 45 + 36 = 289 cs), Print Packing Slip (SHP-4412 Awaiting Pickup). Sums in numbers_check.py."""
SUMMARY = 'Load check, the right pallets on the truck (a lookalike case label blocked at the pick, the oldest label of the right item picked, the pallets scanned at the dock door checked against the shipment, an extra pallet flagged and pulled, and the packing slip printed)'
ARIA = 'Interactive product screen: scan a case label that is the wrong scent and see it blocked, pick the oldest label of the right item, check the seven pallets scanned at the dock door, pull the one that belongs to another order, then print the packing slip'
STEPS = 5
STUDIO = dict(lede='A typical pick and load check, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Photo of each loaded pallet', 'Seal number field', 'Lookalike item warning', 'Door by carrier rule'],
              built_on='Picks, pallets, shipments and labels', change='Adds the check, field or rule you describe')
STORY = [('Pick list', 'shp', 'field button', 'top'), ('Label check', 'shp', 'row button', 'center'),
         ('Pick list', 'shp', 'tab', 'top left'), ('Truck load', 'shp', 'inline button', 'center right'),
         ('Truck load', 'shp', 'primary button', 'bottom')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}'
 '.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px}.cmp .cd{padding:8px 11px;display:flex;flex-direction:column;gap:2px}.cmp small{font-size:8.8px;color:#71717A}.cmp b{font-size:12px}.cmp span{font-size:9.8px;color:#52525B}'
 '.cmp .bad{border-color:#FCA5A5;background:#FEF2F2}.cmp .bad b{color:#B91C1C}.cmp .ok{border-color:#BBF7D0;background:#F0FDF4}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .cmp';
var LN=[['DS-24L','Dish soap, lime, 24 oz',40,'B-14'],['BT-96','Bath tissue, 96 roll case',48,'B-22'],['PT-6R','Paper towels, 6 roll',120,'C-03'],['FC-2','Floor cleaner, 1 gal',45,'B-31'],['GL-NM','Nitrile gloves, medium',20,'A-08'],['HS-8','Hand soap refill, 800 ml',16,'A-11']];
var PL=[['PLT-30411','DS-24L',40],['PLT-30412','BT-96',48],['PLT-30413','PT-6R',60],['PLT-30414','PT-6R',60],['PLT-30415','FC-2',45],['PLT-30416','GL-NM 20, HS-8 16',36]];
var XP=['PLT-30398','CU-16 30, NP-8 12',42,'SO-10476'];
var S,WO={0:[['Order','SO-10487'],['Customer','Bayline Property Group'],['Ship By','Dec 4'],['Picker','J. Amari'],['Door','Dock 3'],['Lines','6'],['Cases','289'],['Device','Handheld 07']],1:[['Rule','Scan must match the SKU'],['Picker','J. Amari'],['Order','SO-10487'],['Scanned bin','B-15'],['Line bin','B-14'],['Scanned','DS-24V, lavender'],['Needed','DS-24L, lime'],['Device','Handheld 07']],2:[['Pallets packed','6'],['Door','Dock 3'],['Ship By','Dec 4'],['Picker','J. Amari'],['Shipment','SHP-4412'],['Customer','Bayline Property Group'],['Labels picked','FIFO'],['Device','Handheld 07']],3:[['Door','Dock 3'],['Trailer','KR-118'],['Checked by','D. Shaw'],['Expected','6 pallets'],['Cases','289'],['PLT-30398','SO-10476'],['Carrier','Kettle Ridge Freight'],['Order','SO-10487']],4:[['Trailer','KR-118'],['Carrier','Kettle Ridge Freight'],['Checked by','D. Shaw'],['Door','Dock 3'],['PLT-30398','Lane 2, SO-10476'],['Order','SO-10487'],['Customer','Bayline Property Group'],['Ship By','Dec 4']],5:[['Carrier','Kettle Ridge Freight'],['Type','Carrier'],['Trailer','KR-118'],['PLT-30398','Lane 2, SO-10476'],['Door','Dock 3'],['Customer','Bayline Property Group'],['Checked by','D. Shaw'],['Ship By','Dec 4']]};
(function(){var x=[['Warehouse','Main warehouse'],['Staging','Lane 1'],['Units','cs'],['Updated','Dec 4, 09:20']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function cases(){return PL.reduce(function(a,p){return a+p[2];},0);}
function pick(){return LN.reduce(function(a,x){return a+x[2];},0);}
function scanned(){return PL.length+(S.k<4?1:0);}
function f1(){return fb({lab:'Scan label',id:'iq',v:'LB-50317',b:'b-sc',bt:'Scan',done:S.k>0?'Scanned':''});}
function tabs(on){return seg([['Pick'],['Load','t-ld']],on);}
function lineTbl(done){return tbl({t:'Pick list, SO-10487',sub:done?'6 of 6 lines picked':'5 of 6 lines picked',g:'64px 1fr 54px 48px 74px',head:['SKU','Item','Qty','Bin','Status'],rows:LN.map(function(x,i){var pk=i>0||done;return [mo(x[0]),x[1],mo(x[2]+' cs'),mo(x[3]),pk?cs('c-ok','Picked'):cs('c-warn','In Progress'),{c:i===0?(done?'new ok':'new'):''}];}).concat([['Total','','<span class="mono" id="pk-t">'+pick()+' cs</span>','','',{c:'tot'}]])});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===2){var dn=k===2;setNav({m:'shp',bc:['Shipping',['Pick','cb-pk'],'SO-10487'],t:'Pick SO-10487',chip:dn?['c-ok','Ready']:['c-warn','In Progress'],scr:'Pick list',back:P&&dn?1:0});
  if(P)h=tabs(0)+(dn?vl([['DS-24L','40 cs from LB-50288','ok'],['Lines picked','6 of 6'],['Cases','<b id="pk-t">'+pick()+'</b>','tot']]):f1()+vl([['DS-24L lime','40 cs, bin B-14'],['Lines picked','5 of 6']]))+xw([]);
  else{h=tabs(0)+(dn?act('DS-24L picked from LB-50288 in bin B-14. All 6 lines are picked and packed on 6 pallets for Dock 3.','','ok'):f1())+lineTbl(dn)+
   '<div class="two">'+kvc('Order',[['Customer','Bayline Property Group'],['Ship By','Dec 4'],['Door','Dock 3']])+kvc('Picker',[['Name','J. Amari'],['Device','Handheld 07']])+'</div>'+
   tbl({t:'Next in the pick queue',g:'70px 1fr 60px 70px',head:['Order','Customer','Lines','Ship By'],rows:[[mo('SO-10479'),'Westfall Clinic Group',mo('5'),mo('Dec 5')],[mo('SO-10482'),'Harbor Point Facilities',mo('3'),mo('Dec 5')]]});}}
 else if(k===1){setNav({m:'shp',bc:['Shipping',['Pick','cb-pk'],'SO-10487','Scan'],t:'Label check',chip:['c-bad','On Hold'],scr:'Label check',back:1});
  var fifo=[['LB-50288','Oct 28','B-14',40],['LB-50342','Nov 18','B-14',40]];
  if(P)h=act('<b>Wrong item.</b> LB-50317 is DS-24V, lavender. This line needs DS-24L, lime.','','bad')+vl(fifo.map(function(f,i){return [f[0]+' <span class="mut">'+f[1]+'</span>',f[3]+' cs'+(i?'':'<button type="button" class="bt" id="b-pk">Pick 40</button>')];}))+xw([]);
  else h=act('<b>Wrong item, not picked.</b> LB-50317 is DS-24V, dish soap, lavender. This line needs DS-24L, dish soap, lime.','','bad')+
   '<div class="cmp"><div class="cd bad"><small>Scanned</small><b>DS-24V</b><span>Dish soap, lavender, 24 oz, case of 12</span><span class="mono">LB-50317, bin B-15</span></div><div class="cd ok"><small>This line needs</small><b>DS-24L</b><span>Dish soap, lime, 24 oz, case of 12</span><span class="mono">40 cs, bin B-14</span></div></div>'+
   tbl({t:'DS-24L labels, oldest first',sub:'Bin B-14',g:'80px 1fr 60px 64px 76px',head:['Label #','Received','Bin','Qty',''],rows:fifo.map(function(f,i){return [mo(f[0]),mo(f[1]),mo(f[2]),mo(f[3]+' cs'),i?'':'<button type="button" class="bt" id="b-pk">Pick 40</button>',{c:i?'':'new'}];})})+
   kvc('Why it was stopped',[['Scanned SKU','DS-24V'],['Line SKU','DS-24L'],['Same size and case','Yes, different scent']]);}
 else if(k<5){var cl=k===4;setNav({m:'shp',bc:['Shipping',['Shipments','cb-sh'],'SHP-4412','Load'],t:'Load SHP-4412',chip:cl?['c-ok','Ready']:['c-warn','Needs Review'],scr:'Truck load',back:1});
  var tt=[['On shipment','6'],['Scanned at door','<span id="ld-s">'+scanned()+'</span>'],['Matched','<span id="ld-m">6</span>','ok'],['Extra','<span id="ld-x">'+(cl?0:1)+'</span>',cl?'ok':'bad']];
  if(P){if(!cl)h=g2(tt)+vl([[XP[0]+' <span class="red">'+XP[3]+'</span>','<button type="button" class="bt" id="b-rm">Remove</button>','hot']])+xw([]);
   else h=vl([['Pallets','<b id="ld-of">6 of 6</b>','ok'],['Cases','<b id="ld-c">'+cases()+'</b>']])+act('','<button type="button" class="bt pri" id="b-ps">Print Packing Slip</button>')+xw([]);}
  else{h=tabs(1)+tl(tt)+tbl({t:'Pallets scanned at Dock 3',sub:cl?'<span id="ld-of">6 of 6</span> on SHP-4412':'7 scanned, 6 expected',g:'84px 1fr 54px 1fr',head:['Pallet','Contents','Cases','Check'],rows:PL.map(function(p){return [mo(p[0]),mo(p[1]),mo(p[2]),cs('c-ok','Ready')];}).concat(cl?[['Total','','<span class="mono" id="ld-c">'+cases()+'</span>','',{c:'tot'}]]:[[mo(XP[0]),mo(XP[1]),mo(XP[2]),'<span class="red">Belongs to '+XP[3]+'</span> <button type="button" class="bt" id="b-rm">Remove</button>',{c:'hot new'}]])});
   h+=cl?act('6 of 6 pallets, 289 cases, all on SHP-4412. PLT-30398 went back to lane 2 for SO-10476.','<button type="button" class="bt pri" id="b-ps">Print Packing Slip</button>','ok'):act('PLT-30398 was staged at the same door. It is not on this shipment and stays off the truck.','','bad');}}
 else{setNav({m:'shp',bc:['Shipping',['Shipments','cb-sh'],'SHP-4412'],t:'Shipment SHP-4412',chip:['c-info','Awaiting Pickup'],scr:'Shipment',back:1});
  if(P)h=vl([['Packing slip','Printed','ok'],['Pallets','6'],['Cases','<b id="sh-c">'+cases()+'</b>'],['Order','Packed']])+xw([]);
  else h=tl([['Pallets','6'],['Cases','<span id="sh-c">'+cases()+'</span>'],['Order','Packed'],['Packing slip','Printed','ok']])+
   tbl({t:'Packing slip, SO-10487',sub:'Bayline Property Group',g:'84px 1fr 60px',head:['Pallet','Contents','Cases'],rows:PL.map(function(p){return [mo(p[0]),mo(p[1]),mo(p[2])];}).concat([['Total','',mo(cases()),{c:'tot'}]])})+
   '<div class="two">'+kvc('Shipment',[['Type','Carrier'],['Carrier','Kettle Ridge Freight'],['Trailer','KR-118']])+kvc('Ship from',[['Site','Main warehouse'],['Door','Dock 3']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sc',target:function(){return $('b-sc');},prompt:'Scan the case label',where:'below',run:function(){S.k=1;render();},
 after:['A lookalike is blocked at the pick','LB-50317 is DS-24V, lavender. The line needs DS-24L, lime. Nothing is picked.'],pc:'Wrong scent, not picked'},
{id:'pk',target:function(){return $('b-pk');},prompt:'Pick from the oldest label',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['The right item, oldest first','40 cases of DS-24L from LB-50288. All 6 lines are picked: 289 cases.'],pc:'6 of 6 lines, 289 cases'},
{id:'ld',target:function(){return $('t-ld');},prompt:'Check the load',where:'below',run:function(){S.k=3;render();},
 after:['An extra pallet is flagged','7 pallets scanned at Dock 3, 6 on the shipment. PLT-30398 belongs to SO-10476.'],pc:'7 scanned, 1 extra'},
{id:'rm',target:function(){return $('b-rm');},prompt:'Pull the extra pallet',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['The truck matches the order','6 of 6 pallets: 40 + 48 + 60 + 60 + 45 + 36 = 289 cases.'],pc:'6 of 6 pallets, 289 cases'},
{id:'ps',target:function(){return $('b-ps');},prompt:'Print the packing slip',where:'above',run:function(){S.k=5;render();},
 after:['Checked before the slip prints','SHP-4412 is Awaiting Pickup with 6 pallets and 289 cases. The order is Packed.'],pc:'Awaiting Pickup, 6 pallets'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
