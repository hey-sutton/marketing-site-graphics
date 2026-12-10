"""Industrial supply distributors card 2: Assemble to order from stock, a hose assembly made from hose, fittings and sleeves.
The Line items list has Make and Buy buttons on an Unavailable order line; Make opens the New manufacturing order form
prefilled, then the MO, its work order (Start job, Make batch, Complete work order), inside the app shell.
Start: Sales, Line items, Unfulfilled tab, SO-30377 line HA-06-24, 8 ea, Unavailable. Walkthrough: Make (BOM v1: hose 180 of
16 ft, fittings 96 of 16 ea, crimp sleeves 52 of 16 ea), Save (MO-2241 Not Started), Start job (In Progress), Make batch (8 ea
to bin S-04, materials picked oldest label first: hose 11 + 5 = 16 ft), Complete work order (Completed, material $140.80,
$17.60 each, hose 164 ft, fittings 80, crimp sleeves 36). Sums in numbers_check.py."""
SUMMARY = 'Assemble to order from stock (Make on the order line opens the manufacturing order, the work order picks hose, fittings and sleeves, and the assembly is costed)'
ARIA = 'Interactive product screen: Make a hose assembly from a sales order line, save the manufacturing order, start the job, make the batch of 8, and complete the work order to see its cost'
STEPS = 5
STUDIO = dict(lede='A typical hose assembly job, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Crimp spec on the work order', 'Assembly tag print', 'Hose bench queue by due date', 'Cut length on the label'],
              built_on='Line items, manufacturing orders, work orders and BOMs', change='Adds the field, check or report you describe')
