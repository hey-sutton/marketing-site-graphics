"""Chemicals card 2: Formulas, Packaging & Units. A formula in levels with an intermediate, a packaged item whose BOM
adds the container to the bulk, fixed unit conversions, a supplier price rolled through the levels, and a new formula
version, inside the app shell.
Start: formulas, the field prefilled with IE-210 (read only) and no formula open. Walkthrough: Open formula (levels,
pigment dispersion PD-210 $135.00, bulk $420.00, $4.20 a gallon), open the 55 gal drum (231.00 + 38.00 + 3.50 + 0.50 =
$273.00), Convert 550 gal (10 drums, 2 totes), raise the slurry to $4.60 (bulk $4.28, drum $277.40), Save as version 4
(resin 44, additives 11 gal, $4.29). Money in cents: see numbers_check.py."""
SUMMARY = 'Formulas, Packaging and Units (a formula opened in levels with its pigment dispersion, a 55 gal drum costed from bulk plus packaging, 550 gal converted to drums and totes, a slurry price rolled up, and version 4 saved)'
ARIA = 'Interactive product screen: open formula IE-210, open its 55 gal drum, convert 550 gal to drums and totes, apply the new slurry price, then save formula version 4'
STEPS = 5
STUDIO = dict(lede='A typical formula with packaging and units, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Batch yield report', 'Container stock alert', 'Lot trace summary', 'Raw material reorder alert'],
              built_on='Formulas, BOMs, items and units', change='Adds the report, check or alert you describe')
STORY = [('Formulas', 'frm', 'field button', 'top'), ('Formula', 'frm', 'table row', 'center left'),
         ('Drum item', 'frm', 'convert button', 'center'), ('Drum item', 'frm', 'inline button', 'right'),
         ('Formula cost', 'frm', 'primary button', 'bottom right')]

