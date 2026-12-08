"""Field service card 3: Used on a job, counted on the truck. The bin Truck 6 is counted, the count sheet is narrowed to
the three items that differ, the two short items get the reason Used on Job (the extra one is a Cycle Count find), the
adjustments are reviewed, then applied and recorded in the adjustment ledger, inside the app shell.
No job, sales order or cost per job is attributed: the reason code is the record.
Start: Inventory, Count, the Bin field prefilled with Truck 6 (read only). Walkthrough: Start Count (8 items, 5 match,
3 differ), Variances (3) (FLT-162 -6, CAP-4545 -2, FC-18 +1), Used on Job (the two short rows coded), Review (net -7
units, Truck 6 on hand before and after), Apply (3) (3 adjustments Recorded, Truck 6 on hand 10, 5 and 5).
Sums in numbers_check.py."""
SUMMARY = 'Used on a job, counted on the truck (a count of the bin Truck 6, the three variances coded with a reason, reviewed, then recorded as adjustments)'
ARIA = 'Interactive product screen: start the count for Truck 6, show only the three variances, code the two short items as used on a job, review the adjustments, then apply them to the ledger'
STEPS = 5
STUDIO = dict(lede='A typical truck count, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Count reminder by truck', 'Variance report by tech', 'Reason list for trucks', 'Count history by bin'],
              built_on='Bins, counts and inventory adjustments', change='Adds the reminder, report or reason you describe')