STORY = [('New manufacturing order', 'mfg', 'row button', 'center right'), ('Manufacturing order', 'mfg', 'form button', 'bottom right'),
         ('Work order', 'mfg', 'row button', 'center right'), ('Work order', 'mfg', 'form button', 'center'),
         ('Manufacturing order', 'mfg', 'primary button', 'bottom')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row .bt+.bt{margin-left:4px}.tb .row{min-height:30px}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.snk{display:flex;gap:8px;align-items:center;padding:8px 12px;border:1px solid #BBF7D0;border-radius:8px;background:#F0FDF4;font-size:10px;color:#14532D}.snk b{font-weight:600}'
 '.ro{display:flex;gap:10px;align-items:flex-end}.ro .rf{display:flex;flex-direction:column;gap:3px}.ro .rf small{font-size:8.9px;color:#71717A}.ro .rf span{height:30px;min-width:86px;padding:0 10px;display:flex;align-items:center;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-family:var(--mn);font-size:10.6px;color:#52525B}'
 '.ro .bt{height:30px;font-size:10.2px;margin-left:auto}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
 '.shot.ph .act .bt,.shot.ph .ro .bt{height:42px;width:100%;margin:0}.shot.ph .ro{flex-wrap:wrap}.shot.ph .ro .rf{flex:1}'
)

WIN = ''

JS = r'''
var CU='Redhill Hose Service',WC='Hose Bench',WH='Main warehouse';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .ro,.pg .snk';
var LI=[['SO-30377',CU,'HA-06-24','Hydraulic hose assembly 3/8 in x 24 in, JIC female both ends',8,'U','Dec 18'],['SO-30379','Bluestem Grain Co','BLT-B52','V-belt B52',12,'F','Dec 17'],['SO-30384','Stoneridge Quarry','CPL-L100-SPD','Coupling L100, spider',4,'P','Dec 19'],['SO-30388','Harlan Pump and Motor','GSK-GB120','Gearbox gasket GB120',20,'F','Dec 20'],
 ['SO-30391','Lowell Packaging','BRG-6309-2RS','Ball bearing 6309, 2RS',6,'F','Dec 20'],['SO-30395','Bluestem Grain Co','SEAL-TC-45','Oil seal TC 45 mm',16,'F','Dec 21'],['SO-30398','Redhill Hose Service','HSE-06','Hose, 3/8 in',120,'F','Dec 21'],['SO-30402','Marsh Valley Dairy','KEY-12X8X70','Key stock 12 x 8 x 70 mm',10,'F','Dec 22'],
 ['SO-30405','Lowell Packaging','CPL-L090-SPD','Coupling L090, spider',6,'F','Dec 22'],['SO-30409','Harlan Pump and Motor','SEAL-TC-60','Oil seal TC 60 mm',12,'F','Dec 23'],['SO-30412','Stoneridge Quarry','BLT-B68','V-belt B68',8,'F','Dec 23'],['SO-30415','Marsh Valley Dairy','GSK-GB090','Gearbox gasket GB090',10,'F','Dec 24'],['SO-30418','Bluestem Grain Co','BRG-6205-2RS','Ball bearing 6205, 2RS',24,'F','Dec 24'],['SO-30421','Redhill Hose Service','FT-06J','Fitting, JIC female',40,'F','Dec 28']];
var BM=[['HSE-06','Hose, 3/8 in','ft',2,360,180],['FT-06J','Fitting, JIC female','ea',2,415,96],['CS-06','Crimp sleeve','ea',2,105,52]];
var Q=8;
var S,WO={0:[['Unfulfilled lines','14'],['Make buttons','1'],['Tab','Unfulfilled']],1:[['BOM','v1'],['Work center',WC],['Ship by','Dec 18']],2:[['Sales order','SO-30377'],['Customer',CU],['Ship by','Dec 18']],3:[['Work center',WC],['Sales order','SO-30377'],['Customer',CU]],4:[['Work center',WC],['Sales order','SO-30377'],['Customer',CU]],5:[['Sales order','SO-30377'],['Customer',CU],['Work center',WC]]};
(function(){var x=[['Ship by','Dec 18'],['Item','HA-06-24'],['BOM','v1'],['Unit','ea'],['Warehouse',WH],['Updated','Dec 9, 09:15'],['Price list','Industrial A'],['Terms','Net 30'],['Sales rep','D. Moreno'],['Carrier','Pine Hollow Freight']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function av(t){return cs(t==='F'?'c-ok':t==='U'?'c-bad':'c-warn',{F:'Fully available',P:'Partially available',U:'Unavailable'}[t]);}
function need(i){return BM[i][3]*Q;}
function mc(i){return need(i)*BM[i][4];}
function mt(){return BM.reduce(function(a,b,i){return a+mc(i);},0);}
function fs(a){return '<div class="fs">'+a.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function ro(a,btn){return '<div class="ro">'+a.map(function(x){return '<span class="rf"><small>'+x[0]+'</small><span>'+x[1]+'</span></span>';}).join('')+btn+'</div>';}
function pk(){return [['HSE-06','label 10441',11,'ft'],['HSE-06','label 10518',5,'ft'],['FT-06J','',need(1),'ea'],['CS-06','',need(2),'ea']];}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Line items'],t:'Line items',chip:null,scr:'Line items'});
  if(P)h=vl(LI.slice(0,5).map(function(x,i){return [x[2]+' <span class="mut">'+x[4]+' ea</span>',i?av(x[5]):av(x[5])+'<button type="button" class="bt pri" id="b-make">Make</button>'];}))+xw([]);
  else h=tbl({t:'Line items',sub:'Unfulfilled',g:'64px 104px 1fr 34px 100px 70px 50px 74px',head:['Order','Customer','Item','Qty','Item availability','Associated MOs','Ship by',''],
   rows:LI.map(function(x,i){return [mo(x[0]),x[1],mo(x[2])+' '+x[3],mo(x[4]),av(x[5]),i?'':'<span class="mut">None</span>',mo(x[6]),i?'':'<button type="button" class="bt pri" id="b-make">Make</button><button type="button" class="bt">Buy</button>'];})});
  if(!P)h=tabsO()+h;}
 else if(k===1){setNav({m:'mfg',bc:['Manufacturing',['Manufacturing orders','cb-mo'],'New manufacturing order'],t:'New manufacturing order',chip:null,scr:'New manufacturing order',back:1});
  var f=[['Item','HA-06-24'],['Target quantity','<span id="n-t">'+Q+'</span>'],['Sales order','SO-30377'],['Ship by','Dec 18'],['BOM','v1']];
  if(P)h=vl([['HA-06-24 <span class="mut">BOM v1</span>','<b id="n-t">'+Q+'</b> ea, SO-30377']].concat(BM.map(function(b,i){return [b[0],'<b id="av-'+i+'">'+b[5]+' of '+need(i)+' '+b[2]+'</b>','ok'];})))+act('','<button type="button" class="bt pri" id="b-sv">Save</button>')+xw([]);
  else h=fs(f)+tbl({t:'Materials that will need to be selected',g:'70px 1fr 110px',head:['Item','Name','Available of required'],rows:BM.map(function(b,i){return [mo(b[0]),b[1],'<span class="mono" id="av-'+i+'">'+b[5]+' of '+need(i)+' '+b[2]+'</span>'];})})+
   tbl({t:'Work orders that will be created',g:'1fr 110px',head:['Work order','Work center'],rows:[['Cut and crimp',WC]]})+act('Prefilled from the order line: item, quantity, order and ship by date.','<button type="button" class="bt pri" id="b-sv">Save</button>');}
 else if(k===2){setNav({m:'mfg',bc:['Manufacturing',['Manufacturing orders','cb-mo'],'MO-2241'],t:'MO-2241',chip:['c-idle','Not Started'],scr:'Manufacturing order',back:1});
  var sn='<div class="snk"><b>Success</b> Successfully created manufacturing order for HA-06-24</div>';
  if(P)h=sn+vl([['Item','HA-06-24'],['Target quantity','<b>'+Q+' ea</b>'],['Sales order','SO-30377'],['Cut and crimp','Not Started']])+act('','<button type="button" class="bt pri" id="b-st">Start job</button>')+xw([]);
  else h=sn+fs([['Item','HA-06-24'],['Target quantity',Q+' ea'],['Sales order','SO-30377'],['Ship by','Dec 18']])+tl([['Status','Not Started'],['Target','<span id="m-t">'+Q+' ea</span>'],['Made','0 ea'],['Work orders','1']])+
   tbl({t:'Work orders',g:'1fr 90px 90px 84px',head:['Work order','Work center','Status',''],rows:[['Cut and crimp',WC,cs('c-idle','Not Started'),'<button type="button" class="bt" id="b-st">Start job</button>',{c:'new'}]]});}
 else if(k===3||k===4){var dn=k===4;setNav({m:'mfg',bc:['Manufacturing',['Manufacturing orders','cb-mo'],'MO-2241','Cut and crimp'],t:'Cut and crimp',chip:['c-info','In Progress'],scr:'Work order',back:1});
  var bt=dn?'<button type="button" class="bt pri" id="b-cw">Complete work order</button>':'';
  if(P)h=vl(dn?[['Batch 1','<b id="mk-q">'+Q+' ea</b> to S-04','ok']].concat(pk().map(function(r,i){return [r[0]+(r[1]?' <span class="mut">'+r[1]+'</span>':''),'<span id="pk-'+i+'">'+r[2]+' '+r[3]+'</span>','new'];})):[['MO-2241','In Progress'],['Cut and crimp','In Progress'],['Target','<b>'+Q+' ea</b>']])+
   (dn?act('','<button type="button" class="bt pri" id="b-cw">Complete work order</button>'):ro([['Quantity','<b id="mk-q">'+Q+'</b>'],['Bin','S-04']],'<button type="button" class="bt pri" id="b-mb">Make batch</button>'))+xw([]);
  else h=fs([['Work order','Cut and crimp'],['Work center',WC],['Item','HA-06-24'],['Manufacturing order','MO-2241 In Progress']])+tl([['Target',Q+' ea'],['Made',dn?'<span id="mk-m">'+Q+' ea</span>':'0 ea',dn?'ok':''],['Status','In Progress'],['Bin',dn?'S-04':'']])+
   (dn?tbl({t:'Batches',g:'1fr 70px 70px 1fr',head:['Item','Qty','Bin','Label'],rows:[[mo('HA-06-24'),'<span class="mono" id="mk-q">'+Q+' ea</span>',mo('S-04'),'Label created',{c:'new'}]]})+
    tbl({t:'Materials picked',sub:'Oldest label first',g:'70px 1fr 90px 70px',head:['Item','Label','Picked',''],rows:pk().map(function(r,i){return [mo(r[0]),r[1]||'Any label','<span class="mono" id="pk-'+i+'">'+r[2]+' '+r[3]+'</span>','',{c:i<2?'new':''}];}).concat([['Hose total','','<span class="mono" id="pk-h">'+(pk()[0][2]+pk()[1][2])+' ft</span>','',{c:'tot'}]])})+act('Backflush picked the materials when the batch was made.',bt):
    '<div class="cd"><div class="ct">Make batch<span class="mut">Prefilled</span></div><div style="padding:10px 12px">'+ro([['Quantity','<span id="mk-q">'+Q+'</span>'],['Bin','S-04']],'<button type="button" class="bt pri" id="b-mb">Make batch</button>')+'</div></div>'+tbl({t:'Materials that will be picked',g:'70px 1fr 70px',head:['Item','Name','Required'],rows:BM.map(function(b,i){return [mo(b[0]),b[1],mo(need(i)+' '+b[2])];})}));}
 else{setNav({m:'mfg',bc:['Manufacturing',['Manufacturing orders','cb-mo'],'MO-2241'],t:'MO-2241',chip:['c-ok','Completed'],scr:'Manufacturing order',back:1});
  if(P)h=vl([['Material cost','<b id="co-m">'+cc(mt())+'</b> for '+Q+' ea','ok'],['Per assembly','<b id="co-u">'+cc(mt()/Q)+'</b>'],['Hose on hand','<span id="oh-0">'+(BM[0][5]-need(0))+' ft</span>'],['Fittings, sleeves','<span id="oh-1">'+(BM[1][5]-need(1))+' ea</span>, <span id="oh-2">'+(BM[2][5]-need(2))+' ea</span>'],['SO-30377 HA-06-24',av('F')]])+xw([['Associated MOs','MO-2241']]);
  else h=fs([['Item','HA-06-24'],['Made',Q+' ea'],['Sales order','SO-30377'],['Work order','Cut and crimp Completed']])+tl([['Status','Completed','ok'],['Material cost','<span id="co-m">'+cc(mt())+'</span>'],['Per assembly','<span id="co-u">'+cc(mt()/Q)+'</span>'],['Made',Q+' ea']])+
   '<div class="two">'+tbl({t:'Costing',g:'1fr 52px 62px',head:['Material','Qty','Cost'],rows:BM.map(function(b,i){return [mo(b[0])+' '+b[1],mo(need(i)),'<span class="mono" id="mc-'+i+'">'+cc(mc(i))+'</span>'];}).concat([['Total','','<span class="mono" id="mc-t">'+cc(mt())+'</span>',{c:'tot'}]])})+
   tbl({t:'On hand after',g:'1fr 70px',head:['Item','On hand'],rows:BM.map(function(b,i){return [mo(b[0]),'<span class="mono" id="oh-'+i+'">'+(b[5]-need(i))+' '+b[2]+'</span>'];})})+'</div>'+
   tbl({t:'Sales order line',g:'70px 1fr 60px 110px 80px',head:['Order','Item','Qty','Item availability','Associated MOs'],rows:[[mo('SO-30377'),mo('HA-06-24')+' Hydraulic hose assembly',mo(Q),av('F'),mo('MO-2241'),{c:'ok'}]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function tabsO(){return '<div class="otabs">'+['All','Unfulfilled','Fulfilled'].map(function(t){return '<span'+(t==='Unfulfilled'?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'make',target:function(){return $('b-make');},prompt:'Make the hose assembly',where:function(){return ph()?'above':'below';},run:function(){S.k=1;render();},
 after:['The order line opens the MO','Prefilled: HA-06-24, 8 ea, SO-30377, ship by Dec 18, with its BOM.'],pc:'New manufacturing order'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save the manufacturing order',where:'above',run:function(){S.k=2;render();},
 after:['One order, one work order','MO-2241 is Not Started, with a Cut and crimp work order.'],pc:'MO-2241 Not Started'},
{id:'st',target:function(){return $('b-st');},prompt:'Start the job',where:function(){return ph()?'above':'end';},run:function(){S.k=3;render();},
 after:['The job starts','Cut and crimp at Hose Bench is In Progress.'],pc:'In Progress'},
{id:'mb',target:function(){return $('b-mb');},prompt:'Make the batch of 8',where:function(){return ph()?'above':'end';},run:function(){S.k=4;render();},
 after:['Parts come off the oldest label first','Hose 11 + 5 = 16 ft, fittings 16 ea and crimp sleeves 16 ea were picked.'],pc:'8 ea to bin S-04'},
{id:'cw',target:function(){return $('b-cw');},prompt:'Complete the work order',where:'above',run:function(){S.k=5;render();},
 after:['Built, costed, ready to ship','Material $140.80 for 8, $17.60 each. The order line is Fully available.'],pc:'Completed, $140.80'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
