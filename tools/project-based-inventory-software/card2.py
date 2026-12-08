"""Field service card 2: Buy what the job is short. The reorder screen filtered to critical items shows what open orders
(among them the rooftop unit swap, SO-20417) are short; the three lines become one draft PO for the vendor, the PO is
sent, then received into the staging bin STG-1, inside the app shell. The PO carries no job or sales order.
Start: Purchasing, Reorder, the Show field prefilled with Critical Items (read only). Walkthrough: Filter (TXV-3T short 2,
DSC-60 short 2, CP-115 short 1), select all (2 + 2 + 1 = 5 units, $281.20), Create Draft PO (3) (PO-3071 Draft, 172.80 +
49.50 + 58.90 = $281.20), Send PO (Open, expected Dec 10), Receive (into STG-1), Receive Units (5) (Received; on hand 3,
2 and 2 now cover what is committed). Sums in numbers_check.py."""
SUMMARY = 'Buy what the job is short (critical items for open work, a draft PO for the three short lines, sent to the vendor, then received into the staging bin)'
ARIA = 'Interactive product screen: filter the reorder list to critical items, select the three short lines, create a draft purchase order, send it, then receive the five units into the staging bin STG-1'
STEPS = 6
STUDIO = dict(lede='A typical reorder and receipt, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Short items for one order', 'Preferred vendor by item', 'Staging bin per job', 'PO email to the counter'],
              built_on='Items, purchase orders and bins', change='Adds the view, rule or field you describe')
