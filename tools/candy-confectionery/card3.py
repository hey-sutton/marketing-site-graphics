"""Candy and confectionery card 3: Lots & Allergen Traceability. A left to right trace (ingredient lot, batches,
finished packs, customers) with an allergen record strip under the packs, inside the app shell.
Start: the lot field prefilled with CHOC-D-4417 (read only) and an empty trace. Walkthrough: Search lot (two batches
appear), open batch B-0211 (finished packs and the allergen record on each), show customers (cases shipped), Trace a
customer order (Mercer Gifts walks back to the lot). Weights are held in tenths of a kg. Numbers are asserted in
numbers_check.py. Every company name is invented."""
SUMMARY = 'Lots and Allergen Traceability (a chocolate lot searched from a prefilled field, the two batches that used it, their finished packs with the allergen record on each, the customers they shipped to, then one customer order traced back to the lot)'
ARIA = 'Interactive product screen: search chocolate lot CHOC-D-4417, see batches B-0211 and B-0214, their packs and allergen records, the customers that received 1,190 packs, then trace a Mercer Gifts order back to the lot'
STEPS = 4
STUDIO = dict(lede='A typical lot and allergen trace, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a recall hold', 'Email the customer list', 'Show supplier certificate', 'Add an allergen column'],
              built_on='Lots, batches, packs and orders', change='Fields, views and steps')
STORY = [('Lot search', 'trc', 'field button', 'top'), ('Lot trace', 'trc', 'flow node', 'center left'),
         ('Lot trace', 'trc', 'column button', 'right'), ('Lot trace', 'trc', 'primary button', 'bottom')]

