"""Jewelry card 4: Serials & Piece Traceability. A left to right trace (serial, metal batch, stone lot, job and order),
inside the app shell.
Start: the serial field prefilled with SR-5004 (read only) and an empty trace. Walkthrough: Search serial (metal batch
MB-0611 and stone lot D-2207 appear), open the stone lot (the job and the grades), Show order (SO-1188 to Mercer Fine
Jewelers, and a second read only field for the stone lot), Search stone lot (every piece the lot went into: 5 in J-3040,
4 in J-3052, 3 stones on hand; 9 pieces shipped). Counts and carats are asserted in numbers_check.py."""
SUMMARY = 'Serials and Piece Traceability (a returned ring searched by serial, the metal batch and stone lot inside it, the job and grades, the order it shipped on, then a stone lot searched to list every piece it went into)'
ARIA = 'Interactive product screen: search serial SR-5004 to find metal batch MB-0611, stone lot D-2207 and job J-3040, open the order SO-1188, then search stone lot D-2207 to list the 9 pieces it went into'
STEPS = 4
STUDIO = dict(lede='A typical serial and stone lot trace, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a hallmark record', 'Email the customer list', 'Add a certificate number', 'Add a warranty date'],
              built_on='Serials, metal batches, stone lots and orders', change='Fields, views and steps')
STORY = [('Serial search', 'trc', 'field button', 'top'), ('Piece trace', 'trc', 'flow node', 'center'),
         ('Piece trace', 'trc', 'column button', 'right'), ('Piece trace', 'trc', 'field button', 'top')]

