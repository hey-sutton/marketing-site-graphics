"""Cold storage card 2: Count a freezer with a bulk adjustment. The New adjustment dialog for Freezer 2: two pallets in bin
F2-04 are scanned, the counted quantities are typed as Set to, one reason covers the whole adjustment, and Create adjustment
logs it. The Adjustments list and the labels list then show the count, inside the app shell.
Start: Inventory, Adjustments, New adjustment, Select inventory step for Freezer 2 (6 labels, nothing selected). Walkthrough:
Scan (71290 CK-22 48 cs and 71318 HB-16 30 cs are selected, 71301 matched so it is left out), Next (Set quantities & submit,
Adjust by 0), Set to (counted 45 and 32: -3 and +2, net -1), Cycle count (reason, notes Bin F2-04 count), Create adjustment
(ADJ-0188, Completed, 2 items), Serialized (bin F2-04: 45 + 64 + 32 = 141 cs, was 48 + 64 + 30 = 142). Labels follow the
product: New adjustment, Location, Select inventory, Set quantities & submit, Adjust by, Set to, Adjustment reason, Notes,
Create adjustment. Sums in numbers_check.py."""
SUMMARY = 'Count a freezer with a bulk adjustment (scan the pallets that are off, type what you counted, give one reason, and the count is logged as an adjustment)'
ARIA = 'Interactive product screen: in the New adjustment dialog for Freezer 2, scan two pallets in bin F2-04, set the counted quantities, choose the reason Cycle count, create the adjustment and see the labels list match the count'
STEPS = 6
STUDIO = dict(lede='A typical freezer count, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Count schedule by freezer', 'Variance over 5% alert', 'Second count rule', 'Count sheet by aisle'],
              built_on='Adjustments, labels, bins and locations', change='Adds the schedule, alert or sheet you describe')
STORY = [('Select inventory', 'inv', 'field button', 'top'), ('Set quantities', 'inv', 'dialog button', 'bottom right'),
         ('Set quantities', 'inv', 'segmented option', 'top left'), ('Set quantities', 'inv', 'segmented option', 'center right'),
         ('Adjustments', 'inv', 'primary button', 'bottom right'), ('Serialized', 'inv', 'sub nav tab', 'top left')]

