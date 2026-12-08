"""Lumber distributors card 1: Receive a mill shipment bundle by bundle. A purchase order from the mill, the six bundles
on the truck as receipt lines (the mill's bundle tag is the lot, a yard bay is the bin), the first bundle received on its
own, the other five received with their own labels, and the label sheet, inside the app shell.
Start: Purchasing, Receiving, the PO field prefilled with PO-5530 (read only). Walkthrough: Open PO (832 + 384 = 1,216
pcs ordered, 208 + 208 + 208 + 208 + 128 + 128 = 1,088 pcs on the truck), Receive on bundle OB-71842 (208 pcs, Bay A3),
Receive Units (label LB-40211, 208 of 1,216, DL-2408 on hand 312 + 208 = 520), Receive All (5) (624 + 256 = 880, 1,088
received, 128 pcs open, on hand 1,144 and 352), Print Labels (6). Units are pcs throughout. Sums in numbers_check.py."""
SUMMARY = 'Receive a mill shipment bundle by bundle (each bundle on the truck is its own receipt line with the mill tag as its lot, a yard bay as its bin and its own label)'
ARIA = 'Interactive product screen: open purchase order PO-5530 from the mill, receive the first bundle into Bay A3, receive the other five bundles, then print a label for each bundle'
STEPS = 5
STUDIO = dict(lede='A typical receiving screen for mill shipments, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Short bundle alert', 'Bay suggestion by item', 'Receiving report by mill', 'Label layout for bundles'],
              built_on='Purchase orders, receiving, labels and bins', change='Adds the alert, report or label layout you describe')
STORY = [('Receiving', 'pur', 'field button', 'top'), ('Receipt', 'pur', 'row button', 'center'),
         ('Receive dialog', 'pur', 'primary button', 'bottom right'), ('Receipt', 'pur', 'primary button', 'bottom right'),
         ('Receipt', 'pur', 'link', 'top right')]

