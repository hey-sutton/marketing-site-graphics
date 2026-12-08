"""Industrial supply distributors card 2: Assemble to order from stock. A hose assembly on a sales order has no stock, so
the line becomes a manufacturing order built from a versioned BOM; the work order picks hose reels oldest first,
consumption is reviewed before it posts, and the finished assemblies get a label in a bin, inside the app shell.
Start: SO-20631, Unfulfilled, HA-08-36 12 ea No Stock. Walkthrough: Make (MO-1187, 12 to make, hose 36 ft, fittings 24,
ferrules 24, all In Stock), BOM tab (12.30 + 7.70 + 2.30 = $22.30 each, $267.60 for 12), Release (work order Cut and
Crimp, reel RL-2207 22 ft then RL-2241 14 ft = 36 ft), Complete (12) (review: 147.60 + 92.40 + 27.60 = $267.60, label
LB-60412 12 ea in S-04), Post (Completed; hose 214 ft, fittings 156, ferrules 40). Sums in numbers_check.py."""
SUMMARY = 'Assemble to order from stock (a hose assembly with no stock becomes a manufacturing order from a versioned BOM, hose reels are picked oldest first, consumption is reviewed before it posts, and the finished assemblies are labeled into a bin)'
ARIA = 'Interactive product screen: make the hose assembly line on SO-20631, open the BOM tab, release the MO, complete the work order for 12, then review and post the consumption'
STEPS = 5
STUDIO = dict(lede='A typical assemble to order flow from a sales order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Cut length on the label', 'Assembly traveler print', 'Hose bench queue by due date', 'Crimp spec on the work order'],
              built_on='Sales orders, BOMs, manufacturing orders and lots', change='Adds the field, print or view you describe')
