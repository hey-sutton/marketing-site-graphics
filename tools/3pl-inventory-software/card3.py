"""3PL card 3 (page slot 3): Pick, pack and ship client orders. The To Fulfill list holds orders from several clients;
one client's order is opened, its labels are prefilled oldest first (one line splits across two labels), every row is
picked at once, the picks are packed into two boxes, the shipment is created and the packing slip prints, inside the app
shell.
Start: Shipments, To Fulfill tab (5). Walkthrough: Fulfill SO-20418 (Brindlefen Pet Supply; BF-SAL-8 18 + 12 = 30 from
two labels), Pick All (4) (30 + 24 + 12 = 66 units; L-50612 empty, L-51044 28 left), + Box (Box 1 30, Box 2 24 + 12 = 36),
Complete Fulfillment (2) (SHP-8832 Awaiting Pickup), Print Packing Slip (SO-20418 Fulfilled, 4 left to fulfill). Sums in
numbers_check.py."""
SUMMARY = 'Pick, pack and ship client orders (a client order opened from the To Fulfill list, labels prefilled oldest first with one line split across two labels, every row picked, the picks packed into two boxes, the shipment created and the packing slip printed)'
ARIA = 'Interactive product screen: fulfill client order SO-20418, pick every prefilled label, add a second box, complete the fulfillment, then print the packing slip'
STEPS = 5
STUDIO = dict(lede='A typical pick, pack and ship flow for client orders, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Order cutoff alert', 'Pack station checklist', 'Box size suggestion', 'Overdue order digest'],
              built_on='Sales orders, picks, packages and shipments', change='Adds the check, view or alert you describe')
