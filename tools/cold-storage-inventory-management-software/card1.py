"""Cold storage card 1: Receive and put away by lot and expiry. The receiving list, one purchase order received line by
line with the lot and expiration from each case label (one line arrives as two lots), one lot per bin, the review before
the post, the receipt with on hand updated, and a label per lot, inside the app shell.
Start: Receiving, Open tab. Walkthrough: Receive PO-4417 (3 lines, 240 + 180 + 120 = 540 cs, lot, expiration and bin
needed), Add Lots (4 lots: 160 + 80 + 180 + 120 = 540 cs, each with its expiration), Assign Bins (one lot per bin,
F1-03, F1-04, F1-07, F2-02), Receive (4) (RT-2208 Received, on hand 552, 276, 120), Print Labels (4).
Sums in numbers_check.py."""
SUMMARY = 'Receive and put away by lot and expiry (a purchase order received with the lot and expiration from each case label, one line split into two lots, one lot per bin, on hand updated, and a label per lot)'
ARIA = 'Interactive product screen: receive PO-4417, add the lot and expiration for each line, put each lot in its own bin, post the receipt, then print a label per lot'
STEPS = 5
STUDIO = dict(lede='A typical receiving screen with lots and expirations, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Lot format check at receiving', 'Short dated lot warning', 'Bin by item rule', 'Label with best by date'],
              built_on='Purchase orders, receiving, lots and bins', change='Adds the check, rule or label you describe')