STORY = [('Sales order', 'sal', 'inline button', 'center right'), ('Manufacturing order', 'mfg', 'tab', 'top left'),
         ('Manufacturing order', 'mfg', 'header button', 'top right'), ('Work order', 'mfg', 'primary button', 'bottom right'),
         ('Review', 'mfg', 'primary button', 'bottom')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.stepr{display:flex;gap:6px;align-items:center;font-size:9.6px;color:#71717A;white-space:nowrap}.stepr b{color:#18181B;font-weight:600}'
 '.pa .bt{height:28px;padding:0 12px;font-size:10px}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .stepr';
var SO=[['HA-08-36','Hose assembly, 1/2 in, 36 in, JIC swivel ends',12,4650,0,'ea'],['QC-08','Quick coupler, 1/2 in',6,1840,22,'ea']];
var MK=12;
var BOM=[['HSE-08','Hydraulic hose, 1/2 in, 2 wire',3,'ft',410,250],['FT-08J','Crimp fitting, 1/2 in JIC female swivel',2,'ea',385,180],['FR-08','Ferrule, 1/2 in',2,'ea',115,64]];
var REELS=[['RL-2207','Oct 14','H-02',22],['RL-2241','Nov 3','H-02',228]];
var S,WO={0:[['Customer PO #','TFM-2290'],['Ship By','Dec 12'],['Price list','Industrial B'],['Rep','T. Okafor'],['Terms','Net 30'],['Entered','Dec 8'],['Carrier','Pine Hollow Freight']],
 1:[['Sales Order','SO-20631'],['Due Date','Dec 10'],['BOM','v2, Default'],['Routing','Cut and Crimp'],['Work Center','Hose Bench'],['Customer','Tallgrass Feed Mill'],['Planner','R. Ines']],
 2:[['Version','2, Default'],['Previous','v1, 1 ferrule style'],['Stock UoM','ea'],['Item type','Make, Sell'],['Routing','Cut and Crimp'],['Work Center','Hose Bench']],
 3:[['Operator','D. Varga'],['Work Center','Hose Bench'],['MO','MO-1187'],['Started','Dec 8, 13:20'],['Output bin','S-04'],['Sales Order','SO-20631'],['Due Date','Dec 10']],
 4:[['Labels consumed','FIFO'],['Output bin','S-04'],['Operator','D. Varga'],['MO','MO-1187'],['Sales Order','SO-20631'],['Work Center','Hose Bench']],
 5:[['Label','LB-60412'],['Bin','S-04'],['Operator','D. Varga'],['Completed','Dec 8, 14:05'],['Work Center','Hose Bench'],['Customer','Tallgrass Feed Mill']]};
(function(){var x=[['Warehouse','Main branch'],['Open MOs','5'],['Units','ft and ea'],['Updated','Dec 8, 14:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function need(b){return b[2]*MK;}
function per(){return BOM.reduce(function(a,b){return a+b[2]*b[4];},0);}
function mat(){return BOM.reduce(function(a,b){return a+need(b)*b[4];},0);}
function take(){var n=need(BOM[0]),a=Math.min(REELS[0][3],n);return [a,n-a];}
function sot(){return SO.reduce(function(a,x){return a+x[2]*x[3];},0);}
function sou(){return SO.reduce(function(a,x){return a+x[2];},0);}
function tabs(on){return seg([['Components','t-cp'],['BOM','t-bom'],['Work Orders']],on);}
function moFacts(){return '<div class="fs">'+[['Item','HA-08-36'],['Qty Planned','12'],['Sales Order','SO-20631'],['Due Date','Dec 10']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-20631'],t:'SO-20631',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1});
  var tt=[['Lines','2'],['Units','<span id="s-u">'+sou()+'</span>'],['Total','<span id="s-t">'+cc(sot())+'</span>'],['No Stock','1 line','bad']];
  if(P)h=g2(tt)+vl([[SO[0][0]+' <span class="mut">12 ea</span>',cs('c-bad','No Stock')+'<button type="button" class="bt" id="b-mk">Make</button>','hot'],[SO[1][0]+' <span class="mut">6 ea</span>',cs('c-ok','In Stock')]])+xw([]);
  else h='<div class="fs">'+[['Customer','Tallgrass Feed Mill'],['Ship To','RR 2, Elevator Rd'],['Ship By','Dec 12'],['Customer PO #','TFM-2290']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   tbl({t:'Lines',sub:'<span class="stepr"><b>1 Pick</b> › 2 Pack and Ship › 3 Shipment</span>',g:'66px 1fr 36px 40px 62px 60px 50px',head:['SKU','Item','Qty','Avail.','Amount','Stock',''],rows:SO.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]),mo(x[4]),mo(cc(x[2]*x[3])),i?cs('c-ok','In Stock'):cs('c-bad','No Stock'),i?'':'<button type="button" class="bt" id="b-mk">Make</button>',{c:i?'':'hot'}];}).concat([['Total','','<span class="mono">'+sou()+'</span>','','<span class="mono">'+cc(sot())+'</span>','','',{c:'tot'}]])})+
   act('HA-08-36 is a make item: you build it to order from hose and fittings in stock. Make creates the MO from its BOM.','')+
   tbl({t:'Recent assemblies for this customer',g:'70px 1fr 70px 70px',head:['MO','Item','Qty','Status'],rows:[[mo('MO-1162'),'HA-08-36, hose assembly 36 in',mo('8'),cs('c-ok','Completed')],[mo('MO-1149'),'HA-06-24, hose assembly 24 in',mo('10'),cs('c-ok','Completed')]]})+
   '<div class="two">'+kvc('Order',[['Price list','Industrial B'],['Terms','Net 30'],['Rep','T. Okafor']])+kvc('Shipping',[['Type','Carrier'],['Carrier','Pine Hollow Freight'],['Ship From','Main branch']])+'</div>';}
 else if(k<3){var bm=k===2;setNav({m:'mfg',bc:['Manufacturing',['Orders','cb-mo'],'MO-1187'],t:'MO-1187',chip:['c-idle','Not Started'],scr:'Manufacturing order',back:1,pa:P?'':'<button type="button" class="bt pri" id="b-rel">Release</button>'});
  if(P){if(!bm)h=tabs(0)+vl(BOM.map(function(b,i){return [b[0],'<span id="n-'+i+'">'+need(b)+' '+b[3]+'</span> '+cs('c-ok','In Stock')];}))+xw([['Qty Planned','12']]);
   else h=tabs(1)+vl([[BOM[0][0]+' <span class="mut">3 ft</span>',cc(BOM[0][2]*BOM[0][4])],['FT-08J, FR-08 <span class="mut">2 ea each</span>',cc(BOM[1][2]*BOM[1][4]+BOM[2][2]*BOM[2][4])],['Rolled up Cost','<b id="b-per">'+cc(per())+'</b>, 12 for <b id="b-12">'+cc(mat())+'</b>','tot']])+act('','<button type="button" class="bt pri" id="b-rel">Release</button>')+xw([]);}
  else{h=moFacts()+tabs(bm?1:0);
   if(!bm)h+=tbl({t:'Components',sub:'From BOM v2, for 12',g:'64px 1fr 56px 60px 62px',head:['SKU','Item','Need','On Hand','Stock'],rows:BOM.map(function(b,i){return [mo(b[0]),b[1],'<span class="mono" id="n-'+i+'">'+need(b)+' '+b[3]+'</span>',mo(b[5]+' '+b[3]),cs('c-ok','In Stock'),{c:'new'}];})})+
    act('Created from SO-20631 line 1. Every component is In Stock, so the MO can be released.','')+
    tbl({t:'Work Orders',g:'1fr 90px 80px 76px',head:['Operation','Work Center','Planned','Status'],rows:[['Cut and Crimp','Hose Bench',mo('48 min'),cs('c-idle','Not Started')]]})+
    '<div class="two">'+kvc('Order',[['Customer','Tallgrass Feed Mill'],['Ship By','Dec 12'],['Line','12 ea, No Stock']])+kvc('Planning',[['Planner','R. Ines'],['Created','Dec 8'],['Line','Hose Bench']])+'</div>';
   else h+=tbl({t:'BOM v2',sub:'HA-08-36, Default',g:'64px 1fr 50px 40px 60px 64px',head:['SKU','Name','Qty per','UoM','Cost','Extended'],rows:BOM.map(function(b,i){return [mo(b[0]),b[1],mo(b[2]),b[3],mo(cc(b[4])),'<span class="mono" id="b-x'+i+'">'+cc(b[2]*b[4])+'</span>'];}).concat([['','Rolled up Cost','','','','<span class="mono" id="b-per">'+cc(per())+'</span>',{c:'tot'}]])})+
    '<div class="two">'+kvc('For this MO',[['Qty Planned','12'],['Material','<span id="b-12">'+cc(mat())+'</span>'],['Each',cc(per())]])+kvc('Versions',[['v2','Default, since Oct 2'],['v1','Not default'],['Routing','Cut and Crimp']])+'</div>'+
    act('One default BOM per assembly. The MO keeps the version it was made from.','');}}
 else if(k===3){setNav({m:'mfg',bc:['Manufacturing',['Floor','cb-fl'],'Hose Bench','MO-1187'],t:'Cut and Crimp, MO-1187',chip:['c-info','In Progress'],scr:'Work order',back:1});
  var t2=take(),pk=[[REELS[0][0],'HSE-08',REELS[0][1],REELS[0][2],t2[0]+' ft'],[REELS[1][0],'HSE-08',REELS[1][1],REELS[1][2],t2[1]+' ft'],['','FT-08J','','F-11','24 ea'],['','FR-08','','F-12','24 ea']];
  if(P)h=vl([['RL-2207 <span class="mut">Oct 14</span>','<span id="w-0">'+t2[0]+' ft</span>','new'],['RL-2241 <span class="mut">Nov 3</span>','<span id="w-1">'+t2[1]+' ft</span>'],['FT-08J, FR-08','24 ea each'],['Output','12 ea HA-08-36','tot']])+act('','<button type="button" class="bt pri" id="b-cp">Complete (12)</button>')+xw([]);
  else h=tl([['Hose','<span id="w-h">'+need(BOM[0])+' ft</span>'],['Fittings','24'],['Ferrules','24'],['Output','12 ea','ok']])+
   tbl({t:'Pick list',sub:'Lots oldest first',g:'70px 64px 60px 50px 1fr',head:['Lot','SKU','Received','Bin','Pick Qty'],rows:pk.map(function(r,i){return [mo(r[0]),mo(r[1]),mo(r[2]),mo(r[3]),'<span class="mono" id="w-'+i+'">'+r[4]+'</span>',{c:i<2?'new':''}];})})+
   act('Reel RL-2207 is used up first, then 14 ft from RL-2241. Cut 12 at 36 in and crimp both ends.','<button type="button" class="bt pri" id="b-cp">Complete (12)</button>')+
   '<div class="two">'+kvc('Work order',[['Work Center','Hose Bench'],['Operator','D. Varga'],['Started','13:20']])+kvc('Output',[['Item','HA-08-36'],['Qty','12 ea'],['Bin','S-04']])+'</div>';}
 else if(k===4){setNav({m:'mfg',bc:['Manufacturing',['Floor','cb-fl'],'MO-1187','Review'],t:'Review before post',chip:['c-warn','Needs Review'],scr:'Review',back:1});
  var t3=take(),cons=[['HSE-08','RL-2207',t3[0]+' ft',t3[0]*BOM[0][4]],['HSE-08','RL-2241',t3[1]+' ft',t3[1]*BOM[0][4]],['FT-08J','','24 ea',need(BOM[1])*BOM[1][4]],['FR-08','','24 ea',need(BOM[2])*BOM[2][4]]];
  if(P)h=vl([['Hose, 2 reels','36 ft'],['Fittings, ferrules','24 ea each'],['Material','<b id="r-t">'+cc(mat())+'</b>','tot'],['Creates LB-60412','12 ea, S-04','ok']])+act('','<button type="button" class="bt pri" id="b-post">Post</button>')+xw([]);
  else h=tl([['Consumed','<span id="r-t">'+cc(mat())+'</span>'],['Hose','36 ft'],['Creates','12 ea','ok'],['Each','<span id="r-e">'+cc(per())+'</span>']])+
   tbl({t:'Labels consumed',sub:'FIFO',g:'64px 76px 56px 1fr',head:['SKU','Lot','Qty','Cost'],rows:cons.map(function(c,i){return [mo(c[0]),mo(c[1]),mo(c[2]),'<span class="mono" id="r-'+i+'">'+cc(c[3])+'</span>'];}).concat([['Total','','','<span class="mono" id="r-tt">'+cc(mat())+'</span>',{c:'tot'}]])})+
   tbl({t:'Labels created',g:'76px 76px 50px 1fr',head:['Label #','SKU','Bin','Qty'],rows:[[mo('LB-60412'),mo('HA-08-36'),mo('S-04'),'<span class="mono" id="r-o">12 ea</span>',{c:'new'}]]})+
   act('Nothing changes in stock until you post.','<button type="button" class="bt pri" id="b-post">Post</button>');}
 else{setNav({m:'mfg',bc:['Manufacturing',['Orders','cb-mo'],'MO-1187'],t:'MO-1187',chip:['c-ok','Completed'],scr:'Manufacturing order',back:1});
  var af=BOM.map(function(b){return b[5]-need(b);});
  if(P)h=vl([['Actual Qty','<b id="d-q">12</b> ea','ok'],['LB-60412','S-04'],['HSE-08','<span id="d-0">'+af[0]+' ft</span> left'],['FT-08J, FR-08','<span id="d-1">'+af[1]+'</span>, <span id="d-2">'+af[2]+'</span> left']])+vl([['SO-20631','Ready to Fulfill','ok']])+xw([]);
  else h=moFacts()+tl([['Actual Qty','<span id="d-q">12</span>','ok'],['Label','LB-60412'],['Bin','S-04'],['Material','<span id="d-m">'+cc(mat())+'</span>']])+
   tbl({t:'Stock after',g:'64px 1fr 70px 70px',head:['SKU','Item','Used','On Hand'],rows:BOM.map(function(b,i){return [mo(b[0]),b[1],mo(need(b)+' '+b[3]),'<span class="mono" id="d-'+i+'">'+af[i]+' '+b[3]+'</span>',{c:'new'}];})})+
   act('12 HA-08-36 are In Stock in S-04, on SO-20631. Next: Fulfill.','','ok')+
   tbl({t:'Work Orders',g:'1fr 90px 80px 76px',head:['Operation','Work Center','Actual','Status'],rows:[['Cut and Crimp','Hose Bench',mo('45 min'),cs('c-ok','Completed')]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'mk',target:function(){return $('b-mk');},prompt:'Make the hose assembly',where:function(){return ph()?'above':'below';},run:function(){S.k=1;render();},
 after:['The order line becomes an MO','MO-1187 makes 12 HA-08-36 for SO-20631. Hose, fittings and ferrules are all In Stock.'],pc:'MO-1187, 12 to make'},
{id:'bom',target:function(){return $('t-bom');},prompt:'Open the BOM',where:'below',run:function(){S.k=2;render();},
 after:['Built from a versioned BOM','BOM v2: 12.30 + 7.70 + 2.30 = $22.30 an assembly, $267.60 for 12.'],pc:'$22.30 each, $267.60 for 12'},
{id:'rel',target:function(){return $('b-rel');},prompt:'Release the MO',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Components picked oldest first','Hose comes from the oldest reel first: 22 + 14 = 36 ft. Then 24 fittings and 24 ferrules.'],pc:'36 ft from 2 reels, oldest first'},
{id:'cp',target:function(){return $('b-cp');},prompt:'Complete the 12 assemblies',where:'above',run:function(){S.k=4;render();},
 after:['Review before it posts','Consumes 147.60 + 92.40 + 27.60 = $267.60. Creates label LB-60412: 12 in S-04.'],pc:'$267.60 used, 12 made'},
{id:'post',target:function(){return $('b-post');},prompt:'Post it',where:'above',run:function(){S.k=5;render();},
 after:['Built, labeled, ready to ship','MO-1187 Completed. Hose 214 ft, fittings 156, ferrules 40 left. SO-20631 can Fulfill.'],pc:'Completed, 12 in S-04'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
