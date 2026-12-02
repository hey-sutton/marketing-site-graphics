"""Medical devices card 1: Lot & Serial Traceability. A receiving screen, then a left to right trace (resin lot, builds,
customers), a serial record with its component lots, and the lot record with its hold, inside the app shell.
Start: the receiving screen with the lot field prefilled with PC-4471 (read only) and no lot record yet. Walkthrough:
Receive (lot record, 250 kg, expires August 2028, and a second read only field to trace it), Search (builds WO-0412,
200 devices, and WO-0419, 300 devices), Show customers (Lakeview Hospital 260, Summit Surgical 240, 500 devices, and the
serials), open SN-100238 (housing, tubing, connector, board and label with their lots), Hold lot (status On hold,
available 0 kg). Every count is asserted in numbers_check.py."""
SUMMARY = 'Lot and Serial Traceability (a resin lot received with its expiry, searched forward to the builds and customers it reached, one serial opened back to its component lots, and the lot held from further use)'
ARIA = 'Interactive product screen: receive resin lot PC-4471, search it to find builds WO-0412 and WO-0419, list the customers reached, open serial SN-100238 and its component lots, then hold lot PC-4471'
STEPS = 5
STUDIO = dict(lede='A typical lot and serial trace, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Complaint trace report', 'Incoming inspection checklist', 'Device history summary', 'Supplier lot expiry alert'],
              built_on='Lots, serials, work orders and shipments', change='Adds the report, check or alert you describe')
