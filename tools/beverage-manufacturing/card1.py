"""Beverage manufacturing card 1: Multi level formulas and cost roll up. A formula tree with version chips (left) and a
quantity table (right), inside the app shell. Start: Citric Sparkling Tea, formula v3, the tree closed at the 100 gal
base batch, quantities only and no cost; the batch size field is prefilled with 500 gal and read only.
Walkthrough: open the tree (three sub formulas, each with its own version, show underneath), click Scale batch
(every quantity times 5 and the cost column: $3,255.00, $6.51 per gal), click the v2 chip (flavor base 4.5 gal per
100, $3,410.00, $6.82 per gal), then back to v3 ($3,255.00). Money is held in cents and quantities in tenths.
Numbers are asserted in numbers_check.py."""
SUMMARY = 'Multi level formulas and cost roll up (a finished drink opened to its sub formulas, scaled from a 100 gal base to a 500 gal batch with every quantity and the batch cost recalculated, then compared across two formula versions)'
ARIA = 'Interactive product screen: open the Citric Sparkling Tea formula to its sub formulas, scale it to 500 gal for a batch cost of $3,255.00, compare version 2 at $3,410.00, then return to version 3'
STEPS = 4
STUDIO = dict(lede='A typical formula and cost screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a sub formula', 'Add a pilot batch size', 'Show cost per case', 'Flag the old version'],
              built_on='Formulas, items, prices and batches', change='Fields, levels and columns')
# storyboard: screen where the target sits, module, target type, position (the variety test reads this)
STORY = [('Formula', 'frm', 'tree node', 'center left'), ('Formula', 'frm', 'inline button', 'top right'),
         ('Formula', 'frm', 'version chip', 'top left'), ('Formula', 'frm', 'version chip', 'top left')]