CSS = (
 '.lvt .row>span:first-child{display:flex;align-items:center;gap:6px}.lv{font-family:var(--mn);font-size:8.4px;color:#71717A;border:1px solid #E4E4E7;border-radius:4px;padding:0 4px;line-height:15px;flex:none}'
 '.lvt .row.l1>span:first-child{padding-left:14px}.lvt .row.l2>span:first-child{padding-left:30px;color:#52525B}.lvt .row.l0{font-weight:600}.lvt .row.chg{background:#FFF7E6}'
 '.cnv{display:flex;align-items:center;gap:10px;padding:8px 11px;border-top:1px solid #F0F0F1}.cnv .tx{flex:1;font-size:9.8px;color:#52525B}.cnv b{font-family:var(--mn);font-size:11px}'
 '.shot.ph .pg>.empt{flex:1 1 auto}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .cnv,.pg .cbn,.pg .xw';
var PD=[['Pigment slurry','WS-12',20,420],['Extender','EX-30',8,500],['Dispersant','DP-4',2,550]];
var V3=[['Water','City water',16,0],['Resin','BR-40',42,450],['Additives','AD-7',12,800]],V4=[['Water','City water',15,0],['Resin','BR-40',44,450],['Additives','AD-7',11,800]];
var S,WO={1:[['Water','16 gal'],['Resin','42 gal'],['Additives','12 gal'],['Slurry','20 gal at $4.20'],['Released','Oct 14']],2:[['Item','IE-210-55'],['Open orders','2'],['Drum','$38.00'],['Label','$3.50'],['Closure','$0.50']],3:[['Supplier','Orrin Bay Pigments'],['From','Dec 8'],['Slurry in PD-210','20 gal'],['1 drum','55 gal'],['1 tote','275 gal'],['1 pail','5 gal'],['Units','Fixed per item']],4:[['Version 3','Oct 14'],['Batch','100 gal'],['Water','16 to 15 gal'],['Change','+$0.08 a gal'],['Drum before','$273.00']],5:[['Dispersion PD-210','30 gal'],['Change','+$0.01 a gal'],['Drum','$277.95'],['Tote','$1,468.75'],['Earlier versions','Kept on file'],['Version 2','Jun 2'],['Sizes','4']]};
function pd(){return PD.reduce(function(a,x){return a+x[2]*(x[0]==='Pigment slurry'&&S.k>3?460:x[3]);},0);}
function bulk(v){return (v||V3).reduce(function(a,x){return a+x[2]*x[3];},0)+pd();}
function drum(){return [['Bulk','IE-210, 55 gal at '+cc(bulk()/100),55*bulk()/100],['Drum','DR-55',3800],['Label','LB-55',350],['Closure','CL-2',50]];}
function dsum(){return drum().reduce(function(a,x){return a+x[2];},0);}
function f1(){return fb({lab:'Formula',id:'iq',v:'IE-210',b:'b-open',bt:'Open formula',done:S.k>0?'Opened':''});}
function lv(n){return '<span class="lv">'+n+'</span>';}
function levels(v){var k=S.k,r=[[lv(0)+'Interior Eggshell IE-210',mo('IE-210'),mo('100 gal'),'<span class="mono" id="c-bulk">'+cc(bulk(v))+'</span>',{c:'l0'}]];
 (v||V3).forEach(function(x,i){r.push([lv(1)+x[0],mo(x[1]),'<span class="mono">'+x[2]+' gal</span>',mo(cc(x[2]*x[3])),{c:'l1'}]);
  if(i===1){r.push([lv(1)+'Pigment dispersion',mo('PD-210'),mo('30 gal'),'<span class="mono" id="c-pd">'+cc(pd())+'</span>',{c:'l1'+(k>3?' chg':'')}]);
   PD.forEach(function(p){var px=p[0]==='Pigment slurry'&&k>3?460:p[3];r.push([lv(2)+p[0]+'<span class="mut">at '+cc(px)+'</span>',mo(p[1]),'<span class="mono">'+p[2]+' gal</span>',mo(cc(p[2]*px)),{c:'l2'+(px!==p[3]?' chg':'')}]);});}});
 return r;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'frm',bc:['Formulas','All formulas'],t:'Formulas',chip:['c-info','12 active'],scr:'Formulas'});
  if(P)h=f1()+'<div class="empt"><b>Open a formula to see its levels</b><span>Intermediates, packaging and cost.</span></div>'+xw([['Active formulas','12'],['Intermediates','4'],['Packaged items','38']]);
  else h=f1()+'<div class="two"><div class="empt"><b>No formula open</b><span>Open a formula to see its levels, packaging and cost.</span></div>'+kvc('Container units',[['Can','1 gal'],['Pail','5 gal'],['Drum','55 gal'],['Tote','275 gal']])+'</div>'+
   tbl({t:'Formulas',sub:'Finished paints',g:'70px 1fr 64px 64px 80px',head:['Formula','Product','Version','Sizes','Updated'],rows:[['ESW-110','Exterior Satin White','v3','4','Nov 18'],['ESG-112','Exterior Satin Gray','v2','3','Oct 30'],['IFW-205','Interior Flat White','v2','4','Oct 9'],['APP-301','All Purpose Primer','v5','3','Sep 22'],['PFG-404','Porch and Floor Gray','v1','2','Aug 14'],['IEG-208','Interior Eggshell Gray','v2','3','Aug 2']].map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo(x[3]),mo(x[4],'mut')];})})+
   tbl({t:'Intermediates',sub:'Made in house, used in formulas',g:'70px 1fr 64px 64px 80px',rows:[['PD-110','White dispersion','v2','2','Nov 2'],['PD-140','Gray dispersion','v1','1','Oct 11'],['PD-150','Primer dispersion','v3','1','Sep 9']].map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo(x[3]),mo(x[4],'mut')];})});}
 else if(k===1){setNav({m:'frm',bc:['Formulas',['All formulas','cb-f'],'IE-210'],t:'Formula IE-210',chip:['c-ok','Version 3'],scr:'Formula',back:P?1:0});
  if(P)h=vl([['Interior Eggshell v3','<b id="c-gal">'+cc(bulk()/100)+' a gal</b>','tot'],['Bulk, 100 gal','<span id="c-bulk">'+cc(bulk())+'</span>'],['Dispersion PD-210','<span id="c-pd">'+cc(pd())+'</span>'],['Drum, 55 gal','Open','',0,'r-drum']])+xw([['Levels','3'],['Sizes','4'],['Version','v3']]);
  else h=f1()+tl([['Batch','100 gal'],['Bulk cost','<span>'+cc(bulk())+'</span>'],['Per gallon','<span id="c-gal">'+cc(bulk()/100)+'</span>','hl'],['Version','v3']])+
   '<div class="two">'+tbl({t:'Packaged items',g:'1fr 70px',rows:[['Can, 1 gal',mo('IE-210-01')],['Pail, 5 gal',mo('IE-210-05')],['Drum, 55 gal',mo('IE-210-55'),{b:'r-drum'}],['Tote, 275 gal',mo('IE-210-TT')]]})+
   kvc('Formula',[['Product','Interior Eggshell'],['Batch size','100 gal'],['Levels','3'],['Released','Oct 14']])+'</div>'+
   tbl({t:'Formula in levels',sub:'Version 3, per 100 gal batch',g:'1fr 70px 70px 80px',head:['Line','Item','Qty','Cost'],rows:levels()}).replace('cd tb','cd tb lvt');}
 else if(k<4){setNav({m:'frm',bc:['Formulas',['IE-210','cb-f'],'Drum'],t:'IE-210, 55 gal drum',chip:['c-info','Packaged item'],scr:'Drum item',back:1});
  var d=drum(),cv=k>2;
  if(P){if(!cv)h=vl([['Bulk, 55 gal','<span id="d-0">'+cc(d[0][2])+'</span>'],['Drum, label, closure',cc(4200)],['Per drum','<b id="d-tot">'+cc(dsum())+'</b>','tot']])+'<button type="button" class="cbn" id="b-cnv">Convert 550 gal</button>'+xw([['1 drum','55 gal'],['1 tote','275 gal'],['1 pail','5 gal']]);
   else h=vl([['550 gal','<b id="cv-d">10 drums</b>'],['or','<b id="cv-t">2 totes</b>'],['Per drum','<span id="d-tot">'+cc(dsum())+'</span>','tot']])+vl([['Slurry WS-12','$4.20 to $4.60']])+'<button type="button" class="cbn" id="b-px">Apply $4.60</button>';}
  else h=tl([['Fill','55 gal'],['Bulk','<span id="d-0">'+cc(d[0][2])+'</span>'],['Packaging',cc(4200)],['Per drum','<span id="d-tot">'+cc(dsum())+'</span>','hl']])+
   tbl({t:'Drum BOM',sub:'Packaging is part of the BOM',g:'1fr 110px 50px 80px',head:['Line','Item','Qty','Cost'],rows:d.map(function(x,i){return [x[0],'<span class="mono">'+x[1].replace(/, .*/,'')+'</span>','<span class="mono">'+(i?'1':'55 gal')+'</span>','<span class="mono"'+(i?' id="d-'+i+'"':'')+'>'+cc(x[2])+'</span>'];}).concat([['Per drum','','',mo(cc(dsum())),{c:'tot'}]])})+
   '<div class="two"><div class="cd"><div class="ct">Units<span class="mut">Fixed per item</span></div>'+kv([['1 drum','55 gal'],['1 tote','275 gal']])+
   '<div class="cnv">'+(cv?'<span class="tx">550 gal is</span><b id="cv-d">10 drums</b><span class="tx" style="flex:none">or</span><b id="cv-t">2 totes</b>':'<span class="tx">How many containers in 550 gal?</span><button type="button" class="cbn" id="b-cnv">Convert 550 gal</button>')+'</div></div>'+
   '<div class="cd"><div class="ct">Supplier price<span class="mut">White slurry WS-12</span></div>'+kv([['Now','$4.20 a gal'],['From Dec 8','$4.60 a gal']])+'<div class="cnv"><span class="tx">Roll it through the levels</span><button type="button" class="cbn" id="b-px">Apply $4.60</button></div></div></div>'+
   tbl({t:'Open orders for IE-210-55',g:'70px 1fr 80px 70px',rows:[['SO-7720','Northgate Property Care','12 drums','Dec 9'],['SO-7734','Harborline Builders Supply','4 drums','Dec 11']].map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo(x[3],'mut')];})});}
 else if(k===4){setNav({m:'frm',bc:['Formulas',['IE-210','cb-f'],'Cost'],t:'IE-210, cost update',chip:['c-warn','Slurry $4.60'],scr:'Formula cost',back:1});
  if(P)h=vl([['Slurry WS-12','$4.60 a gal'],['Dispersion PD-210','<span id="c-pd">'+cc(pd())+'</span>'],['Bulk','<b id="c-gal">'+cc(bulk()/100)+' a gal</b>','tot'],['Drum, 55 gal','<span id="d-tot">'+cc(dsum())+'</span>']])+act('','<button type="button" class="bt pri" id="b-save">Save as version 4</button>')+xw([['Resin','42 to 44 gal'],['Additives','12 to 11 gal']]);
  else h=tl([['Slurry','$4.60'],['Bulk per gal','<span id="c-gal">'+cc(bulk()/100)+'</span>','hl'],['Drum, 55 gal','<span id="d-tot">'+cc(dsum())+'</span>'],['Change','+$0.08 a gal']])+
   tbl({t:'Formula in levels',sub:'Version 3 at the new price',g:'1fr 70px 70px 80px',head:['Line','Item','Qty','Cost'],rows:levels()}).replace('cd tb','cd tb lvt')+
   act('Save as version 4 with the draft changes: resin 42 to 44 gal, additives 12 to 11 gal, water 16 to 15 gal.','<button type="button" class="bt pri" id="b-save">Save as version 4</button>');}
 else{setNav({m:'frm',bc:['Formulas',['IE-210','cb-f'],'Versions'],t:'IE-210 version 4',chip:['c-ok','Saved'],scr:'Versions',back:1});
  var b4=bulk(V4);
  if(P)h=g2([['Resin','<span id="v-res">44 gal</span>'],['Additives','<span id="v-add">11 gal</span>'],['Water','15 gal'],['Per gallon','<span id="v-gal">'+cc(b4/100)+'</span>','hl']])+vl([['Version 3','$4.28 a gal']])+xw([['Saved','Dec 3, 10:05'],['Batch','100 gal'],['Drum','IE-210-55']]);
  else h=tl([['Version','v4'],['Resin','<span id="v-res">44 gal</span>'],['Additives','<span id="v-add">11 gal</span>'],['Per gallon','<span id="v-gal">'+cc(b4/100)+'</span>','hl']])+
   tbl({t:'Version 3 and version 4',sub:'Per 100 gal batch',g:'1fr 90px 90px 90px',head:['Line','Version 3','Version 4','Change'],rows:V3.map(function(x,i){var d=V4[i][2]-x[2];return [x[0],'<span class="mono">'+x[2]+' gal</span>','<span class="mono">'+V4[i][2]+' gal</span>','<span class="mono'+(d?' up':' mut')+'">'+(d?(d>0?'+':'')+d+' gal':'Same')+'</span>',{c:d?'new':''}];})
    .concat([['Pigment dispersion PD-210',mo('30 gal'),mo('30 gal'),mo('Same','mut')],['Cost per gallon',mo(cc(bulk()/100)),mo(cc(b4/100)),mo('+$0.01'),{c:'tot'}]])})+
   '<div class="two">'+kvc('Versions',[['v4','Dec 3, saved'],['v3','Oct 14'],['v2','Jun 2']])+kvc('Next batch',[['Uses','v4'],['Sizes','4']])+'</div>'+tbl({t:'Packaged items on version 4',g:'1fr 90px 90px 90px',head:['Item','Number','Fill','Cost'],rows:[['Drum, 55 gal',mo('IE-210-55'),mo('55 gal'),mo('$277.95')],['Tote, 275 gal',mo('IE-210-TT'),mo('275 gal'),mo('$1,468.75')]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('b-open');},prompt:'Open formula IE-210',where:'below',run:function(){S.k=1;render();},
 after:['A formula in levels','IE-210 with pigment dispersion PD-210 at $135.00 inside: bulk $420.00 a batch, $4.20 a gallon.'],pc:'Formula in levels'},
{id:'drum',target:function(){return $('r-drum');},prompt:'Open the 55 gal drum',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Packaging in the BOM','The drum adds its container to the bulk: 231.00 + 38.00 + 3.50 + 0.50 = $273.00.'],pc:'Drum costed'},
{id:'cnv',target:function(){return $('b-cnv');},prompt:'Convert 550 gal',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Units that stay fixed','550 gal is 10 drums of 55 gal or 2 totes of 275 gal.'],pc:'550 gal converted'},
{id:'px',target:function(){return $('b-px');},prompt:'Apply the $4.60 slurry price',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['A price rolls through the levels','Slurry at $4.60 moves the bulk to $4.28 a gallon and the drum to $277.40.'],pc:'New price applied'},
{id:'save',target:function(){return $('b-save');},prompt:'Save as version 4',where:'above',run:function(){S.k=5;render();},
 after:['Save a new version','Version 4: resin 44 gal and additives 11 gal, $4.29 a gallon. Version 3 stays on file.'],pc:'Version 4 saved'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