STORY = [('Reorder', 'pur', 'field button', 'top left'), ('Reorder', 'pur', 'checkbox', 'center left'),
         ('Reorder', 'pur', 'toolbar button', 'top right'), ('Purchase order', 'pur', 'primary button', 'bottom right'),
         ('Purchase orders', 'pur', 'row button', 'center right'), ('Receiving', 'rcv', 'primary button', 'bottom')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt,.ct .bt{padding:3px 9px;font-size:9.6px}.ct .bt[disabled]{opacity:.45;cursor:default}.red{color:#B91C1C}'
 '.cb2{width:13px;height:13px;border:1px solid #A1A1AA;border-radius:3px;background:#fff;display:inline-grid;place-items:center;padding:0;cursor:pointer;font-size:9px;line-height:1;color:#fff}.cb2.on{background:#18181B;border-color:#18181B}'
 '.cb2:hover,.cb2.fakehover{border-color:#18181B;box-shadow:0 0 0 2px #E4E4E7}.cb2:focus-visible{outline:2px solid #18181B;outline-offset:1px}.shot.ph .cb2{width:22px;height:22px;font-size:12px}'
 '.vl .vr small{display:inline-flex;align-items:center;gap:6px}.ck .row>span:nth-child(3){text-align:left}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .fb .fbl{flex:1 1 auto}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw';
var C=[['TXV-3T','Expansion valve, 3 ton',1,3,0,8640],['DSC-60','Disconnect, 60 A, non fused',0,2,0,2475],['CP-115','Condensate pump, 115 V',1,2,0,5890]];
var VEN='Northgate Mechanical Supply';
var S,WO={0:[['Vendor','Northgate Mechanical'],['Staging bin','STG-1'],['Open orders','14'],['Warehouse','Main shop'],['Buyer','P. Lindqvist'],['Last PO','PO-3068, Dec 5'],['Lead time','1 to 2 days'],['Trucks','4']],1:[['Short items','3'],['Biggest','SO-20417'],['Vendor','Northgate Mechanical'],['Incoming','None'],['Buyer','P. Lindqvist'],['Lead time','1 to 2 days'],['Warehouse','Main shop'],['Last PO','PO-3068']],2:[['Selected','3 lines'],['Units','5'],['Vendor','Northgate Mechanical'],['Ship to','Main shop'],['Buyer','P. Lindqvist'],['Lead time','1 to 2 days'],['Terms','Net 30'],['Last PO','PO-3068']],3:[['Ship to','Main shop'],['Expected','Dec 10'],['Terms','Net 30'],['Lines','3'],['Units','5'],['Buyer','P. Lindqvist'],['Created','Dec 8, 10:05'],['Vendor ref','None yet']],4:[['Open POs','4'],['PO-3071','Expected Dec 10'],['Vendor','Northgate Mechanical'],['Lines','3'],['Units','5'],['Buyer','P. Lindqvist'],['Sent','Dec 8, 10:07'],['Terms','Net 30']],5:[['Bin','STG-1, Staging'],['Received by','R. Osei'],['Date','Dec 10, 08:15'],['Lines','3'],['Units','5'],['Vendor','Northgate Mechanical'],['Packing slip','NM-44120'],['Terms','Net 30']],6:[['Bin','STG-1, Staging'],['Received','Dec 10, 08:15'],['Received by','R. Osei'],['PO-3071','Received'],['Packing slip','NM-44120'],['Units','5'],['Short items','0'],['Buyer','P. Lindqvist']]};
(function(){var x=[['Company','Halden Creek Mechanical'],['Site','Main shop'],['Units','ea'],['Updated','Dec 10, 08:15']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function sh(x){return x[3]-x[2]-x[4];}
function units(){return C.reduce(function(a,x){return a+sh(x);},0);}
function tot(){return C.reduce(function(a,x){return a+sh(x)*x[5];},0);}
function f1(){return fb({lab:'Show',id:'iq',v:'Critical Items',b:'b-fl',bt:'Filter',done:S.k>0?'Filtered':''});}
function chk(on,id){return '<button type="button" class="cb2'+(on?' on':'')+'"'+(id?' id="'+id+'"':'')+' aria-label="Select">'+(on?'✓':'')+'</button>';}
function crit(){var sel=S.k>1;return tbl({t:'Critical Items',sub:sel?'<button type="button" class="bt pri" id="b-cpo">Create Draft PO (3)</button>':'<button type="button" class="bt" disabled>Create Draft PO</button>',g:'22px 64px 1fr 50px 64px 54px 48px 62px',head:[chk(sel,sel?'':'b-all'),'SKU','Item','On Hand','Committed','Incoming','Short','Suggested'],
 rows:C.map(function(x,i){return [chk(sel),mo(x[0]),x[1],mo(x[2]),mo(x[3]),mo(x[4]),'<span class="mono red">'+sh(x)+'</span>','<span class="mono" id="sg-'+i+'">'+sh(x)+'</span>',{c:sel?'new':''}];})}).replace('class="cd tb"','class="cd tb ck"');}
function render(){var P=ph(),h='',k=S.k;
 if(k<3){setNav({m:'pur',bc:['Purchasing','Reorder'],t:'Reorder',chip:null,scr:'Reorder'});
  var tt=k===0?[['Items tracked','412'],['Open orders','14'],['Incoming POs','3'],['Staging bin','STG-1']]:[['Short items','<span id="t-sh">3</span>','bad'],['Selected','<span id="t-sel">'+(k>1?3:0)+'</span>'],['Units','<span id="t-u">'+(k>1?units():0)+'</span>'],['Value','<span id="t-v">'+(k>1?cc(tot()):'$0.00')+'</span>']];
  if(P){if(k===0)h=f1()+'<div class="empt"><b>Filter to see what to buy</b><span>Items where open orders need more than you have.</span></div>'+xw([]);
   else h=vl(C.map(function(x,i){return [x[0]+' <span class="mut">'+x[2]+' on hand</span>','<span class="red">'+sh(x)+' short</span> '+chk(k>1,i===0&&k===1?'b-all':''),k>1?'ok':''];}).concat(k>1?[['Selected','<b id="t-u">'+units()+' units, '+cc(tot())+'</b>','tot']]:[]))+(k>1?act('','<button type="button" class="bt pri" id="b-cpo">Create Draft PO (3)</button>'):'')+xw([]);}
  else{h=f1()+tl(tt);
   if(k===0)h+='<div class="empt"><b>No filter applied</b><span>Critical Items lists items where open orders and jobs need more than you have on hand and incoming.</span></div>'+
    tbl({t:'Recent purchase orders',g:'70px 1fr 70px 70px',head:['PO','Vendor','Expected','Status'],rows:[[mo('PO-3068'),VEN,mo('Dec 6'),cs('c-ok','Received')],[mo('PO-3069'),'Ridgeway Electric Supply',mo('Dec 9'),cs('c-info','Open')]]})+
    tbl({t:'Bins',sub:'Main shop',g:'1fr 1fr 60px',head:['Bin','Use','Items'],rows:[['STG-1','Staging for jobs',mo('6')],['A-07','Capacitors and contactors',mo('9')]]})+
    tbl({t:'Vendors',g:'1fr 90px 90px',head:['Vendor','Lead time','Terms'],rows:[[VEN,mo('1 to 2 days'),mo('Net 30')],['Ridgeway Electric Supply',mo('2 days'),mo('Net 30')]]});
   else h+=crit()+act('Committed counts open sales orders. SO-20417, the rooftop unit swap at Larkin Row Apartments, needs TXV-3T 2, DSC-60 1 and CP-115 1.','',k>1?'ok':'')+
    tbl({t:'Vendor',g:'1fr 90px 90px',head:['Vendor','Lead time','Terms'],rows:[[VEN,mo('1 to 2 days'),mo('Net 30')]]});}}
 else if(k===3){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-3071'],t:'PO-3071',chip:['c-idle','Draft'],scr:'Purchase order',back:1});
  if(P)h=vl(C.map(function(x){return [x[0],sh(x)+' at '+cc(x[5])];}).concat([['Total','<b id="po-t">'+cc(tot())+'</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-send">Send PO</button>')+xw([]);
  else h='<div class="two">'+kvc('Vendor',[['Vendor',VEN],['Lead time','1 to 2 days'],['Terms','Net 30']])+kvc('Ship to',[['Site','Main shop'],['Receive to','STG-1, Staging'],['Expected','Dec 10']])+'</div>'+
   tbl({t:'Lines',sub:'From Critical Items',g:'64px 1fr 44px 70px 78px',head:['SKU','Item','Qty','Cost','Amount'],rows:C.map(function(x,i){return [mo(x[0]),x[1],'<span class="mono" id="po-q'+i+'">'+sh(x)+'</span>',mo(cc(x[5])),mo(cc(sh(x)*x[5])),{c:'new'}];}).concat([['Total','','<span class="mono">'+units()+'</span>','','<span class="mono" id="po-t">'+cc(tot())+'</span>',{c:'tot'}]])})+
   act('Review the draft. Sending it opens the PO with the vendor.','<button type="button" class="bt pri" id="b-send">Send PO</button>')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Draft created from Critical Items, 3 lines',mo('P. Lindqvist','mut'),{c:'new'}]]});}
 else if(k===4){setNav({m:'pur',bc:['Purchasing','Purchase orders'],t:'Purchase orders',chip:null,scr:'Purchase orders',back:P?1:0});
  var POS=[['PO-3069','Ridgeway Electric Supply','Dec 9',2,'$146.30'],['PO-3071',VEN,'Dec 10',3,cc(tot())],['PO-3072','Cobalt Fastener Co.','Dec 12',5,'$92.15']];
  if(P)h=vl(POS.map(function(o){return [o[0]+' <span class="mut">'+o[2]+'</span>',o[4]+(o[0]==='PO-3071'?'<button type="button" class="bt" id="b-rcv">Receive</button>':''),o[0]==='PO-3071'?'ok':''];}))+xw([]);
  else h=tl([['Open','4'],['Expected today','1'],['Partially Received','1'],['Draft','0']])+
   '<div class="cd tb" style="--g:70px 1fr 56px 40px 74px 70px 64px"><div class="otabs"><span class="on">Open<i>4</i></span><span>Partially Received<i>1</i></span><span>Received</span><span>Draft</span></div>'+
   '<div class="row h"><span>PO</span><span>Vendor</span><span>Expected</span><span>Lines</span><span>Total</span><span>Status</span><span></span></div>'+
   POS.concat([['PO-3066','Ridgeway Electric Supply','Dec 5',4,'$318.40']]).map(function(o){var me=o[0]==='PO-3071';return '<div class="row'+(me?' new':'')+'"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2],o[2]==='Dec 5'?'red':'')+'</span><span>'+mo(o[3])+'</span><span>'+(me?'<span class="mono" id="pl-t">'+o[4]+'</span>':mo(o[4]))+'</span><span>'+cs('c-info','Open')+'</span><span><button type="button" class="bt"'+(me?' id="b-rcv"':'')+'>Receive</button></span></div>';}).join('')+
   '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 4 of 4</span></div></div>'+
   act('PO-3071 is Open with '+VEN+', expected Dec 10.','','ok')+
   tbl({t:'Received this week',g:'70px 1fr 70px 70px',head:['PO','Vendor','Received','Status'],rows:[[mo('PO-3068'),VEN,mo('Dec 6'),cs('c-ok','Received')],[mo('PO-3064'),'Cobalt Fastener Co.',mo('Dec 4'),cs('c-ok','Received')]]});}
 else{var dn=k===6;setNav({m:'rcv',bc:['Receiving',['PO-3071','cb-rc'],dn?'Received':'Receive'],t:dn?'PO-3071 received':'Receive PO-3071',chip:dn?['c-ok','Received']:['c-info','Open'],scr:dn?'Received':'Receiving',back:1});
  if(P){if(!dn)h=vl(C.map(function(x){return [x[0],sh(x)+' to STG-1'];}).concat([['Units','<b id="rc-u">'+units()+'</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-ru">Receive Units ('+units()+')</button>')+xw([]);
   else h=vl(C.map(function(x,i){return [x[0],'<b id="oh-'+i+'">'+(x[2]+sh(x))+' of '+x[3]+'</b> '+cs('c-ok','In Stock'),'ok'];}).concat([['STG-1','<b id="st-u">'+units()+' units</b>','tot']]))+xw([]);}
  else if(!dn)h='<div class="two">'+kvc('Receipt',[['PO','PO-3071'],['Vendor',VEN],['Packing slip','NM-44120']])+kvc('Put away',[['Site','Main shop'],['Bin','STG-1, Staging'],['Received by','R. Osei']])+'</div>'+
   tbl({t:'Lines to receive',sub:'Into bin STG-1',g:'64px 1fr 56px 64px 60px',head:['SKU','Item','Ordered','Received','Bin'],rows:C.map(function(x){return [mo(x[0]),x[1],mo(sh(x)),'<span class="mono up">'+sh(x)+'</span>',mo('STG-1')];}).concat([['Total','',mo(units()),'<span class="mono" id="rc-u">'+units()+'</span>','',{c:'tot'}]])})+
   act('Received quantities match the PO. Stock lands in the staging bin, ready for the job.','<button type="button" class="bt pri" id="b-ru">Receive Units ('+units()+')</button>')+
   kvc('After receipt',[['STG-1','+'+units()+' units'],['PO status','Received']]);
  else h=tl([['Received','<span id="st-u">'+units()+' units</span>','ok'],['Bin','STG-1'],['Short items','<span id="t-sh">0</span>','ok'],['Total','<span id="rd-t">'+cc(tot())+'</span>']])+
   tbl({t:'Stock after receipt',sub:'Main shop',g:'64px 1fr 56px 64px 70px 70px',head:['SKU','Item','In STG-1','On Hand','Committed','Stock'],rows:C.map(function(x,i){return [mo(x[0]),x[1],mo(sh(x)),'<span class="mono" id="oh-'+i+'">'+(x[2]+sh(x))+'</span>',mo(x[3]),cs('c-ok','In Stock'),{c:'new ok'}];})})+
   act('Each item now covers what open orders need. The rooftop unit swap can be picked from STG-1.','','ok')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'PO-3071 sent to '+VEN,mo('P. Lindqvist','mut')],[mo('Dec 10'),'5 units received into STG-1',mo('R. Osei','mut'),{c:'new'}]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'fl',target:function(){return $('b-fl');},prompt:'Filter to critical items',where:'below',run:function(){S.k=1;render();},
 after:['What the open work is short','3 items are short: TXV-3T by 2, DSC-60 by 2, CP-115 by 1.'],pc:'3 items short'},
{id:'all',target:function(){return $('b-all');},prompt:'Select the short lines',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Pick the lines to buy','3 lines selected: 2 + 2 + 1 = 5 units, $281.20.'],pc:'5 units, $281.20'},
{id:'cpo',target:function(){return $('b-cpo');},prompt:'Create the draft PO',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['A draft PO for review','PO-3071 to '+VEN+': $172.80 + $49.50 + $58.90 = $281.20.'],pc:'PO-3071 Draft, $281.20'},
{id:'send',target:function(){return $('b-send');},prompt:'Send the PO',where:'above',run:function(){S.k=4;render();},
 after:['Sent to the vendor','PO-3071 is Open, expected Dec 10.'],pc:'PO-3071 Open, Dec 10'},
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive the delivery',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Receive into the staging bin','3 lines, 5 units, all into bin STG-1.'],pc:'5 units to STG-1'},
{id:'ru',target:function(){return $('b-ru');},prompt:'Receive the five units',where:'above',run:function(){S.k=6;render();},
 after:['Staged and ready for the job','On hand is now 3, 2 and 2: what open orders need. Short items: 0.'],pc:'In Stock, 0 short'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
