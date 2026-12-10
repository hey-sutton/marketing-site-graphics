"""Lumber distributors card 4: Pre-framed wall panel made from yard stock. A sales order line for a Make and Sell wall
panel with a BOM, the Make button on Sales, Order items opening a new manufacturing order with the BOM's materials, the
work order's output logged with its own label, the work order completed, and the materials picked oldest label first
(backflush), inside the app shell. No cutting.
Start: Sales, Order items (SO-30451, Unavailable). Walkthrough: Make (WP-8X10, 4 ea: 9 x 4 = 36 studs, 12 plates, 12
sheathing, 8 lb nails), Save (MO 4172 Not Started, Not picked), Assemble (backflush on, output 4 ea to Staging), Add & print
label (label 51240), Complete work order (MO Completed), MO 4172 (Picked: studs 24 + 12 from labels 48110 and 48265,
material cost 129.60 + 76.80 + 157.20 + 17.60 = $381.20 = 4 x $95.30). Sums in numbers_check.py."""
SUMMARY = 'A pre-framed wall panel made from yard stock (a Make and Sell item with a BOM, a manufacturing order from the sales order line, output logged as its own label, and the materials picked oldest label first)'
ARIA = 'Interactive product screen: from sales order SO-30451 make four wall panels on a manufacturing order, log the output and print its label, complete the work order, then see the studs, plates, sheathing and nails picked oldest label first with the material cost'
STEPS = 6
STUDIO = dict(lede='A typical panel build from yard stock, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Panel pick sheet', 'Short component alert', 'Panels due this week', 'Panel cost report'],
              built_on='Items, BOMs, manufacturing orders and labels', change='Adds the sheet, alert or report you describe')
STORY = [('Order items', 'sal', 'row button', 'center right'), ('New manufacturing order', 'pro', 'header button', 'top right'),
         ('Manufacturing order', 'pro', 'link', 'center left'), ('Work order', 'pro', 'form button', 'bottom right'),
         ('Work order', 'pro', 'primary button', 'top right'), ('Work order', 'pro', 'breadcrumb link', 'top left')]

