"""Wholesale distributors card 1: Back orders and drop ships on one order. The sales order list, one order with a short
line and a no stock line, a drop ship purchase order to the vendor with the customer's address, the short line split
into ship now and back order, then the aged back order list, inside the app shell.
Start: Orders, Unfulfilled tab. Walkthrough: Open SO-10482 (4 lines, 101 units, $3,183.75), Drop Ship on MB-26 (6 ea
at $48.50 = $291.00, ship to the customer), Create Drop Ship PO (PO-2291 Open), Back Order 12 on TB-33 (18 ship now,
12 back ordered on PO-2284; 83 + 12 + 6 = 101), Back Orders (oldest first, 20 + 8 + 15 + 12 = 55 cases).
Sums in numbers_check.py."""
SUMMARY = 'Back orders and drop ships on one order (a short line and a no stock line, a drop ship PO shipped to the customer, the short line split, and the aged back order list)'
ARIA = 'Interactive product screen: open sales order SO-10482, drop ship the mop buckets from the vendor, back order the 12 short cases of trash bags, then open the aged back order list'
STEPS = 5
STUDIO = dict(lede='A typical order screen with back orders and drop ships, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Back order age alert', 'Drop ship vendor rule', 'Ship complete flag', 'Back order report by rep'],
              built_on='Sales orders, stock and purchase orders', change='Adds the column, rule or report you describe')