CSS = (
 '.flw{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;padding:10px 12px 12px;min-height:178px}.flw svg.ln{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}'
 '.col{display:flex;flex-direction:column;justify-content:center;gap:7px;position:relative;z-index:1;min-width:0}.col>small{font-size:8.6px;color:#A1A1AA;font-weight:500;text-align:center;margin-bottom:2px}'
 '.nd{border:1px solid #E4E4E7;border-radius:7px;background:#fff;padding:5px 8px;display:flex;flex-direction:column;gap:1px;text-align:left;font:inherit;color:#18181B;line-height:1.3;min-width:0;transition:box-shadow .2s,border-color .2s}'
 '.nd small{font-size:8px;color:#71717A}.nd b{font-family:var(--mn);font-size:10px;font-weight:600}.nd span{font-size:8.8px;color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nd.root{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.nd.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 'button.nd{cursor:pointer}button.nd:hover,button.nd.fakehover{border-color:#18181B;box-shadow:0 0 0 1px #18181B}button.nd:focus-visible,.cbn:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.ph0{border:1px dashed #E4E4E7;border-radius:7px;background:#FAFAFA;color:#A1A1AA;font-size:8.8px;text-align:center;padding:12px 6px;line-height:1.35}'
 '.cbn{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;font:inherit;font-size:9.6px;font-weight:500;cursor:pointer;transition:background-color .2s}.cbn:hover,.cbn.fakehover{background:#F4F4F5}'
 '.ln path{fill:none;stroke:#A1A1AA;stroke-width:1.2}.ln path.hot{stroke:#18181B;stroke-width:1.6}'
 '.gr{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:14px;font-weight:600}.tile.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.dt .row{grid-template-columns:96px 1fr 110px 90px;font-size:9.8px;min-height:28px;white-space:nowrap}.dt .row>span:nth-child(n+3){text-align:right}.dt .row.tot{font-weight:600;background:#FAFAFA}.dt .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.fb+.fb{margin-top:-2px}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:26px;padding:0 9px 0 22px;position:relative;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.2px;color:#18181B;border-left:0;border-right:0;border-bottom:0;text-align:left}'
 '.vl .vr::before{content:"";position:absolute;left:10px;top:0;bottom:0;width:1px;background:#D4D4D8}.vl .vr::after{content:"";position:absolute;left:7px;top:50%;width:7px;height:7px;margin-top:-3.5px;border-radius:50%;background:#fff;border:1.5px solid #71717A}.vl .vr:first-child{border-top:0}'
 '.vl .vr b{font-family:var(--mn);font-size:10px}.vl .vr small{color:#71717A;font-size:9.4px;font-family:var(--mn)}.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.shot.ph .cbn{height:40px;width:100%;font-size:11px}.shot.ph .empt{padding:14px 10px}.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .nd,.pg .col>small,.pg .ph0,.pg .cbn,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .xw';
var CT=20,LOTN=12,USE=[['J-3040',5,'SR-5001 to SR-5005','Mercer Fine Jewelers'],['J-3052',4,'SR-5201 to SR-5204','Web store']];
var S;
function ct(h){return (h/100).toFixed(2)+' ct';}
function onhand(){var n=LOTN;USE.forEach(function(u){n-=u[1];});return n;}
function pieces(){var n=0;USE.forEach(function(u){n+=u[1];});return n;}
function nd(o){var t=o.btn?'button':'div';return '<'+t+(o.btn?' type="button"':'')+' class="nd in'+(o.cls?' '+o.cls:'')+'" id="'+o.id+'">'+(o.k?'<small>'+o.k+'</small>':'')+'<b>'+o.b+'</b>'+(o.s?'<span>'+o.s+'</span>':'')+'</'+t+'>';}
var EDGES=[['n-sr','n-mb'],['n-sr','n-lot'],['n-mb','n-job'],['n-lot','n-job'],['n-job','n-so']];
function links(){var fl=$('flw');if(!fl)return;var sv=fl.querySelector('svg'),p='',F=fl.getBoundingClientRect(),k=F.width/fl.offsetWidth||1;function bx(e){var r=e.getBoundingClientRect();return{l:(r.left-F.left)/k,t:(r.top-F.top)/k,w:r.width/k,h:r.height/k};}
 EDGES.forEach(function(e){var a=$(e[0]),b=$(e[1]);if(!a||!b)return;a=bx(a);b=bx(b);var x1=a.l+a.w,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2;
  if(x2<=x1){x1=a.l+a.w/2;y1=a.t+a.h;x2=b.l+b.w/2;y2=b.t;p+='<path d="M'+x1+' '+y1+'L'+x2+' '+y2+'"/>';return;}var m=(x1+x2)/2;
  p+='<path class="'+(e[0]==='n-sr'?'hot':'')+'" d="M'+x1+' '+y1+'C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2+'"/>';});sv.innerHTML=p;}
function f1(){return fb({lab:'Serial',id:'iq',v:'SR-5004',b:'b-ser',bt:'Search serial',done:S.k>0?'Found':'',ctx:'Returned ring'});}
function f2(){return fb({lab:'Stone lot',id:'iq2',v:'D-2207',b:'b-lot',bt:'Search stone lot',done:S.k>3?'Found':'',ctx:'Every piece it went into'});}
function flow(){var k=S.k,h='<div class="cd"><div class="flw" id="flw"><svg class="ln" aria-hidden="true"></svg>';
 if(!k)return h.replace(' id="flw"','')+['Serial','Metal batch','Stone lot','Job and order'].map(function(x,i){return '<div class="col"><small>'+x+'</small><div class="ph0">'+['Search a serial','The metal it was made from','The stones set in it','Where it was made and sold'][i]+'</div></div>';}).join('')+'</div></div>';
 h+='<div class="col"><small>Serial</small>'+nd({id:'n-sr',k:'Returned ring',b:'SR-5004',s:'Solitaire, 18 karat',cls:'root'})+'</div>';
 h+='<div class="col"><small>Metal batch</small>'+nd({id:'n-mb',k:'18 karat yellow gold',b:'MB-0611',s:'120.0 g issued'})+'</div>';
 h+='<div class="col"><small>Stone lot</small>'+nd({id:'n-lot',k:'Round diamonds',b:'D-2207',s:k>1?'G, VS1, 0.20 ct':'1 stone in this ring',btn:k===1})+'</div>';
 h+='<div class="col"><small>Job and order</small>'+(k>1?nd({id:'n-job',k:'Job',b:'J-3040',s:'10 rings, Bench 2'}):'<div class="ph0">Open the stone lot</div>')+(k>2?nd({id:'n-so',k:'Shipped on',b:'SO-1188',s:'Mercer Fine Jewelers'}):k===2?'<button type="button" class="cbn" id="b-so">Show order</button>':'')+'</div>';
 return h+'</div></div>';}
function tiles(){var k=S.k,t=[['Metal batch','MB-0611'],['Stone lot','D-2207'],['Grade',k>1?'G, VS1':'Open the lot'],['Order',k>2?'SO-1188':'Not opened']];
 return '<div class="gr">'+t.map(function(x,i){return '<div class="tile"><small>'+x[0]+'</small><b'+(i===3?' id="t-so"':i===2?' id="t-gr"':'')+(x[1].indexOf(' ')>0&&i>1&&!/G,/.test(x[1])?' style="font-size:10.5px;color:#A1A1AA;font-family:Inter,sans-serif;font-weight:400"':'')+'>'+x[1]+'</b></div>';}).join('')+'</div>';}
function lotTable(){var h='<div class="cd dt"><div class="ct">Lot D-2207, every piece<span class="mut" style="font-weight:500">12 stones at 0.20 ct</span></div><div class="row h"><span>Job</span><span>Pieces</span><span>Stones</span><span>Carats</span></div>';
 USE.forEach(function(u,i){h+='<div class="row new"><span class="mono">'+u[0]+'</span><span>'+u[2]+', '+u[3]+'</span><span class="mono" id="u-'+i+'">'+u[1]+' stones</span><span class="mono" id="c-'+i+'">'+ct(u[1]*CT)+'</span></div>';});
 h+='<div class="row new"><span class="mut">On hand</span><span>Safe A, tray 3</span><span class="mono" id="u-oh">'+onhand()+' stones</span><span class="mono" id="c-oh">'+ct(onhand()*CT)+'</span></div><div class="row tot"><span>Pieces shipped</span><span>Mercer Fine Jewelers 5, web store 4</span><span></span><span class="mono" id="p-tot">'+pieces()+' pieces</span></div></div>';return h;}
function render(){var P=ph(),h='',k=S.k,bc=['Traceability',['Serial trace','cb-st']];
 if(k===0){setNav({m:'trc',bc:['Traceability','Serial trace'],t:'Serial trace',scr:'Serial search'});
  h=f1();
  if(P)h+='<div class="empt"><b>Search the serial to start the trace</b><span>Metal, stones, job and order show here.</span></div>'+xw([['Returned by','Mercer Fine Jewelers'],['Reason','Loose stone check'],['Received','Dec 1']]);
  else h+=flow()+'<div class="cd dt"><div class="ct">Recent serial searches<span class="mut" style="font-weight:500">Service desk</span></div>'+[['SR-4982','Pendant, white gold','Resize','Nov 26'],['SR-4870','Band, platinum 950','Engraving','Nov 19'],['SR-4791','Earrings, 14 karat','Clasp repair','Nov 12'],['SR-4702','Ring, 18 karat','Polish','Nov 4'],['SR-4655','Bracelet, sterling silver','Clasp repair','Oct 30'],['SR-4610','Ring, platinum 950','Resize','Oct 24']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mut">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div><div class="cd dt"><div class="ct">Returned this week<span class="mut" style="font-weight:500">Waiting for a trace</span></div><div class="row"><span class="mono">RMA-0412</span><span>Mercer Fine Jewelers, loose stone check</span><span class="mut">Ring</span><span class="mono mut">Dec 1</span></div><div class="row"><span class="mono">RMA-0409</span><span>Web store, sizing</span><span class="mut">Band</span><span class="mono mut">Nov 28</span></div></div>';}
 else if(k<4){setNav({m:'trc',bc:bc.concat(['SR-5004']),t:'SR-5004, returned ring',chip:['c-info','Traced'],scr:'Piece trace',back:P?1:0});
  if(P){if(k===1)h='<div class="cd vl"><div class="vr"><span>Job <b>J-3040</b></span><small>10 rings</small></div><div class="vr"><span>Metal batch <b>MB-0611</b></span><small>120.0 g</small></div><button type="button" class="vr" id="n-lot"><span>Stone lot <b>D-2207</b></span><small>1 stone</small></button></div>'+xw([['Piece','Solitaire, 18 karat'],['Returned by','Mercer Fine Jewelers'],['Received','Dec 1']]);
   else if(k===2)h='<div class="g2"><div class="tile"><small>Cut</small><b>Round</b></div><div class="tile"><small>Weight</small><b>0.20 ct</b></div><div class="tile"><small>Color</small><b>G</b></div><div class="tile"><small>Clarity</small><b id="t-gr">VS1</b></div></div><button type="button" class="cbn" id="b-so">Show order</button>'+xw([['Job','J-3040, Bench 2'],['Lot','D-2207']]);
   else h='<div class="cd vl"><div class="vr"><span>Order <b>SO-1188</b></span><small id="t-so">Nov 21</small></div><div class="vr"><span>Mercer Fine Jewelers</span><small>5 rings</small></div></div>'+f2()+xw([['Shipped','Nov 21'],['Customer','Mercer Fine Jewelers'],['Returned','Dec 1']]);}
  else{h=f1()+(k>2?f2():'')+flow()+tiles()+(k<3?'<div class="cd dt"><div class="ct">Serial SR-5004<span class="mut" style="font-weight:500">Made on J-3040</span></div>'+[['Piece','Solitaire ring, 18 karat yellow gold','RG-118','Size 6'],['Received back','Mercer Fine Jewelers, loose stone check','RMA-0412','Dec 1']].map(function(x){return '<div class="row"><span class="mut">'+x[0]+'</span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div>':'');}}
 else{setNav({m:'trc',bc:bc.concat([['SR-5004','cb-sr'],'D-2207']),t:'Stone lot D-2207',chip:['c-info','9 pieces'],scr:'Piece trace',back:P?1:0});
  if(P){h='<div class="cd vl">'+USE.map(function(u,i){return '<div class="vr"><span>'+u[0]+', '+u[3].split(' ')[0]+'</span><small id="u-'+i+'">'+u[1]+' stones</small></div>';}).join('')+'<div class="vr"><span>On hand, Safe A</span><small id="u-oh">'+onhand()+' stones</small></div></div><div class="g2"><div class="tile"><small>Pieces shipped</small><b id="p-tot">'+pieces()+' pieces</b></div><div class="tile"><small>On hand</small><b id="c-oh">'+ct(onhand()*CT)+'</b></div></div>'+xw([['J-3040',ct(5*CT)],['J-3052',ct(4*CT)]]);}
  else h=f1()+f2()+lotTable()+'<div class="gr">'+[['Mercer Fine Jewelers','5 pieces'],['Web store','4 pieces'],['Shipped','9 pieces'],['Stones on hand',ct(onhand()*CT)]].map(function(x){return '<div class="tile in"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div>';}
 $('pg').innerHTML=h;links();}
if('ResizeObserver'in window)new ResizeObserver(function(){if(S)links();}).observe($('pg'));
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ser',target:function(){return $('b-ser');},prompt:'Search serial SR-5004',where:'below',run:function(){S.k=1;render();},
 after:['Search a serial number','SR-5004 was made from metal batch MB-0611, 18 karat gold, and holds one stone from lot D-2207.'],pc:'Search the serial'},
{id:'lot',target:function(){return $('n-lot');},prompt:'Open stone lot D-2207',where:function(){return ph()?'below':'above';},run:function(){S.k=2;render();},
 after:['The metal and stones inside','Job J-3040 made it at Bench 2. Its stone is a 0.20 ct round, G color, VS1 clarity.'],pc:'Metal and stones'},
{id:'so',target:function(){return $('b-so');},prompt:'Show the order',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The order it shipped on','SR-5004 shipped on SO-1188 to Mercer Fine Jewelers.'],pc:'Order shipped'},
{id:'lot2',target:function(){return $('b-lot');},prompt:'Search stone lot D-2207',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Every piece from one stone lot','D-2207 went into 5 pieces on J-3040 and 4 on J-3052, with 3 stones on hand. 9 pieces shipped: Mercer Fine Jewelers 5, web store 4.'],pc:'From a stone lot'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
