"""Industrial supply distributors card 1: The customer's part number finds your item. A customer sends one more line by
their own part number; it is an alias item that maps to the one bearing you stock, the stocked item lists every number
that points to it, and the order picks through the stocked item, inside the app shell.
Start: SO-20614, Unfulfilled, the field prefilled with RPC-88140 (read only). Walkthrough: Add Line (RPC-88140, alias of
BRG-6204, 40 at $8.65 = $346.00, 136 available; 4 lines, 170 units, $667.60), open BRG-6204 (96 + 52 + 12 = 160 on hand,
24 + 40 = 64 committed, 96 available, 3 aliases), Open SO-20614 (4 of 4 lines In Stock), Fulfill (the pick is prefilled,
RPC-88140 picks BRG-6204 from A-12), Pick All (4) (100 + 6 + 24 + 40 = 170 units). Sums in numbers_check.py."""
SUMMARY = 'The customer\'s part number finds your item (an alias item maps a customer part number to the one bearing you stock, the stocked item lists every number that points to it, and the order picks through the stocked item)'
ARIA = 'Interactive product screen: add a line by the customer\'s part number RPC-88140, open the stocked bearing BRG-6204 and its three aliases, go back to the order, then fulfill it and pick all four lines'
STEPS = 5
STUDIO = dict(lede='A typical cross reference from a customer\'s part number to your stocked item, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Customer part # on the packing slip', 'Interchange lookup report', 'Alias import from a price file', 'Duplicate number warning'],
              built_on='Items, alias items, sales orders and picks', change='Adds the field, check or report you describe')
