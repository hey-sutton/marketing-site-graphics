"""Field service card 3: Count a truck with the New adjustment wizard. The wizard is open on Location: Truck 6, Next, the
six items at Truck 6, the three that are off ticked, Next (Set quantities and submit: Set to 5, 10 and 2), the reason
Used on job (a reason the company added to its list), Create adjustment, and ADJ-0074 is in the Adjustments list with the
name of the person who made it, inside the app shell. Every truck is its own location, so the wizard picks it first.
Start: Inventory, Adjustments, the New adjustment wizard on Location (the click on New adjustment is not a step).
Counts: CAP-455 5 - 7 = -2, FLT-1625 10 - 16 = -6, IGN-HS2 2 - 3 = -1, net -9 ea. Sums in numbers_check.py."""
import numbers_check as N  # noqa: F401

SUMMARY = 'Count a truck (the New adjustment wizard for Truck 6, three counted items set, one reason, and the adjustment in the log)'
ARIA = 'Interactive product screen: pick Truck 6 in the New adjustment wizard, select the three items that are off, set what was counted, choose a reason and create the adjustment'
STEPS = 6
STUDIO = dict(lede='A typical truck count, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Count reminder by truck', 'Variance report by tech', 'Job number on each adjustment', 'Reason list for trucks'],
              built_on='Adjustments, locations and reasons', change='Adds the reminder, field or report you describe')
