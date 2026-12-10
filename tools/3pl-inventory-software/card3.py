"""3PL card 3: Pick a client's order from the client's bin, pack it on a pallet and ship it. The Shipping order dialog for
one client order, inside the app shell: Pick from the bin, Pack this order, a Pallet container, Pack, Ship this order,
Ship all packages, and the Shipment dialog with a carrier typed by hand.
Start: Shipping, Sales orders, the Shipping order #SO-9150 dialog on the Pick tab (Salmon chew 6 oz, 96 ea, label 72018
in BRM-C01, 150 available, pick quantity 96). Walkthrough: Pick (96 of 96 picked), Pack this order (Box, Pallet, As is),
Pallet (Pallet 1 is empty), Pack (96 ea on Pallet 1), Ship this order (Awaiting shipment, 1 item, 96 packed), Ship all
packages (Shipment 1: Carrier, Pinecrest Freight, PF-884201, packing slip and bill of lading, Ship 1 package). Labels
follow the product: the tabs Pick, Pack and Ship, the Pick inventory columns Bin, Location, Inventory #, Available, the
containers Box, Pallet and As is. Sums in numbers_check.py."""
SUMMARY = 'Pick a client\'s order from the client\'s bin, pack it on a pallet and ship it (Pick from the bin, Pack this order, a Pallet, Pack, Ship this order, then the Shipment with carrier, tracking and packing slip)'
ARIA = 'Interactive product screen: pick 96 salmon chews from the client bin, pack them on a pallet, ship the order and fill in the shipment with carrier and tracking number'
STEPS = 6
STUDIO = dict(lede='A typical client pick and ship flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Order cutoff alert', 'Pack station checklist', 'Pallet label per client', 'Overdue order digest'],
              built_on='Sales orders, picks, containers and shipments', change='Adds the alert, checklist or label you describe')
STORY = [('Pick done', 'shp', 'row button', 'center right'), ('Pack', 'shp', 'action button', 'bottom right'),
         ('Pallet 1', 'shp', 'tile', 'center'), ('Packed', 'shp', 'inline button', 'center right'),
         ('Ship', 'shp', 'action button', 'bottom right'), ('Shipment 1', 'shp', 'primary button', 'bottom')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.tb .row{min-height:30px}.tb .row .bt{padding:3px 9px;font-size:9.6px}.lt .row>span:nth-child(-n+5){text-align:left}.pk .row>span:nth-child(2){text-align:left}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.12);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}'
 '.dlg .bd{padding:10px 12px;display:flex;flex-direction:column;gap:10px}.dlg .nv{display:flex;align-items:center;gap:10px;padding:5px 12px}.dlg .nv small{font-size:9px;color:#71717A;width:112px}.dlg .nv span{font-family:var(--mn);font-size:10.6px;height:28px;line-height:26px;padding:0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;width:190px;white-space:nowrap}'
 '.dlg .hp{font-size:9.4px;color:#52525B;padding:2px 12px 8px 134px}'
 '.ih{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:10px}.ih b{font-size:11px}.pb{display:block;height:6px;border-radius:3px;background:#E4E4E7;overflow:hidden;flex:1}.pb i{display:block;height:100%;background:#16A34A;border-radius:3px}'
 '.cn3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.cn{border:1px solid #D4D4D8;border-radius:8px;background:#fff;height:58px;font:inherit;font-size:11px;font-weight:600;cursor:pointer;color:#18181B}.cn:hover,.cn.fakehover{background:#F4F4F5;border-color:#18181B}.cn:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.hpx{font-size:9.6px;color:#52525B}.dim{opacity:.4}'
 '.shot.ph .act{flex-wrap:wrap}.shot.ph .act .tx{flex:1 1 100%}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .dlg .ft .bt{height:40px;flex:1}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .ih,.pg .dlg,.pg .nv,.pg .hp,.pg .cn,.pg .hpx';