CSS = (
 '.tb .row>span:nth-child(n+3){text-align:left}.bgd{opacity:.5;pointer-events:none;display:flex;flex-direction:column;gap:inherit}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.otabs button{font:inherit;font-size:10px;color:#52525B;padding:0 0 7px;white-space:nowrap;background:none;border:0;cursor:default;box-sizing:border-box}.otabs .on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs button{cursor:pointer}.otabs button:hover,.otabs button.fakehover{color:#18181B}.shot.ph .otabs{height:36px}.shot.ph .otabs>*{height:36px;display:flex;align-items:flex-end;padding-bottom:7px}'
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:35px}.tb.ol .row{min-height:41px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.dlg{max-width:400px;width:100%;align-self:center;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.12)}.dlg .ct{font-size:11.4px}.dlg .hl2{font-size:9.4px;color:#71717A;padding:0 11px 4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 11px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px;font-size:10.2px}'
 '.lbb{display:flex;gap:12px;align-items:center;padding:2px 0 6px}.lbb .lf{flex:1;min-width:0}.lbb .two{gap:0}.lbb .kvl{padding:0 11px}.qr{width:62px;height:62px;margin-right:11px;border:1px solid #18181B;border-radius:3px;background:repeating-linear-gradient(90deg,#18181B 0 3px,#fff 3px 5px,#18181B 5px 6px,#fff 6px 9px),#fff;background-blend-mode:multiply;flex:none}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:29px}.shot.ph.nar .vl button.vr{min-height:36px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .dlg{max-width:none;box-shadow:none;border-radius:8px}.shot.ph .qr{width:44px;height:44px;margin-right:8px}'
 '.alr{display:flex;flex-direction:column;gap:2px;padding:8px 11px;border:1px solid #BFDBFE;background:#EFF6FF;border-radius:8px;font-size:9.6px;color:#1E3A8A}.alr b{font-size:10.2px}.alr.ok{border-color:#BBF7D0;background:#F0FDF4;color:#14532D}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .alr,.pg .lbb,.pg .phd .pa>*';
var BM=[['ST-9258','Stud, 2x4 x 92 5/8 in',9,'pcs',360,84,[[48110,24],[48265,12]]],['PL-2X4-10','Plate, 2x4 x 10 ft',3,'pcs',640,40,[[48140,12]]],['SH-716-48','Sheathing, 7/16 in OSB, 4 x 8 ft',3,'pcs',1310,30,[[48190,12]]],['FN-3IN','Framing nails, 3 in',2,'lb',220,25,[[48205,8]]]];
var Q=4;
var OR=[['SO-30451','Ridgeline Homes','WP-8X10','Wall panel, 8 x 10 ft',4,'Jan 12','U',1],['SO-30447','Alder Gate Builders','SP-2X6-12','2x6 x 12 ft',120,'Jan 8','F',0],['SO-30449','Pinecrest Framing','SH-716-48','Sheathing, 7/16 in OSB',60,'Jan 9','P',0],['SO-30453','Marlow Roofing and Frame','TR-CED-08','Trim board, 1x4 x 8 ft',80,'Jan 14','F',0],['SO-30455','Brookline Remodeling','OSB-716','7/16 in OSB panel',48,'Jan 14','F',0],['SO-30456','Stoneway Fence','SP-2X8-12','2x8 x 12 ft',200,'Jan 15','P',0],['SO-30458','Hollis Landscaping','SP-2X6-12','2x6 x 12 ft',90,'Jan 15','F',0],['SO-30460','Larkspur Property Group','TR-CED-08','Trim board, 1x4 x 8 ft',150,'Jan 16','F',0],['SO-30461','Fernhill Decks','SH-716-48','Sheathing, 7/16 in OSB',36,'Jan 16','U',0],['SO-30463','Ridgeview Siding','SP-2X4-08','2x4 x 8 ft stud',300,'Jan 17','F',0],['SO-30464','Northgate Cabinets','OSB-716','7/16 in OSB panel',24,'Jan 17','F',0],['SO-30466','Pinecrest Framing','SP-2X6-12','2x6 x 12 ft',160,'Jan 18','P',0]];
var S,WO={};
(function(){var b=[['Item','WP-8X10, Wall panel'],['Qty','4 ea'],['Sales order','SO-30451'],['Customer','Ridgeline Homes'],['Ship by','Jan 12'],['Location','Main yard'],['Planner','M. Sato'],['Output bin','Staging'],['Created by','M. Ortiz'],['BOM','WP-8X10, default'],['Work orders','Assemble'],['Updated','Jan 5, 10:05']];for(var q=0;q<7;q++)WO[q]=b.slice();})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function av(t){return cs(t==='F'?'c-ok':t==='U'?'c-bad':'c-warn',{F:'Fully available',P:'Partially available',U:'Unavailable'}[t]);}
function need(b){return b[2]*Q;}
function cost(b){return need(b)*b[4];}
function total(){return BM.reduce(function(a,b){return a+cost(b);},0);}
function per(){return BM.reduce(function(a,b){return a+b[2]*b[4];},0);}
function mats(){return BM.map(function(b){return [mo(b[0])+' '+b[1],mo(need(b)+' '+b[3])];});}
function fsr(a){return '<div class="fs">'+a.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function lab(){var rows=[['Item','WP-8X10'],['Produced qty','<span id="lb-q">'+Q+' ea</span>'],['MO #','4172'],['Sales order','SO-30451']];
 if(ph())return vl([['Label #51240 <span class="mut">WP-8X10</span>','<span id="lb-q">'+Q+' ea</span>','ok'],['MO # / Sales order','4172 / SO-30451']]);
 return '<div class="cd"><div class="ct">Label preview<span class="mut">Label #51240</span></div><div class="lbb"><div class="lf two"><div>'+kv(rows.slice(0,2))+'</div><div>'+kv(rows.slice(2))+'</div></div><div class="qr"></div></div></div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Order items'],t:'Order items',chip:null,scr:'Order items'});
  var mk=function(r){return (r[7]?'<button type="button" class="bt pri" id="o-mk">Make</button> ':'')+'<button type="button" class="bt">Buy</button>';};
  if(P)h=vl(OR.slice(0,6).map(function(r,i){return [r[0]+' <span class="mut">'+r[2]+'</span>',av(r[6])+(i?'':'<button type="button" class="bt" id="o-mk">Make</button>')];}))+xw([]);
  else h='<div class="cd tb ol" style="--g:66px 66px 1fr 54px 52px 100px 64px 94px"><div class="row h"><span>Order number</span><span>Order status</span><span>Item</span><span>Qty ordered</span><span>Ship item by</span><span>Item availability</span><span>Associated MOs</span><span></span></div>'+
   OR.map(function(r){return '<div class="row"><span>'+mo(r[0])+'</span><span>'+cs('c-info','Unfulfilled')+'</span><span>'+mo(r[2])+' <span class="mut">'+r[3]+'</span></span><span>'+mo(r[4])+'</span><span>'+mo(r[5])+'</span><span>'+av(r[6])+'</span><span></span><span>'+mk(r)+'</span></div>';}).join('')+'</div>';}
 else if(k===1){setNav({m:'pro',bc:['Production',['Order items','cb-oi'],'New manufacturing order'],t:'New manufacturing order',chip:null,scr:'New manufacturing order',back:1,pa:P?'':'<button type="button" class="bt pri" id="b-sv">Save</button>'});
  if(P)h=vl([['WP-8X10 <span class="mut">Qty</span>','<span id="m-q">'+Q+' ea</span>'],['Connected SO','SO-30451']])+vl(BM.map(function(b){return [b[0],'<span id="m-n-'+b[0]+'">'+need(b)+' '+b[3]+'</span>'];}))+act('','<button type="button" class="bt pri" id="b-sv">Save</button>')+xw([]);
  else h=kvc('New manufacturing order',[['Item','WP-8X10, Wall panel, 8 x 10 ft'],['Qty','<span id="m-q">'+Q+' ea</span>'],['Connected SO','SO-30451, Ridgeline Homes'],['Ship by','Jan 12']])+
   tbl({t:'Materials that will need to be selected',sub:'From the BOM, 4 panels',g:'1fr 80px',head:['Item','Qty needed'],rows:BM.map(function(b){return [mo(b[0])+' '+b[1],'<span class="mono" id="m-n-'+b[0]+'">'+need(b)+' '+b[3]+'</span>'];})})+
   tbl({t:'Work orders that will be created',g:'1fr',rows:[['Assemble']]});}
 else if(k===2||k===6){var d=k===6;setNav({m:'pro',bc:['Production',['Order items','cb-oi'],'MO 4172'],t:'MO 4172',chip:d?['c-ok','Completed']:['c-idle','Not Started'],scr:'Manufacturing order',back:1});
  var sg=seg([['Not picked','sg-np'],['Picked','sg-pk']],d?1:0);
  if(P)h=(d?vl(BM.reduce(function(a,b){return a.concat(b[6].map(function(p){return [b[0]+' <span class="mut">label '+p[0]+'</span>','<span id="p-'+p[0]+'">'+p[1]+' '+b[3]+'</span>'];}));},[]).concat([['Material cost','<b id="c-tot">'+cc(total())+'</b>','tot']])):vl([['Assemble','Not Started<button type="button" class="bt" id="l-wo">Open</button>']].concat(BM.map(function(b){return [b[0]+' <span class="mut">'+b[1].split(',')[0]+'</span>','<span id="n-'+b[0]+'">'+need(b)+' '+b[3]+'</span> <small>'+b[5]+' avail</small>'];}))))+xw([]);
  else{h=fsr([['Item','WP-8X10'],['Qty','4 ea'],['Connected SO','SO-30451'],['Ship by','Jan 12']])+'<div class="hdr">'+sg+'</div>';
   if(d)h+=tbl({t:'Materials',sub:'Picked oldest label first',g:'1fr 54px 70px 96px 110px',head:['Item','Label #','Qty (picked)','Unit cost (picked)','Overall cost (picked)'],rows:BM.reduce(function(a,b){return a.concat(b[6].map(function(p){return [mo(b[0])+' '+b[1],mo(p[0]),'<span class="mono" id="p-'+p[0]+'">'+p[1]+' '+b[3]+'</span>',mo(cc(b[4])),mo(cc(p[1]*b[4]))];}));},[])})+
     '<div class="two">'+kvc('Cost summary',[['Material cost','<span id="c-tot">'+cc(total())+'</span>'],['Cost per panel',cc(per())],['Panels','4 ea']])+kvc('Work orders',[['Assemble','Completed'],['Output','4 ea, label 51240']])+'</div>';
   else h+=tbl({t:'Materials',sub:'Not picked',g:'1fr 70px 78px',head:['Item','Qty needed','Available'],rows:BM.map(function(b){return [mo(b[0])+' '+b[1],'<span class="mono" id="n-'+b[0]+'">'+need(b)+' '+b[3]+'</span>',mo(b[5]+' '+b[3])];})})+
     tbl({t:'Work orders',g:'1fr 100px',head:['Work order','Status'],rows:[['<button type="button" class="lk" id="l-wo">Assemble</button>',cs('c-idle','Not Started')]]});}}
 else{var q=k===3,dn=k===5;setNav({m:'pro',bc:['Production',['MO 4172','cb-mo'],'Assemble'],t:'Assemble',chip:dn?['c-ok','Completed']:['c-idle',k===3?'Not Started':'In Progress'],scr:'Work order',back:1,pa:P||k!==4?'':'<button type="button" class="bt pri" id="b-cw">Complete work order</button>'});
  var al='<div class="alr"><b>Backflush inventory enabled</b><span>When output is created, materials are picked first in, first out, starting with the oldest available label.</span></div>';
  var wi=kvc('Work order',[['Manufacturing order','MO 4172'],['Item','WP-8X10, Wall panel'],['Connected SO','SO-30451, Ridgeline Homes'],['Qty','4 ea']]);
  var fm=kvc('Output',[['Output qty','<span id="o-q">'+Q+' ea</span>'],['Location','Staging']])+(q?'<div class="act"><span class="tx">Log what the crew built.</span><button type="button" class="bt pri" id="b-ab">Add & print label</button></div>':'');
  if(P){h=(q?al:'')+(q?vl([['Output qty','<span id="o-q">'+Q+' ea</span>'],['Location','Staging']])+act('','<button type="button" class="bt pri" id="b-ab">Add & print label</button>'):'')+
   (k===4?lab()+vl([['Completed batches','<span id="o-b">'+Q+' ea</span>'],['Label','51240, Staging']])+act('','<button type="button" class="bt pri" id="b-cw">Complete work order</button>'):'')+
   (dn?vl([['Assemble','Completed'],['Completed batches','<span id="o-b">'+Q+' ea</span>'],['Label','51240, Staging'],['MO 4172','Completed']])+act('','<button type="button" class="lk" id="cb-mo2">MO 4172</button>'):'')+xw([]);}
  else{if(q)h=al+wi+fm;
   if(k>=4)h+=(k===4?lab():wi)+tbl({t:'Completed batches',g:'1fr 80px 80px',head:['Output qty','Label #','Location'],rows:[[mo(Q+' ea'),mo('51240'),'Staging',{c:'new'}]]});
   if(dn)h+='<div class="alr ok"><b>MO 4172 is Completed</b><span>Assemble was its last work order, so the manufacturing order completed with it.</span></div>';}}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'mk',target:function(){return $('o-mk');},prompt:'Make the wall panels',where:function(){return ph()?'above':'left';},run:function(){S.k=1;render();},
 after:['One order line becomes a manufacturing order','WP-8X10: 4 ea for SO-30451, with the BOM materials: 9 x 4 = 36 studs, 12 plates, 12 sheets, 8 lb nails.'],pc:'4 ea, 4 materials'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save the manufacturing order',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['The BOM sets the materials','MO 4172 is Not Started. Its four materials are not picked yet.'],pc:'MO 4172, Not Started'},
{id:'wo',target:function(){return $('l-wo');},prompt:'Open the work order',where:function(){return ph()?'above':'right';},run:function(){S.k=3;render();},
 after:['Log what the crew built','Assemble: output 4 ea to Staging, with backflush on.'],pc:'Output 4 ea'},
{id:'ab',target:function(){return $('b-ab');},prompt:'Add and print the label',where:'above',run:function(){S.k=4;render();},
 after:['The panels get their own label','Label 51240: 4 ea in Staging, printed with MO 4172 and SO-30451.'],pc:'Label 51240, 4 ea'},
{id:'cw',target:function(){return $('b-cw');},prompt:'Complete the work order',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Finish the work order','Assemble is Completed. MO 4172 is Completed too: it was the last work order.'],pc:'MO 4172 Completed'},
{id:'mo',target:function(){return ph()?$('cb-mo2'):$('cb-mo');},prompt:'Open MO 4172',where:function(){return ph()?'above':'below';},run:function(){S.k=6;render();},
 after:['Materials were picked oldest label first','Studs 24 + 12 from labels 48110 and 48265. Material cost $381.20.'],pc:'Material cost $381.20'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