STORY = [('Orders', 'sal', 'row button', 'center'), ('Sales order', 'sal', 'inline button', 'right'),
         ('Drop ship PO', 'pur', 'primary button', 'bottom right'), ('Sales order', 'sal', 'line button', 'center left'),
         ('Sales order', 'sal', 'link', 'top right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.stepr{display:flex;gap:6px;align-items:center;font-size:9.6px;color:#71717A;white-space:nowrap}.stepr b{color:#18181B;font-weight:600}'
 '.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .stepr';
var L=[['DS-24L','Dish soap, lime, 24 oz, case of 12',40,40,'cs',2160],['TB-33','Trash bags, 33 gal, case of 250',30,18,'cs',3840],['PT-6R','Paper towels, 6 roll case',25,25,'cs',2775],['MB-26','Mop bucket, 26 qt, with wringer',6,0,'ea',7900]];
var ORD=[['SO-10476','Corwin Street Deli','Dec 3',3,42,'In Stock'],['SO-10479','Westfall Clinic Group','Dec 5',5,64,'In Stock'],['SO-10482','Harbor Point Facilities','Dec 5',4,101,'Short'],['SO-10485','Alder Point Schools','Dec 8',2,30,'No Stock'],['SO-10487','Bayline Property Group','Dec 4',6,289,'In Stock']];
var BO=[['SO-10391','Alder Point Schools','GL-NM',20,19,'PO-2270','Dec 6'],['SO-10422','Corwin Street Deli','CU-16',8,12,'PO-2279','Dec 8'],['SO-10455','Bayline Property Group','FC-2',15,6,'PO-2284','Dec 9'],['SO-10482','Harbor Point Facilities','TB-33',12,0,'PO-2284','Dec 9']];
var DSC=4850;
var S,WO={0:[['Partially Fulfilled','2'],['Back Orders','3 lines'],['Overdue','1, SO-10476'],['Carrier','Kettle Ridge Freight'],['Shipping today','2 orders'],['Fulfilled this week','11'],['Open POs','6'],['Rep','R. Delgado']],1:[['Ship To','1180 Dockside Rd'],['Customer PO','HPF-7731'],['Price List','Facilities A'],['Total','$3,183.75'],['Rep','R. Delgado'],['Entered','Dec 2'],['Terms','Net 30'],['Ship By','Dec 5'],['Carrier','Kettle Ridge Freight']],2:[['Linked to','SO-10482'],['Into stock','No, ships direct'],['Expected','Dec 8'],['Vendor SKU','TW-2611'],['Lead time','4 days'],['Terms','Net 30'],['Ship to','Bldg C dock'],['Buyer','M. Ortiz']],3:[['MB-26','PO-2291, Open'],['Ship To','1180 Dockside Rd'],['Rep','R. Delgado'],['TB-33','12 cs short'],['Next TB-33 PO','PO-2284, Dec 9'],['Ship By','Dec 5'],['Total','$3,183.75'],['Terms','Net 30']],4:[['Drop ship','6 ea, PO-2291'],['Back order','12 cs, PO-2284'],['Ship now','83 units'],['Ship By','Dec 5'],['Rep','R. Delgado'],['Customer PO','HPF-7731'],['Carrier','Kettle Ridge Freight'],['Terms','Net 30']],5:[['Covered by a PO','4 of 4'],['Next due','PO-2270, Dec 6'],['Over 14 days','1'],['New today','SO-10482'],['Cases','55'],['Oldest','19 days'],['Vendors','3'],['Last updated','Dec 4']]};
(function(){var x=[['Warehouse','Main warehouse'],['Orders open','7'],['Units','cs and ea'],['Updated','Dec 4, 09:20']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function stk(t){return cs(t==='In Stock'?'c-ok':t==='Short'?'c-warn':'c-bad',t);}
function units(){return L.reduce(function(a,x){return a+x[2];},0);}
function tot(){return L.reduce(function(a,x){return a+x[2]*x[5];},0);}
function now(){return L.slice(0,3).reduce(function(a,x){return a+Math.min(x[2],x[3]);},0);}
function back(){return L[1][2]-L[1][3];}
function bol(){return S.k>3?BO:BO.slice(0,3);}
function boc(){return bol().reduce(function(a,b){return a+b[3];},0);}
function lineRows(P){var k=S.k,out=[];L.forEach(function(x,i){var act='',st=stk(x[3]>=x[2]?'In Stock':x[3]?'Short':'No Stock'),q=x[2];
 if(i===3){if(k>2){st=cs('c-info','Drop Ship');act='<span class="mono">PO-2291</span> '+cs('c-info','Open');}else act='<button type="button" class="bt" id="b-ds">Drop Ship</button>';}
 if(i===1){if(k>3){q=x[3];st=stk('In Stock');act='<span class="mut">Ship now</span>';}else act='<button type="button" class="bt" id="b-bo">Back Order '+back()+'</button>';}
 if(P)out.push([x[0]+(i===1&&k>3?', ship now':''),'<span id="q-'+i+'">'+q+' '+x[4]+'</span> '+(i===3&&k<3||i===1&&k<4?act:st),'']);
 else out.push([mo(x[0]),x[1],'<span class="mono" id="q-'+i+'">'+q+' '+x[4]+'</span>',mo(x[3]+' '+x[4]),st,act,{c:(i===3&&k===3)||(i===1&&k===4)?'new':''}]);
 if(i===1&&k>3){if(P)out.push(['TB-33, back order','<span id="q-bo">'+back()+' cs</span> '+cs('c-warn','PO-2284'),'hot']);
  else out.push([mo('TB-33'),'Back order, due Dec 9','<span class="mono" id="q-bo">'+back()+' cs</span>',mo('0 cs'),cs('c-warn','Short'),'<span class="mono">PO-2284</span>',{c:'new hot'}]);}});return out;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Orders'],t:'Orders',chip:null,scr:'Orders'});
  if(P)h=vl(ORD.slice(0,4).map(function(o){return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',o[4]+' '+stk(o[5])+(o[0]==='SO-10482'?'<button type="button" class="bt" id="o-82">Open</button>':''),o[0]==='SO-10482'?'':''];}))+xw([['Unfulfilled','5 orders']]);
  else{h=tl([['Unfulfilled','5'],['Partially Fulfilled','2'],['Back Orders','3 lines'],['Ship By overdue','1','bad']]);
   h+='<div class="cd tb" style="--g:70px 1fr 50px 36px 44px 64px 54px"><div class="otabs"><span class="on">Unfulfilled<i>5</i></span><span>Partially Fulfilled<i>2</i></span><span>Back Orders<i>3</i></span><span>Fulfilled</span></div>'+
    '<div class="row h"><span>Order</span><span>Customer</span><span>Ship By</span><span>Lines</span><span>Units</span><span>Stock</span><span></span></div>'+
    ORD.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2],o[2]==='Dec 3'?'red':'')+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span><span>'+stk(o[5])+'</span><span><button type="button" class="bt"'+(o[0]==='SO-10482'?' id="o-82"':'')+'>Open</button></span></div>';}).join('')+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 5 of 5</span></div></div>';
   h+=tbl({t:'Partially Fulfilled',g:'70px 1fr 60px 70px',head:['Order','Customer','Shipped','Remaining'],rows:[[mo('SO-10455'),'Bayline Property Group',mo('5 of 6'),mo('15 cs')],[mo('SO-10422'),'Corwin Street Deli',mo('3 of 4'),mo('8 cs')]]})+
   tbl({t:'Shipping today',g:'70px 1fr 60px 1fr',head:['Order','Customer','Pallets','Type'],rows:[[mo('SO-10487'),'Bayline Property Group',mo('6'),'Carrier, Kettle Ridge Freight'],[mo('SO-10476'),'Corwin Street Deli',mo('1'),'Pick Up']]});}}
 else if(k===2){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'New drop ship PO'],t:'Drop ship PO-2291',chip:['c-idle','Draft'],scr:'Drop ship PO',back:1});
  var amt=L[3][2]*DSC;
  if(P)h=vl([['Vendor','Tallis Works'],['Ship to','Harbor Point Facilities'],['MB-26','6 ea at '+cc(DSC)],['Total','<b id="po-t">'+cc(amt)+'</b>','tot']])+act('','<button type="button" class="bt pri" id="b-cpo">Create Drop Ship PO</button>')+xw([]);
  else h='<div class="two">'+kvc('Vendor',[['Vendor','Tallis Works Janitorial'],['Lead time','4 days'],['Expected','Dec 8']])+kvc('Ship to the customer',[['Customer','Harbor Point Facilities'],['Address','1180 Dockside Rd, Bldg C'],['From order','SO-10482']])+'</div>'+
   tbl({t:'Lines',sub:'From SO-10482',g:'70px 1fr 60px 70px 80px',head:['SKU','Item','Qty','Cost','Amount'],rows:[[mo('MB-26'),L[3][1],'<span class="mono" id="po-q">6 ea</span>',mo(cc(DSC)),mo(cc(amt)),{c:'new'}],['Total','','','','<span class="mono" id="po-t">'+cc(amt)+'</span>',{c:'tot'}]]})+
   act('The vendor ships the 6 mop buckets straight to the customer. Nothing is received into your stock.','<button type="button" class="bt pri" id="b-cpo">Create Drop Ship PO</button>')+
   tbl({t:'Open POs with Tallis Works',g:'70px 1fr 70px 70px',rows:[[mo('PO-2262'),'Stock replenishment, 9 lines',mo('Dec 10'),cs('c-info','Open')],[mo('PO-2275'),'Drop ship to Alder Point Schools',mo('Dec 7'),cs('c-info','Open')]]});}
 else if(k===5){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'Back Orders'],t:'Back Orders',chip:['c-warn','4 lines'],scr:'Back orders',back:1});
  var bt=[['Lines','<span id="bo-n">'+bol().length+'</span>'],['Cases','<span id="bo-c">'+boc()+'</span>'],['Oldest','19 days'],['Over 14 days','1','bad']];
  if(P)h=g2(bt)+vl(bol().map(function(b){return [b[0]+' '+b[2],b[3]+' cs, '+b[4]+' d',b[4]>14?'hot':b[0]==='SO-10482'?'ok':''];}))+xw([]);
  else h=tl(bt)+'<div class="cd tb" style="--g:70px 1fr 54px 60px 50px 120px"><div class="otabs"><span>Unfulfilled<i>5</i></span><span>Partially Fulfilled<i>2</i></span><span class="on">Back Orders<i>4</i></span><span>Fulfilled</span></div>'+
   '<div class="row h"><span>Order</span><span>Customer</span><span>SKU</span><span>Back Ord.</span><span>Age</span><span>Covered By</span></div>'+
   bol().map(function(b){return '<div class="row'+(b[0]==='SO-10482'?' new':'')+'"><span>'+mo(b[0])+'</span><span>'+b[1]+'</span><span>'+mo(b[2])+'</span><span>'+mo(b[3]+' cs')+'</span><span>'+mo(b[4]+' d',b[4]>14?'red':'')+'</span><span>'+mo(b[5]+', '+b[6])+'</span></div>';}).join('')+
   '<div class="row tot"><span>Total</span><span></span><span></span><span class="mono" id="bo-t">'+boc()+' cs</span><span></span><span></span></div></div>'+
   act('Oldest first. SO-10391 has waited 19 days for nitrile gloves, and PO-2270 is due Dec 6.','')+
   tbl({t:'Incoming POs for these lines',g:'70px 1fr 70px 70px',head:['PO','Vendor','Due','Status'],rows:[[mo('PO-2270'),'Granby Glove Supply',mo('Dec 6'),cs('c-info','Open')],[mo('PO-2279'),'Westmark Paper Goods',mo('Dec 8'),cs('c-info','Open')],[mo('PO-2284'),'Corliss Poly Bags',mo('Dec 9'),cs('c-info','Open')]]});}
 else{setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-10482'],t:'SO-10482',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1,pa:k>3&&!P?'<button type="button" class="lk" id="l-bo">Back Orders (4)</button>':''});
  var tt=k>3?[['Ship now','<span id="t-now">'+now()+'</span>'],['Back order','<span id="t-bo">'+back()+'</span>','hl'],['Drop ship','<span id="t-ds">'+L[3][2]+'</span>'],['Ordered','<span id="t-u">'+units()+'</span>']]:[['Lines','4'],['Units','<span id="t-u">'+units()+'</span>'],['Total','<span id="t-tot">'+cc(tot())+'</span>'],['Price List','Facilities A']];
  if(P)h=vl(lineRows(true))+(k>3?act('','<button type="button" class="lk" id="l-bo">Back Orders (4)</button>'):'')+xw([]);
  else h='<div class="fs">'+[['Customer','Harbor Point Facilities'],['Ship To','1180 Dockside Rd, Bldg C'],['Ship By','Dec 5'],['Customer PO #','HPF-7731']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   tbl({t:'Lines',sub:'<span class="stepr"><b>1 Pick</b> › 2 Pack and Ship › 3 Shipment</span>',g:'62px 1fr 50px 52px 70px 108px',head:['SKU','Item','Qty','Avail.','Stock',''],rows:lineRows(false)})+
   (k<4?act(k<3?'MB-26 has no stock and TB-33 is 12 cases short. Drop ship one, back order the other.':'The mop buckets go out on PO-2291. TB-33 is still 12 cases short.',''):act('Pick 83 units today. 12 cases of TB-33 follow on PO-2284, and the vendor ships the 6 mop buckets.','','ok'))+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 2'),'Order entered, price list Facilities A',mo('R. Delgado','mut')],[mo('Dec 3'),'Customer PO # HPF-7731 added',mo('R. Delgado','mut')]].concat(k>2?[[mo('Dec 4'),'Drop ship PO-2291 created for MB-26',mo('M. Ortiz','mut'),{c:'new'}]]:[]).concat(k>3?[[mo('Dec 4'),'TB-33 split, 12 cs back ordered on PO-2284',mo('M. Ortiz','mut'),{c:'new'}]]:[])});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('o-82');},prompt:'Open the short order',where:'below',run:function(){S.k=1;render();},
 after:['One order, two problems','SO-10482: 4 lines, 101 units, $3,183.75. TB-33 is 12 cases short and MB-26 has no stock.'],pc:'12 short, 6 with no stock'},
{id:'ds',target:function(){return $('b-ds');},prompt:'Drop ship the mop buckets',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['A drop ship PO to the vendor','6 mop buckets at $48.50, $291.00, shipped by the vendor to the customer address.'],pc:'6 at $48.50: $291.00'},
{id:'cpo',target:function(){return $('b-cpo');},prompt:'Create the PO',where:'above',run:function(){S.k=3;render();},
 after:['The line is covered','PO-2291 is Open and linked to SO-10482. The MB-26 line is a drop ship now.'],pc:'PO-2291 linked to the order'},
{id:'bo',target:function(){return $('b-bo');},prompt:'Back order the 12 short cases',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Ship what is in stock, back order the rest','TB-33 splits: 18 cases ship now, 12 wait on PO-2284. 83 + 12 + 6 = 101 units.'],pc:'83 ship now, 12 back ordered'},
{id:'list',target:function(){return $('l-bo');},prompt:'Open the back order list',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Aged back orders, oldest first','4 lines, 20 + 8 + 15 + 12 = 55 cases, each tied to a PO. The oldest has waited 19 days.'],pc:'4 lines, 55 cases, oldest 19 days'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
