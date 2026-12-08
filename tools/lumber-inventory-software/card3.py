"""Lumber distributors card 3: Buy in board feet, receive as pieces. A mill PO priced and ordered in board feet (the
vendor item's purchase unit), the vendor item that holds the conversion to the stock unit, the receipt where each bundle
shows its board feet and the pieces it adds, and the item's stock in pieces, inside the app shell. Purchase side only.
Start: Purchasing, Receiving, the PO field prefilled with PO-5541 (read only). Walkthrough: Open PO (4,096 + 3,072 =
7,168 bf, 3,604.48 + 2,887.68 = $6,492.16), open the DL-2616 vendor item (purchase UoM bf, 16 bf = 1 pcs), Receive
PO-5541 (2,048 bf = 128 pcs per DL-2616 bundle, 1,536 bf = 96 pcs per DL-2812 bundle), Receive All (4) (448 pcs, cost per
pcs $0.88 x 16 = $14.08 and $0.94 x 16 = $15.04), Open Item DL-2616 (352 + 256 = 608 pcs). Sums in numbers_check.py."""
SUMMARY = 'Buy in board feet, receive as pieces (a mill PO in board feet, the vendor item that converts its purchase unit to the stock unit, and the receipt that adds pieces to stock)'
ARIA = 'Interactive product screen: open purchase order PO-5541 in board feet, see the vendor item conversion of 16 board feet to one piece, receive the four bundles as pieces, then open the item stock in pieces'
STEPS = 5
STUDIO = dict(lede='A typical purchase unit setup and receipt, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Conversion check on new vendor items', 'PO summary in both units', 'Mill price history', 'Receipt variance alert'],
              built_on='Vendor items, purchase orders and receiving', change='Adds the check, summary or alert you describe')
STORY = [('Receiving', 'pur', 'field button', 'top'), ('Purchase order', 'pur', 'link', 'center'),
         ('Vendor item', 'inv', 'link', 'top right'), ('Receipt', 'pur', 'primary button', 'bottom right'),
         ('Receipt', 'pur', 'row button', 'center left')]

