"""Industrial supply distributors card 1: Sell by the customer's or a competitor's part number, ship from the one item you
stock. Alias items map each number to one stocked item; a sales order is built by their numbers with Add items and the
Shipping Pick tab picks it from the stocked item with Auto pick, inside the app shell.
Start: Inventory, Items, Alias items tab (CRM-6205 and 6205-2RSH both list BRG-6205-2RS, CRM-B52 lists BLT-B52).
Walkthrough: open BRG-6205-2RS (120 + 90 = 210 in stock, Item aliases (2)), Add items on the draft SO-30418 (Search items
with CRM- ticked: Add items (2)), Add items (2) (60 x 7.40 = 444.00, 12 x 18.90 = 226.80, 72 units, $670.80), Save as
unfulfilled, Open in shipping (Pick tab: 210 in stock, 40 in stock, 60 and 12 left to pick), Auto pick (60 from A-12, 12 from
D-03, 72 units). Sums in numbers_check.py."""
SUMMARY = 'Sell by their part number, ship from the one item you stock (an alias item points each customer or interchange number at your stocked item, and the order picks from that item)'
ARIA = 'Interactive product screen: open the stocked bearing BRG-6205-2RS and its two aliases, add two lines to a sales order by the customer\'s part numbers, save it, open it in shipping and Auto pick 72 units from the stocked items'
STEPS = 6
STUDIO = dict(lede='A typical cross reference from their numbers to your stocked items, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Cross reference import from a price file', 'Duplicate number warning', 'Superseded number note', 'Customer number on the pick ticket'],
              built_on='Alias items, sales orders and picks', change='Adds the field, check or report you describe')
STORY = [('Item', 'inv', 'link', 'center'), ('Search items', 'sal', 'header button', 'top right'), ('Sales order', 'sal', 'modal button', 'bottom right'),
         ('Sales order', 'sal', 'primary button', 'bottom right'), ('Pick', 'shp', 'menu item', 'top right'), ('Pick', 'shp', 'header button', 'top right')]

CSS = (
 '.otabs,.mt{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.mt span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on,.mt span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.mt{padding:0 0 0 2px;margin:0 0 2px}.mt .bt{align-self:center;height:26px;padding:0 12px;font-size:10px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:30px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-family:var(--mn);font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.mdl{border:1px solid #D4D4D8;border-radius:10px;background:#fff;box-shadow:0 10px 28px rgba(0,0,0,.16);overflow:hidden}.mdl .mh{padding:9px 12px;font-size:11px;font-weight:600;border-bottom:1px solid #E4E4E7}.dim{opacity:.38;pointer-events:none}'
 '.sf{margin:8px 12px;height:28px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;display:flex;align-items:center;padding:0 10px;font-family:var(--mn);font-size:10.4px;color:#52525B}'
 '.ck{display:inline-grid;place-items:center;width:13px;height:13px;border-radius:3px;background:#18181B;color:#fff;font-size:9px}'
 '.mf{display:flex;justify-content:flex-end;padding:9px 12px;border-top:1px solid #E4E4E7}.mf .bt{height:30px;font-size:10.2px}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:176px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08)}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;width:100%;height:26px;padding:0 8px;border-radius:5px;cursor:pointer}.amn button:hover,.amn button.fakehover{background:#F4F4F5}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px;padding:0 6px}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .amn button{height:42px;font-size:11px}.shot.ph .act .bt{height:42px}.shot.ph .mf{padding:0 0 4px;border:0}.shot.ph .mf .bt{width:100%;height:42px}'
)

WIN = ''

