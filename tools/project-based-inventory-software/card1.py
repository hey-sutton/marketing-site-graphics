"""Field service card 1: Restock a truck from the shop. One Auto-receive transfer order from Main shop to Truck 4: the type
dialog, a blank order, To set to Truck 4, Pick to populate order (five scanned rows from the shop bins), Add items, Save,
and the order is Completed, inside the app shell. Every truck is its own location (an address with one bin).
Start: Inventory, Transfer orders (the only tab is All). Walkthrough: New transfer order (Transfer order type, Auto-receive
is the type used last), Next (blank order, From Main shop, Pick to populate order is off until To is set), To Truck 4,
Pick to populate order (5 items scanned), Add items (5 lines, 6 + 4 + 3 + 12 = 25 ea and 50 ft of copper), Save (TO-0412
Completed). Sums in numbers_check.py."""
import numbers_check as N  # noqa: F401

SUMMARY = 'Restock a truck from the shop (an Auto-receive transfer order from Main shop to Truck 4, five scanned lines, saved and Completed)'
ARIA = 'Interactive product screen: start an Auto-receive transfer order, send it to Truck 4, scan five items from the shop bins into it, add them and save the order'
STEPS = 6
STUDIO = dict(lede='A typical truck restock, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Restock list by truck', 'Photo of the loaded truck', 'Tech sign off on a transfer', 'Weekly restock report'],
              built_on='Transfer orders, locations and items', change='Adds the list, field or report you describe')
