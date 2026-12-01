"""Beverage manufacturing card 4: Lot genealogy, expiry and recall lookups. A left to right trace (ingredient lot,
batches, finished lots, customers) inside the app shell; on the phone stage each level is its own screen with a back
button. Start: the lot field (prefilled TC-7714, tea concentrate, read only) and an empty trace.
Walkthrough: trace the lot (200.0 gal received, 80.0 used, 120.0 on hand, expires Mar 15, 2027, before the next lot
TC-7802 on Apr 30, 2027), open the 80.0 gal used (batches B-0412 50.0 gal and B-0418 30.0 gal, finished lots FG-0412
980 cases and FG-0418 296 cases), open FG-0412 (shipped to Harbor Market 240, Daily Fresh 200 and Corner Co-op 160,
380 on hand; across both lots 820 cases shipped to four customers and 456 on hand), then hold the stock still on hand.
Numbers are asserted in numbers_check.py; every name is invented."""
SUMMARY = 'Lot genealogy, expiry and recall lookups (a flagged tea concentrate lot traced to the two batches that used it, their finished lots and the customers they reached, with expiry by lot and a hold on the stock still on hand)'
ARIA = 'Interactive product screen: trace tea concentrate lot TC-7714 to batches B-0412 and B-0418, follow finished lot FG-0412 to its customers, 820 cases shipped to four customers, then hold the 456 cases and 120.0 gal still on hand'
STEPS = 4
STUDIO = dict(lede='A typical lot trace and recall lookup, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a hold button', 'Email the customer list', 'Show cost of affected cases', 'Add a supplier column'],
              built_on='Lots, batches, receipts and shipments', change='Fields, views and steps')
STORY = [('Lot search', 'trc', 'inline button', 'top right'), ('Trace', 'trc', 'flow node', 'center left'),
         ('Batches', 'trc', 'flow node', 'center'), ('Finished lot', 'trc', 'primary button', 'bottom right')]
# the lot is traced about 1.3 s after the card is in view: start sooner and move the cursor faster
ENGINE_PATCH = [('startDelay:600,lead:900', 'startDelay:250,lead:650')]

