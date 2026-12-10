"""Industrial supply distributors card 3: Quantity price breaks on a quote that carry to the sales order. An Open quote
has a line with a Price break switch: the item's break table appears on the line, the unit price follows the quantity, and
Convert to Sales Order carries the break price to the new order, inside the app shell.
Start: Sales, Quotes, QT-3318 (Open): 100 x 0.42 = $42.00 and 2,000 x 0.05 = $100.00, $142.00. Walkthrough: Price break on
(100 ea $0.38, 500 ea $0.32, 2,000 ea $0.26; $38.00, quote $138.00), quantity 1,200 ($0.32 = $384.00, quote $484.00),
quantity 2,000 ($0.26 = $520.00, quote $620.00), Convert to Sales Order (QT-3318 Closed Won, SO-30431 Draft), View SO
(SO-30431: 2,000 ea at $0.26 = $520.00, 4,000 units, $620.00). Sums in numbers_check.py."""
SUMMARY = 'Quantity price breaks on a quote that carry to the sales order (the Price break switch fills the unit price from the item\'s break table, and the order keeps it)'
ARIA = 'Interactive product screen: switch on Price break for a hex cap screw line on a quote, raise the quantity to 1,200 and 2,000 and watch the unit price drop, convert the quote to a sales order and view it'
STEPS = 5
STUDIO = dict(lede='A typical quote with quantity breaks, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Break table import from a price file', 'Contract price expiry alert', 'Minimum margin check', 'Quote follow up reminder'],
              built_on='Quotes, items, price breaks and sales orders', change='Adds the field, check or report you describe')
