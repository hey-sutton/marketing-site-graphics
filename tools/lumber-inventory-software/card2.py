"""Lumber distributors card 2: Contractor and trade price lists. The Price lists screen, one list opened (10% off, one
item on its own price), its three customers, a customer's quote priced from the list, and the quote converted to a Draft
sales order that keeps the list prices, inside the app shell.
Start: Sales, Price lists. Walkthrough: Open Trade framers (10% off: 11.40, 15.60 and 9.20 become 10.26, 14.04 and 8.28,
OSB-716 stays on its own price of 12.25), Customers (3), Quotes (Q-1087 Sent, $4,181.44), Open Q-1087 (180 x 10.26 +
96 x 14.04 + 40 x 12.25 + 60 x 8.28 = $4,181.44), Convert to Sales Order (SO-30412 Draft, same lines, same total).
Prices are per each (pcs or ea). Sums in numbers_check.py."""
SUMMARY = 'Contractor and trade price lists (a list with a percent rule and one item on its own price, its customers, and a customer quote priced from it, converted to a sales order that keeps those prices)'
ARIA = 'Interactive product screen: open the Trade framers price list, see its three customers, open the quote for Pinecrest Framing priced from the list, then convert it to a sales order that keeps the list prices'
STEPS = 5
STUDIO = dict(lede='A typical price list check on quotes, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Price list check on quotes', 'Contractor price sheet', 'Margin by price list', 'Quote follow up list'],
              built_on='Price lists, quotes and sales orders', change='Adds the check, sheet or report you describe')
STORY = [('Price lists', 'sal', 'row button', 'center right'), ('Price list', 'sal', 'segmented control', 'top left'),
         ('Price list customers', 'sal', 'top tab', 'top left'), ('Quotes', 'sal', 'row button', 'center right'),
         ('Quote', 'sal', 'primary button', 'top right')]