CSS = (
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.cv{display:flex;align-items:center;justify-content:center;gap:14px;padding:12px;font-family:var(--mn);font-size:15px;font-weight:600}.cv i{font-style:normal;color:#A1A1AA;font-size:12px}.cv small{display:block;font-family:Inter,sans-serif;font-size:9px;font-weight:400;color:#71717A;text-align:center}'
 '.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.vl .vr .lk{font-size:10.4px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .cv{font-size:13px;padding:8px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .cv';
var BFP=16;
var L=[['DL-2616','2x6 x 16 ft',4096,88,352],['DL-2812','2x8 x 12 ft',3072,94,64]];
var B=[['OB-72210','DL-2616',2048,128,'Bay C1','LB-40231'],['OB-72211','DL-2616',2048,128,'Bay C1','LB-40232'],['OB-72230','DL-2812',1536,96,'Bay C2','LB-40233'],['OB-72231','DL-2812',1536,96,'Bay C2','LB-40234']];
var LB=[['LB-39990','OB-70620',96,'Bay C1','Nov 24',0],['LB-40215','OB-71901',128,'Bay C1','Dec 8',0],['LB-40216','OB-71902',128,'Bay C1','Dec 8',0],['LB-40231','OB-72210',128,'Bay C1','Dec 10',1],['LB-40232','OB-72211',128,'Bay C1','Dec 10',1]];
var S,WO={0:[['Mill POs open','2'],['Next truck','PO-5541, Dec 10'],['Purchase UoM','From the vendor item'],['Stock UoM','pcs'],['Yard','Main yard'],['Receiving dock','Gate 2'],['Buyer','J. Okafor'],['Labels','One per bundle']],
1:[['Vendor','Osprey Bend Mill'],['Expected','Dec 10'],['Ordered in','bf'],['Stocked in','pcs'],['Buyer','J. Okafor'],['Terms','Net 30'],['Carrier','Mill truck'],['Yard','Main yard']],
2:[['Vendor SKU','OBM-2616'],['Lead time','9 days'],['Preferred','Yes'],['On hand','352 pcs'],['Min stock','300 pcs'],['Category','Dimensional lumber'],['Buyer','J. Okafor'],['Yard','Main yard']],
3:[['Bundles','4'],['Ticket','RT-1201'],['Vendor','Osprey Bend Mill'],['Received by','D. Brandt'],['Stock UoM','pcs'],['Purchase UoM','bf'],['Yard','Main yard'],['Buyer','J. Okafor']],
4:[['DL-2616 on hand','608 pcs'],['DL-2812 on hand','256 pcs'],['Cost per pcs','From the PO'],['Ticket','RT-1201'],['Received by','D. Brandt'],['Received','Dec 10, 09:15'],['Vendor','Osprey Bend Mill'],['Buyer','J. Okafor']],
5:[['Stock UoM','pcs'],['Labels','5'],['Oldest','LB-39990, Nov 24'],['Min stock','300 pcs'],['Vendor','Osprey Bend Mill'],['Purchase UoM','bf'],['Category','Dimensional lumber'],['Yard','Main yard']]};
(function(){var x=[['Company','Tamarack Flats Lumber'],['Updated','Dec 10, 09:15']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function bf(n){return n0(n)+' bf';}
function pcs(n){return n0(n)+' pcs';}
function rcvd(){return S.k>=4;}
function amt(x){return x[2]*x[3];}
function tot(){return L.reduce(function(a,x){return a+amt(x);},0);}
function tbf(){return L.reduce(function(a,x){return a+x[2];},0);}
function tpc(){return L.reduce(function(a,x){return a+x[2]/BFP;},0);}
function f1(){return fb({lab:'Purchase order',id:'iq',v:'PO-5541',b:'b-op',bt:'Open PO',done:S.k>0?'Opened':''});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=f1()+vl([['PO-5547 <span class="mut">Kestrel Panel</span>','Dec 12'],['PO-5549 <span class="mut">Harlan Fastener</span>','Dec 15']])+xw([]);
  else h=f1()+tl([['Expected today','1'],['Expected this week','3'],['Lines still open','0'],['Received this week','1']])+
   tbl({t:'Other open POs',g:'70px 1fr 60px 60px 110px',head:['PO','Vendor','Expected','Lines','Received'],rows:[[mo('PO-5547'),'Kestrel Panel Works',mo('Dec 12'),mo('4'),mo('0 of 4 lines','mut')],[mo('PO-5549'),'Harlan Fastener Supply',mo('Dec 15'),mo('6'),mo('0 of 6 lines','mut')]]})+
   tbl({t:'Recent receipts',g:'70px 70px 1fr 90px',head:['Ticket','PO','Received','By'],rows:[[mo('RT-1193'),mo('PO-5530'),'Dec 8, 6 bundles, 6 labels',mo('D. Brandt','mut')],[mo('RT-1188'),mo('PO-5519'),'Dec 5, 4 bundles, 4 labels',mo('D. Brandt','mut')],[mo('RT-1184'),mo('PO-5516'),'Dec 3, 2 lines, 7 labels',mo('D. Brandt','mut')],[mo('RT-1179'),mo('PO-5511'),'Nov 28, 3 bundles, 3 labels',mo('D. Brandt','mut')]]})+
   kvc('Units on mill POs',[['Ordered and priced in','The vendor item purchase UoM'],['Received into stock in','The item stock UoM'],['Converted by','The rate on the vendor item']]);}
 else if(k===1){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-5541'],t:'PO-5541',chip:null,scr:'Purchase order',back:1});
  if(P)h=vl(L.map(function(x,i){return [x[0],bf(x[2])+' at '+cc(x[3])];}).concat([['Total','<b id="p-t">'+cc(tot())+'</b>','tot'],['DL-2616 vendor item','<button type="button" class="lk" id="l-vi">16 bf = 1 pcs</button>']]))+xw([]);
  else h='<div class="fs">'+[['Vendor','Osprey Bend Mill'],['Expected','Dec 10'],['Ship To','Main yard'],['Terms','Net 30']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tl([['Lines','2'],['Ordered','<span id="p-bf">'+bf(tbf())+'</span>'],['Total','<span id="p-t">'+cc(tot())+'</span>','hl'],['Received','0 of 2 lines']])+
   tbl({t:'Lines',sub:'In the vendor’s purchase unit',g:'62px 1fr 70px 70px 80px 96px',head:['SKU','Item','Qty','Price','Amount','Vendor Item'],rows:L.map(function(x,i){return [mo(x[0]),x[1],'<span class="mono" id="p-q'+i+'">'+bf(x[2])+'</span>',mo(cc(x[3])+' / bf'),'<span class="mono" id="p-a'+i+'">'+cc(amt(x))+'</span>',i?mo('16 bf = 1 pcs','mut'):'<button type="button" class="lk" id="l-vi">16 bf = 1 pcs</button>'];}).concat([['Total','','<span class="mono">'+bf(tbf())+'</span>','','<span class="mono">'+cc(tot())+'</span>','',{c:'tot'}]])})+
   act('Osprey Bend Mill prices lumber in board feet, so the PO is in bf. Stock stays in pcs.','')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 1'),'PO created from the mill price sheet',mo('J. Okafor','mut')],[mo('Dec 2'),'Sent to Osprey Bend Mill',mo('J. Okafor','mut')]]});}
 else if(k===2){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'DL-2616','Vendors'],t:'DL-2616 vendors',chip:null,scr:'Vendor item',back:1,pa:P?'':'<button type="button" class="lk" id="l-rc">Receive PO-5541</button>'});
  var cvh='<div class="cd cv"><span><small>Purchase UoM</small>16 bf</span><i>=</i><span><small>Stock UoM</small>1 pcs</span></div>';
  if(P)h=cvh+vl([['Vendor','Osprey Bend Mill'],['Purchase price','$0.88 / bf'],['Stock UoM','pcs']])+act('','<button type="button" class="lk" id="l-rc">Receive PO-5541</button>')+xw([]);
  else h=cvh+'<div class="two">'+kvc('Osprey Bend Mill',[['Vendor SKU','OBM-2616'],['Purchase UoM','bf'],['Purchase price','$0.88 / bf'],['Conversion','<span id="v-cv">16 bf = 1 pcs</span>'],['Lead time','9 days']])+kvc('DL-2616, 2x6 x 16 ft',[['Stock UoM','pcs'],['On hand','<span id="v-oh">352 pcs</span>'],['Min stock','300 pcs'],['Tracking','Label per bundle'],['Preferred vendor','Osprey Bend Mill']])+'</div>'+
   act('Set once on the vendor item. POs to this mill are in bf; receiving puts pcs into stock.','')+
   tbl({t:'Other vendors for DL-2616',g:'1fr 80px 110px 80px',head:['Vendor','Purchase UoM','Conversion','Price'],rows:[['Halden Valley Timber',mo('pcs'),mo('1 pcs = 1 pcs'),mo('$15.20 / pcs')]]});}
 else{var r=rcvd();setNav({m:r&&k>4?'inv':'pur',bc:k>4?['Inventory',['Items','cb-it'],'DL-2616']:['Purchasing',['Receiving','cb-rc'],'PO-5541'],t:k>4?'DL-2616':'Receive PO-5541',chip:null,scr:k>4?'Item':'Receipt',back:1});
  if(k>4){var oh=LB.reduce(function(a,x){return a+x[2];},0);
   if(P)h=vl(LB.map(function(x,i){return [x[0]+' <span class="mut">'+x[4]+'</span>','<span id="i-'+i+'">'+pcs(x[2])+'</span>',x[5]?'ok':''];}).concat([['On hand','<b id="i-oh">'+pcs(oh)+'</b>','tot']]))+xw([]);
   else h=tl([['On hand','<span id="i-oh">'+pcs(oh)+'</span>','ok'],['Stock UoM','pcs'],['Labels','5'],['Last cost','<span id="i-c">$14.08 / pcs</span>']])+
    tbl({t:'Labels',sub:'Oldest first',g:'72px 72px 58px 64px 1fr 80px',head:['Label #','Lot','Bin','Received','Qty','Cost'],rows:LB.map(function(x,i){return [mo(x[0]),mo(x[1]),x[3],mo(x[4]),'<span class="mono" id="i-'+i+'">'+pcs(x[2])+'</span>',mo(x[5]?'$14.08 / pcs':'','mut'),{c:x[5]?'new':''}];})})+
    act('352 + 256 = 608 pcs. Bought in bf, counted, picked and costed in pcs.','','ok');}
  else{var sub=r?'Received':'Lot is the mill bundle tag';
   if(P){h=vl(B.map(function(b,i){return [b[0]+' <span class="mut">'+bf(b[2])+'</span>','<span id="r-'+i+'">'+pcs(b[3])+'</span>'+(r?'':''),r?'ok':''];}).concat([['Total','<b id="r-t">'+pcs(tpc())+'</b>','tot']]))+act('Rate on the vendor item: 16 bf = 1 pcs','')+(r?act('','<button type="button" class="bt" id="b-it">Open Item DL-2616</button>'):act('','<button type="button" class="bt pri" id="b-all">Receive All (4)</button>'))+xw([]);}
   else{h=tl([['Ordered','<span id="r-bf">'+bf(tbf())+'</span>'],['Into stock','<span id="r-t">'+pcs(tpc())+'</span>','hl'],['Bundles','<span id="r-n">'+(r?4:0)+' of 4</span>',r?'ok':''],['Rate','16 bf = 1 pcs']])+
    tbl({t:'Bundles on this truck',sub:sub,g:'68px 60px 64px 58px 50px 1fr',head:['Lot','SKU','Purchase','Into Stock','Bin',r?'Label #, cost':''],rows:B.map(function(b,i){var x=b[1]==='DL-2616'?L[0]:L[1];return [mo(b[0]),mo(b[1]),mo(bf(b[2])),'<span class="mono" id="r-'+i+'">'+pcs(b[3])+'</span>',b[4],r?mo(b[5]+', '+cc(x[3]*BFP)+' / pcs'):'<span class="mut">On the truck</span>',{c:r?'new':''}];})})+
    tbl({t:'PO lines',g:'62px 1fr 74px 70px 74px 96px',head:['SKU','Item','Ordered','Received','On Hand',''],rows:L.map(function(x,i){return [mo(x[0]),x[1],mo(bf(x[2])),'<span class="mono" id="r-l'+i+'">'+pcs(r?x[2]/BFP:0)+'</span>','<span class="mono" id="r-oh'+i+'">'+pcs(x[4]+(r?x[2]/BFP:0))+'</span>',r&&i===0?'<button type="button" class="bt" id="b-it">Open Item</button>':(r?cs('c-ok','Received'):'')];})})+
    (r?act('7,168 bf in, 448 pcs into stock. Cost per pcs is the PO price x 16.','','ok'):act('Each bundle shows the bf on the PO and the pcs it adds to stock.','<button type="button" class="bt pri" id="b-all">Receive All (4)</button>'));}}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'op',target:function(){return $('b-op');},prompt:'Open the mill PO',where:'below',run:function(){S.k=1;render();},
 after:['Bought in board feet','PO-5541: 4,096 + 3,072 = 7,168 bf at the mill price per bf, $6,492.16.'],pc:'7,168 bf, $6,492.16'},
{id:'vi',target:function(){return $('l-vi');},prompt:'Open the vendor item',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['The vendor item holds the conversion','Osprey Bend Mill supplies DL-2616 in bf. Stock is in pcs: 16 bf = 1 pcs.'],pc:'16 bf = 1 pcs'},
{id:'rc',target:function(){return $('l-rc');},prompt:'Receive the PO',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Received as pieces','Each bundle shows its bf and the pcs it adds: 2,048 bf = 128 pcs, 1,536 bf = 96 pcs.'],pc:'2,048 bf in, 128 pcs'},
{id:'all',target:function(){return $('b-all');},prompt:'Receive all four bundles',where:'above',run:function(){S.k=4;render();},
 after:['Stock in pcs, cost per piece','448 pcs received. Cost per pcs is the PO price x 16: $0.88 x 16 = $14.08.'],pc:'448 pcs, $14.08 per pcs'},
{id:'it',target:function(){return $('b-it');},prompt:'Open the item',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['On hand in one unit','DL-2616: 352 + 256 = 608 pcs on hand, oldest label first.'],pc:'608 pcs on hand'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
