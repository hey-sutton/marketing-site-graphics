"""Field service card 1: Restock a truck from the warehouse. A transfer order from the warehouse bins to the bin Truck 4:
the first bin is scanned and its line picked, the rest are picked in bin order, the stock change is reviewed before it
posts, the order is received at the truck, then the truck's own stock list shows the new counts, inside the app shell.
Every truck is a bin under the one warehouse address, Main shop.
Start: Inventory, Transfer orders, Draft tab. Walkthrough: Open TO-1182, Scan bin A-07 (CAP-4545, 6 ea, 1 of 5 lines),
Pick All (4) (5 of 5 lines, 6 + 4 + 3 + 12 = 25 ea and 50 ft), Review tab (warehouse down, Truck 4 up per line), Transfer
5 Lines (Received at Truck 4), Truck 4 (8 items, the 5 restocked rows at 7, 4, 4, 16 and 75 ft). Sums in numbers_check.py."""
SUMMARY = 'Restock a truck from the warehouse (a transfer order from the warehouse bins to the bin Truck 4, scanned bin by bin, reviewed before it posts, received at the truck, then the truck stock list)'
ARIA = 'Interactive product screen: open the transfer order for Truck 4, scan the first bin, pick the other four lines, review what leaves the warehouse and lands on the truck, transfer it, then open the Truck 4 stock list'
STEPS = 6
STUDIO = dict(lede='A typical truck restock, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Restock list by truck', 'Photo of the loaded bin', 'Tech sign off on transfer', 'Restock report by week'],
              built_on='Transfer orders, bins and items', change='Adds the list, field or report you describe')