STORY = [('Receiving', 'pur', 'row button', 'center'), ('Receive PO', 'pur', 'inline button', 'top right'),
         ('Receive PO', 'pur', 'line button', 'center left'), ('Review', 'pur', 'primary button', 'bottom'),
         ('Receipt', 'pur', 'primary button', 'bottom right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.ct .bt{margin-left:auto;padding:3px 10px;font-size:9.6px}.ct{display:flex;align-items:center;gap:6px}'
 '.lbs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.lb{border:1px solid #18181B;border-radius:6px;padding:7px 10px;background:#fff;display:flex;flex-direction:column;gap:1px;font-size:9.6px}'
 '.lb b{font-family:var(--mn);font-size:12px}.lb .k{display:flex;justify-content:space-between;gap:8px;white-space:nowrap}.lb .k span:first-child{color:#71717A}.lb .k span:last-child{font-family:var(--mn)}.lb.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lb{padding:5px 8px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .lb';
var PO=[['BB-10','IQF blueberries, 10 lb case',240,312],['GP-20','Green peas, 20 lb case',180,96],['DM-10','IQF diced mango, 10 lb case',120,0]];
var LOT=[['TR-2611A','BB-10',160,'Nov 9, 2028','F1-03','LB-70311'],['TR-2610C','BB-10',80,'Oct 20, 2028','F1-04','LB-70312'],['TR-2611F','GP-20',180,'Nov 2, 2028','F1-07','LB-70313'],['TR-2609K','DM-10',120,'Sep 14, 2028','F2-02','LB-70314']];
var OPO=[['PO-4409','Corvale Seafood','Dec 5',2,210,'Partially Received'],['PO-4417','Tamsin Ridge Farms','Dec 8',3,540,'Open'],['PO-4421','Oakmere Poultry','Dec 10',4,360,'Open']];
var S,WO={0:[['Expected today','PO-4417'],['Overdue','PO-4409, Dec 5'],['Dock','Door 2'],['Receiver','T. Okafor'],['Units','cs'],['Received this week','5 POs'],['Labels printed','38'],['Open POs','3']],1:[['Vendor','Tamsin Ridge Farms'],['Expected','Dec 8'],['Lines','3'],['Cases','540'],['Receiver','T. Okafor'],['Dock','Door 2'],['Lots','From the case labels'],['Vendor PO','TRF-88210']],2:[['BB-10','2 lots'],['Oldest expiration','Sep 14, 2028'],['Cases','540'],['Receiver','T. Okafor'],['Vendor','Tamsin Ridge Farms'],['Dock','Door 2'],['Bins','Not set'],['Vendor PO','TRF-88210']],3:[['Labels to create','4'],['Bins','F1-03, F1-04, F1-07, F2-02'],['Cases','540'],['Receiver','T. Okafor'],['Vendor','Tamsin Ridge Farms'],['Dock','Door 2'],['Lot per bin','1'],['Vendor PO','TRF-88210']],4:[['Ticket','RT-2208'],['Labels','LB-70311 to LB-70314'],['PO','Received'],['Receiver','T. Okafor'],['Vendor','Tamsin Ridge Farms'],['Received','Dec 8, 10:42'],['Cases','540'],['Dock','Door 2']],5:[['Ticket','RT-2208'],['Printer','Dock 2 label printer'],['PO-4417','Received'],['Receiver','T. Okafor'],['Received','Dec 8, 10:42'],['Bins','4'],['Cases','540'],['Vendor','Tamsin Ridge Farms']]};
(function(){var x=[['Warehouse','Main warehouse'],['Site','Pellow Creek'],['Units','cs'],['Updated','Dec 8, 10:40']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function need(){return cs('c-warn','Needed');}
function ord(){return PO.reduce(function(a,x){return a+x[2];},0);}
function lotcs(){return LOT.reduce(function(a,x){return a+x[2];},0);}
function after(i){return PO[i][3]+PO[i][2];}
function lineRows(P){var k=S.k,out=[];
 if(k<2){PO.forEach(function(x){if(P)out.push([x[0]+' <span class="mut">'+x[2]+' cs</span>',need()]);else out.push([mo(x[0]),x[1],mo(x[2]+' cs'),need(),need(),need()]);});
  if(!P)out.push(['Total','','<span class="mono" id="r-o">'+ord()+' cs</span>','','','',{c:'tot'}]);return out;}
 LOT.forEach(function(l,i){var it=PO.filter(function(x){return x[0]===l[1];})[0],bin=k>2?mo(l[4]):need(),st=k>3?cs('c-ok','Received'):bin;
  if(P)out.push([l[1]+' <span class="mono">'+l[0]+'</span>',mo(l[2]+' cs')+' '+(k>2?mo(l[4]):'')+' <span class="mut">'+l[3].replace(', 20',' 20')+'</span>',k===2&&i<2?'new':'']);
  else out.push([mo(l[1]),it[1],mo(l[0]),'<span class="mono" id="l-'+i+'">'+l[2]+' cs</span>','<span class="mono" id="x-'+i+'">'+l[3]+'</span>',k>2?mo(l[4]):need(),{c:k===2?'new':''}]);});
 if(!P)out.push(['Total','4 lots','','<span class="mono" id="r-l">'+lotcs()+' cs</span>','','',{c:'tot'}]);return out;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=vl(OPO.map(function(o){return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',mo(o[2],o[2]==='Dec 5'?'red':'')+' '+(o[0]==='PO-4417'?'<button type="button" class="bt" id="o-17">Receive</button>':cs(o[5]==='Open'?'c-info':'c-warn',o[5]==='Open'?'Open':'Partial'))];}))+xw([]);
  else{h=tl([['Open POs','3'],['Expected today','1'],['Partially Received','1'],['Overdue','1','bad']]);
   h+='<div class="cd tb" style="--g:64px 1fr 50px 38px 56px 104px 66px"><div class="otabs"><span class="on">Open<i>3</i></span><span>Partially Received<i>1</i></span><span>Received</span><span>Closed</span></div>'+
    '<div class="row h"><span>PO</span><span>Vendor</span><span>Expected</span><span>Lines</span><span>Cases</span><span>Status</span><span></span></div>'+
    OPO.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2],o[2]==='Dec 5'?'red':'')+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span><span>'+cs(o[5]==='Open'?'c-info':'c-warn',o[5])+'</span><span><button type="button" class="bt"'+(o[0]==='PO-4417'?' id="o-17"':'')+'>Receive</button></span></div>';}).join('')+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 3 of 3</span></div></div>';
   h+=tbl({t:'Received this week',g:'64px 64px 1fr 60px 60px',head:['Ticket','PO','Vendor','Lots','Cases'],rows:[[mo('RT-2203'),mo('PO-4402'),'Oakmere Poultry',mo('3'),mo('210')],[mo('RT-2205'),mo('PO-4406'),'Halvard Bakery Supply',mo('2'),mo('96')],[mo('RT-2206'),mo('PO-4409'),'Corvale Seafood',mo('2'),mo('140')],[mo('RT-2207'),mo('PO-4411'),'Tamsin Ridge Farms',mo('4'),mo('380')]]})+'<div class="two">'+kvc('Dock today',[['Door 2','PO-4417, 10:30'],['Door 3','PO-4421, Dec 10'],['Door 4','Outbound']])+kvc('Receiver',[['Name','T. Okafor'],['Device','Handheld 03'],['Label printer','Dock 2']])+'</div>';}}
 else if(k<4){setNav({m:'pur',bc:k<3?['Purchasing',['Receiving','cb-rv'],'PO-4417']:['Purchasing',['Receiving','cb-rv'],'PO-4417','Review'],t:'Receive PO-4417',chip:['c-info','Open'],scr:k<3?'Receive PO':'Review',back:1});
  var tt=[['Lines','3'],['Cases','<span id="t-c">'+ord()+'</span>'],['Lots','<span id="t-l">'+(k>1?LOT.length:0)+'</span>',k>1?'':'hl'],['Bins set','<span id="t-b">'+(k>2?4:0)+'</span>',k>2?'ok':'']];
  var lb=k===1?'<button type="button" class="bt" id="b-lot">Add Lots</button>':'';
  if(P){h=vl(lineRows(true))+(k===1?act('','<button type="button" class="bt" id="b-lot">Add Lots</button>'):'');
   if(k===2)h+=act('','<button type="button" class="cbn" id="b-bin">Assign Bins</button>');if(k===3)h+=act('','<button type="button" class="bt pri" id="b-rc">Receive (4)</button>');h+=xw([]);}
  else{h='<div class="fs">'+[['Vendor','Tamsin Ridge Farms'],['Expected','Dec 8'],['Vendor PO','TRF-88210'],['Dock','Door 2']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt);
   h+=tbl({t:'Lines'+lb,g:k<2?'56px 1fr 56px 60px 60px 56px':'50px 1fr 70px 54px 86px 54px',head:k<2?['SKU','Item','Qty','Lot','Expires','Bin']:['SKU','Item','Lot','Qty','Expires','Bin'],rows:lineRows(false)});
   if(k===1)h+=act('Each case label carries the lot and the expiration. Every line needs both, and a bin, before it is received.','');
   if(k===2)h+=act('BB-10 arrived as two lots with different expirations, so it is two lines now. Next, a bin for each lot.','<button type="button" class="cbn" id="b-bin">Assign Bins</button>');
   if(k===3)h+=kvc('Review before receiving',[['Labels created','4, one per lot'],['Cases','540 into 4 bins'],['On hand after','BB-10 552, GP-20 276, DM-10 120']])+act('One lot per bin, so a pallet never shares a bin with another lot.','<button type="button" class="bt pri" id="b-rc">Receive (4)</button>');}}
 else if(k===4){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rv'],'RT-2208'],t:'Receiving ticket RT-2208',chip:['c-ok','Received'],scr:'Receipt',back:1});
  var oh=PO.map(function(x,i){return [x[0]+' on hand','<span id="oh-'+i+'">'+after(i)+'</span>','ok'];});
  if(P)h=g2(oh.concat([['Labels','4']]))+act('','<button type="button" class="bt pri" id="b-pl">Print Labels (4)</button>')+xw([]);
  else h=tl(oh.concat([['Labels','4']]))+tbl({t:'Labels created',sub:'PO-4417, Tamsin Ridge Farms',g:'70px 52px 70px 1fr 48px 50px 70px',head:['Label #','SKU','Lot','Expires','Bin','Qty','Status'],rows:LOT.map(function(l){return [mo(l[5]),mo(l[1]),mo(l[0]),mo(l[3]),mo(l[4]),mo(l[2]),cs('c-ok','Received'),{c:'new'}];}).concat([['Total','','','','','<span class="mono" id="r-l">'+lotcs()+'</span>','',{c:'tot'}]])})+
   tbl({t:'On hand by item',g:'56px 1fr 70px 70px 70px',head:['SKU','Item','Before','Received','On Hand'],rows:PO.map(function(x,i){return [mo(x[0]),x[1],mo(x[3]),mo('+'+x[2]),mo(after(i)),{c:x[3]?'':'ok'}];})})+
   act('PO-4417 is Received. 540 cases are in stock by lot, each with its expiration and bin.','<button type="button" class="bt pri" id="b-pl">Print Labels (4)</button>','ok');}
 else{setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rv'],'RT-2208','Labels'],t:'Labels, RT-2208',chip:['c-ok','Received'],scr:'Labels',back:1});
  h='<div class="lbs">'+LOT.map(function(l,i){var it=PO.filter(function(x){return x[0]===l[1];})[0];return '<div class="lb in"><b>'+l[5]+'</b><span>'+(P?l[1]:l[1]+', '+it[1])+'</span>'+
   [['Lot',l[0]],['Expires','<span id="e-'+i+'">'+l[3]+'</span>'],['Bin',l[4]],['Qty',l[2]+' cs']].slice(0,P?3:4).map(function(x){return '<div class="k"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}).join('')+'</div>';
  if(P)h+=vl([['Labels printed','4','ok'],['PO-4417','Received']])+xw([]);
  else h+=act('4 labels printed for 4 lots. Each carries its lot, expiration, bin and case count.','','ok')+kvc('Receipt',[['Ticket','RT-2208'],['Received','Dec 8, 10:42, T. Okafor'],['Cases','540, 4 lots']]);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rv',target:function(){return $('o-17');},prompt:'Receive the delivery',where:'below',run:function(){S.k=1;render();},
 after:['Three lines, each needs a lot and a date','PO-4417 from Tamsin Ridge Farms: 240 + 180 + 120 = 540 cases. Lot, expiration and bin are needed.'],pc:'540 cases, lots needed'},
{id:'lot',target:function(){return $('b-lot');},prompt:'Add the lots',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Four lots, each with its expiration','BB-10 came in as two lots. 160 + 80 + 180 + 120 = 540 cases, each with its own expiration.'],pc:'4 lots, 540 cases'},
{id:'bin',target:function(){return $('b-bin');},prompt:'Put each lot in a bin',where:'above',run:function(){S.k=3;render();},
 after:['Each lot gets its own bin','F1-03, F1-04, F1-07 and F2-02. Review: 4 labels, 540 cases, before anything posts.'],pc:'One lot per bin'},
{id:'rc',target:function(){return $('b-rc');},prompt:'Receive the four lots',where:'above',run:function(){S.k=4;render();},
 after:['Received by lot, on hand updated','RT-2208 is Received. On hand: BB-10 552, GP-20 276, DM-10 120.'],pc:'On hand 552, 276, 120'},
{id:'pl',target:function(){return $('b-pl');},prompt:'Print the labels',where:'above',run:function(){S.k=5;render();},
 after:['A label per lot with its expiration','4 labels, LB-70311 to LB-70314, each with lot, expiration, bin and cases.'],pc:'4 labels, one per lot'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
