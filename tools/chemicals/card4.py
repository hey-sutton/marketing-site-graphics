"""Chemicals card 4: Purchasing & Container Stock. A week of batches checked against raw materials and empty container
stock, a tote shortage opened, a purchase order raised and the delivery received, inside the app shell.
Start: planning, the field prefilled with Dec 7 to Dec 13 (read only) and no week open. Walkthrough: Open week (three
batches, 3,000 gal, raw balances +700, +150, +225, +60), Containers (+100, +40, +6, -2 totes), open the tote shortage
(3 + 2 + 1 = 6 needed, 4 on hand, 2 short), Raise purchase order (PO-3318, 2 at $285.00 = $570.00), Receive delivery
(2 of 2, 6 on hand, 0 short). Sums in numbers_check.py."""
SUMMARY = 'Purchasing and Container Stock (a week of three batches checked against raw materials and empty cans, pails, drums and totes, a tote shortage opened, a purchase order raised and the delivery received)'
ARIA = 'Interactive product screen: open the week of Dec 7 to Dec 13, check container stock, open the tote shortage, raise purchase order PO-3318, then receive the delivery'
STEPS = 5
STUDIO = dict(lede='A typical purchasing and container stock check, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Batch yield report', 'Container stock alert', 'Lot trace summary', 'Raw material reorder alert'],
              built_on='Batch orders, stock, purchase orders and receipts', change='Adds the report, check or alert you describe')
STORY = [('Planning', 'pro', 'field button', 'top'), ('Week', 'pro', 'tab', 'top left'),
         ('Week', 'pro', 'table row', 'center'), ('Shortage', 'inv', 'primary button', 'bottom right'),
         ('Purchase order', 'pur', 'primary button', 'bottom right')]

