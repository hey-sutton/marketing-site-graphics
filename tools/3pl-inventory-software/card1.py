"""3PL card 1 (page slot 1): A bin for each client. Bins carry a client code in their name, so each client's stock sits
in its own bins: one bin is opened with its items, an item's On Hand is shown split by bin, a pallet still on the
receiving bin is moved into the client's bin with a transfer order, reviewed and posted, inside the app shell.
Start: Inventory, Locations, the field prefilled with SLT-05-02 (read only). Walkthrough: Open Bin (18 + 24 + 40 = 82 ea),
SLT-PAD-1 (On Hand 40 + 16 + 48 = 104 across three bins), Transfer on REC-01 (TO-0318, 48 ea to SLT-05-02), Review
Transfer (REC-01 48 to 0, SLT-05-02 40 to 88), Post Transfer (REC-01 48 to 0, the bin goes 82 to 130 ea). Sums in
numbers_check.py."""
SUMMARY = 'A bin for each client (a client coded bin opened with its items, one item on hand split by bin, a pallet moved from the receiving bin into the client bin with a transfer order, reviewed and posted)'
ARIA = 'Interactive product screen: open bin SLT-05-02, open the sleeping pad, start a transfer from the receiving bin, review it, then post it'
STEPS = 5
STUDIO = dict(lede='A typical bin and transfer flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Client code on bin labels', 'Bin capacity alert', 'Aisle map view', 'Slow mover list'],
              built_on='Locations, bins, items and transfer orders', change='Adds the view, label or alert you describe')