STORY = [('Count', 'inv', 'field button', 'top'), ('Count sheet', 'inv', 'segmented control', 'top right'),
         ('Variances', 'inv', 'option', 'center'), ('Variances', 'inv', 'tab', 'top left'),
         ('Review', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.grn{color:#166534}'
 '.rsn{display:flex;align-items:center;gap:10px;padding:8px 11px}.rsn>span{font-size:9.8px;color:#52525B;flex:1}.shot.ph .rsn{flex-direction:column;align-items:stretch;padding:8px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr small{display:inline-flex;align-items:center;gap:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .rsn';
var C=[['FLT-162','Pleated filter, 16x25x1',16,10,'ea',785],['CAP-4545','Run capacitor, 45/5 MFD',7,5,'ea',1840],['CON-30','Contactor, 30 A, 1 pole',4,4,'ea',2110],['IGN-HS','Hot surface igniter',3,3,'ea',1625],['FC-18','Water heater connector, 18 in',4,5,'ea',960],['CU-38','Copper tube, 3/8 in',75,75,'ft',112],['TSP-7','Thermostat, 7 day programmable',2,2,'ea',6400],['WN-B','Wire connectors, box of 100',6,6,'box',640]];
var S,WO={0:[['Bin','Truck 6'],['Site','Main shop'],['Items','8'],['Last count','Dec 2'],['Counted by','T. Reyes'],['Driver','T. Reyes'],['Reasons','Used on Job, Cycle Count'],['Counts this month','3']],1:[['Counted by','T. Reyes'],['Counted','Dec 8, 16:40'],['Items','8'],['Match','5'],['Differ','3'],['Bin','Truck 6'],['Last count','Dec 2'],['Site','Main shop']],2:[['Short','FLT-162, CAP-4545'],['Over','FC-18'],['Default reason','Cycle Count'],['Counted by','T. Reyes'],['Bin','Truck 6'],['Counted','Dec 8, 16:40'],['Items counted','8'],['Site','Main shop']],3:[['Used on Job','2 rows'],['Cycle Count','1 row'],['Coded','3 of 3'],['Counted by','T. Reyes'],['Bin','Truck 6'],['Counted','Dec 8, 16:40'],['Next','Review'],['Site','Main shop']],4:[['Adjustments','3'],['Net','-7 units'],['Short units','8'],['Location','Truck 6'],['Posted by','K. Haldane'],['Counted by','T. Reyes'],['Over units','1'],['Site','Main shop']],5:[['Recorded','3'],['Location','Truck 6'],['Net','-7 units'],['Reasons','2 Used on Job, 1 Cycle Count'],['Posted by','K. Haldane'],['Posted','Dec 8, 17:05'],['Deleted','Never'],['Site','Main shop']]};
(function(){var x=[['Company','Halden Creek Mechanical'],['Warehouse','Main shop'],['Units','ea, ft, box'],['Updated','Dec 8, 17:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function vr(){return C.filter(function(x){return x[3]!==x[2];});}
function d(x){return x[3]-x[2];}
function sg(n){return (n>0?'+':'')+n;}
function net(){return vr().reduce(function(a,x){return a+d(x);},0);}
function rs(x){return d(x)>0?'Cycle Count':S.k>2?'Used on Job':'';}
function rsc(x){var r=rs(x);return r?cs(r==='Used on Job'?'c-info':'c-idle',r):cs('c-warn','Needs Review');}
function f1(){return fb({lab:'Bin',id:'iq',v:'Truck 6',b:'b-st',bt:'Start Count',done:S.k>0?'Counted':''});}
function render(){var P=ph(),h='',k=S.k,V=vr();
 if(k===0){setNav({m:'inv',bc:['Inventory','Count'],t:'Count',chip:null,scr:'Count'});
  if(P)h=f1()+'<div class="empt"><b>Start a count to load the bin</b><span>Counted quantities from the truck.</span></div>'+xw([]);
  else h=f1()+tl([['Truck bins','4'],['Counted this month','3'],['Truck 6 last count','Dec 2'],['Reasons set up','5']])+
   '<div class="empt"><b>No count open</b><span>Start a count for a bin to compare counted quantities with what Sutton has on hand.</span></div>'+
   tbl({t:'Truck bins',sub:'Main shop',g:'1fr 60px 80px 90px',head:['Bin','Items','Last count','Counted by'],rows:[['Truck 2',mo('11'),mo('Dec 3'),mo('M. Okafor','mut')],['Truck 4',mo('8'),mo('Dec 1'),mo('D. Vance','mut')],['Truck 6',mo('8'),mo('Dec 2'),mo('T. Reyes','mut')],['Truck 7',mo('9'),mo('Nov 28'),mo('S. Imura','mut')]]})+
   tbl({t:'Adjustment reasons',g:'1fr 1fr',rows:[['Used on Job','Cycle Count'],['Damaged','Returned to Shop']]})+
   tbl({t:'Recent counts',g:'60px 1fr 60px 90px',head:['Date','Bin','Items','Counted by'],rows:[[mo('Dec 3'),'Truck 2',mo('11'),mo('M. Okafor','mut')],[mo('Dec 2'),'Truck 6',mo('8'),mo('T. Reyes','mut')]]});}
 else if(k===1){setNav({m:'inv',bc:['Inventory',['Count','cb-ct'],'Truck 6'],t:'Count Truck 6',chip:['c-warn','Needs Review'],scr:'Count sheet',back:1});
  var sw=seg([['All 8'],['Variances (3)','s-var']],0);
  if(P)h=sw+vl(C.slice(0,5).map(function(x){var df=d(x);return [x[0],x[2]+' › '+x[3]+(df?' <span class="'+(df<0?'red':'grn')+'">'+sg(df)+'</span>':''),df?'hot':''];}))+xw([['Match','5'],['Differ','3']]);
  else h=tl([['Items','8'],['Match','<span id="c-m">'+(C.length-V.length)+'</span>','ok'],['Differ','<span id="c-d">'+V.length+'</span>','bad'],['Counted by','T. Reyes']])+sw+
   tbl({t:'Count sheet, Truck 6',sub:'Counted Dec 8, 16:40',g:'70px 1fr 56px 60px 50px',head:['SKU','Item','System','Counted','Diff'],rows:C.map(function(x){var df=d(x);return [mo(x[0]),x[1],mo(x[2]+' '+x[4]),mo(x[3]+' '+x[4]),df?'<span class="mono '+(df<0?'red':'grn')+'">'+sg(df)+'</span>':mo('0','mut'),{c:df?'hot':''}];})});}
 else if(k<4){var cd=k===3;setNav({m:'inv',bc:['Inventory',['Count','cb-ct'],'Truck 6','Variances'],t:'Variances, Truck 6',chip:cd?['c-ok','Ready']:['c-warn','Needs Review'],scr:'Variances',back:1});
  var pick='<div class="cd rsn"><span>Reason for the 2 short rows</span>'+seg([['Used on Job','r-uj'],['Damaged'],['Returned to Shop']],cd?0:-1)+'</div>';
  if(P)h=(cd?seg([['Lines'],['Review','t-rv']],0):'')+vl(V.map(function(x,i){return [x[0]+' <span class="'+(d(x)<0?'red':'grn')+'" id="v-'+i+'">'+sg(d(x))+'</span>',rsc(x)];}))+(cd?'':pick)+xw([]);
  else h=(cd?seg([['Lines'],['Review','t-rv']],0):tl([['Short','2','bad'],['Over','1'],['Coded','1 of 3'],['Net','<span id="v-n">'+sg(net())+'</span>']]))+
   tbl({t:'Variances',sub:'3 of 8 items',g:'70px 1fr 56px 60px 50px 96px',head:['SKU','Item','System','Counted','Diff','Reason'],rows:V.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]+' '+x[4]),mo(x[3]+' '+x[4]),'<span class="mono '+(d(x)<0?'red':'grn')+'" id="v-'+i+'">'+sg(d(x))+'</span>',rsc(x),{c:cd&&d(x)<0?'new':''}];})})+
   (cd?act('All 3 variances have a reason. Filters and capacitors went into jobs; one connector was found on the truck.','','ok')+tl([['Short','2'],['Over','1'],['Coded','<span id="v-c">3 of 3</span>','ok'],['Net','<span id="v-n">'+sg(net())+'</span>']]):pick)+
   kvc('Count',[['Bin','Truck 6, Main shop'],['Counted by','T. Reyes, Dec 8, 16:40']])+(cd?'':kvc('Matched, no change',[['5 items','CON-30, IGN-HS, CU-38, TSP-7, WN-B']]));}
 else if(k===4){setNav({m:'inv',bc:['Inventory',['Count','cb-ct'],'Truck 6','Review'],t:'Review adjustments',chip:['c-ok','Ready'],scr:'Review',back:1});
  if(P)h=vl(V.map(function(x){return [x[0]+' <span class="mut">'+rs(x)+'</span>',sg(d(x))+', '+x[2]+' › '+x[3]+' '+x[4]];}).concat([['Net','<b id="rv-n">'+sg(net())+' units</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-ap">Apply (3)</button>')+xw([]);
  else h=tl([['Adjustments','3'],['Net units','<span id="rv-n">'+sg(net())+'</span>'],['Coded','3 of 3','ok'],['Location','Truck 6']])+
   tbl({t:'Adjustments to post',sub:'Truck 6',g:'70px 1fr 50px 84px 90px',head:['SKU','Item','Change','Reason','Truck 6'],rows:V.map(function(x,i){return [mo(x[0]),x[1],'<span class="mono '+(d(x)<0?'red':'grn')+'">'+sg(d(x))+'</span>',rs(x),'<span class="mono" id="rv-'+i+'">'+x[2]+' › '+x[3]+' '+x[4]+'</span>'];}).concat([['Net','','<span class="mono">'+sg(net())+'</span>','','',{c:'tot'}]])})+
   act('Truck 6 on hand changes to the counted quantities. Adjustments are kept in the ledger and never deleted.','<button type="button" class="bt pri" id="b-ap">Apply (3)</button>')+
   kvc('After posting',[['FLT-162 on Truck 6','16 › 10 ea'],['CAP-4545 on Truck 6','7 › 5 ea'],['FC-18 on Truck 6','4 › 5 ea']]);}
 else{setNav({m:'inv',bc:['Inventory','Adjustments'],t:'Inventory adjustments',chip:null,scr:'Adjustments',back:P?1:0});
  if(P)h=vl(V.map(function(x,i){return [x[0]+' <span class="mut">'+rs(x)+'</span>','<b id="oh-'+i+'">'+x[3]+' '+x[4]+'</b> '+cs('c-ok','Recorded'),'ok'];}).concat([['Net on Truck 6','<b id="lg-n">'+sg(net())+' units</b>','tot']]))+xw([]);
  else h=tl([['Recorded','3','ok'],['Net units','<span id="lg-n">'+sg(net())+'</span>'],['Reasons','<span id="lg-v">2 Used on Job, 1 Cycle Count</span>'],['Location','Truck 6']])+
   tbl({t:'Adjustments',sub:'Newest first',g:'52px 66px 1fr 50px 84px 66px 66px',head:['Date','SKU','Location','Qty','Reason','User','Status'],rows:V.map(function(x){return [mo('Dec 8'),mo(x[0]),'Truck 6','<span class="mono '+(d(x)<0?'red':'grn')+'">'+sg(d(x))+'</span>',rs(x),mo('K. Haldane','mut'),cs('c-ok','Recorded'),{c:'new'}];}).concat([[mo('Dec 5'),mo('IGN-HS'),'Truck 2',mo('-1'),'Damaged',mo('M. Okafor','mut'),cs('c-ok','Recorded')],[mo('Dec 2'),mo('FLT-162'),'Truck 6',mo('-4'),'Used on Job',mo('K. Haldane','mut'),cs('c-ok','Recorded')]])})+
   tbl({t:'Truck 6 on hand',sub:'After the count',g:'70px 1fr 70px',head:['SKU','Item','On Hand'],rows:V.map(function(x,i){return [mo(x[0]),x[1],'<span class="mono" id="oh-'+i+'">'+x[3]+' '+x[4]+'</span>',{c:'ok'}];})});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'st',target:function(){return $('b-st');},prompt:'Start the Truck 6 count',where:'below',run:function(){S.k=1;render();},
 after:['The truck, counted','8 items on Truck 6: 5 match, 3 differ from what Sutton has.'],pc:'8 counted, 3 differ'},
{id:'var',target:function(){return $('s-var');},prompt:'Show only the variances',where:'below',run:function(){S.k=2;render();},
 after:['Only what differs','Filters 16 to 10, capacitors 7 to 5, one extra connector.'],pc:'-6, -2 and +1'},
{id:'uj',target:function(){return $('r-uj');},prompt:'Code the short rows',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Every change gets a reason','2 rows Used on Job, 1 row Cycle Count. 3 of 3 coded.'],pc:'2 Used on Job, 1 Cycle Count'},
{id:'rv',target:function(){return $('t-rv');},prompt:'Review the adjustments',where:'below',run:function(){S.k=4;render();},
 after:['Check it before it posts','3 adjustments on Truck 6, net -7 units: filters 16 to 10, capacitors 7 to 5, connectors 4 to 5.'],pc:'Net -7 units on Truck 6'},
{id:'ap',target:function(){return $('b-ap');},prompt:'Apply the three adjustments',where:'above',run:function(){S.k=5;render();},
 after:['In the ledger, for good','3 adjustments Recorded on Truck 6, each with its reason and user.'],pc:'3 Recorded on Truck 6'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
