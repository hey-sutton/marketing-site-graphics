"""3PL card 4 (page slot 4): Online store orders come in as sales orders. A client's online store is connected; Refresh
brings its new orders into the Orders list as Unfulfilled sales orders, one is opened, its stock is checked line by line
and down to one item, and the order is ready to pick, inside the app shell.
Start: Sales, Orders, Unfulfilled tab (5). Walkthrough: Refresh (3 new store orders, 4 + 3 + 2 = 9 units, Unfulfilled
5 + 3 = 8), Open SO-20431 (2 + 1 + 1 = 4 units, every line In Stock), Stock tab (Available and bin per line), OG-BLK-1
(On Hand 14, on open orders 1 + 2 = 3, Available 11), back to SO-20431 (ready to pick). Sums in numbers_check.py."""
SUMMARY = 'Online store orders come in as sales orders (new store orders brought in with Refresh, one opened, its stock checked line by line and down to one item, and the order ready to pick)'
ARIA = 'Interactive product screen: refresh the orders list to bring in new online store orders, open SO-20431, check its stock, open one item, then go back to the order, ready to pick'
STEPS = 5
STUDIO = dict(lede='A typical online store order flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['New store order alert', 'Order hold rule', 'Ship By from store', 'Store order digest'],
              built_on='Sales orders, items and stock', change='Adds the alert, rule or view you describe')
