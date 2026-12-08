"""Industrial supply distributors card 3: A sales order from the customer's PO document. The customer's purchase order PDF
is uploaded, a draft sales order is built from it for review (one line matched through the customer's part number
SKU, one line Missing an item), the rep chooses the item, confirms the Ship By and saves, inside the app shell.
Start: Sales, Orders, Create From Document, the file field prefilled with PO_77120_Millbrook.pdf (read only).
Walkthrough: Upload (draft: 4 lines read, 3 Ready, 1 Missing; 259.50 + 79.20 + 48.00 =
$386.70), Choose Item on the Missing line, Select TP-12 (36 at $1.45 = $52.20; $438.90, 120 units), Confirm Ship By
(Dec 15), Save Order (SO-20647 Unfulfilled, Customer PO # 77120). Sums in numbers_check.py."""
SUMMARY = 'A sales order from the customer\'s PO document (a PO PDF becomes a draft sales order for review, one line matched through the customer\'s part number, one Missing line fixed by choosing the item, the Ship By confirmed, then saved)'
ARIA = 'Interactive product screen: upload a customer purchase order PDF, review the draft sales order, choose the item for the one Missing line, confirm the Ship By date, then save the order'
STEPS = 5
STUDIO = dict(lede='A typical order entry from a customer\'s PO document, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Inbox for emailed POs', 'Price check against the PO', 'Ship By rule by customer', 'Missing item report'],
              built_on='Sales orders, items and customers', change='Adds the check, rule or view you describe')
STORY = [('Create from document', 'sal', 'field button', 'top'), ('Draft order', 'sal', 'row button', 'center right'),
         ('Choose item', 'sal', 'row button', 'center'), ('Draft order', 'sal', 'inline button', 'top left'),
         ('Draft order', 'sal', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.fb input.w{width:178px}.shot.ph .fb .fbl{flex:1 1 100%}.shot.ph .fb input.w{width:100%}.shot.ph .fb .go{flex:1 1 100%}.shot.ph .pg>.empt{flex:1 1 auto}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap;align-items:flex-end}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}.fs .bt{padding:2px 8px;font-size:9.4px;margin-left:4px}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw';
var D=[['BRG-6204 BEARING 6204 2RS','BRG-6204','Ball bearing 6204, sealed',30,865],['VB-B62','VB-B62','V belt, B section, 62 in',4,1980],['HC-16SS','HC-16SS','Hose clamp, size 16, stainless',50,96],['PTFE TAPE 1/2 IN','TP-12','Thread seal tape, 1/2 in',36,145]];
var TP=[['TP-12','Thread seal tape, 1/2 in',140],['TP-34','Thread seal tape, 3/4 in',62],['TP-12Y','Gas line tape, 1/2 in, yellow',18]];
var FN='PO_77120_Millbrook.pdf';
var S,WO={0:[['Accepts','PO or invoice, PDF'],['Customer','Matched on upload'],['Result','Draft sales order'],['Review','Before it is saved']],
 1:[['Document',FN],['Customer PO #','77120'],['Ship To','220 Resin Way'],['Price list','Industrial A']],
 2:[['Read as','PTFE TAPE 1/2 IN'],['Qty','36 ea'],['Customer','Millbrook Plastics'],['Search','tape']],
 3:[['Document',FN],['Customer PO #','77120'],['Ship To','220 Resin Way'],['Price list','Industrial A']],
 4:[['Ship By','Dec 15, confirmed'],['Document',FN],['Customer PO #','77120'],['Ship To','220 Resin Way']],
 5:[['Created from',FN],['Ship By','Dec 15'],['Rep','T. Okafor'],['Terms','Net 30']]};
