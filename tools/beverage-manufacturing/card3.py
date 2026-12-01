"""Beverage manufacturing card 3: Batch runs from mixing to packaging. A horizontal stage rail (a vertical timeline on the
phone stage) with target against actual bars, inside the app shell. Start: MO 2041, 500 gal Citric Sparkling Tea in
16 oz bottles, 8 per case. Mixing (500.0 of 500.0 gal) and blending (498.0 of 500.0 gal, 99.6%) are closed, filling is
open with its output field prefilled (7,840 bottles, read only) and packaging is up next.
Walkthrough: log the filling output (7,840 of 8,000, 98.0%, 160 under target), open the packaging work order (7,840
bottles at 8 per case is 980 cases), close the run (target against actual for every stage), then open finished goods
(980 cases added to stock).
Wording rule for this page: a stage that comes later is never shown as locked or blocked, and nothing on the stage
rail is red. Packaging is simply "Up next" in gray until filling is logged. Numbers are asserted in numbers_check.py."""
SUMMARY = 'Batch runs from mixing to packaging (a manufacturing order moving through four stage work orders, output logged at filling, the packaging work order opened, the run closed with target against actual for each stage, and finished goods added to stock)'
ARIA = 'Interactive product screen: log 7,840 bottles at the filling stage of MO 2041, open packaging for 980 cases, close the run with target against actual for every stage, then see 980 cases added to finished goods'
STEPS = 4
STUDIO = dict(lede='A typical production run screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a quality check stage', 'Require a supervisor note', 'Log scrap', 'Show line speed'],
              built_on='Manufacturing orders, work orders and stock', change='Stages, fields and notes')
STORY = [('Run', 'pro', 'inline button', 'center'), ('Run', 'pro', 'stage card', 'top right'),
         ('Packaging', 'pro', 'primary button', 'bottom right'), ('Run summary', 'pro', 'tile', 'top left')]

