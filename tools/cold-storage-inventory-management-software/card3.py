"""Cold storage card 3: Hold a damaged pallet label and release it after inspection. The item window for CK-22 on its
Inventory tab (In stock, Expected, Committed, Available above a table of labels), one label opened from the table, its Status set to
Quarantined and saved with Update, then set back to Active after the inspection, inside the app shell.
Start: Inventory, Items, CK-22 Inventory tab, Active tab: 380 cs in stock, 0 expected, 100 committed, 280 available; 6 labels.
Walkthrough: open label 71204 (24 cs, bin F1-04, Notes about crushed cartons, Update disabled), Quarantined (Update enabled),
Update (Available 380 - (24 + 100) = 256 cs, the Active tab holds 5 labels, 356 cs), Active (notes add the inspection),
Update (Available 280 cs again), Close (all 6 labels back, 380 cs). Labels follow the product: Status Active or
Quarantined, Update, Available = In stock - (Quarantined + Committed). Sums in numbers_check.py."""
SUMMARY = 'Hold a damaged pallet label and release it after inspection (set one label to Quarantined and watch Available drop, then set it back to Active)'
ARIA = 'Interactive product screen: open one pallet label of chicken tenders, set its status to Quarantined and see Available drop from 280 to 256 cases, then set it back to Active after the inspection and see Available return to 280'
STEPS = 6
STUDIO = dict(lede='A typical hold and release, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Hold reason list', 'QA sign off field', 'Hold a whole lot at once', 'Hold notice email'],
              built_on='Labels, items and statuses', change='Adds the reason, field or action you describe')