STORY = [('Sales order', 'sal', 'field button', 'top'), ('Sales order', 'sal', 'link', 'center'),
         ('Item', 'inv', 'row button', 'lower right'), ('Sales order', 'sal', 'primary button', 'bottom right'),
         ('Pick', 'shp', 'primary button', 'bottom')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:1px 3px;font:inherit;font-family:var(--mn);font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.stepr{display:flex;gap:6px;align-items:center;font-size:9.6px;color:#71717A;white-space:nowrap}.stepr b{color:#18181B;font-weight:600}'
 '.al{display:inline-flex;align-items:center;gap:4px}.fb input.w{width:132px}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:32px;padding:0 6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .stepr';
var L=[['HC-12SS','Hose clamp, size 12, stainless',100,84,'B-04',340],['VB-A48','V belt, A section, 48 in',6,1420,'D-21',18],['GR-EP2','Grease cartridge, EP2, 14 oz',24,635,'C-07',61]];
var NL=['RPC-88140','BRG-6204','Ball bearing 6204, sealed',40,865,'A-12'];
var BINS=[['A-12',96],['A-13',52],['C-02',12]];
var CM=[['SO-20588','Millbrook Plastics','MPL-3310',24]];
var AL=[['RPC-88140','Ridgeway Packaging','Customer part #'],['MPL-3310','Millbrook Plastics','Customer part #'],['KV-204SS','Any customer','Interchange number']];
var S,WO={0:[['Customer PO #','RP-55108'],['Ship By','Dec 11'],['Price list','Industrial A'],['Rep','T. Okafor'],['Terms','Net 30'],['Entered','Dec 8'],['Carrier','Pine Hollow Freight'],['Lines','3']],
 1:[['RPC-88140','Alias of BRG-6204'],['Own stock','None'],['Available','136 ea'],['Customer PO #','RP-55108'],['Ship By','Dec 11'],['Rep','T. Okafor'],['Terms','Net 30'],['Price list','Industrial A']],
 2:[['Default bin','A-12'],['Category','Bearings'],['Type','Buy, Sell'],['Stock UoM','ea'],['Min Stock Level','60'],['Standard Cost','$5.10'],['Incoming','100, PO-3127'],['Vendor lead time','6 days']],
 3:[['BRG-6204','96 available'],['Ship By','Dec 11'],['Customer PO #','RP-55108'],['Rep','T. Okafor'],['Terms','Net 30'],['Carrier','Pine Hollow Freight'],['Price list','Industrial A'],['Entered','Dec 8']],
 4:[['RPC-88140','Picks BRG-6204'],['Bins','A-12, B-04, C-07, D-21'],['Picker','L. Brandt'],['Ship By','Dec 11'],['Carrier','Pine Hollow Freight'],['Customer','Ridgeway Packaging'],['Device','Handheld 03'],['Order','SO-20614']],
 5:[['Next','Pack and Ship'],['Picker','L. Brandt'],['RPC-88140','40 from A-12'],['Ship By','Dec 11'],['Carrier','Pine Hollow Freight'],['Customer','Ridgeway Packaging'],['Device','Handheld 03'],['Order','SO-20614']]};
(function(){var x=[['Warehouse','Main branch'],['Orders open','9'],['Units','ea'],['Updated','Dec 8, 10:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function hasNew(){return S.k>0;}
function lines(){return hasNew()?L.length+1:L.length;}
function units(){return L.reduce(function(a,x){return a+x[2];},0)+(hasNew()?NL[3]:0);}
function tot(){return L.reduce(function(a,x){return a+x[2]*x[3];},0)+(hasNew()?NL[3]*NL[4]:0);}
function onh(){return BINS.reduce(function(a,b){return a+b[1];},0);}
function cmt(){return CM.reduce(function(a,c){return a+c[3];},0)+(hasNew()?NL[3]:0);}
function avb(){return onh()-CM.reduce(function(a,c){return a+c[3];},0);}
function f1(){return fb({lab:'Their part #',id:'iq',v:NL[0],b:'b-add',bt:'Add Line',done:S.k>0?'Added':'',ctx:S.k>0?'':'From Ridgeway Packaging'});}
function ilink(){return '<button type="button" class="lk" id="l-it">'+NL[1]+'</button>';}
function soRows(P){var k=S.k,out=[];
 L.forEach(function(x){if(P)out.push([x[0],x[2]+' ea '+cs('c-ok','In Stock'),'']);else out.push([mo(x[0]),x[1],mo(x[2]),mo(x[5]),mo(cc(x[2]*x[3])),cs('c-ok','In Stock')]);});
 if(k>0){if(P)out.push([NL[0],'Alias of '+ilink(),k===1?'new':'']);
  else out.push([mo(NL[0]),'<span class="al">'+cs('c-info','Alias')+' of '+ilink()+'</span>','<span class="mono" id="q-n">'+NL[3]+'</span>','<span class="mono" id="q-av">'+avb()+'</span>','<span class="mono" id="q-am">'+cc(NL[3]*NL[4])+'</span>',cs('c-ok','In Stock'),{c:k===1?'new':''}]);}
 return out;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===1||k===3){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-20614'],t:'SO-20614',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1});
  var tt=[['Lines','<span id="t-l">'+lines()+'</span>'],['Units','<span id="t-u">'+units()+'</span>'],['Total','<span id="t-tot">'+cc(tot())+'</span>'],['Stock',k===3?'<span id="t-st">4 of 4</span>':'In Stock',k===3?'ok':'']];
  if(P){if(k===0)h=f1()+vl(soRows(true))+xw([]);
   else if(k===1)h=vl(soRows(true).slice(2).concat([['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']]))+xw([]);
   else h=vl([['Lines In Stock','<b id="t-st">4 of 4</b>','ok'],['Units','<b id="t-u">'+units()+'</b>'],['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']])+act('','<button type="button" class="bt pri" id="b-ful">Fulfill</button>')+xw([]);}
  else{h='<div class="fs">'+[['Customer','Ridgeway Packaging'],['Ship To','4410 Mill Race Rd'],['Ship By','Dec 11'],['Customer PO #','RP-55108']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   (k<3?f1():'')+tl(tt)+
   tbl({t:'Lines',sub:'<span class="stepr"><b>1 Pick</b> › 2 Pack and Ship › 3 Shipment</span>',g:'70px 1fr 40px 44px 66px 62px',head:['SKU','Item','Qty','Avail.','Amount','Stock'],rows:soRows(false)})+
   (k===0?act('Ridgeway sent one more line by their own part number. Nobody here stocks a SKU called RPC-88140.',''):k===1?act('RPC-88140 is an alias. It holds no stock of its own and picks from BRG-6204.',''):act('All 4 lines are In Stock. The pick comes from the stocked items.','<button type="button" class="bt pri" id="b-ful">Fulfill</button>','ok'))+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 6'),'Quote Q-4471 sent, price list Industrial A',mo('T. Okafor','mut')],[mo('Dec 8'),'Converted from quote Q-4471',mo('T. Okafor','mut')]].concat(k>0?[[mo('Dec 8'),'Line added by customer part # RPC-88140',mo('T. Okafor','mut'),{c:k===1?'new':''}]]:[])})+
   '<div class="two">'+kvc('Order',[['Price list','Industrial A'],['Terms','Net 30'],['Rep','T. Okafor']])+kvc('Shipping',[['Type','Carrier'],['Carrier','Pine Hollow Freight'],['Ship From','Main branch']])+'</div>';}}
 else if(k===2){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],NL[1]],t:NL[1]+', '+NL[2],chip:['c-ok','In Stock'],scr:'Item',back:1});
  var tt=[['On Hand','<span id="i-oh">'+onh()+'</span>'],['Committed','<span id="i-cm">'+cmt()+'</span>'],['Available','<span id="i-av">'+(onh()-cmt())+'</span>','ok'],['Aliases','<span id="i-al">'+AL.length+'</span>','hl']];
  var crow=CM.map(function(c){return [c[0],c[1],c[2],c[3],''];}).concat([['SO-20614','Ridgeway Packaging',NL[0],NL[3],'<button type="button" class="bt" id="o-so">Open</button>']]);
  if(P)h=g2(tt)+vl(AL.map(function(a){return [a[0],a[2].replace(' #','')];}).concat([['SO-20614 <span class="mut">as '+NL[0]+'</span>',NL[3]+' ea<button type="button" class="bt" id="o-so">Open</button>','ok']]))+xw([]);
  else h=tl(tt)+'<div class="two">'+tbl({t:'Stock by bin',g:'1fr 60px',head:['Bin','On Hand'],rows:BINS.map(function(b){return [mo(b[0]),mo(b[1])];}).concat([['Total','<span class="mono" id="i-bt">'+onh()+'</span>',{c:'tot'}]])})+
   tbl({t:'Aliases',sub:'Each fulfills from '+NL[1],g:'76px 1fr',head:['Alias SKU','Number used by'],rows:AL.map(function(a,i){return [mo(a[0]),a[1]+' <span class="mut">'+a[2]+'</span>',{c:i===0?'new':''}];})})+'</div>'+
   act('Aliases hold no stock and are never in a BOM. Every one of them plans and picks from '+NL[1]+'.','')+
   tbl({t:'Committed',sub:'Open orders using this item',g:'70px 1fr 76px 40px 56px',head:['Order','Customer','Ordered as','Qty',''],rows:crow.map(function(c,i){return [mo(c[0]),c[1],mo(c[2]),mo(c[3]),c[4],{c:i?'new':''}];})});}
 else{var dn=k===5;setNav({m:'shp',bc:['Shipping',['Fulfill','cb-fl'],'SO-20614','Pick'],t:'Pick SO-20614',chip:dn?['c-ok','Ready']:['c-idle','Not Started'],scr:'Pick',back:1});
  var pr=L.map(function(x){return [x[0],x[0],x[4],x[2]];}).concat([[NL[0],NL[1],NL[5],NL[3]]]);
  if(P)h=vl(pr.slice(2).map(function(r,i){return [r[0]+(r[0]!==r[1]?' <span class="mut">as '+r[1]+'</span>':''),r[3]+' ea, '+r[2],i===1?(dn?'ok':'new'):''];}).concat([['Units','<b id="pk-t">'+units()+'</b>','tot']]))+(dn?vl([['Lines picked','<b>4 of 4</b>','ok']]):act('','<button type="button" class="bt pri" id="b-pa">Pick All (4)</button>'))+xw([]);
  else{h=tl([['Lines','<span id="pk-l">'+(dn?'4 of 4':'0 of 4')+'</span>',dn?'ok':''],['Units','<span id="pk-u">'+units()+'</span>'],['Bins','4'],['Progress',dn?'In Progress':'Not Started']])+
   tbl({t:'Pick list',sub:'<span class="stepr"><b>1 Pick</b> › 2 Pack and Ship › 3 Shipment</span>',g:'72px 1fr 72px 40px 40px 66px',head:['Line','Item','Pick SKU','Bin','Qty','Status'],rows:pr.map(function(r,i){var nm=i<3?L[i][1]:NL[2];return [mo(r[0]),nm,mo(r[1],r[0]!==r[1]?'up':''),mo(r[2]),mo(r[3]),dn?cs('c-ok','Picked'):cs('c-idle','Not Started'),{c:i===3?(dn?'new ok':'new'):''}];}).concat([['Total','','','','<span class="mono" id="pk-t">'+units()+'</span>','',{c:'tot'}]])})+
   (dn?act('4 of 4 lines picked, 170 units. RPC-88140 went out as 40 of BRG-6204 from bin A-12. Next: Pack and Ship.','','ok'):act('Prefilled from stock. Line RPC-88140 picks '+NL[1]+', 40 from bin A-12.','<button type="button" class="bt pri" id="b-pa">Pick All (4)</button>'))+
   '<div class="two">'+kvc('Order',[['Customer','Ridgeway Packaging'],['Ship By','Dec 11'],['Carrier','Pine Hollow Freight']])+kvc('Picker',[['Name','L. Brandt'],['Device','Handheld 03'],['Started',dn?'Dec 8, 10:12':'Not yet']])+'</div>';}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'add',target:function(){return $('b-add');},prompt:'Add their part number',where:'below',run:function(){S.k=1;render();},
 after:['Their part number finds your item','RPC-88140 is an alias of BRG-6204: 40 at $8.65, 136 available. The order is now $667.60.'],pc:'RPC-88140 picks BRG-6204'},
{id:'it',target:function(){return $('l-it');},prompt:'Open the stocked item',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Three numbers, one stocked item','Two customer part numbers and an interchange number, all from BRG-6204: 96 + 52 + 12 = 160 on hand.'],pc:'3 aliases, 160 on hand'},
{id:'so',target:function(){return $('o-so');},prompt:'Back to the order',where:'above',run:function(){S.k=3;render();},
 after:['Every line is in stock','4 lines, 170 units, $667.60. BRG-6204 keeps 96 available after this order.'],pc:'4 of 4 lines In Stock'},
{id:'ful',target:function(){return $('b-ful');},prompt:'Fulfill the order',where:'above',run:function(){S.k=4;render();},
 after:['It picks the stocked item','The pick is prefilled. Line RPC-88140 picks BRG-6204, 40 from bin A-12.'],pc:'RPC-88140 picks from A-12'},
{id:'pa',target:function(){return $('b-pa');},prompt:'Pick all four lines',where:'above',run:function(){S.k=5;render();},
 after:['Ordered by their number, picked as yours','4 of 4 lines picked: 100 + 6 + 24 + 40 = 170 units.'],pc:'4 of 4 lines, 170 units'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
