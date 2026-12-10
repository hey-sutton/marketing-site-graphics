"""Industrial supply distributors card 4: Paste a repair list, get order lines, then a purchase order from the order. A saved
Draft sales order has a Bulk add items button; six pasted rows add five matched lines and flag the one that did not match;
after Save, the order's menu has Convert to purchase order, which makes the vendor's Draft purchase order, inside the app shell.
Start: Sales, Orders, SO-30452 (Draft, saved, no lines). Walkthrough: Bulk add items (six rows pasted), Add to order (5 lines,
19 units, $173.20, 1 row not matched), Save, Convert to purchase order (PO-1043 Draft, Keystone Drive Supply, 19 units,
$108.20 at the vendor price). Sums in numbers_check.py."""
SUMMARY = 'Paste a repair list, get order lines, then a purchase order from the order (Bulk add items matches rows to your items, and Convert to purchase order buys them from the vendor)'
ARIA = 'Interactive product screen: Bulk add items to a saved draft sales order from a pasted repair list, review the five matched lines and one flagged row, save the order and convert it to a purchase order'
STEPS = 4
STUDIO = dict(lede='A typical repair job from a pasted list to a purchase order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['One PO per vendor from an order', 'Repair kit lists by machine', 'Unmatched part review queue', 'Vendor price check before the PO'],
              built_on='Sales orders, items, vendors and purchase orders', change='Adds the field, check or report you describe')
