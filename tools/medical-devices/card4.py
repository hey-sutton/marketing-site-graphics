"""Medical devices card 4: Component Stock & Inspection Holds. A receiving screen with a hold location and an
inspection checklist, the stock position as four number tiles, a build check with the short part highlighted, and a
purchase order sent for approval, inside the app shell.
Start: the quantity field prefilled with 1,200 (read only), stock A3 holding 600 and an empty hold location.
Walkthrough: Receive (1,200 connectors of lot LC-5520 into HOLD-1: on hand 600, held 1,200), Release (inspection
passed, held 1,200 moves to stock: on hand 1,800), Open stock (on hand 1,800, on order 0, committed 1,200, free 600),
Check build (500 devices at 2 each need 1,000, free 600, short 400), Raise PO (400 connectors, $296.00, sent for
approval; on order 400). Every count is asserted in numbers_check.py."""
SUMMARY = 'Component Stock and Inspection Holds (connectors received into a hold location, released after inspection, the stock position read, a planned build checked for a shortage, and a purchase order raised for approval)'
ARIA = 'Interactive product screen: receive 1,200 connectors into hold, release the lot after inspection, open the stock position, check a build of 500 devices for shortages, then raise a purchase order for 400'
STEPS = 5
STUDIO = dict(lede='A typical stock and inspection hold view, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Complaint trace report', 'Incoming inspection checklist', 'Device history summary', 'Supplier lot expiry alert'],
              built_on='Items, lots, locations and purchase orders', change='Adds the report, check or alert you describe')
STORY = [('Receiving', 'inv', 'field button', 'top'), ('Receiving', 'inv', 'panel button', 'right'),
         ('Stock', 'inv', 'link button', 'center'), ('Build check', 'pro', 'toolbar button', 'top right'),
         ('Purchase order', 'pur', 'primary button', 'bottom right')]

