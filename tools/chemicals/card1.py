"""Chemicals card 1: Tank Batches & Packaging Runs. A batch order with its BOM, completed with backflush and an automatic
lot number, the lot record, a separate packaging order that fills the lot into containers, and stock by container size,
inside the app shell.
Start: batch orders, the field prefilled with MO-2041 (read only) and no order open. Walkthrough: Open order (1,500 gal
Exterior Satin White, tank T-4, formula v3), Complete batch (water 450, resin 420, slurry 330, extender 180, additives
120 = 1,500 gal deducted; stock 2,550, 1,580, 570, 420, 280; lot ESW-1202A assigned), open the lot, Fill into containers
(175 + 500 + 550 + 275 = 1,500 gal), Stock by size (235 cans, 140 pails, 16 drums, 3 totes). Sums in numbers_check.py."""
SUMMARY = 'Tank Batches and Packaging Runs (a 1,500 gal batch order completed with its BOM deducted and a lot assigned, the lot filled into cans, pails, drums and totes on its own packaging order, and stock shown by container size)'
ARIA = 'Interactive product screen: open batch order MO-2041, complete the batch, open lot ESW-1202A, fill it into containers, then show stock by container size'
STEPS = 5
STUDIO = dict(lede='A typical batch and packaging run, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Batch yield report', 'Container stock alert', 'Lot trace summary', 'Raw material reorder alert'],
              built_on='Batch orders, BOMs, lots and containers', change='Adds the report, check or alert you describe')
STORY = [('Batch orders', 'pro', 'field button', 'top'), ('Batch order', 'pro', 'header button', 'top right'),
         ('Batch order', 'pro', 'table row', 'center'), ('Lot', 'inv', 'primary button', 'bottom right'),
         ('Packaging run', 'pro', 'tab', 'top left')]

CSS = '.shot.ph .pg>.empt{flex:1 1 auto}'

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .seg,.pg .cbn,.pg .xw';
var LINES=[['Water','City water',450,3000],['Resin','Binder resin BR-40',420,2000],['Pigment slurry','White slurry WS-12',330,900],['Extender','Extender EX-30',180,600],['Additives','Additive pack AD-7',120,400]];
var FILL=[['Cans','1 gal',1,175,60],['Pails','5 gal',5,100,40],['Drums','55 gal',55,10,6],['Totes','275 gal',275,1,2]];
var S,WO={1:[['Started','Dec 2, 07:10'],['Operator','L. Ortiz'],['Water','450 gal'],['Resin','420 gal'],['Pigment slurry','330 gal']],2:[['Extender left','420 gal'],['Completed','Dec 2, 11:40'],['Lot number','Automatic'],['Packaging order','PK-2041'],['Formula','v3']],3:[['Raw lots','4'],['Binder resin','BR-7704'],['White slurry','WS-1188'],['Extender','EX-5091'],['Additive pack','AD-0902']],4:[['Filled','<b id="f-tot">'+gal(1500)+'</b>'],['Containers','286'],['Line','Fill line 2'],['Done','Dec 2, 15:20'],['Labels printed','286'],['Batch','MO-2041']],5:[['Before the run','108'],['Totes bay','Bay 7'],['Cans before','60'],['Pails before','40'],['Drums before','6']]};
function used(){return LINES.reduce(function(a,x){return a+x[2];},0);}
function filled(){return FILL.reduce(function(a,x){return a+x[2]*x[3];},0);}
function f1(){return fb({lab:'Batch order',id:'iq',v:'MO-2041',b:'b-open',bt:'Open order',done:S.k>0?'Opened':''});}
function bom(){var k=S.k;return tbl({t:'BOM, formula v3',sub:k>1?'Deducted on completion':'Deducts when the batch is completed',g:'92px 1fr 84px 92px',head:['Line','Item',k>1?'Used':'Needed',k>1?'Stock after':'In stock'],
 rows:LINES.map(function(x,i){return [x[0],'<span class="mut">'+x[1]+'</span>','<span class="mono"'+(k>1?' id="u-'+i+'"':'')+'>'+gal(x[2])+'</span>','<span class="mono'+(k>1?' up':'')+'"'+(k>1?' id="s-'+i+'"':'')+'>'+gal(k>1?x[3]-x[2]:x[3])+'</span>',{c:k>1?'new':''}];})
  .concat([['Batch','<span class="mut">Exterior Satin White</span>','<span class="mono" id="u-tot">'+gal(used())+'</span>','',{c:'tot'}]])});}