STORY = [('Location', 'inv', 'location card', 'top left'), ('Select inventory', 'inv', 'dialog button', 'bottom right'),
         ('Select inventory', 'inv', 'checkbox rows', 'center left'), ('Set quantities', 'inv', 'dialog button', 'bottom right'),
         ('Set quantities', 'inv', 'option', 'center'), ('Adjustments', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt,.ct .bt{padding:3px 9px;font-size:9.6px}.bt:disabled{opacity:.4;cursor:default}.tb .row{min-height:30px}.tb .row span{min-width:0}'
 '.sel3{border-radius:6px;cursor:pointer}.sel3 .row{border-top:1px solid #F0F0F1}.sel3.on{background:#FAFAFA}.sel3:hover,.sel3.fakehover{background:#F4F4F5}'
 '.qb{display:inline-flex;align-items:center;justify-content:flex-end;height:22px;min-width:44px;padding:0 8px;border:1px solid #E4E4E7;border-radius:6px;background:#F4F4F5;font-family:var(--mn);font-size:10px;color:#52525B}'
 '.red{color:#B91C1C}.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.shot.ph .vl .vr .qb{height:26px}.shot.ph .vl button.vr,.shot.ph .vl div.vr{min-height:36px}.shot.ph .selw .vr{min-height:40px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl div.vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .fl,.pg .lcd,.pg .wz,.pg .dlg .db>*,.pg .dlg .ft>*,.pg .opts button,.pg .sel3,.pg .hp,.pg .dlg .ct';
var LOC=[['Main shop',5],['Truck 2',1],['Truck 4',1],['Truck 6',1]];
var T=[['CAP-455','Run capacitor, 45/5 MFD','TRK6',7,'ea',5],['FLT-1625','Pleated filter, 16x25x1','TRK6',16,'ea',10],['IGN-HS2','Hot surface igniter','TRK6',3,'ea',2],['CON-30A','Contactor, 30 A, 1 pole','TRK6',5,'ea',5],['CU-38','Copper tube, 3/8 in','TRK6',60,'ft',60],['TSP-7','Thermostat, 7 day programmable','TRK6',2,'ea',2]];
var ADJ=[['ADJ-0074','Dec 10','D. Reyes','Truck 6',3,'Used on job','Weekly truck count'],['ADJ-0073','Dec 8','M. Okafor','Main shop',4,'Correction','Shelf C recount'],['ADJ-0072','Dec 3','D. Reyes','Truck 4',2,'Used on job','Weekly truck count']];
var OLDA=[['ADJ-0071','Nov 26','M. Okafor','Truck 2',3,'Used on job','Weekly truck count'],['ADJ-0070','Nov 24','D. Reyes','Main shop',6,'Cycle count','Aisle B count'],['ADJ-0069','Nov 19','M. Okafor','Truck 6',2,'Used on job','Weekly truck count'],['ADJ-0068','Nov 17','D. Reyes','Main shop',1,'Correction','Bin A-12 fix']];
function adjt(rows,hi){return '<div class="cd tb" style="--g:62px 46px 70px 74px 60px 36px 76px 1fr"><div class="otabs"><span class="on">All</span></div><div class="row h"><span>Adjustment</span><span>Date</span><span>Status</span><span>Created by</span><span>Location</span><span>Items</span><span>Reason</span><span>Note</span></div>'+rows.map(function(a,i){return '<div class="row'+(hi&&i===0?' new ok':'')+'"><span>'+mo(a[0])+'</span><span>'+mo(a[1])+'</span><span>'+cs('c-ok','Completed')+'</span><span>'+a[2]+'</span><span>'+a[3]+'</span><span class="mono"'+(hi?' id="a-i'+i+'"':'')+'>'+a[4]+'</span><span'+(hi?' id="a-r'+i+'"':'')+'>'+a[5]+'</span><span>'+a[6]+'</span></div>';}).join('')+'</div>';}
var S,WO={0:[['Locations','4'],['Main shop','5 bins'],['Truck bins','1 each'],['Last adjustment','ADJ-0073']],
 1:[['Location','Truck 6'],['Bins','1'],['Next step','Select inventory'],['Last adjustment','ADJ-0073']],
 2:[['Location','Truck 6'],['Items on the truck','6'],['Selected','0'],['Bin','TRK6']],
 3:[['Location','Truck 6'],['Items on the truck','6'],['Selected','3'],['Bin','TRK6']],
 4:[['Location','Truck 6'],['Items','3'],['Mode','Set to'],['Notes','Weekly truck count']],
 5:[['Location','Truck 6'],['Items','3'],['Reason','Used on job'],['Notes','Weekly truck count']],
 6:[['Adjustments','3 shown'],['Last count','Truck 6, Dec 10'],['Reasons','Correction, Cycle count, Used on job'],['Locations','4']]};
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function wz(i){return '<div class="wz">'+['Location','Select inventory','Set quantities & submit'].map(function(x,j){return '<span class="'+(j===i?'on':j<i?'dn':'')+'">'+(j+1)+' '+x+'</span>';}).join('<i>&rsaquo;</i>')+'</div>';}
function loc(P){return '<div class="fg c2" style="gap:8px">'+LOC.map(function(x){var on=x[0]==='Truck 6'&&S.k>=1;return '<button type="button" class="lcd'+(on?' on':'')+'"'+(x[0]==='Truck 6'?' id="c-t6"':'')+'><b>'+x[0]+'</b><small>'+x[1]+(x[1]>1?' bins':' bin')+'</small></button>';}).join('')+'</div>';}
function sel(P){var n=S.k>=3?3:0,rows=T.map(function(x,i){var on=i<n;return '<div class="row'+(on?' ok':'')+'">'+'<span>'+ck(on)+'</span><span>'+mo(x[0])+' '+x[1]+'</span><span>'+mo(x[2])+'</span><span>'+mo(x[3]+' '+x[4])+'</span></div>';});
 var grp='<div class="sel3'+(n?' on':'')+'" id="g-off" role="group" aria-label="Select the three items that are off">'+rows.slice(0,3).join('')+'</div>';
 if(P){var pr=function(x,i){return '<div class="vr'+(i<n?' ok':'')+'"><span>'+ck(i<n&&1)+' '+mo(x[0])+'</span><small>'+x[3]+' '+x[4]+'</small></div>';};
  return '<div class="cd vl"><div class="sel3'+(n?' on':'')+'" id="g-off" role="group" aria-label="Select the three items that are off">'+T.slice(0,3).map(pr).join('')+'</div>'+T.slice(3).map(function(x,i){return pr(x,9);}).join('')+'</div>'+(n?'<b id="sel-n" style="display:none">'+n+' items selected</b>':'');}
 return '<div class="fl" style="flex-direction:row;gap:8px"><div class="fv ph" style="flex:1">Search...</div><div class="fv dis" style="min-width:90px"><b id="sel-n">'+n+' items selected</b></div></div>'+
  '<div class="cd tb" style="--g:22px 1fr 60px 70px"><div class="row h"><span></span><span>Item</span><span>Bin</span><span>Qty in stock</span></div>'+grp+rows.slice(3).join('')+'</div>';}
function setq(P,reason,open){var o=T.slice(0,3);
 var rs=reason?'Used on job':'Select a reason';
 var tb=P?vl(o.map(function(x,i){return [mo(x[0])+' <span class="mut">before <span id="q-b'+i+'">'+x[3]+'</span></span>','set to <b id="q-s'+i+'">'+x[5]+'</b>, new <b id="q-n'+i+'">'+x[5]+'</b>'];})):
  tbl({t:'Set quantities',sub:'Set to',g:'1fr 60px 70px 70px 70px',head:['Item','Bin','Qty before','Adjustment','New qty'],rows:o.map(function(x,i){return [mo(x[0])+' '+x[1],mo(x[2]),'<span class="mono" id="q-b'+i+'">'+x[3]+'</span>','<span class="qb" id="q-s'+i+'">'+x[5]+'</span>','<span class="mono" id="q-n'+i+'">'+x[5]+'</span>'];})});
 var ro=fl('Adjustment reason',rs,reason?'on':'ph','f-r')+fl('Notes (optional)','Weekly truck count','dis');
 var lg='<div class="hp">This adjustment will be logged with your name and today&rsquo;s date.</div>';
 if(P)return tb+(open?'<div class="hp">Reason: <b id="f-r">Select a reason</b>. Notes: Weekly truck count</div>'+opts([['Correction'],['Cycle count'],['Used on job','o-uj']]):'<div class="hp">Reason: <b id="f-r">'+rs+'</b>. Notes: Weekly truck count</div>')+(open?'':lg);
 return tb+'<div class="fg c2">'+ro+'</div>'+(open?'<div class="two"><div></div>'+opts([['Correction'],['Cycle count'],['Used on job','o-uj']])+'</div>':'')+lg;}
function render(){var P=ph(),h='',k=S.k;
 if(k<=5){var step=k<=1?0:k<=3?1:2;
  setNav({m:'inv',bc:['Inventory','Adjustments',['Location','Select inventory','Set quantities'][step]],t:P?['Select a location','Select inventory at Truck 6','Set quantities & submit'][step]:'New adjustment',chip:null,scr:['Location','Select inventory','Set quantities'][step],back:k>0?1:0});
  var body=(P?'':wz(step))+(step===0?'<div class="hp">Only inventories at the selected location can be adjusted.</div>'+loc(P):step===1?(P?'':'<div class="hp"><b>Select inventory at Truck 6</b></div>')+sel(P):setq(P,k===5,k===4));
  var ft=step===0?'<button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-n1"'+(k>=1?'':' disabled')+'>Next</button>':
   step===1?'<button type="button" class="bt">Back</button><button type="button" class="bt pri" id="b-n2"'+(k>=3?'':' disabled')+'>Next</button>':
   '<button type="button" class="bt">Back</button><button type="button" class="bt pri" id="b-cr"'+(k===5?'':' disabled')+'>Create adjustment</button>';
  h=dlg('New adjustment',body,P&&k===4?'':ft,0,0,1);if(!P)h+=adjt(ADJ.slice(1).concat(OLDA));}
 else{setNav({m:'inv',bc:['Inventory','Adjustments'],t:'Adjustments',chip:null,scr:'Adjustments'});
  var ms=act('<span id="ok-m">Successfully created inventory adjustment.</span>','','ok');
  if(P)h=ms+vl(ADJ.map(function(a,i){return [a[0]+' <span class="mut">'+a[3]+'</span>','<span id="a-i'+i+'">'+a[4]+'</span> '+cs('c-ok','Completed')];}))+xw([]);
  else h=ms+adjt(ADJ.concat(OLDA),1);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'t6',target:function(){return $('c-t6');},prompt:'Pick the truck',where:'below',run:function(){S.k=1;render();},
 after:['A truck is a location','Truck 6 is selected. Only inventory at that location can be adjusted.'],pc:'Truck 6 selected'},
{id:'n1',target:function(){return $('b-n1');},prompt:'Go to Select inventory',where:'above',run:function(){S.k=2;render();},
 after:['What the truck holds','6 items at Truck 6, in bin TRK6, with the quantity in stock.'],pc:'6 items at Truck 6'},
{id:'off',target:function(){return $('g-off');},prompt:'Select the three that are off',where:function(){return ph()?'below':'right';},run:function(){S.k=3;render();},
 after:['Only what is off','CAP-455, FLT-1625 and IGN-HS2 are selected: 3 items.'],pc:'3 items selected'},
{id:'n2',target:function(){return $('b-n2');},prompt:'Go to Set quantities',where:'above',run:function(){S.k=4;render();},
 after:['Enter what you counted','Set to 5, 10 and 2. That is -2, -6 and -1: 9 units short in all.'],pc:'Set to 5, 10 and 2'},
{id:'rs',target:function(){return $('o-uj');},prompt:'Choose Used on job',where:function(){return ph()?'above':'right';},run:function(){S.k=5;render();},
 after:['One reason for the adjustment','Used on job is a reason this company added to its list.'],pc:'Reason: Used on job'},
{id:'cr',target:function(){return $('b-cr');},prompt:'Create the adjustment',where:'above',run:function(){S.k=6;render();},
 after:['In the log, with your name on it','ADJ-0074: Truck 6, 3 items, Used on job, by D. Reyes.'],pc:'ADJ-0074 is in the log'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
