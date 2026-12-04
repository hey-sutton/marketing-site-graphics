"""Wholesale distributors card 2: Keep QuickBooks, move operations. Items, customers, vendors and price lists come across
from QuickBooks Enterprise, three items are reviewed before import, the first order on the imported price list is
invoiced, reviewed and posted back to QuickBooks, inside the app shell.
Start: Settings, Import, the source field prefilled with QuickBooks Enterprise (read only). Walkthrough: Load Records
(1,284 items, 316 customers, 42 vendors, 7 price lists = 1,649; 1,646 ready, 3 need review), open Needs Review (3 items
get stock UoM cs from their QuickBooks unit; 1,281 + 3 = 1,284 ready), Import All (4), open the invoice for SO-10501
(12 x 64.80 + 10 x 42.00 + 8 x 26.40 = $1,408.80 on price list Clinics B), Post Invoice (Recorded, invoice 10501 in
QuickBooks). Sums in numbers_check.py."""
SUMMARY = 'Keep QuickBooks, move operations (items, customers, vendors and price lists imported from QuickBooks Enterprise with a review step, then the first order invoiced, reviewed and posted back to QuickBooks)'
ARIA = 'Interactive product screen: load records from QuickBooks Enterprise, review the three items that need a stock unit, import all four record types, then review and post the invoice for sales order SO-10501 to QuickBooks'
STEPS = 5
STUDIO = dict(lede='A typical import and invoice review, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Map a custom field', 'Invoice batch by day', 'Price list check on import', 'Unposted invoice alert'],
              built_on='Items, customers, price lists and invoices', change='Adds the mapping, check or alert you describe')