CSS = '.shot.ph .pg>.empt{flex:1 1 auto}'

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .seg,.pg .xw';
var BAT=[['MO-2071','Exterior Satin White',1500,'Dec 8','T-4',3],['MO-2074','Interior Eggshell',900,'Dec 9','T-2',2],['MO-2078','All Purpose Primer',600,'Dec 11','T-1',1]];
var RAW=[['Resin',900,1600],['Pigment slurry',630,780],['Extender',405,630],['Additives',240,300]];
var CON=[['Cans','1 gal',180,280],['Pails','5 gal',80,120],['Drums','55 gal',14,20],['Totes','275 gal',6,4]];
var S,WO={1:[['Additives','+60 gal'],['Tanks','T-1, T-2, T-4'],['First batch','Dec 8'],['Last batch','Dec 11']],2:[['Pail stock','120'],['Tote stock','4'],['Cans needed','180'],['Drums needed','14'],['Totes needed','6']],3:[['Supplier','Lakemont Container Co.'],['Last price','$285.00'],['Lead time','3 days'],['First need','Dec 8'],['Item','TT-275'],['Size','275 gal'],['On order','0']],4:[['Raised','Dec 3, 10:20'],['Item','TT-275'],['Site','Main plant'],['Lead time','3 days'],['For week','Dec 7 to Dec 13'],['Status','Sent']],5:[['Received by','T. Nguyen'],['Location','Bay 7'],['Cans','+100'],['Pails','+40'],['Drums','+6'],['Totes','0 short'],['Week','Covered']]};
function gals(){return BAT.reduce(function(a,b){return a+b[2];},0);}
function sg(n){return (n>0?'+':'')+n0(n);}
function oh(i){return CON[i][3]+(i===3&&S.k>4?2:0);}
function bal(i){return oh(i)-CON[i][2];}
function f1(){return fb({lab:'Week',id:'iq',v:'Dec 7 to Dec 13',b:'b-wk',bt:'Open week',done:S.k>0?'Opened':''});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pro',bc:['Production','Planning'],t:'Planning',chip:['c-info','By week'],scr:'Planning'});
  if(P)h=f1()+'<div class="empt"><b>Open a week to check it</b><span>Batches, raw materials and containers.</span></div>'+xw([['Weeks ahead','4'],['Suppliers','6'],['Container sizes','4']]);
  else h=f1()+'<div class="two"><div class="empt"><b>No week open</b><span>Open a week to check its batches against raw materials and containers.</span></div>'+kvc('Each week checks',[['Batches','Scheduled'],['Raw materials','Need and stock'],['Containers','Cans to totes'],['Shortages','Flagged']])+'</div>'+
   tbl({t:'Purchase orders open',sub:'Any week',g:'76px 1fr 1fr 76px',head:['PO','Supplier','Item','Due'],rows:[['PO-3301','Granite Ridge Resins','Binder resin','Dec 10'],['PO-3307','Orrin Bay Pigments','Flatting slurry','Dec 12'],['PO-3312','Lakemont Container Co.','Pails, 5 gal','Dec 15']].map(r4)})+
   tbl({t:'Receipts this week',g:'76px 1fr 1fr 76px',head:['PO','Supplier','Item','Received'],rows:[['PO-3288','Fenwick Additives','Additive pack','Dec 1'],['PO-3290','Orrin Bay Pigments','Flatting slurry','Nov 14'],['PO-3294','Lakemont Container Co.','Cans, 1 gal','Nov 28'],['PO-3296','Granite Ridge Resins','Binder resin','Nov 27']].map(r4)});}
 else if(k<3){var cv=k>1;setNav({m:'pro',bc:['Production',['Planning','cb-pl'],'Dec 7 to Dec 13'],t:'Week of Dec 7',chip:cv?['c-bad','Totes short']:['c-ok','Raw materials covered'],scr:'Week',back:P?1:0});
  var tabs=seg([['Raw materials'],['Containers','t-con']],cv?1:0);
  if(P){if(!cv)h=tabs+vl(BAT.map(function(b){return [b[0],gal(b[2])];}).concat([['Batches','<b id="w-gal">'+gal(gals())+'</b>','tot']]))+xw(RAW.slice(0,3).map(function(x,i){return [x[0],'<span id="rb-'+i+'">'+sg(x[2]-x[1])+' gal</span>'];}));
   else h=tabs+vl(CON.map(function(x,i){return [x[0],'<span id="cb-'+i+'">'+sg(bal(i))+'</span>',i===3?'hot':'',0,i===3?'r-tote':''];}))+xw([['Batches','3'],['Gallons','3,000 gal']]);}
  else{h=tabs+tl([['Batches','<span id="w-n">3</span>'],['Gallons','<span id="w-gal">'+gal(gals())+'</span>'],cv?['Containers short','1 size','bad']:['Raw materials short','0','ok'],['Week','Dec 7 to 13']]);
   if(!cv)h+=tbl({t:'Raw materials for the week',sub:'Need against stock',g:'1fr 90px 90px 90px',head:['Material','Need','On hand','Balance'],rows:RAW.map(function(x,i){return [x[0],mo(gal(x[1])),mo(gal(x[2])),'<span class="mono up" id="rb-'+i+'">'+sg(x[2]-x[1])+' gal</span>',{c:'new'}];})});
   else h+=tbl({t:'Empty containers for the week',sub:'Need against stock',g:'1fr 76px 76px 76px 76px',head:['Container','Size','Need','On hand','Balance'],rows:CON.map(function(x,i){return [x[0],mo(x[1]),mo(x[2]),mo(x[3]),'<span class="mono" id="cb-'+i+'">'+sg(bal(i))+'</span>',i===3?{b:'r-tote',c:'hot new'}:{c:'new'}];})});
   h+=tbl({t:'Batches this week',g:'76px 1fr 84px 70px 50px',head:['Batch','Product','Gallons','Date','Tank'],rows:BAT.map(function(b){return [mo(b[0]),b[1],mo(gal(b[2])),mo(b[3],'mut'),mo(b[4])];}).concat([['Total','',mo(gal(gals())),'','',{c:'tot'}]])})+'<div class="two">'+kvc('Fill lines',[['Line 1','Cans and pails'],['Line 2','Drums and totes']])+kvc('Checked',[['By','Planning view'],['Updated','Dec 3, 09:30']])+'</div>';}}
 else if(k===3){setNav({m:'inv',bc:['Inventory',['Containers','cb-cn'],'Totes'],t:'Totes, 275 gal',chip:['c-bad','2 short'],scr:'Shortage',back:1});
  var tt=[['Needed','<span id="t-need">6</span>'],['On hand','<span id="t-oh">4</span>'],['Short','<span id="t-sh">2</span>','bad'],['On order','0']];
  if(P)h=g2(tt)+act('','<button type="button" class="bt pri" id="b-po">Raise purchase order</button>')+xw(BAT.map(function(b){return [b[0],b[5]+(b[5]>1?' totes':' tote')];}));
  else h=tl(tt)+tbl({t:'Totes needed by batch',sub:'Week of Dec 7',g:'76px 1fr 84px 84px',head:['Batch','Product','Date','Totes'],rows:BAT.map(function(b,i){return [mo(b[0]),b[1],mo(b[3],'mut'),'<span class="mono" id="tn-'+i+'">'+b[5]+'</span>'];}).concat([['Needed','','',mo(6),{c:'tot'}]])})+
   act('Four totes are on hand for six fills. Raise a purchase order for the 2 short.','<button type="button" class="bt pri" id="b-po">Raise purchase order</button>','bad')+
   '<div class="two">'+kvc('Item',[['Item','TT-275, tote 275 gal'],['Supplier','Lakemont Container Co.'],['Last price','$285.00']])+kvc('Lead time',[['Usual','3 days'],['First need','Dec 8']])+'</div>';}
 else if(k===4){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-3318'],t:'Purchase order PO-3318',chip:['c-warn','Sent'],scr:'Purchase order',back:1});
  if(P)h=vl([['PO-3318','Lakemont','tot'],['Totes, 275 gal','2 at $285.00'],['Total','<b id="po-tot">'+cc(57000)+'</b>']])+act('','<button type="button" class="bt pri" id="b-rcv">Receive delivery</button>')+xw([['Due','Dec 7'],['Dock','Dock 2'],['For','MO-2071']]);
  else h=tl([['Supplier','Lakemont'],['Quantity','<span id="po-q">2 totes</span>'],['Price','$285.00'],['Total','<span id="po-tot">'+cc(57000)+'</span>','hl']])+
   tbl({t:'PO-3318 lines',sub:'Lakemont Container Co.',g:'1fr 76px 60px 84px 84px',head:['Item','Number','Qty','Price','Amount'],rows:[['Tote, 275 gal',mo('TT-275'),mo(2),mo(cc(28500)),mo(cc(57000)),{c:'new'}],['Total','','','',mo(cc(57000)),{c:'tot'}]]})+
   act('The delivery for PO-3318 is at Dock 2.','<button type="button" class="bt pri" id="b-rcv">Receive delivery</button>')+
   '<div class="two">'+kvc('Order',[['Raised','Dec 3, 10:20'],['Due','Dec 7'],['For','Week of Dec 7']])+kvc('Ship to',[['Site','Main plant'],['Dock','Dock 2']])+'</div>'+tbl({t:'Other open purchase orders',g:'76px 1fr 1fr 76px',rows:[['PO-3301','Granite Ridge Resins','Binder resin','Dec 10'],['PO-3312','Lakemont Container Co.','Pails, 5 gal','Dec 15']].map(r4)});}
 else{setNav({m:'inv',bc:['Inventory',['Receiving','cb-rc'],'PO-3318'],t:'Receipt for PO-3318',chip:['c-ok','Received'],scr:'Receiving',back:1});
  var rt=[['Received','<span id="rc-q">2 of 2</span>'],['Totes on hand','<span id="rc-oh">'+oh(3)+'</span>'],['Needed','6'],['Short','<span id="rc-sh">'+Math.max(0,-bal(3))+'</span>','ok']];
  if(P)h=g2(rt)+vl([['Totes balance','<b>'+n0(bal(3))+'</b>','ok']])+xw([['PO-3318','Closed'],['Dock','Dock 2'],['Received','Dec 7, 08:15']]);
  else h=tl(rt)+tbl({t:'Empty containers for the week',sub:'After the receipt',g:'1fr 76px 76px 76px 76px',head:['Container','Size','Need','On hand','Balance'],rows:CON.map(function(x,i){return [x[0],mo(x[1]),mo(x[2]),mo(oh(i)),mo(sg(bal(i))),{c:i===3?'ok new':''}];})})+
   act('Every batch in the week of Dec 7 has its raw materials and containers.','','ok')+
   '<div class="two">'+kvc('Receipt',[['PO','PO-3318'],['Received by','T. Nguyen'],['Date','Dec 7, 08:15']])+kvc('Location',[['Totes','Bay 7'],['Status','Closed']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'wk',target:function(){return $('b-wk');},prompt:'Open the week of Dec 7',where:'below',run:function(){S.k=1;render();},
 after:['Open a week of batches','Three batches, 3,000 gal. Raw materials cover it: resin +700, slurry +150, extender +225, additives +60 gal.'],pc:'Week opened'},
{id:'con',target:function(){return $('t-con');},prompt:'Check containers',where:'below',run:function(){S.k=2;render();},
 after:['Containers checked too','Cans +100, pails +40, drums +6, totes -2. Totes are short.'],pc:'Totes short'},
{id:'tote',target:function(){return $('r-tote');},prompt:'Open the tote shortage',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The shortage by batch','3 + 2 + 1 = 6 totes needed, 4 on hand, 2 short.'],pc:'2 totes short'},
{id:'po',target:function(){return $('b-po');},prompt:'Raise a purchase order',where:'above',run:function(){S.k=4;render();},
 after:['Raise the purchase order','PO-3318: 2 totes at $285.00, $570.00, due Dec 7.'],pc:'PO raised'},
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive the delivery',where:'above',run:function(){S.k=5;render();},
 after:['Receive it into stock','2 of 2 received. 6 totes on hand, 0 short.'],pc:'Delivery received'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