CSS = (
 '.tb .row>span:nth-child(n+3){text-align:left}.tb .row>span.r{text-align:right}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.otabs button{font:inherit;font-size:10px;color:#52525B;padding:0 0 7px;white-space:nowrap;background:none;border:0;cursor:default}.otabs .on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs button{cursor:pointer;height:auto}.otabs button:hover,.otabs button.fakehover{color:#18181B}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:35px}.red{color:#B91C1C}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.adj{display:flex;gap:8px;align-items:flex-end;padding:8px 11px;flex-wrap:wrap}.adj label{display:flex;flex-direction:column;gap:2px;font-size:8.8px;color:#71717A}.adj .ro{height:26px;min-width:84px;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;font-size:10px;display:flex;align-items:center;font-family:var(--mn)}'
 '.sw{display:inline-block;width:22px;height:12px;border-radius:7px;background:#D4D4D8;position:relative;vertical-align:-2px;margin-right:5px;opacity:.7}.sw:after{content:"";position:absolute;left:2px;top:2px;width:8px;height:8px;border-radius:50%;background:#fff}'
 '.ov{font-size:8.4px;border:1px solid #FCD34D;background:#FFFBEB;color:#92400E;border-radius:4px;padding:0 4px;margin-left:5px}.hdr{display:flex;justify-content:space-between;align-items:center;gap:8px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:29px}.shot.ph.nar .vl button.vr{min-height:36px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .otabs{height:36px}.shot.ph .otabs>*{height:36px;display:flex;align-items:flex-end;padding-bottom:7px;box-sizing:border-box}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .otabs>*,.pg .seg,.pg .adj,.pg .pa,.phd .pa>*';
var PL=[['SP-2X6-12','2x6 x 12 ft',1140,0],['SP-2X8-12','2x8 x 12 ft',1560,0],['OSB-716','7/16 in OSB panel, 4 x 8 ft',1380,1225],['TR-CED-08','Trim board, 1x4 x 8 ft',920,0]];
var QL=[['SP-2X6-12',180,'pcs'],['SP-2X8-12',96,'pcs'],['OSB-716',40,'ea'],['TR-CED-08',60,'pcs']];
var LS=[['Trade framers','Active',4,3],['Deck builders','Active',6,2],['Remodelers','Inactive',3,0],['Roofing crews','Active',5,2],['Cabinet shops','Inactive',2,0],['Siding crews','Active',4,1],['Fence builders','Active',3,2],['Insulation installers','Active',2,1],['Window installers','Inactive',3,0],['Property managers','Active',8,4],['Landscapers','Active',5,3],['Masonry crews','Active',3,1]];
var CU=['Pinecrest Framing','Alder Gate Builders','Marlow Roofing and Frame'];
var QS=[['Q-1087','Dec 8','Pinecrest Framing','Sent',4,418144],['Q-1088','Dec 8','Alder Gate Builders','Draft',2,128450],['Q-1085','Dec 5','Marlow Roofing and Frame','Sent',3,276000],['Q-1084','Dec 5','Fernhill Decks','Sent',5,341275],['Q-1083','Dec 4','Brookline Remodeling','Draft',1,61820],['Q-1081','Dec 3','Northgate Cabinets','Sent',2,94200],['Q-1079','Dec 2','Stoneway Fence','Sent',3,187530],['Q-1078','Dec 2','Larkspur Property Group','Draft',6,512000],['Q-1076','Dec 1','Ridgeview Siding','Sent',2,139040],['Q-1074','Nov 30','Hollis Landscaping','Sent',4,220560]];
var S,WO={};
(function(){var b=[['Price list','Trade framers'],['Rule','Discount, 10 percent'],['Items','4'],['Customers','3'],['Status','Active'],['Currency','USD'],['Terms','Net 30'],['Yard','Main yard'],['Created by','M. Ortiz'],['Updated','Dec 8, 09:15'],['Sales rep','T. Lindqvist'],['Region','Main yard area'],['Default price','Item level'],['Rounding','2 decimals']];for(var q=0;q<6;q++)WO[q]=b.slice();})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function eff(p){return p[3]||Math.round(p[2]*0.9);}
function ln(i){return QL[i][1]*eff(PL[i]);}
function tot(){return QL.reduce(function(a,q,i){return a+ln(i);},0);}
function qty(){return QL.reduce(function(a,q){return a+q[1];},0);}
function stc(t){return cs(t==='Active'?'c-ok':'c-idle',t);}
function sub(on,id){return '<div class="otabs">'+[['Sales orders',''],['Quotes','t-qt'],['Price lists','']].map(function(t){return t[1]&&t[0]!==on?'<button type="button" id="'+t[1]+'">'+t[0]+'</button>':'<span'+(t[0]===on?' class="on"':'')+'>'+t[0]+'</span>';}).join('')+'</div>';}
function qrows(){return QL.map(function(q,i){return [mo(q[0])+' '+PL[i][1],'<span class="mono" id="q-'+i+'">'+q[1]+' '+q[2]+'</span>','<span class="mono" id="u-'+i+'">'+cc(eff(PL[i]))+'</span>',mo(cc(ln(i)))];});}
function lines(order){var P=ph(),pl=kv([['Apply price list','Trade framers'],['Show price breaks','<span class="sw"></span>Off']]);
 if(P)return vl([['Apply price list','Trade framers']].concat(QL.map(function(q,i){return [q[0],'<span id="q-'+i+'">'+q[1]+' '+q[2]+'</span> <small id="u-'+i+'">'+cc(eff(PL[i]))+'</small>'];}),[['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']]));
 return '<div class="cd"><div class="ct">'+(order?'Order details':'Details')+'<span class="mut">'+(order?'Draft':'Quote Q-1087')+'</span></div>'+pl+'</div>'+
  tbl({t:'Items',sub:'Prices auto filled from the price list',g:'1fr 74px 74px 86px',head:['Item','Quantity','Unit price','Total'],rows:qrows().concat([['Total','<span class="mono" id="t-u">'+qty()+'</span>','','<span class="mono" id="t-tot">'+cc(tot())+'</span>',{c:'tot'}]])});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Price lists'],t:'Price lists',chip:null,scr:'Price lists'});
  if(P)h=vl(LS.slice(0,5).map(function(l,i){return [l[0]+' <span class="mut">'+l[2]+' items</span>',stc(l[1])+'<button type="button" class="bt"'+(i?'':' id="o-pl"')+'>Open</button>'];}))+xw([]);
  else h=sub('Price lists')+'<div class="cd tb" style="--g:1fr 80px 90px 100px 56px"><div class="row h"><span>Name</span><span>Status</span><span>Item Count</span><span>Customer Count</span><span></span></div>'+
   LS.map(function(l,i){return '<div class="row"><span>'+l[0]+'</span><span>'+stc(l[1])+'</span><span>'+mo(l[2])+'</span><span>'+mo(l[3])+'</span><span><button type="button" class="bt"'+(i?'':' id="o-pl"')+'>Open</button></span></div>';}).join('')+
   '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+LS.length+' of '+LS.length+'</span></div></div>';}
 else if(k===1||k===2){var c=k===2;setNav({m:'sal',bc:['Sales',['Price lists','cb-pl'],'Trade framers',c?'Customers':'Items'],t:'Trade framers',chip:['c-ok','Active'],scr:c?'Price list customers':'Price list',back:1});
  var sg=seg([['Items','sg-it'],['Customers','sg-cu']],c?1:0);
  if(P)h=(c?sub('Price lists','t-qt'):'')+sg+(c?vl(CU.map(function(n){return [n,''];}).concat([['Add customers','','','','b-ac']])):vl([['Adjust all','Discount, Percent, <b>10</b>']].concat(PL.map(function(p,i){return [p[0],'<small>'+cc(p[2])+'</small> <b id="e-'+i+'">'+cc(eff(p))+'</b>'+(p[3]?'<span class="ov">Override</span>':'')];}))))+xw([]);
  else h=sub('Price lists','t-qt')+'<div class="hdr">'+sg+(c?'<button type="button" class="cbn">Add customers</button>':'')+'</div>'+
   (c?tbl({t:'Customers',sub:'3 customers on this list',g:'1fr 90px',head:['Customer','Price list'],rows:CU.map(function(n){return [n,'Trade framers'];})})
    :'<div class="cd"><div class="ct">Adjust all</div><div class="adj"><label>Rule<span class="ro">Discount</span></label><label>Type<span class="ro">Percent</span></label><label>Value<span class="ro" id="a-v">10</span></label></div></div>'+
     tbl({t:'Items',sub:'4 items',g:'1fr 90px 120px',head:['Item','Default price','Updated price'],rows:PL.map(function(p,i){return [mo(p[0])+' '+p[1],'<span class="mono">'+cc(p[2])+'</span>','<span class="mono" id="e-'+i+'">'+cc(eff(p))+'</span>'+(p[3]?'<span class="ov">Manual override</span>':'')];})}))+
   (c?kvc('Price list',[['Name','Trade framers'],['Status','Active'],['Rule','Discount, Percent, 10']]):'');}
 else if(k===3){setNav({m:'sal',bc:['Sales','Quotes'],t:'Quotes',chip:null,scr:'Quotes'});
  if(P)h=vl(QS.slice(0,5).map(function(q,i){return [q[0]+' <span class="mut">'+q[2].split(' ')[0]+'</span>',cs(q[3]==='Sent'?'c-info':'c-idle',q[3])+(i?'':'<button type="button" class="bt" id="o-q1">Open</button>')];}))+xw([]);
  else h=sub('Quotes')+'<div class="cd tb" style="--g:60px 56px 1fr 66px 40px 84px 56px"><div class="ct">Open<span class="mut">Draft and sent quotes</span></div><div class="row h"><span>Quote</span><span>Date</span><span>Customer</span><span>Quote status</span><span>Items</span><span>Total</span><span></span></div>'+
   QS.map(function(q,i){return '<div class="row"><span>'+mo(q[0])+'</span><span>'+mo(q[1])+'</span><span>'+q[2]+'</span><span>'+cs(q[3]==='Sent'?'c-info':'c-idle',q[3])+'</span><span>'+mo(q[4])+'</span><span>'+mo(cc(q[5]))+'</span><span><button type="button" class="bt"'+(i?'':' id="o-q1"')+'>Open</button></span></div>';}).join('')+'</div>';}
 else if(k===4){setNav({m:'sal',bc:['Sales',['Quotes','cb-qs'],'Q-1087'],t:'Quote Q-1087',chip:['c-info','Sent'],scr:'Quote',back:1,pa:P?'':'<button type="button" class="bt pri" id="b-cv">Convert to Sales Order</button>'});
  if(P)h=lines(0)+act('','<button type="button" class="bt pri" id="b-cv">Convert to Sales Order</button>')+xw([]);
  else h='<div class="fs">'+[['Customer','Pinecrest Framing'],['Quote date','Dec 8'],['Expires on','Dec 22'],['Payment terms','Net 30']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+lines(0);}
 else{setNav({m:'sal',bc:['Sales',['Quotes','cb-qs'],'Sales order SO-30412'],t:'Sales order SO-30412',chip:['c-idle','Draft'],scr:'Sales order',back:1});
  if(P)h=lines(1)+act('Converted from Q-1087. The quote is now Closed Won.','','ok')+xw([]);
  else h='<div class="fs">'+[['Customer','Pinecrest Framing'],['Order date','Dec 8'],['Source quote','Q-1087, Closed Won'],['Payment terms','Net 30']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+lines(1)+act('Q-1087 is now Closed Won. The order carries the list prices from the quote.','','ok');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'pl',target:function(){return $('o-pl');},prompt:'Open the price list',where:function(){return ph()?'above':'left';},run:function(){S.k=1;render();},
 after:['10% off, with one item on its own price','Trade framers: 10% off the default price. OSB-716 keeps its own price of $12.25.'],pc:'10% off, one override'},
{id:'cu',target:function(){return $('sg-cu');},prompt:'See who is on the list',where:'below',run:function(){S.k=2;render();},
 after:['Three customers on the list','Pinecrest Framing, Alder Gate Builders and Marlow Roofing and Frame.'],pc:'3 customers'},
{id:'qt',target:function(){return $('t-qt');},prompt:'Open Quotes',where:'below',run:function(){S.k=3;render();},
 after:['Pinecrest has a quote out','Q-1087 for Pinecrest Framing is Sent, total $4,181.44.'],pc:'Q-1087, $4,181.44'},
{id:'q1',target:function(){return $('o-q1');},prompt:'Open the quote',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['The quote is priced from the list','Trade framers is applied: 180 x $10.26 + 96 x $14.04 + 40 x $12.25 + 60 x $8.28 = $4,181.44.'],pc:'$4,181.44 from the list'},
{id:'cv',target:function(){return $('b-cv');},prompt:'Convert to a sales order',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['The order keeps the list prices','SO-30412 is a Draft with the same four lines and the same $4,181.44.'],pc:'SO-30412 Draft, $4,181.44'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