CSS = (
 '.shot.ph.nar .fb~.vl .vr{min-height:26px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:30px}.dlg .tb .row:not(.h){min-height:39px}.sm{font-size:9.6px;color:#52525B}.sm b{color:#18181B;font-family:var(--mn)}'
 '.stpr{display:flex;gap:6px;align-items:center;font-size:9.6px;color:#71717A;white-space:nowrap}.stpr b{color:#18181B;font-weight:600}.stpr i{font-style:normal;width:14px;height:14px;border-radius:50%;display:inline-grid;place-items:center;font-size:8.4px;background:#E4E4E7;color:#52525B;margin-right:3px}.stpr .on i{background:#18181B;color:#fff}.stpr .dn i{background:#DCFCE7;color:#166534}'
 '.cbx{width:12px;height:12px;border:1.5px solid #A1A1AA;border-radius:3px;display:inline-block;box-sizing:border-box;vertical-align:middle}.cbx.on{background:#18181B;border-color:#18181B;box-shadow:inset 0 0 0 2px #fff}'
 '.nf{height:26px;display:flex;align-items:center;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-size:10px;color:#27272A}.nf.e{color:#A1A1AA}.sb{display:flex;align-items:center;gap:8px}.sb .nf{width:150px}'
 '.rw{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap}.rw>div{display:flex;flex-direction:column;gap:3px}.rw small{font-size:8.8px;color:#71717A}'
 '.shot.ph .dlg .sub,.shot.ph .dlg .dh .sub{display:none}.shot.ph .rw{gap:5px}.shot.ph .nf{height:30px}.shot.ph .sb .nf{width:auto;flex:1}.shot.ph .df .tx{display:none}.shot.ph .rw .seg{flex:1}'
 '.shot.ph .vl .vr{min-height:30px}.shot.ph .vl button.vr{min-height:30px}.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .seg,.pg .stpr,.pg .rw>div,.pg .sm,.pg .nf,.pg .sb,.pg .dh>*,.pg .df>*';
var FZ=[['71244','Salmon portions','SA-14','F2-01',60],['71262','Turkey breast roasts','TK-12','F2-02',40],['71275','Chicken tenders','CK-22','F2-03',36],['71290','Chicken tenders','CK-22','F2-04',48],['71301','Edamame','ED-18','F2-04',64],['71318','Hash brown patties','HB-16','F2-04',30]];
var CNT={'71290':45,'71318':32};
var ADJ=[['ADJ-0188','Dec 10','D. Okafor','Freezer 2',2,'Cycle count','Bin F2-04 count'],['ADJ-0187','Dec 9','M. Ortiz','Freezer 1',1,'Correction','Cracked case'],['ADJ-0186','Dec 8','D. Okafor','Freezer 3',3,'Correction','Recount aisle 4'],['ADJ-0185','Dec 5','M. Ortiz','Freezer 1',1,'Correction','Label rescan']];
var S,WO={0:[],1:[],2:[],3:[],4:[],5:[['Adjustments this week','4'],['Last count','Freezer 3, Dec 8']],6:[['Bin','F2-04'],['Last adjustment','ADJ-0188']]};
wx([['Location','Freezer 2'],['Created by','D. Okafor'],['Reason','Cycle count'],['Counted by','D. Okafor'],['Site','Pellow Creek'],['Unit','cs'],['Tracking','Serialized'],['Time zone','Central'],['Currency','USD'],['Last count','Freezer 3, Dec 8']]);
function fq(l){return l[4];}
function cnt(l){return (S.k>=3&&CNT[l[0]]!=null)?CNT[l[0]]:l[4];}
function chg(l){return cnt(l)-l[4];}
function sg(n){return (n>0?'+':'')+n;}
function bin(){return FZ.filter(function(l){return l[3]==='F2-04';});}
function sel(){return S.k>=1?bin().filter(function(l){return CNT[l[0]]!=null;}):[];}
function sub(on){return otabs([['Items','t-it'],['Serialized','t-se'],['Adjustments','t-ad'],'Activity'],on);}
function stp(n){return '<div class="stpr">'+['Location','Select inventory','Set quantities & submit'].map(function(t,i){return '<span class="'+(i<n?'dn':i===n?'on':'')+'"><i>'+(i<n?'&#10003;':i+1)+'</i>'+(i===n?'<b>'+t+'</b>':t)+'</span>';}).join('')+'</div>';}
function foot(lg,id,txt,off){return (lg&&!ph()?'<span class="tx">This adjustment will be logged with your name and today\'s date.</span>':'')+'<button type="button" class="bt">Back</button><button type="button" class="bt pri'+(off?' off':'')+'" id="'+id+'">'+txt+'</button>';}
function dd(o,b){return ph()?o.body+act('',b.replace('<button type="button" class="bt">Back</button>','')):'<div class="bdp">'+dlg(o)+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<=1){setNav({m:'inv',bc:['Inventory','Adjustments','New adjustment'],t:'New adjustment',chip:null,scr:'Select inventory'});
  var s=sel(),rows=(P?bin():FZ);
  var body=(P?'<div class="sm">Step 2 of 3, <b>Select inventory</b> at Freezer 2</div>':stp(1)+'<div class="sm">Select inventory at <b>Freezer 2</b>. Only inventories at the selected location can be adjusted.</div>')+
   fb({lab:'Scan label',id:'iq',v:'71290, 71318',b:'b-sc',bt:'Scan',done:k?'Scanned':''})+
   (P?'<div class="sm"><b id="sel-n">'+s.length+'</b> items selected</div>'+vl(rows.map(function(l){var on=s.indexOf(l)>=0;return ['<span class="cbx'+(on?' on':'')+'"></span> '+l[0]+' <span class="mut">'+l[2]+'</span>',l[4]+' cs'];})):tbl({t:'Labels at Freezer 2',sub:'<span id="sel-n">'+s.length+'</span> items selected',g:'20px 1fr 52px 52px 52px 60px',head:['','Item','Label #','SKU','Bin','Qty in stock'],
    rows:rows.map(function(l){var on=s.indexOf(l)>=0;return ['<span class="cbx'+(on?' on':'')+'"></span>',l[1],mo(l[0]),mo(l[2]),mo(l[3]),mo(l[4]+' cs'),{c:on?'new':''}];})}));
  h=dd({t:'New adjustment',sub:'for a count, correction, or reconciliation',x:'x-n',body:body,foot:foot(0,'b-nx','Next',!k)},foot(0,'b-nx','Next',!k));}
 else if(k<=4){setNav({m:'inv',bc:['Inventory','Adjustments','New adjustment','Set quantities'],t:'New adjustment',chip:null,scr:'Set quantities'});
  var s2=sel(),net=s2.reduce(function(a,l){return a+chg(l);},0),done=k===4;
  var body2=(P?'<div class="sm">Step 3 of 3, <b>Set quantities & submit</b></div>':stp(2))+
   '<div class="rw"><div><small>Adjustment type</small>'+seg([['Adjust by'],['Set to','t-st']],k>=3?1:0)+'</div><div><small>Adjustment reason</small>'+seg([['Correction'],['Cycle count','r-cc']],done?1:-1)+'</div>'+(P?'':'<div><small>Notes (optional)</small><span class="nf'+(done?'':' e')+'" style="width:150px">'+(done?'Bin F2-04 count':'Notes')+'</span></div>')+'</div>'+
   (P?vl(s2.map(function(l,i){return [l[0]+' <span class="mut">'+l[2]+'</span>','<small>was '+l[4]+'</small> <b id="nq-'+i+'">'+cnt(l)+'</b>'];})):tbl({t:'Quantities',sub:'Freezer 2, bin F2-04',g:'56px 1fr 62px 74px 62px',head:['Label #','Item','Qty before','Adjustment','New quantity'],rows:s2.map(function(l,i){return [mo(l[0]),l[2]+' '+l[1],mo(l[4]+' cs'),mo(k>=3?'Set to '+cnt(l):'Adjust by 0'),'<span class="mono" id="nq-'+i+'">'+cnt(l)+'</span>'];})}))+
   (k>=3?'<div class="sm">Change: <b id="ch-0">'+sg(chg(s2[0]))+'</b> on '+s2[0][0]+', <b id="ch-1">'+sg(chg(s2[1]))+'</b> on '+s2[1][0]+'. Net <b id="net">'+sg(net)+'</b> cs.</div>':'')+(P?'<div class="sm">This adjustment will be logged with your name and today\'s date.</div>':'');
  h=dd({t:'New adjustment',sub:'for a count, correction, or reconciliation',x:'x-n',body:body2,foot:foot(1,'b-cr','Create adjustment',!done)},foot(1,'b-cr','Create adjustment',!done));}
 else if(k===5){setNav({m:'inv',bc:['Inventory','Adjustments'],t:'Adjustments',chip:null,scr:'Adjustments'});
  h=sub(2)+act('Successfully created inventory adjustment.','','ok');
  if(P)h+=vl(ADJ.slice(0,3).map(function(a,i){return [a[0]+' <span class="mut">'+a[3]+'</span>',(i?'':'<span id="a-i">'+a[4]+'</span> items ')+cs('c-ok','Completed')];}))+xw([]);
  else h+='<div class="cd tb" style="--g:62px 44px 66px 62px 58px 36px 72px 1fr">'+otabs(['All','Completed','Draft'],0)+'<div class="row h"><span>Adjustment #</span><span>Date</span><span>Status</span><span>Created by</span><span>Location</span><span>Items</span><span>Reason</span><span>Notes</span></div>'+
   ADJ.map(function(a,i){return '<div class="row'+(i?'':' new')+'"><span>'+mo(a[0])+'</span><span>'+mo(a[1])+'</span><span>'+cs('c-ok','Completed')+'</span><span>'+a[2]+'</span><span>'+a[3]+'</span><span class="mono"'+(i?'':' id="a-i"')+'>'+a[4]+'</span><span>'+a[5]+'</span><span>'+a[6]+'</span></div>';}).join('')+'</div>';}
 else{setNav({m:'inv',bc:['Inventory','Serialized'],t:'Serialized',chip:null,scr:'Serialized'});
  var b=bin();
  h=sub(1)+'<div class="sb"><span class="nf">Search: F2-04</span>'+seg([['Active'],['Quarantined'],['Depleted']],0)+'</div>';
  if(P)h+=vl(b.map(function(l,i){return [l[0]+' <span class="mut">'+l[2]+'</span>','<span id="e-'+i+'">'+cnt(l)+'</span> cs'];}))+act('Bin F2-04: <b id="bt">'+b.reduce(function(a,l){return a+cnt(l);},0)+'</b> cs','','ok')+xw([]);
  else h+='<div class="cd tb" style="--g:64px 1fr 56px 70px 62px">'+'<div class="ct">Labels<span class="mut">Active</span></div><div class="row h"><span>Label #</span><span>Item</span><span>Bin</span><span>Qty in stock</span><span>Status</span></div>'+
   b.map(function(l,i){return '<div class="row'+(CNT[l[0]]!=null?' new':'')+'"><span>'+mo(l[0])+'</span><span>'+l[2]+' '+l[1]+'</span><span>'+mo(l[3])+'</span><span class="mono" id="e-'+i+'">'+cnt(l)+' cs</span><span>'+cs('c-ok','Active')+'</span></div>';}).join('')+'</div>'+
   act('Bin F2-04 holds '+b.map(function(l){return cnt(l);}).join(' + ')+' = <b id="bt">'+b.reduce(function(a,l){return a+cnt(l);},0)+'</b> cs. It held 142 cs before the count.','','ok');}
 if(P&&h.indexOf('class="xw')<0&&h.indexOf('class="bdp')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sc',target:function(){return $('b-sc');},prompt:'Scan the pallets that are off',where:function(){return ph()?'above':'below';},run:function(){S.k=1;render();},
 after:['Scan the pallets that are off','Labels 71290 and 71318 are selected. 71301 matched its count, so it stays out.'],pc:'2 items selected'},
{id:'nx',target:function(){return $('b-nx');},prompt:'Next',where:'above',run:function(){S.k=2;render();},
 after:['Nothing changes until you submit','Qty before 48 and 30. Adjust by 0, so the new quantity is the same.'],pc:'Set quantities & submit'},
{id:'st',target:function(){return $('t-st');},prompt:'Type what you counted',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Type what you counted','Counted 45 and 32: changes of -3 and +2, net -1 case.'],pc:'-3 and +2, net -1'},
{id:'cc',target:function(){return $('r-cc');},prompt:'Choose the reason',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['Every adjustment has a reason','Cycle count, with the note Bin F2-04 count.'],pc:'Reason: Cycle count'},
{id:'cr',target:function(){return $('b-cr');},prompt:'Create adjustment',where:'above',run:function(){S.k=5;render();},
 after:['The count is in the adjustment list','ADJ-0188 is Completed: 2 items at Freezer 2, reason Cycle count.'],pc:'ADJ-0188, Completed'},
{id:'se',target:function(){return $('t-se');},prompt:'Open Serialized',where:function(){return ph()?'above':'below';},run:function(){S.k=6;render();},
 after:['Freezer 2 now matches the count','Bin F2-04 holds 45 + 64 + 32 = 141 cases.'],pc:'Bin F2-04, 141 cs'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