(function(){var x=[['Warehouse','Main branch'],['Entered by','T. Okafor'],['Rep','T. Okafor'],['Terms','Net 30'],['Carrier','Pine Hollow Freight'],['Updated','Dec 8, 15:40']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ok(i){return i<3||S.k>2;}
function amt(){return D.reduce(function(a,d,i){return a+(ok(i)?d[3]*d[4]:0);},0);}
function un(){return D.reduce(function(a,d){return a+d[3];},0);}
function rdy(){return D.filter(function(d,i){return ok(i);}).length;}
function f1(){return fb({lab:'Customer document',id:'iq',v:FN,b:'b-up',bt:'Upload',done:S.k>0?'Uploaded':''});}
function sb(){return S.k>3?'Dec 15 '+cs('c-ok','Ready'):'Dec 15 '+cs('c-warn','Needs Review')+'<button type="button" class="bt" id="b-sb">Confirm</button>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'Create From Document'],t:'Create From Document',chip:null,scr:'Create from document'});
  if(P)h=f1()+'<div class="empt"><b>Upload a customer PO</b><span>A draft sales order is built for you to review.</span></div>'+xw([]);
  else h=f1()+'<div class="empt"><b>No document uploaded</b><span>Upload a customer purchase order or invoice. Sutton builds a draft sales order from it, and nothing is saved until you review it.</span></div>'+
   tbl({t:'Recent orders from documents',g:'70px 1fr 90px 80px',head:['Order','Customer','Customer PO #','Status'],rows:[[mo('SO-20640'),'Northfork Mechanical',mo('NM-3291'),cs('c-warn','Unfulfilled')],[mo('SO-20633'),'Ridgeway Packaging',mo('RP-55140'),cs('c-warn','Partially Fulfilled')],[mo('SO-20622'),'Ridgeway Packaging',mo('RP-55131'),cs('c-ok','Fulfilled')],[mo('SO-20609'),'Cobble Creek Dairy',mo('CC-4418'),cs('c-ok','Fulfilled')],[mo('SO-20601'),'Millbrook Plastics',mo('77104'),cs('c-ok','Fulfilled')]]})+
   '<div class="two">'+kvc('What is read',[['Customer','Name and ship to'],['Lines','Part numbers, qty, price'],['Dates','Ship By'],['Reference','Customer PO #']])+kvc('How lines match',[['Your SKU','Matched'],['No match','You choose the item'],['Saved','Only after review']])+'</div>'+
   act('Customers email POs as PDFs. Upload one and review the draft instead of typing every line.','');}
 else if(k===2){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'New order','Choose Item'],t:'Choose Item',chip:['c-bad','Missing'],scr:'Choose item',back:1});
  if(P)h=vl([['Read as','PTFE TAPE 1/2 IN'],['Qty','36 ea']])+vl(TP.map(function(t,i){return [t[0]+' <span class="mut">'+t[2]+' on hand</span>',i?'':'<button type="button" class="bt" id="b-sel">Select</button>',i?'':'new'];}))+xw([]);
  else h=kvc('From the document',[['Read as','PTFE TAPE 1/2 IN'],['Qty','36 ea'],['Price','$1.45']])+
   tbl({t:'Items',sub:'Search: tape',g:'70px 1fr 64px 60px',head:['SKU','Name','On Hand',''],rows:TP.map(function(t,i){return [mo(t[0]),t[1],mo(t[2]),i?'':'<button type="button" class="bt" id="b-sel">Select</button>',{c:i?'':'new'}];})})+
   act('No SKU matched this line. Pick the item, and the line takes it.','');}
 else if(k<5){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'New order'],t:'New sales order',chip:['c-idle','Draft'],scr:'Draft order',back:1});
  var miss=k<3;
  var tt=[['Lines read','4'],['Ready','<span id="d-r">'+rdy()+' of 4</span>',miss?'':'ok'],['Missing','<span id="d-m">'+(miss?1:0)+'</span>',miss?'bad':'ok'],['Total','<span id="d-t">'+cc(amt())+'</span>']];
  var rows=D.map(function(d,i){var m=i===3&&miss;return [mo(d[0]),m?'<span class="mut">No match</span>':mo(d[1]),m?'':d[2],mo(d[3]),m?'':'<span class="mono" id="d-a'+i+'">'+cc(d[3]*d[4])+'</span>',m?'<button type="button" class="bt" id="b-ch">Choose Item</button>':cs('c-ok','Ready'),{c:m?'hot':i===3&&k===3||i===0?'new':''}];});
  if(P&&k>2)h=vl([['Ship By',sb()],['BRG-6204, VB-B62, HC-16SS','3 '+cs('c-ok','Ready')],['TP-12 <span class="mut">36 ea</span>',cs('c-ok','Ready'),k===3?'new':'']].concat(k===4?[['Total','<b id="d-t">'+cc(amt())+'</b>','tot']]:[]))+(k===4?act('','<button type="button" class="bt pri" id="b-save">Save Order</button>'):'')+xw([]);
  else if(P)h=vl([['Ship By',sb()]])+vl(D.map(function(d,i){var m=i===3&&miss;return [d[1]&&!m?d[1]:'<span class="mut">'+d[0]+'</span>',m?cs('c-bad','Missing')+'<button type="button" class="bt" id="b-ch">Choose Item</button>':d[3]+' '+cs('c-ok','Ready'),m?'hot':''];}).slice(k===4?0:0).concat(k===4?[['Total','<b id="d-t">'+cc(amt())+'</b>','tot']]:[]))+(k===4?act('','<button type="button" class="bt pri" id="b-save">Save Order</button>'):'')+xw([]);
  else h='<div class="fs">'+[['Customer','Millbrook Plastics'],['Ship To','220 Resin Way'],['Customer PO #','77120']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'<span><small>Ship By</small>'+sb()+'</span></div>'+tl(tt)+
   tbl({t:'Lines',sub:'Read from '+FN,g:'1fr 62px 1fr 30px 58px 74px',head:['From document','SKU','Item','Qty','Amount','Status'],rows:rows})+
   (miss?act('3 lines matched your SKUs. The tape line has no match: choose the item before you save.','','bad'):k===3?act('All 4 lines are Ready. Confirm the Ship By before you save.',''):act('4 lines, 120 units, '+cc(amt())+'. Nothing is saved until you choose Save Order.','<button type="button" class="bt pri" id="b-save">Save Order</button>','ok'))+
   kvc('Document',[['File',FN],['Customer','Matched, Millbrook Plastics'],['Uploaded by','T. Okafor']]);}
 else{setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-20647'],t:'SO-20647',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1});
  var t5=[['Lines','4'],['Units','<span id="o-u">'+un()+'</span>'],['Total','<span id="o-t">'+cc(amt())+'</span>'],['Customer PO #','<span id="o-po">77120</span>','ok']];
  if(P)h=g2(t5)+vl([['Ship By','Dec 15'],['Customer','Millbrook Plastics']])+xw([]);
  else h='<div class="fs">'+[['Customer','Millbrook Plastics'],['Ship To','220 Resin Way'],['Ship By','Dec 15'],['Customer PO #','77120']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(t5)+
   tbl({t:'Lines',g:'70px 1fr 40px 66px 62px',head:['SKU','Item','Qty','Amount','Stock'],rows:D.map(function(d){return [mo(d[1]),d[2],mo(d[3]),mo(cc(d[3]*d[4])),cs('c-ok','In Stock')];})})+
   act('Saved from '+FN+'. The order is Unfulfilled and ready for Fulfill.','','ok')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Created from document '+FN,mo('T. Okafor','mut'),{c:'new'}]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'up',target:function(){return $('b-up');},prompt:'Upload the customer PO',where:'below',run:function(){S.k=1;render();},
 after:['A draft order to review','4 lines read: 3 Ready, 1 Missing. The Ready lines come to $386.70.'],pc:'3 Ready, 1 Missing'},
{id:'ch',target:function(){return $('b-ch');},prompt:'Choose the item',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Pick the item for the Missing line','The document says PTFE TAPE 1/2 IN, 36 ea. Pick the item you stock.'],pc:'Pick the tape you stock'},
{id:'sel',target:function(){return $('b-sel');},prompt:'Select TP-12',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Every line is Ready','TP-12, 36 at $1.45 = $52.20. 259.50 + 79.20 + 48.00 + 52.20 = $438.90.'],pc:'4 of 4 Ready, $438.90'},
{id:'sb',target:function(){return $('b-sb');},prompt:'Confirm the Ship By',where:'below',run:function(){S.k=4;render();},
 after:['The Ship By is confirmed','Dec 15, as written on the PO. The draft is ready to save.'],pc:'Ship By Dec 15'},
{id:'save',target:function(){return $('b-save');},prompt:'Save the order',where:'above',run:function(){S.k=5;render();},
 after:['Saved, with their PO number','SO-20647 is Unfulfilled: 4 lines, 120 units, $438.90, Customer PO # 77120.'],pc:'SO-20647, PO # 77120'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
