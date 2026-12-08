"""Cold storage card 3: Hold and release a lot. One lot found by its number with its three labels in three bins, a review
before the hold, the lot and every label set to Quarantined with the quantity unchanged, the list of held lots, and an
older held lot released off the Quarantined list, inside the app shell.
Start: Inventory, Lots, the lot field prefilled with OP-1108 (read only). Walkthrough: Search (3 labels, 56 + 56 + 40 =
152 cs, Received), Quarantine (review: 3 labels, status only), Quarantine (3) (lot and labels Quarantined, 152 cs on
hand), Quarantined Lots (2 lots, 152 + 36 = 188 cs), Release CV-1117 (off the Quarantined list; 1 lot, 152 cs left on hold).
Sums in numbers_check.py."""
SUMMARY = 'Hold and release a lot (a lot found by number with its labels in three bins, a review before the hold, the lot and labels set to Quarantined, the list of held lots, and an older lot released)'
ARIA = 'Interactive product screen: find lot OP-1108, review and place it on hold so the lot and its three labels show Quarantined, open the list of quarantined lots, then release lot CV-1117'
STEPS = 5
STUDIO = dict(lede='A typical lot hold and release, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Hold reason list', 'QA sign off field', 'Held lots report', 'Hold notice email'],
              built_on='Lots, labels and bins', change='Adds the field, list or notice you describe')
