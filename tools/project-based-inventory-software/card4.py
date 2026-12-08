"""Field service card 4: Receive at the vendor counter without a PO, straight onto a truck. A tech buys parts at a supply
counter; the receipt is entered without a purchase order, the bin is switched from the warehouse receiving bin to the
bin Truck 2, the change is reviewed, received, then the truck's stock list shows the new counts, inside
the app shell. Nothing in the warehouse bins changes.
Start: Receiving, Without PO tab, the Vendor field prefilled with Eastline Plumbing Supply (read only). Walkthrough:
Start Receipt (counter ticket CT-58114, 4 lines), Truck 2 (all lines to the truck), Review (Truck 2 on hand 1 to 5, 0 to 3,
40 to 140 ft, 1 to 3 bag; warehouse bins unchanged), Receive Lines (4) (Recorded), Truck 2 (11 items, the
4 received rows at 5, 3, 140 ft and 3 bag). Sums in numbers_check.py."""
SUMMARY = 'Receive at the vendor counter without a PO, straight onto a truck (a counter ticket entered without a purchase order, received into the bin Truck 2, reviewed, then the truck stock list)'
ARIA = 'Interactive product screen: start a receipt without a purchase order for a counter purchase, send all four lines to the bin Truck 2, review what lands on the truck, receive it, then open the Truck 2 stock list'
STEPS = 5
STUDIO = dict(lede='A typical counter purchase, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Counter ticket photo', 'Vendor list for counters', 'Default truck per tech', 'Weekly counter buys report'],
              built_on='Receipts, bins and items', change='Adds the field, default or report you describe')