STORY = [('Quote', 'sal', 'switch', 'center left'), ('Quote', 'sal', 'field', 'center'), ('Quote', 'sal', 'field', 'center'),
         ('Quote', 'sal', 'menu item', 'top right'), ('Sales order', 'sal', 'menu item', 'top right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:32px}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.sw{position:relative;width:30px;height:16px;border:0;border-radius:9px;background:#D4D4D8;cursor:pointer;padding:0;transition:background-color .2s;vertical-align:middle}.sw:after{content:"";position:absolute;top:2px;left:2px;width:12px;height:12px;border-radius:50%;background:#fff;transition:transform .2s}.sw.on{background:#18181B}.sw.on:after{transform:translateX(14px)}.sw.fakehover{outline:2px solid #A1A1AA;outline-offset:2px}.sw.st{cursor:default}'
 '.qf{height:24px;min-width:56px;padding:0 9px;border:1px solid #E4E4E7;border-radius:6px;background:#F4F4F5;font:inherit;font-family:var(--mn);font-size:9.8px;color:#52525B;cursor:pointer;text-align:right}.qf:hover,.qf.fakehover{border-color:#A1A1AA;background:#fff}'
 '.brk .row{background:#FAFAFA;min-height:26px;font-size:9.4px;color:#52525B}.tb .row.brk span:first-child{padding-left:14px}.mut2{font-size:8.6px;color:#71717A;display:block;font-family:inherit}'
 '.snk{display:flex;gap:8px;align-items:center;padding:8px 12px;border:1px solid #BBF7D0;border-radius:8px;background:#F0FDF4;font-size:10px;color:#14532D}.snk b{font-weight:600}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:176px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08)}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;width:100%;height:26px;padding:0 8px;border-radius:5px;cursor:pointer}.amn button:hover,.amn button.fakehover{background:#F4F4F5}'
 '.kb{display:grid;grid-template-columns:repeat(3,1fr);background:#F0FDF4;font-family:var(--mn);font-size:10px;text-align:center}.kb span{display:flex;flex-direction:column;padding:4px 2px;line-height:1.35}.kb small{font-size:9px;color:#52525B}.vl .vr .qf{height:32px}.shot.ph .qf{height:36px;min-width:84px}.shot.ph .sw{width:44px;height:24px}.shot.ph .sw:after{width:20px;height:20px}.shot.ph .sw.on:after{transform:translateX(20px)}.shot.ph .snk{padding:3px 10px;font-size:9.4px}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .amn button{height:42px;font-size:11px}'
)

WIN = ''

JS = r'''
var CU='Alder Creek Fabrication';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .amn>*,.pg .snk';
var BK=[[100,3800],[500,16000],[2000,52000]];
var L1=['HCS-38-16-200','Hex cap screw 3/8 in 16 x 2 in grade 5, zinc',42],L2=['WSH-FL-38','Flat washer 3/8 in, zinc',2000,5];
var QS=[100,100,1200,2000,2000,2000];
var S,WO={0:[['Customer',CU],['Price list','None'],['Valid until','Jan 9']],1:[['Break table','3 breaks'],['Customer',CU],['Price list','None']],2:[['Quantity','1,200'],['Customer',CU],['Price list','None']],3:[['Quantity','2,000'],['Customer',CU],['Price list','None']],4:[['Status','Closed Won'],['Customer',CU],['Price list','None']],5:[['Customer',CU],['From quote','QT-3318'],['Status','Draft']]};
(function(){var x=[['Valid until','Jan 9'],['Sales rep','D. Moreno'],['Terms','Net 30'],['Ship from','Main warehouse'],['Unit','ea'],['Updated','Dec 9, 11:20']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function nf(n){return n.toLocaleString('en-US');}
function sw(){return S.k>=1;}
function q1(){return QS[S.k];}
function u1(){var u=L1[2];if(sw()){BK.forEach(function(b){if(b[0]<=q1())u=b[1]/b[0];});}return u;}
function t1(){return q1()*u1();}
function t2(){return L2[2]*L2[3];}
function tot(){return t1()+t2();}
function fs(a){return '<div class="fs">'+a.map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function swb(id,st){return '<button type="button" class="sw'+(sw()?' on':'')+(st?' st':'')+'"'+(id?' id="'+id+'"':'')+' aria-label="Price break" aria-pressed="'+sw()+'"></button>';}
function qfb(id){return '<button type="button" class="qf" id="'+id+'">'+nf(q1())+'</button>';}
function brk(){return BK.map(function(b,i){return '<div class="row brk"><span>Break '+(i+1)+'</span><span></span><span class="mono">'+nf(b[0])+' ea</span><span class="mono">'+cc(b[1]/b[0])+'</span><span class="mono">'+cc(b[1])+'</span></div>';}).join('')+'<div class="row brk"><span><span class="mut">Add / edit breaks</span></span><span></span><span></span><span></span><span></span></div>';}
function kb(){return '<div class="cd kb">'+BK.map(function(b){return '<span><b>'+nf(b[0])+' ea</b>'+cc(b[1]/b[0])+'<small>'+cc(b[1])+'</small></span>';}).join('')+'</div>';}
function hist(){return tbl({t:'History',g:'70px 1fr 90px',rows:[[mo('Dec 6'),'Quote QT-3318 created from the first request',mo('D. Moreno','mut')],[mo('Dec 8'),'Quote sent to '+CU,mo('D. Moreno','mut')],[mo('Dec 9'),'Quantity question: 100, 500 and 2,000 ea',mo('D. Moreno','mut')]]})+'<div class="two">'+kvc('Quote',[['Terms','Net 30'],['Valid until','Jan 9'],['Sales rep','D. Moreno']])+kvc('Shipping',[['Type','Carrier'],['Carrier','Pine Hollow Freight'],['Ship from','Main warehouse']])+'</div>';}
function lines(ed){var k=S.k,o='<div class="cd tb" style="--g:1fr 60px 70px 66px 72px"><div class="ct">Items<span class="mut">No price list</span></div><div class="row h"><span>Item</span><span>Price break</span><span>Qty</span><span>Unit price</span><span>Total</span></div>'+
  '<div class="row"><span>'+mo(L1[0])+' '+L1[1]+'</span><span>'+swb(ed?'b-sw':'',!ed)+'</span><span>'+(ed?qfb('q-f'):'<span class="mono" id="q-1">'+nf(q1())+'</span>')+'</span><span class="mono" id="u-1">'+cc(u1())+'</span><span class="mono" id="a-1">'+cc(t1())+'</span></div>'+(sw()?brk():'')+
  '<div class="row"><span>'+mo(L2[0])+' '+L2[1]+'</span><span>'+swb('',1).replace(' on','').replace('true','false')+'</span><span class="mono" id="q-2">'+nf(L2[2])+'</span><span class="mono">'+cc(L2[3])+'</span><span class="mono" id="a-2">'+cc(t2())+'</span></div>'+
  '<div class="row tot"><span>Total</span><span></span><span class="mono" id="t-u">'+nf(q1()+L2[2])+'</span><span></span><span class="mono" id="t-tot">'+cc(tot())+'</span></div></div>';return o;}
function render(){var P=ph(),h='',k=S.k;
 if(k<5){var cv=k===4;setNav({m:'sal',bc:['Sales',['Quotes','cb-qt'],'QT-3318'],t:'QT-3318',chip:cv?['c-ok','Closed Won']:['c-info','Open'],scr:'Quote',back:1});
  var mn=k===3?'<div class="mw"><div class="amn" role="menu"><button type="button" id="m-cv">Convert to Sales Order</button></div></div>':cv?'<div class="mw"><div class="amn" role="menu"><button type="button" id="m-so">View SO</button></div></div>':'';
  var sn=cv?'<div class="snk"><b>Success</b> This quote was successfully converted to a sales order.</div>':'';
  if(P){h=sn+mn+(cv?'':vl([['HCS-38-16-200 <span class="mut">Price break</span>',swb('b-sw')],[qfb('q-f')+' <span class="mut">ea</span>','<b id="u-1">'+cc(u1())+'</b> <small id="a-1">'+cc(t1())+'</small>']]))+(sw()?kb():'')+vl([['Quote total <span class="mut">washers <span id="a-2">'+cc(t2())+'</span></span>','<b id="t-tot">'+cc(tot())+'</b>','tot']])+(cv?vl([['Sales order','SO-30431 '+cs('c-idle','Draft')]]):'')+xw([]);}
  else h=sn+fs([['Customer',CU],['Price list','None'],['Valid until','Jan 9'],['Sales order',cv?'SO-30431 Draft':'None yet']])+mn+tl([['Quote',cv?'Closed Won':'Open',cv?'ok':''],['Lines','2'],['Units','<span id="t-un">'+nf(q1()+L2[2])+'</span>'],['Total','<span id="t-tt">'+cc(tot())+'</span>']])+lines(k<4)+(k===0?hist():'')+(sw()&&k<4?'<div class="ct" style="font-size:9.4px;color:#71717A;padding:0 2px">Unit price auto-filled from price breaks.</div>':'');}
 else{setNav({m:'sal',bc:['Sales',['Quotes','cb-qt'],'QT-3318','SO-30431'],t:'SO-30431',chip:['c-idle','Draft'],scr:'Sales order',back:1});
  if(P)h=vl([['HCS-38-16-200 <span class="mut">Price break</span>','on'],['<b id="q-1">'+nf(q1())+'</b> <span class="mut">ea</span>','<b id="u-1">'+cc(u1())+'</b> <small id="a-1">'+cc(t1())+'</small>']])+kb()+vl([['Total <span class="mut"><span id="t-u">'+nf(q1()+L2[2])+'</span> units, washers <span id="a-2">'+cc(t2())+'</span></span>','<b id="t-tot">'+cc(tot())+'</b>','tot']])+xw([]);
  else h=fs([['Customer',CU],['From quote','QT-3318'],['Status','Draft'],['Price list','None']])+lines(0).replace('class="ct">Items<span class="mut">No price list</span>','class="ct">Items<span class="mut">From QT-3318</span>');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sw',target:function(){return $('b-sw');},prompt:'Switch on Price break',where:'below',run:function(){S.k=1;render();},
 after:['The item\'s break table appears on the line','100 ea $0.38, 500 ea $0.32, 2,000 ea $0.26. Unit price $0.38, quote $138.00.'],pc:'$0.38, quote $138.00'},
{id:'q1',target:function(){return $('q-f');},prompt:'Raise the quantity',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['More units, a lower price','1,200 ea reaches the 500 break: $0.32 each, $384.00. Quote $484.00.'],pc:'1,200 at $0.32'},
{id:'q2',target:function(){return $('q-f');},prompt:'Raise the quantity again',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The top break applies','2,000 ea reaches the 2,000 break: $0.26 each, $520.00. Quote $620.00.'],pc:'2,000 at $0.26'},
{id:'cv',target:function(){return $('m-cv');},prompt:'Convert to Sales Order',where:function(){return ph()?'below':'above';},run:function(){S.k=4;render();},
 after:['The quote becomes an order','QT-3318 is Closed Won. SO-30431 is a Draft for the same customer.'],pc:'SO-30431 Draft'},
{id:'so',target:function(){return $('m-so');},prompt:'View SO',where:function(){return ph()?'below':'above';},run:function(){S.k=5;render();},
 after:['The break price carries over','SO-30431: 2,000 ea at $0.26 = $520.00. 4,000 units, $620.00.'],pc:'SO-30431, $620.00'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
