"""Lumber distributors card 2: Contractor and trade price lists. A customer price list for framing contractors (12% off
the default sales price with two item overrides), the customers on it, a contractor's quote priced from the list,
converted to a sales order and printed, inside the app shell.
Start: Sales, Price lists, the field prefilled with Framing Contractors (read only). Walkthrough: Open List (DL-2616
14.50 to 12.76, DL-21012 19.00 to 16.72, JH-210 2.25 to 1.98, overrides DL-2408 3.95 and PW-4812 36.50), Customers (4),
Open Quote Q-3318 (948.00 + 816.64 + 1,460.00 + 237.60 = $3,462.24 against $4,027.60 at default prices, $565.36
below), Convert to Order (SO-21470 Unfulfilled, PW-4812 12 pcs short), Print Sales Order. Sums in numbers_check.py."""
SUMMARY = 'Contractor and trade price lists (a framing contractors price list with a discount rule and item overrides, its customers, and a contractor quote priced from the list, converted to a sales order and printed)'
ARIA = 'Interactive product screen: open the Framing Contractors price list, see the customers on it, open the quote for Larkspur Framing Co priced from the list, convert it to a sales order, then print the order'
STEPS = 5
STUDIO = dict(lede='A typical price list and quote screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Price list check on quotes', 'Contractor price sheet', 'Margin by price list', 'Quote follow up list'],
              built_on='Price lists, customers, quotes and sales orders', change='Adds the check, sheet or report you describe')
