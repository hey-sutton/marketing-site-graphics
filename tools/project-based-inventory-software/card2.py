"""Field service card 2: Buy what the open orders are short. Planning, Plan by item: the table is sorted by Net, the lowest
first, Buy on TXV-3T opens the New purchase order dialog with the vendor and the line already filled, Save makes PO-5118
(Open), Close goes back to the list loaded before the order, and Refresh shows the open order covering the gap, inside the
app shell. 'Job' means an open sales order, so the card says open orders.
Start: Planning, Plan by item, 4 items. Walkthrough: Net (TXV-3T -4, SW-CN -3, GV-24 -2, FLT-1625 60), Buy on TXV-3T
(4 x $86.40 = $345.60), Save (PO-5118 Open), Close (the list still shows Open PO 0 and Net -4), Refresh (Open PO 4, Net 0,
TXV-3T moves below SW-CN and GV-24). Net = (on hand + open PO + open MO) - (open SO + materials needed + min stock level).
Sums in numbers_check.py."""
import numbers_check as N  # noqa: F401

SUMMARY = 'Buy what the open orders are short (Planning sorted by Net, Buy on TXV-3T, a purchase order saved, then Refresh shows the gap covered)'
ARIA = 'Interactive product screen: sort Planning by Net, buy the short valve, save the purchase order, close it and refresh the list to see the open order cover the gap'
STEPS = 5
STUDIO = dict(lede='A typical shortage list and purchase order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Shortage list by job', 'Preferred vendor per item', 'PO email to the counter', 'Quantity to buy rule'],
              built_on='Planning, items and purchase orders', change='Adds the list, field or rule you describe')