function others(){return tbl({t:'Batch orders this week',sub:'Tanks T-1 to T-5',g:'70px 1fr 74px 50px 76px',head:['Order','Product','Batch','Tank','Status'],
 rows:[['MO-2038','Interior Eggshell','900 gal','T-2','<span class="ch c-ok">Completed</span>'],['MO-2039','All Purpose Primer','600 gal','T-1','<span class="ch c-ok">Completed</span>'],['MO-2043','Interior Flat White','1,200 gal','T-3','<span class="ch c-warn">Released</span>'],['MO-2046','Exterior Satin Gray','800 gal','T-5','<span class="ch c-idle">Scheduled</span>'],['MO-2049','Porch and Floor Gray','700 gal','T-2','<span class="ch c-idle">Scheduled</span>']].map(function(r){r[0]=mo(r[0]);r[2]=mo(r[2]);r[3]=mo(r[3]);return r;})});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pro',bc:['Production','Batch orders'],t:'Batch orders',chip:['c-info','6 open'],scr:'Batch orders'});
  if(P)h=f1()+'<div class="empt"><b>Open an order to see its batch</b><span>BOM, tank and formula.</span></div>'+xw([['Open orders','6'],['Tanks','T-1 to T-5'],['Packaging orders','3 waiting']]);
  else h=f1()+'<div class="two"><div class="empt"><b>No batch order open</b><span>Open an order to see its BOM, tank and formula.</span></div>'+kvc('Tanks today',[['T-1','Cleaning'],['T-2','Free'],['T-3','In use'],['T-4','Free'],['T-5','Free']])+'</div>'+others()+tbl({t:'Packaging orders waiting',g:'70px 1fr 74px 50px 76px',rows:[[mo('PK-2043'),'Interior Flat White',mo('1,200 gal'),mo('T-3'),'<span class="ch c-idle">After batch</span>'],[mo('PK-2046'),'Exterior Satin Gray',mo('800 gal'),mo('T-5'),'<span class="ch c-idle">After batch</span>']]});}
 else if(k<3){var done=k>1;setNav({m:'pro',bc:['Production',['Batch orders','cb-bo'],'MO-2041'],t:'Batch order MO-2041',chip:done?['c-ok','Completed']:['c-warn','Released'],scr:'Batch order',back:P?1:0,
   pa:P?'':(done?'<span class="ch c-ok">Lot ESW-1202A</span>':'<button type="button" class="bt pri" id="b-cmp">Complete batch</button>')});
  if(P){h=vl([['Exterior Satin White','<b id="t-bat">'+gal(1500)+'</b>','tot'],['Tank','T-4'],['Formula','v3']]);
   if(!done)h+='<button type="button" class="cbn" id="b-cmp">Complete batch</button>'+xw([['BOM lines','5'],['Packaging order','PK-2041'],['Lot','On completion']]);
   else h=vl([['Deducted','<b id="u-tot">'+gal(used())+'</b>','tot'],['Resin left','1,580 gal'],['Additives left','280 gal'],['Lot ESW-1202A','Open','',0,'r-lot']])+xw([['Water left','2,550 gal'],['Slurry left','570 gal'],['Tank','T-4']]);}
  else{h=tl([['Batch','<span id="t-bat">'+gal(1500)+'</span>'],['Tank','T-4'],['Formula','ESW v3'],['Lot',done?'ESW-1202A':'On completion',done?'hl':'','t-lot']])+bom();
   h+=done?tbl({t:'Lot assigned',sub:'Numbered automatically',g:'96px 1fr 84px 92px',rows:[[mo('ESW-1202A'),'Exterior Satin White, in tank T-4',mo(gal(1500)),'<span class="ch c-info">Open lot</span>',{b:'r-lot',c:'new'}]]})
    :'<div class="two">'+kvc('Order',[['Product','Exterior Satin White'],['Started','Dec 2, 07:10'],['Operator','L. Ortiz']])+kvc('Packaging order PK-2041',[['Fills','After the batch'],['Containers','4 sizes'],['Status','Waiting']])+'</div>';
   h+=tbl({t:'Tank T-4',sub:'Recent batches',g:'96px 1fr 84px 92px',rows:[['MO-2033','Exterior Satin White','1,500 gal','Nov 25'],['MO-2027','Exterior Satin Gray','800 gal','Nov 18'],['MO-2019','Exterior Satin White','1,500 gal','Nov 11']].map(function(x){var r=r4(x);r[2]=mo(x[2]);return r;})});}}
 else if(k===3){setNav({m:'inv',bc:['Inventory',['Lots','cb-lots'],'ESW-1202A'],t:'Lot ESW-1202A',chip:['c-ok','Released'],scr:'Lot',back:1});
  if(P)h=g2([['Made',gal(1500)],['In tank','T-4'],['Batch','MO-2041'],['Formula','v3'],['Filled','0 gal'],['Made on','Dec 2']])+act('','<button type="button" class="bt pri" id="b-fill">Fill into containers</button>')+xw([['Made','Dec 2'],['Packaging order','PK-2041'],['Product','Exterior Satin White']]);
  else h=tl([['Made',gal(1500)],['Filled','0 gal'],['In tank',gal(1500),'hl'],['Tank','T-4']])+'<div class="two">'+kvc('Lot record',[['Product','Exterior Satin White'],['Batch','MO-2041'],['Formula','v3'],['Made','Dec 2, 11:40']])+
   kvc('Raw material lots',[['Binder resin','BR-7704'],['White slurry','WS-1188'],['Extender','EX-5091'],['Additive pack','AD-0902']])+'</div>'+
   act('Fill the lot into cans, pails, drums and totes on packaging order PK-2041.','<button type="button" class="bt pri" id="b-fill">Fill into containers</button>')+
   tbl({t:'Lots in tanks',g:'96px 1fr 84px 92px',rows:[[mo('IEG-1201B'),'Interior Eggshell',mo('900 gal'),mo('T-2')],[mo('APP-1130A'),'All Purpose Primer',mo('600 gal'),mo('T-1')],[mo('IFW-1202B'),'Interior Flat White',mo('1,200 gal'),mo('T-3')]]})+tbl({t:'Packaging orders waiting',g:'96px 1fr 84px 92px',rows:[[mo('PK-2043'),'Interior Flat White',mo('1,200 gal'),mo('T-3')],[mo('PK-2046'),'Exterior Satin Gray',mo('800 gal'),mo('T-5')]]});}
 else{var stk=k>4;setNav(stk?{m:'inv',bc:['Inventory','Stock','Exterior Satin White'],t:'Exterior Satin White',chip:['c-info','Stock by size'],scr:'Stock',back:1}:{m:'pro',bc:['Production',['Packaging','cb-pk'],'PK-2041'],t:'Packaging order PK-2041',chip:['c-ok','Filled'],scr:'Packaging run',back:1});
  var sg=seg([['Fill'],['Stock by size','t-stk']],stk?1:0);
  if(P){if(!stk)h=sg+vl(FILL.map(function(x,i){return [x[3]+' '+(x[3]>1?x[0]:x[0].slice(0,-1)).toLowerCase(),'<span id="f-'+i+'">'+gal(x[2]*x[3])+'</span>'];}));
   else h=sg+g2(FILL.map(function(x,i){return [x[0],'<span id="s-'+i+'">'+n0(x[3]+x[4])+'</span>'];}))+vl([['Containers on hand','394','tot']])+xw([['Lot','ESW-1202A'],['Filled today','1,500 gal'],['Location','Warehouse A']]);}
  else if(!stk)h=sg+tl([['Lot','ESW-1202A'],['Filled','<span id="f-tot">'+gal(filled())+'</span>','ok'],['Left in tank','0 gal'],['Containers','286']])+
   tbl({t:'Fill from lot ESW-1202A',sub:'Packaging order PK-2041',g:'1fr 70px 70px 96px',head:['Container','Size','Count','Gallons'],rows:FILL.map(function(x,i){return [x[0],mo(x[1]),mo(x[3]),'<span class="mono" id="f-'+i+'">'+gal(x[2]*x[3])+'</span>',{c:'new'}];}).concat([['Total','',mo('286'),mo(gal(filled())),{c:'tot'}]])})+
   '<div class="two">'+kvc('Packaging order',[['Batch','MO-2041'],['Line','Fill line 2'],['Done','Dec 2, 15:20']])+kvc('Labels',[['Printed','286'],['Lot on label','ESW-1202A']])+'</div>';
  else h=sg+tl(FILL.map(function(x,i){return [x[0],'<span id="s-'+i+'">'+n0(x[3]+x[4])+'</span>'];}))+
   tbl({t:'Stock by container size',sub:'Exterior Satin White',g:'1fr 76px 76px 96px',head:['Container','Before','Filled','On hand'],rows:FILL.map(function(x){return [x[0]+', '+x[1],mo(x[4]),'<span class="mono">+'+x[3]+'</span>','<span class="mono up">'+n0(x[3]+x[4])+'</span>',{c:'new'}];})})+
   '<div class="two">'+kvc('Lots on hand',[['ESW-1202A','1,500 gal'],['ESW-1118B','535 gal']])+kvc('Location',[['Warehouse A','Row 3'],['Totes','Bay 7']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('b-open');},prompt:'Open batch order MO-2041',where:'below',run:function(){S.k=1;render();},
 after:['Open a batch order','MO-2041: 1,500 gal of Exterior Satin White in tank T-4, made to formula v3.'],pc:'Batch order opened'},
{id:'cmp',target:function(){return $('b-cmp');},prompt:'Complete the batch',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Complete it and the BOM deducts','Water 450, resin 420, slurry 330, extender 180 and additives 120: 1,500 gal deducted, lot ESW-1202A assigned.'],pc:'Batch completed'},
{id:'lot',target:function(){return $('r-lot');},prompt:'Open lot ESW-1202A',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The lot it made','ESW-1202A: 1,500 gal in tank T-4, with the raw material lots that went in.'],pc:'Lot opened'},
{id:'fill',target:function(){return $('b-fill');},prompt:'Fill into containers',where:'above',run:function(){S.k=4;render();},
 after:['Fill it into containers','175 cans, 100 pails, 10 drums and 1 tote: 175 + 500 + 550 + 275 = 1,500 gal.'],pc:'Lot filled'},
{id:'stk',target:function(){return $('t-stk');},prompt:'Show stock by size',where:'below',run:function(){S.k=5;render();},
 after:['Stock by container size','Exterior Satin White on hand: 235 cans, 140 pails, 16 drums and 3 totes.'],pc:'Stock by size'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