STORY = [('Locations', 'inv', 'field button', 'top'), ('Bin', 'inv', 'row button', 'center'),
         ('Item', 'inv', 'inline button', 'center right'), ('Transfer order', 'inv', 'action button', 'bottom right'),
         ('Transfer review', 'inv', 'primary button', 'bottom')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.lft .row>span:nth-child(3){text-align:left}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg';
var BIN=[['SLT-TNT-2','Two person tent',18],['SLT-BAG-3','Down sleeping bag',24],['SLT-PAD-1','Foam sleeping pad',40]];
var PAD=[['SLT-05-02','Bin',40],['SLT-05-03','Bin',16],['REC-01','Bin, receiving',48]];
var MV=48;
var S,WO={0:[['Aisle 5','SLT bins'],['Aisle 3','LRK bins'],['Aisle 4','BRF bins'],['Receiving','REC-01, REC-02']],
 1:[['Zone','Aisle 5'],['Bin code','SLT'],['Last count','Nov 28'],['Lines','3']],
 2:[['Bins','3'],['Stock UoM','ea'],['Type','Standard'],['Last receipt','RT-1185, Dec 5']],
 3:[['Transfer','TO-0318'],['From','REC-01'],['To','SLT-05-02'],['Requested by','M. Okafor']],
 4:[['REC-01 after','0'],['SLT-05-02 after','88'],['On Hand','104, unchanged'],['Requested by','M. Okafor']],
 5:[['Transfer','TO-0318'],['From','REC-01'],['Moved','48 ea'],['Zone','Aisle 5']]};
(function(){var x=[['Site','Building A'],['Units','ea'],['As of','Dec 8, 11:20'],['Bin type','Bin'],['Work centers','None in Building A'],['Last transfer','TO-0317, Dec 7'],['Counted','Nov 28']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function bsum(){return BIN.reduce(function(a,x){return a+x[2];},0)+(S.k>4?MV:0);}
function psum(){return PAD.reduce(function(a,x){return a+x[2];},0);}
function padq(){return 40+(S.k>4?MV:0);}
function f1(){return fb({lab:'Bin',id:'iq',v:'SLT-05-02',b:'b-bin',bt:'Open Bin',ctx:'Saltmarsh Trail Gear, aisle 5'});}
function binScr(P){var k=S.k,dn=k>4;setNav({m:'inv',bc:['Inventory',['Locations','cb-l'],'SLT-05-02'],t:'Bin SLT-05-02',chip:['c-idle','Bin'],scr:'Bin',back:1});
 var rows=BIN.map(function(x,i){var q=i===2?padq():x[2];return [x[0],x[1],q,i===2];});
 if(P)return vl(rows.map(function(x){return [x[0]+' <span class="mut">'+x[1]+'</span>',x[3]&&!dn?'<button type="button" class="bt" id="r-pad">'+x[2]+' ea</button>':'<span'+(x[3]?' id="b-pad"':'')+'>'+x[2]+' ea</span>',x[3]&&dn?'ok':''];}).concat([['Total','<b id="b-tot">'+bsum()+' ea</b>','tot']]))+xw([]);
 return tl([['Items','3'],['Units','<span id="b-tot">'+bsum()+'</span>',dn?'ok':'hl'],['Zone','Aisle 5'],['Type','Bin']])+
  (dn?act('TO-0318 posted: 48 ea of SLT-PAD-1 moved from REC-01 into this bin, 82 to 130 ea.','','ok'):'')+
  tbl({t:'Items in SLT-05-02',sub:'Saltmarsh Trail Gear bins carry the SLT code',g:'84px 1fr 70px 70px',head:['SKU','Item','On Hand','Stock'],rows:rows.map(function(x){return [mo(x[0]),x[1],'<span class="mono'+(x[3]&&dn?' up':'')+'"'+(x[3]?' id="b-pad"':'')+'>'+x[2]+'</span>',cs('c-ok','In Stock'),x[3]&&!dn?{b:'r-pad'}:{c:x[3]&&dn?'new':''}];}).concat([['Total','',mo(bsum()),'',{c:'tot'}]])})+
  '<div class="two">'+kvc('Bin',[['Site','Building A'],['Zone','Aisle 5'],['Last count','Nov 28']])+kvc('Next bins',[['SLT-05-01','3 items'],['SLT-05-03','2 items']])+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Locations'],t:'Locations',chip:['c-info','Building A'],scr:'Locations'});
  var L=[['LRK-03-01','Bin','Aisle 3','4'],['LRK-03-02','Bin','Aisle 3','3'],['BRF-04-01','Bin','Aisle 4','5'],['SLT-05-01','Bin','Aisle 5','3'],['SLT-05-03','Bin','Aisle 5','2'],['REC-01','Bin','Receiving','6']];
  if(P)h=f1()+'<div class="empt"><b>No bin open</b><span>Open a bin to see its items.</span></div>'+xw([]);
  else h=f1()+seg([['Bins'],['Work Centers']],0)+'<div class="two"><div class="empt"><b>No bin open</b><span>Open a bin to see its items and quantities.</span></div>'+kvc('Bin codes',[['LRK','Larkmoor Naturals'],['BRF','Brindlefen Pet Supply'],['SLT','Saltmarsh Trail Gear']])+'</div>'+
   tbl({t:'Bins',sub:'Building A',g:'84px 70px 1fr 50px',head:['Name','Type','Zone','Items'],rows:L.map(function(x){return [mo(x[0]),x[1],x[2],mo(x[3])];})}).replace('cd tb','cd tb lft')+
   tbl({t:'Recent transfers',g:'64px 70px 1fr 50px 70px',head:['Transfer','From','To','Qty','Date'],rows:[['TO-0317','REC-02','LRK-03-02','36','Dec 7'],['TO-0316','REC-01','BRF-04-01','60','Dec 6']].map(function(x){return [mo(x[0]),mo(x[1]),mo(x[2]),mo(x[3]),mo(x[4],'mut')];})}).replace('cd tb','cd tb lft');}
 else if(k===1||k===5)h=binScr(P);
 else if(k===2){setNav({m:'inv',bc:['Inventory',['SLT-05-02','cb-l'],'SLT-PAD-1'],t:'SLT-PAD-1',chip:['c-ok','In Stock'],scr:'Item',back:1});
  var tr='<button type="button" class="bt" id="b-tr">Transfer</button>';
  if(P)h=vl(PAD.map(function(x){return [x[0]+' <span class="mut">'+x[1]+'</span>',x[0]==='REC-01'?x[2]+' ea'+tr:x[2]+' ea'];}).concat([['On Hand','<b id="i-oh">'+psum()+' ea</b>','tot']]))+xw([]);
  else h=tl([['On Hand','<span id="i-oh">'+psum()+'</span>','hl'],['Available','104'],['Bins','3'],['Incoming','0']])+
   tbl({t:'On Hand by bin',sub:'Foam sleeping pad',g:'84px 1fr 70px 76px',head:['Bin','Type','On Hand',''],rows:PAD.map(function(x){return [mo(x[0]),x[1],mo(x[2]),x[0]==='REC-01'?tr:'',{c:x[0]==='REC-01'?'hot':''}];}).concat([['Total','',mo(psum()),'',{c:'tot'}]])}).replace('cd tb','cd tb lft')+
   act('48 ea of SLT-PAD-1 still sit on the receiving bin since RT-1185.','','bad')+
   '<div class="two">'+kvc('Item',[['Type','Standard'],['Stock UoM','ea'],['Category','Camp gear']])+kvc('Last receipt',[['Ticket','RT-1185'],['PO','PO-4131'],['Date','Dec 5']])+'</div>';}
 else if(k===3){setNav({m:'inv',bc:['Inventory',['SLT-PAD-1','cb-l'],'New transfer'],t:'Transfer order TO-0318',scr:'Transfer order',back:1});
  var rv='<button type="button" class="bt" id="b-rv">Review Transfer</button>';
  if(P)h=vl([['From','REC-01'],['To','SLT-05-02'],['SLT-PAD-1','<b id="t-q">'+MV+' ea</b>']])+act('',rv)+xw([]);
  else h=tl([['From','REC-01'],['To','SLT-05-02'],['Items','1'],['Quantity','<span id="t-q">'+MV+'</span>','hl']])+
   tbl({t:'Items',sub:'Prefilled from REC-01',g:'84px 1fr 60px 60px 60px',head:['SKU','Item','From','To','Qty'],rows:[[mo('SLT-PAD-1'),'Foam sleeping pad',mo('REC-01'),mo('SLT-05-02'),mo(MV),{c:'new'}]]})+
   act('Move the whole pallet into the Saltmarsh Trail Gear bin in aisle 5.',rv)+
   '<div class="two">'+kvc('Transfer',[['Site','Building A'],['Requested by','M. Okafor'],['Date','Dec 8']])+kvc('SLT-05-02',[['Items','3'],['Units now','82']])+'</div>';}
 else{setNav({m:'inv',bc:['Inventory',['Transfer order','cb-l'],'Review'],t:'Review transfer',scr:'Transfer review',back:1});
  var po='<button type="button" class="bt pri" id="b-po">Post Transfer</button>';
  var tt=[['REC-01','<span id="r-from">48 to '+(48-MV)+'</span>'],['SLT-05-02','<span id="r-to">40 to '+(40+MV)+'</span>','hl'],['On Hand','<span id="r-oh">'+psum()+'</span>'],['Bin units','82 to '+(82+MV)]];
  if(P)h=g2(tt)+act('',po)+xw([]);
  else h=tl(tt)+tbl({t:'What will post',sub:'SLT-PAD-1, '+MV+' ea',g:'84px 1fr 70px 70px',head:['Bin','Change','Before','After'],rows:[[mo('REC-01'),'Out',mo(48),mo(48-MV)],[mo('SLT-05-02'),'In',mo(40),mo(40+MV)],['On Hand','',mo(psum()),mo(psum()),{c:'tot'}]]}).replace('cd tb','cd tb lft')+
   act('Nothing is added or removed: On Hand stays 104. Only the bin changes.',po)+
   kvc('Transfer order',[['From','REC-01'],['To','SLT-05-02'],['Requested by','M. Okafor']]);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'bin',target:function(){return $('b-bin');},prompt:'Open the client bin',where:'below',run:function(){S.k=1;render();},
 after:['One client, one bin','SLT-05-02 holds Saltmarsh Trail Gear stock: 18 + 24 + 40 = 82 ea.'],pc:'82 ea in SLT-05-02'},
{id:'pad',target:function(){return $('r-pad');},prompt:'Open the sleeping pad',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['On hand, bin by bin','SLT-PAD-1: 40 + 16 + 48 = 104 ea. 48 still sit on the receiving bin.'],pc:'104 ea in 3 bins'},
{id:'tr',target:function(){return $('b-tr');},prompt:'Transfer from receiving',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['A transfer order, prefilled','TO-0318: 48 ea from REC-01 to SLT-05-02.'],pc:'TO-0318, 48 ea'},
{id:'rv',target:function(){return $('b-rv');},prompt:'Review the transfer',where:'above',run:function(){S.k=4;render();},
 after:['Review before it posts','REC-01 goes 48 to 0, SLT-05-02 goes 40 to 88. On Hand stays 104.'],pc:'Ready to post'},
{id:'po',target:function(){return $('b-po');},prompt:'Post the transfer',where:'above',run:function(){S.k=5;render();},
 after:['The client bin is up to date','TO-0318 posted. REC-01 is at 0 and SLT-05-02 goes 82 to 130 ea.'],pc:'SLT-05-02, 130 ea'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