STORY = [('Receiving', 'inv', 'field button', 'top'), ('Lot trace', 'trc', 'field button', 'center'),
         ('Lot trace', 'trc', 'column button', 'right'), ('Serial', 'trc', 'table row', 'bottom left'),
         ('Lot record', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.lr{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:14px;font-weight:600;white-space:nowrap}.tile.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.tile.hl{border-color:#FCA5A5;background:#FEF2F2}.tile.hl b{color:#B91C1C}'
 '.tb .row{grid-template-columns:86px 1fr 110px 92px;font-size:9.8px;min-height:28px;white-space:nowrap}.tb .row>span:nth-child(n+3){text-align:right}.tb .row.h{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}.tb .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}.tb .row.hot{background:#FEF2F2}'
 '.tb button.row{cursor:pointer;width:100%;font:inherit;color:#18181B;text-align:left;border-left:0;border-right:0;border-bottom:0;background:#fff}.tb button.row:hover,.tb button.row.fakehover{background:#F4F4F5}.tb button.row:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.flw{position:relative;display:grid;grid-template-columns:1fr 1fr 1.15fr;gap:34px;padding:10px 14px 12px;min-height:150px}.flw svg.ln{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}'
 '.col{display:flex;flex-direction:column;justify-content:center;gap:8px;position:relative;z-index:1;min-width:0}.col>small{font-size:8.6px;color:#A1A1AA;font-weight:500;text-align:center;margin-bottom:1px}'
 '.nd{border:1px solid #E4E4E7;border-radius:7px;background:#fff;padding:5px 9px;display:flex;flex-direction:column;gap:1px;text-align:left;font:inherit;color:#18181B;line-height:1.3;min-width:0}'
 '.nd small{font-size:8px;color:#71717A}.nd b{font-family:var(--mn);font-size:10px;font-weight:600}.nd span{font-size:8.8px;color:#52525B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nd.root{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.nd.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.nd .q{font-family:var(--mn);font-size:9.4px;color:#18181B}'
 '.ph0{border:1px dashed #E4E4E7;border-radius:7px;background:#FAFAFA;color:#A1A1AA;font-size:8.8px;text-align:center;padding:12px 6px;line-height:1.35}'
 '.cbn{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;font:inherit;font-size:9.6px;font-weight:500;cursor:pointer;transition:background-color .2s;color:#18181B}.cbn:hover,.cbn.fakehover{background:#F4F4F5}.cbn:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.ln path{fill:none;stroke:#A1A1AA;stroke-width:1.2}.ln path.hot{stroke:#18181B;stroke-width:1.6}'
 '.rec{display:grid;grid-template-columns:1fr 220px;gap:10px}.rec>.cd{display:flex;flex-direction:column}'
 '.kvl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.95;white-space:nowrap;padding:0 11px}.kvl span:first-child{color:#71717A}.kvl span:last-child{font-family:var(--mn);font-weight:500}.kvl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.bad{background:#FEF2F2}.act.bad .tx{color:#7F1D1D}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:34px;padding:0 10px;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.4px;color:#18181B;border-left:0;border-right:0;border-bottom:0;text-align:left}'
 '.vl .vr:first-child{border-top:0}.vl .vr b{font-family:var(--mn);font-size:10.2px}.vl .vr small{color:#52525B;font-size:10px;font-family:var(--mn)}.vl .vr.tot{background:#FAFAFA;font-weight:600}.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.fb+.fb{margin-top:-2px}.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.shot.ph .cbn{height:40px;width:100%;font-size:11px}.shot.ph .act{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .nd,.pg .col>small,.pg .ph0,.pg .cbn,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw';
var BUILDS=[['WO-0412',200,'Oct 28'],['WO-0419',300,'Nov 12']],CUST=[['Lakeview Hospital',260,'SO-5120, SO-5188'],['Summit Surgical',240,'SO-5191']],RECV=250;
var PARTS=[['Housing','MH-2210','Molded from resin PC-4471',1],['Tubing','TB-0907','Medical grade PVC'],['Connector','CN-3315','2 per device'],['Board','FB-1184','Flow sensor board'],['Label','LB-0562','Device label']];
var S;
function used(){return BUILDS.reduce(function(a,b){return a+b[1]*2/5;},0);}
function devs(){return BUILDS.reduce(function(a,b){return a+b[1];},0);}
function left(){return RECV-used();}
function avail(){return S.k>4?0:left();}
function nd(o){var t=o.btn?'button':'div';return '<'+t+(o.btn?' type="button"':'')+' class="nd in'+(o.cls?' '+o.cls:'')+'" id="'+o.id+'">'+(o.k?'<small>'+o.k+'</small>':'')+'<b>'+o.b+'</b>'+(o.s?'<span>'+o.s+'</span>':'')+'</'+t+'>';}
var EDGES=[['n-lot','n-w0'],['n-lot','n-w1'],['n-w0','n-c0'],['n-w1','n-c0'],['n-w1','n-c1']];
function links(){var fl=$('flw');if(!fl)return;var sv=fl.querySelector('svg'),p='',F=fl.getBoundingClientRect(),k=F.width/fl.offsetWidth||1;function bx(e){var r=e.getBoundingClientRect();return{l:(r.left-F.left)/k,t:(r.top-F.top)/k,w:r.width/k,h:r.height/k};}
 EDGES.forEach(function(e){var a=$(e[0]),b=$(e[1]);if(!a||!b)return;a=bx(a);b=bx(b);var x1=a.l+a.w,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2,m=(x1+x2)/2;
  p+='<path class="'+(e[0]==='n-lot'?'hot':'')+'" d="M'+x1+' '+y1+'C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2+'"/>';});sv.innerHTML=p;}
function f1(){return fb({lab:'Resin lot',id:'iq',v:'PC-4471',b:'b-rcv',bt:'Receive',done:S.k>0?'Received':'',ctx:'Polycarbonate resin from Kestrel Polymers, expires August 2028'});}
function f2(){return fb({lab:'Trace a lot',id:'iq2',v:'PC-4471',b:'b-src',bt:'Search',done:S.k>1?'Found':'',ctx:'Forward to builds and customers'});}
function chip(){return S.k>4?['c-bad','On hold']:['c-ok','Available'];}
function lotCard(){return '<div class="cd"><div class="ct">Lot PC-4471<span class="ch '+chip()[0]+'" id="l-st">'+chip()[1]+'</span></div>'+
 [['Item','Polycarbonate resin'],['Received','250 kg'],['Expires','Aug 31, 2028'],['Supplier','Kestrel Polymers'],['Location','Resin store R2']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
function receipts(){var r=[['PO-2290','Polycarbonate resin, PC-4471','250 kg','Dock 1',!0],['PO-2284','Medical grade PVC tubing, TB-0911','40 rolls','Dock 1'],['PO-2281','Luer connectors, CN-3320','2,000 pcs','Dock 2'],['PO-2277','Device labels, LB-0570','5,000 pcs','Dock 2']];
 return '<div class="cd tb"><div class="ct">Receipts today<span class="mut" style="font-weight:500">Each lot gets its own record</span></div><div class="row h"><span>PO</span><span>Item and lot</span><span>Quantity</span><span>Dock</span></div>'+
  r.filter(function(x){return !x[4]||S.k>0;}).map(function(x){return '<div class="row'+(x[4]?' new':'')+'"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+
  (S.k>0?'':'<div class="row"><span class="mono mut">PO-2290</span><span class="mut">Polycarbonate resin, waiting at Dock 1</span><span class="mut">Expected</span><span class="mut">Dock 1</span></div>')+'</div>';}
function expiring(){return '<div class="cd tb"><div class="ct">Lots expiring soonest<span class="mut" style="font-weight:500">Resin store</span></div>'+[['PC-4398','Polycarbonate resin','Jan 15, 2027','R1'],['PC-4402','Polycarbonate resin','Mar 2, 2027','R1'],['AB-1170','ABS resin','Jun 30, 2027','R3'],['SI-0821','Silicone, two part','Aug 12, 2027','Cold room'],['PC-4436','Polycarbonate resin','Nov 4, 2027','R2']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+'</div>';}
function flow(){var k=S.k,h='<div class="cd"><div class="flw" id="flw"><svg class="ln" aria-hidden="true"></svg>';
 h+='<div class="col"><small>Resin lot</small>'+nd({id:'n-lot',k:'Polycarbonate resin',b:'PC-4471',s:'250 kg, 200 kg used',cls:'root'})+'</div>';
 h+='<div class="col"><small>Builds</small>'+BUILDS.map(function(b,i){return nd({id:'n-w'+i,k:'Work order, '+b[2],b:b[0],s:'<span class="q" id="w-'+i+'">'+b[1]+' devices</span>'});}).join('')+'</div>';
 h+='<div class="col"><small>Customers reached</small>'+(k>2?CUST.map(function(c,i){return nd({id:'n-c'+i,k:c[2],b:c[0].replace(/ .*/,''),s:'<span class="q" id="c-'+i+'">'+c[1]+' devices</span>'}).replace('<b>'+c[0].replace(/ .*/,'')+'</b>','<b style="font-family:Inter,sans-serif">'+c[0]+'</b>');}).join(''):'<div class="ph0">The customers these devices shipped to</div><button type="button" class="cbn" id="b-cus">Show customers</button>')+'</div>';
 return h+'</div></div>';}
function tiles(){var t=[['Builds','2'],['Devices built','<span id="t-dev">'+n0(devs())+' devices</span>'],['Resin used',used()+' kg'],['Left in stock',left()+' kg']];
 return '<div class="lr">'+t.map(function(x){return '<div class="tile in"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div>';}
function serials(){var r=[['SN-100101','WO-0412','Lakeview Hospital','Nov 4'],['SN-100238','WO-0412','Lakeview Hospital','Nov 6',1],['SN-100317','WO-0419','Summit Surgical','Nov 18'],['SN-100552','WO-0419','Lakeview Hospital','Nov 21']];
 return '<div class="cd tb"><div class="ct">Devices by serial<span class="mut" style="font-weight:500">500 serials, SN-100101 to SN-100600</span></div><div class="row h"><span>Serial</span><span>Shipped to</span><span>Build</span><span>Shipped</span></div>'+
  r.map(function(x){var inner='<span class="mono">'+x[0]+'</span><span>'+x[2]+'</span><span class="mono">'+x[1]+'</span><span class="mono mut">'+x[3]+'</span>';return x[4]?'<button type="button" class="row new" id="r-sn">'+inner+'</button>':'<div class="row new">'+inner+'</div>';}).join('')+'</div>';}
function parts(){return '<div class="cd tb"><div class="ct">Components in SN-100238<span class="mut" style="font-weight:500">Each part with its lot</span></div><div class="row h"><span>Part</span><span>Detail</span><span>Lot</span><span>Status</span></div>'+
 PARTS.map(function(x,i){return '<div class="row'+(x[3]?' hot':'')+'"><span>'+x[0]+'</span><span class="mut">'+x[2]+'</span><span class="mono" id="p-'+i+'">'+x[1]+'</span><span>'+(x[3]?'<span class="ch c-warn">Check PC-4471</span>':'<span class="ch c-ok">Released</span>')+'</span></div>';}).join('')+'</div>';}
function devRec(){return '<div class="cd"><div class="ct">Device record</div>'+[['Device','Infusion set IS-200'],['Build','WO-0412'],['Built','Oct 28'],['Shipped to','Lakeview Hospital'],['Order','SO-5120, Nov 6']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<2){setNav({m:'inv',bc:['Inventory','Receiving'],t:'Receiving, Dock 1',chip:['c-info','4 receipts today'],scr:'Receiving'});
  if(P){h=(k?'':f1())+(k?'<div class="cd vl"><div class="vr"><span>Lot <b>PC-4471</b></span><span class="ch c-ok" id="l-st">Available</span></div><div class="vr"><span>Polycarbonate resin</span><small>250 kg</small></div><div class="vr"><span>Expires</span><small>Aug 31, 2028</small></div></div>'+f2():'<div class="empt"><b>Receive the lot to create its record</b><span>Quantity, expiry and supplier are kept with the lot.</span></div>')+xw([['Supplier','Kestrel Polymers'],['PO','PO-2290'],['Dock','Dock 1']]);}
  else h=f1()+(k?f2()+'<div class="rec">'+lotCard()+'<div class="cd"><div class="ct">Receipt check</div>'+[['Quantity counted','250 kg'],['Certificate','On file'],['Labels','Match PO-2290'],['Checked by','J. Moreno']].map(function(x){return '<div class="kvl up"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>':'<div class="rec"><div class="empt"><b>No lot record yet</b><span>Receive the lot to record its quantity, expiry and supplier.</span></div><div class="empt"><b>Trace</b><span>A received lot can be searched forward to builds and customers.</span></div></div>')+receipts()+expiring();}
 else if(k<4){setNav({m:'trc',bc:['Traceability',['Lot trace','cb-lt'],'PC-4471'],t:'Lot PC-4471, forward trace',chip:['c-info','2 builds'],scr:'Lot trace',back:P?1:0});
  if(P){if(k===2)h='<div class="cd vl">'+BUILDS.map(function(b,i){return '<div class="vr"><span>Build <b>'+b[0]+'</b></span><small id="w-'+i+'">'+b[1]+' devices</small></div>';}).join('')+'<div class="vr tot"><span>Devices built</span><small id="t-dev">'+n0(devs())+' devices</small></div></div><button type="button" class="cbn" id="b-cus">Show customers</button>'+xw([['Resin used','200 kg'],['Left in stock','50 kg'],['Lot','PC-4471']]);
   else h='<div class="cd vl">'+CUST.map(function(c,i){return '<div class="vr"><span>'+c[0]+'</span><small id="c-'+i+'">'+c[1]+' devices</small></div>';}).join('')+'<div class="vr tot"><span>Devices reached</span><small id="t-dev">'+n0(devs())+' devices</small></div><button type="button" class="vr" id="r-sn"><span>Serial <b>SN-100238</b></span><small>Lakeview</small></button></div>'+xw([['Builds','WO-0412, WO-0419'],['Orders','3']]);}
  else h=f2()+flow()+tiles()+(k>2?serials():'<div class="cd tb"><div class="ct">Builds that used PC-4471</div><div class="row h"><span>Build</span><span>Device</span><span>Resin</span><span>Completed</span></div>'+BUILDS.map(function(b,i){return '<div class="row"><span class="mono">'+b[0]+'</span><span>Infusion set IS-200, '+b[1]+' devices</span><span class="mono">'+(b[1]*2/5)+' kg</span><span class="mono mut">'+b[2]+'</span></div>';}).join('')+'</div>');}
 else if(k===4){setNav({m:'trc',bc:['Traceability',['PC-4471','cb-lt'],'SN-100238'],t:'Serial SN-100238',chip:['c-ok','Shipped'],scr:'Serial',back:1});
  if(P)h='<div class="g2">'+PARTS.slice(0,4).map(function(x,i){return '<div class="tile'+(x[3]?' hl':'')+'"><small>'+x[0]+'</small><b id="p-'+i+'">'+x[1]+'</b></div>';}).join('')+'</div><div class="cd act"><button type="button" class="bt pri" id="b-hold">Hold lot PC-4471</button></div>'+xw([['Label','LB-0562'],['Build','WO-0412'],['Shipped to','Lakeview Hospital']]);
  else h='<div class="rec">'+parts().replace('<div class="cd tb">','<div class="cd tb" style="grid-column:1/3">')+'</div><div class="rec">'+devRec()+'<div class="cd"><div class="ct">Resin lot PC-4471</div>'+[['Used in','WO-0412, WO-0419'],['Left in stock','50 kg'],['Status','Available']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+
   '<div class="cd act"><span class="tx">Stop PC-4471 from being picked for any new build while the housing question is checked.</span><button type="button" class="bt pri" id="b-hold">Hold lot</button></div>'+
   '<div class="cd tb"><div class="ct">Device history<span class="mut" style="font-weight:500">SN-100238</span></div>'+[['Oct 28','Assembled on WO-0412','R. Alvarez','Assembly'],['Oct 29','Leak test, pass','M. Chen','Testing'],['Oct 30','Labeled and inspected','S. Patel','Release'],['Nov 6','Shipped on SO-5120','Lakeview Hospital','Shipping']].map(function(x){return '<div class="row"><span class="mono mut">'+x[0]+'</span><span>'+x[1]+'</span><span>'+x[2]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+'</div>';}
 else{setNav({m:'inv',bc:['Inventory',['Lots','cb-lots'],'PC-4471'],t:'Lot PC-4471',chip:['c-bad','On hold'],scr:'Lot record',back:1});
  var t=[['Received','250 kg'],['Used in builds',used()+' kg'],['Available','<span id="l-av">'+avail()+' kg</span>',1],['On hold','<span id="l-hd">'+left()+' kg</span>']];
  if(P)h='<div class="g2">'+t.map(function(x){return '<div class="tile'+(x[2]?' hl':'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div><div class="cd vl"><div class="vr"><span>Status</span><span class="ch c-bad" id="l-st">On hold</span></div></div>'+xw([['Held by','Quality, Dec 2'],['Picks','Blocked'],['Builds','WO-0412, WO-0419']]);
  else h='<div class="lr">'+t.map(function(x){return '<div class="tile in'+(x[2]?' hl':'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div><div class="rec">'+lotCard()+'<div class="cd"><div class="ct">Hold record</div>'+[['Held by','Quality'],['Date','Dec 2, 09:14'],['Reason','Housing check'],['New picks','Blocked']].map(function(x){return '<div class="kvl up"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+
   '<div class="cd act bad"><span class="tx">PC-4471 is on hold. No new build can pick it until Quality releases it. The 500 devices already built stay linked to the lot.</span></div>'+
   '<div class="cd tb"><div class="ct">Where used<span class="mut" style="font-weight:500">Builds and the customers they reached</span></div>'+BUILDS.map(function(b){return '<div class="row"><span class="mono">'+b[0]+'</span><span>Infusion set IS-200</span><span class="mono">'+b[1]+' devices</span><span class="mono mut">'+(b[1]*2/5)+' kg</span></div>';}).join('')+
   CUST.map(function(c,i){return '<div class="row"><span class="mut">Customer</span><span>'+c[0]+', '+c[2]+'</span><span class="mono" id="c-'+i+'">'+c[1]+' devices</span><span></span></div>';}).join('')+'<div class="row h"><span>Total</span><span></span><span class="mono" id="t-dev">'+n0(devs())+' devices</span><span></span></div></div>';}
 $('pg').innerHTML=h;links();}
if('ResizeObserver'in window)new ResizeObserver(function(){if(S)links();}).observe($('pg'));
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive lot PC-4471',where:'below',run:function(){S.k=1;render();},
 after:['Receive a lot with its expiry','PC-4471 is recorded: 250 kg of polycarbonate resin from Kestrel Polymers, expires August 2028.'],pc:'Lot received'},
{id:'src',target:function(){return $('b-src');},prompt:'Search PC-4471',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Search the lot forward','PC-4471 went into two builds: WO-0412 with 200 devices and WO-0419 with 300.'],pc:'Builds found'},
{id:'cus',target:function(){return $('b-cus');},prompt:'Show customers',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Every customer it reached','500 devices: 260 to Lakeview Hospital and 240 to Summit Surgical, each listed by serial.'],pc:'Customers reached'},
{id:'sn',target:function(){return $('r-sn');},prompt:'Open serial SN-100238',where:function(){return ph()?'above':'above';},run:function(){S.k=4;render();},
 after:['One serial back to its parts','SN-100238: housing MH-2210, tubing TB-0907, connector CN-3315, board FB-1184 and label LB-0562.'],pc:'Serial to parts'},
{id:'hold',target:function(){return $('b-hold');},prompt:'Hold lot PC-4471',where:'above',run:function(){S.k=5;render();},
 after:['Hold the lot from further use','PC-4471 is on hold. Available reads 0 kg, so no new build can pick it.'],pc:'Lot on hold'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
