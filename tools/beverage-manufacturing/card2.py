"""Beverage manufacturing card 2: Ingredient availability and run planning. A planning table, one row per ingredient
with on hand, inbound, claimed and free to use plus the run's need, inside the app shell. Start: the run field
(prefilled Run 118, 800 gal Citric Sparkling Tea, read only) and an empty table header.
Walkthrough: click Check ingredients (the four rows fill in), show shortages (the flavor base row is flagged red:
need 32.0 gal, free 20.0, short 12.0), open the flavor base row (nothing inbound, 20.0 gal claimed by Run 116), then
draft a purchase order for the gap (12.0 gal at $62.00 = $744.00). The run is never stopped: the flag is a heads up
and the run can still be released. Quantities are held in tenths and money in cents (numbers_check.py)."""
SUMMARY = 'Ingredient availability and run planning (a planned run checked against on hand, inbound and claimed stock for each ingredient, the short ingredient flagged, opened to see nothing is inbound, and a supplier order drafted for the gap)'
ARIA = 'Interactive product screen: check the ingredients for Run 118, 800 gal of Citric Sparkling Tea, see the flavor base is 12.0 gal short with nothing inbound, then draft a purchase order for 12.0 gal at $744.00'
STEPS = 4
STUDIO = dict(lede='A typical ingredient check for a production run, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a column for lead time', 'Group by supplier', 'Flag below minimum', 'Add packaging'],
              built_on='Formulas, stock, runs and supplier orders', change='Columns, groups and flags')
