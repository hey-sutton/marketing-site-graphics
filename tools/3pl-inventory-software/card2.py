"""3PL card 2: Receive a client's delivery into the client's bin and see what is still short. An inbound order for one
client's delivery (the client is the vendor on the order): a receiving ticket is created from the PO list with +, Bulk
receive puts the counted quantities into one default bin, the ticket shows the line that is still short, and Finish this
ticket completes the ticket and leaves the purchase order open, inside the app shell.
Start: Receiving, Purchase orders tab, Awaiting shipment, three inbound orders. Walkthrough: + on PO-4471 (RT-0238,
480 + 240 + 120 = 840 ea expected), Bulk receive (counted 456, 240, 120 ea), Default destination bin TDW-B01, Save
(456 + 240 + 120 = 816 ea in, 840 - 816 = 24 ea still due on the mug 12 oz line), Finish receiving (Finish this ticket,
Close the purchase order), Finish this ticket (RT-0238 Completed, PO-4471 stays open). Labels follow the product: the
Receiving tabs and preset tabs, the ticket page Receive RT-N, Bulk receive, Default destination bin, the snackbars
Standard items received and Receiving finished. Sums in numbers_check.py."""
SUMMARY = 'Receive a client\'s delivery into the client\'s bin (a receiving ticket made from the inbound order, Bulk receive into one default bin, the short line still due, then Finish this ticket with the order left open)'
ARIA = 'Interactive product screen: create a receiving ticket for PO-4471, bulk receive the counted quantities into bin TDW-B01, see 24 mugs still due, then finish the ticket and leave the purchase order open'
STEPS = 6
STUDIO = dict(lede='A typical client receiving flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Short delivery alert', 'Default bin by client', 'Dock schedule by day', 'Receiving photo log'],
              built_on='Purchase orders, receiving tickets and bins', change='Adds the alert, rule or log you describe')