STORY = [('Transfer orders', 'inv', 'row button', 'center'), ('Transfer order', 'inv', 'field button', 'top'),
         ('Transfer order', 'inv', 'table button', 'center right'), ('Transfer order', 'inv', 'tab', 'top left'),
         ('Review', 'inv', 'primary button', 'bottom right'), ('Received', 'inv', 'link', 'top right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.ct .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}.arw{color:#A1A1AA;margin:0 3px}.dn{color:#B91C1C}.upn{color:#166534}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg';
var L=[['CAP-4545','Run capacitor, 45/5 MFD','A-07',6,'ea',38,1],['CON-30','Contactor, 30 A, 1 pole','A-09',4,'ea',22,0],['IGN-HS','Hot surface igniter','B-02',3,'ea',15,1],['FLT-162','Pleated filter, 16x25x1','C-11',12,'ea',140,4],['CU-38','Copper tube, 3/8 in','D-04',50,'ft',600,25]];
var OTH=[['TSP-7','Thermostat, 7 day programmable',2,'ea'],['WN-B','Wire connectors, box of 100',5,'box'],['FC-18','Water heater connector, 18 in',2,'ea']];
var TOS=[['TO-1182','Main shop','Truck 4',5,'Dec 9'],['TO-1183','Main shop','Truck 2',3,'Dec 9'],['TO-1185','Main shop','Truck 6',4,'Dec 10']];
var S,WO={0:[['Trucks','Truck 2, 4, 6, 7'],['Warehouse','Main shop'],['Truck bins','Type Bin'],['Received today','2 orders'],['Oldest draft','TO-1182'],['Created by','L. Brandt'],['Transfer type','Auto-receive'],['Next route','Dec 9, 07:00']],1:[['Type','Auto-receive'],['From','Main shop bins'],['To','Truck 4'],['Lines','5'],['Created by','L. Brandt'],['Driver','D. Vance'],['Loads','Dec 9, 07:00'],['Picker','L. Brandt']],2:[['Scanned bin','A-07'],['Line','CAP-4545, 6 ea'],['Next bin','A-09'],['Lines left','4'],['To','Truck 4'],['Type','Auto-receive'],['Picker','L. Brandt'],['Driver','D. Vance']],3:[['Picked','25 ea, 50 ft'],['Bins visited','A-07 to D-04'],['To','Truck 4'],['Type','Auto-receive'],['Picker','L. Brandt'],['Driver','D. Vance'],['Loads','Dec 9, 07:00'],['Copper','50 ft from D-04']],4:[['Lines','5'],['Leaves Main shop','25 ea, 50 ft'],['Lands on Truck 4','25 ea, 50 ft'],['Type','Auto-receive'],['Posts by','L. Brandt'],['Driver','D. Vance'],['Truck 4 items','8 after'],['Copper','600 to 550 ft']],5:[['Received at','Truck 4'],['Moved','25 ea, 50 ft'],['Lines','5 of 5'],['Posted by','L. Brandt'],['Posted','Dec 8, 16:42'],['Driver','D. Vance'],['Type','Auto-receive'],['Warehouse','Main shop']],6:[['Site','Main shop'],['Type','Bin'],['Items','8'],['Last transfer','TO-1182'],['Driver','D. Vance'],['Last count','Dec 1'],['Copper','75 ft'],['Filters','16 ea']]};
(function(){var x=[['Company','Halden Creek Mechanical'],['Site','Main shop'],['Units','ea, ft, box'],['Updated','Dec 8, 16:42']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ea(){return L.reduce(function(a,x){return a+(x[4]==='ea'?x[3]:0);},0);}
function ft(){return L.reduce(function(a,x){return a+(x[4]==='ft'?x[3]:0);},0);}
function npk(){return S.k<2?0:S.k===2?1:5;}
function f1(){return fb({lab:'Scan bin',id:'iq',v:'A-07',b:'b-sc',bt:'Scan',done:S.k>2?'Scanned':''});}
function lines(){var n=npk();return tbl({t:'Lines, in bin order',sub:'<span id="pk-n">'+n+' of 5</span> picked'+(S.k===2?' <button type="button" class="bt" id="b-pa">Pick All (4)</button>':''),g:'72px 1fr 44px 58px 70px',head:['SKU','Item','Bin','Qty','Status'],rows:L.map(function(x,i){var pk=i<n;return [mo(x[0]),x[1],mo(x[2]),mo(x[3]+' '+x[4]),pk?cs('c-ok','Picked'):cs('c-idle','Open'),{c:pk&&(i===0&&S.k===2||i>0&&S.k===3)?'new ok':''}];})});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Transfer orders'],t:'Transfer orders',chip:null,scr:'Transfer orders'});
  if(P)h=vl(TOS.map(function(o){return [o[0]+' <span class="mut">'+o[2]+'</span>',o[3]+' lines'+(o[0]==='TO-1182'?'<button type="button" class="bt" id="o-82">Open</button>':''),''];}))+xw([['Received','2 today']]);
  else{h=tl([['Draft','3'],['Received today','2'],['Trucks','4'],['Lines to pick','12']]);
   h+='<div class="cd tb" style="--g:70px 1fr 1fr 44px 54px 56px"><div class="otabs"><span class="on">Draft<i>3</i></span><span>Received<i>41</i></span></div>'+
    '<div class="row h"><span>Order</span><span>From</span><span>To</span><span>Lines</span><span>Loads</span><span></span></div>'+
    TOS.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+o[2]+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span><span><button type="button" class="bt"'+(o[0]==='TO-1182'?' id="o-82"':'')+'>Open</button></span></div>';}).join('')+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 3 of 3</span></div></div>';
   h+=tbl({t:'Received today',g:'70px 1fr 1fr 70px',head:['Order','From','To','Status'],rows:[[mo('TO-1179'),'Main shop','Truck 7',cs('c-ok','Received')],[mo('TO-1180'),'Main shop','Truck 2',cs('c-ok','Received')]]})+
    tbl({t:'Truck bins',sub:'Main shop',g:'1fr 60px 80px',head:['Bin','Items','Last count'],rows:[['Truck 2',mo('11'),mo('Dec 3')],['Truck 4',mo('8'),mo('Dec 1')],['Truck 6',mo('8'),mo('Dec 2')]]});}}
 else if(k<4){setNav({m:'inv',bc:['Inventory',['Transfer orders','cb-to'],'TO-1182'],t:'TO-1182',chip:k===3?['c-ok','Ready']:['c-idle','Draft'],scr:'Transfer order',back:1});
  if(P){if(k===1)h=f1()+vl(L.slice(0,3).map(function(x){return [x[0]+' <span class="mut">'+x[2]+'</span>',x[3]+' '+x[4]+' '+cs('c-idle','Open')];}));
   else if(k===2)h=vl([[L[0][0]+' <span class="mut">A-07</span>','6 ea '+cs('c-ok','Picked'),'ok'],['Next bin','A-09'],['Picked','<span id="pk-n">1 of 5</span><button type="button" class="bt" id="b-pa">Pick All (4)</button>']]);
   else h=seg([['Lines'],['Review','t-rv']],0)+vl([['Picked','<b id="pk-n">5 of 5</b>','ok'],['Units','<b id="pk-u">'+ea()+' ea, '+ft()+' ft</b>','tot'],['Bins','A-07 to D-04']]);
   h+=xw([]);}
  else{h='<div class="fs">'+[['From','Main shop, bins A-07 to D-04'],['To','Truck 4 (bin)'],['Type','Auto-receive'],['Loads','Dec 9, 07:00']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   (k===3?seg([['Lines'],['Review','t-rv']],0):f1())+lines();
   if(k===1)h+=act('Scan each bin as you pick. The line for that bin is marked Picked.','');
   else if(k===2)h+=act('A-07 matched CAP-4545: 6 ea picked. Next bin A-09.','','ok');
   else h+=act('All 5 lines are picked: <span id="pk-u">'+ea()+' ea, '+ft()+' ft</span>. Review before it posts.','','ok');
   h+=tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Created for the Dec 9 route',mo('L. Brandt','mut')]].concat(k>1?[[mo('Dec 8'),'Bin A-07 scanned, CAP-4545 picked',mo('L. Brandt','mut'),{c:k===2?'new':''}]]:[]).concat(k>2?[[mo('Dec 8'),'4 lines picked, bins A-09 to D-04',mo('L. Brandt','mut'),{c:'new'}]]:[])});}}
 else if(k===4){setNav({m:'inv',bc:['Inventory',['Transfer orders','cb-to'],'TO-1182','Review'],t:'Review TO-1182',chip:['c-ok','Ready'],scr:'Review',back:1});
  function ar(a,b,c){return mo(a)+'<span class="arw">›</span>'+mo(b,c);}
  if(P)h=vl(L.map(function(x,i){return [x[0],x[5]+' › '+(x[5]-x[3])+' / '+x[6]+' › <b id="r-t'+i+'">'+(x[6]+x[3])+'</b>'];}))+act('','<button type="button" class="bt pri" id="b-tr">Transfer 5 Lines</button>')+xw([]);
  else h=tl([['Lines','5'],['Leaves Main shop','<span id="rv-e">'+ea()+' ea</span>'],['Copper tube','<span id="rv-f">'+ft()+' ft</span>'],['Lands on','Truck 4','ok']])+
   tbl({t:'What moves',sub:'Warehouse on hand and Truck 4 on hand',g:'72px 1fr 50px 100px 92px',head:['SKU','Item','Qty','Main shop','Truck 4'],rows:L.map(function(x,i){return [mo(x[0]),x[1],mo(x[3]+' '+x[4]),ar(x[5],x[5]-x[3],'dn'),'<span id="r-t'+i+'">'+ar(x[6],x[6]+x[3],'upn')+'</span>'];})})+
   act('Auto-receive: the lines are shipped and received at bin Truck 4 in one post.','<button type="button" class="bt pri" id="b-tr">Transfer 5 Lines</button>')+
   kvc('Posted as',[['Transfer order','TO-1182'],['From','Main shop bins'],['To','Truck 4']]);}
 else if(k===5){setNav({m:'inv',bc:['Inventory',['Transfer orders','cb-to'],'TO-1182'],t:'TO-1182',chip:['c-ok','Received'],scr:'Received',back:1,pa:P?'':'<button type="button" class="lk" id="l-t4">Truck 4</button>'});
  if(P)h=vl([['Status',cs('c-ok','Received')],['Moved','<b id="rc-u">'+ea()+' ea, '+ft()+' ft</b>'],['Received at','Truck 4']])+act('','<button type="button" class="lk" id="l-t4">Truck 4</button>')+xw([]);
  else h=tl([['Lines','5 of 5','ok'],['Moved','<span id="rc-u">'+ea()+' ea, '+ft()+' ft</span>'],['Received at','Truck 4'],['Type','Auto-receive']])+
   tbl({t:'Lines',sub:'Received at bin Truck 4',g:'72px 1fr 44px 58px 70px',head:['SKU','Item','From','Qty','Status'],rows:L.map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo(x[3]+' '+x[4]),cs('c-ok','Received')];})})+
   tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 8'),'Created for the Dec 9 route',mo('L. Brandt','mut')],[mo('Dec 8'),'5 lines picked',mo('L. Brandt','mut')],[mo('Dec 8'),'Shipped and received at Truck 4',mo('L. Brandt','mut'),{c:'new'}]]});}
 else{setNav({m:'inv',bc:['Inventory','Bins','Truck 4'],t:'Truck 4',chip:['c-idle','Bin'],scr:'Bin Truck 4',back:1});
  var rows=L.map(function(x,i){return [x[0],x[1],x[6]+x[3],x[4],1,i];}).concat(OTH.map(function(x){return [x[0],x[1],x[2],x[3],0];}));
  if(P)h=vl(rows.slice(0,5).map(function(r){return [r[0],'<b id="t4-'+r[5]+'">'+r[2]+' '+r[3]+'</b>','ok'];}).concat([['Items in Truck 4','<b id="t4-n">'+rows.length+'</b>','tot']]))+xw([]);
  else h=tl([['Items','<span id="t4-n">'+rows.length+'</span>'],['Restocked','5','ok'],['Site','Main shop'],['Last transfer','TO-1182']])+
   tbl({t:'Stock in Truck 4',sub:'Main shop, type Bin',g:'72px 1fr 70px 80px',head:['SKU','Item','On Hand','Last move'],rows:rows.map(function(r){return [mo(r[0]),r[1],r[4]?'<span class="mono" id="t4-'+r[5]+'">'+r[2]+' '+r[3]+'</span>':mo(r[2]+' '+r[3]),r[4]?mo('TO-1182'):mo('Dec 1','mut'),{c:r[4]?'new ok':''}];})});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('o-82');},prompt:'Open the restock for Truck 4',where:'below',run:function(){S.k=1;render();},
 after:['A restock order for one truck','TO-1182 moves 5 lines from the Main shop bins to the bin Truck 4.'],pc:'5 lines, Main shop to Truck 4'},
{id:'sc',target:function(){return $('b-sc');},prompt:'Scan the first bin',where:'below',run:function(){S.k=2;render();},
 after:['Scan the bin, the line is picked','Bin A-07 matched CAP-4545: 6 ea picked. 1 of 5 lines.'],pc:'A-07 scanned, 6 ea picked'},
{id:'pa',target:function(){return $('b-pa');},prompt:'Pick the other four lines',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The rest of the truck list','5 of 5 lines: 6 + 4 + 3 + 12 = 25 ea, plus 50 ft of copper tube.'],pc:'5 of 5 lines, 25 ea and 50 ft'},
{id:'rv',target:function(){return $('t-rv');},prompt:'Review what moves',where:'below',run:function(){S.k=4;render();},
 after:['See what moves before it posts','Capacitors go from 38 to 32 in the shop and from 1 to 7 on Truck 4.'],pc:'Shop down, Truck 4 up'},
{id:'tr',target:function(){return $('b-tr');},prompt:'Transfer the five lines',where:'above',run:function(){S.k=5;render();},
 after:['Off the shelf, onto the truck','TO-1182 is Received at bin Truck 4: 25 ea and 50 ft moved.'],pc:'Received at Truck 4'},
{id:'t4',target:function(){return $('l-t4');},prompt:'Open the Truck 4 stock',where:function(){return ph()?'above':'below';},run:function(){S.k=6;render();},
 after:['The truck is a bin you can see','Truck 4 holds 8 items. The 5 restocked rows show 7, 4, 4, 16 and 75 ft.'],pc:'Truck 4: 8 items, 5 restocked'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
