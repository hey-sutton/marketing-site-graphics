"""Import and export card 3: Reorder around a long supplier lead time. The reorder screen filtered to one overseas vendor
with a 75 day lead time, the items below their Min Stock Level, one item showing how its min covers the lead time, then
the critical items selected into one draft PO with its expected date, inside the app shell.
Start: Reorder, Vendor field prefilled Tessaro Glass Works (read only). Walkthrough: Show Critical Items (On Hand 48 + 35
+ 26 = 109, Committed 30 + 20 + 12 = 62, Incoming 40, Suggested 122 + 55 + 46 = 223), GJ-1L (50 a month for 75 days =
125, plus 15 safety = 140; Available 18), Critical Items, Select All (3), Create Draft PO (3) (PO-5141 Draft, 223
cartons, $10,183.40, Expected Feb 21). Sums in numbers_check.py."""
SUMMARY = 'Reorder around a long supplier lead time (items below a Min Stock Level that covers a 75 day lead time, how one min was set, and one draft PO to the vendor with its expected date)'
ARIA = 'Interactive product screen: show the critical items for Tessaro Glass Works, open the 1 liter jar to see how its min covers the 75 day lead time, go back, select all three and create one draft PO expected Feb 21'
STEPS = 5
STUDIO = dict(lede='A typical reorder screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Min stock from sales history', 'Lead time by vendor report', 'Order by date column', 'Draft PO by vendor rule'],
              built_on='Items, item vendors, stock and purchase orders', change='Adds the column, rule or report you describe')
STORY = [('Reorder', 'pur', 'field button', 'top'), ('Critical items', 'pur', 'link', 'center left'),
         ('Item', 'inv', 'back link', 'top right'), ('Critical items', 'pur', 'checkbox', 'top left'),
         ('Critical items', 'pur', 'primary button', 'bottom right')]

