"""Lumber distributors card 4: A deck package made from yard stock. A sales order for a Make and Sell package item with a
BOM, the planning screen with every component in stock, a manufacturing order whose pick list takes yard labels oldest
first, output logged as a new label, and the order line back In Stock, inside the app shell. No cutting.
Start: Production, Planning, the order field prefilled with SO-21488 (read only). Walkthrough: Check Stock (DP-1216 2 ea,
No Stock; components 26, 8, 68, 52 and 8 needed, all available), Make (MO-3307 Not Started, 6 picks oldest first, deck
boards 40 + 28 = 68 pcs from two labels), Pick All (6) (In Progress, rolled up cost 127.40 + 53.00 + 387.60 + 24.70 +
86.00 = $678.70 a package, 2 x 678.70 = $1,357.40), Complete (label LB-40250, 2 ea in Staging S1, MO Completed), SO-21488
(line In Stock). Sums in numbers_check.py."""
SUMMARY = 'A deck package made from yard stock (a package item with a BOM, a manufacturing order that picks yard labels oldest first, and output booked as its own label for the sales order)'
ARIA = 'Interactive product screen: check stock for sales order SO-21488 for two deck packages, make them on manufacturing order MO-3307, pick the six yard labels oldest first, complete the order with a new package label, then open the sales order'
STEPS = 5
STUDIO = dict(lede='A typical package build from yard stock, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Package pick sheet', 'Short component alert', 'Packages due this week', 'Package cost report'],
              built_on='Items, BOMs, manufacturing orders and labels', change='Adds the sheet, alert or report you describe')
STORY = [('Planning', 'pro', 'field button', 'top'), ('Planning', 'pro', 'row button', 'center right'),
         ('Manufacturing order', 'pro', 'primary button', 'bottom right'), ('Log output', 'pro', 'primary button', 'bottom right'),
         ('Manufacturing order', 'pro', 'link', 'top right')]