CSS = (
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.dlg{max-width:400px;width:100%;align-self:center;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.12)}.dlg .ct{font-size:11.4px}.dlg .hl2{font-size:9.4px;color:#71717A;padding:0 11px 4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 11px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px;font-size:10.2px}'
 '.lbg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.lbl{border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:7px 9px;display:flex;flex-direction:column;gap:2px;font-size:9.2px;min-width:0;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.lbl b{font-family:var(--mn);font-size:11.5px}.lbl span{color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.lbl .bar{height:14px;margin-top:3px;background:repeating-linear-gradient(90deg,#18181B 0 1px,#fff 1px 3px,#18181B 3px 5px,#fff 5px 6px)}'
 '.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .dlg{max-width:none;box-shadow:none;border-radius:8px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .lbl,.pg .ft,.pg .hl2';
var PO=[['DL-2408','2x4 x 8 ft stud',832,208,312],['DL-2616','2x6 x 16 ft',384,128,96]];
var B=[['OB-71842','DL-2408',208,'Bay A3','LB-40211'],['OB-71843','DL-2408',208,'Bay A3','LB-40212'],['OB-71844','DL-2408',208,'Bay A4','LB-40213'],['OB-71845','DL-2408',208,'Bay A4','LB-40214'],['OB-71901','DL-2616',128,'Bay C1','LB-40215'],['OB-71902','DL-2616',128,'Bay C1','LB-40216']];
var EX=[['LB-39977','OB-70511','DL-2408',104,'Bay A3','Nov 21'],['LB-39981','OB-70512','DL-2408',208,'Bay A4','Nov 21'],['LB-39990','OB-70620','DL-2616',96,'Bay C1','Nov 24']];
var S,WO={0:[['Mill POs open','3'],['Next truck','PO-5524, Dec 9'],['Yard','Main yard'],['Receiving dock','Gate 2'],['Received this week','2 POs'],['Bundles this week','9'],['Buyer','J. Okafor'],['Labels','One per bundle']],
1:[['Vendor','Osprey Bend Mill'],['Expected','Dec 8'],['Ticket','RT-1193'],['Bins','Bays A3, A4, C1'],['Buyer','J. Okafor'],['Carrier','Mill truck'],['Terms','Net 30'],['Yard','Main yard']],
2:[['In Bay A3 now','LB-39977, 104 pcs'],['Ticket','RT-1193'],['Vendor','Osprey Bend Mill'],['Received by','D. Brandt'],['Bundles left','5'],['Yard','Main yard'],['Terms','Net 30'],['Buyer','J. Okafor']],
3:[['Label','LB-40211'],['DL-2408 on hand','520 pcs'],['Bundles left','5'],['Ticket','RT-1193'],['Vendor','Osprey Bend Mill'],['Received by','D. Brandt'],['Yard','Main yard'],['Buyer','J. Okafor']],
4:[['DL-2408 on hand','1,144 pcs'],['DL-2616 on hand','352 pcs'],['Open on PO','128 pcs'],['Ticket','RT-1193'],['Vendor','Osprey Bend Mill'],['Received by','D. Brandt'],['Received','Dec 8, 10:42'],['Buyer','J. Okafor']],
5:[['PO','PO-5530'],['Bays','A3, A4, C1'],['Open on PO','128 pcs'],['Ticket','RT-1193'],['Printed by','D. Brandt'],['Received','Dec 8'],['Vendor','Osprey Bend Mill'],['Yard','Main yard']]};
(function(){var x=[['Company','Tamarack Flats Lumber'],['Stock UoM','pcs'],['Updated','Dec 8, 10:42']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function rc(i){return S.k>=4||(S.k>=3&&i===0);}
function rcv(sku){return B.reduce(function(a,b,i){return a+(rc(i)&&(!sku||b[1]===sku)?b[2]:0);},0);}
function nrc(){return B.filter(function(b,i){return rc(i);}).length;}
function ord(){return PO.reduce(function(a,p){return a+p[2];},0);}
function rest(){return B.slice(1).reduce(function(a,b){return a+b[2];},0);}
function pcs(n){return n0(n)+' pcs';}
function lst(p){var r=rcv(p[0]);return r>=p[2]?cs('c-ok','Received'):'<span class="mono'+(r?' red':' mut')+'">'+pcs(p[2]-r)+' open</span>';}
function f1(){return fb({lab:'Purchase order',id:'iq',v:'PO-5530',b:'b-op',bt:'Open PO',done:S.k>0?'Opened':''});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=f1()+vl([['PO-5524 <span class="mut">Kestrel Panel</span>','Dec 9'],['PO-5527 <span class="mut">Harlan Fastener</span>','Dec 10']])+xw([]);
  else h=f1()+tl([['Expected today','1'],['Expected this week','3'],['Lines still open','1'],['Received this week','2']])+
   tbl({t:'Other open POs',g:'70px 1fr 60px 60px 110px',head:['PO','Vendor','Expected','Lines','Received'],rows:[[mo('PO-5524'),'Kestrel Panel Works',mo('Dec 9'),mo('3'),mo('0 of 3 lines','mut')],[mo('PO-5527'),'Harlan Fastener Supply',mo('Dec 10'),mo('5'),mo('0 of 5 lines','mut')],[mo('PO-5508'),'Osprey Bend Mill',mo('Nov 28'),mo('2'),mo('1 of 2 lines')]]})+
   tbl({t:'Recent receipts',g:'70px 70px 1fr 90px',head:['Ticket','PO','Received','By'],rows:[[mo('RT-1188'),mo('PO-5519'),'Dec 5, 4 bundles, 4 labels',mo('D. Brandt','mut')],[mo('RT-1184'),mo('PO-5516'),'Dec 3, 2 lines, 7 labels',mo('D. Brandt','mut')]]})+
   tbl({t:'Lumber bays',sub:'Labels in stock, oldest first',g:'60px 72px 72px 1fr 70px',head:['Bin','Label #','Lot','SKU','Qty'],rows:EX.map(function(e){return [e[4],mo(e[0]),mo(e[1]),mo(e[2]),mo(pcs(e[3]))];})});}
 else if(k===2){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5530','Receive'],t:'Receive Units',chip:null,scr:'Receive dialog',back:1});
  var b=B[0],fd=[['Item',b[1]+', '+PO[0][1]],['Purchase order','PO-5530, line 1'],['Quantity','<span id="d-q">'+pcs(b[2])+'</span>'],['Lot','<span id="d-l">'+b[0]+'</span>'],['Bin','<span id="d-b">'+b[3]+'</span>'],['Label #','Assigned on receive']];
  if(P)h=vl(fd.slice(2).map(function(x){return [x[0],x[1]];}))+act('','<button type="button" class="bt pri" id="b-ru">Receive Units</button>')+xw([]);
  else h='<div class="cd dlg"><div class="ct">Receive Units<span class="mut">Bundle 1 of 6</span></div><div class="hl2">The lot is the mill bundle tag. Each bundle becomes its own label.</div>'+kv(fd)+
   '<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-ru">Receive Units</button></div></div>'+
   tbl({t:'DL-2408 in the yard now',sub:'Oldest first',g:'72px 72px 1fr 60px 60px',head:['Label #','Lot','Received','Bin','Qty'],rows:EX.filter(function(e){return e[2]==='DL-2408';}).map(function(e){return [mo(e[0]),mo(e[1]),mo(e[5]),e[4],mo(pcs(e[3]))];})});}
 else if(k===5){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5530','Labels'],t:'Labels for PO-5530',chip:['c-ok','6 labels'],scr:'Labels',back:1});
  if(P)h=vl(B.map(function(b,i){return [b[4]+' <span class="mut">'+b[0]+'</span>','<span id="lb-'+i+'">'+pcs(b[2])+'</span>, '+b[3]];}).concat([['Total','<b id="lb-t">'+pcs(rcv())+'</b>','tot']]))+xw([]);
  else h='<div class="lbg">'+B.map(function(b,i){return '<div class="lbl"><b>'+b[4]+'</b><span>Lot '+b[0]+'</span><span>'+b[1]+', '+(b[1]==='DL-2408'?PO[0][1]:PO[1][1])+'</span><span><span id="lb-'+i+'">'+pcs(b[2])+'</span>, '+b[3]+'</span><span>PO-5530, Dec 8</span><div class="bar"></div></div>';}).join('')+'</div>'+
   act('6 labels, one per bundle: <b class="mono" id="lb-t">'+pcs(rcv())+'</b> in Bays A3, A4 and C1. Picks take the oldest label first.','','ok')+
   tbl({t:'Still open on PO-5530',g:'70px 1fr 80px 110px',head:['SKU','Item','Ordered','Open'],rows:[[mo('DL-2616'),PO[1][1]+', 1 bundle',mo(pcs(PO[1][2])),'<span class="mono red">'+pcs(ord()-rcv())+'</span>']]});}
 else{var pa=k>3?'<button type="button" class="lk" id="l-pr">Print Labels (6)</button>':'';
  setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5530'],t:'PO-5530',chip:null,scr:'Receipt',back:1,pa:P?'':pa});
  var tt=[['Ordered','<span id="t-o">'+pcs(ord())+'</span>'],['Received','<span id="t-r">'+pcs(rcv())+'</span>',k>2?'hl':''],['Open','<span id="t-op">'+pcs(ord()-rcv())+'</span>',k>3?'bad':''],['Bundles','<span id="t-b">'+nrc()+' of 6</span>']];
  if(P){var rows=PO.map(function(p,i){return [p[0],'<span id="rv-'+i+'">'+n0(rcv(p[0]))+' of '+n0(p[2])+'</span> pcs',k>3?(rcv(p[0])>=p[2]?'ok':'hot'):''];});
   if(k===1)rows=rows.concat([[B[0][0]+' <span class="mut">'+pcs(B[0][2])+'</span>','<button type="button" class="bt" id="b-r1">Receive</button>'],['5 more bundles','880 pcs']]);
   else if(k===3)rows=rows.concat([[B[0][0]+' <span class="mut">'+B[0][4]+'</span>',cs('c-ok','Received'),'ok'],['5 more bundles','<span class="mut">On the truck</span>']]);
   else rows=rows.concat([['Labels','<b>6</b>, '+pcs(rcv()),'tot']]);
   h=vl(rows)+(k===3?act('','<button type="button" class="bt pri" id="b-all">Receive All (5)</button>'):k>3?act('',pa):'')+xw([]);}
  else{h='<div class="fs">'+[['Vendor','Osprey Bend Mill'],['Expected','Dec 8'],['Receiving ticket','RT-1193'],['Ship To','Main yard']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   tbl({t:'PO lines',g:'62px 1fr 64px 64px 64px 104px',head:['SKU','Item','Ordered','Received','On Hand','Status'],rows:PO.map(function(p,i){return [mo(p[0]),p[1],mo(pcs(p[2])),'<span class="mono" id="rv-'+i+'">'+pcs(rcv(p[0]))+'</span>','<span class="mono" id="oh-'+i+'">'+pcs(p[4]+rcv(p[0]))+'</span>',lst(p),{c:k>3&&rcv(p[0])<p[2]?'hot':''}];})})+
   tbl({t:'Bundles on this truck',sub:'One receipt line per mill bundle tag',g:'70px 62px 58px 52px 1fr 92px',head:['Lot','SKU','Qty','Bin','Label #',''],rows:B.map(function(b,i){var r=rc(i),fresh=(k===3&&i===0)||(k===4&&i>0);
    return [mo(b[0]),mo(b[1]),mo(pcs(b[2])),b[3],r?mo(b[4]):'<span class="mut">On receive</span>',r?cs('c-ok','Received'):(i===0&&k===1?'<button type="button" class="bt" id="b-r1">Receive</button>':'<span class="mut">On the truck</span>'),{c:fresh?'new':''}];})})+
   (k===1?act('Six bundles came on the truck. Receive each one: its tag becomes the lot and it gets its own label.',''):k===3?act('LB-40211 is in Bay A3. The other five bundles are lined up with their tags and bays.','<button type="button" class="bt pri" id="b-all">Receive All (5)</button>'):act('All six bundles are in, each with its own label. One DL-2616 bundle did not ship: 128 pcs stay open on the PO.','','ok'));}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'op',target:function(){return $('b-op');},prompt:'Open the mill PO',where:'below',run:function(){S.k=1;render();},
 after:['A truck from the mill, six bundles','PO-5530: 832 + 384 = 1,216 pcs ordered. Six bundle tags came on the truck, 1,088 pcs.'],pc:'6 bundles, 1,088 pcs on the truck'},
{id:'r1',target:function(){return $('b-r1');},prompt:'Receive the first bundle',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Receive the first bundle','Tag OB-71842 is the lot: 208 pcs of DL-2408 into Bay A3.'],pc:'OB-71842, 208 pcs to Bay A3'},
{id:'ru',target:function(){return $('b-ru');},prompt:'Receive the units',where:'above',run:function(){S.k=3;render();},
 after:['One bundle, one label','OB-71842 is label LB-40211 in Bay A3. 208 of 1,216 pcs received, DL-2408 on hand 520.'],pc:'LB-40211, 208 of 1,216 pcs'},
{id:'all',target:function(){return $('b-all');},prompt:'Receive the other five',where:'above',run:function(){S.k=4;render();},
 after:['Every bundle keeps its own tag','624 + 256 = 880 pcs more, 1,088 in all. One 2x6 bundle did not ship: 128 pcs stay open.'],pc:'1,088 received, 128 pcs open'},
{id:'pr',target:function(){return $('l-pr');},prompt:'Print the bundle labels',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['A label for each bundle','208 + 208 + 208 + 208 + 128 + 128 = 1,088 pcs across Bays A3, A4 and C1.'],pc:'6 labels, 1,088 pcs'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