STORY = [('Planning', 'pln', 'column header', 'top center'), ('Planning', 'pln', 'row button', 'center right'),
         ('New purchase order', 'pln', 'primary button', 'bottom right'), ('Purchase order', 'pln', 'dialog close', 'top right'),
         ('Planning', 'pln', 'toolbar button', 'top right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.tb .row .bt,.ct .bt{padding:3px 9px;font-size:9.6px}.pa .bt{height:28px;padding:0 12px}.tb .row{min-height:32px}.tb .row span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
 '.srt{border:0;background:none;font:inherit;color:inherit;padding:2px 3px;margin:0 -3px;border-radius:4px;cursor:pointer;white-space:nowrap}.srt:hover,.srt.fakehover{background:#F0F0F1;color:#18181B}.srt:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.red{color:#B91C1C}.grn{color:#166534}.shot.ph .act .bt{height:42px}.shot.ph .srt{height:40px;width:100%;border:1px solid #18181B;border-radius:7px;font-size:11px;font-weight:500;color:#18181B}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .fl,.pg .dlg .db>*,.pg .dlg .ft>*,.pg .dlg .ct>*,.pa .bt,.pg .otabs,.pg .srt';
var V='Cobalt Ridge HVAC Supply',COST=8640;
var I=[['FLT-1625','Pleated filter, 16x25x1',140,0,0,20,0,60,12],['TXV-3T','Thermal expansion valve, 3 ton',1,0,0,3,0,2,4],['GV-24','Gas valve, 24 V',2,0,0,1,0,3,2],['SW-CN','Condensate float switch',0,0,0,2,0,1,3],
 ['CON-30A','Contactor, 30 A, 1 pole',90,0,0,12,0,8,6],['CAP-455','Run capacitor, 45/5 MFD',121,0,0,30,0,20,6],['IGN-HS2','Hot surface igniter',96,0,0,15,0,8,4],['TSP-7','Thermostat, 7 day programmable',110,0,0,8,0,12,4],['BV-34','Ball valve, 3/4 in',150,0,0,20,0,30,10],['FC-18','Water heater connector, 18 in',300,0,0,40,0,50,10],['PEX-12','PEX tube, 1/2 in',400,0,0,120,0,100,100],['CU-38','Copper tube, 3/8 in',600,0,0,150,0,200,100],['CR-12','Pipe clamp, 1/2 in, bag',500,0,0,60,0,80,50],['SP-8','Sealant tape, 3/4 in',260,0,0,40,0,20,24],['DS-30','Drain snake bit set',210,0,0,10,0,15,6],['WN-B','Wire connectors, box of 100',350,0,0,60,0,50,20]];
var S,WO={0:[['Tab','Plan by item'],['Items','4'],['Buy items','4'],['Sorted by','Not sorted']],
 1:[['Sorted by','Net, lowest first'],['Short','3 items'],['Items','4'],['Open sales orders','4']],
 2:[['Vendor','Cobalt Ridge HVAC Supply'],['Status','New'],['Min order qty','4'],['Ordered by','D. Reyes']],
 3:[['Vendor','Cobalt Ridge HVAC Supply'],['Status','Open'],['Items','1'],['Ordered by','D. Reyes']],
 4:[['Sorted by','Net, lowest first'],['Open PO on TXV-3T','0 until Refresh'],['Items','4'],['Open sales orders','4']],
 5:[['Sorted by','Net, lowest first'],['Short','2 items'],['Items','4'],['Open PO on TXV-3T','4']]};
function row(x){var p=x[0]==='TXV-3T'&&S.k===5?4:0;return {sku:x[0],nm:x[1],oh:x[2],po:p,inc:x[4]+p,so:x[5],dem:x[5]+x[6],mn:x[7],moq:x[8],net:(x[2]+p+x[4])-(x[5]+x[6]+x[7])};}
function rows(){var r=I.map(row);if(S.k>=1)r.sort(function(a,b){return a.net-b.net;});return r;}
function nt(n){return n<0?'<span class="mono red" >'+n+'</span>':n>0?'<span class="mono grn">'+n+'</span>':mo(n);}
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function refbtn(){return '<button type="button" class="bt" id="b-ref">Refresh</button>';}
function planning(P){var r=rows();
 if(P)return act('','<button type="button" class="bt" id="h-net">'+(S.k>=1?'Net &uarr;':'Sort by Net')+'</button>'+refbtn())+vl(r.slice(0,4).map(function(x){var me=x.sku==='TXV-3T';return [mo(x.sku)+' <span class="mut">open PO <b id="p-po-'+x.sku+'">'+x.po+'</b></span>','Net <b id="p-net-'+x.sku+'" class="'+(x.net<0?'red':'')+'">'+x.net+'</b>'+(S.k>=1&&me&&S.k<2?'<button type="button" class="bt" id="b-buy">Buy</button>':''),x.net<0?'hot':'ok'];}))+xw([]);
 return '<div class="cd tb" style="--g:1fr 40px 44px 74px 40px 68px 76px 38px 40px"><div class="otabs"><span class="on">Plan by item</span></div><div class="row h"><span>Item</span><span>On hand</span><span>Open PO</span><span>Total incoming</span><span>Open SO</span><span>Total demand</span><span>Min stock level</span>'+
  '<span><button type="button" class="srt" id="h-net">Net'+(S.k>=1?' &uarr;':'')+'</button></span><span>Action</span></div>'+
  r.map(function(x){var me=x.sku==='TXV-3T';return '<div class="row'+(me&&S.k===5?' new':'')+'"><span>'+mo(x.sku)+' <span class="mut">'+x.nm+'</span></span><span>'+mo(x.oh)+'</span><span id="p-po-'+x.sku+'" class="mono">'+x.po+'</span><span class="mono" id="p-in-'+x.sku+'">'+x.inc+'</span><span>'+mo(x.so)+'</span><span id="p-dm-'+x.sku+'" class="mono">'+x.dem+'</span><span>'+mo(x.mn)+'</span><span id="p-net-'+x.sku+'">'+nt(x.net)+'</span><span>'+(me?'<button type="button" class="bt" id="b-buy">Buy</button>':'<button type="button" class="bt">Buy</button>')+'</span></div>';}).join('')+'</div>';}
function line(){return {q:4,c:COST,t:4*COST};}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===1||k===4||k===5){setNav({m:'pln',bc:['Planning','Plan by item'],t:'Planning',chip:null,scr:'Planning',pa:P?'':refbtn()});h=planning(P);}
 else{var l=line(),sv=k===2;
  setNav({m:'pln',bc:['Planning','Plan by item',sv?'New purchase order':'Purchase order PO-5118'],t:sv?'New purchase order':'PO-5118',chip:sv?null:['c-info','Open'],scr:sv?'New purchase order':'Purchase order',back:1});
  var ms=sv?'':'<div class="act ok cd"><span class="tx" id="ok-m">Purchase order created successfully.</span></div>';
  var tt=sv?'New purchase order':'Purchase order PO-5118';
  var body=ms+(P?'':'<div class="fg c2">'+fl('Vendor',V,'dis')+fl('Status',sv?'New':'Open','dis')+'</div>');
  if(P)body+=vl([['Vendor','<span style="font-size:9.6px">'+V+'</span>'],[mo('TXV-3T'),'<span id="d-q">'+l.q+'</span> at <span id="d-c">'+cc(l.c)+'</span>'],['Subtotal','<b id="d-s">'+cc(l.t)+'</b>'],['Total','<b id="d-t">'+cc(l.t)+'</b>','tot']]);
  else body+=tbl({t:'Items',g:'1fr 60px 70px 80px',head:['Item','Quantity','Unit cost','Total'],rows:[[mo('TXV-3T')+' Thermal expansion valve, 3 ton','<span class="mono" id="d-q">'+l.q+'</span>','<span class="mono" id="d-c">'+cc(l.c)+'</span>',mo(cc(l.t))],['Subtotal','','','<span class="mono" id="d-s">'+cc(l.t)+'</span>',{c:'tot'}],['Total','','','<span class="mono" id="d-t">'+cc(l.t)+'</span>',{c:'tot'}]]});
  h=dlg(tt,body,sv?'<button type="button" class="bt pri" id="b-save">Save</button>':'',sv?'b-x0':'b-x');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'net',target:function(){return $('h-net');},prompt:'Sort by Net',where:'below',run:function(){S.k=1;render();},
 after:['The gap, item by item','TXV-3T is 4 short, SW-CN 3, GV-24 2. FLT-1625 is covered.'],pc:'Net, lowest first'},
{id:'buy',target:function(){return $('b-buy');},prompt:'Buy the short valve',where:function(){return ph()?'above':'left';},run:function(){S.k=2;render();},
 after:['A purchase order with the vendor filled in','TXV-3T, 4 at $86.40 = $345.60 from Cobalt Ridge HVAC Supply.'],pc:'4 x $86.40 = $345.60'},
{id:'save',target:function(){return $('b-save');},prompt:'Save the purchase order',where:'above',run:function(){S.k=3;render();},
 after:['Saved and open','PO-5118 is Open: Purchase order created successfully.'],pc:'PO-5118 is Open'},
{id:'close',target:function(){return $('b-x');},prompt:'Close the order',where:function(){return ph()?'below':'left';},run:function(){S.k=4;render();},
 after:['Back to the list','The list is the one loaded before the order: TXV-3T still shows Open PO 0.'],pc:'List not refreshed yet'},
{id:'ref',target:function(){return $('b-ref');},prompt:'Refresh the list',where:function(){return ph()?'below':'end';},run:function(){S.k=5;render();},
 after:['The open PO covers the gap','TXV-3T: Open PO 4, Net 0. SW-CN and GV-24 are the shortages now.'],pc:'Open PO 4, Net 0'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