JS = r'''
var CU='Cedar Ridge Mills',WH='Main warehouse';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .mt>*,.pg .amn>*,.pg .lk,.pg .mdl,.pg .mf>*,.pg .sf';
var AL=[['CRM-6205','Bearing 6205 2RS','BRG-6205-2RS'],['6205-2RSH','Bearing 6205 2RSH','BRG-6205-2RS'],['CRM-B52','V-belt B52','BLT-B52'],['CRM-6309','Bearing 6309 2RS','BRG-6309-2RS'],['MLR-HC12','Hose clamp, size 12','HC-12SS'],['CRM-A48','V-belt A48','BLT-A48'],['GRS-EP2','Grease cartridge, EP2','GR-EP2'],['PB-204X','Pillow block 204','PB-204'],['CRM-6312','Bearing 6312 2RS','BRG-6312-2RS'],['MLR-A52','V-belt A52','BLT-A52'],['PB-205X','Pillow block 205','PB-205']];
var BB=[['A-12',120],['A-13',90]],BT=[['D-03',40]];
var SO=[['CRM-6205','Bearing 6205 2RS',60,740,'BRG-6205-2RS','A-12'],['CRM-B52','V-belt B52',12,1890,'BLT-B52','D-03']];
var S,WO={0:[['Alias items','11'],['Stocked items','10']],1:[['Name','Ball bearing 6205, 2RS'],['Default bin','A-12']],3:[['Search','CRM-'],['Matches','2'],['Price list','Industrial A'],['Terms','Net 30']],6:[['Picker','L. Brandt'],['Order','SO-30418']],7:[['Picker','L. Brandt'],['Next','Pack and Ship']]};
(function(){var x=[['Customer',CU],['Customer PO #','CR-77014'],['Ship by','Dec 16'],['Payment terms','Net 30'],['Sales rep','D. Moreno'],['Ship from',WH],['Unit','ea'],['Updated','Dec 9, 08:40']];for(var q=0;q<8;q++)WO[q]=(WO[q]||[]).concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function units(){return SO.reduce(function(a,x){return a+x[2];},0);}
function tot(){return SO.reduce(function(a,x){return a+x[2]*x[3];},0);}
function sum(a){return a.reduce(function(s,b){return s+b[1];},0);}
function tabs(a,on){return '<div class="otabs">'+a.map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function mt(btn){return '<div class="mt"><span class="on">Pick</span><span>Pack</span><span>Ship</span><span class="grow"></span>'+(btn?'<button type="button" class="bt pri" id="b-ap">Auto pick</button>':'')+'</div>';}
function fs(){return '<div class="fs">'+[['Customer',CU],['Ship to','2210 Quarry Rd'],['Ship by','Dec 16'],['Customer PO #','CR-77014']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function lnk(t,id){return '<button type="button" class="lk"'+(id?' id="'+id+'"':'')+'>'+t+'</button>';}
function soRows(P){var k=S.k;return SO.map(function(x,i){return P?[x[0]+' <span class="mut">'+x[1]+'</span>',x[2]+' ea '+cs('c-ok','Fully available')]:[mo(x[0]),x[1],'<span class="mono" id="q-'+i+'">'+x[2]+' ea</span>',mo(cc(x[3])),'<span class="mono" id="a-'+i+'">'+cc(x[2]*x[3])+'</span>',cs('c-ok','Fully available'),{c:k===4?'new':''}];});}
function sotbl(){var t=SO.length;return tbl({t:'Items',sub:'Price list Industrial A',g:'70px 1fr 54px 60px 72px 104px',head:['SKU','Name','Qty','Unit price','Amount','Item availability'],rows:soRows(false).concat([['Total','','<span class="mono" id="t-u">'+units()+'</span>','','<span class="mono" id="t-tot">'+cc(tot())+'</span>','',{c:'tot'}]])});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'Alias items'],t:'Alias items',chip:null,scr:'Alias items'});
  if(P)h=vl(AL.slice(0,6).map(function(a,i){return [a[0],i?a[2]:lnk(a[2],'l-it')];}))+act('Each alias fulfills from the item you stock.','')+xw([]);
  else h=tabs(['Items','Alias items'],'Alias items')+tl([['Alias items','11'],['Stocked items','10'],['On BRG-6205-2RS','2','hl'],['Unit','ea']])+tbl({t:'Alias items',sub:'11 aliases',g:'96px 1fr 130px',head:['SKU','Name','Fulfillment item'],rows:AL.map(function(a,i){return [mo(a[0]),a[1],lnk(a[2],i?'':'l-it')];})})+
   act('Each alias holds no stock of its own. When a customer buys one, the fulfillment item is used.','');}
 else if(k===1){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'BRG-6205-2RS'],t:'BRG-6205-2RS',chip:['c-ok','In Stock'],scr:'Item',back:1});
  var tt=[['In stock','<span id="i-oh">'+sum(BB)+'</span>','ok'],['Item aliases','<span id="i-al">2</span>','hl'],['Bins','2'],['Unit','ea']];
  var tip='When a customer purchases any of these aliases, this item will be used to fulfill the order.';
  if(P)h=g2(tt)+vl(AL.slice(0,2).map(function(a){return [a[0],a[1]];}))+act(tip,'')+xw([]);
  else h='<div class="fs">'+[['Name','Ball bearing 6205, 2RS'],['Type','Buy, Sell'],['Unit','ea'],['Default bin','A-12']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   '<div class="two">'+tbl({t:'Stock by bin',g:'1fr 64px',head:['Bin','In stock'],rows:BB.map(function(b){return [mo(b[0]),mo(b[1])];}).concat([['Total','<span class="mono" id="i-bt">'+sum(BB)+'</span>',{c:'tot'}]])})+
   tbl({t:'Item aliases (2)',g:'84px 1fr',head:['SKU','Name'],rows:AL.slice(0,2).map(function(a){return [mo(a[0]),a[1],{c:'new'}];})})+'</div>'+act(tip,'');}
 else if(k===2||k===3||k===4||k===5){var dr=k<5,so=k===2||k===3;
  setNav({m:'sal',bc:k===3?['Sales',['Orders','cb-or'],'SO-30418','Search items']:['Sales',['Orders','cb-or'],'SO-30418'],t:'SO-30418',chip:dr?['c-idle','Draft']:['c-info','Unfulfilled'],scr:k===3?'Search items':'Sales order',back:1});
  var pg;
  if(k===2||k===3){pg=P?vl([['Customer',CU],['Items','None yet']])+act('','<button type="button" class="bt pri" id="b-add">Add items</button>'):fs()+'<div class="cd tb" style="--g:1fr"><div class="ct">Items<span class="mut">No items yet</span><button type="button" class="bt pri" id="b-add" style="margin-left:auto">Add items</button></div></div>';}
  else{pg=P?vl([['Lines','<b id="t-l">2</b>'],['Units','<b id="t-u">'+units()+'</b>'],['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']].concat(SO.map(function(x,i){return [x[0],'<span id="q-'+i+'">'+x[2]+' ea</span> <small id="a-'+i+'">'+cc(x[2]*x[3])+'</small>',k===4?'new':''];})))+(k===4?act('','<button type="button" class="bt pri" id="b-sv">Save as unfulfilled</button>'):'')+(k===5?'<div class="mw"><div class="amn" role="menu"><button type="button" id="m-ship">Open in shipping</button></div></div>':''):
   fs()+tl([['Lines','<span id="t-l">2</span>'],['Units','<span id="t-un">'+units()+'</span>'],['Total','<span id="t-tt">'+cc(tot())+'</span>'],['Status',dr?'Draft':'Unfulfilled',dr?'':'ok']])+sotbl()+
   (k===4?act('Two lines by the customer\'s numbers. Save the order to make it an open order.','<button type="button" class="bt pri" id="b-sv">Save as unfulfilled</button>'):'<div class="mw"><div class="amn" role="menu"><button type="button" id="m-ship">Open in shipping</button></div></div>');}
  if(k===3){var rows=SO.map(function(x){return '<div class="row"><span><span class="ck">&#10003;</span></span><span>'+mo(x[0])+'</span><span>'+x[1]+'</span></div>';}).join('');
   var md='<div class="mdl"><div class="mh">Search items</div><div class="sf">CRM-</div><div class="mut" style="padding:0 12px 6px;font-size:9.4px">2 items found</div><div class="cd tb" style="--g:28px 86px 1fr;border:0;border-radius:0"><div class="row h"><span></span><span>SKU</span><span>Name</span></div>'+rows+'</div><div class="mf"><button type="button" class="bt pri" id="b-ad2">Add items (2)</button></div></div>';
   h=P?md+xw([]):md+'<div class="dim">'+pg+'</div>';}else h=pg;}
 else{var dn=k===7;setNav({m:'shp',bc:['Shipping',['Sales orders','cb-or'],'SO-30418','Pick'],t:'SO-30418',chip:['c-info','Unfulfilled'],scr:'Pick',back:1});
  var pk=[['BRG-6205-2RS',60,'A-12'],['BLT-B52',12,'D-03']];
  if(P)h=vl(SO.map(function(x,i){return [x[0]+' <span class="mut">as '+x[4]+'</span>',dn?'<span id="pk-'+i+'">'+x[2]+' ea</span> from '+x[5]:'<span id="lp-'+i+'">'+x[2]+'</span> to pick '+cs('c-idle','Not Started'),dn?'ok':'new'];}))+(dn?vl([['Units picked','<b id="pk-u">'+units()+'</b>','ok'],['Left to pick','<b id="lp-t">0</b>']]):act('','<button type="button" class="bt pri" id="b-ap">Auto pick</button>'))+xw([]);
  else h=mt(!dn)+(dn?tbl({t:'Picked items',g:'96px 1fr 70px 70px',head:['Item','Sold as','Qty','Bin'],rows:SO.map(function(x,i){return [mo(x[4]),x[0]+' '+x[1],'<span class="mono" id="pk-'+i+'">'+x[2]+' ea</span>',mo(x[5]),{c:'ok'}];}).concat([['Total','','<span class="mono" id="pk-u">'+units()+'</span>','',{c:'tot'}]])}):'')+
   tbl({t:'Left to pick',sub:'SO-30418, ship by Dec 16',g:'1fr 92px 150px 62px',head:['Sold as','Pick from','In stock','Left to pick'],rows:SO.map(function(x,i){var st=i?sum(BT):sum(BB),lf=dn?0:x[2];return ['<span class="mono">'+x[0]+'</span> '+x[1],mo(x[4]),'<span class="mono">'+st+(dn?'':' ('+(i?'D-03 40':'A-12 120, A-13 90')+')')+'</span>','<span class="mono" id="lp-'+i+'">'+lf+' ea</span>',{c:dn?'ok':''}];})})+
   act(dn?'Nothing left to pick. <b id="pk-t">'+units()+'</b> units picked: CRM-6205 from BRG-6205-2RS, CRM-B52 from BLT-B52.':'Ordered by their numbers. Each line picks from the item you stock.','',dn?'ok':'');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'it',target:function(){return $('l-it');},prompt:'Open the stocked item',where:'below',run:function(){S.k=1;render();},
 after:['Two numbers, one stocked item','BRG-6205-2RS: 120 + 90 = 210 in stock, with two item aliases.'],pc:'210 in stock, 2 aliases'},
{id:'add',target:function(){if(S.k===1){S.k=2;render();}return $('b-add');},prompt:'Add items to the order',where:function(){return ph()?'above':'end';},run:function(){S.k=3;render();},
 after:['Search by their number','CRM-6205 and CRM-B52 found by the customer\'s own numbers.'],pc:'Add items (2)'},
{id:'ad2',target:function(){return $('b-ad2');},prompt:'Add the 2 items',where:'above',run:function(){S.k=4;render();},
 after:['The order reads in their numbers','60 at $7.40 and 12 at $18.90: 72 units, $670.80.'],pc:'72 units, $670.80'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save as unfulfilled',where:'above',run:function(){S.k=5;render();},
 after:['Saved as an open order','SO-30418 is Unfulfilled: 2 lines, 72 units, $670.80.'],pc:'Unfulfilled'},
{id:'ship',target:function(){return $('m-ship');},prompt:'Open in shipping',where:'above',run:function(){S.k=6;render();},
 after:['It picks from the item you stock','60 from BRG-6205-2RS (210 in stock) and 12 from BLT-B52 (40 in stock).'],pc:'Pick tab, 72 to pick'},
{id:'ap',target:function(){return $('b-ap');},prompt:'Auto pick',where:function(){return ph()?'above':'below';},run:function(){S.k=7;render();},
 after:['Ordered by theirs, picked as yours','60 from A-12 and 12 from D-03: 72 units, nothing left to pick.'],pc:'72 units picked'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
