"""Import and export card 1: Receive a container against one PO. One purchase order for one container, a partial receipt
(one line short, one line not loaded), lots and bins for every line, a review before the receipt posts, and the balance
left open on the same PO, inside the app shell.
Start: Receiving, field prefilled PO-5120 (read only). Walkthrough: Find PO (4 lines, 180 + 120 + 150 + 140 = 590
cartons ordered, 426 counted), Lots (2) on BW-6W (90 + 60 = 150; 180 + 96 + 90 + 60 = 426 in 4 lots and 4 bins),
Review Receipt (PO-5120 stays Open, receiving in progress, 24 + 140 = 164 open), Receive Units (426) (RT-3307 Completed),
MG-12S (On Hand 38 + 96 = 134, Incoming 24 on PO-5120). Sums in numbers_check.py."""
SUMMARY = 'Receive a container against one PO (a partial receipt with one line short and one not loaded, lots and bins for every line, a review before it posts, and the balance left open on the PO)'
ARIA = 'Interactive product screen: find PO-5120 for one container, split the cereal bowls into two lots, review the receipt, receive 426 of 590 cartons with 164 left open, then open the slate mug to see its stock'
STEPS = 5
STUDIO = dict(lede='A typical receiving screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Container count sheet', 'Short line alert to the buyer', 'Lot label layout', 'Bin by item rule'],
              built_on='Purchase orders, receiving tickets, lots and bins', change='Adds the check, field or rule you describe')