STORY = [('Receiving', 'rcv', 'field button', 'top'), ('Receipt', 'rcv', 'segmented control', 'center right'),
         ('Receipt', 'rcv', 'tab', 'top left'), ('Review', 'rcv', 'primary button', 'bottom right'),
         ('Received', 'rcv', 'link', 'top right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}.shot.ph .lk{font-size:10.6px;height:36px}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}.arw{color:#A1A1AA;margin:0 3px}.upn{color:#166534}'
 '.fb input.w{width:180px}.shot.ph .fb .fbl{flex:1 1 100%}.shot.ph .fb input.w{width:100%}.shot.ph .fb .go{flex:1 1 100%}'
 '.rsn{display:flex;align-items:center;gap:10px;padding:8px 11px}.rsn>span{font-size:9.8px;color:#52525B;flex:1}.shot.ph .rsn{flex-direction:column;align-items:stretch;padding:5px 8px;gap:5px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .rsn,.pg .otabs';
var VEN='Eastline Plumbing Supply';
var L=[['FC-18','Water heater connector, 18 in',4,'ea',960,1],['BV-34','Ball valve, 3/4 in',3,'ea',1225,0],['PEX-12','PEX tubing, 1/2 in',100,'ft',42,40],['CR-12','Crimp rings, 1/2 in, bag of 25',2,'bag',890,1]];
var OTH=[['CAP-4545','Run capacitor, 45/5 MFD',3,'ea'],['FLT-162','Pleated filter, 16x25x1',10,'ea'],['IGN-HS','Hot surface igniter',2,'ea'],['CU-38','Copper tube, 3/8 in',40,'ft'],['TSP-7','Thermostat, 7 day programmable',1,'ea'],['WN-B','Wire connectors, box of 100',4,'box'],['SV-12','Shutoff valve, 1/2 in',6,'ea']];
var S,WO={0:[['Trucks','Truck 2, 4, 6, 7'],['Site','Main shop'],['Default bin','Receiving'],['Counter buys this week','5'],['Last receipt','Dec 5'],['Entered by','M. Okafor'],['PO needed','No'],['Vendors','3 counters']],1:[['Vendor','Eastline Plumbing'],['Counter ticket','CT-58114'],['Entered by','M. Okafor'],['Bought','Dec 8, 13:20'],['Lines','4'],['Site','Main shop'],['PO','None'],['Bin now','Receiving']],2:[['Bin','Truck 2'],['Driver','M. Okafor'],['Lines','4'],['Counter ticket','CT-58114'],['Warehouse bins','No change'],['Vendor','Eastline Plumbing'],['Bought','Dec 8, 13:20'],['PO','None']],3:[['Lands on','Truck 2'],['Lines','4'],['Units','4 ea, 100 ft, 2 bag'],['Entered','Dec 8, 13:20'],['Warehouse bins','No change'],['Counter ticket','CT-58114'],['Driver','M. Okafor'],['PO','None']],4:[['Received at','Truck 2'],['Lines','4'],['Units','4 ea, 100 ft, 2 bag'],['Counter ticket','CT-58114'],['Received by','M. Okafor'],['Received','Dec 8, 13:24'],['Vendor','Eastline Plumbing'],['PO','None']],5:[['Site','Main shop'],['Type','Bin'],['Items','11'],['Driver','M. Okafor'],['Last receipt','CT-58114'],['Last count','Dec 3'],['PEX','140 ft'],['Valves','3 ea']]};
(function(){var x=[['Company','Halden Creek Mechanical'],['Warehouse','Main shop'],['Units','ea, ft, bag'],['Updated','Dec 8, 13:24']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ea(){return L.reduce(function(a,x){return a+(x[3]==='ea'?x[2]:0);},0);}
function bin(){return S.k>1?'Truck 2':'Receiving';}
function f1(){return fb({lab:'Vendor',id:'iq',v:VEN,b:'b-st',bt:'Start Receipt',done:S.k>0?'Started':''});}
function bins(){return '<div class="cd rsn"><span>Receive to bin</span>'+seg([['Receiving'],['Truck 2','b-t2'],['Truck 4'],['Truck 6']],S.k>1?1:0)+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'rcv',bc:['Receiving','Without PO'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=f1()+'<div class="empt"><b>Start a receipt without a PO</b><span>For parts bought at a counter.</span></div>'+xw([]);
  else h='<div class="cd"><div class="otabs"><span>Against PO</span><span class="on">Without PO</span></div></div>'+f1()+
   '<div class="empt"><b>No receipt open</b><span>Receive parts bought at a supply counter without a purchase order. Choose the bin they go to.</span></div>'+
   tbl({t:'Recent receipts without a PO',g:'60px 1fr 1fr 50px 70px',head:['Date','Vendor','Bin','Lines','Status'],rows:[[mo('Dec 5'),VEN,'Truck 7',mo('2'),cs('c-ok','Recorded')],[mo('Dec 3'),'Ridgeway Electric Supply','Truck 4',mo('3'),cs('c-ok','Recorded')],[mo('Dec 1'),VEN,'Receiving',mo('5'),cs('c-ok','Recorded')]]})+
   tbl({t:'Truck bins',sub:'Main shop',g:'1fr 60px 90px',head:['Bin','Items','Driver'],rows:[['Truck 2',mo('11'),mo('M. Okafor','mut')],['Truck 4',mo('8'),mo('D. Vance','mut')],['Truck 6',mo('8'),mo('T. Reyes','mut')]]})+
   tbl({t:'Counter vendors',g:'1fr 1fr',head:['Vendor','Usual bin'],rows:[[VEN,'Truck 2'],['Ridgeway Electric Supply','Truck 4']]});}
 else if(k<3){setNav({m:'rcv',bc:['Receiving',['Without PO','cb-wp'],'New receipt'],t:'Receipt without PO',chip:['c-idle','Draft'],scr:'Receipt',back:1});
  if(P)h=(k===2?seg([['Lines'],['Review','t-rv']],0):'')+vl(L.map(function(x){return [x[0]+' <span class="mut">'+x[2]+' '+x[3]+'</span>','<span class="'+(k>1?'upn':'')+'">'+bin()+'</span>',k>1?'ok':''];}))+(k===1?bins():'')+xw([]);
  else h='<div class="fs">'+[['Vendor',VEN],['Counter ticket','CT-58114'],['Entered by','M. Okafor'],['Site','Main shop']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   (k===2?seg([['Lines'],['Review','t-rv']],0):'')+
   tbl({t:'Lines from the counter ticket',sub:'No purchase order',g:'64px 1fr 60px 84px',head:['SKU','Item','Qty','Bin'],rows:L.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]+' '+x[3]),'<span class="mono'+(k>1?' up':'')+'" id="bn-'+i+'">'+bin()+'</span>',{c:k>1?'new':''}];})})+bins()+
   (k>1?act('All 4 lines go straight to the bin Truck 2. The warehouse bins do not change.','','ok'):act('The tech kept the parts on the truck. Choose the bin they go to.',''))+kvc('Counter ticket',[['Bought','Dec 8, 13:20'],['Bought by','M. Okafor, driver of Truck 2']]);}
 else if(k===3){setNav({m:'rcv',bc:['Receiving',['Without PO','cb-wp'],'New receipt','Review'],t:'Review receipt',chip:['c-ok','Ready'],scr:'Review',back:1});
  function ar(a,b){return mo(a)+'<span class="arw">›</span>'+mo(b,'upn');}
  if(P)h=vl(L.map(function(x,i){return [x[0]+' <span class="mut">Truck 2</span>',x[5]+' › <b id="r2-'+i+'">'+(x[5]+x[2])+'</b> '+x[3]];}).concat([['Lines','<b id="rc-t">4 to Truck 2</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-rl">Receive Lines (4)</button>')+xw([]);
  else h=tl([['Lines','4'],['Lands on','Truck 2','ok'],['Fittings and valves','<span id="rc-t">'+ea()+' ea</span>'],['Warehouse bins','No change']])+
   tbl({t:'What lands on Truck 2',sub:'On hand before and after',g:'64px 1fr 60px 96px 70px',head:['SKU','Item','Qty','Truck 2','Main shop'],rows:L.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]+' '+x[3]),'<span id="r2-'+i+'">'+ar(x[5],x[5]+x[2])+'</span>',mo('No change','mut')];})})+
   act('Received without a PO from counter ticket CT-58114, straight into bin Truck 2.','<button type="button" class="bt pri" id="b-rl">Receive Lines (4)</button>')+
   kvc('Receipt',[['Vendor',VEN],['Entered by','M. Okafor, Dec 8, 13:20']]);}
 else if(k===4){setNav({m:'rcv',bc:['Receiving',['Without PO','cb-wp'],'CT-58114'],t:'Receipt CT-58114',chip:['c-ok','Recorded'],scr:'Received',back:1,pa:P?'':'<button type="button" class="lk" id="l-t2">Truck 2</button>'});
  if(P)h=vl([['Status',cs('c-ok','Recorded')],['Received at','Truck 2'],['Lines','<b id="rd-t">4 of 4</b>']])+act('','<button type="button" class="lk" id="l-t2">Truck 2</button>')+xw([]);
  else h=tl([['Lines','4 of 4','ok'],['Received at','Truck 2'],['Fittings and valves','<span id="rd-t">'+ea()+' ea</span>'],['PO','None']])+
   tbl({t:'Lines',sub:'Received at bin Truck 2',g:'64px 1fr 60px 70px 70px',head:['SKU','Item','Qty','Bin','Status'],rows:L.map(function(x){return [mo(x[0]),x[1],mo(x[2]+' '+x[3]),mo('Truck 2'),cs('c-ok','Recorded')];})})+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Bought at '+VEN+', ticket CT-58114',mo('M. Okafor','mut')],[mo('Dec 8'),'Received without a PO into Truck 2',mo('M. Okafor','mut'),{c:'new'}]]});}
 else{setNav({m:'rcv',bc:['Inventory','Bins','Truck 2'],t:'Truck 2',chip:['c-idle','Bin'],scr:'Bin Truck 2',back:1});
  var rows=L.map(function(x,i){return [x[0],x[1],x[5]+x[2],x[3],1,i];}).concat(OTH.map(function(x){return [x[0],x[1],x[2],x[3],0];}));
  if(P)h=vl(rows.slice(0,4).map(function(r){return [r[0],'<b id="t2-'+r[5]+'">'+r[2]+' '+r[3]+'</b>','ok'];}).concat([['Items in Truck 2','<b id="t2-n">'+rows.length+'</b>','tot']]))+xw([]);
  else h=tl([['Items','<span id="t2-n">'+rows.length+'</span>'],['Received','4','ok'],['Site','Main shop'],['Last receipt','CT-58114']])+
   tbl({t:'Stock in Truck 2',sub:'Main shop, type Bin',g:'72px 1fr 70px 84px',head:['SKU','Item','On Hand','Last move'],rows:rows.map(function(r){return [mo(r[0]),r[1],r[4]?'<span class="mono" id="t2-'+r[5]+'">'+r[2]+' '+r[3]+'</span>':mo(r[2]+' '+r[3]),r[4]?mo('CT-58114'):mo('Dec 3','mut'),{c:r[4]?'new ok':''}];})});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'st',target:function(){return $('b-st');},prompt:'Start the counter receipt',where:'below',run:function(){S.k=1;render();},
 after:['No PO, just the counter ticket','Ticket CT-58114 from '+VEN+': 4 lines, no purchase order.'],pc:'CT-58114, 4 lines, no PO'},
{id:'t2',target:function(){return $('b-t2');},prompt:'Send it to Truck 2',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Straight onto the truck','All 4 lines go to the bin Truck 2, not the warehouse.'],pc:'All 4 lines to Truck 2'},
{id:'rv',target:function(){return $('t-rv');},prompt:'Review what lands on the truck',where:'below',run:function(){S.k=3;render();},
 after:['What lands on the truck','Connectors 1 to 5, valves 0 to 3, PEX 40 to 140 ft, crimp rings 1 to 3 bags.'],pc:'4 lines onto Truck 2'},
{id:'rl',target:function(){return $('b-rl');},prompt:'Receive the four lines',where:'above',run:function(){S.k=4;render();},
 after:['Received on the truck','Recorded in bin Truck 2. The warehouse bins did not change.'],pc:'Recorded on Truck 2'},
{id:'l2',target:function(){return $('l-t2');},prompt:'Open the Truck 2 stock',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['The truck stock is right','Truck 2: connectors 5, valves 3, PEX 140 ft, crimp rings 3 bags.'],pc:'5, 3, 140 ft and 3 bags'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