STORY = [('Orders', 'sal', 'header button', 'top right'), ('Orders', 'sal', 'row button', 'center right'),
         ('Sales order', 'sal', 'tab', 'top left'), ('Order stock', 'sal', 'inline link', 'center left'),
         ('Item', 'inv', 'back link', 'top left')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lft .row>span:nth-child(3){text-align:left}'
 '.fs{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px solid #E4E4E7;border-radius:8px;background:#fff}.fs>div{padding:6px 10px;display:flex;flex-direction:column;gap:1px;min-width:0;border-left:1px solid #F0F0F1}.fs>div:first-child{border-left:0}'
 '.fs small{font-size:8.8px;color:#71717A}.fs span{font-size:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.pa .cbn{height:28px}.ilk{border:0;background:none;padding:0;font:inherit;font-family:var(--mn);font-size:9.8px;color:#1E3A8A;text-decoration:underline;cursor:pointer}.ilk:hover,.ilk.fakehover{color:#18181B}'
 '.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.vl .vr .ilk{font-size:10.4px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .fs';
var OLD=[['SO-20411','Quillbrook Home Goods','Sutton','Dec 5',48,'Short'],['SO-20418','Brindlefen Pet Supply','Sutton','Dec 9',66,'In Stock'],['SO-20420','Larkmoor Naturals','Sutton','Dec 9',120,'In Stock'],['SO-20423','Saltmarsh Trail Gear','Sutton','Dec 10',18,'No Stock'],['SO-20425','Ottergate Baby Co','Sutton','Dec 11',36,'In Stock']];
var NEW=[['SO-20431','D. Whitcomb','Shopify','Dec 10',4,'In Stock'],['SO-20432','P. Nakamura','Shopify','Dec 10',3,'In Stock'],['SO-20433','L. Ferreira','Shopify','Dec 10',2,'In Stock']];
var LN4=[['OG-SWD-2','Muslin swaddle, 2 pack',2,46,'D-02-1'],['OG-BLK-1','Knit baby blanket',1,11,'D-04-3'],['OG-BIB-6','Cotton bibs, 6 pack',1,30,'D-03-2']];
var BLK={oh:14,open:[['SO-20431',1],['SO-20433',2]]};
var S,WO={0:[['Unfulfilled','5'],['Store','Ottergate Baby Co'],['Last refresh','Dec 8, 08:30'],['Overdue','SO-20411']],
 1:[['New from store','3'],['Store','Ottergate Baby Co'],['Last refresh','Dec 8, 09:40'],['Overdue','SO-20411']],
 2:[['Customer','D. Whitcomb'],['Ship To','Asheville NC'],['Source','Shopify'],['Ship By','Dec 10'],['Progress','Not Started']],
 3:[['Customer','D. Whitcomb'],['Source','Shopify'],['Ship By','Dec 10'],['Progress','Not Started'],['Ship To','Asheville NC'],['Lines','3'],['Units','4']],
 4:[['Bin','D-04-3'],['Label','L-50951'],['Category','Blankets'],['Stock UoM','ea'],['Incoming','24 on PO-4133'],['SO-20431','1 ea'],['SO-20433','2 ea'],['Type','Standard']],
 5:[['Customer','D. Whitcomb'],['Ship To','Asheville NC'],['Source','Shopify'],['Ship By','Dec 10'],['Lines','3']]};
(function(){var x=[['Warehouse','Building A'],['Units','ea'],['Updated','Dec 8, 09:40']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function stock(t){return cs(t==='In Stock'?'c-ok':t==='Short'?'c-warn':'c-bad',t);}
function nu(){return NEW.reduce(function(a,x){return a+x[4];},0);}
function su(){return LN4.reduce(function(a,x){return a+x[2];},0);}
function bo(){return BLK.open.reduce(function(a,x){return a+x[1];},0);}
function rows(){return (S.k>0?NEW:[]).concat(OLD);}
function facts(){return '<div class="fs"><div><small>Customer</small><span>D. Whitcomb</span></div><div><small>Ship To</small><span>Asheville NC</span></div><div><small>Source</small><span>Shopify</span></div><div><small>Ship By</small><span class="mono">Dec 10</span></div></div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<2){var rf='<button type="button" class="cbn" id="b-rf">Refresh</button>',n=k?OLD.length+NEW.length:OLD.length;
  setNav({m:'sal',bc:['Sales','Orders'],t:'Orders',chip:['c-info',n+' unfulfilled'],scr:'Orders',pa:rf});
  if(P)h=g2([['Unfulfilled','<span id="uf-p">'+n+'</span>'],['New from store','<span id="nw-n">'+(k?NEW.length:0)+'</span>',k?'hl':'']])+vl(rows().slice(0,4).map(function(x,i){return [x[0]+' <span class="mut">'+x[1]+'</span>',k&&i===0?'<button type="button" class="bt" id="b-op">Open</button>':(x[2]==='Shopify'?'Shopify, ':'')+x[4]+' ea',k&&x[2]==='Shopify'?'ok':''];}))+xw([]);
  else h=tl([['Unfulfilled','<span id="uf-p">'+n+'</span>'],['New from store','<span id="nw-n">'+(k?NEW.length:0)+'</span>',k?'hl':''],['Store units','<span id="nw-u">'+(k?nu():0)+'</span>'],['Partially Fulfilled','0']])+seg([['Unfulfilled'],['Partially Fulfilled'],['Fulfilled']],0)+
   tbl({t:'Unfulfilled',sub:k?'3 new from the Ottergate Baby Co online store':'Last refresh 08:30',g:'62px 1fr 62px 46px 36px 62px 46px',head:['Order','Customer','Source','Ship By','Units','Stock',''],rows:rows().map(function(x,i){var nw=x[2]==='Shopify';return [mo(x[0]),x[1],nw?cs('c-info','Shopify'):'<span class="mut">Sutton</span>','<span class="mono'+(x[0]==='SO-20411'?' red':'')+'">'+x[3]+'</span>',mo(x[4]),stock(x[5]),'<button type="button" class="bt"'+(nw&&i===0?' id="b-op"':'')+'>Open</button>',{c:nw?'new':''}];})}).replace('cd tb','cd tb lft')+
   '<div class="two">'+kvc('Online store',[['Store','Ottergate Baby Co'],['Connected','Shopify'],['Orders arrive as','Unfulfilled']])+kvc('Today',[['Ship By today','0'],['Overdue','SO-20411']])+'</div>'+(k?'':tbl({t:'Fulfilled today',g:'62px 1fr 62px 46px',head:['Order','Customer','Source','Units'],rows:[['SO-20407','Pebblefern Kids','Sutton','24'],['SO-20409','Cobble Ridge Outfitters','Sutton','12']].map(function(x){return [mo(x[0]),x[1],'<span class="mut">'+x[2]+'</span>',mo(x[3])];})}).replace('cd tb','cd tb lft'));}
 else if(k===2||k===3||k===5){var st=k===3;setNav({m:'sal',bc:['Sales',['Orders','cb-o'],'SO-20431'].concat(st?['Stock']:[]),t:'SO-20431',chip:['c-idle','Unfulfilled'],scr:st?'Order stock':'Sales order',back:1});
  var tabs=seg([['Lines'],['Stock','t-st']],st?1:0);
  if(P){h=tabs+(st?vl(LN4.map(function(x){return [x[0]==='OG-BLK-1'?'<button type="button" class="ilk" id="l-blk">OG-BLK-1</button>':x[0],'<span id="av-'+x[0]+'">'+x[3]+'</span> avail, '+x[4]];})):vl(LN4.map(function(x){return [x[0]+' <span class="mut">'+x[1]+'</span>',x[2]+' ea'];}).concat([['Units','<b id="so-u">'+su()+'</b>','tot']])))+(k===5?act('All 3 lines In Stock. Ready to pick.','','ok'):'')+xw([]);}
  else{h=facts()+tabs;
   if(st)h+=tbl({t:'Stock for this order',sub:'Available now, by bin',g:'74px 1fr 50px 60px 56px 70px',head:['SKU','Item','Qty','Available','Bin','Stock'],rows:LN4.map(function(x){return [x[0]==='OG-BLK-1'?'<button type="button" class="ilk" id="l-blk">OG-BLK-1</button>':mo(x[0]),x[1],mo(x[2]),'<span class="mono" id="av-'+x[0]+'">'+x[3]+'</span>',mo(x[4]),stock('In Stock')];})});
   else h+=tbl({t:'Lines',sub:'From the online store order',g:'74px 1fr 50px 70px',head:['SKU','Item','Qty','Stock'],rows:LN4.map(function(x){return [mo(x[0]),x[1],mo(x[2]),stock('In Stock'),{c:k===5?'ok':''}];}).concat([['Units','','<span class="mono" id="so-u">'+su()+'</span>','',{c:'tot'}]])});
   h+=(k===5?act('All 3 lines are In Stock and nothing is picked yet. SO-20431 is ready to pick.','','ok'):'')+
    '<div class="two">'+kvc('Order',[['Status','Unfulfilled'],['Progress','Not Started'],['Ordered','Dec 8, 09:12']])+kvc('Ship',[['Ship From','Building A'],['Ship By','Dec 10'],['Lines','3']])+'</div>';}}
 else{setNav({m:'inv',bc:['Inventory',['Items','cb-b'],'OG-BLK-1'],t:'OG-BLK-1',chip:['c-ok','In Stock'],scr:'Item',back:1,pa:P?'':'<button type="button" class="cbn" id="b-bk">Back to SO-20431</button>'});
  var bk='<button type="button" class="cbn" id="b-bk">Back to SO-20431</button>';
  var tt=[['On Hand','<span id="it-oh">'+BLK.oh+'</span>'],['On open orders','<span id="it-op">'+bo()+'</span>'],['Available','<span id="it-av">'+(BLK.oh-bo())+'</span>','ok'],['Incoming','24']];
  if(P)h=bk+g2(tt.slice(0,3).concat([['Bin','D-04-3']]))+xw([]);
  else h=tl(tt)+tbl({t:'Open orders',sub:'Knit baby blanket',g:'74px 1fr 62px 50px',head:['Order','Customer','Source','Qty'],rows:BLK.open.map(function(x){return [mo(x[0]),x[0]==='SO-20431'?'D. Whitcomb':'L. Ferreira',cs('c-info','Shopify'),mo(x[1])];}).concat([['Total','','',mo(bo()),{c:'tot'}]])}).replace('cd tb','cd tb lft')+
   '<div class="two">'+kvc('Stock by bin',[['D-04-3','14 ea'],['Label','L-50951']])+kvc('Item',[['Type','Standard'],['Stock UoM','ea'],['Incoming','24 on PO-4133']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rf',target:function(){return $('b-rf');},prompt:'Refresh the orders',where:'below',run:function(){S.k=1;render();},
 after:['Store orders arrive as sales orders','3 new orders from the client\'s online store: 4 + 3 + 2 = 9 units. 8 orders are Unfulfilled.'],pc:'3 store orders in'},
{id:'op',target:function(){return $('b-op');},prompt:'Open SO-20431',where:'below',run:function(){S.k=2;render();},
 after:['A shopper\'s order, line by line','SO-20431 from the online store: 2 + 1 + 1 = 4 units, every line In Stock.'],pc:'SO-20431, 4 units'},
{id:'st',target:function(){return $('t-st');},prompt:'Check the stock',where:'below',run:function(){S.k=3;render();},
 after:['Every line is in stock','Available now: 46, 11 and 30, each in its own bin.'],pc:'Every line covered'},
{id:'blk',target:function(){return $('l-blk');},prompt:'Open the blanket',where:function(){return ph()?'below':'below';},run:function(){S.k=4;render();},
 after:['Open orders count against stock','OG-BLK-1: 14 on hand, 1 + 2 = 3 on open orders, 11 available.'],pc:'11 available'},
{id:'bk',target:function(){return $('b-bk');},prompt:'Back to the order',where:'below',run:function(){S.k=5;render();},
 after:['Ready to pick','SO-20431 is Unfulfilled with all 3 lines In Stock and nothing picked yet.'],pc:'SO-20431 ready to pick'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