STORY = [('Receiving', 'pur', 'field button', 'top'), ('Receive PO', 'pur', 'row button', 'center'),
         ('Lots and bins', 'pur', 'inline button', 'right'), ('Review receipt', 'pur', 'primary button', 'bottom right'),
         ('Receiving ticket', 'pur', 'link', 'center left')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph .act.lt6{margin-top:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw';
var L=[['MG-12W','Stoneware mug, white, 12 oz, 24 per carton',180,180],['MG-12S','Stoneware mug, slate, 12 oz, 24 per carton',120,96],['BW-6W','Cereal bowl, white, 6 in, 12 per carton',150,150],['PL-10W','Dinner plate, white, 10.5 in, 12 per carton',140,0]];
var LT=[['MG-12W','BF-2609',180,'R-02-1'],['MG-12S','BF-2610',96,'R-02-2'],['BW-6W','BF-2611A',90,'R-04-1'],['BW-6W','BF-2611B',60,'R-04-2']];
var S,WO={0:[['Dock','Door 2'],['Received by','T. Okafor'],['Next expected','PO-5114, Dec 18'],['Open POs','6'],['Receipts this month','3'],['Labels','Thermal, 4 x 6']],1:[['Vendor Ref','BCC-8841'],['Expected','Dec 8'],['Receiving','Shipped'],['Container','40 ft, one PO'],['Ordered','Oct 2'],['Lead time','67 days']],2:[['Rack R-02','Mugs'],['Rack R-04','Bowls'],['Lots from','Vendor packing list'],['Labels','One per lot'],['Received by','T. Okafor'],['Dock','Door 2']],3:[['Posts to','Main warehouse'],['Labels','4'],['Ticket','RT-3307'],['Received by','T. Okafor'],['Vendor Ref','BCC-8841'],['Dock','Door 2']],4:[['Labels','4 ready'],['PO-5120','Receiving In Progress'],['Next container','PL-10W, MG-12S'],['Received','Dec 8, 10:40'],['Received by','T. Okafor'],['Vendor Ref','BCC-8841']],5:[['Lots','BF-2534, BF-2610'],['Bin','R-02-2'],['Committed','50 ctn'],['Vendor','Brightfold Ceramics Co.'],['Stock UoM','ctn'],['Category','Drinkware']]};
(function(){var x=[['Warehouse','Main warehouse'],['Units','Cartons'],['Today','Dec 8'],['Buyer','M. Ferreira'],['Vendor','Brightfold Ceramics Co.'],['Site','Main warehouse, dock side']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function ord(){return L.reduce(function(a,x){return a+x[2];},0);}
function rcv(){return L.reduce(function(a,x){return a+x[3];},0);}
function opn(){return ord()-rcv();}
function lots(){return LT.reduce(function(a,x){return a+x[2];},0);}
function f1(){return fb({lab:'Scan or enter PO',id:'iq',v:'PO-5120',b:'b-fd',bt:'Find PO',done:S.k>0?'Found':'',ctx:'Scan the PO number on the container paperwork'});}
function fs(r){return '<div class="fs">'+r.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k,rv='<span class="mono" id="t-rcv">'+rcv()+'</span>';
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  var po=[['PO-5120','Brightfold Ceramics Co.','Dec 8','Shipped'],['PO-5114','Orvane Enamel Works','Dec 18','Shipped'],['PO-5127','Orvane Enamel Works','Jan 6','Shipped'],['PO-5129','Tessaro Glass Works','Jan 20','Awaiting Shipment'],['PO-5133','Orvane Enamel Works','Feb 2','Awaiting Shipment'],['PO-5136','Pellwood Bamboo Goods','Feb 10','Awaiting Shipment']];
  if(P)h=f1()+vl(po.slice(0,3).map(function(p){return [p[0]+' <span class="mut">'+p[2]+'</span>',p[3]];}))+xw([]);
  else h=f1()+tbl({t:'Open POs by Expected',sub:'Receiving status',g:'70px 1fr 60px 110px',head:['PO','Vendor','Expected','Receiving'],rows:po.map(function(p){return [mo(p[0]),p[1],mo(p[2]),cs(p[3]==='Shipped'?'c-info':'c-idle',p[3])];})})+
   tbl({t:'Recent receipts',cl:'l3',g:'70px 70px 1fr 70px 80px',head:['Ticket','PO','Vendor','Date','Status'],rows:[[mo('RT-3301'),mo('PO-5098'),'Tessaro Glass Works',mo('Dec 2'),cs('c-ok','Completed')],[mo('RT-3296'),mo('PO-5091'),'Orvane Enamel Works',mo('Nov 24'),cs('c-ok','Completed')],[mo('RT-3290'),mo('PO-5087'),'Pellwood Bamboo Goods',mo('Nov 17'),cs('c-ok','Completed')]]})+
   '<div class="two">'+kvc('Dock',[['Door','Door 2'],['Received by','T. Okafor']])+kvc('Labels',[['Printer','Dock printer 1'],['Layout','Lot label, 4 x 6']])+'</div>';}
 else if(k===1){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5120'],t:'Receive PO-5120',chip:['c-info','Open'],scr:'Receive PO',back:1});
  var tt=[['Ordered','<span id="t-ord">'+ord()+'</span>'],['Counted',rv],['Short','24','hl'],['Not loaded','140','hl']];
  if(P)h=g2(tt)+vl(L.map(function(x,i){return [x[0],x[3]+' of '+x[2]+(i===2?'<button type="button" class="bt" id="b-lt">Lots (2)</button>':''),i===1||i===3?'hot':''];}))+xw([]);
  else h=fs([['Vendor','Brightfold Ceramics Co.'],['Vendor Ref','BCC-8841'],['Expected','Dec 8'],['Receiving','Shipped']])+tl(tt)+
   tbl({t:'Lines',sub:'Receive Qty from the container count',g:'58px 1fr 52px 52px 70px',head:['SKU','Item','Ordered','Receive',''],rows:L.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]),mo(x[3]),i===2?'<button type="button" class="bt" id="b-lt">Lots (2)</button>':i===3?'<span class="red">Not loaded</span>':i===1?'<span class="red">24 short</span>':'1 lot',{c:i===1||i===3?'hot':''}];}).concat([['Total','',mo(ord()),mo(rcv()),'',{c:'tot'}]])})+
   act('MG-12S is 24 cartons short and PL-10W was not loaded. Both stay open on PO-5120 for the next container.','');}
 else if(k===2){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5120','Lots'],t:'Lots and bins',chip:['c-idle','Draft'],scr:'Lots and bins',back:1});
  if(P)h=vl(LT.map(function(l,i){return [l[1]+' <span class="mut">'+l[0]+'</span>',l[2]+' ctn, '+l[3],i>1?'ok':''];}).concat([['Total','<b id="t-lot">'+lots()+' ctn</b>','tot']]))+act('','<button type="button" class="bt" id="b-rv">Review Receipt</button>','lt6')+xw([]);
  else h=act('BW-6W came in two lots from the factory, 90 and 60 cartons. Each lot gets its own bin.','<button type="button" class="bt" id="b-rv">Review Receipt</button>')+
   tbl({t:'Lots and bins',sub:'PO-5120',cl:'l3',g:'62px 80px 1fr 60px 64px',head:['SKU','Lot','Item','Qty','Bin'],rows:LT.map(function(l,i){return [mo(l[0]),mo(l[1]),L.filter(function(x){return x[0]===l[0];})[0][1].split(',').slice(0,2).join(','),mo(l[2]),mo(l[3]),{c:i>1?'new':''}];}).concat([['Total','','4 lots, 4 bins','<span class="mono" id="t-lot">'+lots()+'</span>','',{c:'tot'}]])})+
   '<div class="two">'+kvc('Rack R-02',[['R-02-1','MG-12W'],['R-02-2','MG-12S']])+kvc('Rack R-04',[['R-04-1','BW-6W, BF-2611A'],['R-04-2','BW-6W, BF-2611B']])+'</div>';}
 else if(k===3){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'PO-5120','Review'],t:'Review receipt',chip:['c-warn','Needs Review'],scr:'Review receipt',back:1});
  var btn='<button type="button" class="bt pri" id="b-go">Receive Units ('+rcv()+')</button>';
  if(P)h=vl([['Into stock',rv+' ctn'],['Lots created','4'],['Still open','<b id="t-open">'+opn()+'</b> ctn','hot'],['Receiving','In Progress']])+act('',btn)+xw([]);
  else h=tl([['Into stock',rv],['Lots created','4'],['Labels','4'],['Still open','<span id="t-open">'+opn()+'</span>','hl']])+
   tbl({t:'What will post',g:'62px 1fr 60px 60px',head:['SKU','Change','Qty','Open after'],rows:[[mo('MG-12W'),'On Hand, lot BF-2609, R-02-1',mo('+180'),mo('0')],[mo('MG-12S'),'On Hand, lot BF-2610, R-02-2',mo('+96'),mo('24'),{c:'hot'}],[mo('BW-6W'),'On Hand, 2 lots, R-04-1 and R-04-2',mo('+150'),mo('0')],[mo('PL-10W'),'Nothing received',mo('0'),mo('140'),{c:'hot'}]]})+
   act('PO-5120 stays Open with receiving in progress. 24 + 140 = 164 cartons stay open on the same PO.',btn);}
 else if(k===4){setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RT-3307'],t:'Receiving ticket RT-3307',chip:['c-ok','Completed'],scr:'Receiving ticket',back:1});
  var ln='<button type="button" class="lk" id="l-it">MG-12S</button>';
  if(P)h=vl([['Received',rv+' of '+ord()],['Open on PO-5120','<b id="t-open">'+opn()+'</b>'],[ln,'24 ctn open','hot'],['PL-10W','140 ctn open','hot']])+xw([]);
  else h=tl([['Received',rv],['Ordered',mo(ord())],['Open on PO','<span id="t-open">'+opn()+'</span>','hl'],['Receiving','In Progress']])+
   tbl({t:'Still open on PO-5120',sub:'For the next container',g:'70px 1fr 60px 70px',head:['SKU','Item','Open','Received'],rows:[[ln,L[1][1],mo('24'),mo('96 of 120'),{c:'hot'}],[mo('PL-10W'),L[3][1],mo('140'),mo('0 of 140'),{c:'hot'}]]})+
   tbl({t:'Received on RT-3307',g:'62px 1fr 60px',head:['SKU','Lots','Qty'],rows:[[mo('MG-12W'),'BF-2609',mo('180')],[mo('MG-12S'),'BF-2610',mo('96')],[mo('BW-6W'),'BF-2611A, BF-2611B',mo('150')]]})+
   act('Received Dec 8 by T. Okafor. 4 lot labels are ready to print.','<button type="button" class="cbn">Print Labels (4)</button>');}
 else{setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'MG-12S'],t:'MG-12S',chip:['c-ok','In Stock'],scr:'Item',back:1});
  var tt=[['On Hand','<span id="i-oh">134</span>','ok'],['Committed','50'],['Available','84'],['Incoming','<span id="i-in">24</span>']];
  if(P)h=g2(tt)+vl([['BF-2534','38 ctn, R-02-2'],['BF-2610','96 ctn, R-02-2','ok'],['PO-5120','24 ctn incoming']])+xw([]);
  else h='<div class="cd"><div class="ct">Stoneware mug, slate, 12 oz<span class="mut">24 per carton</span></div></div>'+tl(tt)+
   tbl({t:'Lots',sub:'Oldest first',cl:'l3',g:'80px 70px 1fr 64px',head:['Lot','Bin','Received','Qty'],rows:[[mo('BF-2534'),mo('R-02-2'),mo('Oct 20'),mo('38')],[mo('BF-2610'),mo('R-02-2'),mo('Dec 8, RT-3307'),mo('96'),{c:'new'}],['Total','','',mo('134'),{c:'tot'}]]})+
   tbl({t:'Incoming',g:'70px 1fr 60px 140px',head:['PO','Vendor','Open','Receiving'],rows:[[mo('PO-5120'),'Brightfold Ceramics Co.',mo('24'),cs('c-warn','Receiving In Progress')]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'fd',target:function(){return $('b-fd');},prompt:'Find the container PO',where:'below',run:function(){S.k=1;render();},
 after:['One container, one PO','PO-5120: 180 + 120 + 150 + 140 = 590 cartons ordered. The container holds 426.'],pc:'590 ordered, 426 in the container'},
{id:'lt',target:function(){return $('b-lt');},prompt:'Split the bowls into lots',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Every lot gets a bin','BW-6W is 90 + 60 = 150 cartons in two lots. 4 lots in 4 bins, 426 cartons.'],pc:'4 lots in 4 bins, 426 cartons'},
{id:'rv',target:function(){return $('b-rv');},prompt:'Review the receipt',where:'below',run:function(){S.k=3;render();},
 after:['Review before it posts','426 cartons into stock. 24 + 140 = 164 stay open on PO-5120.'],pc:'426 in, 164 stay open'},
{id:'go',target:function(){return $('b-go');},prompt:'Receive the units',where:'above',run:function(){S.k=4;render();},
 after:['Received, and the rest stays open','RT-3307 is Completed. PO-5120 stays open with 164 cartons still to receive.'],pc:'Completed, 164 still open'},
{id:'it',target:function(){return $('l-it');},prompt:'Open the short mug',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Stock and incoming update','MG-12S On Hand is 38 + 96 = 134. The 24 short cartons show as Incoming.'],pc:'134 on hand, 24 incoming'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