var SO='SO-9150',CU='Fernhollow Pet Market',LOC='Kestrel Point DC',IT='Salmon chew 6 oz',SK='BRM-SC-6',Q=96,AV=150;
var OL=[['SO-9150',CU,'Dec 12'],['SO-9147','Fernhollow Pet Market','Dec 11'],['SO-9144','Alder Finch Tea retail','Dec 11'],['SO-9141','Tidewell Goods web orders','Dec 10'],['SO-9138','Bramblewick wholesale','Dec 10'],['SO-9135','Fernhollow Pet Market','Dec 9'],['SO-9132','Alder Finch Tea retail','Dec 9']];
var S,WO={0:[['Pick','0% picked']],1:[['Picked','100%']],2:[['Containers','Box, Pallet, As is']],3:[['Pallet','Pallet 1']],4:[['Label','72018']],5:[['Packages','1']],6:[['Packages','1']]};
(function(){var x=[['Order',SO],['Customer',CU],['Ship from',LOC],['Bin','BRM-C01'],['Item',SK],['Ship by','Dec 12'],['Entered','Dec 8'],['Carrier','Typed on the shipment'],['Packer','L. Reyes'],['Scanner','Handheld 05'],['Dock door','Door 2'],['Site',LOC]];for(var q in WO)WO[q]=WO[q].concat(x);})();
function tabs(on){return '<div class="otabs">'+['Pick','Pack','Ship'].map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function olist(){return '<div class="dim"><div class="cd tb lt" style="--g:70px 1fr 90px 112px 52px"><div class="row h"><span>Order #</span><span>Customer</span><span>Order status</span><span>Item availability</span><span>Ship by</span></div>'+OL.map(function(o,i){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span><span class="ch c-info">Unfulfilled</span></span><span><span class="ch c-ok">Fully available</span></span><span class="mono">'+o[2]+'</span></div>';}).join('')+'</div></div>';}
function box(tab,body,sub){return '<div class="cd dlg"><div class="ct">Shipping order #'+SO.slice(3)+'<span class="mut">'+CU+'</span></div>'+tabs(tab)+'<div class="bd">'+body+'</div></div>'+olist();}
function pickTbl(done){var p=done?Q:0;return tbl({t:'Left to pick',sub:SO,g:'1fr 82px 52px 54px 84px 60px 46px',head:['Item','Location','Order #','Qty on SO','Already processed','Left to pick','Ship by'],rows:[[IT+' '+mo(SK),LOC,mo(SO),'<span class="mono" id="so-q">'+Q+' ea</span>','<span class="mono">'+p+' ea</span>','<span class="mono" id="lp">'+(Q-p)+'</span>',mo('Dec 12')]]});}
function pickInv(){return tbl({t:'Pick inventory',sub:IT,g:'66px 1fr 72px 62px 74px 98px',head:['Bin','Location','Inventory #','Available','Pick quantity',''],rows:[[mo('BRM-C01'),LOC,mo('72018'),'<span class="mono" id="av">'+AV+'</span>','<span class="mono" id="pq">'+Q+'</span>','<button type="button" class="bt pri" id="b-pick">Pick</button> <button type="button" class="bt">All</button>']]});}
function prog(p){return '<div class="ih"><b>Pick</b><span class="pb"><i style="width:'+p+'%"></i></span><span id="pp">'+p+'% picked</span></div>';}
function render(){var P=ph(),h='',k=S.k,sc=['Pick','Pick done','Pack','Pallet 1','Packed','Ship','Shipment 1'][k];
 setNav({m:'shp',bc:['Shipping',['Sales orders','cb-so'],SO,sc],t:'Shipping',chip:null,scr:sc,back:k?1:0});
 if(k===0){if(P)h=vl([[IT+' <span class="mut">'+SK+'</span>','Left <b id="lp">'+Q+'</b>'],['Qty on SO','<span id="so-q">'+Q+' ea</span>'],['BRM-C01 <span class="mut">72018, <span id="av">'+AV+'</span> available</span>','<button type="button" class="bt pri" id="b-pick">Pick</button>']])+act('Pick quantity <b id="pq">'+Q+'</b>','')+xw([]);
  else h=box('Pick',prog(0)+pickTbl(0)+pickInv());}
 else if(k===1){if(P)h=act('All <b id="pk-n">'+Q+'</b> items have been picked for this order','<button type="button" class="bt pri" id="b-pack">Pack this order</button>','ok')+vl([[IT+' <span class="mut">'+SK+'</span>','Left <b id="lp">0</b>'],['Picked','<span id="pp">100% picked</span>']])+xw([]);
  else h=box('Pick',prog(100)+pickTbl(1)+act('All <b id="pk-n">'+Q+'</b> items have been picked for this order','<button type="button" class="bt pri" id="b-pack">Pack this order</button>','ok'));}
 else if(k===2){if(P)h=vl([['Create containers',''],['Box','','','','b-box'],['Pallet','','','','b-pal'],['As is','','','','b-as']])+act('Containers let you group inventory before shipping.','')+xw([]);
  else h=box('Pack','<div class="ih"><b>Create containers</b></div><div class="cn3"><button type="button" class="cn" id="b-box">Box</button><button type="button" class="cn" id="b-pal">Pallet</button><button type="button" class="cn" id="b-as">As is</button></div><div class="hpx">Containers let you group inventory before shipping.</div>');}
 else if(k===3){if(P)h=vl([['Pallet 1','This pallet is empty'],[IT,'<span id="pq">'+Q+'</span> ea picked <button type="button" class="bt pri" id="b-pk">Pack</button>']])+xw([]);
  else h=box('Pack',tbl({t:'Pallet 1',sub:'This pallet is empty',g:'1fr 90px 80px',head:['Item','Qty picked',''],rows:[[IT+' '+mo(SK),'<span class="mono" id="pq">'+Q+' ea</span>','<button type="button" class="bt pri" id="b-pk">Pack</button>']]}));}
 else if(k===4){if(P)h=vl([['Pallet 1',IT],['Label','72018'],['Qty','<b id="pq">'+Q+'</b> ea']])+act('All items have been packed for this order','<button type="button" class="bt pri" id="b-ship">Ship this order</button>','ok')+xw([]);
  else h=box('Pack',tbl({t:'Pallet 1',sub:'Packed',g:'1fr 80px 80px',head:['Item','Label #','Qty'],rows:[[IT+' '+mo(SK),mo('72018'),'<span class="mono" id="pq">'+Q+' ea</span>',{c:'new'}]]})+act('All items have been packed for this order','<button type="button" class="bt pri" id="b-ship">Ship this order</button>','ok'));}
 else if(k===5){if(P)h=vl([['Awaiting shipment','Pallet 1'],['Items','1'],['Qty packed','<b id="pq">'+Q+'</b>']])+act('','<button type="button" class="bt pri" id="b-all">Ship all packages</button>')+xw([]);
  else h=box('Ship',tbl({t:'Awaiting shipment',g:'1fr 70px 90px',head:['Package','Items','Qty packed'],rows:[['Pallet 1','<span class="mono">1</span>','<span class="mono" id="pq">'+Q+'</span>']]})+act('','<button type="button" class="bt pri" id="b-all">Ship all packages</button>'));}
 else{if(P)h=vl([['Shipment type','Carrier'],['Carrier','Pinecrest Freight'],['Tracking number','PF-884201'],['Print shipping documents','Packing slip, bill of lading']])+act('','<button type="button" class="bt pri" id="b-ship1">Ship 1 package</button>')+xw([]);
  else h='<div class="cd dlg"><div class="ct">Shipment 1<span class="mut">'+SO+'</span></div><div class="nv"><small>Shipment type</small><span>Carrier</span></div><div class="nv"><small>Carrier</small><span>Pinecrest Freight</span></div><div class="nv"><small>Tracking number</small><span id="trk">PF-884201</span></div><div class="nv"><small>Print shipping documents</small><span>Yes</span></div><div class="hp">Includes packing slip and bill of lading</div><div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-ship1">Ship 1 package</button></div></div>'+olist();}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'pick',target:function(){return $('b-pick');},prompt:'Pick from the bin',where:function(){return ph()?'above':'left';},run:function(){S.k=1;render();},
 after:['Picked from the client\'s bin','All 96 items of Salmon chew 6 oz are picked from BRM-C01.'],pc:'96 of 96 picked'},
{id:'pack',target:function(){return $('b-pack');},prompt:'Pack this order',where:function(){return ph()?'above':'left';},run:function(){S.k=2;render();},
 after:['Choose how it travels','Containers group inventory before shipping: Box, Pallet or As is.'],pc:'Box, Pallet or As is'},
{id:'pal',target:function(){return $('b-pal');},prompt:'Choose Pallet',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['A pallet for this order','Pallet 1 is empty. Salmon chew 6 oz, 96 ea, is waiting to be packed.'],pc:'Pallet 1 is empty'},
{id:'pk',target:function(){return $('b-pk');},prompt:'Pack the line',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['Packed on the pallet','96 ea of label 72018 are on Pallet 1. Every item is packed.'],pc:'96 ea on Pallet 1'},
{id:'ship',target:function(){return $('b-ship');},prompt:'Ship this order',where:function(){return ph()?'above':'left';},run:function(){S.k=5;render();},
 after:['Ready to ship','Awaiting shipment: Pallet 1, 1 item, 96 packed.'],pc:'Pallet 1, 96 packed'},
{id:'all',target:function(){return $('b-all');},prompt:'Ship all packages',where:function(){return ph()?'above':'left';},run:function(){S.k=6;render();},
 after:['Carrier, tracking, packing slip','Pinecrest Freight, tracking PF-884201, packing slip and bill of lading.'],pc:'Pinecrest Freight, PF-884201'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
