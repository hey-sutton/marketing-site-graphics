"""Industrial supply distributors card 4: Reserve stock for a contractor's job. A job order that ships in two weeks has a
specific label of pillow block bearings set aside for it, so counter sales cannot take that stock, inside the app shell.
Start: Sales, Orders, Unfulfilled tab. Walkthrough: Open SO-20655 (Northfork Mechanical, 24 + 8 = 32 units, $1,095.60,
Ship By Dec 22), Reserve on PB-208 (labels LB-51102 24, LB-51187 16, LB-51240 20 = 60 on hand), Add LB-51102 (24 of
24), Reserve (24) (the line shows 24 reserved on LB-51102), open PB-208 (60 on hand, 24 reserved for SO-20655, 36
available to other orders). Sums in numbers_check.py."""
SUMMARY = 'Reserve stock for a contractor\'s job (a specific label of bearings is assigned to a job order that ships later, so other orders cannot take it, and the item shows what is left for everyone else)'
ARIA = 'Interactive product screen: open the job order SO-20655, reserve inventory on the pillow block bearing line, add label LB-51102, confirm the reserve, then open the item to see what is left for other orders'
STEPS = 5
STUDIO = dict(lede='A typical reserve for a job order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Reserved stock by customer', 'Reserve aging alert', 'Release reserve on cancel', 'Job pull list print'],
              built_on='Sales orders, labels and items', change='Adds the view, alert or rule you describe')