CSS = (
 '.ctx{font-size:9.8px;color:#52525B;display:flex;gap:6px;align-items:center;flex-wrap:wrap}.ctx b{color:#18181B;font-weight:600}.ctx .sp{color:#D4D4D8}'
 '.rl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;position:relative}'
 '.sg{border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:8px 10px;display:flex;flex-direction:column;gap:4px;text-align:left;font:inherit;color:#18181B;min-width:0;position:relative;transition:border-color .2s,box-shadow .2s}'
 '.sg .sgh{display:flex;align-items:center;justify-content:space-between;gap:6px}.sg .sgh b{font-size:10.4px;font-weight:600}.sg small{font-size:8.6px;color:#71717A;font-family:var(--mn)}'
 '.sg .nm{font-family:var(--mn);font-size:12.5px;font-weight:600}.sg .nm i{font-style:normal;font-size:9px;color:#71717A;font-weight:500}.sg .ps{font-size:8.8px;color:#71717A}.sg.cur{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.sg.nx{background:#FAFAFA}.sg.nx .nm{color:#A1A1AA}'
 'button.sg{cursor:pointer}button.sg:hover,button.sg.fakehover{border-color:#18181B;box-shadow:0 0 0 1px #18181B}button.sg:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.ba{height:7px;border-radius:4px;background:#F4F4F5;position:relative;overflow:hidden}.ba i{position:absolute;left:0;top:0;bottom:0;background:#52525B;border-radius:4px;transition:width .6s ease}.sg.cur .ba i{background:#18181B}'
 '.sg.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.wo{display:grid;grid-template-columns:1fr 200px;gap:10px}.wo .cd{display:flex;flex-direction:column}.wo .in{padding:10px 11px;display:flex;flex-direction:column;gap:8px}'
 '.kg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 12px;padding:9px 11px}.side{display:flex;flex-direction:column;gap:7px;padding:10px 11px;font-size:9.8px;color:#52525B;line-height:1.45}.side b{color:#18181B}.side .bt.w{text-align:center;height:30px}'
 '.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0;text-align:left;font:inherit;color:#18181B}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile i{font-style:normal;font-size:8.4px;color:#A1A1AA;white-space:nowrap}.tile .sk{display:block;height:12px;width:54%;margin:4px 0 3px;border-radius:4px;background:#EDEDEF}'
 'button.tile{cursor:pointer;transition:border-color .2s,box-shadow .2s}button.tile:hover,button.tile.fakehover{border-color:#18181B;box-shadow:0 0 0 1px #18181B}button.tile:focus-visible{outline:2px solid #18181B;outline-offset:1px}.tile.new b{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.lg .row{grid-template-columns:52px 80px 1fr 90px;font-size:9.6px;white-space:nowrap}.lg .row span:last-child{text-align:right;font-family:var(--mn)}'
 '.ta .row{grid-template-columns:1fr 90px 90px 92px;font-size:9.8px;min-height:28px;white-space:nowrap}.ta .row span:nth-child(n+2){text-align:right;font-family:var(--mn)}.ta .row.h span{font-family:Inter,sans-serif}'
 '.ta .bw{display:inline-block;width:40px;height:6px;border-radius:3px;background:#F4F4F5;margin-right:6px;vertical-align:1px;overflow:hidden}.ta .bw i{display:block;height:100%;background:#52525B}'
 '.note{border:1px solid #E4E4E7;background:#FAFAFA;border-radius:8px;padding:8px 10px;font-size:9.6px;line-height:1.45;color:#52525B}.cd.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.fgl .row{grid-template-columns:1fr 90px 80px 70px;font-size:9.8px;min-height:28px;white-space:nowrap}.fgl .row span:nth-child(n+2){text-align:right;font-family:var(--mn)}.fgl .row.hi{background:#F0FDF4}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:30px;padding:0 10px 0 26px;position:relative;border:0;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10px;color:#18181B;text-align:left}.vl .vr:first-child{border-top:0}'
 '.vl .vr::before{content:"";position:absolute;left:12px;top:0;bottom:0;width:1px;background:#D4D4D8}.vl .vr::after{content:"";position:absolute;left:9px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#fff;border:1.5px solid #71717A}.vl .vr.cur{background:#F4F4F5}.vl .vr.cur::after{background:#18181B;border-color:#18181B}'
 '.vl .vv{display:flex;align-items:center;gap:8px}.vl .vv small{font-family:var(--mn);font-size:10px;min-width:40px;text-align:right}.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#E4E4E7}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.shot.ph .bt.w{width:100%;min-height:40px;font-size:10.6px}'
 '.p2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.p2 .tile{padding:4px 9px}.p2 .tile b{font-size:12.5px}.shot.ph button.tile{min-height:40px}'
 '.shot.ph .ta .row{grid-template-columns:1fr 70px 46px;min-height:22px;font-size:10px}.shot.ph .ta .row span:nth-child(2){display:none}.shot.ph .ta .bw{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .tile,.pg .ct,.pg .row,.pg .rof,.pg .sg,.pg .vr,.pg .ctx,.pg .side,.pg .note,.pg .kg,.pg .bt';
var MO='MO 2041',BOT=8000,LOGB=7840,PERC=8,S;
/* stage, work order, unit, target, actual (gal in tenths, bottles and cases whole) */
function stg(){return [['Mixing','WO-2041-1','gal',5000,5000,10],['Blending','WO-2041-2','gal',5000,4980,10],['Filling','WO-2041-3','bottles',BOT,S.fill?LOGB:null,1],['Packaging','WO-2041-4','cases',BOT/PERC,S.pk?LOGB/PERC:null,1]];}
function fmt(v,d){return d===10?(v/10).toFixed(1):n0(v);}
function pct(a,t){return (Math.floor(a*1000/t)/10).toFixed(1)+'%';}
function cases(){return LOGB/PERC;}
function sg(x,i,P){var st=x[4]!==null&&(i<2||(i===2&&S.fill)||(i===3&&S.closed)),cur=!st&&(i===2&&!S.fill||i===3&&S.fill),nx=i===3&&!S.fill,btn=i===3&&S.fill&&S.scr==='run';
 var chip=st?'<span class="ch c-ok">Closed</span>':cur?'<span class="ch c-info">Open</span>':'<span class="ch c-idle">Up next</span>';
 var nm=x[4]!==null?fmt(x[4],x[5])+' <i>of '+fmt(x[3],x[5])+' '+x[2]+'</i>':(nx?'Opens after filling':'Not logged yet');
 var t=btn?'button':'div';
 return '<'+t+(btn?' type="button"':'')+' class="sg'+(cur?' cur':'')+(nx?' nx':'')+(S.anim&&i>=2?' new':'')+'" id="sg-'+i+'"><span class="sgh"><b>'+x[0]+'</b>'+chip+'</span>'+(P?'<span class="nm" id="sv-'+i+'">'+(x[4]!==null?fmt(x[4],x[5]):'')+'</span>':'<small>'+x[1]+'</small><span class="nm" id="sv-'+i+'">'+nm+'</span><span class="ba"><i style="width:'+(x[4]!==null?Math.round(x[4]*100/x[3]):0)+'%"></i></span><span class="ps" id="sp-'+i+'">'+(x[4]!==null?pct(x[4],x[3])+' of target':nx?'Starts when filling is logged':'Log output when the stage ends')+'</span>')+'</'+t+'>';}
function rail(P){if(!P)return '<div class="rl">'+stg().map(function(x,i){return sg(x,i,P);}).join('')+'</div>';
 return '<div class="cd vl">'+stg().map(function(x,i){var st=i<2||(i===2&&S.fill)||(i===3&&S.closed),cur=!st&&(i===2&&!S.fill||i===3&&S.fill),btn=i===3&&S.fill&&S.scr==='run',t=btn?'button':'div';
  return '<'+t+(btn?' type="button"':'')+' class="vr'+(cur?' cur':'')+'" id="sg-'+i+'"><span>'+x[0]+'</span><span class="vv">'+(st?'<span class="ch c-ok">Closed</span>':cur?'<span class="ch c-info">Open</span>':'<span class="ch c-idle">Up next</span>')+'<small id="sv-'+i+'">'+(x[4]!==null?fmt(x[4],x[5]):'')+'</small></span></'+t+'>';}).join('')+'</div>';}
function ctx(){return '<div class="ctx"><b>'+MO+'</b><span class="sp">|</span><span>500 gal Citric Sparkling Tea</span><span class="sp">|</span><span>16 oz bottles, '+PERC+' per case</span><span class="sp">|</span><span>Formula v3</span></div>';}
function fgTile(btn){return '<'+(btn?'button type="button"':'div')+' class="tile'+(S.closed?' new':'')+'" id="fg"><small>Finished goods</small>'+(S.closed?'<b id="fg-v">+'+n0(cases())+' cases</b>':'<span class="sk"></span>')+'<i>'+(S.closed?'Lot FG-2041, in stock':'Added when the run closes')+'</i></'+(btn?'button':'div')+'>';}
function tiles(btn){return '<div class="tl">'+fgTile(btn)+'<div class="tile"><small>Run started</small><b>Dec 1</b><i>6:10 am, Line 2</i></div><div class="tile"><small>Stages closed</small><b id="k-c">'+(S.closed?4:S.fill?3:2)+' of 4</b><i>One work order each</i></div><div class="tile"><small>Crew</small><b>4</b><i>Logging from tablets</i></div></div>';}
function log(){var r=[['6:42','Mixing','Output logged by A. Reyes','500.0 gal'],['8:15','Blending','Output logged by J. Patel','498.0 gal']];if(S.fill)r.push(['11:30','Filling','Output logged by M. Chen',n0(LOGB)+' bottles']);if(S.closed)r.push(['12:55','Packaging','Run closed by L. Ortiz',n0(cases())+' cases']);
 return '<div class="cd lg"><div class="ct">Stage log<span class="mut" style="font-weight:500">From the floor tablets</span></div>'+r.slice(-3).map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mut">'+x[2]+'</span><span>'+x[3]+'</span></div>';}).join('')+'</div>';}
function summary(P){var h='<div class="cd ta new"><div class="ct">'+(P?'Target vs actual':'Target against actual, '+MO)+'</div>'+(P?'':'<div class="row h"><span>Stage</span><span>Target</span><span>Actual</span><span>Of target</span></div>');
 stg().forEach(function(x,i){h+='<div class="row"><span>'+x[0]+'</span><span>'+fmt(x[3],x[5])+' '+x[2]+'</span><span id="ta-'+i+'">'+fmt(x[4],x[5])+(P?'':' '+x[2])+'</span><span id="tp-'+i+'">'+(P?'':'<span class="bw"><i style="width:'+Math.round(x[4]*100/x[3])+'%"></i></span>')+pct(x[4],x[3])+'</span></div>';});
 return h+'</div>';}
function render(){var P=ph(),h='',bc0=['Production',['Runs','cb-rn'],[MO,'cb-mo']];
if(S.scr==='run'){setNav({m:'pro',bc:['Production',['Runs','cb-rn'],MO],t:MO+', Citric Sparkling Tea',chip:['c-info','In progress'],scr:'Run',back:P?1:0,pa:P?'':'<span class="mut mono" style="font-size:9.6px">Line 2</span>'});
 var fld=S.fill?'':rof({l:'Filling output, bottles',id:'fo',v:n0(LOGB),b:'Log output',bid:'lo',cx:''});
 if(P)h=rail(P)+fld+(S.fill?'<div class="p2"><div class="tile"><small>Filling</small><b id="f-a">'+n0(LOGB)+'</b></div><div class="tile"><small>Of target</small><b id="f-p">'+pct(LOGB,BOT)+'</b></div></div>':'');
 else{h=ctx()+rail(P);
  h+='<div class="wo"><div class="cd"><div class="ct">'+(S.fill?'Filling, WO-2041-3<span class="ch c-ok">Closed</span>':'Filling, WO-2041-3<span class="ch c-info">Open</span>')+'</div><div class="in">'+(S.fill?'<div class="kg"><div class="kv"><small>Target</small><b>'+n0(BOT)+' bottles</b></div><div class="kv"><small>Actual</small><b id="f-a">'+n0(LOGB)+' bottles</b></div><div class="kv"><small>Of target</small><b id="f-p">'+pct(LOGB,BOT)+'</b></div></div><span class="mut" style="font-size:9.6px" id="f-u">'+n0(BOT-LOGB)+' bottles under target, '+pct(BOT-LOGB,BOT)+' of the run</span>':fld+'<span class="mut" style="font-size:9.6px">Filling started 9:05 am from 498.0 gal of blended tea.</span>')+'</div></div>';
  h+='<div class="cd"><div class="side">'+(S.fill?'<span><b>Packaging</b> is open. Open it to see the case count from the bottles filled.</span>':'<span>Log the bottle count when filling ends. Packaging opens with that count.</span>')+'</div></div></div>'+tiles(false)+log()+'<div class="cd lg"><div class="ct">Ingredient lots in this run<span class="mut" style="font-weight:500">Drawn at mixing</span></div>'+[['FB-1240','Flavor base','Formula v3','20.0 gal'],['SW-3320','Sweetener blend','Formula v3','40.0 gal'],['TC-7802','Tea concentrate','Formula v3','50.0 gal']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mut">'+x[2]+'</span><span>'+x[3]+'</span></div>';}).join('')+'</div>';}}
else if(S.scr==='pack'){setNav({m:'pro',bc:bc0.concat(['Packaging']),t:'Packaging, WO-2041-4',chip:['c-info','Open'],scr:'Packaging',back:1});
 if(P)h='<div class="p2"><div class="tile"><small>Bottles in</small><b>'+n0(LOGB)+'</b></div><div class="tile"><small>Per case</small><b>'+PERC+'</b></div><div class="tile"><small>Cases</small><b id="p-c">'+n0(cases())+'</b></div><div class="tile"><small>Planned</small><b>'+n0(BOT/PERC)+'</b></div></div><button type="button" class="bt pri w" id="cr">Close run</button>';
 else{h=ctx()+rail(P)+'<div class="wo"><div class="cd new"><div class="ct">Packaging, WO-2041-4<span class="ch c-info">Open</span></div><div class="kg"><div class="kv"><small>Bottles in</small><b>'+n0(LOGB)+'</b></div><div class="kv"><small>Per case</small><b>'+PERC+'</b></div><div class="kv"><small>Cases packed</small><b id="p-c">'+n0(cases())+'</b></div><div class="kv"><small>Planned</small><b>'+n0(BOT/PERC)+' cases</b></div><div class="kv"><small>Pallet</small><b>PL-2041-A</b></div><div class="kv"><small>Lot</small><b>FG-2041</b></div></div></div>';
  h+='<div class="cd"><div class="side"><span>'+n0(LOGB)+' bottles at '+PERC+' per case is <b>'+n0(cases())+' cases</b>. Close the run to add them to stock.</span><button type="button" class="bt pri w" id="cr">Close run</button></div></div></div>'+tiles(false)+log();}}
else if(S.scr==='sum'){setNav({m:'pro',bc:bc0.concat(['Summary']),t:MO+' summary',chip:['c-ok','Closed'],scr:'Run summary',back:1});
 if(P)h='<div class="p2">'+fgTile(true)+'<div class="tile"><small>Stages closed</small><b>4 of 4</b></div></div>'+summary(P);
 else h=tiles(true)+summary(P)+'<div class="note">Mixing on target, blending 99.6%, filling and packaging 98.0%. The 160 bottles under target are on the filling work order with its notes.</div>'+log();}
else{setNav({m:'inv',bc:['Inventory',['Finished goods','cb-fg'],'Citric Sparkling Tea'],t:'Citric Sparkling Tea, 16 oz case',chip:['c-ok','In stock'],scr:'Finished goods',back:1});
 var rows=[['FG-2041','Dec 1, '+MO,'+'+n0(cases()),'Today'],['FG-2033','Nov 24, MO 2033','612','Nov 24'],['FG-2027','Nov 17, MO 2027','288','Nov 17']];
 if(P)h='<div class="p2"><div class="tile"><small>Added</small><b id="g-a">+'+n0(cases())+'</b></div><div class="tile"><small>Lot</small><b>FG-2041</b></div></div><div class="cd fgl">'+rows.map(function(r,i){return '<div class="row'+(i?'':' hi')+'"><span class="mono">'+r[0]+'</span><span></span><span>'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>';
 else h='<div class="tl"><div class="tile new"><small>Added from '+MO+'</small><b id="g-a">+'+n0(cases())+' cases</b><i>Lot FG-2041</i></div><div class="tile"><small>Bottles</small><b>'+n0(LOGB)+'</b><i>16 oz, '+PERC+' per case</i></div><div class="tile"><small>Location</small><b>FG-03</b><i>Pallet PL-2041-A</i></div><div class="tile"><small>Best by</small><b>Jun 1</b><i>Six months</i></div></div>'+
  '<div class="cd fgl"><div class="ct">Finished lots<span class="mut" style="font-weight:500">Citric Sparkling Tea, 16 oz case</span></div><div class="row h"><span>Lot</span><span>Made</span><span>Cases</span><span>Received</span></div>'+rows.map(function(r,i){return '<div class="row'+(i?'':' hi')+'"><span class="mono">'+r[0]+'</span><span class="mut" style="font-family:Inter,sans-serif">'+r[1]+'</span><span>'+r[2]+'</span><span class="mut">'+r[3]+'</span></div>';}).join('')+'</div>'+
  '<div class="note">The 980 cases are in stock as lot FG-2041 and can go on the next sales order. The lot keeps its link to '+MO+' and its ingredient lots.</div>';}
if(P)h+=xw(S.scr==='run'?(S.fill?[['Packaging','Open'],['Line','Line 2'],['Formula','v3']]:[['Order',MO],['Target',n0(BOT)+' bottles'],['Per case',''+PERC]]):S.scr==='pack'?[['Lot','FG-2041'],['Pallet','PL-2041-A']]:S.scr==='sum'?[['Closed by','L. Ortiz']]:[['Location','FG-03'],['Best by','Jun 1'],['Pallet','PL-2041-A']],S.scr==='sum'||(S.scr==='run'&&S.fill));
$('pg').innerHTML=h;S.anim=0;}
function resetState(){S={scr:'run',fill:false,pk:false,closed:false,anim:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'log',target:function(){return $('lo');},prompt:'Log the filling output',where:'below',run:function(){S.fill=true;S.anim=1;render();},
 after:['Log output as the stage ends','Filling closes at 7,840 of 8,000 bottles, 98.0% of target, and packaging opens with that count.'],pc:'Log output'},
{id:'pack',target:function(){return $('sg-3');},prompt:'Open the packaging work order',where:'below',run:function(){S.pk=true;S.scr='pack';render();},
 after:['Each stage has its own work order','Packaging is WO-2041-4: 7,840 bottles at 8 per case is 980 cases.'],pc:'One order per stage'},
{id:'close',target:function(){return $('cr');},prompt:'Close the run',where:function(){return ph()?'above':'below';},run:function(){S.closed=true;S.scr='sum';render();},
 after:['Target against actual','Mixing 100.0%, blending 99.6%, filling 98.0% and packaging 980 of 1,000 cases, 98.0%.'],pc:'Target vs actual'},
{id:'fg',target:function(){return $('fg');},prompt:'Open finished goods',where:'below',run:function(){S.scr='fg';render();},
 after:['Finished goods update on close','980 cases of Citric Sparkling Tea are in stock as lot FG-2041.'],pc:'Stock updates'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