STORY = [('Shipments', 'shp', 'row button', 'center right'), ('Pick', 'shp', 'block button', 'bottom right'),
         ('Pack and Ship', 'shp', 'outline button', 'center left'), ('Pack and Ship', 'shp', 'primary button', 'bottom right'),
         ('Shipment', 'shp', 'header button', 'top right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}'
 '.stpr{display:flex;align-items:center;gap:6px;font-size:9.8px;color:#A1A1AA;white-space:nowrap}.stpr b{font-weight:500}.stpr .on{color:#18181B;font-weight:600}.stpr .dn{color:#166534}.stpr i{font-style:normal;color:#D4D4D8}'
 '.fs{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px solid #E4E4E7;border-radius:8px;background:#fff}.fs>div{padding:6px 10px;display:flex;flex-direction:column;gap:1px;min-width:0;border-left:1px solid #F0F0F1}.fs>div:first-child{border-left:0}'
 '.fs small{font-size:8.8px;color:#71717A}.fs span{font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.pa .cbn{height:28px}.slip{border:1px solid #D4D4D8;border-radius:8px;background:#fff;padding:10px 12px;display:flex;flex-direction:column;gap:6px}.slip .sh{display:flex;justify-content:space-between;gap:10px;font-size:9.6px;color:#52525B}.slip .sh b{display:block;font-size:11px;color:#18181B}'
 '.slip .tb{border:0}.slip .tb .row{padding-left:0;padding-right:0}'
 '.lft .row>span:nth-child(3){text-align:left}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .stpr,.pg .fs,.pg .slip,.pg .cbn';
var LN3=[['BF-SAL-8','Salmon dog treats, 8 oz',30],['BF-ROPE-L','Rope tug toy',24],['BF-SHM-16','Oatmeal dog shampoo, 16 oz',12]];
var PK=[['BF-SAL-8','ST-2609','Feb 2027','A-03-2','L-50612',18,18],['BF-SAL-8','ST-2611','Apr 2027','A-03-3','L-51044',40,12],['BF-ROPE-L','None','None','C-11-1','L-49873',60,24],['BF-SHM-16','SH-2604','Oct 2027','B-07-4','L-50730',30,12]];
var BX=[[0,1],[2,3]];
var SO=[['SO-20411','Quillbrook Home Goods','Ember and Oak, Tulsa OK','Dec 5',48,'Short','In Progress'],['SO-20418','Brindlefen Pet Supply','Wagtail Corner, Boise ID','Dec 9',66,'In Stock','Not Started'],['SO-20420','Larkmoor Naturals','Fernway Spa, Bend OR','Dec 9',120,'In Stock','Not Started'],['SO-20423','Saltmarsh Trail Gear','Cobble Ridge Outfitters, Missoula MT','Dec 10',18,'No Stock','Not Started'],['SO-20425','Ottergate Baby Co','Pebblefern Kids, Reno NV','Dec 11',36,'In Stock','Not Started']];
var S,WO={0:[['Overdue','SO-20411'],['Short','SO-20411'],['No Stock','SO-20423'],['Awaiting','3'],['Shipped today','7']],
 1:[['Customer PO','BPS-7731'],['Ship By','Dec 9'],['Ship To','Wagtail Corner'],['Picker','T. Varga'],['Lines','3']],
 2:[['L-50612 left','0'],['L-51044 left','28'],['Packer','T. Varga'],['Carrier','Coastline Parcel'],['Type','Carrier'],['Ship From','Building A'],['Customer PO','BPS-7731']],
 3:[['L-50612 left','0'],['L-51044 left','28'],['Packer','T. Varga'],['Box 1','BF-SAL-8'],['Box 2','BF-ROPE-L, BF-SHM-16'],['Carrier','Coastline Parcel'],['Type','Carrier'],['Ship From','Building A'],['Ship By','Dec 9'],['Packing slip','Print on complete']],
 4:[['Carrier','Coastline Parcel'],['Tracking','CP 4471 0926 3318'],['Type','Carrier'],['Ship From','Building A'],['Order','Packed']],
 5:[['Shipment','SHP-8832'],['Status','Awaiting Pickup'],['Tracking','CP 4471 0926 3318'],['Customer PO','BPS-7731'],['To Fulfill','4 orders']]};
(function(){var x=[['Warehouse','Building A'],['Units','ea'],['Updated','Dec 8, 14:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function units(){return PK.reduce(function(a,x){return a+x[6];},0);}
function bx(b){return BX[b].reduce(function(a,i){return a+PK[i][6];},0);}
function stock(t){return cs(t==='In Stock'?'c-ok':t==='Short'?'c-warn':'c-bad',t);}
function stepper(n){return '<div class="stpr">'+['Pick','Pack and Ship','Shipment'].map(function(x,i){return '<b class="'+(i+1===n?'on':i+1<n?'dn':'')+'">'+(i+1)+' '+x+'</b>';}).join('<i>&rsaquo;</i>')+'</div>';}
function facts(){return '<div class="fs"><div><small>Customer</small><span>Brindlefen Pet Supply</span></div><div><small>Ship To</small><span>Wagtail Corner, Boise ID</span></div><div><small>Ship By</small><span class="mono">Dec 9</span></div><div><small>Customer PO</small><span class="mono">BPS-7731</span></div></div>';}
function ship(){return kvc('Shipping',[['Type','Carrier'],['Carrier','Coastline Parcel'],['Ship From','Kestrel Point, Building A']]);}
function packTbl(two){var hd=['SKU','Lot','Label #','Picked','Box 1'].concat(two?['Box 2']:[]);
 return tbl({t:'Packages',sub:two?'2 boxes':'1 box',g:'70px 60px 64px 1fr 56px'+(two?' 56px':''),head:hd,rows:PK.map(function(x,i){var b2=BX[1].indexOf(i)>=0;return [mo(x[0]),mo(x[1]),mo(x[4]),mo(x[6])].concat(two?[mo(b2?'':x[6]),'<span class="mono'+(b2?' up':'')+'">'+(b2?x[6]:'')+'</span>']:[mo(x[6])]).concat([{c:two&&b2?'new':''}]);})
  .concat([['Total','','',mo(units())].concat(two?['<span class="mono" id="bx-1">'+bx(0)+'</span>','<span class="mono" id="bx-2">'+bx(1)+'</span>']:['<span class="mono" id="bx-1">'+units()+'</span>']).concat([{c:'tot'}])])});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'shp',bc:['Shipping','Shipments'],t:'Shipments',chip:['c-info','5 to fulfill'],scr:'Shipments'});
  if(P)h=g2([['To Fulfill','5'],['Awaiting','3']])+vl(SO.map(function(x,i){return [x[0]+' <span class="mut">'+x[1]+'</span>',i===1?'<button type="button" class="bt" id="b-ff">Fulfill</button>':(x[5]==='In Stock'?x[4]+' ea':'<span class="red">'+x[5]+'</span>'),i===1?'':(x[5]!=='In Stock'?'hot':'')];}).slice(0,3))+xw([]);
  else h=tl([['To Fulfill','5'],['In Progress','1'],['Awaiting','3'],['Shipped Today','7']])+seg([['To Fulfill (5)'],['Awaiting (3)'],['Shipped']],0)+
   tbl({t:'To Fulfill',sub:'Orders for every client, oldest Ship By first',g:'62px 1fr 1fr 42px 34px 62px 70px 46px',head:['Order','Customer','Ship To','Ship By','Units','Stock','Progress',''],rows:SO.map(function(x,i){return [mo(x[0]),x[1],x[2],'<span class="mono'+(i===0?' red':'')+'">'+x[3]+'</span>',mo(x[4]),stock(x[5]),cs(x[6]==='In Progress'?'c-warn':'c-idle',x[6]),'<button type="button" class="bt"'+(i===1?' id="b-ff"':'')+'>Fulfill</button>'];})}).replace('cd tb','cd tb lft')+
   tbl({t:'Awaiting',sub:'Packed, waiting for the carrier',g:'64px 62px 1fr 104px 50px',head:['Shipment','Order','Customer','Status','Boxes'],rows:[['SHP-8829','SO-20402','Ottergate Baby Co','Awaiting Pickup','1'],['SHP-8830','SO-20405','Quillbrook Home Goods','Awaiting Pickup','2'],['SHP-8831','SO-20409','Saltmarsh Trail Gear','Awaiting Drop Off','1']].map(function(x){return [mo(x[0]),mo(x[1]),x[2],cs('c-info',x[3]),mo(x[4])];})}).replace('cd tb','cd tb lft')+
   '<div class="two">'+kvc('Carrier pickups',[['Coastline Parcel','16:00, Dock 4'],['Drop off','SHP-8831']])+kvc('Today',[['Shipped','7 orders'],['Picker','T. Varga']])+'</div>';}
 else if(k===1){setNav({m:'shp',bc:['Shipping',['Shipments','cb-s'],'SO-20418'],t:'Fulfill SO-20418',chip:['c-idle','Unfulfilled'],scr:'Pick',back:1});
  if(P)h=vl(PK.map(function(x){return [x[0]+' <span class="mut">'+x[4]+'</span>',x[6]+' ea, '+x[3]];}))+act('','<button type="button" class="bt pri" id="b-pa">Pick All (4)</button>')+xw([]);
  else h=stepper(1)+facts()+tbl({t:'Pick',sub:'Labels prefilled oldest first',g:'66px 1fr 50px 54px 48px 54px 44px 34px',head:['SKU','Item','Lot','Expires','Bin','Label #','Available','Pick'],rows:PK.map(function(x,i){var ln=LN3.filter(function(l){return l[0]===x[0];})[0],first=!i||PK[i-1][0]!==x[0];return [first?mo(x[0]):'',first?ln[1]:'<span class="mut">Next label</span>',mo(x[1]),mo(x[2],'mut'),mo(x[3]),mo(x[4]),mo(x[5]),'<span class="mono'+(i<2?' up':'')+'">'+x[6]+'</span>'];}).concat([['Total','','','','','','',mo(units()),{c:'tot'}]])})+
   act('BF-SAL-8 needs 30: 18 from L-50612, the oldest lot, then 12 from L-51044.','<button type="button" class="bt pri" id="b-pa">Pick All (4)</button>');}
 else if(k<4){var two=k===3;setNav({m:'shp',bc:['Shipping',['SO-20418','cb-s'],'Pack and Ship'],t:'Pack and Ship SO-20418',chip:['c-warn','In Progress'],scr:'Pack and Ship',back:1});
  var tt=[['Picked','<span id="pk-u">'+units()+'</span>','ok'],['Labels','4'],['L-50612 left','<span id="lf-1">'+(PK[0][5]-PK[0][6])+'</span>'],['L-51044 left','<span id="lf-2">'+(PK[1][5]-PK[1][6])+'</span>']];
  if(P){h=g2(tt.slice(0,2))+(two?vl([['Box 1','<b id="bx-1">'+bx(0)+' ea</b>'],['Box 2','<b id="bx-2">'+bx(1)+' ea</b>']])+act('','<button type="button" class="bt pri" id="b-cf">Complete Fulfillment (2)</button>'):vl([['Box 1','<b id="bx-1">'+units()+' ea</b>']])+'<button type="button" class="cbn" id="b-bx">+ Box</button>')+xw([]);}
  else h=stepper(2)+tl(tt)+'<div class="two">'+'<div class="cd"><div class="ct">Boxes<span class="mut">'+(two?'Box 2 added':'Everything in one box')+'</span></div>'+kv(two?[['Box 1','BF-SAL-8, 30 ea'],['Box 2','BF-ROPE-L 24, BF-SHM-16 12']]:[['Box 1','3 lines, 66 ea']])+
   (two?'':'<div class="act"><span class="tx">Split the order across boxes</span><button type="button" class="cbn" id="b-bx">+ Box</button></div>')+'</div>'+ship()+'</div>'+packTbl(two)+
   (two?act('2 boxes, 30 + 36 = 66 units. The packing slip prints on complete.','<button type="button" class="bt pri" id="b-cf">Complete Fulfillment (2)</button>'):'');}
 else if(k===4){var pb='<button type="button" class="cbn" id="b-ps">Print Packing Slip</button>';setNav({m:'shp',bc:['Shipping',['SO-20418','cb-s'],'Shipment'],t:'Shipment SHP-8832',chip:['c-info','Awaiting Pickup'],scr:'Shipment',back:1,pa:P?'':pb});
  if(P)h=g2([['Packages','2'],['Units','<span id="sh-u">'+units()+'</span>']])+pb+vl([['Box 1','30 ea, 2 lots'],['Box 2','36 ea']])+xw([]);
  else h=stepper(3)+tl([['Packages','2'],['Units','<span id="sh-u">'+units()+'</span>'],['Type','Carrier'],['Order','Packed']])+
   tbl({t:'Packed items',sub:'Each with its lot and label',g:'46px 74px 1fr 62px 64px 44px',head:['Box','SKU','Item','Lot','Label #','Qty'],rows:PK.map(function(x,i){var ln=LN3.filter(function(l){return l[0]===x[0];})[0];return [mo(BX[0].indexOf(i)>=0?'1':'2'),mo(x[0]),ln[1],mo(x[1]),mo(x[4]),mo(x[6])];}).concat([['Total','','','','',mo(units()),{c:'tot'}]])}).replace('cd tb','cd tb lft')+
   '<div class="two">'+kvc('Shipment',[['Carrier','Coastline Parcel'],['Tracking','CP 4471 0926 3318'],['Ship From','Building A']])+kvc('Order SO-20418',[['Customer','Brindlefen Pet Supply'],['Ship By','Dec 9'],['Progress','Packed']])+'</div>';}
 else{setNav({m:'shp',bc:['Shipping',['SHP-8832','cb-s'],'Packing Slip'],t:'Packing slip SO-20418',chip:['c-ok','Fulfilled'],scr:'Packing slip',back:1});
  var sl=LN3.map(function(l){var lots=PK.filter(function(x){return x[0]===l[0];}).map(function(x){return x[1]==='None'?'No lot':x[1]+' ('+x[6]+')';}).join(', ');return [mo(l[0]),l[1],mo(lots),mo(l[2])];});
  if(P)h=vl(LN3.map(function(l){return [l[0],l[2]+' ea'];}).concat([['Total','<b id="ps-u">'+units()+' ea</b>','tot'],['To Fulfill','<span id="tf-n">4</span>']]))+xw([]);
  else h=tl([['Order','Fulfilled','ok'],['Units','<span id="ps-u">'+units()+'</span>'],['Boxes','2'],['To Fulfill','<span id="tf-n">4</span>']])+
   '<div class="slip"><div class="sh"><span><b>Kestrel Point Fulfillment</b>Building A</span><span><b>Ship To</b>Wagtail Corner, Boise ID</span><span><b>SO-20418</b>Customer PO BPS-7731</span></div>'+
   tbl({t:'Packing slip',sub:'SHP-8832, 2 boxes',g:'74px 1fr 1fr 44px',head:['SKU','Item','Lots','Qty'],rows:sl.concat([['Total','','',mo(units()),{c:'tot'}]])})+'</div>'+
   kvc('Shipment SHP-8832',[['Status','Awaiting Pickup'],['Carrier','Coastline Parcel'],['Customer','Brindlefen Pet Supply']]);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ff',target:function(){return $('b-ff');},prompt:'Fulfill the Brindlefen order',where:function(){return ph()?'below':'below';},run:function(){S.k=1;render();},
 after:['Picks fill in oldest first','Treats split across two labels: 18 from the Feb 2027 lot, then 12 from Apr 2027.'],pc:'Labels prefilled FIFO'},
{id:'pa',target:function(){return $('b-pa');},prompt:'Pick every label',where:'above',run:function(){S.k=2;render();},
 after:['Every line picked','4 labels picked for 66 units. L-50612 is empty and L-51044 has 28 left.'],pc:'66 units picked'},
{id:'bx',target:function(){return $('b-bx');},prompt:'Add a second box',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Packed into two boxes','Box 1 holds 30 treats. Box 2 holds 24 + 12 = 36. 30 + 36 = 66 units.'],pc:'2 boxes, 66 units'},
{id:'cf',target:function(){return $('b-cf');},prompt:'Complete the fulfillment',where:'above',run:function(){S.k=4;render();},
 after:['The shipment is created','SHP-8832 is Awaiting Pickup with 2 boxes. Every item keeps its lot and label.'],pc:'SHP-8832 Awaiting Pickup'},
{id:'ps',target:function(){return $('b-ps');},prompt:'Print the packing slip',where:'below',run:function(){S.k=5;render();},
 after:['Slip printed, order fulfilled','SO-20418 is Fulfilled: 66 units in 2 boxes. 4 orders are left to fulfill.'],pc:'SO-20418 Fulfilled'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