STORY = [('Orders', 'sal', 'row button', 'center'), ('Sales order', 'sal', 'inline button', 'center right'),
         ('Reserve', 'sal', 'row button', 'upper right'), ('Reserve', 'sal', 'primary button', 'bottom right'),
         ('Sales order', 'sal', 'link', 'center left')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:1px 3px;font:inherit;font-family:var(--mn);font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:32px;padding:0 6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs';
var L=[['PB-208','Pillow block bearing, 1 1/2 in',24,3840],['SP-4016','Sprocket, 40 chain, 16 teeth',8,2175]];
var LB=[['LB-51102','A-21',24,'Oct 21'],['LB-51187','A-21',16,'Nov 12'],['LB-51240','A-22',20,'Dec 1']];
var ORD=[['SO-20651','Cobble Creek Dairy','Dec 10',3,38],['SO-20655','Northfork Mechanical','Dec 22',2,32],['SO-20658','Counter sale','Dec 8',1,6],['SO-20660','Ridgeway Packaging','Dec 12',4,96]];
var S,WO={0:[['Job orders open','3'],['Counter sales today','11'],['Rep','T. Okafor'],['Shipping today','2']],
 1:[['Job','Boiler room shutdown'],['Customer PO #','NM-3306'],['Rep','T. Okafor'],['Terms','Net 30']],
 2:[['Line','PB-208, 24 ea'],['Order','SO-20655'],['Ship By','Dec 22'],['Customer','Northfork Mechanical']],
 3:[['LB-51102','24 ea, A-21'],['Order','SO-20655'],['Ship By','Dec 22'],['Customer','Northfork Mechanical']],
 4:[['Reserved on','LB-51102'],['Job','Boiler room shutdown'],['Customer PO #','NM-3306'],['Rep','T. Okafor']],
 5:[['Category','Bearings'],['Stock UoM','ea'],['Min Stock Level','30'],['Default bin','A-21']]};
(function(){var x=[['Warehouse','Main branch'],['Units','ea'],['Picker','L. Brandt'],['Carrier','Pine Hollow Freight'],['Price list','Industrial B'],['Updated','Dec 8, 16:10']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function onh(){return LB.reduce(function(a,l){return a+l[2];},0);}
function rsv(){return S.k>2?LB[0][2]:0;}
function sot(){return L.reduce(function(a,x){return a+x[2]*x[3];},0);}
function sou(){return L.reduce(function(a,x){return a+x[2];},0);}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Orders'],t:'Orders',chip:null,scr:'Orders'});
  if(P)h=vl(ORD.map(function(o){return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',o[4]+(o[0]==='SO-20655'?'<button type="button" class="bt" id="o-55">Open</button>':'')];}))+xw([]);
  else h=tl([['Unfulfilled','4'],['Ship By this week','3'],['Job orders','1'],['Counter sales','1']])+
   '<div class="cd tb" style="--g:70px 1fr 54px 40px 44px 54px"><div class="otabs"><span class="on">Unfulfilled<i>4</i></span><span>Partially Fulfilled<i>1</i></span><span>Fulfilled</span></div>'+
   '<div class="row h"><span>Order</span><span>Customer</span><span>Ship By</span><span>Lines</span><span>Units</span><span></span></div>'+
   ORD.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2])+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span><span><button type="button" class="bt"'+(o[0]==='SO-20655'?' id="o-55"':'')+'>Open</button></span></div>';}).join('')+'</div>'+
   act('SO-20655 is a contractor\'s job that ships Dec 22. Counter sales draw from the same bins every day.','')+
   '<div class="two">'+kvc('Today',[['Counter sales','11'],['Shipping today','2'],['Picker','L. Brandt']])+kvc('PB-208',[['On Hand','60'],['Bins','A-21, A-22'],['Min Stock Level','30']])+'</div>'+
   tbl({t:'Partially Fulfilled',g:'70px 1fr 60px 70px',head:['Order','Customer','Shipped','Remaining'],rows:[[mo('SO-20638'),'Cobble Creek Dairy',mo('3 of 5'),mo('14 ea')],[mo('SO-20644'),'Millbrook Plastics',mo('2 of 3'),mo('6 ea')]]});}
 else if(k===2||k===3){var ad=k===3;setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-20655','Reserve Inventory'],t:'Reserve Inventory',chip:null,scr:'Reserve',back:1});
  if(P)h=vl([['PB-208 reserved','<b id="r-q">'+(ad?24:0)+' of 24</b>',ad?'ok':'']])+vl(LB.map(function(l,i){return [l[0]+' <span class="mut">'+l[1]+'</span>',l[2]+' ea'+(i?'':ad?' '+'<span class="mut">Added</span>':'<button type="button" class="bt" id="b-add">Add</button>'),i||!ad?'':'ok'];}))+(ad?act('','<button type="button" class="bt pri" id="b-rs">Reserve (24)</button>'):'')+xw([]);
  else h=kvc('Line',[['Order','SO-20655, Northfork Mechanical'],['Item','PB-208, pillow block bearing'],['Qty','24 ea']])+
   tbl({t:'Labels',sub:'PB-208, choose the stock to set aside',g:'76px 50px 60px 40px 1fr',head:['Label #','Bin','Received','Qty',''],rows:LB.map(function(l,i){return [mo(l[0]),mo(l[1]),mo(l[3]),mo(l[2]),i?'':ad?'<span class="mut">Added</span>':'<button type="button" class="bt" id="b-add">Add</button>',{c:i||!ad?'':'new ok'}];})})+
   tl([['Line qty','24'],['Reserved','<span id="r-q">'+(ad?24:0)+' of 24</span>',ad?'ok':''],['On Hand','<span id="r-oh">'+onh()+'</span>'],['Labels','3']])+
   (ad?act('LB-51102 covers the line. Reserved stock is set aside for SO-20655 and other orders cannot use it.','<button type="button" class="bt pri" id="b-rs">Reserve (24)</button>'):act('Pick the labels to set aside for this order.',''));}
 else if(k===5){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'PB-208'],t:'PB-208, Pillow block bearing',chip:['c-ok','In Stock'],scr:'Item',back:1});
  var tt=[['On Hand','<span id="i-oh">'+onh()+'</span>'],['Reserved','<span id="i-rs">'+rsv()+'</span>','hl'],['Available','<span id="i-av">'+(onh()-rsv())+'</span>','ok'],['Labels','3']];
  if(P)h=g2(tt)+vl(LB.map(function(l,i){return [l[0]+' <span class="mut">'+l[1]+'</span>',l[2]+(i?'':' for SO-20655'),i?'':'new'];}))+xw([]);
  else h=tl(tt)+tbl({t:'Labels',g:'76px 50px 60px 40px 1fr',head:['Label #','Bin','Received','Qty','Reserved For'],rows:LB.map(function(l,i){return [mo(l[0]),mo(l[1]),mo(l[3]),mo(l[2]),i?'<span class="mut">Not reserved</span>':mo('SO-20655'),{c:i?'':'new'}];}).concat([['Total','','','<span class="mono" id="i-lt">'+onh()+'</span>','',{c:'tot'}]])})+
   act('Counter sales and other orders can use the 36 on LB-51187 and LB-51240. LB-51102 waits for the job.','','ok')+
   '<div class="two">'+kvc('Item',[['Category','Bearings'],['Stock UoM','ea'],['Min Stock Level','30']])+kvc('Reserved',[['Order','SO-20655'],['Customer','Northfork Mechanical'],['Ship By','Dec 22']])+'</div>';}
 else{var rd=k===4;setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-20655'],t:'SO-20655',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1});
  var tt=[['Lines','2'],['Units','<span id="s-u">'+sou()+'</span>'],['Total','<span id="s-t">'+cc(sot())+'</span>'],['Reserved','<span id="s-r">'+rsv()+'</span>',rd?'ok':'']];
  var pb=rd?'<button type="button" class="lk" id="l-pb">PB-208</button>':'PB-208';
  if(P)h=g2(tt)+vl([[pb+' <span class="mut">24 ea</span>',rd?'24 reserved':'<button type="button" class="bt" id="b-rv">Reserve</button>',rd?'ok':''],['SP-4016 <span class="mut">8 ea</span>',cs('c-ok','In Stock')]])+xw([]);
  else h='<div class="fs">'+[['Customer','Northfork Mechanical'],['Job','Boiler room shutdown'],['Ship By','Dec 22'],['Customer PO #','NM-3306']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   tbl({t:'Lines',g:'64px 1fr 36px 66px 62px 90px',head:['SKU','Item','Qty','Amount','Stock','Reserved'],rows:L.map(function(x,i){return [i?mo(x[0]):pb,x[1],mo(x[2]),mo(cc(x[2]*x[3])),cs('c-ok','In Stock'),i?'<span class="mut">None</span>':rd?mo('24, LB-51102'):'<button type="button" class="bt" id="b-rv">Reserve</button>',{c:!i&&rd?'new ok':''}];})})+
   (rd?act('24 bearings on LB-51102 are set aside for this job until it ships.','','ok'):act('The job ships Dec 22. Until then the bearings sit on open shelves next to the counter stock.',''))+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Order entered for job Boiler room shutdown',mo('T. Okafor','mut')]].concat(rd?[[mo('Dec 8'),'LB-51102 reserved, 24 ea of PB-208',mo('T. Okafor','mut'),{c:'new'}]]:[])});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('o-55');},prompt:'Open the job order',where:'below',run:function(){S.k=1;render();},
 after:['A job that ships in two weeks','SO-20655: 24 + 8 = 32 units, $1,095.60, Ship By Dec 22. Nothing is set aside yet.'],pc:'Ships Dec 22, nothing set aside'},
{id:'rv',target:function(){return $('b-rv');},prompt:'Reserve the bearings',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Choose the stock to set aside','PB-208 is on 3 labels: 24 + 16 + 20 = 60 on hand.'],pc:'3 labels, 60 on hand'},
{id:'add',target:function(){return $('b-add');},prompt:'Add label LB-51102',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['One label covers the line','LB-51102 holds 24, all the job needs: 24 of 24.'],pc:'24 of 24 from LB-51102'},
{id:'rs',target:function(){return $('b-rs');},prompt:'Reserve it',where:'above',run:function(){S.k=4;render();},
 after:['Set aside for the job','LB-51102 is reserved for SO-20655. Other orders cannot use it.'],pc:'LB-51102 held for SO-20655'},
{id:'pb',target:function(){return $('l-pb');},prompt:'Open the item',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['The rest stays free to sell','PB-208: 60 on hand, 24 reserved for the job, 36 available to other orders.'],pc:'24 reserved, 36 available'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