CSS = (
 '.empt.big{min-height:150px}.shot.ph .empt.big{min-height:0}'
 '.fl{position:relative;display:grid;grid-template-columns:1fr 1fr 1fr 1.15fr;gap:26px;padding:12px 12px 14px;min-height:150px}.fl svg.ln{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}'
 '.col{display:flex;flex-direction:column;justify-content:center;gap:8px;position:relative;z-index:1}.col>small{font-size:8.6px;color:#A1A1AA;font-weight:500;text-align:center;margin-bottom:2px}.col .ph0{border:1px dashed #E4E4E7;border-radius:7px;padding:10px 6px;text-align:center;font-size:8.6px;color:#A1A1AA}'
 '.nd{border:1px solid #E4E4E7;border-radius:7px;background:#fff;padding:6px 8px;display:flex;flex-direction:column;gap:1px;text-align:left;font:inherit;color:#18181B;line-height:1.3;min-width:0;transition:box-shadow .2s,border-color .2s,background-color .3s}'
 '.nd small{font-size:8px;color:#71717A}.nd b{font-family:var(--mn);font-size:10px;font-weight:600}.nd span{font-size:8.8px;color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nd em{font-style:normal;font-family:var(--mn);font-size:11px;font-weight:600}'
 '.nd.ac{padding:4px 8px;flex-direction:row;align-items:center;justify-content:space-between;gap:6px}.nd.ac span{color:#18181B}.nd.ac em{font-size:9.6px}.nd.root{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.nd.hold{border-color:#FDE68A;background:#FFFBEB}.nd.op{background:#F4F4F5}'
 'button.nd{cursor:pointer}button.nd:hover,button.nd.fakehover{border-color:#18181B;box-shadow:0 0 0 1px #18181B}button.nd:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.ln path{fill:none;stroke:#A1A1AA;stroke-width:1.2}.ln path.hot{stroke:#18181B;stroke-width:1.6}.fl.in .col .nd{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile i{font-style:normal;font-size:8.4px;color:#A1A1AA;white-space:nowrap}.tile.warn{border-color:#FDE68A;background:#FFFBEB}'
 '.kg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px 12px;padding:9px 11px}.note{border:1px solid #E4E4E7;background:#FAFAFA;border-radius:8px;padding:8px 10px;font-size:9.6px;line-height:1.45;color:#52525B}'
 '.dp{display:grid;grid-template-columns:1fr 210px;gap:10px}.side{display:flex;flex-direction:column;gap:7px;padding:10px 11px;font-size:9.8px;color:#52525B;line-height:1.45}.side b{color:#18181B}.side .bt.w{text-align:center;height:30px}'
 '.sh .row{grid-template-columns:1fr 70px 60px 56px;font-size:9.8px;min-height:26px;white-space:nowrap}.sh .row span:nth-child(n+2){text-align:right;font-family:var(--mn)}.sh .row.tot{font-weight:600;background:#FAFAFA}.sh .row.h span{font-family:Inter,sans-serif}'
 '.ex .row{grid-template-columns:70px 1fr 90px 70px;font-size:9.6px;white-space:nowrap}.ex .row span:nth-child(n+3){text-align:right;font-family:var(--mn)}.ex .row.on{background:#F4F4F5}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:26px;padding:0 10px 0 22px;position:relative;border:0;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10px;color:#18181B;text-align:left}.vl .vr:first-child{border-top:0}'
 '.vl .vr::before{content:"";position:absolute;left:10px;top:0;bottom:0;width:1px;background:#D4D4D8}.vl .vr::after{content:"";position:absolute;left:7px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#fff;border:1.5px solid #71717A}'
 '.vl .vr.k1{padding-left:34px}.vl .vr.k1::after{left:19px}.vl .vr b{font-family:var(--mn);font-size:10px}.vl .vr small{color:#52525B;font-size:9.6px;font-family:var(--mn)}'
 '.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.shot.ph .bt.w{min-height:40px;width:100%;font-size:10.6px}.shot.ph .empt.big{padding:12px}'
 '.ph2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.ph2 .tile{padding:4px 9px}.ph2 .tile b{font-size:12px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .tile,.pg .ct,.pg .nd,.pg .col>small,.pg .row,.pg .empt,.pg .rof,.pg .side,.pg .note,.pg .vr,.pg .bt,.pg .kg';
var LOT='TC-7714',SUP='Riverbend Tea Co',REC=2000,EXP='Mar 15, 2027',NEXT='TC-7802',NEXP='Apr 30, 2027',HOLD='H-0142';
/* batch, drink, tenths of a gallon used, finished lot, cases made, shipments */
var B=[['B-0412','Citric Sparkling Tea',500,'FG-0412',980,[['Harbor Market','SO-6120',240],['Daily Fresh','SO-6124',200],['Corner Co-op','SO-6131',160]]],
       ['B-0418','Peach Iced Tea',300,'FG-0418',296,[['Harbor Market','SO-6140',100],['Lakeside Foods','SO-6143',120]]]];
var S;
function t1(t){return (t/10).toFixed(1);}
function used(){var t=0;B.forEach(function(b){t+=b[2];});return t;}
function onh(){return REC-used();}
function shp(b){var t=0;b[5].forEach(function(x){t+=x[2];});return t;}
function left(b){return b[4]-shp(b);}
function allShp(){return shp(B[0])+shp(B[1]);}
function allLeft(){return left(B[0])+left(B[1]);}
function cust(){var m={},o=[];B.forEach(function(b){b[5].forEach(function(x){if(!(x[0]in m)){m[x[0]]=0;o.push(x[0]);}m[x[0]]+=x[2];});});return o.map(function(n){return [n,m[n]];});}
function nd(o){var t=o.btn?'button':'div';return '<'+t+(o.btn?' type="button"':'')+' class="nd'+(o.cls?' '+o.cls:'')+'" id="'+o.id+'">'+(o.k?'<small>'+o.k+'</small>':'')+'<b>'+o.b+'</b>'+(o.s?'<span>'+o.s+'</span>':'')+(o.q?'<em>'+o.q+'</em>':'')+'</'+t+'>';}
var EDGES;
function links(){var fl=root.getElementById('fl');if(!fl)return;var sv=fl.querySelector('svg'),p='',F=fl.getBoundingClientRect(),k=F.width/fl.offsetWidth||1;function bx(e){var r=e.getBoundingClientRect();return{l:(r.left-F.left)/k,t:(r.top-F.top)/k,w:r.width/k,h:r.height/k};}
 EDGES.forEach(function(e){var a=$(e[0]),b=$(e[1]);if(!a||!b)return;a=bx(a);b=bx(b);var x1=a.l+a.w,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2,m=(x1+x2)/2;
  p+='<path class="'+(e[2]?'hot':'')+'" d="M'+x1+' '+y1+'C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2+'"/>';});sv.innerHTML=p;}
function field(){return rof({l:'Ingredient lot',id:'il',v:LOT,b:S.scr==='search'?'Trace lot':'Traced',bid:'tr',cx:ph()?'':'Tea concentrate, '+SUP});}
function flow(){var sc=S.scr,h='<div class="cd"><div class="fl in" id="fl"><svg class="ln" aria-hidden="true"></svg>';EDGES=[];
 h+='<div class="col"><small>Ingredient lot</small>'+nd({id:'n-lot',k:SUP,b:LOT,s:'Tea concentrate',cls:'root'})+nd({id:'n-oh',k:'Still on hand',b:t1(onh())+' gal',s:S.hold?'On hold':'Expires '+EXP,cls:S.hold?'hold':''})+'</div>';
 if(sc==='trace'){h+='<div class="col"><small>Batches</small>'+nd({id:'n-us',k:'Used in 2 batches',b:t1(used())+' gal',s:'Open the batches',btn:1})+'</div><div class="col"><small>Finished lots</small><div class="ph0">Open the batches</div></div><div class="col"><small>Customers</small><div class="ph0">Follow a finished lot</div></div>';EDGES=[['n-lot','n-us',1]];}
 else{h+='<div class="col"><small>Batches</small>'+B.map(function(b,i){return nd({id:'n-b'+i,k:b[1],b:b[0],q:'<span id="bu-'+i+'">'+t1(b[2])+'</span> <small>gal</small>'});}).join('')+'</div>';
  h+='<div class="col"><small>Finished lots</small>'+B.map(function(b,i){return nd({id:'n-f'+i,k:b[0],b:b[3],q:'<span id="fc-'+i+'">'+n0(b[4])+'</span> <small>cases</small>',btn:i===0&&sc==='batches',cls:i===0&&sc==='fg'?'op':''});}).join('')+'</div>';
  EDGES=[['n-lot','n-b0',1],['n-lot','n-b1',1],['n-b0','n-f0',1],['n-b1','n-f1',1]];
  if(sc==='fg'){h+='<div class="col"><small>Customers</small>'+cust().map(function(c,i){return '<div class="nd ac" id="n-c'+i+'"><span>'+c[0]+'</span><em id="cc-'+i+'">'+c[1]+'</em></div>';}).join('')+'</div>';
   cust().forEach(function(c,i){B.forEach(function(b,j){if(b[5].some(function(x){return x[0]===c[0];}))EDGES.push(['n-f'+j,'n-c'+i,j===0]);});});}
  else h+='<div class="col"><small>Customers</small><div class="ph0">Open a finished lot</div></div>';}
 return h+'</div></div>';}
function lotCard(){return '<div class="cd"><div class="ct">Lot '+LOT+'<span class="mut" style="font-weight:500">From the receipt</span></div><div class="kg">'+[['Received','<span id="l-rc">'+t1(REC)+' gal</span>'],['Used','<span id="l-us">'+t1(used())+' gal</span>'],['On hand','<span id="l-oh">'+t1(onh())+' gal</span>'],['Expires',EXP]].map(function(k){return '<div class="kv"><small>'+k[0]+'</small><b>'+k[1]+'</b></div>';}).join('')+'</div></div>';}
function expiry(){return '<div class="cd ex"><div class="ct">Tea concentrate by lot<span class="mut" style="font-weight:500">Oldest expiry used first</span></div>'+[[LOT,'Received Nov 2, '+SUP,t1(onh())+' gal',EXP.replace(', 2027','')],[NEXT,'Received Nov 20, '+SUP,'200.0 gal',NEXP.replace(', 2027','')]].map(function(r,i){return '<div class="row'+(i?'':' on')+'"><span class="mono">'+r[0]+'</span><span class="mut">'+r[1]+'</span><span>'+r[2]+'</span><span>'+r[3]+'</span></div>';}).join('')+'</div>';}
function tiles(){return '<div class="tl"><div class="tile"><small>Shipped</small><b id="t-sh">'+n0(allShp())+'</b><i>Cases, both lots</i></div><div class="tile'+(S.hold?' warn':'')+'"><small>'+(S.hold?'On hold':'On hand')+'</small><b id="t-oh">'+allLeft()+'</b><i>Cases, both lots</i></div><div class="tile"><small>Customers</small><b id="t-cu">'+cust().length+'</b><i>Harbor Market counted once</i></div><div class="tile'+(S.hold?' warn':'')+'"><small>Concentrate '+(S.hold?'on hold':'on hand')+'</small><b>'+t1(onh())+'</b><i>Gal, lot '+LOT+'</i></div></div>';}
function ships(){var b=B[0],h='<div class="cd sh"><div class="ct">Shipments, '+b[3]+'<span class="mut" style="font-weight:500">'+b[1]+'</span></div><div class="row h"><span>Customer</span><span>Order</span><span>Cases</span><span>Shipped</span></div>';
 b[5].forEach(function(x,i){h+='<div class="row"><span>'+x[0]+'</span><span>'+x[1]+'</span><span id="sh-'+i+'">'+x[2]+'</span><span class="mut">Nov '+(24+i)+'</span></div>';});
 return h+'<div class="row tot"><span>Still on hand</span><span></span><span id="sh-l">'+left(b)+'</span><span></span></div></div>';}
function holdCard(){return '<div class="cd"><div class="side">'+(S.hold?'<span class="ch c-warn" id="h-st">On hold, '+HOLD+'</span><span><b>'+allLeft()+'</b> cases and <b>'+t1(onh())+' gal</b> of '+LOT+' are held until quality releases them.</span>':'<span>Still on hand: <b>'+allLeft()+'</b> cases across '+B[0][3]+' and '+B[1][3]+', and <b>'+t1(onh())+' gal</b> of '+LOT+'.</span><button type="button" class="bt pri w" id="hd">Hold stock on hand</button>')+'</div></div>';}
function render(){var P=ph(),h='',bc0=['Traceability',['Lot lookup','cb-ll'],[LOT,'cb-lot']];
if(S.scr==='search'){setNav({m:'trc',bc:['Traceability','Lot lookup'],t:'Lot lookup',scr:'Lot search',back:P?1:0});
 h=field()+'<div class="empt big"><b>Trace an ingredient lot</b><span>'+(P?'See every batch, lot and customer it reached.':'From the supplier lot to every batch, finished lot and customer it reached, with expiry by lot and the stock still on hand.')+'</span></div>'+(P?'':'<div class="cd ex"><div class="ct">Recent lookups<span class="mut" style="font-weight:500">Quality team</span></div>'+[['SW-3301','Sweetener blend, mock recall','Nov 18'],['CA-0915','Citric acid, supplier notice','Oct 30'],['FB-1208','Flavor base, mock recall','Oct 12']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span class="mut">'+r[1]+'</span><span></span><span class="mono mut">'+r[2]+'</span></div>';}).join('')+'</div>'+
  '<div class="cd ex"><div class="ct">Ingredient lots expiring next<span class="mut" style="font-weight:500">Used first</span></div>'+[['SW-3320','Sweetener blend','310.0 gal','Jan 8'],['FB-1240','Flavor base','40.0 gal','Feb 2'],['CA-0990','Citric acid','100.0 lb','Jun 30']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span class="mut">'+r[1]+'</span><span>'+r[2]+'</span><span>'+r[3]+'</span></div>';}).join('')+'</div>'+
  '<div class="cd ex"><div class="ct">Holds this quarter<span class="mut" style="font-weight:500">Released after review</span></div>'+[['H-0131','Lemon Soda, FG-0377','Released','Oct 20'],['H-0124','Sweetener blend, SW-3188','Released','Sep 29']].map(function(r){return '<div class="row"><span class="mono">'+r[0]+'</span><span class="mut">'+r[1]+'</span><span>'+r[2]+'</span><span class="mono mut">'+r[3]+'</span></div>';}).join('')+'</div>');}
else if(S.scr==='trace'){setNav({m:'trc',bc:bc0.slice(0,2).concat([LOT]),t:LOT+', tea concentrate',chip:['c-info','Traced'],scr:'Trace',back:1});
 if(P)h='<div class="cd vl"><div class="vr"><span>Lot <b>'+LOT+'</b></span><small>'+SUP+'</small></div><div class="vr k1"><span>Received</span><small id="l-rc">'+t1(REC)+' gal</small></div><button type="button" class="vr k1" id="n-us"><span>Used in 2 batches</span><small id="l-us">'+t1(used())+' gal</small></button><div class="vr k1"><span>On hand</span><small id="l-oh">'+t1(onh())+' gal</small></div><div class="vr k1"><span>Expires</span><small>'+EXP+'</small></div></div>';
 else h=field()+flow()+lotCard()+expiry()+'<div class="note">'+LOT+' expires '+EXP+', before '+NEXT+' on '+NEXP+', so it is drawn first.</div>';}
else if(S.scr==='batches'){setNav({m:'trc',bc:bc0.concat(['Batches']),t:'Batches using '+LOT,chip:['c-info','2 batches'],scr:'Batches',back:1});
 if(P)h='<div class="cd vl">'+B.map(function(b,i){return '<div class="vr"><span>'+b[0]+' <span class="mut">'+b[1]+'</span></span><small id="bu-'+i+'">'+t1(b[2])+' gal</small></div>'+(i===0?'<button type="button" class="vr k1" id="n-f0">':'<div class="vr k1">')+'<span>'+b[3]+'</span><small id="fc-'+i+'">'+n0(b[4])+' cases</small>'+(i===0?'</button>':'</div>');}).join('')+'</div>';
 else h=field()+flow()+'<div class="tl"><div class="tile"><small>Used</small><b>'+t1(used())+' gal</b><i>50.0 plus 30.0</i></div><div class="tile"><small>Batches</small><b>2</b><i>Nov 21 and Nov 23</i></div><div class="tile"><small>Finished cases</small><b>'+n0(B[0][4]+B[1][4])+'</b><i>Two finished lots</i></div><div class="tile"><small>On hand</small><b>'+t1(onh())+' gal</b><i>Lot '+LOT+'</i></div></div>'+lotCard()+expiry();}
else{setNav({m:'trc',bc:bc0.concat([[ 'Batches','cb-bt'],B[0][3]]),t:B[0][3]+', '+B[0][1],chip:S.hold?['c-warn','Hold placed']:['c-info','4 customers'],scr:'Finished lot',back:1});
 if(P)h='<div class="ph2"><div class="tile"><small>Shipped</small><b id="t-sh">'+n0(allShp())+'</b></div><div class="tile'+(S.hold?' warn':'')+'"><small>'+(S.hold?'On hold':'On hand')+'</small><b id="t-oh">'+allLeft()+'</b></div></div><div class="cd vl">'+cust().map(function(c,i){return '<div class="vr"><span>'+c[0]+'</span><small id="cc-'+i+'">'+c[1]+'</small></div>';}).join('')+'</div>'+(S.hold?'<div class="ph2"><div class="tile warn"><small>Hold</small><b id="h-st">'+HOLD+'</b></div><div class="tile warn"><small>Concentrate</small><b>'+t1(onh())+' gal</b></div></div>':'<button type="button" class="bt pri w" id="hd">Hold stock on hand</button>');
 else h=flow()+tiles()+'<div class="dp">'+ships()+holdCard()+'</div>';}
if(P&&S.scr!=='search')h+=xw(S.scr==='trace'?[['Next lot',NEXT+', '+NEXP],['Supplier',SUP]]:S.scr==='batches'?[['Finished cases',n0(B[0][4]+B[1][4])],['Next lot',NEXT+', '+NEXP],['Supplier',SUP]]:[['Customers','4'],['Lots','FG-0412, FG-0418']],S.scr==='fg');
$('pg').innerHTML=h;links();}
if('ResizeObserver'in window)new ResizeObserver(function(){if(S)links();}).observe($('pg'));
function resetState(){S={scr:'search',hold:false};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'trace',target:function(){return $('tr');},prompt:'Trace lot TC-7714',where:'below',run:function(){S.scr='trace';render();},
 after:['Search the flagged supplier lot','TC-7714: 200.0 gal received, 80.0 gal used and 120.0 gal on hand. It expires Mar 15, 2027, before TC-7802.'],pc:'Search the lot'},
{id:'bat',target:function(){return $('n-us');},prompt:'Open the 80.0 gal used',where:function(){return ph()?'above':'below';},run:function(){S.scr='batches';render();},
 after:['See every batch it went into','B-0412 used 50.0 gal and made 980 cases as FG-0412. B-0418 used 30.0 gal and made 296 cases as FG-0418.'],pc:'Batches it reached'},
{id:'fg',target:function(){return $('n-f0');},prompt:'Follow FG-0412 to its customers',where:function(){return ph()?'above':'below';},run:function(){S.scr='fg';render();},
 after:['Follow it to customers','FG-0412 went to Harbor Market, Daily Fresh and Corner Co-op. Across both lots, 820 cases reached four customers and 456 are on hand.'],pc:'Customers reached'},
{id:'hold',target:function(){return $('hd');},prompt:'Hold the stock still on hand',where:function(){return ph()?'above':'below';},run:function(){S.hold=true;render();},
 after:['Hold what is still on hand','Hold H-0142 on 456 cases and 120.0 gal of TC-7714 until quality releases them.'],pc:'Hold the rest'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