STORY = [('Lots', 'inv', 'field button', 'top'), ('Lot', 'inv', 'inline button', 'top right'),
         ('Review', 'inv', 'primary button', 'bottom'), ('Lot', 'inv', 'link', 'center right'),
         ('Lots', 'inv', 'row button', 'center')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.pa .bt{height:26px;padding:0 11px;font-size:9.8px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs';
var LB=[['LB-69402','F3-06',56],['LB-69403','F3-07',56],['LB-69404','F4-01',40]];
var OT=['CV-1117','SH-12','Shrimp, raw, 12 x 2 lb',36,'Dec 3','F2-05'];
var RECENT=[['TR-2611A','BB-10','Dec 8','Nov 9, 2028',160],['TR-2611F','GP-20','Dec 8','Nov 2, 2028',180],['CV-1131','SH-12','Dec 5','Apr 4, 2027',72],['HM-1102','FF-30','Dec 4','Nov 2, 2027',90],['OP-1104','CT-40','Dec 4','May 28, 2027',112]];
var S,WO={0:[['Quarantined lots','1'],['Received this week','9 lots'],['Oldest hold','CV-1117, Dec 3'],['QA','M. Ruiz'],['Units','cs']],1:[['Lot','OP-1108'],['Item','CT-40'],['Vendor','Oakmere Poultry'],['Received','Dec 1, RT-2188'],['Expires','Jun 1, 2027'],['On hand','152 cs'],['QA','M. Ruiz']],2:[['Lot','OP-1108'],['Status after','Quarantined'],['Quantity','No change'],['Bins','No change'],['Labels','3'],['QA','M. Ruiz']],3:[['Lot','OP-1108'],['On hand','152 cs'],['Held by','M. Ruiz'],['Held on','Dec 8, 11:20'],['Expires','Jun 1, 2027'],['Vendor','Oakmere Poultry']],4:[['Held lots','2'],['Cases','188'],['Oldest','CV-1117, Dec 3'],['CV-1117 bin','F2-05'],['OP-1108 bins','F3-06, F3-07, F4-01'],['QA checked','CV-1117, Dec 7'],['QA','M. Ruiz'],['Units','cs']],5:[['CV-1117','Released'],['Released by','M. Ruiz'],['Released','Dec 8, 11:24'],['Still held','OP-1108'],['QA','M. Ruiz'],['Units','cs']]};
(function(){var x=[['Warehouse','Main warehouse'],['Site','Pellow Creek'],['Updated','Dec 8, 11:24']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function st(q){return q?cs('c-warn','Quarantined'):cs('c-info','Received');}
function lot(){return LB.reduce(function(a,x){return a+x[2];},0);}
function held(){return S.k>4?[]:[OT];}
function hcs(){return lot()+held().reduce(function(a,x){return a+x[3];},0);}
function f1(){return fb({lab:'Lot',id:'iq',v:'OP-1108',b:'b-sr',bt:'Search',done:S.k>0?'Found':'',ctx:'Lot number from the case label'});}
function lbRows(P,q){return LB.map(function(x,i){return P?[mo(x[0])+' <span class="mono">'+x[1]+'</span>',x[2]+' cs '+st(q),S.k===3?'new':'']:[mo(x[0]),'CT-40',mo('OP-1108'),mo(x[1]),'<span class="mono" id="q-'+i+'">'+x[2]+'</span>',st(q),{c:S.k===3?'new':''}];});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Lots'],t:'Lots',chip:null,scr:'Lots'});
  if(P)h=f1()+vl(RECENT.slice(0,3).map(function(r){return [r[0]+' <span class="mut">'+r[1]+'</span>',r[4]+' cs'];}))+xw([]);
  else h=f1()+tl([['Lots in stock','214'],['Received this week','9'],['Quarantined','1','hl'],['Labels','486']])+tbl({t:'Recently received',g:'72px 50px 60px 1fr 56px 70px',head:['Lot','SKU','Received','Expires','Qty','Status'],rows:RECENT.map(function(r){return [mo(r[0]),mo(r[1]),mo(r[2]),mo(r[3]),mo(r[4]),st(0)];})})+
   '<div class="two">'+kvc('Lot statuses',[['Received','In stock'],['Quarantined','On hold for review']])+kvc('Quality',[['QA','M. Ruiz'],['Held now','CV-1117']])+'</div>'+tbl({t:'Hold history',g:'60px 72px 1fr 80px',rows:[[mo('Dec 3'),mo('CV-1117'),'Status set to Quarantined',mo('M. Ruiz','mut')],[mo('Nov 19'),mo('HM-1022'),'Released from Quarantined',mo('M. Ruiz','mut')],[mo('Nov 18'),mo('HM-1022'),'Status set to Quarantined',mo('M. Ruiz','mut')]]});}
 else if(k===1||k===3){var q=k===3;setNav({m:'inv',bc:['Inventory',['Lots','cb-lt'],'OP-1108'],t:'Lot OP-1108',chip:q?['c-warn','Quarantined']:['c-info','Received'],scr:'Lot',back:1,pa:!q&&!P?'<button type="button" class="bt" id="b-q">Quarantine</button>':''});
  var tt=[['Labels','3'],['On Hand','<span id="oh">'+lot()+'</span>'],['Bins','3'],['Status','<span id="ls">'+(q?'Quarantined':'Received')+'</span>',q?'hl':'']];
  var ln='<button type="button" class="lnk" id="l-q">Quarantined Lots (2)</button>';
  if(P){h=vl(lbRows(true,q));h+=q?act('',ln):act('','<button type="button" class="cbn" id="b-q">Quarantine</button>');h+=xw([]);}
  else{h='<div class="fs">'+[['Item','CT-40, Chicken thighs, 40 lb case'],['Vendor','Oakmere Poultry'],['Received','Dec 1'],['Expires','Jun 1, 2027']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt)+
   tbl({t:'Labels',g:'70px 46px 66px 50px 1fr 90px',head:['Label #','SKU','Lot','Bin','Qty','Status'],rows:lbRows(false,q).concat([['Total','','','','<span class="mono" id="lt">'+lot()+'</span>','',{c:'tot'}]])});
   h+=q?act('OP-1108 and its 3 labels are Quarantined. 152 cases on hand, in the same bins.',ln,'ok'):act('Crushed cartons were found on LB-69404 at put away. Hold the whole lot while QA checks the other pallets.','','bad');
   h+=tbl({t:'History',g:'60px 1fr 80px',rows:[[mo('Dec 1'),'Received on RT-2188, PO-4398',mo('T. Okafor','mut')],[mo('Dec 1'),'Put away to F3-06, F3-07 and F4-01',mo('T. Okafor','mut')]].concat(q?[[mo('Dec 8'),'Status set to Quarantined',mo('M. Ruiz','mut'),{c:'new'}]]:[])});}}
 else if(k===2){setNav({m:'inv',bc:['Inventory',['Lots','cb-lt'],'OP-1108','Quarantine'],t:'Quarantine lot OP-1108',chip:['c-warn','Needs Review'],scr:'Review',back:1});
  var bq='<button type="button" class="bt pri" id="b-qq">Quarantine (3)</button>';
  if(P)h=vl(LB.map(function(x){return [mo(x[0])+' <span class="mono">'+x[1]+'</span>',st(0)+' to '+st(1)];}))+act('',bq)+xw([]);
  else h=tbl({t:'Labels to quarantine',sub:'<span id="rq">3</span> labels',g:'70px 50px 50px 1fr 90px',head:['Label #','Bin','Qty','Now','After'],rows:LB.map(function(x){return [mo(x[0]),mo(x[1]),mo(x[2]),st(0),st(1)];}).concat([['Total','',mo(lot()),'','',{c:'tot'}]])})+
   kvc('What changes',[['Lot status','Received to Quarantined'],['Label status','3 labels, Quarantined'],['Quantity','152 cs, no change'],['Bins','No change']])+act('Status only. Quantities and bins stay as they are, and the lot can be released later.',bq);}
 else{var rel=k===5;setNav({m:'inv',bc:['Inventory',['Lots','cb-lt'],'Quarantined'],t:'Lots',chip:null,scr:'Lots',back:1});
  var rows=[['OP-1108','CT-40','Chicken thighs, 40 lb case',lot(),'Dec 8',0]].concat(held().map(function(x){return [x[0],x[1],x[2],x[3],x[4],1];}));
  var tt=[['Quarantined lots','<span id="q-n">'+rows.length+'</span>'],['Cases on hold','<span id="q-c">'+hcs()+'</span>'],['Oldest hold',rel?'Dec 8':'Dec 3'],['Released today','<span id="q-r">'+(rel?1:0)+'</span>',rel?'ok':'']];
  if(P)h=g2(tt.slice(0,2))+vl(rows.map(function(r){return [r[0]+' <span class="mut">'+r[1]+'</span>',r[3]+' cs'+(r[5]?'<button type="button" class="bt" id="b-rl">Release</button>':'')];}).concat(rel?[['CV-1117 <span class="mut">SH-12</span>','36 cs, released','ok']]:[]))+xw([]);
  else{h=tl(tt)+'<div class="cd tb" style="--g:70px 46px 1fr 50px 56px 90px"><div class="otabs"><span>Received<i>214</i></span><span class="on">Quarantined<i>'+rows.length+'</i></span></div>'+
    '<div class="row h"><span>Lot</span><span>SKU</span><span>Item</span><span>Qty</span><span>Since</span><span></span></div>'+
    rows.map(function(r){return '<div class="row'+(r[5]?'':' new')+'"><span>'+mo(r[0])+'</span><span>'+mo(r[1])+'</span><span>'+r[2]+'</span><span>'+mo(r[3])+'</span><span>'+mo(r[4])+'</span><span>'+(r[5]?'<button type="button" class="bt" id="b-rl">Release</button>':st(1))+'</span></div>';}).join('')+
    '<div class="row tot"><span>Total</span><span></span><span></span><span class="mono" id="q-t">'+hcs()+'</span><span></span><span></span></div></div>';
   h+=rel?act('CV-1117 is released and off the Quarantined list: 36 cases in bin F2-05. OP-1108 stays Quarantined until QA is done.','','ok'):act('CV-1117 has been on hold since Dec 3. QA checked it on Dec 7.','');
   h+=tbl({t:'Hold history',g:'60px 72px 1fr 80px',rows:[[mo('Dec 3'),mo('CV-1117'),'Status set to Quarantined',mo('M. Ruiz','mut')],[mo('Dec 8'),mo('OP-1108'),'Status set to Quarantined',mo('M. Ruiz','mut')]].concat(rel?[[mo('Dec 8'),mo('CV-1117'),'Released from Quarantined',mo('M. Ruiz','mut'),{c:'new ok'}]]:[])});}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sr',target:function(){return $('b-sr');},prompt:'Find the lot',where:'below',run:function(){S.k=1;render();},
 after:['One lot in three bins, 152 cases','OP-1108 is Received: 56 + 56 + 40 = 152 cases on 3 labels.'],pc:'3 labels, 152 cases'},
{id:'q',target:function(){return $('b-q');},prompt:'Put the lot on hold',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Review the hold before it applies','3 labels go from Received to Quarantined. Quantities and bins do not change.'],pc:'3 labels to Quarantined'},
{id:'qq',target:function(){return $('b-qq');},prompt:'Quarantine the lot',where:'above',run:function(){S.k=3;render();},
 after:['The whole lot is on hold','OP-1108 and all 3 labels show Quarantined. Still 152 cases on hand.'],pc:'Lot and labels Quarantined'},
{id:'lq',target:function(){return $('l-q');},prompt:'See every held lot',where:'above',run:function(){S.k=4;render();},
 after:['Every held lot in one list','2 lots on the Quarantined tab: 152 + 36 = 188 cases.'],pc:'2 lots, 188 cases'},
{id:'rl',target:function(){return $('b-rl');},prompt:'Release the checked lot',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Released when it checks out','CV-1117 leaves the Quarantined list. 1 lot, 152 cases, stays on hold.'],pc:'CV-1117 released'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