STORY = [('Run check', 'pro', 'inline button', 'top right'), ('Run check', 'pro', 'filter chip', 'top left'),
         ('Run check', 'pro', 'table row', 'center left'), ('Ingredient', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.pl .row{grid-template-columns:1fr 66px 62px 62px 62px 62px 86px;font-size:9.8px;min-height:30px;white-space:nowrap}.pl .row>span:nth-child(n+2):nth-child(-n+6){text-align:right;font-family:var(--mn)}.pl .row>span:last-child{text-align:right}'
 '.pl .row.h>span{font-family:Inter,sans-serif}.pl .u{color:#A1A1AA;font-size:8.4px;margin-left:2px}.pl .row.bad>span:nth-child(6){color:#B91C1C;font-weight:600}.pl .row.sel{background:#F4F4F5;box-shadow:inset 3px 0 0 #18181B}'
 '.pl.in .row:not(.h){animation:exin .4s cubic-bezier(.22,.9,.28,1) both}.pl.in .row:nth-child(4){animation-delay:.06s}.pl.in .row:nth-child(5){animation-delay:.12s}.pl.in .row:nth-child(6){animation-delay:.18s}'
 '.pl .em{padding:18px 12px;text-align:center;font-size:9.8px;color:#A1A1AA}'
 '.fr{display:flex;align-items:center;gap:6px}.fc{height:26px;padding:0 10px;border:1px solid #E4E4E7;border-radius:999px;background:#fff;font:inherit;font-size:9.6px;color:#52525B;cursor:pointer;display:inline-flex;align-items:center;gap:5px}'
 '.fc b{font-family:var(--mn);font-weight:600}.fc.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B;color:#18181B}.fc:hover,.fc.fakehover{border-color:#18181B}.fc:focus-visible{outline:2px solid #18181B;outline-offset:1px}.fc.st{cursor:default;pointer-events:none}'
 '.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile i{font-style:normal;font-size:8.4px;color:#A1A1AA;white-space:nowrap}.tile.bad b{color:#B91C1C}'
 '.dp{display:grid;grid-template-columns:1fr 210px;gap:10px}.side{display:flex;flex-direction:column;gap:7px;padding:10px 11px;font-size:9.8px;color:#52525B;line-height:1.45}.side b{color:#18181B}.side .bt.w{text-align:center;height:30px}'
 '.fm{display:flex;align-items:center;gap:7px;padding:10px 11px;font-size:10px;flex-wrap:wrap}.fm b{font-family:var(--mn);font-size:12px}.fm .op{color:#71717A}.fm .res{color:#B91C1C}'
 '.cl .row{grid-template-columns:70px 1fr 70px 70px;font-size:9.6px;white-space:nowrap}.cl .row span:nth-child(n+3){text-align:right;font-family:var(--mn)}'
 '.po .row{grid-template-columns:1fr 70px 70px 84px;font-size:9.8px;min-height:28px;white-space:nowrap}.po .row span:nth-child(n+2){text-align:right;font-family:var(--mn)}.po .row.tot{font-weight:600;background:#FAFAFA}'
 '.kg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px 12px;padding:10px 11px}.note{border:1px solid #E4E4E7;background:#FAFAFA;border-radius:8px;padding:8px 10px;font-size:9.6px;line-height:1.45;color:#52525B}.cd.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.rn .row{grid-template-columns:70px 1fr 80px 80px;font-size:9.6px;white-space:nowrap}.rn .row span:nth-child(n+3){text-align:right}'
 '.shot.ph .pl .row{grid-template-columns:1fr 58px 64px;min-height:24px;font-size:10px}.shot.ph .pl button.row{min-height:40px}.shot.ph .fc{height:40px;padding:0 12px}.shot.ph .bt.w{width:100%;min-height:40px;font-size:10.6px}'
 '.p2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.p2 .tile{padding:4px 9px}.p2 .tile b{font-size:12.5px}.shot.ph.nar .xn{display:none}'
 '.shot.ph .po .row{grid-template-columns:1fr 60px 70px;min-height:24px}.shot.ph .po .row span:nth-child(3){display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .tile,.pg .ct,.pg .row,.pg .rof,.pg .fr,.pg .fc,.pg .side,.pg .note,.pg .kg,.pg .fm,.pg .bt';
var RUNGAL=800,PER=100;
/* ingredient, unit, tenths per 100 gal, on hand, inbound, claimed (tenths), price in cents */
var ING=[['Flavor base','gal',40,400,0,200,6200],['Sweetener blend','gal',80,1500,0,400,1850],['Tea concentrate','gal',100,950,200,300,2400],['Citric acid','lb',60,1000,0,200,250]];
var PO='PO-3318',SUP='Brightwater Flavors',S;
function t1(t){return (t/10).toFixed(1);}
function need(x){return x[2]*RUNGAL/PER;}
function free(x){return x[3]+x[4]-x[5];}
function gap(x){return Math.max(0,need(x)-free(x));}
function fb(){return ING[0];}
function u(x){return '<small class="u">'+x[1]+'</small>';}
function stat(x,i){if(!S.flag)return '<span class="ch c-idle">Checked</span>';return gap(x)?'<span class="ch c-bad" id="st-'+i+'">Short '+t1(gap(x))+'</span>':'<span class="ch c-ok">Covered</span>';}
function table(P){var h='<div class="cd pl'+(S.anim===1?' in':'')+'">';
 h+=P?'<div class="row h"><span>Ingredient</span><span style="text-align:right">Need</span><span style="text-align:right">Status</span></div>':'<div class="row h"><span>Ingredient</span><span>Need</span><span>On hand</span><span>Inbound</span><span>Claimed</span><span>Free</span><span>Status</span></div>';
 if(!S.chk)return h+'<div class="em">'+(P?'Check the run to fill this in':'Need, on hand, inbound, claimed and free to use appear here for each ingredient')+'</div></div>';
 ING.forEach(function(x,i){var btn=i===0&&S.flag&&!S.open,cls='row'+(S.flag&&gap(x)?' bad':'')+(S.open&&i===0?' sel':''),
  inner=P?'<span>'+x[0]+'</span><span class="mono" style="text-align:right" id="nd-'+i+'">'+t1(need(x))+'</span><span style="text-align:right">'+stat(x,i)+'</span>'
  :'<span>'+x[0]+'</span><span id="nd-'+i+'">'+t1(need(x))+u(x)+'</span><span>'+t1(x[3])+'</span><span>'+t1(x[4])+'</span><span>'+t1(x[5])+'</span><span id="fr-'+i+'">'+t1(free(x))+'</span><span>'+stat(x,i)+'</span>';
  h+=btn?'<button type="button" class="'+cls+'" id="r-'+i+'">'+inner+'</button>':'<div class="'+cls+'"'+(i===0?' id="r-0"':'')+'>'+inner+'</div>';});
 return h+'</div>';}
function filt(){var sh=ING.filter(function(x){return gap(x);}).length;
 return '<div class="fr">'+(S.flag?'<span class="fc on st" id="fs"><b>'+sh+'</b> short</span><span class="fc st">'+(ING.length-sh)+' covered</span>':'<button type="button" class="fc" id="fs">Show shortages</button>')+'</div>';}
function runs(){return '<div class="cd rn"><div class="ct">Runs this week<span class="mut" style="font-weight:500">Line 2</span></div>'+[['Run 116','Peach Iced Tea','400 gal','Released'],['Run 117','Lemon Soda','600 gal','Released'],['Run 118','Citric Sparkling Tea','800 gal','Planned']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span>'+r[1]+'</span><span class="mono">'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',x=fb(),bc0=['Production',['Runs','cb-rn'],['Run 118','cb-118']];
if(S.scr==='run'){setNav({m:'pro',bc:['Production',['Runs','cb-rn'],'Run 118'],t:'Run 118 ingredient check',chip:S.flag?['c-idle','Planned, 1 short']:['c-idle','Planned'],scr:'Run check',back:P?1:0,pa:P?'':'<span class="mut mono" style="font-size:9.6px">Line 2, Dec 3</span>'});
 h=rof({l:'Production run',id:'rn',v:'Run 118, '+n0(RUNGAL)+' gal Citric Sparkling Tea',b:S.chk?'Checked':'Check ingredients',bid:'ck',cx:P?'':'Formula v3'});
 if(S.chk&&!P)h+=filt();else if(S.chk&&P)h+=filt();
 h+=table(P);
 if(!P){if(!S.chk)h+=runs()+'<div class="note">Free to use is on hand plus inbound, less what other runs have already claimed.</div>';
  else h+='';h+='<div class="tl"><div class="tile"><small>Run size</small><b>'+n0(RUNGAL)+' gal</b><i>Formula v3</i></div><div class="tile"><small>Ingredients</small><b>'+ING.length+'</b><i>Plus water</i></div><div class="tile'+(S.flag?' bad':'')+'"><small>To order</small><b id="k-s">'+(S.flag?'1':'')+'</b><i>'+(S.flag?'Flavor base':S.chk?'Show shortages to see':'After the check')+'</i></div><div class="tile"><small>Line</small><b>Line 2</b><i>Dec 3</i></div></div>'+(S.chk?runs():'<div class="cd rn"><div class="ct">Open supplier orders<span class="mut" style="font-weight:500">Ingredients for Line 2</span></div>'+[['PO-3301','Tea concentrate','Riverbend Tea Co','Dec 2'],['PO-3307','Cane sugar syrup','Fieldstone Sweeteners','Dec 5'],['PO-3312','Bottles, 16 oz','Clearline Packaging','Dec 8']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span>'+r[1]+'</span><span class="mut">'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>');}}
else if(S.scr==='ing'){setNav({m:'inv',bc:['Inventory',['Ingredients','cb-in'],'Flavor base'],t:'Flavor base',chip:['c-bad','Short '+t1(gap(x))+' gal'],scr:'Ingredient',back:1,pa:P?'':'<span class="mut mono" style="font-size:9.6px">FB-12</span>'});
 var tl='<div class="'+(P?'p2':'tl')+'">'+[['i-oh','On hand',t1(x[3])+' gal','Tanks T-4 and T-6'],['i-ib','Inbound',t1(x[4])+' gal','Nothing on order'],['i-cl','Claimed',t1(x[5])+' gal','Run 116'],['i-fr','Free to use',t1(free(x))+' gal','For Run 118']].map(function(k){return '<div class="tile"><small>'+k[1]+'</small><b id="'+k[0]+'">'+k[2]+'</b>'+(P?'':'<i>'+k[3]+'</i>')+'</div>';}).join('')+'</div>';
 if(P)h=tl+'<div class="cd"><div class="fm"><span>Need</span><b>'+t1(need(x))+'</b><span class="op">less free</span><b>'+t1(free(x))+'</b><span class="op">is</span><b class="res" id="i-sh">'+t1(gap(x))+' short</b></div></div><button type="button" class="bt pri w" id="dr">Draft purchase order</button>';
 else{h=tl+'<div class="dp"><div class="cd new"><div class="ct">Run 118 needs '+t1(need(x))+' gal<span class="ch c-bad">'+t1(gap(x))+' gal short</span></div><div class="fm"><span>Free to use</span><b>'+t1(free(x))+'</b><span class="op">against a need of</span><b>'+t1(need(x))+'</b><span class="op">is</span><b class="res" id="i-sh">'+t1(gap(x))+' short</b></div><div class="fm" style="border-top:1px solid #F0F0F1"><span class="op">Run 118 can still be released. The gap shows on its order until stock arrives.</span></div></div>'+
  '<div class="cd"><div class="side"><span>Nothing is inbound. Order the gap from <b>'+SUP+'</b> at $62.00 a gal, lead time 3 days.</span><button type="button" class="bt pri w" id="dr">Draft purchase order</button></div></div></div>';
  h+='<div class="cd cl"><div class="ct">Claimed by other runs<span class="mut" style="font-weight:500">Flavor base</span></div><div class="row h"><span>Run</span><span>Drink</span><span>Claimed</span><span>Starts</span></div><div class="row"><span class="mono">Run 116</span><span>Peach Iced Tea</span><span>'+t1(x[5])+' gal</span><span>Dec 2</span></div></div>'+table(P);}}
else{var amt=gap(x)*x[6]/10;setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],PO],t:PO,chip:['c-idle','Draft'],scr:'Purchase order',back:1});
 if(P)h='<div class="p2"><div class="tile"><small>Supplier</small><b style="font-family:Inter,sans-serif;font-size:11px">'+SUP+'</b></div><div class="tile"><small>Arrives</small><b>Dec 4</b></div></div><div class="cd po"><div class="row h"><span>Item</span><span>Qty</span><span></span><span>Amount</span></div><div class="row"><span>Flavor base</span><span id="o-q">'+t1(gap(x))+'</span><span></span><span id="o-t">'+m2(amt/100)+'</span></div></div>';
 else{h='<div class="cd new"><div class="kg">'+[['Supplier',SUP],['For','Run 118'],['Arrives','Dec 4'],['Reason','Short for Run 118']].map(function(k){return '<div class="kv"><small>'+k[0]+'</small><b>'+k[1]+'</b></div>';}).join('')+'</div></div>';
  h+='<div class="cd po"><div class="ct">Lines<span class="mut" style="font-weight:500">Drafted from the shortage</span></div><div class="row h"><span>Item</span><span>Qty, gal</span><span>Price</span><span>Amount</span></div><div class="row"><span>Flavor base FB-12</span><span id="o-q">'+t1(gap(x))+'</span><span>$62.00</span><span>'+m2(amt/100)+'</span></div><div class="row tot"><span>Total</span><span></span><span></span><span id="o-t">'+m2(amt/100)+'</span></div></div>';
  h+='<div class="tl"><div class="tile"><small>Free to use</small><b>'+t1(free(x))+' gal</b></div><div class="tile"><small>On this order</small><b>'+t1(gap(x))+' gal</b></div><div class="tile"><small>Run 118 needs</small><b>'+t1(need(x))+' gal</b></div><div class="tile"><small>Short after this order</small><b>0.0 gal</b></div></div>';
  h+='<div class="note">Send '+PO+' for approval. Once it is approved the flavor base for Run 118 shows as covered.</div>';}}
if(P)h+=xw(S.scr==='run'?(S.chk?[['Run size',n0(RUNGAL)+' gal'],['Line','Line 2, Dec 3'],['Formula','v3']]:[['Line','Line 2, Dec 3'],['Formula','v3'],['Ingredients','4 plus water']]):S.scr==='ing'?[['Claimed by','Run 116'],['Supplier',SUP],['Lead time','3 days']]:[['Price','$62.00 a gal'],['Short after this order','0.0'],['Status','Draft']],S.scr==='ing'||(S.scr==='run'&&S.chk));
$('pg').innerHTML=h;S.anim=0;}
function resetState(){S={scr:'run',chk:false,flag:false,open:false,anim:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'chk',target:function(){return $('ck');},prompt:'Check the ingredients for Run 118',where:'below',run:function(){S.chk=true;S.anim=1;render();},
 after:['Check stock before the batch starts','Each ingredient shows what Run 118 needs, what is on hand and inbound, what other runs have claimed and what is free to use.'],pc:'Check stock first'},
{id:'flag',target:function(){return $('fs');},prompt:'Show shortages',where:'below',run:function(){S.flag=true;render();},
 after:['One ingredient is short','Flavor base: Run 118 needs 32.0 gal and 20.0 gal is free to use, so it is 12.0 gal short. The other three are covered.'],pc:'One is short'},
{id:'open',target:function(){return $('r-0');},prompt:'Open the flavor base',where:function(){return ph()?'above':'below';},run:function(){S.open=true;S.scr='ing';render();},
 after:['Nothing inbound to cover it','40.0 gal on hand, 20.0 gal claimed by Run 116 and nothing on order, so 20.0 gal is free for Run 118.'],pc:'Nothing inbound'},
{id:'po',target:function(){return $('dr');},prompt:'Draft a purchase order for the gap',where:function(){return ph()?'above':'below';},run:function(){S.scr='po';render();},
 after:['Order the gap','PO-3318 to Brightwater Flavors: 12.0 gal of flavor base at $62.00, $744.00, arriving Dec 4.'],pc:'Order the gap'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