STORY = [('Bulk add items', 'sal', 'header button', 'top right'), ('Sales order', 'sal', 'primary button', 'bottom right'),
         ('Sales order', 'sal', 'primary button', 'bottom'), ('Purchase order', 'pur', 'menu item', 'top right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:30px}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.mdl{border:1px solid #D4D4D8;border-radius:10px;background:#fff;box-shadow:0 10px 28px rgba(0,0,0,.16);overflow:hidden}.mdl .mh{padding:9px 12px;font-size:11px;font-weight:600;border-bottom:1px solid #E4E4E7}.dim{opacity:.38;pointer-events:none}'
 '.pc{margin:8px 12px;padding:8px 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-family:var(--mn);font-size:10.2px;line-height:1.6;color:#52525B}.pc small{display:block;font-family:inherit;font-size:8.9px;color:#71717A;margin-bottom:2px}'
 '.mf{display:flex;justify-content:flex-end;gap:8px;padding:9px 12px;border-top:1px solid #E4E4E7}.mf .bt{height:30px;font-size:10.2px}.mf .bt:not(.pri){background:#fff}'
 '.snk{display:flex;gap:8px;align-items:center;padding:8px 12px;border:1px solid #BBF7D0;border-radius:8px;background:#F0FDF4;font-size:10px;color:#14532D}.snk b{font-weight:600}'
 '.cl .cr{display:flex;justify-content:space-between;gap:8px;min-height:22px;align-items:center;padding:0 10px;border-top:1px solid #F0F0F1;font-size:10px}.cl .cr:first-child{border-top:0}.cl .cr span:last-child{font-family:var(--mn);white-space:nowrap}.cl .cr.hot{background:#FEF2F2;color:#B91C1C}.cl .cr.new{background:#FFFCF2}.cl .cr.tot{background:#FAFAFA;font-weight:600}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:176px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08)}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;width:100%;height:26px;padding:0 8px;border-radius:5px;cursor:pointer}.amn button:hover,.amn button.fakehover{background:#F4F4F5}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .amn button{height:42px;font-size:11px}.shot.ph .act .bt{height:42px}.shot.ph .mf{padding:0 0 4px;border:0}.shot.ph .mf .bt{flex:1;height:42px}.shot.ph .pc{font-size:9.6px}.shot.ph .snk{padding:3px 10px;font-size:9.4px}.shot.ph .cl .cr{min-height:18px}.shot.ph .cl.tl .cr{min-height:20px}'
)

WIN = ''

JS = r'''
var CU='Prairie Gate Mills',WH='Main warehouse';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .amn>*,.pg .snk,.pg .mdl,.pg .mf>*,.pg .pc';
var R=[['BRG-6309-2RS',4,'Ball bearing 6309, 2RS',2150,1420],['SEAL-TC-45',8,'Oil seal TC 45 mm',320,185],['GSK-GB120',2,'Gearbox gasket GB120',975,560],['KEY-12X8X70',3,'Key stock 12 x 8 x 70 mm',410,240],['CPL-L100-SPD',2,'Coupling L100, spider',1490,910]];
var PASTE=['BRG-6309-2RS 4','SEAL-TC-45 8','GSK-GB120 2','KEY-12X8X70 3','CPL-L100-SPD 2','Gearbox oil 80W90 5 gal 2'];
var S,WO={0:[['Customer',CU],['Status','Draft'],['Items','None yet']],1:[['Rows pasted','6'],['Customer',CU],['Order','SO-30452']],2:[['Rows matched','5'],['Rows not matched','1'],['Customer',CU]],3:[['Customer',CU],['Order','SO-30452'],['Status','Draft']],4:[['Source order','SO-30452'],['Vendor','Keystone Drive Supply'],['Status','Draft']]};
(function(){var x=[['Ship by','Dec 22'],['Payment terms','Net 30'],['Sales rep','D. Moreno'],['Ship from',WH],['Unit','ea'],['Updated','Dec 9, 13:05'],['Price list','Industrial A'],['Carrier','Pine Hollow Freight']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function units(){return R.reduce(function(a,x){return a+x[1];},0);}
function tot(){return R.reduce(function(a,x){return a+x[1]*x[3];},0);}
function ptot(){return R.reduce(function(a,x){return a+x[1]*x[4];},0);}
function fs(a){return '<div class="fs">'+a.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function olines(p){return tbl({t:'Items',sub:p?'From SO-30452, at the vendor price':'',g:'92px 1fr 70px 70px 74px',head:['SKU','Name',p?'Qty ordered':'Qty',p?'Unit cost':'Unit price',p?'Total':'Amount'],rows:R.map(function(x,i){return [mo(x[0]),x[2],'<span class="mono" id="'+(p?'pq-':'q-')+i+'">'+x[1]+'</span>',mo(cc(p?x[4]:x[3])),'<span class="mono" id="'+(p?'pa-':'a-')+i+'">'+cc(x[1]*(p?x[4]:x[3]))+'</span>',{c:S.k===2||p?'new':''}];}).concat([['Total','','<span class="mono" id="'+(p?'po-u':'t-u')+'">'+units()+'</span>','','<span class="mono" id="'+(p?'po-t':'t-tot')+'">'+cc(p?ptot():tot())+'</span>',{c:'tot'}]])});}
function cl(a,c){return '<div class="cd cl'+(c?' '+c:'')+'">'+a.map(function(r){return '<div class="cr'+(r[2]?' '+r[2]:'')+'"><span>'+r[0]+'</span><span>'+r[1]+'</span></div>';}).join('')+'</div>';}
function hist(){return tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 5'),'Repair request received from '+CU,mo('D. Moreno','mut')],[mo('Dec 6'),'Teardown list sent by email',mo('D. Moreno','mut')],[mo('Dec 8'),'Order SO-30452 entered as a Draft',mo('D. Moreno','mut')],[mo('Dec 9'),'Ship by set to Dec 22',mo('M. Ortiz','mut')]]})+'<div class="two">'+kvc('Billing',[['Bill to',CU],['Currency','USD'],['Tax','Exempt']])+kvc('Totals',[['Subtotal','$0.00'],['Freight','$0.00'],['Total','$0.00']])+'</div>';}
function two(){return '<div class="two">'+kvc('Order',[['Price list','Industrial A'],['Payment terms','Net 30'],['Sales rep','D. Moreno']])+kvc('Shipping',[['Type','Carrier'],['Carrier','Pine Hollow Freight'],['Ship from',WH]])+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<4){var sv=k>=3,mdl=k===1;setNav({m:'sal',bc:mdl?['Sales',['Orders','cb-or'],'SO-30452','Bulk add items']:['Sales',['Orders','cb-or'],'SO-30452'],t:'SO-30452',chip:['c-idle','Draft'],scr:mdl?'Bulk add items':'Sales order',back:1});
  var sn=k===2?'<div class="snk"><b>Success</b> Import complete: 5 line(s) added, 1 row(s) could not be matched to items.</div>':'';
  var un=k===2?act('1 row could not be matched: <b>Gearbox oil 80W90 5 gal</b>. Add it by hand or fix the SKU.','','bad'):'';
  var mn=k===3?'<div class="mw"><div class="amn" role="menu"><button type="button" id="m-po">Convert to purchase order</button></div></div>':'';
  var pg;
  if(k===0||k===1){pg=P?vl([['Customer',CU],['Status','Draft'],['Items','None yet']])+act('','<button type="button" class="bt pri" id="b-bulk">Bulk add items</button>'):fs([['Customer',CU],['Ship to','880 Mill Rd'],['Ship by','Dec 22'],['Status','Draft']])+tl([['Lines','0'],['Units','0'],['Total','$0.00'],['Status','Draft']])+
   '<div class="cd tb" style="--g:1fr"><div class="ct">Items<span class="mut">No items yet</span><button type="button" class="bt pri" id="b-bulk" style="margin-left:auto">Bulk add items</button></div></div>'+two()+hist();}
  else if(P)pg=sn+cl(R.map(function(x,i){return [x[0]+' <span class="mut">x <span id="q-'+i+'">'+x[1]+'</span></span>','<span id="a-'+i+'">'+cc(x[1]*x[3])+'</span>',k===2?'new':''];}).concat(k===2?[['Gearbox oil 80W90 5 gal','not matched','hot']]:[]).concat([['<span id="t-l">5</span> lines, <span id="t-u">'+units()+'</span> units','<b id="t-tot">'+cc(tot())+'</b>','tot']]))+(k===2?act('','<button type="button" class="bt pri" id="b-sv">Save</button>'):mn);
  else pg=sn+fs([['Customer',CU],['Ship to','880 Mill Rd'],['Ship by','Dec 22'],['Status','Draft']])+tl([['Lines','<span id="t-l">5</span>'],['Units','<span id="t-un">'+units()+'</span>'],['Total','<span id="t-tt">'+cc(tot())+'</span>'],['Not matched',k===2?'1':'0',k===2?'hot':'']])+olines(0)+un+(k===2?act('Review the lines, then save the order.','<button type="button" class="bt pri" id="b-sv">Save</button>'):mn);
  if(mdl){var md='<div class="mdl"><div class="mh">Bulk add items from CSV</div><div class="pc"><small>Paste CSV</small>'+PASTE.join('<br>')+'</div><div class="mf"><button type="button" class="bt">Choose CSV file</button><button type="button" class="bt pri" id="b-add">Add to order</button></div></div>';h=P?md+xw([]):md+'<div class="dim">'+pg+'</div>';}else h=pg+(P?xw([]):'');}
 else{setNav({m:'pur',bc:['Purchasing',['Purchase Orders','cb-po'],'PO-1043'],t:'PO-1043',chip:['c-idle','Draft'],scr:'Purchase order',back:1});
  var sn2='<div class="snk"><b>Success</b> Successfully converted to purchase order</div>';
  if(P)h=sn2+vl([['Vendor','Keystone Drive Supply'],['<span id="po-u">'+units()+'</span> units','<b id="po-t">'+cc(ptot())+'</b>','tot']])+cl([['Source order','SO-30452']].concat(R.map(function(x,i){return [x[0]+' <span class="mut">x <span id="pq-'+i+'">'+x[1]+'</span></span>','<span id="pa-'+i+'">'+cc(x[1]*x[4])+'</span>'];})),'tl')+xw([]);
  else h=sn2+'<div class="two">'+kvc('Vendor',[['Vendor','Keystone Drive Supply'],['Source order','SO-30452'],['Payment terms','Net 30']])+kvc('Ship to',[['Ship to','Halvern Industrial Supply, '+WH],['Bill to','Same as ship to'],['Status','Draft']])+'</div>'+olines(1)+act('Draft, nothing is sent yet. Quantities and vendor prices come from SO-30452.','<button type="button" class="bt">Save as draft</button><button type="button" class="bt pri">Save & send</button>');}
 if(P&&k!==1&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'bulk',target:function(){return $('b-bulk');},prompt:'Bulk add items',where:function(){return ph()?'above':'end';},run:function(){S.k=1;render();},
 after:['Paste the repair list','Six rows pasted: five SKUs with a quantity, and one oil row.'],pc:'6 rows pasted'},
{id:'add',target:function(){return $('b-add');},prompt:'Add to order',where:'above',run:function(){S.k=2;render();},
 after:['Matched lines in, the rest flagged','5 lines, 19 units, $173.20. One row could not be matched.'],pc:'5 lines, $173.20'},
{id:'sv',target:function(){return $('b-sv');},prompt:'Save the order',where:'above',run:function(){S.k=3;render();},
 after:['Review, then save','SO-30452 is saved as a Draft: 5 lines, 19 units, $173.20.'],pc:'Saved, Draft'},
{id:'po',target:function(){return $('m-po');},prompt:'Convert to purchase order',where:'above',run:function(){S.k=4;render();},
 after:['Buy the job from its vendor','PO-1043 is a Draft for Keystone Drive Supply: 19 units, $108.20.'],pc:'PO-1043, $108.20'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
