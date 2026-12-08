"""3PL card 2 (page slot 2): Receive a client delivery to bins against a PO. A client's own delivery arrives at the dock
against its purchase order: the lines come in with their lots and expirations, one line is short, a line without a bin
gets one, the receipt is reviewed before it posts, stock lands in the bins and a label prints for every lot, inside the
app shell.
Start: Receiving, Expected Today, the field prefilled with PO-4127 (read only) and no PO open. Walkthrough: Open PO
(3 lines from Larkmoor Naturals, LN-CED-5 288 of 360), Choose Bin (LN-BALM-1 to S-02-4), Review Receipt (240 + 600 + 288
= 1,128 units, 72 still open), Receive Units (3) (RT-1186 Recorded, On Hand 336, 750, 288, PO Partially Received),
Print Labels (3). Sums in numbers_check.py."""
SUMMARY = 'Receive a client delivery to bins against a PO (the delivery opened with its lots and expirations, a short line, a bin chosen for the last line, the receipt reviewed before it posts, stock in the bins and a label for every lot)'
ARIA = 'Interactive product screen: open the client delivery on PO-4127, choose a bin for the lip balm, review the receipt, receive the units, then print the labels'
STEPS = 5
STUDIO = dict(lede='A typical client receiving flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Short delivery alert', 'Dock schedule by day', 'Label layout per client', 'Receiving photo log'],
              built_on='Purchase orders, receiving, bins and labels', change='Adds the alert, view or field you describe')