STORY = [('Import', 'set', 'field button', 'top'), ('Import review', 'set', 'status chip', 'center right'),
         ('Import review', 'set', 'primary button', 'bottom right'), ('Imported', 'set', 'row button', 'center left'),
         ('Invoice', 'sal', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.chb{border:0;cursor:pointer;font:inherit;font-size:9.2px}.chb:hover,.chb.fakehover{box-shadow:0 0 0 2px #FCD34D}'
 '.fb input.w{width:170px}.shot.ph .fb .fbl{flex:1 1 100%}.shot.ph .fb input.w{width:100%}.shot.ph .fb .go{flex:1 1 100%}.own{display:grid;grid-template-columns:1fr 1fr;gap:10px}.own .cd{padding-bottom:4px}.shot.ph .pg>.empt{flex:1 1 auto}'
 '.vl .vr .chb{height:30px;padding:0 10px;font-size:10.2px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .own';
var REC=[['Items',1284,3],['Customers',316,0],['Vendors',42,0],['Price lists',7,0]];
var FIX=[['JS-SPR','Spray bottle, 32 oz, case of 24','Case'],['WP-HD','Wiper, heavy duty, case of 300','Case'],['LN-4038','Can liner, 40 x 48, case of 100','Case']];
var INV=[['GL-NM','Nitrile gloves, medium, case of 1,000',12,6480],['HS-8','Hand soap refill, 800 ml, case of 12',10,4200],['PT-6R','Paper towels, 6 roll case',8,2640]];
var S,WO={0:[['Company file','Marlow Creek Supply'],['Last sync','Never'],['Records','Items, customers, vendors'],['Also','Price lists'],['Review','Before import'],['Invoices post to','QuickBooks'],['Payments','In QuickBooks'],['Ledger','In QuickBooks']],1:[['Ready','1,646'],['Customers','316 Ready'],['Vendors','42 Ready'],['Price lists','7 Ready'],['Source','QuickBooks Enterprise'],['Needs Review','3 items'],['Reason','No stock unit'],['Loaded by','M. Ortiz'],['Loaded','Dec 4, 09:10']],2:[['Stock UoM','cs, from Case'],['Customers','316 Ready'],['Vendors','42 Ready'],['Price lists','7 Ready'],['Records','1,649 Ready'],['Source','QuickBooks Enterprise'],['Reviewed by','M. Ortiz'],['Imported','Not yet']],3:[['Price lists','7'],['Vendors','42'],['Invoices post to','QuickBooks'],['Imported by','M. Ortiz'],['Imported','Dec 4, 09:14'],['First order','SO-10501'],['Shipped','Dec 3'],['Ledger','In QuickBooks']],4:[['Customer','Westfall Clinic Group'],['Price list','Clinics B'],['Shipped','Dec 3'],['Terms','Net 30'],['Posts to','QuickBooks Enterprise'],['Items matched','3 by SKU'],['Cases','30'],['Rep','R. Delgado']],5:[['Customer','Westfall Clinic Group'],['Price list','Clinics B'],['Payment','Tracked in QuickBooks'],['Posted by','M. Ortiz'],['Posted','Dec 4, 09:16'],['Terms','Net 30'],['Cases','30'],['Rep','R. Delgado']]};
(function(){var x=[['Company','Marlow Creek Supply'],['Warehouse','Main warehouse'],['Accounting','QuickBooks Enterprise'],['Operations','Sutton']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function all(){return REC.reduce(function(a,r){return a+r[1];},0);}
function rev(){return S.k>1?0:REC.reduce(function(a,r){return a+r[2];},0);}
function inv(){return INV.reduce(function(a,x){return a+x[2]*x[3];},0);}
function f1(){return fb({lab:'Source',id:'iq',v:'QuickBooks Enterprise',b:'b-ld',bt:'Load Records',done:S.k>0?'Loaded':''});}
function owns(){return '<div class="own">'+kvc('Sutton owns',[['Items and stock','Bins, labels, UoM'],['Orders','Pick, pack, ship'],['Purchasing','POs and receiving']])+kvc('QuickBooks keeps',[['Invoices','Posted from Sutton'],['Payments','Recorded in QuickBooks'],['Ledger','Your accountant']])+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'set',bc:['Settings','Import'],t:'Import',chip:['c-idle','QuickBooks'],scr:'Import'});
  if(P)h=f1()+'<div class="empt"><b>Load records to review them</b><span>Items, customers, vendors and price lists.</span></div>'+xw([]);
  else h=f1()+'<div class="empt"><b>No records loaded</b><span>Load items, customers, vendors and price lists from QuickBooks Enterprise. You review them before anything is imported.</span></div>'+owns()+
   tbl({t:'What comes across',sub:'From QuickBooks Enterprise',g:'100px 1fr',head:['Record','Fields'],rows:[['Items','SKU, name, unit, cost, sales price'],['Customers','Contacts, ship to, terms, price list'],['Vendors','Contacts, terms, items supplied'],['Price lists','Customer, item, price']]})+
   tbl({t:'Import history',g:'80px 1fr 90px',head:['Date','Records','By'],rows:[[mo('Nov 20'),'Test file, 25 items',mo('M. Ortiz','mut')]]});}
 else if(k<3){var dn=k>1;setNav({m:'set',bc:['Settings',['Import','cb-im'],'Review'],t:'Import review',chip:dn?['c-ok','Ready']:['c-warn','Needs Review'],scr:'Import review',back:P?1:0});
  var tt=[['Records','<span id="r-all">'+n0(all())+'</span>'],['Ready','<span id="r-rdy">'+n0(all()-rev())+'</span>',dn?'ok':''],['Needs Review','<span id="r-rv">'+rev()+'</span>',dn?'':'hl'],['Record types','4']];
  if(P){if(!dn)h=vl(REC.map(function(r,i){return [r[0],n0(r[1])+' '+(r[2]?'<button type="button" class="ch c-warn chb" id="b-rv">Needs Review '+r[2]+'</button>':cs('c-ok','Ready')),''];}))+xw([['Ready','1,646']]);
   else h=vl(FIX.map(function(x){return [x[0],'Case to <b>cs</b>','ok'];}).concat([['Items','<b id="it-r">1,284</b> Ready','tot']]))+act('','<button type="button" class="bt pri" id="b-imp">Import All (4)</button>')+xw([]);}
  else{h=tl(tt)+tbl({t:'From QuickBooks Enterprise',sub:'Nothing is imported until you choose Import All',g:'1fr 80px 70px 120px',head:['Record','Records','Ready','Status'],rows:REC.map(function(r,i){var nr=dn?0:r[2];return [r[0],mo(n0(r[1])),'<span class="mono" id="'+(i?'':'it-r')+'">'+n0(r[1]-nr)+'</span>',nr?'<button type="button" class="ch c-warn chb" id="b-rv">Needs Review '+nr+'</button>':cs('c-ok','Ready'),{c:i===0&&dn?'new ok':''}];})});
   if(dn)h+=tbl({t:'Reviewed: stock UoM',sub:'Mapped from the QuickBooks unit',g:'76px 1fr 100px 80px',head:['SKU','Item','QuickBooks unit','Stock UoM'],rows:FIX.map(function(x){return [mo(x[0]),x[1],x[2],'<span class="mono up">cs</span>',{c:'new'}];})})+
    act('All 1,649 records are ready. Items keep their SKUs, customers keep their price lists.','<button type="button" class="bt pri" id="b-imp">Import All (4)</button>');
   else h+=act('3 items have no stock unit in QuickBooks. Review them before the import.','')+owns();}}
 else if(k===3){setNav({m:'set',bc:['Settings',['Import','cb-im'],'Imported'],t:'Import complete',chip:['c-ok','Recorded'],scr:'Imported',back:P?1:0});
  if(P)h=vl([['Items','1,284'],['Customers','316'],['SO-10501 <span class="mut">Westfall</span>',cs('c-ok','Fulfilled')+'<button type="button" class="bt" id="b-inv">Invoice</button>']])+xw([]);
  else h=tl([['Items','1,284','ok'],['Customers','316','ok'],['Vendors','42','ok'],['Price lists','7','ok']])+
   tbl({t:'Ready to invoice',sub:'Entered and shipped in Sutton on the imported data',g:'70px 1fr 80px 84px 70px',head:['Order','Customer','Status','Total',''],rows:[[mo('SO-10501'),'Westfall Clinic Group',cs('c-ok','Fulfilled'),mo(cc(inv())),'<button type="button" class="bt" id="b-inv">Invoice</button>',{c:'new'}]]})+owns()+
   tbl({t:'Import history',g:'80px 1fr 90px',head:['Date','Records','By'],rows:[[mo('Dec 4'),'1,649 records from QuickBooks Enterprise',mo('M. Ortiz','mut'),{c:'new'}],[mo('Nov 20'),'Test file, 25 items',mo('M. Ortiz','mut')]]});}
 else{var po=k>4;setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-10501','Invoice'],t:'Invoice for SO-10501',chip:po?['c-ok','Recorded']:['c-idle','Draft'],scr:'Invoice',back:1});
  if(P)h=vl(INV.map(function(x){return [x[0],x[2]+' at '+cc(x[3])];}).concat([['Total','<b id="iv-t">'+cc(inv())+'</b>','tot']]))+(po?act('In QuickBooks as invoice 10501.','','ok'):act('','<button type="button" class="bt pri" id="b-post">Post Invoice</button>'))+xw([]);
  else{h='<div class="cd tb" style="--g:70px 1fr 50px 70px 80px"><div class="ct">Lines<span class="mut">Price list Clinics B, imported</span></div><div class="row h"><span>SKU</span><span>Item</span><span>Qty</span><span>Price</span><span>Amount</span></div>'+
   INV.map(function(x,i){return '<div class="row"><span>'+mo(x[0])+'</span><span>'+x[1]+'</span><span>'+mo(x[2]+' cs')+'</span><span>'+mo(cc(x[3]))+'</span><span class="mono" id="iv-'+i+'">'+cc(x[2]*x[3])+'</span></div>';}).join('')+
   '<div class="row tot"><span>Total</span><span></span><span class="mono">30 cs</span><span></span><span class="mono" id="iv-t">'+cc(inv())+'</span></div></div>';
   h+='<div class="two">'+kvc(po?'Posted to QuickBooks':'Review before post',po?[['QuickBooks invoice','10501','iv-q'],['Customer','Westfall Clinic Group'],['Amount',cc(inv())]]:[['Posts to','QuickBooks Enterprise'],['Customer','Matched, Westfall Clinic Group'],['Items','3 matched by SKU']],po)+kvc('Order',[['Shipped','Dec 3, SHP-4398'],['Terms','Net 30'],['Rep','R. Delgado']])+'</div>';
   h+=po?act('Invoice 10501 is in QuickBooks. Payments are recorded there; stock and the order stay in Sutton.','','ok'):act('One invoice, $1,408.80, to Westfall Clinic Group. Nothing posts until you choose Post Invoice.','<button type="button" class="bt pri" id="b-post">Post Invoice</button>');
   h+=tbl({t:'Invoices this week',g:'70px 1fr 84px 80px',head:['Order','Customer','Amount','Status'],rows:(po?[[mo('SO-10501'),'Westfall Clinic Group',mo(cc(inv())),cs('c-ok','Recorded'),{c:'new'}]]:[]).concat([[mo('SO-10471'),'Bayline Property Group',mo('$1,126.40'),cs('c-ok','Recorded')],[mo('SO-10468'),'Alder Point Schools',mo('$2,904.00'),cs('c-ok','Recorded')]])});}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ld',target:function(){return $('b-ld');},prompt:'Load the QuickBooks records',where:'below',run:function(){S.k=1;render();},
 after:['Everything comes across for review','1,284 items, 316 customers, 42 vendors and 7 price lists: 1,649 records, 3 need review.'],pc:'1,649 records, 3 to review'},
{id:'rv',target:function(){return $('b-rv');},prompt:'Review the 3 items',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Fix the gaps before import','The 3 items had no stock unit. They take cs from their QuickBooks unit: 1,281 + 3 = 1,284 ready.'],pc:'1,284 items ready'},
{id:'imp',target:function(){return $('b-imp');},prompt:'Import all four',where:'above',run:function(){S.k=3;render();},
 after:['Operations move to Sutton','Items, customers, vendors and price lists are in. The first order was entered and shipped here.'],pc:'Imported, first order shipped'},
{id:'inv',target:function(){return $('b-inv');},prompt:'Invoice the first order',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Review before it posts','Priced from the imported list: 777.60 + 420.00 + 211.20 = $1,408.80.'],pc:'$1,408.80 to review'},
{id:'post',target:function(){return $('b-post');},prompt:'Post the invoice',where:'above',run:function(){S.k=5;render();},
 after:['The invoice lands in QuickBooks','Invoice 10501, $1,408.80, Recorded. QuickBooks keeps the ledger; Sutton keeps stock and orders.'],pc:'Invoice 10501 in QuickBooks'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