CSS = (
 '.fl{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;padding:10px 12px 12px;min-height:226px}.fl svg.ln{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}'
 '.col{display:flex;flex-direction:column;justify-content:center;gap:7px;position:relative;z-index:1;min-width:0}.col>small{font-size:8.6px;color:#A1A1AA;font-weight:500;text-align:center;margin-bottom:2px}'
 '.nd{border:1px solid #E4E4E7;border-radius:7px;background:#fff;padding:5px 8px;display:flex;flex-direction:column;gap:1px;text-align:left;font:inherit;color:#18181B;line-height:1.3;min-width:0;transition:box-shadow .2s,border-color .2s}'
 '.nd small{font-size:8px;color:#71717A}.nd b{font-family:var(--mn);font-size:10px;font-weight:600}.nd span{font-size:8.8px;color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nd em{font-style:normal;font-family:var(--mn);font-size:9.2px;font-weight:600}'
 '.nd.ac{padding:5px 8px;flex-direction:row;align-items:center;justify-content:space-between;gap:6px}.nd.ac span{color:#18181B}.nd.root{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.nd.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 'button.nd{cursor:pointer}button.nd:hover,button.nd.fakehover{border-color:#18181B;box-shadow:0 0 0 1px #18181B}button.nd:focus-visible,.cbn:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.ph0{border:1px dashed #E4E4E7;border-radius:7px;background:#FAFAFA;color:#A1A1AA;font-size:8.8px;text-align:center;padding:12px 6px;line-height:1.35}'
 '.cbn{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;font:inherit;font-size:9.6px;font-weight:500;cursor:pointer;transition:background-color .2s}.cbn:hover,.cbn.fakehover{background:#F4F4F5}'
 '.ln path{fill:none;stroke:#A1A1AA;stroke-width:1.2}.ln path.hot{stroke:#18181B;stroke-width:1.6}'
 '.alg{border:1px solid #FDE68A;background:#FFFBEB;border-radius:7px;padding:5px 8px;font-size:8.6px;line-height:1.5;color:#78350F}.alg b{display:block;font-size:8.4px;font-weight:600;color:#92400E}'
 '.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:14px;font-weight:600}'
 '.dt .row{grid-template-columns:100px 1fr 110px 90px;font-size:9.8px;min-height:28px;white-space:nowrap}.dt .row span:nth-child(n+3){text-align:right}'
 '.ft{display:flex;justify-content:flex-end;padding:0}.ft .bt{height:30px;font-size:10.2px}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:24px;padding:0 9px 0 22px;position:relative;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.2px;color:#18181B;border-left:0;border-right:0;border-bottom:0;text-align:left}'
 '.vl .vr::before{content:"";position:absolute;left:10px;top:0;bottom:0;width:1px;background:#D4D4D8}.vl .vr::after{content:"";position:absolute;left:7px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#fff;border:1.5px solid #71717A}.vl .vr:first-child{border-top:0}'
 '.vl .vr.k1{padding-left:34px}.vl .vr.k1::after{left:19px}.vl .vr b{font-family:var(--mn);font-size:10px}.vl .vr small{color:#71717A;font-size:9.4px;font-family:var(--mn)}.vl .vr .ag{font-family:Inter,sans-serif;color:#92400E;background:#FEF3C7;border-radius:4px;padding:1px 5px;font-size:8.8px}'
 '.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.shot.ph .cbn{height:40px;width:100%;font-size:11px}.shot.ph .empt{padding:14px 10px}'
 '.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .nd,.pg .col>small,.pg .ph0,.pg .alg,.pg .cbn,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .ft,.pg .xw';
var LOT='CHOC-D-4417',REC=10000;
var BAT=[['B-0211','Dark Truffle',3000,'Oct 20','Assortment boxes',1000,'boxes'],['B-0214','Mint Bark',1500,'Oct 23','Mint bark bags',600,'bags']];
var CUS=[['Mercer Gifts',0,400,'SO-5102','Nov 3'],['Web store',0,340,'Web orders','Nov 1 to 28'],['Harbor Candy Co',1,450,'SO-5117','Nov 9']];
var S;
function kg(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' kg';}
function used(){return BAT[0][2]+BAT[1][2];}
function shipped(b){var t=0;CUS.forEach(function(c){if(b===undefined||c[1]===b)t+=c[2];});return t;}
function onhand(b){return b===undefined?onhand(0)+onhand(1):BAT[b][5]-shipped(b);}
function nd(o){var t=o.btn?'button':'div';return '<'+t+(o.btn?' type="button"':'')+' class="nd'+(o.cls?' '+o.cls:'')+'" id="'+o.id+'">'+(o.k?'<small>'+o.k+'</small>':'')+'<b>'+o.b+'</b>'+(o.s?'<span>'+o.s+'</span>':'')+(o.q?'<em>'+o.q+'</em>':'')+'</'+t+'>';}
var EDGES={fwd:[['n-lot','n-b0'],['n-lot','n-b1'],['n-b0','n-p0'],['n-b1','n-p1'],['n-p0','n-c0'],['n-p0','n-c1'],['n-p1','n-c2']],back:[['n-lot','n-b0'],['n-b0','n-p0'],['n-p0','n-c0']]};
function links(){var fl=$('fl');if(!fl)return;var sv=fl.querySelector('svg'),p='',F=fl.getBoundingClientRect(),k=F.width/fl.offsetWidth||1;function bx(e){var r=e.getBoundingClientRect();return{l:(r.left-F.left)/k,t:(r.top-F.top)/k,w:r.width/k,h:r.height/k};}
 (S.scr==='order'?EDGES.back:EDGES.fwd).forEach(function(e){var a=$(e[0]),b=$(e[1]);if(!a||!b)return;a=bx(a);b=bx(b);var x1=a.l+a.w,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2,m=(x1+x2)/2;
  p+='<path class="'+(S.scr==='order'||e[0]==='n-lot'?'hot':'')+'" d="M'+x1+' '+y1+'C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2+'"/>';});sv.innerHTML=p;}
function field(){return fb({lab:'Lot',id:'iq',v:LOT,b:'b-search',bt:'Search lot',done:S.scr==='search'?'':'Found',ctx:'Supplier Ridgeline Cocoa, received October 14'});}
function lotNode(){return nd({id:'n-lot',k:'Chocolate lot',b:LOT,s:'Ridgeline Cocoa, Oct 14',q:kg(REC)+' in',cls:'root'});}
function flow(){var O=S.scr==='order',h='<div class="cd"><div class="fl" id="fl"><svg class="ln" aria-hidden="true"></svg>';
 h+='<div class="col"><small>Lot</small>'+lotNode()+'</div>';
 h+='<div class="col"><small>Batches</small>'+BAT.map(function(b,i){if(O&&i)return '';return nd({id:'n-b'+i,k:'Batch',b:b[0],s:b[1]+', '+b[3],q:kg(b[2]),btn:!S.pk&&i===0,cls:'in'});}).join('')+'</div>';
 h+='<div class="col"><small>Finished packs</small>'+(S.pk?BAT.map(function(b,i){if(O&&i)return '';return nd({id:'n-p'+i,k:b[4],b:b[0],s:n0(b[5])+' made'+(S.cu?', '+n0(onhand(i))+' on hand':''),cls:'in'});}).join('')+'<div class="alg" id="alg"><b>Allergen record</b>'+BAT.map(function(b,i){if(O&&i)return '';return b[0]+' '+b[6]+': milk, soy';}).filter(function(x){return x;}).join('<br>')+'</div>':'<div class="ph0">Open a batch to see its packs</div>')+'</div>';
 h+='<div class="col"><small>Customers</small>'+(S.cu?CUS.map(function(c,i){if(O&&i)return '';return '<div class="nd ac in" id="n-c'+i+'"><span>'+c[0]+'</span><em>'+n0(c[2])+'</em></div>';}).join(''):S.pk?'<button type="button" class="cbn" id="b-cus">Show customers</button>':'<div class="ph0">Customers appear after the packs</div>')+'</div>';
 return h+'</div></div>';}
function tiles(){var t=S.cu?[['Used',kg(used()),'t-us'],['On hand',kg(REC-used()),'t-oh'],['Packs shipped',n0(shipped()),'t-sh'],['Packs on hand',n0(onhand()),'t-po']]:[['Received',kg(REC),'t-rc'],['Used',kg(used()),'t-us'],['On hand',kg(REC-used()),'t-oh'],['Batches','2','t-bn']];
 return '<div class="tl">'+t.map(function(x){return '<div class="tile"><small>'+x[0]+'</small><b id="'+x[2]+'">'+x[1]+'</b></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',bc=['Traceability',['Lot trace','cb-lt']];
 if(S.scr==='search'){setNav({m:'trc',bc:['Traceability','Lot trace'],t:'Lot trace',scr:'Lot search'});
  h=field();
  if(P)h+='<div class="empt"><b>Search the lot to start the trace</b><span>Batches, packs and customers show here.</span></div>'+xw([['Supplier','Ridgeline Cocoa'],['Received','October 14'],['Item','Dark chocolate, callets']]);
  else{h+='<div class="cd"><div class="fl"><div class="col"><small>Lot</small><div class="ph0">Search a lot</div></div><div class="col"><small>Batches</small><div class="ph0">Batches that used it</div></div><div class="col"><small>Finished packs</small><div class="ph0">Packs and allergen records</div></div><div class="col"><small>Customers</small><div class="ph0">Who received them</div></div></div></div>';
   h+='<div class="cd dt"><div class="ct">Recent lot searches<span class="mut" style="font-weight:500">Quality team</span></div>'+[['HAZ-2290','Roasted hazelnuts','Forward','Nov 21'],['SUG-7731','Cane sugar','Forward','Nov 12'],['CRM-0918','Heavy cream','Backward','Nov 4'],['MNT-0402','Peppermint oil','Forward','Oct 29'],['GEL-1185','Gelatin','Forward','Oct 22'],['CHOC-M-4390','Milk chocolate','Backward','Oct 16']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mut">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div>';}}
 else if(S.scr==='trace'){setNav({m:'trc',bc:bc.concat([LOT]),t:LOT,chip:['c-info','Forward trace'],scr:'Lot trace',back:1});
  if(P){if(!S.pk){h='<div class="cd vl"><div class="vr"><span>Lot <b>'+LOT+'</b></span><small>'+kg(REC)+'</small></div>'+BAT.map(function(b,i){var inner='<span>'+b[1]+' <b>'+b[0]+'</b></span><small>'+kg(b[2])+'</small>';return i===0?'<button type="button" class="vr k1" id="n-b0">'+inner+'</button>':'<div class="vr k1">'+inner+'</div>';}).join('')+'</div><div class="g2"><div class="tile"><small>Used</small><b id="t-us">'+kg(used())+'</b></div><div class="tile"><small>On hand</small><b id="t-oh">'+kg(REC-used())+'</b></div></div>'+xw([['Supplier','Ridgeline Cocoa'],['Received','October 14']]);}
   else if(!S.cu){h='<div class="cd vl">'+BAT.map(function(b){return '<div class="vr"><span>'+b[1]+' <b>'+b[0]+'</b></span><small>'+kg(b[2])+'</small></div><div class="vr k1"><span>'+n0(b[5])+' '+b[6]+'</span><span class="ag">milk, soy</span></div>';}).join('')+'</div><button type="button" class="cbn" id="b-cus">Show customers</button><div class="alg" id="alg"><b>Allergen record</b>Milk, soy on both packs</div>';}
   else{h='<div class="cd vl">'+CUS.map(function(c,i){var inner='<span>'+c[0]+'</span><small>'+n0(c[2])+' '+BAT[c[1]][6]+'</small>';return i===0?'<button type="button" class="vr" id="ac-0">'+inner+'</button>':'<div class="vr">'+inner+'</div>';}).join('')+'</div><div class="g2"><div class="tile"><small>Packs shipped</small><b id="t-sh">'+n0(shipped())+'</b></div><div class="tile"><small>Packs on hand</small><b id="t-po">'+n0(onhand())+'</b></div></div>'+xw([['Boxes on hand',n0(onhand(0))],['Bags on hand',n0(onhand(1))]]);}}
  else{h=field()+flow()+tiles();
   h+=(S.cu?'<div class="ft"><button type="button" class="bt pri" id="b-trace">Trace a customer order</button></div>':'')+'<div class="cd dt"><div class="ct">Lot '+LOT+'<span class="mut" style="font-weight:500">Dark chocolate, callets</span></div><div class="row"><span>Supplier</span><span>Ridgeline Cocoa</span><span class="mono">PO-2140</span><span class="mono mut">Oct 14</span></div><div class="row"><span>Allergens</span><span>Milk, soy, from the supplier record</span><span></span><span></span></div></div>';}}
 else{var b=BAT[0],cu=CUS[0];setNav({m:'trc',bc:bc.concat([[LOT,'cb-lot'],cu[3]]),t:cu[0]+', '+cu[3],chip:['c-info','Traced back'],scr:'Order trace',back:1});
  if(P){h='<div class="g2"><div class="tile"><small>Order</small><b>'+cu[3]+'</b></div><div class="tile"><small>Boxes</small><b id="o-q">'+n0(cu[2])+'</b></div><div class="tile"><small>Batch</small><b>'+b[0]+'</b></div><div class="tile"><small>Lot</small><b style="font-size:10.5px">'+LOT+'</b></div></div><div class="cd vl"><div class="vr"><span>Shipped to Mercer Gifts</span><small>'+cu[4]+'</small></div><div class="vr"><span>Packed, allergen record milk, soy</span><small>'+b[3]+'</small></div><div class="vr"><span>Lot received</span><small>Oct 14</small></div></div>'+xw([['Customer','Mercer Gifts'],['Supplier','Ridgeline Cocoa'],['Allergen record','Milk, soy']]);}
  else{h=field()+flow()+'<div class="cd dt"><div class="ct">'+cu[0]+', order '+cu[3]+'<span class="mut" style="font-weight:500">Walked back to the lot</span></div>'+[['Shipped',n0(cu[2])+' assortment boxes',cu[3],cu[4]],['Packed from','Batch '+b[0]+', '+b[1],b[0],b[3]],['Allergen record','Milk, soy on every box',b[0],b[3]],['Chocolate lot',LOT+', Ridgeline Cocoa','PO-2140','Oct 14']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div>';}}
 $('pg').innerHTML=h;links();}
if('ResizeObserver'in window)new ResizeObserver(function(){if(S)links();}).observe($('pg'));
function resetState(){S={scr:'search',pk:false,cu:false};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'search',target:function(){return $('b-search');},prompt:'Search lot CHOC-D-4417',where:'below',run:function(){S.scr='trace';render();},
 after:['Search a chocolate lot','CHOC-D-4417 received 1,000.0 kg: 300.0 kg went into B-0211 Dark Truffle and 150.0 kg into B-0214 Mint Bark. 550.0 kg on hand.'],pc:'Search the lot'},
{id:'batch',target:function(){return $('n-b0');},prompt:'Open batch B-0211',where:function(){return ph()?'below':'above';},run:function(){S.pk=true;render();},
 after:['Every batch that used it','B-0211 made 1,000 assortment boxes and B-0214 made 600 bags. Each pack carries the allergen record: milk, soy.'],pc:'Batches'},
{id:'cus',target:function(){return $('b-cus');},prompt:'Show the customers',where:function(){return ph()?'above':'below';},run:function(){S.cu=true;render();},
 after:['Packs, customers and allergen records','Mercer Gifts 400 and the web store 340 boxes, Harbor Candy Co 450 bags: 1,190 shipped, 410 on hand.'],pc:'Packs and customers'},
{id:'trace',target:function(){return ph()?$('ac-0'):$('b-trace');},prompt:function(){return ph()?'Open Mercer Gifts':'Trace a customer order';},where:function(){return ph()?'below':'above';},run:function(){S.scr='order';render();},
 after:['Trace an order back to the lot','Mercer Gifts order SO-5102, 400 boxes, came from batch B-0211, which used chocolate lot CHOC-D-4417.'],pc:'Trace back'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
