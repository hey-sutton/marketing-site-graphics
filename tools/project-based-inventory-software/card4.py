"""Field service card 4: Buy at the supply counter, receive without a PO, put it on the truck. Receiving, Purchase orders:
Receive without PO opens a new receiving page, the vendor is Harbor Point Plumbing Supply with the counter ticket as the
vendor reference (CT-58114), Add items puts one line (PEX-12) on PO-5119-M, Accept opens the Receive items dialog with
100 ft into the bin TRK2 (Truck 2), Save & accept marks the item received, and Finish receiving closes the order, inside
the app shell. Every truck is its own location, so a truck bin is a place stock can be received into.
Start: Receiving, tab Purchase orders (tabs Purchase orders, Transfer orders, Receiving tickets), 3 orders.
Line quantity = accepted + rejected = 100 + 0 = 100 ft. Sums in numbers_check.py."""
import numbers_check as N  # noqa: F401

SUMMARY = 'Buy at the supply counter and receive it onto the truck (Receive without PO, one line, Accept into the bin TRK2, Finish receiving)'
ARIA = 'Interactive product screen: receive a counter purchase without a purchase order, add the PEX tube, accept 100 ft into the Truck 2 bin and finish receiving'
STEPS = 6
STUDIO = dict(lede='A typical counter purchase, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Counter ticket photo', 'Vendor list for counters', 'Default truck per tech', 'Weekly counter buys report'],
              built_on='Receiving, vendors and locations', change='Adds the field, list or report you describe')