CSS = (
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.stepr{display:flex;gap:6px;align-items:center;font-size:9.6px;color:#71717A;white-space:nowrap}.stepr b{color:#18181B;font-weight:600}'
 '.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw';
var Q=2;
var BOM=[['DL-2616','2x6 x 16 ft',13,'pcs',980,352],['DL-21012','2x10 x 12 ft',4,'pcs',1325,48],['DB-5612','Deck board, 5/4 x 6 in x 12 ft',34,'pcs',1140,160],['JH-26','Joist hanger, 2x6',26,'ea',95,200],['SC-3','Deck screws, 3 in, 5 lb box',4,'ea',2150,36]];
var PK=[['LB-39990','DL-2616',26,96,'Bay C1','Nov 24'],['LB-40102','DL-21012',8,48,'Bay B2','Dec 1'],['LB-39952','DB-5612',40,40,'Bay D1','Nov 14'],['LB-40118','DB-5612',28,120,'Bay D1','Dec 2'],['LB-40077','JH-26',52,200,'Shelf H3','Nov 30'],['LB-40050','SC-3',8,36,'Shelf H4','Nov 28']];
var S,WO={0:[['Orders waiting','3'],['Package items','4'],['Short components','0'],['Due this week','2'],['Planner','M. Sato'],['Yard','Main yard'],['Staging bin','Staging S1'],['Packages built in Dec','5']],
1:[['Customer','Juniper Lane Homes'],['Ship By','Dec 12'],['BOM','DP-1216, v2'],['Components','5, all In Stock'],['Planner','M. Sato'],['Yard','Main yard'],['Output bin','Staging S1'],['Sales rep','T. Lindqvist']],
2:[['Planned','2 ea'],['Picks','6, oldest first'],['Deck boards','40 + 28 pcs'],['Sales order','SO-21488'],['BOM','v2, default'],['Due','Dec 11'],['Output bin','Staging S1'],['Planner','M. Sato']],
3:[['Picked','6 of 6'],['Cost a package','$678.70'],['Output','2 ea'],['Bin','Staging S1'],['Sales order','SO-21488'],['Operator','R. Vance'],['Started','Dec 9, 07:40'],['BOM','v2, default']],
4:[['Actual Qty','2 ea'],['Label','LB-40250'],['Bin','Staging S1'],['Cost','$1,357.40'],['Sales order','SO-21488'],['Completed by','R. Vance'],['Completed','Dec 9, 10:05'],['Planner','M. Sato']],
5:[['Label','LB-40250'],['Bin','Staging S1'],['Ship By','Dec 12'],['Customer','Juniper Lane Homes'],['Customer PO #','JLH-0912'],['From MO','MO-3307'],['Sales rep','T. Lindqvist'],['Next','Fulfill']]};
(function(){var x=[['Company','Tamarack Flats Lumber'],['Updated','Dec 9, 10:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function need(b){return b[2]*Q;}
function roll(){return BOM.reduce(function(a,b){return a+b[2]*b[4];},0);}
function f1(){return fb({lab:'Sales order',id:'iq',v:'SO-21488',b:'b-pl',bt:'Check Stock',done:S.k>0?'Checked':''});}
function pkRows(done){return PK.map(function(p,i){return [mo(p[0]),mo(p[1]),p[4],mo(p[5]),'<span class="mono" id="pk-'+i+'">'+p[2]+' '+(p[1]==='JH-26'||p[1]==='SC-3'?'ea':'pcs')+'</span>',done?'<span class="mut">Picked</span>':'<span class="mut">'+p[3]+' on label</span>',{c:done?'new':''}];});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pro',bc:['Production','Planning'],t:'Planning',chip:null,scr:'Planning'});
  if(P)h=f1()+vl([['SO-21491 <span class="mut">DP-0810</span>','Dec 15'],['SO-21495 <span class="mut">DP-1012</span>','Dec 18']])+xw([]);
  else h=f1()+tl([['Orders waiting','3'],['Package items','4'],['MOs in progress','1'],['Due this week','2']])+
   tbl({t:'Other orders with package lines',g:'70px 1fr 70px 60px 70px',head:['Order','Customer','Item','Qty','Ship By'],rows:[[mo('SO-21491'),'Fernhill Remodeling',mo('DP-0810'),mo('1 ea'),mo('Dec 15')],[mo('SO-21495'),'Bramble Creek Homes',mo('DP-1012'),mo('3 ea'),mo('Dec 18')]]})+
   tbl({t:'Manufacturing orders',g:'70px 1fr 60px 110px',head:['MO','Item','Qty','Status'],rows:[[mo('MO-3301'),'DP-0810, Deck package, 8 x 10 ft',mo('1 ea'),cs('c-info','In Progress')],[mo('MO-3296'),'DP-1012, Deck package, 10 x 12 ft',mo('2 ea'),cs('c-ok','Completed')],[mo('MO-3290'),'DP-0810, Deck package, 8 x 10 ft',mo('1 ea'),cs('c-ok','Completed')],[mo('MO-3284'),'DP-1216, Deck package, 12 x 16 ft',mo('1 ea'),cs('c-ok','Completed')]]})+
   kvc('How a package is made',[['Package item','Make and Sell, with a BOM'],['Components','Picked from yard labels, oldest first'],['Output','A new label in a staging bin']]);}
 else if(k===1){setNav({m:'pro',bc:['Production',['Planning','cb-pl'],'SO-21488'],t:'SO-21488 in Planning',chip:null,scr:'Planning',back:1});
  if(P)h=vl([['DP-1216 <span class="mut">2 ea</span>',cs('c-bad','No Stock')+'<button type="button" class="bt" id="b-mk">Make</button>','hot']].concat(BOM.map(function(b,i){return [b[0],'<span id="n-'+i+'">'+need(b)+'</span> of '+b[5]+' '+b[3]];})))+xw([]);
  else h='<div class="fs">'+[['Customer','Juniper Lane Homes'],['Ship By','Dec 12'],['Customer PO #','JLH-0912'],['BOM','DP-1216, v2 (default)']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tbl({t:'Order lines',g:'66px 1fr 50px 60px 80px 70px',head:['SKU','Item','Qty','On Hand','Stock',''],rows:[[mo('DP-1216'),'Deck package, 12 x 16 ft',mo('2 ea'),mo('0 ea'),cs('c-bad','No Stock'),'<button type="button" class="bt" id="b-mk">Make</button>',{c:'hot'}]]})+
   tbl({t:'Components for 2 packages',sub:'From the BOM, in each item’s stock unit',g:'66px 1fr 56px 60px 70px 70px',head:['SKU','Item','Per Pkg','Need','Available','Stock'],rows:BOM.map(function(b,i){return [mo(b[0]),b[1],mo(b[2]+' '+b[3]),'<span class="mono" id="n-'+i+'">'+need(b)+' '+b[3]+'</span>',mo(b[5]+' '+b[3]),cs('c-ok','In Stock')];})})+
   act('Nothing to buy: every component is in the yard. Make the 2 packages from stock.','');}
 else if(k===3){setNav({m:'pro',bc:['Production',['Manufacturing orders','cb-mo'],'MO-3307','Output'],t:'MO-3307 output',chip:['c-info','In Progress'],scr:'Log output',back:1});
  var tt=[['Picked','<span id="o-pk">6 of 6</span>','ok'],['Output','<span id="o-q">2 ea</span>','hl'],['Cost a package','<span id="o-c1">'+cc(roll())+'</span>'],['Cost','<span id="o-c">'+cc(roll()*Q)+'</span>']];
  if(P)h=g2(tt)+vl([['DP-1216','2 ea to Staging S1'],['Label','On complete']])+act('','<button type="button" class="bt pri" id="b-cp">Complete</button>')+xw([]);
  else h=tl(tt)+kvc('Output',[['Item','DP-1216, Deck package, 12 x 16 ft'],['Quantity','2 ea'],['Bin','Staging S1'],['Label #','Assigned on complete']])+
   tbl({t:'Consumed',sub:'Review before complete',g:'66px 1fr 60px 70px 80px',head:['SKU','Item','Qty','Cost','Amount'],rows:BOM.map(function(b,i){return [mo(b[0]),b[1],mo(need(b)+' '+b[3]),mo(cc(b[4])),'<span class="mono" id="c-'+i+'">'+cc(need(b)*b[4])+'</span>'];}).concat([['Total','','','','<span class="mono" id="c-t">'+cc(roll()*Q)+'</span>',{c:'tot'}]])})+
   act('6 labels picked oldest first. Complete books the 2 packages as one new label.','<button type="button" class="bt pri" id="b-cp">Complete</button>');}
 else if(k===5){setNav({m:'sal',bc:['Sales',['Orders','cb-or'],'SO-21488'],t:'SO-21488',chip:['c-warn','Unfulfilled'],scr:'Sales order',back:1});
  if(P)h=vl([['DP-1216 <span class="mut">2 ea</span>',cs('c-ok','In Stock'),'ok'],['Label','LB-40250'],['Bin','Staging S1']])+xw([]);
  else h='<div class="fs">'+[['Customer','Juniper Lane Homes'],['Ship To','77 Orchard Bend Rd'],['Ship By','Dec 12'],['Customer PO #','JLH-0912']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tbl({t:'Lines',sub:'<span class="stepr"><b>1 Pick</b> › 2 Pack and Ship › 3 Shipment</span>',g:'66px 1fr 50px 74px 70px 80px',head:['SKU','Item','Qty','Label #','Bin','Stock'],rows:[[mo('DP-1216'),'Deck package, 12 x 16 ft',mo('2 ea'),'<span class="mono" id="s-lb">LB-40250</span>','Staging S1',cs('c-ok','In Stock'),{c:'new ok'}]]})+
   act('The packages are on label LB-40250 in Staging S1, ready to pick, pack and ship.','','ok')+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 5'),'Order entered',mo('T. Lindqvist','mut')],[mo('Dec 9'),'MO-3307 made 2 ea, label LB-40250',mo('R. Vance','mut'),{c:'new'}]]});}
 else{var done=k>3;setNav({m:'pro',bc:['Production',['Manufacturing orders','cb-mo'],'MO-3307'],t:'MO-3307',chip:done?['c-ok','Completed']:['c-idle','Not Started'],scr:'Manufacturing order',back:1,pa:done&&!P?'<button type="button" class="lk" id="l-so">SO-21488</button>':''});
  var tt=[['Qty Planned','2 ea'],['Actual Qty','<span id="m-aq">'+(done?'2 ea':'0 ea')+'</span>',done?'ok':''],['Picks','<span id="m-pk">'+(done?'6 of 6':'0 of 6')+'</span>'],['Sales order','SO-21488']];
  if(P){h=done?vl([['Output label','<b id="m-lb">LB-40250</b>','ok'],['DP-1216','2 ea, Staging S1'],['Cost','$1,357.40']])+act('','<button type="button" class="lk" id="l-so">SO-21488</button>'):vl(PK.slice(0,4).map(function(p,i){return [p[0]+' <span class="mut">'+p[1]+'</span>','<span id="pk-'+i+'">'+p[2]+'</span> '+(i<4?'pcs':'ea')];}))+act('','<button type="button" class="bt pri" id="b-pa">Pick All (6)</button>');h+=xw([]);}
  else{h='<div class="fs">'+[['Item','DP-1216, Deck package, 12 x 16 ft'],['BOM','v2 (default)'],['Due','Dec 11'],['Sales order','SO-21488']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt);
   if(done)h+=tbl({t:'Output',g:'74px 1fr 60px 80px 90px',head:['Label #','Item','Qty','Bin','Cost'],rows:[['<span class="mono" id="m-lb">LB-40250</span>','DP-1216, Deck package, 12 x 16 ft',mo('2 ea'),'Staging S1',mo(cc(roll()*Q)),{c:'new ok'}]]})+
    tbl({t:'Picked',sub:'Oldest label first',g:'70px 64px 60px 54px 60px 1fr',head:['Label #','SKU','Bin','Received','Qty',''],rows:pkRows(true)})+act('2 deck packages on one label, cost $1,357.40. The components left the yard labels they were picked from.','','ok');
   else h+=tbl({t:'Pick list',sub:'Prefilled, oldest label first',g:'70px 64px 60px 54px 60px 1fr',head:['Label #','SKU','Bin','Received','Pick Qty',''],rows:pkRows(false)})+
    act('Deck boards take the last 40 pcs of LB-39952 before 28 pcs of LB-40118.','<button type="button" class="bt pri" id="b-pa">Pick All (6)</button>');}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'pl',target:function(){return $('b-pl');},prompt:'Check the order stock',where:'below',run:function(){S.k=1;render();},
 after:['One package, five yard items','SO-21488 needs 2 deck packages and has none. Every BOM component is In Stock in the yard.'],pc:'2 packages, parts in stock'},
{id:'mk',target:function(){return $('b-mk');},prompt:'Make the packages',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['A manufacturing order from the BOM','MO-3307 for 2 packages. 6 picks, oldest label first: deck boards are 40 + 28 = 68 pcs.'],pc:'MO-3307, 6 picks oldest first'},
{id:'pa',target:function(){return $('b-pa');},prompt:'Pick from the yard',where:'above',run:function(){S.k=3;render();},
 after:['Picked from yard stock','Cost a package 127.40 + 53.00 + 387.60 + 24.70 + 86.00 = $678.70, $1,357.40 for 2.'],pc:'6 of 6 picked, $1,357.40'},
{id:'cp',target:function(){return $('b-cp');},prompt:'Complete the order',where:'above',run:function(){S.k=4;render();},
 after:['The packages get their own label','MO-3307 is Completed: 2 ea of DP-1216 on label LB-40250 in Staging S1.'],pc:'LB-40250, 2 packages'},
{id:'so',target:function(){return $('l-so');},prompt:'Open the sales order',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Ready to ship','The SO-21488 line is In Stock on LB-40250, ready to pick, pack and ship.'],pc:'SO-21488 line In Stock'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