CSS = (
 '.vrow{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.vrow>small{font-size:8.8px;color:#71717A;margin-right:2px}'
 '.vc{height:26px;padding:0 10px;border:1px solid #E4E4E7;border-radius:999px;background:#fff;font:inherit;font-size:9.8px;color:#52525B;display:inline-flex;align-items:center;gap:5px;cursor:pointer;transition:border-color .2s,box-shadow .2s,background-color .2s}'
 '.vc b{font-family:var(--mn);font-weight:600;color:#18181B}.vc.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B;background:#FAFAFA}.vc:hover,.vc.fakehover{border-color:#18181B}.vc:focus-visible{outline:2px solid #18181B;outline-offset:1px}.vc .dot{width:6px;height:6px;border-radius:50%;background:#16A34A}.vc span.mut{font-size:8.8px}'
 '.fg{display:grid;grid-template-columns:226px 1fr;gap:10px;align-items:start}'
 '.tr{display:flex;flex-direction:column;padding:4px 0 6px}.tn{display:flex;align-items:center;gap:6px;min-height:26px;padding:0 10px;font-size:9.8px;color:#18181B;border:0;background:none;font:inherit;text-align:left;width:100%;position:relative}'
 '.tn .cv{width:12px;height:12px;flex:none;display:grid;place-items:center;color:#71717A;transition:transform .25s}.tn.op .cv{transform:rotate(90deg)}.tn .vt{margin-left:auto;font-family:var(--mn);font-size:8.6px;color:#71717A;border:1px solid #E4E4E7;border-radius:4px;padding:0 4px;line-height:14px}'
 'button.tn{cursor:pointer;border-radius:6px}button.tn:hover,button.tn.fakehover{background:#F4F4F5}button.tn:focus-visible{outline:2px solid #18181B;outline-offset:-2px}.tn.rt{font-weight:600}'
 '.tn.l1{padding-left:24px}.tn.l2{padding-left:40px;color:#52525B;font-size:9.4px;min-height:21px}.tn.l1::before,.tn.l2::before{content:"";position:absolute;left:16px;top:0;bottom:0;border-left:1px solid #E4E4E7}.tn.l2::before{left:32px}'
 '.tr.in .tn.l1,.tr.in .tn.l2{animation:exin .4s cubic-bezier(.22,.9,.28,1) both}.tn .sf{font-size:8.4px;color:#1E3A8A;background:#E8EEFC;border-radius:4px;padding:0 4px;line-height:14px}'
 '.qt .row{grid-template-columns:1fr 64px 74px 64px 76px;font-size:9.8px;min-height:27px;white-space:nowrap}.qt .row>span:nth-child(n+2){text-align:right;font-family:var(--mn)}.qt .row.h>span{font-family:Inter,sans-serif}'
 '.qt .row.tot{font-weight:600;background:#FAFAFA}.qt .u{color:#A1A1AA;font-size:8.6px;margin-left:3px}.qt.c3 .row{grid-template-columns:1fr 90px 90px}'
 '.qt .row .chg{color:#1E3A8A}.qt.new .row:not(.h) span:nth-child(n+3),.qt .row .flash{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile i{font-style:normal;font-size:8.4px;color:#A1A1AA}.tile .sk{display:block;height:12px;width:54%;margin:4px 0 3px;border-radius:4px;background:#EDEDEF}'
 '.note{border:1px solid #E4E4E7;background:#FAFAFA;border-radius:8px;padding:8px 10px;font-size:9.6px;line-height:1.45;color:#52525B}'
 '.hs1 .row{grid-template-columns:44px 1fr 90px 70px;font-size:9.6px;white-space:nowrap}.hs1 .row span:nth-child(n+3){text-align:right}'
 '.shot.ph .vc{height:40px;padding:0 12px}.shot.ph .vrow>small{display:none}.shot.ph button.tn{min-height:40px}.shot.ph .tn.l2{min-height:19px}.shot.ph .qt .row{grid-template-columns:1fr 62px 70px;min-height:21px;font-size:10px}'
 '.shot.ph .qt .row.h{min-height:18px}.shot.ph .tn{min-height:24px}.shot.ph.nar .qt .row.h{display:none}.shot.ph .qt .row{min-height:20px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .tile,.pg .ct,.pg .row,.pg .rof,.pg .vrow,.pg .vc,.pg .tn,.pg .note';
var V={3:[['Flavor base','gal',40,6200],['Sweetener blend','gal',80,1850],['Tea concentrate','gal',100,2400],['Citric acid','lb',60,250],['Water','gal',780,0]]};
V[2]=V[3].map(function(x,i){return i===0?['Flavor base','gal',45,6200]:i===4?['Water','gal',775,0]:x;});
var SUBS=[['Flavor base','FB-12','v4',['Lemon extract','Ginger extract','Flavor carrier']],['Sweetener blend','SW-03','v2',['Cane sugar syrup','Stevia extract']],['Tea concentrate','TC-20','v5',['Black tea','Green tea']]];
var BASE=100,BATCH=500,S;
function t1(t){return (t/10).toFixed(1);}
function ln(){return V[S.v];}
function k(){return S.sc?BATCH/BASE:1;}
function lcost(x){return x[2]*k()*x[3]/10;}
function tot(){var t=0;ln().forEach(function(x){t+=lcost(x);});return t;}
function pergal(){return tot()/(BASE*k());}
function chips(){var h='<div class="vrow"><small>Versions</small>';[[3,'Current','Nov 2'],[2,'',"Aug 14"],[1,'','Mar 3']].forEach(function(c){var on=S.v===c[0];
 h+='<button type="button" class="vc'+(on?' on':'')+'" id="vc-'+c[0]+'">'+(c[1]?'<span class="dot"></span>':'')+'<b>v'+c[0]+'</b>'+(c[1]&&!ph()?'<span class="mut">'+c[1]+'</span>':'')+'</button>';});return h+'</div>';}
function tree(P){var h='<div class="cd"><div class="ct">'+(P?'Formula tree':'Formula tree<span class="mut" style="font-weight:500">3 levels</span>')+'</div><div class="tr'+(S.anim===1?' in':'')+'" id="tr">';
 h+=(S.open?'<div':'<button type="button"')+' class="tn rt'+(S.open?' op':'')+'" id="tn-0"><span class="cv"><svg width="8" height="8" viewBox="0 0 8 8" aria-hidden="true"><path d="M2.5 1.5L5.5 4l-3 2.5" fill="none" stroke="currentColor" stroke-width="1.3"/></svg></span>Citric Sparkling Tea<span class="vt">v'+S.v+'</span>'+(S.open?'</div>':'</button>');
 if(S.open){SUBS.forEach(function(s){h+='<div class="tn l1 op"><span class="cv"><svg width="8" height="8" viewBox="0 0 8 8" aria-hidden="true"><path d="M2.5 1.5L5.5 4l-3 2.5" fill="none" stroke="currentColor" stroke-width="1.3"/></svg></span>'+s[0]+(P?' <span class="mut" style="font-size:9px">'+s[3].length+' parts</span>':' <span class="sf">Sub formula</span>')+'<span class="vt">'+s[2]+'</span></div>';
  if(!P)h+='<div class="tn l2">'+s[3].join(', ')+'</div>';});
  h+='<div class="tn l1">Citric acid</div><div class="tn l1">Water</div>';}
 else ln().forEach(function(x){h+='<div class="tn l1">'+x[0]+'</div>';});
 return h+'</div></div>';}
function qty(P){var sc=S.sc,h='<div class="cd qt'+(P&&sc?' c3':'')+(S.anim===2?' new':'')+'"><div class="ct">'+(sc?'Batch of '+n0(BATCH)+' gal':'Base batch, '+BASE+' gal')+'<span class="mut" style="font-weight:500">'+(sc?'Formula v'+S.v:'Quantities per '+BASE+' gal')+'</span></div>';
 if(P)h+=sc?'<div class="row h"><span>Ingredient</span><span>Qty</span><span>Cost</span></div>':'<div class="row h"><span>Ingredient</span><span></span><span>Per '+BASE+' gal</span></div>';
 else h+='<div class="row h"><span>Ingredient</span><span>Per '+BASE+'</span><span>'+(sc?'At '+n0(BATCH)+' gal':'')+'</span><span>'+(sc?'Price':'')+'</span><span>'+(sc?'Cost':'')+'</span></div>';
 ln().forEach(function(x,i){var q=t1(x[2]*k()),c=m2(lcost(x)/100),u='<small class="u">'+x[1]+'</small>',ch=S.v===2&&(i===0||i===4)?' class="chg flash"':'';
  if(P)h+=sc?'<div class="row"><span>'+x[0]+'</span><span'+ch+' id="q-'+i+'">'+q+u+'</span><span id="c-'+i+'">'+c+'</span></div>':'<div class="row"><span>'+x[0]+'</span><span></span><span id="b-'+i+'">'+t1(x[2])+u+'</span></div>';
  else h+='<div class="row"><span>'+x[0]+'</span><span id="b-'+i+'">'+t1(x[2])+u+'</span><span'+ch+(sc?' id="q-'+i+'"':'')+'>'+(sc?q+u:'')+'</span><span>'+(sc?(x[3]?m2(x[3]/100):'none'):'')+'</span><span'+(sc?' id="c-'+i+'"':'')+'>'+(sc?c:'')+'</span></div>';});
 if(sc)h+=P?'<div class="row tot"><span>Batch cost</span><span></span><span id="tc">'+m2(tot()/100)+'</span></div>':'<div class="row tot"><span>Batch cost</span><span></span><span></span><span></span><span id="tc">'+m2(tot()/100)+'</span></div>';
 return h+'</div>';}
function tiles(){var sc=S.sc;function t(id,l,v,s){return '<div class="tile"><small>'+l+'</small>'+(v===null?'<span class="sk"></span>':'<b id="'+id+'">'+v+'</b>')+'<i>'+s+'</i></div>';}
 return '<div class="tl">'+t('k-v','Version','v'+S.v,S.v===3?'Default for production':'Aug 14')+t('k-b','Batch size',sc?n0(BATCH)+' gal':BASE+' gal',sc?'Scaled from '+BASE+' gal':'Base batch')+t('k-c','Batch cost',sc?m2(tot()/100):null,sc?'From current prices':'After scaling')+t('k-g','Cost per gal',sc?m2(pergal()/100):null,sc?'Rolled up':'After scaling')+'</div>';}
function render(){var P=ph(),h='';
 setNav({m:'frm',bc:['Formulas',['Finished drinks','cb-fd'],'Citric Sparkling Tea'],t:'Citric Sparkling Tea',chip:S.v===3?['c-ok','v3 default']:['c-idle','Viewing v2'],scr:'Formula',back:P?1:0,pa:P?'':'<span class="mut mono" style="font-size:9.6px">CST-16</span>'});
 var fld=rof({l:'Batch size, gal',id:'bs',v:n0(BATCH),b:S.sc?'Scaled':'Scale batch',bid:'sc',cx:'Citric Sparkling Tea, formula v3'});
 if(P)h=S.sc?chips()+qty(P):fld+tree(P);
 else{h=fld+chips();h+='<div class="fg">'+tree(P)+qty(P)+'</div>'+tiles();
  h+=S.sc&&S.v===2?'<div class="note" id="nt">v2 uses 4.5 gal of flavor base per '+BASE+' gal instead of 4.0. At '+n0(BATCH)+' gal that is '+m2(155)+' more per batch.</div>':S.sc?'<div class="note">Prices roll up from each sub formula and ingredient, so the batch cost moves when any of them changes.</div>':'<div class="cd hs1"><div class="ct">Version history<span class="mut" style="font-weight:500">Kept with date and author</span></div>'+[['v3','Less flavor base, brighter citrus','Nov 2','Production'],['v2','Pilot for the spring line','Aug 14','R and D'],['v1','First release','Mar 3','R and D']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span>'+r[1]+'</span><span class="mut">'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>'+'<div class="cd hs1"><div class="ct">Runs on this formula<span class="mut" style="font-weight:500">Next two weeks</span></div>'+[['v3','Run 118, Line 2','Dec 3','Planned'],['v3','Run 124, Line 1','Dec 9','Planned']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span>'+r[1]+'</span><span class="mut">'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>';}
 if(P)h+=xw(S.sc?[['Cost per gal',m2(pergal()/100)],['Batch size',n0(BATCH)+' gal'],['Default','v3']]:S.open?[['Levels','3'],['Default','v3']]:[['Base batch',BASE+' gal'],['Default','v3'],['Sub formulas','3']],S.open||S.sc);
 $('pg').innerHTML=h;S.anim=0;}
function resetState(){S={open:false,sc:false,v:3,anim:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('tn-0');},prompt:'Open the formula tree',where:'below',run:function(){S.open=true;S.anim=1;render();},
 after:['Every layer is its own formula','Flavor base, sweetener blend and tea concentrate are sub formulas, each with its own versions, under the finished drink.'],pc:'Layered formulas'},
{id:'scale',target:function(){return $('sc');},prompt:'Scale the batch to 500 gal',where:'below',run:function(){S.sc=true;S.anim=2;render();},
 after:['Scale to any batch size','Every quantity is multiplied by 5 and the cost rolls up from current prices: $3,255.00 for the batch, $6.51 per gal.'],pc:'One click to scale'},
{id:'v2',target:function(){return $('vc-2');},prompt:'Compare version 2',where:'below',run:function(){S.v=2;render();},
 after:['Compare versions side by side','v2 uses 4.5 gal of flavor base per 100 gal. The same 500 gal batch costs $3,410.00, $6.82 per gal.'],pc:'Compare versions'},
{id:'v3',target:function(){return $('vc-3');},prompt:'Back to version 3',where:'below',run:function(){S.v=3;render();},
 after:['Cost follows the version','v3 is the default for production again: $3,255.00 for the batch, $6.51 per gal.'],pc:'Cost follows'}];
'''