STORY = [('Transfer orders', 'inv', 'toolbar button', 'top right'), ('Transfer order type', 'inv', 'dialog button', 'bottom right'),
         ('New transfer order', 'inv', 'option', 'center left'), ('New transfer order', 'inv', 'inline button', 'top right'),
         ('Pick inventory', 'inv', 'dialog button', 'bottom right'), ('New transfer order', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.tb .row .bt,.ct .bt{padding:3px 9px;font-size:9.6px}.bt:disabled{opacity:.4;cursor:default}.pa .bt{height:28px;padding:0 12px}'
 '.empt1{display:flex;flex-direction:column;align-items:center;gap:2px;padding:14px 0;font-size:10.4px;color:#52525B}.empt1 span{font-size:9.2px;color:#A1A1AA}'
 '.sc{display:flex;gap:10px;align-items:flex-end}.sc .fl:first-child{flex:1}.sc .fl:last-child{width:150px}'
 '.shot.ph .sc{flex-direction:column;align-items:stretch}.shot.ph .sc .fl:last-child{width:auto}.shot.ph .act .bt{height:42px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .rc,.pg .fl,.pg .dlg .db>*,.pg .dlg .ft>*,.pg .opts button,.pg .two>*,.pa .bt';
var L=[['CAP-455','Run capacitor, 45/5 MFD','A-07',6,'ea',38],['CON-30A','Contactor, 30 A, 1 pole','A-12',4,'ea',22],['IGN-HS2','Hot surface igniter','B-03',3,'ea',15],['FLT-1625','Pleated filter, 16x25x1','C-09',12,'ea',140],['CU-38','Copper tube, 3/8 in','D-04',50,'ft',600]];
var OLD=[],DD=['Dec 2','Dec 1','Nov 30','Nov 29','Nov 28','Nov 26','Nov 25','Nov 24','Nov 22','Nov 21','Nov 19','Nov 18','Nov 17','Nov 14','Nov 13'];DD.forEach(function(d,i){OLD.push(['TO-0'+(408-i),'Completed',['Truck 2','Truck 6','Truck 4'][i%3],d]);});
var EARL=[['TO-0411','Open','Truck 4','Dec 9'],['TO-0410','Completed','Truck 6','Dec 8'],['TO-0409','Completed','Truck 2','Dec 3']];
var S,WO={0:[['Locations','Main shop, Truck 2, 4, 6'],['Open orders','1'],['Completed this week','2']],
 1:[['Auto-pick','Picked, shipped by hand'],['Manual','Picked, packed and shipped'],['Type last used','Auto-receive']],
 2:[['Type','Auto-receive'],['Created by','D. Reyes'],['Created on','Dec 10']],
 3:[['Type','Auto-receive'],['Pick to populate order','Ready'],['Created by','D. Reyes']],
 4:[['From','Main shop'],['To','Truck 4'],['Type','Auto-receive']],
 5:[['Type','Auto-receive'],['Lines','5'],['Created by','D. Reyes']],
 6:[['Created on','Dec 10'],['Created by','D. Reyes'],['Lines','5']]};
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function stt(s){return cs(s==='Completed'?'c-ok':'c-info',s);}
function newbtn(){return '<button type="button" class="bt pri" id="b-new">New transfer order</button>';}
function fromto(to){if(ph())return fl('From Main shop, to',to?'Truck 4':'Select an address',to?'on':'ph');return '<div class="fg c2">'+fl('From','Main shop','dis')+fl('To',to?'Truck 4':'Select an address',to?'on':'ph')+'</div>';}
function items(n,P){var b='<button type="button" class="bt" id="b-pick"'+(S.k===3||S.k===5?'':' disabled')+'>Pick to populate order</button>';
 if(!n)return '<div class="cd tb"><div class="ct">Items'+b+'</div>'+(P?'':'<div class="empt1"><b>No items yet</b><span>Pick inventory to add the first line.</span></div>')+'</div>';
 if(P)return '<div class="cd"><div class="ct">Items<span class="mut">Main shop to Truck 4</span></div></div>'+vl(L.map(function(x,i){return [mo(x[0])+' <span class="mut">'+x[2]+'</span>','<span id="f-q'+i+'">'+x[3]+' '+x[4]+'</span> <small>picked <b id="f-p'+i+'">'+x[3]+'</b></small>'];}));
 return tbl({t:'Items '+b,g:'1fr 84px 70px 70px',head:['Item','Quantity available','To transfer','Picked'],rows:L.map(function(x,i){return [mo(x[0])+' '+x[1],mo(x[5]+' '+x[4]),'<span class="mono" id="f-q'+i+'">'+x[3]+' '+x[4]+'</span>','<span class="mono" id="f-p'+i+'">'+x[3]+' '+x[4]+'</span>',{c:'new'}];})});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Transfer orders'],t:'Transfer orders',chip:null,scr:'Transfer orders',pa:P?'':newbtn()});
  if(P)h=act('',newbtn())+vl(EARL.map(function(o){return [o[0]+' <span class="mut">'+o[2]+'</span>',stt(o[1])];}))+xw([]);
  else h='<div class="cd tb" style="--g:90px 90px 1fr 1fr 70px"><div class="otabs"><span class="on">All</span></div><div class="row h"><span>Transfer order</span><span>Status</span><span>From</span><span>To</span><span>Created on</span></div>'+
   EARL.concat(OLD).map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+stt(o[1])+'</span><span>Main shop</span><span>'+o[2]+'</span><span>'+mo(o[3])+'</span></div>';}).join('')+
   '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 18 of 18</span></div></div>';}
 else if(k===1){setNav({m:'inv',bc:['Inventory','Transfer orders','Transfer order type'],t:'New transfer order',chip:null,scr:'Transfer order type',back:1});
  var rc=function(b,t,on){return '<div class="rc'+(on?' on':'')+'"><i></i><span><b>'+b+'</b>'+(P&&!on?'':'<span>'+t+'</span>')+'</span></div>';};
  h=dlg('Transfer order type',(P?'':'<div class="hp">Choose how this transfer order should be fulfilled.</div>')+rc('Manual','These items will be manually picked, packed, shipped and received at the destination location.',0)+rc('Auto-pick','Selected inventory will be immediately picked for this transfer order. These items will be manually shipped and received at the destination location.',0)+
   rc('Auto-receive','Selected inventory will be immediately marked shipped and received at the designated destination bin.',1),'<button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-next">Next</button>',0,0,1);}
 else if(k===2||k===3||k===5){setNav({m:'inv',bc:['Inventory','Transfer orders','New transfer order'],t:'New transfer order',chip:null,scr:'New transfer order',back:1});
  var sv='<button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-save"'+(k===5?'':' disabled')+'>Save</button>';
  h=P&&k===5?'':fromto(k>2);
  if(k===2)h+='<div class="two"><div></div>'+opts([['Truck 2'],['Truck 4','o-t4'],['Truck 6']])+'</div>';
  h+=items(k===5,P);if(!P||k===5)h+=act('',sv);}
 else if(k===4){setNav({m:'inv',bc:['Inventory','Transfer orders','New transfer order','Pick inventory'],t:'Pick inventory to populate',chip:null,scr:'Pick inventory',back:1});
  var ad='<button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-add">Add items</button>';
  if(P)h=dlg('Pick inventory to populate','<div class="hp"><b id="sc-n">'+L.length+' items scanned</b> to bin TRK4</div>'+vl(L.map(function(x,i){return [mo(x[0])+' <span class="mut">'+x[2]+'</span>','<span id="sc-q'+i+'">'+x[3]+' '+x[4]+'</span> <small>of '+x[5]+'</small>'];})),ad,0,0,1);
  else h=dlg('Pick inventory to populate','<div class="sc">'+fl('Scan','Scan an item barcode...','ph')+fl('Default destination bin','TRK4','on')+'</div><div class="hp"><b id="sc-n">'+L.length+' items scanned</b></div>'+
   tbl({t:'Scanned',g:'1fr 64px 92px 84px 70px',head:['Item','Source bin','Quantity available','Destination bin','Qty to pick'],rows:L.map(function(x,i){return [mo(x[0])+' '+x[1],mo(x[2]),mo(x[5]+' '+x[4]),mo('TRK4'),'<span class="mono" id="sc-q'+i+'">'+x[3]+' '+x[4]+'</span>'];})}),ad);}
 else{setNav({m:'inv',bc:['Inventory','Transfer orders','TO-0412'],t:'TO-0412',chip:['c-ok','Completed'],scr:'Transfer order',back:1});
  var ms=act('<span id="ok-m">Successfully created transfer order.</span>','','ok');
  if(P)h=ms+vl([['Main shop to Truck 4','Auto-receive']].concat(L.map(function(x,i){return [mo(x[0]),'<span id="ro-q'+i+'">'+x[3]+' '+x[4]+'</span>'];})));
  else h=ms+'<div class="fg c4">'+fl('From','Main shop','dis')+fl('To','Truck 4','dis')+fl('Type','Auto-receive','dis')+fl('Created on','Dec 10','dis')+'</div>'+
   tbl({t:'Items',g:'1fr 70px 70px',head:['Item','To transfer','Picked'],rows:L.map(function(x,i){return [mo(x[0])+' '+x[1],'<span class="mono" id="ro-q'+i+'">'+x[3]+' '+x[4]+'</span>','<span class="mono" id="ro-p'+i+'">'+x[3]+' '+x[4]+'</span>',{c:'new ok'}];})});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'new',target:function(){return $('b-new');},prompt:'Start a transfer order',where:function(){return ph()?'below':'end';},run:function(){S.k=1;render();},
 after:['A restock starts as a transfer order','Auto-receive picks and receives in one step, so there is nothing to ship by hand.'],pc:'Auto-receive: pick and receive'},
{id:'next',target:function(){return $('b-next');},prompt:'Continue with Auto-receive',where:'above',run:function(){S.k=2;render();},
 after:['A blank order from Main shop','From is Main shop. To is empty, and Pick to populate order waits for it.'],pc:'From Main shop, To empty'},
{id:'to',target:function(){return $('o-t4');},prompt:'Send it to Truck 4',where:'right',run:function(){S.k=3;render();},
 after:['Each truck is a location','To is Truck 4. Pick to populate order is on.'],pc:'To Truck 4'},
{id:'pick',target:function(){return $('b-pick');},prompt:'Pick to populate the order',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Scan from the shop bins','5 items scanned: 6 + 4 + 3 + 12 = 25 ea, plus 50 ft of copper tube.'],pc:'5 items scanned'},
{id:'add',target:function(){return $('b-add');},prompt:'Add the scanned items',where:'above',run:function(){S.k=5;render();},
 after:['Five lines on one order','6, 4, 3 and 12 ea and 50 ft are picked, ready to save.'],pc:'5 lines on the order'},
{id:'save',target:function(){return $('b-save');},prompt:'Save the order',where:'above',run:function(){S.k=6;render();},
 after:['Done. The parts are on the truck.','TO-0412 is Completed: Main shop to Truck 4.'],pc:'TO-0412 Completed'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
