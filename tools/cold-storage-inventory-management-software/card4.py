"""Cold storage card 4: Split a pallet. The Serialized labels list, sorted by Age in days so the oldest pallet comes first, one
label opened, Split from its actions menu, 18 cases moved to a dock bin on a new label that keeps the lot and expiration, the new
label printed, and the Split out and Split in adjustments in the Adjustments list, inside the app shell.
Start: Inventory, Serialized, Active tab, newest label first (12 labels; the three turkey labels are 71452, 71437 and 71411,
15, 36 and 57 days old). Walkthrough: Age in days (oldest first: 71411 57 days, 71437 36, 71452 15), open 71411 (TK-2610, Oct 28,
2027, bin F3-01, 48 cs), Split (Split inventory dialog), Split 18 to DK-02 (quantity 18, bin DK-02), Save & print (71411 holds
30 cs, new label 71463 holds 18 cs, Split from #71411, label printed), Adjustments (ADJ-0190 Split in, ADJ-0189 Split out, both
Completed). 48 - 18 = 30, 30 + 18 = 48. Labels follow the product: Age in days, Split, Split inventory, Inventory label, New
inventory label, Save only, Save & print, Split from #. Sums in numbers_check.py."""
SUMMARY = 'Split a pallet (find the oldest pallet by Age in days, break it, and relabel the part you ship with the same lot and expiration)'
ARIA = 'Interactive product screen: sort the labels list by age, open the oldest turkey pallet, split 18 of its 48 cases to a dock bin, see the new label keep the lot and expiration, then see the Split out and Split in adjustments'
STEPS = 6
STUDIO = dict(lede='A typical pallet split and relabel, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Oldest lot first suggestion', 'Dock bin by door', 'Pallet label per order', 'Case pick sheet by aisle'],
              built_on='Labels, bins and adjustments', change='Adds the suggestion, rule or label you describe')