STORY = [('Receiving', 'rcv', 'toolbar button', 'top right'), ('New receiving', 'rcv', 'option', 'center left'),
         ('New receiving', 'rcv', 'inline button', 'center right'), ('Purchase order', 'rcv', 'row button', 'center right'),
         ('Receive items', 'rcv', 'dialog button', 'bottom right'), ('Purchase order', 'rcv', 'primary button', 'top right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt,.ct .bt{padding:3px 9px;font-size:9.6px}.bt:disabled{opacity:.4;cursor:default}.pa .bt{height:28px;padding:0 12px}.tb .row{min-height:30px}.tb .row span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
 '.empt1{display:flex;flex-direction:column;align-items:center;gap:2px;padding:14px 0;font-size:10.4px;color:#52525B}.empt1 span{font-size:9.2px;color:#A1A1AA}'
 '.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .fl,.pg .otabs,.pg .dlg .db>*,.pg .dlg .ft>*,.pg .opts button,.pg .two>*,.pa .bt,.pg .hp';
var POS=[['PO-5101','Cobalt Ridge HVAC Supply','','Open','Awaiting shipment'],['PO-5107','Birch Hollow Electrical Supply','','Open','Receiving in progress'],['PO-5112-M','Harbor Point Plumbing Supply','CT-57902','Closed','Received']];
var HP='Harbor Point Plumbing Supply',REF='CT-58114',NEW='PO-5119-M',QTY=100,REJ=0;
var OLD=[['PO-5111-M','Harbor Point Plumbing Supply','CT-57811','Closed','Received'],['PO-5109','Cobalt Ridge HVAC Supply','','Closed','Received'],['PO-5106-M','Harbor Point Plumbing Supply','CT-57544','Closed','Received'],['PO-5104','Birch Hollow Electrical Supply','','Closed','Received'],['PO-5103-M','Harbor Point Plumbing Supply','CT-57390','Closed','Received'],['PO-5100','Cobalt Ridge HVAC Supply','','Closed','Received'],['PO-5098-M','Harbor Point Plumbing Supply','CT-57102','Closed','Received'],['PO-5096','Cobalt Ridge HVAC Supply','','Closed','Received'],['PO-5094-M','Harbor Point Plumbing Supply','CT-56988','Closed','Received'],['PO-5091','Birch Hollow Electrical Supply','','Closed','Received'],['PO-5089-M','Harbor Point Plumbing Supply','CT-56790','Closed','Received'],['PO-5087','Cobalt Ridge HVAC Supply','','Closed','Received'],['PO-5084-M','Harbor Point Plumbing Supply','CT-56611','Closed','Received']];
var S,WO={0:[['Tabs','Purchase orders, Transfer orders, Receiving tickets'],['Open orders','2'],['Closed orders','1'],['Counter buys','Marked -M'],['Today','Dec 10'],['Received by','D. Reyes']],
 1:[['Vendor','Not set yet'],['Vendor reference','Empty'],['Items','None yet'],['Received by','D. Reyes'],['Today','Dec 10'],['Counter buys','Marked -M']],
 2:[['Vendor',HP],['Vendor reference',REF],['Tracking number','None'],['Items','None yet'],['Received by','D. Reyes'],['Today','Dec 10']],
 3:[['Vendor',HP],['Vendor reference',REF],['Status','Open'],['Items','1'],['Received by','D. Reyes'],['Today','Dec 10']],
 4:[['Item','PEX-12'],['Bin','TRK2 (Truck 2)'],['Vendor',HP],['Vendor reference',REF],['Received by','D. Reyes'],['Today','Dec 10']],
 5:[['Vendor',HP],['Vendor reference',REF],['Status','Open'],['Received by','D. Reyes'],['Today','Dec 10'],['Bin','TRK2 (Truck 2)']],
 6:[['Open orders','2'],['Closed orders','2'],['Counter buys','Marked -M'],['Received by','D. Reyes'],['Today','Dec 10'],['Tabs','Purchase orders, Transfer orders, Receiving tickets']]};
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ps(s){return cs(s==='Open'?'c-info':'c-idle',s);}
function ful(s){return cs(s==='Received'?'c-ok':s==='Receiving in progress'?'c-warn':'c-idle',s);}
function recbtn(){return '<button type="button" class="bt pri" id="b-rec">Receive without PO</button>';}
function list(P){var r=POS.concat(P?[]:OLD);if(S.k===6)r.unshift([NEW,HP,REF,'Closed','Received']);
 if(P)return act('',recbtn())+vl(r.map(function(o){return [mo(o[0])+' <span class="mut">'+o[1].split(' ')[0]+'</span>',ps(o[3])];}))+xw([]);
 return '<div class="cd tb" style="--g:70px 1fr 66px 70px 110px"><div class="otabs"><span class="on">Purchase orders</span><span>Transfer orders</span><span>Receiving tickets</span></div><div class="row h"><span>PO #</span><span>Vendor</span><span>Vendor ref</span><span>PO status</span><span>Fulfillment status</span></div>'+
  r.map(function(o,i){return '<div class="row'+(S.k===6&&i===0?' new ok':'')+'"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span class="mono" id="'+(i===0&&S.k===6?'l-ref':'')+'">'+(o[2]||'')+'</span><span>'+ps(o[3])+'</span><span>'+ful(o[4])+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===6){setNav({m:'rcv',bc:['Receiving','Purchase orders'],t:'Receiving',chip:null,scr:'Receiving',pa:P?'':recbtn()});
  h=(k===6?act('<span id="ok-m">This PO is now marked as closed.</span>','','ok'):'')+list(P);}
 else if(k===4){setNav({m:'rcv',bc:['Receiving','Purchase orders',NEW,'Receive items'],t:NEW,chip:['c-info','Open'],scr:'Receive items',back:1});
  h=dlg('Receive items','<div class="hp">Receive an item to accept it into inventory, ready to use.</div><div class="fg c2">'+(P?'':fl('Item','PEX-12 PEX tube, 1/2 in','dis'))+fl('Quantity','<span id="rc-q">'+QTY+' ft</span>','on')+fl('Bin','TRK2 (Truck 2)','on','rc-b')+'</div>','<button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-sa">Save &amp; accept</button>',0,0,1);}
 else{var pre=k<=2,onpo=k>=3,done=k===5;
  setNav({m:'rcv',bc:['Receiving','Purchase orders',onpo?NEW:'New receiving'],t:onpo?NEW:'New receiving',chip:onpo?['c-info','Open']:null,scr:onpo?'Purchase order':'New receiving',back:1});
  var vend=k===1?fl('Vendor','Select a vendor','ph','v-v'):fl('Vendor',k===0?'':HP,k===2||onpo?(onpo?'dis':'on'):'ph','v-v');
  var ms=done?act('<span id="ok-m">Marked this item as received.</span>','','ok'):'';
  h=ms+'<div class="fg c2">'+vend+(k>=2?fl('Vendor reference',REF,'dis','v-ref'):fl('Vendor reference','','dis'))+'</div>';
  if(k===1)h+='<div class="two"><div></div>'+opts([['Cobalt Ridge HVAC Supply'],[HP,'o-hp'],['Birch Hollow Electrical Supply']])+'</div>';
  var addb='<button type="button" class="bt" id="b-add"'+(k>=2?'':' disabled')+'>Add items</button>';
  if(k<=2)h+='<div class="cd tb"><div class="ct">Items'+addb+'</div>'+(P?'':'<div class="empt1"><b>Add items using the button above, then accept or reject them here.</b></div>')+'</div>';
  else if(P)h+='<div class="cd"><div class="ct">Items</div></div>'+vl([[mo('PEX-12')+' <span class="mut">PEX tube</span>','<span id="l-q">'+(done?QTY:0)+' ft</span>'+(done?'':'<button type="button" class="bt" id="b-acc">Accept</button>')]].concat(done?[['Accepted, rejected','<b id="l-a">'+QTY+'</b>, <b id="l-r">'+REJ+'</b>']]:[]))+(done?act('','<button type="button" class="bt pri" id="b-fin">Finish receiving</button>'):'');
  else h+=tbl({t:'Items',sub:done?'1 line':'1 line, nothing received yet',g:'1fr 76px 110px 90px',head:['Item','Vendor SKU','Received qty','Action'],rows:[[mo('PEX-12')+' PEX tube, 1/2 in',mo('PX-12-100'),'<span class="mono" id="l-q">'+(done?QTY+' ft':'0 ft')+'</span>'+(done?' <span class="mut">accepted <b id="l-a">'+QTY+'</b>, rejected <b id="l-r">'+REJ+'</b></span>':''),done?'<span class="mut">Received</span>':'<button type="button" class="bt" id="b-acc">Accept</button>',{c:done?'new ok':''}]]})+
   act(done?'Finish receiving closes the order.':'Accept the line into a bin to receive it.','<button type="button" class="bt'+(done?' pri':'')+'" id="b-fin"'+(done?'':' disabled')+'>Finish receiving</button>');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rec',target:function(){return $('b-rec');},prompt:'Receive a counter purchase',where:function(){return ph()?'below':'end';},run:function(){S.k=1;render();},
 after:['No PO, just a counter purchase','A new receiving page. Pick the vendor to start.'],pc:'Receive without PO'},
{id:'v',target:function(){return $('o-hp');},prompt:'Pick the counter vendor',where:'right',run:function(){S.k=2;render();},
 after:['The counter ticket on the record','Harbor Point Plumbing Supply, vendor reference CT-58114.'],pc:'Vendor and ticket number'},
{id:'add',target:function(){return $('b-add');},prompt:'Add the PEX tube',where:function(){return ph()?'above':'left';},run:function(){S.k=3;render();},
 after:['One line for the PEX tube','PO-5119-M is Open with one line, PEX-12.'],pc:'PO-5119-M, 1 line'},
{id:'acc',target:function(){return $('b-acc');},prompt:'Accept the line',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['Choose the truck bin','100 ft go into bin TRK2, the Truck 2 location.'],pc:'100 ft into TRK2'},
{id:'sa',target:function(){return $('b-sa');},prompt:'Save and accept',where:'above',run:function(){S.k=5;render();},
 after:['On the truck','PEX-12: 100 ft accepted, 0 rejected.'],pc:'100 ft accepted'},
{id:'fin',target:function(){return $('b-fin');},prompt:'Finish receiving',where:function(){return ph()?'above':'above';},run:function(){S.k=6;render();},
 after:['Closed out, nothing to chase','PO-5119-M is Closed, with the counter ticket CT-58114 on it.'],pc:'PO-5119-M is Closed'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