CSS = (
 '.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.ck{width:14px;height:14px;border:1px solid #A1A1AA;border-radius:3px;background:#fff;padding:0;display:inline-grid;place-items:center;vertical-align:middle;color:#fff}button.ck{cursor:pointer}button.ck:hover,button.ck.fakehover{border-color:#18181B}.ck.on{background:#18181B;border-color:#18181B}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row>span:first-child{overflow:visible}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph .ck{width:18px;height:18px}'
 '.vl .vr .lk{margin-left:-4px}.cnt{display:flex;align-items:center;gap:8px;font-size:10px;padding:2px 0}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .cnt';
var CR=[['GJ-1L','Glass storage jar, 1 L',48,30,0,140,4320],['GJ-2L','Glass storage jar, 2 L',35,20,40,110,5880],['GC-4S','Glass canister set of 4',26,12,0,60,3650]];
var CK='<svg width="10" height="10" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 5.2l2 2 4-4.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var S,WO={0:[['Buyer','M. Ferreira'],['Lead times','10 to 75 days'],['Below Min','9 items'],['Last run','Dec 1'],['Draft POs','0'],['Stock UoM','ctn']],1:[['Vendor','Tessaro Glass Works'],['Lead Time','75 days'],['Open PO','PO-5129, Jan 20'],['Last received','Dec 2'],['Buyer','M. Ferreira'],['Terms','Net 60']],2:[['Vendor SKU','TGW-J1000'],['Per carton','12'],['Bin','R-07-2'],['Category','Storage'],['Last received','Dec 2'],['Buyer','M. Ferreira']],3:[['Vendor','Tessaro Glass Works'],['Lead Time','75 days'],['Open PO','PO-5129, Jan 20'],['Selected','0'],['Buyer','M. Ferreira'],['Terms','Net 60']],4:[['Vendor','Tessaro Glass Works'],['Selected','3 items'],['Lead Time','75 days'],['Cartons','223'],['Buyer','M. Ferreira'],['Terms','Net 60']],5:[['Created','Dec 8'],['Buyer','M. Ferreira'],['Ship To','Main warehouse'],['Terms','Net 60'],['Container','One 40 ft'],['Next step','Send PO']]};
(function(){var x=[['Warehouse','Main warehouse'],['Today','Dec 8'],['Units','Cartons']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function sug(x){return x[5]-(x[2]-x[3]+x[4]);}
function sm(i){return CR.reduce(function(a,x){return a+x[i];},0);}
function tsug(){return CR.reduce(function(a,x){return a+sug(x);},0);}
function amt(){return CR.reduce(function(a,x){return a+sug(x)*x[6];},0);}
function ck(on,id){return id?'<button type="button" class="ck'+(on?' on':'')+'" id="'+id+'" aria-label="Select all">'+(on?CK:'')+'</button>':'<span class="ck'+(on?' on':'')+'">'+(on?CK:'')+'</span>';}
function f1(){return fb({lab:'Vendor',id:'iq',v:'Tessaro Glass Works',b:'b-cr',bt:'Show Critical Items',done:S.k>0?'Shown':''});}
function fs(r){return '<div class="fs">'+r.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function critical(P){var sel=S.k>3,k=S.k,tt=[['On Hand','<span id="c-oh">'+sm(2)+'</span>'],['Committed','<span id="c-cm">'+sm(3)+'</span>'],['Incoming','<span id="c-in">'+sm(4)+'</span>'],['Suggested','<span id="c-sg">'+tsug()+'</span>','hl']];
 var btn='<button type="button" class="bt pri" id="b-cd">Create Draft PO ('+CR.length+')</button>',lnk='<button type="button" class="lk" id="l-gj">GJ-1L</button>';
 if(P){var h=(sel?'':g2(tt))+'<div class="cnt">'+ck(sel,k===3?'b-all':'')+'<span>Select All</span></div>'+vl(CR.map(function(x,i){return [(i===0&&k===1?lnk:x[0])+' <span class="mut">min '+x[5]+'</span>','<span id="sg-'+i+'">'+sug(x)+'</span> ctn',sel?'ok':''];}));return h+(sel?act('',btn):'')+xw([]);}
 var h=tl(tt)+'<div class="cd tb l3" style="--g:22px 50px 1fr 44px 50px 46px 40px 50px 52px"><div class="otabs"><span class="on">Critical Items<i>3</i></span><span>Reorder Soon<i>2</i></span><span>In Stock<i>14</i></span></div>'+
  '<div class="row h"><span>'+ck(sel,k===3?'b-all':'')+'</span><span>SKU</span><span>Item</span><span>On Hand</span><span>Commit.</span><span>Incom.</span><span>Min</span><span>Lead</span><span>Suggest.</span></div>'+
  CR.map(function(x,i){return '<div class="row'+(sel?' ok':'')+'"><span>'+ck(sel)+'</span><span>'+(i===0&&k===1?lnk:mo(x[0]))+'</span><span>'+x[1]+'</span><span>'+mo(x[2])+'</span><span>'+mo(x[3])+'</span><span>'+mo(x[4])+'</span><span>'+mo(x[5])+'</span><span>'+mo('75 d')+'</span><span class="mono" id="sg-'+i+'">'+sug(x)+'</span></div>';}).join('')+
  '<div class="row tot"><span></span><span>Total</span><span></span><span class="mono">'+sm(2)+'</span><span class="mono">'+sm(3)+'</span><span class="mono">'+sm(4)+'</span><span></span><span></span><span class="mono">'+tsug()+'</span></div></div>';
 h+=sel?act('3 items selected, '+tsug()+' cartons. One PO to Tessaro Glass Works.',btn,'ok'):act('Tessaro Glass Works needs 75 days from order to dock. These 3 items are below their Min Stock Level.','');
 return h+tbl({t:'Incoming from Tessaro Glass Works',g:'70px 1fr 60px 110px',head:['PO','Lines','Expected','Receiving'],rows:[[mo('PO-5129'),'GJ-2L 40, GB-500 120, GC-6S 60',mo('Jan 20'),cs('c-idle','Awaiting Shipment')]]});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Reorder'],t:'Reorder',chip:null,scr:'Reorder'});
  var tt=[['Items','214'],['Below Min','9','bad'],['Open POs','6'],['Draft POs','0']],vd=[['Tessaro Glass Works','75 days','1','Dec 2'],['Pellwood Bamboo Goods','70 days','1','Nov 17'],['Brightfold Ceramics Co.','67 days','1','Dec 8'],['Orvane Enamel Works','60 days','3','Nov 24'],['Harlan Carton Supply','10 days','0','Dec 5']];
  if(P)h=f1()+g2(tt)+vl(vd.slice(0,2).map(function(v){return [v[0],v[1]];}))+xw([]);
  else h=f1()+tl(tt)+tbl({t:'Vendors by Lead Time',g:'1fr 70px 70px 90px',head:['Vendor','Lead Time','Open POs','Last Received'],rows:vd.map(function(v){return [v[0],mo(v[1]),mo(v[2]),mo(v[3])];})})+
   tbl({t:'Recent purchase orders',g:'70px 1fr 64px 110px',head:['PO','Vendor','Expected','Status'],rows:[[mo('PO-5136'),'Pellwood Bamboo Goods',mo('Feb 10'),cs('c-info','Open')],[mo('PO-5133'),'Orvane Enamel Works',mo('Feb 2'),cs('c-info','Open')],[mo('PO-5129'),'Tessaro Glass Works',mo('Jan 20'),cs('c-info','Open')]]})+
   '<div class="two">'+kvc('Buyer',[['Name','M. Ferreira'],['Last run','Dec 1']])+kvc('Stock',[['Warehouse','Main warehouse'],['Units','Cartons']])+'</div>';}
 else if(k===2){setNav({m:'inv',bc:['Inventory',['Items','cb-it'],'GJ-1L'],t:'GJ-1L',chip:['c-ok','In Stock'],scr:'Item',back:1,pa:P?'':'<button type="button" class="lk" id="l-bk">Back to Critical Items</button>'});
  var x=CR[0],tt=[['On Hand','48'],['Committed','30'],['Available','<span id="i-av">'+(x[2]-x[3])+'</span>','hl'],['Incoming','0']];
  var mn=[['Sold, last 90 days','150 ctn'],['A month','50 ctn'],['75 days of sales','125 ctn'],['Safety stock','15 ctn'],['Min Stock Level','<span id="i-min">'+x[5]+'</span> ctn']];
  if(P)h=vl([['Lead Time','75 days'],['Available','<b id="i-av">18</b>','hot'],['Min Stock Level','<b id="i-min">140</b>']])+act('','<button type="button" class="lk" id="l-bk">Back to Critical Items</button>')+xw([]);
  else h='<div class="cd"><div class="ct">Glass storage jar, 1 L<span class="mut">12 per carton</span></div></div>'+tl(tt)+
   '<div class="two">'+kvc('Vendor',[['Vendor','Tessaro Glass Works'],['Vendor SKU','TGW-J1000'],['Lead Time','75 days'],['Purchase Price',cc(x[6])+' a carton']])+kvc('How the min was set',mn)+'</div>'+
   act('The buyer set the min to cover 75 days of sales plus safety stock. 18 cartons free now is well below it.','');}
 else if(k===5){setNav({m:'pur',bc:['Purchasing',['Purchase orders','cb-po'],'PO-5141'],t:'PO-5141',chip:['c-idle','Draft'],scr:'Draft PO',back:1});
  if(P)h=vl([['Vendor','Tessaro Glass Works'],['Cartons','<b id="d-tot">'+tsug()+'</b>'],['Total','<b id="d-amt">'+cc(amt())+'</b>'],['Expected','<b id="d-exp">Feb 21</b>','ok']])+xw([]);
  else h=fs([['Vendor','Tessaro Glass Works'],['Ordered','Dec 8'],['Buyer','M. Ferreira'],['Expected','<span id="d-exp">Feb 21</span>']])+
   tbl({t:'Lines',sub:'From Critical Items',g:'58px 1fr 54px 64px 80px 56px',head:['SKU','Item','Qty','Cost','Amount','Expected'],rows:CR.map(function(x){return [mo(x[0]),x[1],mo(sug(x)),mo(cc(x[6])),mo(cc(sug(x)*x[6])),mo('Feb 21'),{c:'new'}];}).concat([['Total','','<span class="mono" id="d-tot">'+tsug()+'</span>','','<span class="mono" id="d-amt">'+cc(amt())+'</span>','',{c:'tot'}]])})+
   act('Draft for review before it is sent. Expected Feb 21.','<button type="button" class="cbn">Send PO</button>')+
   '<div class="two">'+kvc('Vendor',[['Vendor SKUs','From item vendors'],['Terms','Net 60']])+kvc('Ship to',[['Site','Main warehouse'],['Receiving','Awaiting Shipment']])+'</div>';}
 else{setNav({m:'pur',bc:['Purchasing',['Reorder','cb-ro'],'Critical Items'],t:'Critical Items',chip:['c-warn','Tessaro Glass Works'],scr:'Critical items',back:1});h=critical(P);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'cr',target:function(){return $('b-cr');},prompt:'Show the critical items',where:'below',run:function(){S.k=1;render();},
 after:['Below min, 75 days away','3 items from Tessaro Glass Works are below their Min Stock Level. 223 cartons suggested.'],pc:'3 items, 223 cartons'},
{id:'gj',target:function(){return $('l-gj');},prompt:'Open the 1 liter jar',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['The min covers the lead time','50 cartons a month for 75 days is 125, plus 15 safety: 140. Only 18 are free.'],pc:'Min 140, only 18 free'},
{id:'bk',target:function(){return $('l-bk');},prompt:'Go back to the list',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Three items to buy','GJ-1L 122, GJ-2L 55 and GC-4S 46 cartons bring each back to its min.'],pc:'122 + 55 + 46 cartons'},
{id:'all',target:function(){return $('b-all');},prompt:'Select all three',where:'below',run:function(){S.k=4;render();},
 after:['One PO to one vendor','3 items selected, 122 + 55 + 46 = 223 cartons for Tessaro Glass Works.'],pc:'3 selected, 223 cartons'},
{id:'cd',target:function(){return $('b-cd');},prompt:'Create the draft PO',where:'above',run:function(){S.k=5;render();},
 after:['Ordered today, expected Feb 21','PO-5141 is a Draft: 223 cartons, $10,183.40, expected Feb 21.'],pc:'Draft PO, expected Feb 21'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