STORY = [('Price lists', 'sal', 'field button', 'top'), ('Price list', 'sal', 'segment', 'top left'),
         ('Price list', 'sal', 'row button', 'center right'), ('Quote', 'sal', 'primary button', 'bottom right'),
         ('Sales order', 'sal', 'link', 'top right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}.fb input.w{width:170px}'
 '.doc{border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:12px 14px;display:flex;flex-direction:column;gap:8px;font-size:9.8px;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.doc .dh{display:flex;justify-content:space-between;align-items:flex-start}.doc .dh b{font-size:12px}.doc .dh span{color:#71717A;font-size:9.2px;display:block}.doc .dh .r{text-align:right}'
 '.doc .dl{display:grid;grid-template-columns:52px 1fr 70px 80px;gap:6px;border-top:1px solid #F0F0F1;padding-top:5px;white-space:nowrap}.doc .dl span:nth-child(n+3){text-align:right;font-family:var(--mn)}.doc .dl.h{color:#71717A;font-size:9px;font-weight:600}.doc .dl.t{font-weight:600}'
 '.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .doc';
var IT=[['DL-2408','2x4 x 8 ft stud',479,395],['DL-2616','2x6 x 16 ft',1450,0],['DL-21012','2x10 x 12 ft',1900,0],['PW-4812','Plywood, 4 x 8 ft, 1/2 in',4200,3650],['JH-210','Joist hanger, 2x10',225,0]];
var DISC=12;
var Q=[['DL-2408',240,'pcs','In Stock'],['DL-2616',64,'pcs','In Stock'],['PW-4812',40,'pcs','Short'],['JH-210',120,'ea','In Stock']];
var CU=[['Larkspur Framing Co','Q-3318','Dec 1'],['Bramble Creek Homes','','Dec 4'],['Northgate Framing','','Nov 26'],['Hollis Grant Builders','','Dec 2']];
var OL=[['Remodelers',6,9],['Deck Builders',8,3]];
var S,WO={0:[['Active lists','3'],['Customers on lists','16'],['No list','Default sales price'],['Overrides win','Over the list rule'],['Lists per customer','One or more'],['Changed by','A. Ruiz'],['Last change','Dec 1'],['Sales reps','4']],
1:[['Rule','12% off default'],['Overrides','DL-2408, PW-4812'],['Customers','4'],['Status','Active'],['Changed by','A. Ruiz'],['Last change','Dec 1'],['Items on default','All others'],['Rounding','To the cent']],
2:[['Open quotes','Q-3318'],['Also on Deck Builders','Hollis Grant Builders'],['Rule','12% off default'],['Overrides','2 items'],['Changed by','A. Ruiz'],['Last order','Dec 4, Bramble Creek'],['Status','Active'],['Sales rep','T. Lindqvist']],
3:[['Customer','Larkspur Framing Co'],['Price list','Framing Contractors'],['Default total','$4,027.60'],['Below default','$565.36'],['Valid until','Dec 15'],['Sales rep','T. Lindqvist'],['Ship To','418 Alder Ridge Rd'],['Terms','Net 30']],
4:[['From quote','Q-3318'],['Price list','Framing Contractors'],['PW-4812','12 pcs short'],['Customer PO #','LFC-1187'],['Ship By','Dec 11'],['Sales rep','T. Lindqvist'],['Ship To','418 Alder Ridge Rd'],['Terms','Net 30']],
5:[['Order','SO-21470'],['Price list','Framing Contractors'],['Below default','$565.36'],['Customer PO #','LFC-1187'],['Printed by','T. Lindqvist'],['Ship By','Dec 11'],['Terms','Net 30'],['Status','Unfulfilled']]};
(function(){var x=[['Company','Tamarack Flats Lumber'],['Yard','Main yard'],['Updated','Dec 8, 11:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function it(s){for(var i=0;i<IT.length;i++)if(IT[i][0]===s)return IT[i];}
function lp(x){return x[3]||Math.round(x[2]*(100-DISC)/100);}
function amt(q){return q[1]*lp(it(q[0]));}
function damt(q){return q[1]*it(q[0])[2];}
function tot(){return Q.reduce(function(a,q){return a+amt(q);},0);}
function dtot(){return Q.reduce(function(a,q){return a+damt(q);},0);}
function f1(){return fb({lab:'Price list',id:'iq',v:'Framing Contractors',b:'b-ol',bt:'Open List',done:S.k>0?'Opened':''});}
function qrows(so){return Q.map(function(q,i){var x=it(q[0]);return [mo(q[0]),x[1],mo(q[1]+' '+q[2]),mo(cc(x[2]),'mut'),mo(cc(lp(x))),'<span class="mono" id="a-'+i+'">'+cc(amt(q))+'</span>'].concat(so?[cs(q[3]==='Short'?'c-warn':'c-ok',q[3])]:[]).concat([{c:so&&q[3]==='Short'?'hot':''}]);});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Price lists'],t:'Price lists',chip:null,scr:'Price lists'});
  if(P)h=f1()+vl(OL.map(function(o){return [o[0],o[1]+'% off, '+o[2]+' customers'];}))+xw([]);
  else h=f1()+tl([['Active lists','3'],['Customers on lists','16'],['Customers on no list','Default price'],['Changed this month','2']])+
   tbl({t:'Other price lists',g:'1fr 1fr 80px 70px',head:['Price list','Rule','Customers','Status'],rows:OL.map(function(o){return [o[0],'Discount, '+o[1]+'% off default',mo(o[2]),cs('c-ok','Active')];})})+
   kvc('How a line is priced',[['1. Item override on the customer’s list','Set price'],['2. The list rule','Discount or markup'],['3. No list or no rule','Default sales price']])+
   tbl({t:'Recent changes',g:'70px 1fr 90px',head:['Date','Change','By'],rows:[[mo('Dec 1'),'Deck Builders: 8% off default',mo('A. Ruiz','mut')],[mo('Nov 24'),'Remodelers: 9 customers',mo('A. Ruiz','mut')],[mo('Nov 18'),'Framing Contractors: set price on PW-4812',mo('A. Ruiz','mut')],[mo('Nov 12'),'Remodelers: 6% off default',mo('A. Ruiz','mut')],[mo('Nov 5'),'Deck Builders created',mo('A. Ruiz','mut')]]});}
 else if(k<3){var cu=k===2;setNav({m:'sal',bc:['Sales',['Price lists','cb-pl'],'Framing Contractors'],t:'Framing Contractors',chip:['c-ok','Active'],scr:'Price list',back:P?1:0});
  var sg=seg([['Items (5)','s-it'],['Customers (4)','s-cu']],cu?1:0);
  if(P){h=sg+(cu?vl(CU.map(function(c){return [c[0],c[1]?'<button type="button" class="bt" id="b-oq">Open Quote</button>':'<span>Last order '+c[2]+'</span>',c[1]?'ok':''];})):vl(IT.map(function(x,i){return [x[0],'<s class="mut">'+cc(x[2])+'</s> <b id="lp-'+i+'">'+cc(lp(x))+'</b>',x[3]?'ok':''];}))+act('2 overrides, the rest 12% off default',''))+xw([]);}
  else{h=tl([['Rule','12% off'],['Based on','Default price'],['Item overrides','2'],['Customers','4']])+sg;
   if(cu)h+=tbl({t:'Customers on this list',sub:'A customer can sit on more than one list',g:'1fr 110px 90px 92px',head:['Customer','Other lists','Last order',''],rows:CU.map(function(c){return [c[0],c[0]==='Hollis Grant Builders'?'Deck Builders':'<span class="mut">None</span>',mo(c[2]),c[1]?'<button type="button" class="bt" id="b-oq">Open Quote</button>':'',{c:c[1]?'new':''}];})})+
    act('Larkspur Framing Co has an open quote, Q-3318, priced from this list.','');
   else h+=tbl({t:'Items',sub:'Overrides set a price; every other item takes 12% off its default sales price',g:'70px 1fr 74px 74px 90px',head:['SKU','Item','Default','List Price','Source'],rows:IT.map(function(x,i){return [mo(x[0]),x[1],mo(cc(x[2]),'mut'),'<span class="mono" id="lp-'+i+'">'+cc(lp(x))+'</span>',x[3]?cs('c-info','Override'):'<span class="mut">12% off</span>',{c:'new'}];})})+
    act('Customers on this list see these prices on quotes and orders. Customers on no list pay the default sales price.','');}}
 else if(k===3){setNav({m:'sal',bc:['Sales',['Quotes','cb-q'],'Q-3318'],t:'Q-3318',chip:['c-info','Open'],scr:'Quote',back:1});
  if(P)h=vl(Q.map(function(q,i){return [q[0],q[1]+' at '+cc(lp(it(q[0])))];}).concat([['Total','<s class="mut" id="q-d">'+cc(dtot())+'</s> <b id="q-t">'+cc(tot())+'</b>','tot']]))+act(cc(dtot()-tot())+' below default prices','')+act('','<button type="button" class="bt pri" id="b-cv">Convert to Order</button>')+xw([]);
  else h='<div class="fs">'+[['Customer','Larkspur Framing Co'],['Price List','Framing Contractors'],['Ship To','418 Alder Ridge Rd'],['Valid Until','Dec 15']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tl([['Lines','4'],['Total','<span id="q-t">'+cc(tot())+'</span>','hl'],['At default prices','<span id="q-d">'+cc(dtot())+'</span>'],['Below default','<span id="q-s">'+cc(dtot()-tot())+'</span>','ok']])+
   tbl({t:'Lines',sub:'Priced from Framing Contractors',g:'64px 1fr 56px 60px 60px 76px',head:['SKU','Item','Qty','Default','Price','Amount'],rows:qrows(false).concat([['Total','','','','','<span class="mono" id="q-t2">'+cc(tot())+'</span>',{c:'tot'}]])})+
   act('Every line took its price from the list: two set prices and 12% off the rest.','<button type="button" class="bt pri" id="b-cv">Convert to Order</button>');}
 else if(k===4){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-21470'],t:'SO-21470',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1,pa:P?'':'<button type="button" class="lk" id="l-pr">Print Sales Order</button>'});
  if(P)h=vl(Q.map(function(q,i){return [q[0],q[1]+' '+q[2]+' '+cs(q[3]==='Short'?'c-warn':'c-ok',q[3]),q[3]==='Short'?'hot':''];}).concat([['Total','<b id="s-t">'+cc(tot())+'</b>','tot']]))+act('','<button type="button" class="lk" id="l-pr">Print Sales Order</button>')+xw([]);
  else h='<div class="fs">'+[['Customer','Larkspur Framing Co'],['Price List','Framing Contractors'],['From Quote','Q-3318'],['Customer PO #','LFC-1187'],['Ship By','Dec 11']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tbl({t:'Lines',g:'60px 1fr 52px 54px 56px 72px 74px',head:['SKU','Item','Qty','Default','Price','Amount','Stock'],rows:qrows(true).concat([['Total','','','','','<span class="mono" id="s-t">'+cc(tot())+'</span>','',{c:'tot'}]])})+
   act('Same prices as Q-3318. PW-4812 is 12 pcs short: 28 of 40 available.','')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 1'),'Quote Q-3318 created, price list Framing Contractors',mo('T. Lindqvist','mut')],[mo('Dec 8'),'Converted to SO-21470',mo('T. Lindqvist','mut'),{c:'new'}]]});}
 else{setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-21470','Print'],t:'Sales Order SO-21470',chip:['c-warn','Unfulfilled'],scr:'Print',back:1});
  var dl=Q.map(function(q,i){var x=it(q[0]);return '<div class="dl"><span>'+q[1]+' '+q[2]+'</span><span>'+q[0]+', '+x[1]+'</span><span>'+cc(lp(x))+'</span><span id="p-'+i+'">'+cc(amt(q))+'</span></div>';}).join('');
  if(P)h=vl(Q.map(function(q,i){return [q[0]+' <span class="mut">'+q[1]+' '+q[2]+'</span>','<span id="p-'+i+'">'+cc(amt(q))+'</span>'];}).concat([['Total','<b id="p-t">'+cc(tot())+'</b>','tot']]))+xw([]);
  else h='<div class="doc"><div class="dh"><div><b>Tamarack Flats Lumber</b><span>Main yard</span></div><div class="r"><b>Sales Order SO-21470</b><span>Dec 8, from quote Q-3318</span></div></div>'+
   '<div class="dh"><div><span>Bill To</span>Larkspur Framing Co</div><div><span>Ship To</span>418 Alder Ridge Rd</div><div class="r"><span>Customer PO #</span>LFC-1187</div></div>'+
   '<div class="dl h"><span>Qty</span><span>Item</span><span>Unit Price</span><span>Amount</span></div>'+dl+
   '<div class="dl t"><span></span><span>Total</span><span></span><span id="p-t">'+cc(tot())+'</span></div></div>'+
   act('Printed at Framing Contractors prices, <b class="mono" id="p-s">'+cc(dtot()-tot())+'</b> below the default sales price.','','ok');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ol',target:function(){return $('b-ol');},prompt:'Open the contractor price list',where:'below',run:function(){S.k=1;render();},
 after:['A price list for framing contractors','12% off the default sales price, with set prices on studs and plywood.'],pc:'12% off, 2 set prices'},
{id:'cu',target:function(){return $('s-cu');},prompt:'See who is on the list',where:'below',run:function(){S.k=2;render();},
 after:['Four customers on the list','Larkspur Framing Co has an open quote. Hollis Grant Builders is also on Deck Builders.'],pc:'4 customers, 1 open quote'},
{id:'oq',target:function(){return $('b-oq');},prompt:'Open the contractor quote',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The quote is priced from the list','948.00 + 816.64 + 1,460.00 + 237.60 = $3,462.24, against $4,027.60 at default prices.'],pc:'$3,462.24 at list prices'},
{id:'cv',target:function(){return $('b-cv');},prompt:'Convert the quote',where:'above',run:function(){S.k=4;render();},
 after:['Same prices on the order','SO-21470 is Unfulfilled at $3,462.24. PW-4812 is 12 pcs short.'],pc:'SO-21470, $3,462.24'},
{id:'pr',target:function(){return $('l-pr');},prompt:'Print the sales order',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['The order prints at contractor prices','4 lines at Framing Contractors prices, $565.36 below the default sales price.'],pc:'Printed, $565.36 below default'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