STORY = [('Serialized', 'inv', 'column header', 'top right'), ('Label detail', 'inv', 'link', 'top left'),
         ('Split inventory', 'inv', 'menu item', 'top right'), ('Split inventory', 'inv', 'field button', 'center'),
         ('Inventory split', 'inv', 'primary button', 'bottom right'), ('Adjustments', 'inv', 'sub nav tab', 'top left')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:33px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.hb2{border:0;background:none;font:inherit;font-size:9px;font-weight:600;color:#71717A;cursor:pointer;padding:2px 3px;margin:0 -3px;border-radius:4px;text-align:right}.hb2:hover,.hb2.fakehover{background:#F0F0F1;color:#18181B}.hb2.on{color:#18181B}'
 '.sb{display:flex;align-items:center;gap:8px}.nf{height:26px;display:flex;align-items:center;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-size:10px;color:#A1A1AA;width:150px}.nf.v{color:#27272A}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:150px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08);display:flex;flex-direction:column}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;height:26px;padding:0 8px;border-radius:5px;cursor:pointer}.amn button:hover,.amn button.fakehover{background:#F4F4F5}.amn button.dl{color:#B91C1C}.amn hr{border:0;border-top:1px solid #E4E4E7;margin:3px 0}'
 '.ff{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 10px}.ff>div{display:flex;flex-direction:column;gap:3px;min-width:0}.ff small{font-size:8.8px;color:#71717A}.ff .v{min-height:26px;display:flex;align-items:center;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-size:10px;color:#27272A;overflow:hidden;white-space:nowrap}.ff .v.m{font-family:var(--mn)}.ff .v.e{background:#fff;color:#A1A1AA}.ff .v.f{background:#fff;border-color:#18181B}'
 '.sp2{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sp2 .cd{padding:9px 12px;display:flex;flex-direction:column;gap:6px}.sp2 .ct2{font-size:10.4px;font-weight:600}.sp2 .ff{grid-template-columns:1fr 1fr}.sp2 .kvl{padding:0}'
 '.lbl{border:1px solid #A1A1AA;border-radius:6px;background:#fff;padding:9px 12px;display:flex;flex-direction:column;gap:3px;font-size:9.8px;box-shadow:2px 2px 0 #E4E4E7}.lbl b{font-family:var(--mn)}.lbl div:first-child b{font-size:13px}.lbl div{display:flex;justify-content:space-between;gap:8px}'
 '.shot.ph .ff{grid-template-columns:1fr 1fr;gap:5px 6px}.shot.ph .ff .v{min-height:26px}.shot.ph .dp{display:none}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .amn button{height:40px;font-size:11px}.shot.ph .lbl{padding:6px 10px}'
 '.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph .vl .vr{min-height:32px}.shot.ph .vl button.vr{min-height:34px}.shot.ph .lk{font-size:10.6px;height:30px}.shot.ph .sp2{grid-template-columns:1fr}.shot.ph .sb .nf{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .seg,.pg .sb,.pg .ff>div,.pg .amn>*,.pg .lbl,.pg .dh>*,.pg .df>*,.pg .ct2,.pg .sm';
var TK=[['71452','TK-12','Turkey breast roasts','TK-2612','Dec 1, 2027','F3-05',15,60],['71437','TK-12','Turkey breast roasts','TK-2611','Nov 12, 2027','F3-02',36,60],['71411','TK-12','Turkey breast roasts','TK-2610','Oct 28, 2027','F3-01',57,48]];
var OT=[['71461','CK-22','Chicken tenders','CT-2612','Dec 1, 2027','F1-06',2,72],['71460','SA-14','Salmon portions','MS-2612B','Feb 20, 2028','F1-03',4,60],['71459','ED-18','Edamame','ED-2611','Jan 15, 2028','F2-04',6,64],['71458','HB-16','Hash brown patties','HB-2612','Mar 2, 2028','F2-05',7,40],['71457','CK-22','Chicken tenders','CT-2612','Dec 1, 2027','F1-06',8,48],['71456','SA-14','Salmon portions','MS-2611A','Feb 9, 2028','F1-03',9,60],['71455','ED-18','Edamame','ED-2611','Jan 15, 2028','F2-04',10,64],['71453','CK-22','Chicken tenders','CT-2611','Nov 3, 2027','F1-04',14,96]];
var ALL=OT.concat(TK),SPL=18,NB='DK-02',NL='71463';
var AD=[['ADJ-0188','Dec 10','D. Okafor','Freezer 2',2,'Cycle count','Bin F2-04 count'],['ADJ-0187','Dec 9','M. Ortiz','Freezer 1',1,'Correction','Cracked case']];
var S,WO={0:[],1:[],2:[],3:[],4:[],5:[],6:[]};
wx([['Item','TK-12, turkey roasts'],['Location','Freezer 3'],['Status','Active'],['Lot','TK-2610'],['Site','Pellow Creek'],['Unit','cs'],['Tracking','Serialized'],['Created by','D. Okafor'],['Time zone','Central'],['Currency','USD'],['Date','Dec 10']]);
function rows(){return S.k===0?ALL:ALL.slice().sort(function(a,b){return b[6]-a[6];});}
function sub(on){return otabs([['Items','t-it'],['Serialized','t-se'],['Adjustments','t-ad'],'Activity'],on);}
function lblc(){return '<div class="lbl"><div><b id="lb-n">'+NL+'</b><span class="mono" id="lb-q">'+SPL+' cs</span></div><div><span>TK-12, lot <b id="lb-lot">'+TK[2][3]+'</b>, bin <b id="lb-bin">'+NB+'</b></span></div><div><span>Expires <b id="lb-exp">'+TK[2][4]+'</b></span></div></div>';}
function ffv(l,v,id,c){return '<div><small>'+l+'</small><span class="v'+(c?' '+c:'')+'"'+(id?' id="'+id+'"':'')+'>'+v+'</span></div>';}
function render(){var P=ph(),h='',k=S.k,o=TK[2];
 if(k<=1){setNav({m:'inv',bc:['Inventory','Serialized'],t:'Serialized',chip:null,scr:'Serialized'});
  var rs=rows(),s=k===1;
  h=sub(1)+'<div class="sb"><span class="nf">Search labels</span>'+seg([['Active'],['Quarantined'],['Depleted']],0)+'</div>';
  if(P)h+=seg([['Newest first'],['Age in days','h-age']],s?1:0)+vl(rs.slice(0,3).map(function(l,i){return ['<span id="r'+i+'">'+l[0]+'</span> <span class="mut">'+l[1]+'</span>','<span id="a'+i+'">'+l[6]+'</span> days, '+l[7]+' cs','',null,s&&i===0?'l-411':''];}))+xw([]);
  else h+=tbl({t:'Labels',sub:'Active, '+rs.length+' labels',g:'50px 1fr 66px 82px 42px 62px 62px 50px',head:['Label #','Item','Lot number','Expiration date','Bin','<button type="button" class="hb2'+(s?' on':'')+'" id="h-age">Age in days'+(s?' &#9660;':'')+'</button>','Qty in stock','Status'],
   rows:rs.map(function(l,i){var m=s&&l[0]==='71411';return ['<span class="mono" id="r'+i+'">'+(m?'<button type="button" class="lk" id="l-411">71411</button>':l[0])+'</span>',l[1]+' '+l[2],mo(l[3]),l[4],mo(l[5]),'<span class="mono" id="a'+i+'">'+l[6]+'</span>',mo(l[7]+' cs'),cs('c-ok','Active'),{c:m?'new':''}];})});}
 else if(k===2){setNav({m:'inv',bc:['Inventory',['Serialized','cb-se'],'Label #71411'],t:'Label #71411',chip:['c-ok','Active'],scr:'Label detail',back:1});
  var mn='<div class="mw"><div class="amn" role="menu"><button type="button" class="dp">Duplicate</button><button type="button" id="m-sp">Split</button><button type="button" class="dl dp">Delete</button></div></div>';
  var body='<div class="ff">'+ffv('Item','TK-12, turkey breast roasts')+ffv('Lot number',o[3],'d-lot','m')+ffv('Expiration date',o[4],'d-exp')+ffv('Bin',o[5],'d-bin','m')+ffv('Qty in stock',o[7]+' cs','d-q','m')+ffv('Status','Active')+'</div>';
  h=P?mn+vl([['Lot, bin','<span id="d-lot">'+o[3]+'</span>, <span id="d-bin">'+o[5]+'</span>'],['Expires','<span id="d-exp">'+o[4]+'</span>'],['Qty in stock','<b id="d-q">'+o[7]+' cs</b>']])+xw([]):'<div class="bdp">'+dlg({t:'Label #71411',x:'x-lb',body:mn+body})+'</div>';}
 else if(k===3||k===4){var f=k===4;setNav({m:'inv',bc:['Inventory',['Serialized','cb-se'],'Label #71411','Split'],t:P?'Split inventory':'Split inventory',chip:null,scr:'Split inventory',back:1});
  var left='<div class="cd"><div class="ct2">Inventory label '+o[0]+'</div><div class="kvl"><span>In stock</span><span id="s-src">'+o[7]+' cs</span></div><div class="kvl"><span>Bin</span><span>'+o[5]+'</span></div><div class="kvl"><span>Location</span><span>Freezer 3</span></div></div>';
  var fld='<div class="ff"><div><small>Quantity</small><span class="v m'+(f?' f':' e')+'" id="s-q">'+(f?SPL:'')+'</span></div><div><small>Bin</small><span class="v m'+(f?' f':' e')+'" id="s-b">'+(f?NB:'')+'</span></div></div>',fb2=f?'':'<button type="button" class="bt" id="b-fill">Split '+SPL+' to '+NB+'</button>';
  var right='<div class="cd"><div class="ct2">New inventory label</div>'+fld+fb2+'</div>';
  var ft='<button type="button" class="bt'+(f?'':' off')+'">Save only</button><button type="button" class="bt pri'+(f?'':' off')+'" id="b-sv">Save & print</button>';
  if(P)h='<div class="sm" style="font-size:9.6px;color:#52525B">Label '+o[0]+': <b id="s-src">'+o[7]+' cs</b>, bin '+o[5]+'</div>'+fld+act('',fb2+'<button type="button" class="bt pri'+(f?'':' off')+'" id="b-sv">Save & print</button>')+xw([]);
  else h='<div class="bdp">'+dlg({t:'Split inventory',sub:'Move part of this label to a new label',x:'x-sp',body:'<div class="sp2">'+left+right+'</div>',foot:ft})+'</div>';}
 else if(k===5){setNav({m:'inv',bc:['Inventory',['Serialized','cb-se'],'Label #71411','Inventory split'],t:'Inventory split',chip:null,scr:'Inventory split',back:1});
  var rem=o[7]-SPL;
  var res='<div class="kvl" style="padding:0"><span>Label 71411 now holds</span><span><b id="n-old">'+rem+' cs</b> in bin '+o[5]+'</span></div><div class="kvl" style="padding:0"><span>New label <b id="n-no">'+NL+'</b>, Split from #71411</span><span><b id="n-new">'+SPL+' cs</b> in bin '+NB+'</span></div>';
  h=sub(1)+(P?vl([['71411','<b id="n-old">'+rem+' cs</b>, '+o[5]],[NL+' <small>from #71411</small>','<b id="n-new">'+SPL+' cs</b>, '+NB],['Lot, expires','<span id="lb-lot">'+o[3]+'</span>, <span id="lb-exp">'+o[4]+'</span>']])+xw([]):'<div class="bdp">'+dlg({t:'Inventory split',body:res+lblc()})+'</div>');}
 else{setNav({m:'inv',bc:['Inventory','Adjustments'],t:'Adjustments',chip:null,scr:'Adjustments'});
  var nw=[['ADJ-0190','Dec 10','D. Okafor','Dock 1',1,'Split in','Label 71463, '+SPL+' cs'],['ADJ-0189','Dec 10','D. Okafor','Freezer 3',1,'Split out','Label 71411, '+SPL+' cs']];
  h=sub(2);
  if(P)h+=vl(nw.concat(AD.slice(0,1)).map(function(a,i){return [a[0]+' <span class="mut">'+a[5]+'</span>',cs('c-ok','Completed')+' '+a[4]];}))+xw([]);
  else h+=otabs(['All','Completed','Draft'],0)+tbl({t:'Adjustments',g:'62px 44px 66px 62px 58px 36px 72px 1fr',head:['Adjustment #','Date','Status','Created by','Location','Items','Reason','Notes'],
   rows:nw.concat(AD).map(function(a,i){return ['<span class="mono" id="j-'+i+'">'+a[0]+'</span>',mo(a[1]),cs('c-ok','Completed'),a[2],a[3],mo(a[4]),'<span id="jr-'+i+'">'+a[5]+'</span>',a[6],{c:i<2?'new':''}];})});}
 if(P&&h.indexOf('class="xw')<0&&h.indexOf('class="bdp')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'age',target:function(){return $('h-age');},prompt:'Sort by Age in days',where:function(){return ph()?'below':'left';},run:function(){S.k=1;render();},
 after:['The oldest pallet comes first','71411 is 57 days old, then 71437 at 36 days and 71452 at 15 days.'],pc:'71411, 57 days old'},
{id:'lb',target:function(){return $('l-411');},prompt:'Open the oldest pallet',where:function(){return ph()?'below':'right';},run:function(){S.k=2;render();},
 after:['48 cases, and the order needs 18','Label 71411: lot TK-2610, expires Oct 28, 2027, bin F3-01.'],pc:'Label 71411, 48 cs'},
{id:'sp',target:function(){return $('m-sp');},prompt:'Split',where:function(){return ph()?'above':'left';},run:function(){S.k=3;render();},
 after:['Break the pallet','Split inventory: 48 cases on label 71411, and a new label to fill in.'],pc:'Split inventory'},
{id:'fl',target:function(){return $('b-fill');},prompt:'Fill in the new label',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['18 cases to the dock bin','The new label takes 18 cases into bin DK-02.'],pc:'18 cs to DK-02'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save & print',where:'above',run:function(){S.k=5;render();},
 after:['The new label keeps lot and expiration','71411 holds 30 cases. New label 71463 holds 18 cases, lot TK-2610, expires Oct 28, 2027.'],pc:'30 cs left, 18 cs new'},
{id:'ad',target:function(){return $('t-ad');},prompt:'Open Adjustments',where:function(){return ph()?'below':'below';},run:function(){S.k=6;render();},
 after:['Split out and split in are logged','ADJ-0189 (Split out) and ADJ-0190 (Split in) are both Completed.'],pc:'ADJ-0189 and ADJ-0190'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