CSS = (
 '.t4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.big{border:1px solid #E4E4E7;border-radius:10px;padding:10px 12px;display:flex;flex-direction:column;gap:2px;background:#fff;min-width:0}'
 '.big small{font-size:9.2px;color:#71717A}.big b{font-family:var(--mn);font-size:22px;font-weight:600;letter-spacing:-.02em;white-space:nowrap}.big span{font-size:9px;color:#A1A1AA}.big.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.big.hl{border-color:#86EFAC;background:#F0FDF4}.big.hl b{color:#166534}.big.up{border-color:#FCD34D;background:#FFFBEB}'
 '.tb .row{grid-template-columns:1fr 96px 96px 104px;font-size:9.9px;min-height:28px;white-space:nowrap}.tb .row>span:nth-child(n+2){text-align:right}.tb .row.h{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}.tb .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}'
 '.tb .row.sh{background:#FEF2F2;box-shadow:inset 3px 0 0 #DC2626;font-weight:600}.tb .row.sh span.r{color:#B91C1C}.tb .row.tot{background:#FAFAFA;font-weight:600}'
 '.tb.po .row{grid-template-columns:1fr 58px 62px 70px}.sp{display:grid;grid-template-columns:1fr 228px;gap:10px}.sp>.cd{display:flex;flex-direction:column}'
 '.kvl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.95;white-space:nowrap;padding:0 11px}.kvl span:first-child{color:#71717A}.kvl span:last-child{font-family:var(--mn);font-weight:500}.kvl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.ck{display:flex;align-items:center;gap:8px;font-size:9.8px;padding:4px 11px;color:#18181B}.ck i{width:14px;height:14px;border-radius:4px;background:#DCFCE7;color:#166534;display:grid;place-items:center;font-style:normal;font-size:9px;font-weight:700;flex:none}.ck span{flex:1}.ck small{font-family:var(--mn);font-size:9.2px;color:#71717A}'
 '.pn{display:flex;flex-direction:column;gap:6px;padding:8px 11px 11px}.pn .bt{height:30px;font-size:10.2px}'
 '.lnk{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;padding:0 13px;font:inherit;font-size:10px;font-weight:600;color:#18181B;cursor:pointer}.lnk:hover,.lnk.fakehover{background:#F4F4F5}.lnk:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.ok{background:#F0FDF4}.act.bad{background:#FEF2F2}.act.bad .tx{color:#7F1D1D}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:32px;padding:0 10px;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.4px;color:#18181B;text-align:left}'
 '.vl .vr:first-child{border-top:0}.vl .vr b{font-family:var(--mn);font-size:10.2px}.vl .vr small{color:#52525B;font-size:10px;font-family:var(--mn)}.vl .vr.sh{background:#FEF2F2;box-shadow:inset 3px 0 0 #DC2626;font-weight:600}.vl .vr.sh small{color:#B91C1C;font-weight:600}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .big{padding:6px 10px;border-radius:8px}.g2 .big b{font-size:15px}'
 '.shot.ph .lnk{height:40px;width:100%;font-size:11px}.shot.ph .act{padding:0}.shot.ph .act .bt,.shot.ph .pn .bt{width:100%;height:40px;font-size:11px}.shot.ph .pn{padding:0}.shot.ph.nar .fb .ctx{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .big,.pg .row,.pg .kvl,.pg .ck,.pg .pn,.pg .lnk,.pg .act,.pg .empt,.pg .vr,.pg .xw';
var OH=600,HELD=1200,COMMIT=[['WO-0419','Infusion set IS-200, 300 devices',600],['WO-0421','Extension set ES-120, 400 devices',400],['WO-0428','Luer connector spares',200]],NEED=1000,PO=400,PRICE=74;
var S;
function onhand(){return S.k>1?OH+HELD:OH;}
function held(){return S.k===1?HELD:0;}
function committed(){return COMMIT.reduce(function(t,x){return t+x[2];},0);}
function free(){return onhand()-committed();}
function onorder(){return S.k>4?PO:0;}
function field(){return fb({lab:'Quantity received',id:'iq',v:'1,200',u:'pcs',b:'b-rcv',bt:'Receive',done:S.k>0?'Received':'',ctx:'Luer connector CN-100, lot LC-5520, PO-2307 from Halden Components'});}
function locs(){var r=[['Stock A3','Released stock','<span id="s-oh">'+n0(onhand())+'</span>',S.k>1?'Available':'Available'],['HOLD-1','Inspection hold',S.k===1?'<span id="s-hd">'+n0(HELD)+'</span>':'<span id="s-hd">0</span>',S.k===1?'Awaiting inspection':S.k>1?'Released':'Empty']];
 return '<div class="cd tb"><div class="ct">CN-100 by location<span class="mut" style="font-weight:500">Held stock cannot be picked</span></div><div class="row h"><span>Location</span><span>Type</span><span>Quantity</span><span>Status</span></div>'+
  r.map(function(x,i){return '<div class="row'+(i===1&&S.k===1?' new':'')+'"><span class="mono">'+x[0]+'</span><span class="mut">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span>'+(x[3]==='Awaiting inspection'?'<span class="ch c-warn">'+x[3]+'</span>':x[3]==='Released'?'<span class="ch c-ok">'+x[3]+'</span>':'<span class="mut">'+x[3]+'</span>')+'</span></div>';}).join('')+'</div>';}
function check(){return '<div class="cd"><div class="ct">Incoming inspection<span class="mut" style="font-weight:500">LC-5520</span></div>'+[['Count','1,200'],['Dimensions, 5 samples','Pass'],['Visual, 20 samples','Pass'],['Certificate of conformance','On file']].map(function(x){return '<div class="ck"><i>&#10003;</i><span>'+x[0]+'</span><small>'+x[1]+'</small></div>';}).join('')+
 (S.k===1?'<div class="pn"><button type="button" class="bt pri" id="b-rel">Release</button></div>':'<div class="pn"><span class="ch c-ok" style="align-self:flex-start">Released by K. Brandt, 11:40</span></div>')+'</div>';}
function tiles(cls){var t=[['On hand',n0(onhand()),'s-oh','Stock A3'],['On order',n0(onorder()),'s-oo',S.k>4?'PO-2318':'No open PO'],['Committed',n0(committed()),'s-cm','3 work orders'],['Free',n0(free()),'s-fr','On hand less committed']];
 return '<div class="'+(cls||'t4')+'">'+t.map(function(x,i){return '<div class="big in'+(i===3?' hl':'')+(i===1&&S.k>4?' up':'')+'"><small>'+x[0]+'</small><b id="'+x[2]+'">'+x[1]+'</b>'+(cls?'':'<span>'+x[3]+'</span>')+'</div>';}).join('')+'</div>';}
function commits(){return '<div class="cd tb"><div class="ct">Committed to work orders</div><div class="row h"><span>Work order</span><span></span><span></span><span>Committed</span></div>'+COMMIT.map(function(x){return '<div class="row"><span><span class="mono">'+x[0]+'</span> <span class="mut">'+x[1]+'</span></span><span></span><span></span><span class="mono">'+n0(x[2])+'</span></div>';}).join('')+'<div class="row tot"><span>Total committed</span><span></span><span></span><span class="mono">'+n0(committed())+'</span></div></div>';}
function buildTable(){var r=[['Housing','MH-2210',500,2300],['Tubing','TB-0907',500,1450],['Luer connector','CN-100',NEED,free(),1],['Flow sensor board','FB-1184',500,820],['Label','LB-0562',500,4600]];
 return '<div class="cd tb"><div class="ct">WO-0425, infusion set IS-200, 500 devices<span class="mut" style="font-weight:500">Planned for Dec 16</span></div><div class="row h"><span>Part</span><span>Need</span><span>Free</span><span>Short</span></div>'+
  r.map(function(x){return '<div class="row'+(x[4]?' sh':'')+'"><span>'+x[0]+' <span class="mut mono" style="font-weight:400">'+x[1]+'</span></span><span class="mono"'+(x[4]?' id="b-need"':'')+'>'+n0(x[2])+'</span><span class="mono"'+(x[4]?' id="b-free"':'')+'>'+n0(x[3])+'</span><span class="mono r"'+(x[4]?' id="b-short"':'')+'>'+(x[4]?n0(x[2]-x[3]):'None')+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<3){setNav({m:'inv',bc:['Inventory','Receiving'],t:'Receiving, PO-2307',chip:k===1?['c-warn','In hold']:k>1?['c-ok','Released']:['c-info','Expected today'],scr:'Receiving'});
  if(P){if(!k)h=field()+'<div class="cd vl"><div class="vr"><span>Stock A3</span><small id="s-oh">'+n0(OH)+'</small></div><div class="vr"><span>HOLD-1, inspection</span><small>Empty</small></div></div>'+xw([['Supplier','Halden Components'],['PO','PO-2307'],['Item','CN-100']]);
   else if(k===1)h='<div class="cd vl"><div class="vr"><span>HOLD-1, LC-5520</span><small id="s-hd">'+n0(HELD)+'</small></div><div class="vr"><span>Stock A3</span><small id="s-oh">'+n0(OH)+'</small></div></div><div class="cd vl"><div class="vr"><span>Dimensions and visual</span><small>Pass</small></div><div class="vr"><span>Certificate</span><small>On file</small></div></div><div class="pn"><button type="button" class="bt pri" id="b-rel">Release</button></div>';
   else h='<div class="cd vl"><div class="vr"><span>Stock A3</span><small id="s-oh">'+n0(onhand())+'</small></div><div class="vr"><span>HOLD-1</span><small id="s-hd">0</small></div></div><button type="button" class="lnk" id="b-stk">Open stock</button>'+xw([['Lot','LC-5520'],['Released by','K. Brandt'],['Moved','1,200 to A3']]);}
  else{h=field()+'<div class="sp">'+locs()+(k?check():'<div class="empt"><b>Nothing in hold</b><span>Received parts wait in HOLD-1 until inspection passes.</span></div>')+'</div>';
   if(k===2)h+='<div class="cd act ok"><span class="tx">LC-5520 is released: 1,200 connectors moved from HOLD-1 to Stock A3, which now holds <b>1,800</b>.</span><button type="button" class="lnk" id="b-stk">Open stock</button></div>';
   h+='<div class="cd tb"><div class="ct">Receipts today<span class="mut" style="font-weight:500">Dock 2</span></div><div class="row h"><span>Item</span><span>PO</span><span>Quantity</span><span>Location</span></div>'+[['Luer connector CN-100, LC-5520','PO-2307',k?'1,200':'Expected','HOLD-1'],['Drip chamber DC-030, DC-1190','PO-2301','3,000','HOLD-1'],['Pouch PK-118, PK-7720','PO-2296','10,000','Stock C1'],['Tray TR-020, TR-3310','PO-2299','1,500','Stock C2']].map(function(x,i){return '<div class="row'+(i===0&&k===1?' new':'')+'"><span>'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div>'+
    (k===2?'':'<div class="cd tb"><div class="ct">In hold now<span class="mut" style="font-weight:500">Awaiting inspection</span></div>'+[['DC-1190','Drip chamber','3,000','Dec 1'],['TB-0911','PVC tubing','40 rolls','Dec 2'],['SI-0830','Silicone, two part','24 kits','Dec 2'],['FB-1190','Flow sensor board','600','Dec 2']].map(function(x){return '<div class="row"><span><span class="mono">'+x[0]+'</span> <span class="mut">'+x[1]+'</span></span><span></span><span class="mono">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div>');}}
 else if(k===3){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'CN-100'],t:'Luer connector CN-100',chip:['c-ok','Released stock'],scr:'Stock',back:1});
  if(P)h=tiles('g2')+'<button type="button" class="lnk" id="b-chk">Check build WO-0425</button>'+xw([['Location','Stock A3'],['Unit cost','$0.74'],['Supplier','Halden Components']]);
  else h='<div style="display:flex;justify-content:flex-end"><button type="button" class="lnk" id="b-chk">Check build WO-0425</button></div>'+tiles()+commits()+
   '<div class="sp"><div class="cd tb"><div class="ct">Lots in stock</div>'+[['LC-5520','Stock A3','1,200','Dec 2'],['LC-5488','Stock A3','600','Nov 12']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span class="mut">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono mut">'+x[3]+'</span></div>';}).join('')+'</div><div class="cd"><div class="ct">Item</div>'+[['Unit cost','$0.74'],['Lead time','10 days'],['Supplier','Halden Components']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>';}
 else if(k===4){setNav({m:'pro',bc:['Production',['Planned builds','cb-pb'],'WO-0425'],t:'Build check, WO-0425',chip:['c-bad','1 part short'],scr:'Build check',back:1});
  if(P)h='<div class="cd vl"><div class="vr"><span>Need, 500 at 2</span><small id="b-need">'+n0(NEED)+'</small></div><div class="vr"><span>Free</span><small id="b-free">'+n0(free())+'</small></div><div class="vr sh"><span>Connector CN-100 short</span><small id="b-short">'+n0(NEED-free())+'</small></div></div><div class="pn"><button type="button" class="bt pri" id="b-po">Raise PO for 400</button></div>'+xw([['Other parts','Covered'],['Planned','Dec 16']]);
  else h=buildTable()+'<div class="cd act bad"><span class="tx">The build needs 1,000 Luer connectors, 2 per device. 600 are free, so it is <b>400 short</b>. Every other part is covered.</span></div>'+
   '<div class="sp"><div class="cd"><div class="ct">Suggested purchase</div>'+[['Item','CN-100'],['Quantity','400'],['Supplier','Halden Components'],['Due by','Dec 12']].map(function(x){return '<div class="kvl up"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'<div class="pn"><button type="button" class="bt pri" id="b-po">Raise PO</button></div></div><div class="cd"><div class="ct">CN-100 now</div>'+[['On hand','1,800'],['Committed','1,200'],['Free','600'],['On order','0']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>';}
 else{setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-2318'],t:'Purchase order PO-2318',chip:['c-warn','Awaiting approval'],scr:'Purchase order',back:1});
  if(P)h='<div class="cd vl"><div class="vr"><span>CN-100, Luer connector</span><small id="po-q">'+n0(PO)+'</small></div><div class="vr"><span>Total</span><small id="po-amt">'+m2(PO*PRICE/100)+'</small></div><div class="vr"><span>Status</span><span class="ch c-warn" id="po-st">Awaiting approval</span></div></div>'+tiles('g2').replace(/ id="s-[a-z]+"/g,function(m){return m.indexOf('s-oo')>0?m:'';})+'';
  else h='<div class="sp"><div class="cd tb po"><div class="ct">PO-2318, Halden Components<span class="ch c-warn" id="po-st">Awaiting approval</span></div><div class="row h"><span>Item</span><span>Quantity</span><span>Unit cost</span><span>Amount</span></div><div class="row new"><span>Luer connector CN-100</span><span class="mono" id="po-q">'+n0(PO)+'</span><span class="mono">$0.74</span><span class="mono" id="po-amt">'+m2(PO*PRICE/100)+'</span></div><div class="row tot"><span>For WO-0425</span><span></span><span></span><span class="mono">'+m2(PO*PRICE/100)+'</span></div></div>'+
   '<div class="cd"><div class="ct">Approval</div>'+[['Sent to','K. Brandt'],['Sent','Dec 2, 11:52'],['Due by','Dec 12']].map(function(x){return '<div class="kvl up"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+tiles()+commits();}
 $('pg').innerHTML=h;}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive 1,200 connectors',where:'below',run:function(){S.k=1;render();},
 after:['Received parts go to hold','1,200 connectors of lot LC-5520 go to HOLD-1. Stock A3 still holds 600, and held stock cannot be picked.'],pc:'1,200 in hold'},
{id:'rel',target:function(){return $('b-rel');},prompt:'Release after inspection',where:function(){return ph()?'above':'above';},run:function(){S.k=2;render();},
 after:['Release after inspection','Inspection passed. The 1,200 held move to stock, so on hand reads 1,800.'],pc:'Released to stock'},
{id:'stk',target:function(){return $('b-stk');},prompt:'Open stock',where:function(){return ph()?'above':'above';},run:function(){S.k=3;render();},
 after:['On hand, on order and free','On hand 1,800, committed 1,200 to three work orders, so 600 are free. Nothing is on order.'],pc:'600 free'},
{id:'chk',target:function(){return $('b-chk');},prompt:'Check build WO-0425',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Spot the shortage first','500 devices at 2 connectors each need 1,000. 600 are free, so the build is 400 short.'],pc:'400 short'},
{id:'po',target:function(){return $('b-po');},prompt:'Raise a PO for 400',where:'above',run:function(){S.k=5;render();},
 after:['A PO sent for approval','PO-2318 for 400 connectors, $296.00, goes to K. Brandt for approval. On order now reads 400.'],pc:'PO for approval'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