STORY = [('Label detail', 'inv', 'link', 'center left'), ('Label detail', 'inv', 'segmented option', 'top right'),
         ('Label held', 'inv', 'dialog button', 'bottom right'), ('Label held', 'inv', 'segmented option', 'top right'),
         ('Label released', 'inv', 'primary button', 'bottom right'), ('Item inventory', 'inv', 'close icon', 'top right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:30px}.dlg .tb .row:not(.h){min-height:41px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.stk{position:relative}.ov{position:absolute;left:8%;right:8%;top:150px;z-index:3}.vb{position:absolute;inset:0;background:rgba(24,24,27,.38);border-radius:10px;z-index:2}.ov .dlg{box-shadow:0 14px 40px rgba(0,0,0,.28)}'
 '.ff{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 10px}.ff>div{display:flex;flex-direction:column;gap:3px;min-width:0}.ff small{font-size:8.8px;color:#71717A}.ff .v{min-height:26px;display:flex;align-items:center;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-size:10px;color:#27272A;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.ff .w{grid-column:1/-1}.ff .v.m{font-family:var(--mn)}'
 '.ok2{font-size:9.6px;color:#166534;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:6px;padding:4px 9px}'
 '.shot.ph .ff{grid-template-columns:1fr 1fr;gap:5px 6px}.shot.ph .ff .v{min-height:24px;font-size:9.4px}.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph .vl .vr{min-height:30px}.shot.ph .vl button.vr{min-height:34px}.shot.ph .lk{font-size:10.6px;height:30px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .seg,.pg .ff>div,.pg .ok2,.pg .dh>*,.pg .df>*';
var CK=[['71190','CT-2609','Sep 14, 2027','F1-02',60],['71204','CT-2611','Nov 3, 2027','F1-04',24],['71213','CT-2611','Nov 3, 2027','F1-04',96],['71220','CT-2612','Dec 1, 2027','F1-06',72],['71236','CT-2612','Dec 1, 2027','F1-06',48],['71249','CT-2701','Jan 12, 2028','F1-07',80]];
var COM=100,EXPD=0,N1='Crushed cartons found at put away',N2='Crushed cartons found at put away. Inspected Dec 10, product sound.';
var S,WO={0:[],1:[],2:[],3:[],4:[],5:[],6:[]};
wx([['Item','CK-22, chicken tenders'],['Tracking','Serialized'],['Unit','cs'],['Location','Freezer 1'],['Site','Pellow Creek'],['Label','71204'],['Lot','CT-2611'],['Time zone','Central'],['Currency','USD'],['Counted by','D. Okafor']]);
function held(){return S.k===3||S.k===4;}
function inStock(){return CK.reduce(function(a,l){return a+l[4];},0);}
function qn(){return held()?CK[1][4]:0;}
function avail(){return inStock()-(qn()+COM);}
function lbs(){return CK.filter(function(l){return !(held()&&l[0]==='71204');});}
function pend(){return S.k===2||S.k===3?'Quarantined':'Active';}
function notes(){return S.k>=4?N2:N1;}
function tiles(){return [['In stock',inStock()+' cs','', 'h-is'],['Expected',EXPD+' cs','','h-ex'],['Committed',COM+' cs','','h-co'],['Available',avail()+' cs','','h-av']];}
function stChip(l){return cs('c-ok','Active');}
function lblTbl(){var a=lbs();return tbl({t:'Labels',sub:'Active',g:'52px 70px 82px 52px 56px 56px',head:['Label #','Lot number','Expiration date','Bin','Qty in stock','Status'],
  rows:a.map(function(l){return [l[0]==='71204'?'<button type="button" class="lk" id="l-204">71204</button>':mo(l[0]),mo(l[1]),l[2],mo(l[3]),mo(l[4]+' cs'),stChip(l),{c:S.k===5&&l[0]==='71204'?'new':''}];}).concat([['Active','<span id="ac-l">'+a.length+'</span> labels','','','<span class="mono" id="ac-c">'+a.reduce(function(s,l){return s+l[4];},0)+' cs</span>','',{c:'tot'}]])});}
function lbl2(){var q=pend()==='Quarantined';var dirty=(S.k===2)||(S.k===4);
  var body=(S.k===3||S.k===5?'<div class="ok2" id="u-ok">This inventory has been updated successfully.</div>':'')+'<div class="ff"><div><small>Status</small>'+seg([['Active','t-a'],['Quarantined','t-q']],q?1:0)+'</div><div><small>Lot number</small><span class="v m" id="d-lot">'+CK[1][1]+'</span></div><div><small>Expiration date</small><span class="v" id="d-exp">'+CK[1][2]+'</span></div><div><small>Bin</small><span class="v m" id="d-bin">'+CK[1][3]+'</span></div><div><small>Qty in stock</small><span class="v m" id="d-q">'+CK[1][4]+' cs</span></div><div class="w"><small>Notes</small><span class="v" id="d-nt">'+notes()+'</span></div></div>';
  return {t:'Label #71204',x:'x-lb',body:body,foot:'<button type="button" class="bt pri'+(dirty?'':' off')+'" id="b-up">Update</button>',dirty:dirty,q:q};}
function render(){var P=ph(),h='',k=S.k;
 var bcb=['Inventory',['Items','cb-it'],'CK-22'];
 if(k===0||k===6){setNav({m:'inv',bc:bcb,t:P?'CK-22':'CK-22 Chicken tenders',chip:null,scr:'Item inventory'});
  if(P)h=g2(tiles())+vl(CK.slice(0,3).map(function(l){return [(l[0]==='71204'?'<button type="button" class="lk" id="l-204">71204</button>':l[0])+' <span class="mut">'+l[1]+'</span>',l[4]+' cs '+stChip(l)];}))+xw([]);
  else h='<div class="bdp">'+dlg({t:'CK-22',sub:'Chicken tenders',x:'x-it',body:otabs(['Details','Inventory','Sales','Purchasing','History'],1)+tl(tiles())+lblTbl()})+'</div>';}
 else{var d=lbl2(),bc2=bcb.concat(['Label #71204'+(k>=3?', '+(k===5?'Active':'Quarantined'):'')]);
  setNav({m:'inv',bc:bc2,t:P?'Label #71204':'Label #71204',chip:k>=3&&k<5?['c-warn','Quarantined']:['c-ok','Active'],scr:k<=2?'Label detail':k<=4?'Label held':'Label released',back:1});
  if(P)h=(k===3||k===5?'<div class="ok2" id="u-ok">This inventory has been updated successfully.</div>':'')+seg([['Active','t-a'],['Quarantined','t-q']],d.q?1:0)+vl([['Available, CK-22','<b id="h-av">'+avail()+' cs</b>','tot'],['Lot, bin, qty','<span id="d-lot">'+CK[1][1]+'</span>, <span id="d-bin">'+CK[1][3]+'</span>, <span id="d-q">'+CK[1][4]+' cs</span>'],['Notes','<small id="d-nt">'+(S.k>=4?'Inspected Dec 10':'Crushed cartons')+'</small>']])+act('','<button type="button" class="bt pri'+(d.dirty?'':' off')+'" id="b-up">Update</button><button type="button" class="bt" id="x-lb" style="margin-left:8px">Close</button>')+xw([]);
  else h='<div class="stk"><div class="bdp">'+dlg({t:'CK-22',sub:'Chicken tenders',body:otabs(['Details','Inventory','Sales','Purchasing','History'],1)+tl(tiles())+lblTbl()})+'<div class="vb"></div></div><div class="ov">'+dlg({t:d.t,x:d.x,body:d.body,foot:d.foot})+'</div></div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'lb',target:function(){return $('l-204');},prompt:'Open the damaged pallet',where:function(){return ph()?'above':'right';},run:function(){S.k=1;render();},
 after:['One pallet with crushed cartons','Label 71204: 24 cases in bin F1-04, lot CT-2611. The notes say what was found.'],pc:'Label 71204, 24 cs'},
{id:'q',target:function(){return $('t-q');},prompt:'Set the status to Quarantined',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Put it on hold','Status is Quarantined. Nothing is saved until you click Update.'],pc:'Quarantined, not saved yet'},
{id:'up',target:function(){return $('b-up');},prompt:'Update',where:'above',run:function(){S.k=3;render();},
 after:['Held stock leaves Available','Available is 380 - (24 + 100) = 256 cases. The Active tab holds 5 labels.'],pc:'Available 256 cs'},
{id:'a',target:function(){return $('t-a');},prompt:'Set the status back to Active',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Inspected, so set it back','The notes now say the pallet was inspected on Dec 10 and the product is sound.'],pc:'Active, not saved yet'},
{id:'up2',target:function(){return $('b-up');},prompt:'Update',where:'above',run:function(){S.k=5;render();},
 after:['Released, available again','Available is back to 380 - (0 + 100) = 280 cases.'],pc:'Available 280 cs'},
{id:'x',target:function(){return $('x-lb');},prompt:'Close the label',where:function(){return ph()?'above':'left';},run:function(){S.k=6;render();},
 after:['All six pallets are back','60 + 24 + 96 + 72 + 48 + 80 = 380 cases in stock, 280 available.'],pc:'6 labels, 380 cs'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