STORY = [('Receiving ticket', 'rcv', 'inline button', 'center left'), ('Bulk receive', 'rcv', 'action button', 'top right'),
         ('Bulk receive', 'rcv', 'field', 'top'), ('Receiving ticket', 'rcv', 'dialog button', 'bottom right'),
         ('Finish receiving', 'rcv', 'primary button', 'top right'), ('Receiving ticket', 'rcv', 'dialog button', 'bottom right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.lt .row>span:nth-child(-n+5){text-align:left}.tb .row{min-height:32px}.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}'
 '.pl{width:20px;height:20px;border:1px solid #D4D4D8;border-radius:5px;background:#fff;font-size:12px;line-height:1;cursor:pointer;margin-left:4px;padding:0}.pl:hover,.pl.fakehover{background:#F4F4F5;border-color:#18181B}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.ih{display:flex;align-items:center;justify-content:space-between;gap:8px}.ih b{font-size:11px}.ih .bt{height:26px;font-size:10px}'
 '.pb{display:block;height:6px;border-radius:3px;background:#E4E4E7;overflow:hidden;width:100%}.pb i{display:block;height:100%;background:#16A34A;border-radius:3px}.pb i.w{background:#F59E0B}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.12);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}.dlg .ft .bt[disabled]{opacity:.45;cursor:default}'
 '.dlg .nv{display:flex;align-items:center;gap:10px;padding:6px 12px}.dlg .nv small{font-size:9px;color:#71717A;width:104px}.dlg .nv span{font-family:var(--mn);font-size:10.6px;height:28px;line-height:26px;padding:0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;width:150px;white-space:nowrap}'
 '.dlg .nv span.ph{color:#A1A1AA;background:#fff;border-color:#18181B}.dlg .hp{font-size:9.4px;color:#52525B;padding:0 12px 6px 126px}'
 '.opt{display:flex;gap:9px;padding:9px 12px;border-top:1px solid #F0F0F1;font-size:10px}.opt i{flex:none;width:12px;height:12px;margin-top:1px;border:1.5px solid #A1A1AA;border-radius:50%}.opt.on i{border-color:#18181B;box-shadow:inset 0 0 0 2.5px #fff,inset 0 0 0 7px #18181B}.opt b{display:block;font-size:10.6px}.opt span{color:#52525B;font-size:9.6px;line-height:1.4}'
 '.dim{opacity:.4}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act{flex-wrap:wrap}.shot.ph .act .tx{flex:1 1 100%}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .pl{width:36px;height:30px}.shot.ph .dlg .ft .bt{height:40px;flex:1}.shot.ph .dlg .nv span{width:100%}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .otabs,.pg .ih,.pg .dlg,.pg .nv,.pg .hp,.pg .opt';
var RT='RT-0238',PN='PO-4471',BIN='TDW-B01';
var IT=[['Ceramic mug 12 oz','TDW-MG-12',480,456],['Ceramic mug 16 oz','TDW-MG-16',240,240],['Gift box','TDW-GB-02',120,120]];
var LST=[['PO-4471','Tidewell Goods',3],['PO-4468','Alder Finch Tea',2],['PO-4466','Bramblewick Pet Supply',4],['PO-4463','Alder Finch Tea',1],['PO-4461','Tidewell Goods',2],['PO-4459','Bramblewick Pet Supply',3],['PO-4457','Alder Finch Tea',2],['PO-4455','Tidewell Goods',4],['PO-4452','Bramblewick Pet Supply',1],['PO-4450','Alder Finch Tea',3],['PO-4448','Tidewell Goods',2],['PO-4446','Bramblewick Pet Supply',2]];
var S,WO={0:[['Awaiting shipment','12']],1:[['Vendor','Tidewell Goods'],['PO',PN]],2:[['Items','3 standard items']],3:[['Items','3 standard items']],4:[['PO status','Open']],5:[['PO status','Open']],6:[['PO status','Open']]};
(function(){var x=[['Site','Kestrel Point DC'],['Dock','Dock 1'],['Receiver','M. Okafor'],['Scanner','Handheld 03'],['Shift','Day'],['Vendor','Tidewell Goods'],['Purchase order',PN],['Default bin',BIN],['Updated','Dec 9, 09:20'],['Dock doors','4']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function tabs(){return '<div class="otabs">'+['All','Awaiting shipment','Receiving in progress','Received'].map(function(t){return '<span'+(t==='Awaiting shipment'?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function recd(){return S.k>=4;}
function got(x){return recd()?x[3]:0;}
function pct(x){return Math.round(100*got(x)/x[2]);}
function listTbl(){return '<div class="cd tb lt" style="--g:86px 66px 62px 118px 1fr 44px">'+tabs()+'<div class="row h"><span>Receiving #</span><span>PO #</span><span>PO status</span><span>Fulfillment status</span><span>Vendor</span><span>Items</span></div>'+
 LST.map(function(o,i){return '<div class="row"><span><button type="button" class="pl" aria-label="Create new receiving ticket"'+(i?'':' id="b-plus"')+'>+</button></span><span>'+mo(o[0])+'</span><span>'+cs('c-info','Open')+'</span><span>'+cs('c-warn','Awaiting Shipment')+'</span><span>'+o[1]+'</span><span class="mono">'+o[2]+'</span></div>';}).join('')+
 '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 12 of 12</span></div></div>';}
function itemTbl(){return '<div class="cd tb" style="--g:1fr 84px 62px 88px 84px'+(S.k===1?' 112px':'')+'"><div class="row h"><span>Item</span><span>Vendor SKU</span><span>Expected</span><span>Progress on PO</span><span>Progress</span>'+(S.k===1?'<span></span>':'')+'</div>'+
 IT.map(function(x,i){var p=pct(x);return '<div class="row'+(recd()&&i===0?' new':'')+'"><span>'+x[0]+'</span><span>'+mo(x[1])+'</span><span class="mono" id="e-'+i+'">'+x[2]+' ea</span><span class="mono" id="g-'+i+'">'+got(x)+' of '+x[2]+'</span><span><span class="pb"><i class="'+(p<100?'w':'')+'" style="width:'+p+'%"></i></span></span>'+(S.k===1?'<span><button type="button" class="bt">Accept</button> <button type="button" class="bt">Reject</button></span>':'')+'</div>';}).join('')+'</div>';}
function strip(){return '<div class="fs">'+[['Vendor','Tidewell Goods'],['Purchase order',PN],['Ship to','Kestrel Point DC']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function ticket(){var k=S.k;return strip()+'<div class="ih"><b>Items</b>'+(k===1?'<button type="button" class="bt" id="b-bulk">Bulk receive</button>':'')+'</div>'+itemTbl();}
function bulk(){var k=S.k,b=k>=3;
 return '<div class="cd dlg tb" style="--g:1fr 72px 1fr"><div class="ct">Bulk receive<span class="mut">'+RT+'</span></div>'+
  '<div class="nv"><small>Default destination bin</small><span'+(b?' id="f-bin">'+BIN:' class="ph" id="f-bin">Choose a bin')+'</span></div><div class="hp">Fills lines without an item default or a manually selected bin.</div>'+
  '<div class="row h"><span>Item</span><span>Vendor qty</span><span>Bin</span></div>'+
  IT.map(function(x,i){return '<div class="row"><span>'+x[0]+'</span><span class="mono" id="q-'+i+'">'+x[3]+' ea</span><span>'+(b?'<span class="mono">'+BIN+'</span> <span class="mut">Filled from the bin selected above</span>':'<span class="red">Choose a bin for each quantity you are receiving</span>')+'</span></div>';}).join('')+
  '<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-save"'+(b?'':' disabled')+'>Save</button></div></div>';}
function fin(){return '<div class="cd dlg"><div class="ct">Finish receiving<span class="mut">'+RT+'</span></div><div class="opt on"><i></i><span><b>Finish this ticket</b>Marks '+RT+' as completed. The purchase order stays open.</span></div>'+
 '<div class="opt"><i></i><span><b>Close the purchase order</b>Marks '+PN+' as received and closed, and completes every open receiving ticket on it.</span></div>'+
 '<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-conf">Finish this ticket</button></div></div>';}
function snack(t){return act(t,'','ok');}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'rcv',bc:['Receiving','Purchase orders'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=vl(LST.slice(0,4).map(function(o,i){return [o[0]+' <span class="mut">'+o[1]+'</span>','<button type="button" class="pl" aria-label="Create new receiving ticket"'+(i?'':' id="b-plus"')+'>+</button>'];}))+xw([]);
  else h=seg([['Purchase orders'],['Transfer orders'],['Receiving tickets']],0)+listTbl();}
 else if(k===1||k===4||k===6){var d=k===6;
  setNav({m:'rcv',bc:['Receiving',['Purchase orders','cb-po'],'Receive '+RT],t:'Receive '+RT,chip:d?['c-ok','Completed']:['c-warn','In progress'],scr:'Receiving ticket',back:1,pa:(!P&&k!==6)?'<button type="button" class="bt pri" id="b-fin">Finish receiving</button>':''});
  var due='<b id="due">'+(IT[0][2]-IT[0][3])+'</b>';
  if(P)h=(k===4?snack('Standard items received'):(d?snack('Receiving finished'):''))+vl(IT.map(function(x,i){return [x[0],'<span id="g-'+i+'">'+got(x)+' of '+x[2]+'</span>'];}))+
   (k===1?act('','<button type="button" class="bt" id="b-bulk">Bulk receive</button>'):(k===4?act('','<button type="button" class="bt pri" id="b-fin">Finish receiving</button>'):act('The mug 12 oz line is '+due+' ea short.','','ok')))+xw([]);
  else h=(k===4?snack('Standard items received'):(d?snack('Receiving finished'):''))+ticket()+(k===1?'':act(d?(PN+' stays open: '+due+' ea of Ceramic mug 12 oz are still due.'):('Ceramic mug 12 oz: '+due+' ea still due on '+PN+'.'),''));}
 else if(k===2||k===3){setNav({m:'rcv',bc:['Receiving',['Purchase orders','cb-po'],'Receive '+RT,'Bulk receive'],t:'Receive '+RT,chip:['c-warn','In progress'],scr:'Bulk receive',back:1});
  if(P)h=vl([['Default destination bin',k===3?'<span id="f-bin">'+BIN+'</span>':'Choose a bin','',  '',k===3?'':'f-bin']].concat(IT.map(function(x,i){return [x[0],'<span id="q-'+i+'">'+x[3]+' ea</span>'+(k===3?' <small>'+BIN+'</small>':'')];})))+
   (k===3?act('','<button type="button" class="bt pri" id="b-save">Save</button>'):act('Choose a bin for each quantity you are receiving.','','bad'))+xw([]);
  else h=bulk()+'<div class="dim">'+ticket()+'</div>';}
 else{setNav({m:'rcv',bc:['Receiving',['Purchase orders','cb-po'],'Receive '+RT,'Finish receiving'],t:'Receive '+RT,chip:['c-warn','In progress'],scr:'Finish receiving',back:1});
  if(P)h=vl([['Finish this ticket <span class="mut">'+RT+' completed, PO open</span>','','ok'],['Close the purchase order <span class="mut">'+PN+' closed</span>','']])+act('','<button type="button" class="bt pri" id="b-conf">Finish this ticket</button>')+xw([]);
  else h=fin()+'<div class="dim">'+ticket()+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'plus',target:function(){return $('b-plus');},prompt:'Create the receiving ticket',where:function(){return ph()?'above':'right';},run:function(){S.k=1;render();},
 after:['A ticket for this truck','RT-0238 for PO-4471 from Tidewell Goods: 480 + 240 + 120 = 840 ea expected.'],pc:'RT-0238, 840 ea expected'},
{id:'bulk',target:function(){return $('b-bulk');},prompt:'Open Bulk receive',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Count the pallet, then pick the bin','Counted at the dock: 456 mugs 12 oz, 240 mugs 16 oz, 120 gift boxes.'],pc:'456, 240 and 120 counted'},
{id:'bin',target:function(){return $('f-bin');},prompt:'Choose the default bin',where:function(){return ph()?'above':'right';},run:function(){S.k=3;render();},
 after:['Everything goes to the client\'s bin','One default bin, TDW-B01, fills all three lines.'],pc:'All three lines to TDW-B01'},
{id:'save',target:function(){return $('b-save');},prompt:'Save the receipt',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['Stock is on hand, 24 mugs still due','Received 456 + 240 + 120 = 816 ea. The mug 12 oz line is 456 of 480.'],pc:'816 ea in, 24 still due'},
{id:'fin',target:function(){return $('b-fin');},prompt:'Finish receiving',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Close the ticket, keep the order open','Finish this ticket completes RT-0238. PO-4471 stays open.'],pc:'Finish this ticket'},
{id:'conf',target:function(){return $('b-conf');},prompt:'Finish this ticket',where:function(){return ph()?'above':'left';},run:function(){S.k=6;render();},
 after:['The missing 24 stay on the order','RT-0238 is Completed. PO-4471 is still open for 24 ea of mug 12 oz.'],pc:'Completed, 24 ea still due'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