STORY = [('Receiving', 'pur', 'field button', 'top'), ('PO receipt', 'pur', 'inline button', 'center right'),
         ('PO receipt', 'pur', 'action button', 'bottom'), ('Review', 'pur', 'primary button', 'bottom right'),
         ('Receiving ticket', 'pur', 'outline button', 'right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}'
 '.lbs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.lb{border:1px solid #D4D4D8;border-radius:8px;padding:8px 10px;background:#fff;display:flex;flex-direction:column;gap:2px;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.lb b{font-family:var(--mn);font-size:12px}.lb small{font-size:9px;color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.lb .q{font-family:var(--mn);font-size:11px;font-weight:600;margin-top:2px}'
 '.lb .bar{height:16px;margin-top:4px;background:repeating-linear-gradient(90deg,#18181B 0 2px,#fff 2px 3px,#18181B 3px 4px,#fff 4px 6px,#18181B 6px 9px,#fff 9px 10px)}'
 '.lr.w1{grid-template-columns:2fr 1fr 1fr 1fr}.lr.w2{grid-template-columns:1fr 2fr 1fr 1fr}'
 '.lft .row>span:nth-child(3){text-align:left}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .lb';
var P2=[['LN-LAV-8','Lavender body lotion, 8 oz',240,240,96,'R-04-2','LV-2611','Nov 2028','L-51210'],['LN-BALM-1','Lip balm, unscented',600,600,150,'S-02-4','LB-2610','Oct 2028','L-51211'],['LN-CED-5','Cedar bar soap, 5 oz',360,288,0,'R-05-1','CS-2611','Nov 2028','L-51212']];
var S,WO={0:[['Dock 1','PO-4127, PO-4131'],['Dock 2','PO-4129, PO-4133'],['Receiver','M. Okafor'],['Device','Handheld 03']],
 1:[['Vendor','Larkmoor Naturals'],['Dock','Dock 1'],['Expected','Dec 8'],['Cartons','46'],['Receiver','M. Okafor'],['Arrived','Dec 8, 10:15'],['LN-CED-5','72 short'],['Ordered','3 lines']],
 2:[['Vendor','Larkmoor Naturals'],['Dock','Dock 1'],['S-02-4','Shelf, empty'],['Receiver','M. Okafor'],['Cartons','46']],
 3:[['Labels','3'],['Bins','R-04-2, S-02-4, R-05-1'],['PO after','Partially Received'],['Receiver','M. Okafor'],['Lots','LV-2611, LB-2610, CS-2611'],['Vendor','Larkmoor Naturals'],['Dock','Dock 1']],
 4:[['PO-4127','Partially Received'],['Open','72 of LN-CED-5'],['Next delivery','Dec 12'],['Receiver','M. Okafor'],['Dock','Dock 1']],
 5:[['Ticket','RT-1186'],['Printer','Dock 1 labels'],['PO-4127','Partially Received'],['Receiver','M. Okafor'],['Vendor','Larkmoor Naturals'],['Open on PO','72'],['Next delivery','Dec 12']]};
(function(){var x=[['Warehouse','Building A'],['Units','ea'],['Updated','Dec 8, 10:40']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ord(){return P2.reduce(function(a,x){return a+x[2];},0);}
function rec(){return P2.reduce(function(a,x){return a+x[3];},0);}
function f1(){return fb({lab:'Purchase order',id:'iq',v:'PO-4127',b:'b-po',bt:'Open PO',ctx:'Dock 1, Larkmoor Naturals'});}
function binc(i){var k=S.k;if(i===1&&k<2)return '<button type="button" class="bt" id="b-bin">Choose Bin</button>';return '<span class="mono'+(i===1&&k===2?' up':'')+'">'+P2[i][5]+'</span>';}
function rcv(i){var x=P2[i];return x[3]<x[2]?'<span class="mono up">'+x[3]+'</span>':mo(x[3]);}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:['c-info','4 expected'],scr:'Receiving'});
  var exp=[['PO-4127','Larkmoor Naturals','Open','Dec 8','3','Dock 1'],['PO-4129','Quillbrook Home Goods','Open','Dec 8','2','Dock 2'],['PO-4131','Saltmarsh Trail Gear','Partially Received','Dec 5','5','Dock 1'],['PO-4133','Ottergate Baby Co','Open','Dec 9','4','Dock 2']];
  if(P)h=f1()+'<div class="empt"><b>No PO open</b><span>Open a PO to receive the delivery.</span></div>'+xw([['Expected today','4'],['Partially Received','1']]);
  else h=f1()+seg([['Expected Today'],['Partially Received'],['Received']],0)+'<div class="two"><div class="empt"><b>No PO open</b><span>Open a client delivery to receive it into bins.</span></div>'+kvc('Docks today',[['Dock 1','2 deliveries'],['Dock 2','2 deliveries'],['Receiver','M. Okafor']])+'</div>'+
   tbl({t:'Expected deliveries',sub:'Client stock arriving this week',g:'70px 1fr 110px 54px 44px 54px',head:['PO','Vendor','Status','Expected','Lines','Dock'],rows:exp.map(function(x){return [mo(x[0]),x[1],cs(x[2]==='Open'?'c-info':'c-warn',x[2]),mo(x[3],'mut'),mo(x[4]),mo(x[5])];})})+
   tbl({t:'Recently received',sub:'Receiving tickets',g:'70px 70px 1fr 54px 76px',head:['Ticket','PO','Vendor','Date','Status'],rows:[['RT-1185','PO-4131','Saltmarsh Trail Gear','Dec 5'],['RT-1184','PO-4122','Ottergate Baby Co','Dec 4'],['RT-1183','PO-4118','Quillbrook Home Goods','Dec 3']].map(function(x){return [mo(x[0]),mo(x[1]),x[2],mo(x[3],'mut'),cs('c-ok','Recorded')];})}).replace('cd tb','cd tb lft');}
 else if(k<3){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-r'],'PO-4127'],t:'Receive PO-4127',chip:['c-info','Open'],scr:'PO receipt',back:P?1:0});
  if(P){h=vl(P2.map(function(x,i){return [x[0]+' <span class="mut">'+x[6]+'</span>',(x[3]<x[2]?'<span class="red">'+x[3]+' of '+x[2]+'</span>':x[3]+' ea')+(i===1&&k<2?'<button type="button" class="bt" id="b-bin">Choose Bin</button>':', '+x[5]),x[3]<x[2]?'hot':''];}));
   h+=k===2?act('','<button type="button" class="bt pri" id="b-rev">Review Receipt</button>'):'';h+=xw([]);}
  else{h=tl([['Vendor','Larkmoor Naturals'],['Expected','Dec 8'],['Dock','Dock 1'],['Lines','3']]).replace('class="lr"','class="lr w1"')+
   tbl({t:'Receive lines',sub:'Prefilled from the delivery',g:'70px 1fr 48px 50px 54px 60px 68px',head:['SKU','Item','Ordered','Receive','Lot','Expires','Bin'],rows:P2.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]),rcv(i),mo(x[6]),mo(x[7],'mut'),binc(i),{c:(x[3]<x[2]?'hot':'')+(i===1&&k===2?' new':'')}];})})+
   (k===2?act('Every line has a bin. LN-CED-5 came in 72 short: 288 of 360. The rest stays open on the PO.','<button type="button" class="bt pri" id="b-rev">Review Receipt</button>'):act('LN-BALM-1 has no bin yet. LN-CED-5 came in 72 short: 288 of 360.','','bad'))+
   '<div class="two">'+kvc('Delivery',[['Cartons','46'],['Receiver','M. Okafor'],['Arrived','Dec 8, 10:15']])+kvc('Bins',[['R-04-2','Rack, 96 ea'],['S-02-4','Shelf, empty'],['R-05-1','Rack, empty']])+'</div>';}}
 else if(k===3){setNav({m:'pur',bc:['Purchasing',['PO-4127','cb-r'],'Review'],t:'Review receipt',chip:['c-info','Ready'],scr:'Review',back:1});
  var tt=[['Units','<span id="rv-u">'+n0(rec())+'</span>','hl'],['Lines','3'],['Labels','3'],['Still open','<span id="rv-o">'+(ord()-rec())+'</span>']];
  if(P)h=g2(tt)+act('','<button type="button" class="bt pri" id="b-rcv">Receive Units (3)</button>')+xw([]);
  else h=tl(tt)+tbl({t:'What will post',sub:'Receiving ticket for PO-4127',g:'72px 58px 62px 58px 1fr',head:['SKU','Lot','Bin','Receive','On Hand after'],rows:P2.map(function(x){return [mo(x[0]),mo(x[6]),mo(x[5]),mo(x[3]),mo(x[4]+' to '+(x[4]+x[3]))];}).concat([['Total','','',mo(n0(rec())),'',{c:'tot'}]])})+
   act('PO-4127 becomes Partially Received. 72 units of LN-CED-5 stay open for the next delivery.','<button type="button" class="bt pri" id="b-rcv">Receive Units (3)</button>');}
 else if(k===4){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-r'],'RT-1186'],t:'Receiving ticket RT-1186',chip:['c-ok','Recorded'],scr:'Receiving ticket',back:1});
  if(P)h=vl(P2.map(function(x,i){return [x[0]+' <span class="mut">'+x[5]+'</span>','<b id="oh-'+i+'">'+(x[4]+x[3])+'</b>'];}).concat([['PO-4127','Partially Received']]))+'<button type="button" class="cbn" id="b-lbl">Print Labels (3)</button>'+xw([]);
  else h=tl([['Received','<span id="rt-u">'+n0(rec())+'</span>','ok'],['PO-4127','Partially Received'],['Open on PO','72'],['Labels','3']]).replace('class="lr"','class="lr w2"')+
   tbl({t:'On Hand',sub:'After RT-1186',g:'72px 1fr 54px 60px 60px 74px',head:['SKU','Item','Before','Received','On Hand','Stock'],rows:P2.map(function(x,i){return [mo(x[0]),x[1],mo(x[4]),mo('+'+x[3]),'<span class="mono" id="oh-'+i+'">'+(x[4]+x[3])+'</span>',cs('c-ok','In Stock'),{c:'new'}];})})+
   '<div class="two">'+kvc('PO-4127',[['Status','Partially Received'],['Open','72 of LN-CED-5'],['Next delivery','Dec 12']])+
   '<div class="cd"><div class="ct">Labels<span class="mut">One per lot</span></div>'+kv([['L-51210','R-04-2'],['L-51211','S-02-4'],['L-51212','R-05-1']])+'<div class="act"><span class="tx">Ready to print</span><button type="button" class="cbn" id="b-lbl">Print Labels (3)</button></div></div></div>';}
 else{setNav({m:'pur',bc:['Purchasing',['RT-1186','cb-r'],'Labels'],t:'Labels for RT-1186',chip:['c-ok','Printed'],scr:'Labels',back:1});
  if(P)h=vl(P2.map(function(x,i){return [x[8]+' <span class="mut">'+x[5]+'</span>','<span id="lq-'+i+'">'+x[3]+' ea</span>'];}).concat([['Total','<b id="lq-t">'+n0(rec())+' ea</b>','tot']]))+xw([]);
  else h='<div class="lbs">'+P2.map(function(x,i){return '<div class="lb"><b>'+x[8]+'</b><small>'+x[0]+', '+x[1]+'</small><small>Lot '+x[6]+', expires '+x[7]+'</small><small>Bin '+x[5]+'</small><span class="q" id="lq-'+i+'">'+x[3]+' ea</span><div class="bar"></div></div>';}).join('')+'</div>'+
   tbl({t:'Printed',sub:'Dock 1 labels',g:'72px 1fr 62px 70px',head:['Label #','SKU','Bin','Qty'],rows:P2.map(function(x){return [mo(x[8]),mo(x[0]),mo(x[5]),mo(x[3]+' ea')];}).concat([['Total','','','<span class="mono" id="lq-t">'+n0(rec())+' ea</span>',{c:'tot'}]])})+
   kvc('Receiving ticket RT-1186',[['PO','PO-4127, Partially Received'],['Vendor','Larkmoor Naturals'],['Receiver','M. Okafor']]);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'po',target:function(){return $('b-po');},prompt:'Open the client delivery',where:'below',run:function(){S.k=1;render();},
 after:['A client delivery, line by line','PO-4127 from Larkmoor Naturals: 3 lines with lots and expirations. Cedar soap came in 288 of 360.'],pc:'PO-4127 opened'},
{id:'bin',target:function(){return $('b-bin');},prompt:'Choose a bin for the lip balm',where:function(){return ph()?'below':'above';},run:function(){S.k=2;render();},
 after:['Every line gets a bin','Lip balm goes to the empty shelf bin S-02-4. All 3 lines now have a bin.'],pc:'Bin S-02-4 chosen'},
{id:'rev',target:function(){return $('b-rev');},prompt:'Review the receipt',where:'above',run:function(){S.k=3;render();},
 after:['Review before it posts','240 + 600 + 288 = 1,128 units into 3 bins. 72 stay open on the PO.'],pc:'1,128 units to post'},
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive the units',where:'above',run:function(){S.k=4;render();},
 after:['Stock is in the bins','RT-1186 is Recorded. On Hand is now 336, 750 and 288. PO-4127 is Partially Received.'],pc:'RT-1186 Recorded'},
{id:'lbl',target:function(){return $('b-lbl');},prompt:'Print the labels',where:function(){return ph()?'above':'above';},run:function(){S.k=5;render();},
 after:['A label for every lot','3 labels with lot, expiration and bin: 240, 600 and 288 units.'],pc:'3 labels printed'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
