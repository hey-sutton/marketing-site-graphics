"""3PL card 4: Bill each client every month for storage, receiving and handling. A Studio build on Sutton data (price
lists with service items, sales orders): the client's rates are a price list of service items with a discount, a month end
screen counts the month for every client, Create billing orders makes one Draft sales order per Ready client, and the order
shows the month as service lines. It stops at the draft: no invoice, no payment.
Start: Sales, Price lists (three client lists and others). Walkthrough: Alder Finch rates (10% off: 0.50 x 0.90 = 0.45,
10.00 x 0.90 = 9.00, 0.40 x 0.90 = 0.36, 5.00 x 0.90 = 4.50), Month end billing in the app nav (November counts per client:
540, 14, 620, 22), Create billing orders (2) (SO-9240 and SO-9241 as Draft, Bramblewick stays Needs Review), SO-9240
(540 x $0.45 = $243.00, 14 x $9.00 = $126.00, 620 x $0.36 = $223.20, 22 x $4.50 = $99.00, total $691.20). On desktop the
module nav is shown on this card, because the plan's second click is in the app nav. Sums in numbers_check.py."""
SUMMARY = 'Bill each client every month for storage, receiving and handling (a client price list of service items, the month counted for every client, one Draft billing order per Ready client, the month on one sales order)'
ARIA = 'Interactive product screen: open the client price list, open the month end billing screen, create billing orders for the clients that are ready, then open the draft sales order with its service lines'
STEPS = 4
STUDIO = dict(lede='A typical month end billing flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Storage position day count', 'Rate by client', 'Month end review list', 'Billing order builder'],
              built_on='Price lists, service items and sales orders', change='Adds the count, rate or list you describe')
STORY = [('Price list', 'sal', 'row link', 'center left'), ('Month end billing', 'app', 'nav item', 'left'),
         ('Month end billing', 'app', 'primary button', 'bottom right'), ('Sales order', 'sal', 'row link', 'center right')]

CSS = (
 '.shot:not(.ph) .app>.rail{display:flex!important}.shot:not(.ph) .app{grid-template-columns:120px 1fr!important}'
 '.tb .row{min-height:30px}.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lt .row>span:nth-child(-n+2){text-align:left}.bo .row>span:nth-child(2){text-align:right}.bo .row>span:nth-child(n+6){text-align:left}.bo .row.h{white-space:normal;line-height:1.15;min-height:30px}'
 '.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.sv{display:inline-block;margin-left:6px;padding:1px 5px;border-radius:4px;background:#EEF2FF;color:#3730A3;font-size:8.6px;font-weight:500}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act{flex-wrap:wrap}.shot.ph .act .tx{flex:1 1 100%}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.vl .vr .sv{display:none}'
)

WIN = ''
KEEP_NAV = True   # the desktop module nav stays on this card: the second click is the Month end billing item in the app nav

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg';
var PL=[['Alder Finch rates',4,1],['Tidewell rates',4,1],['Bramblewick rates',4,1],['Default rates',4,0],['Pick and pack rates',6,0],['Pallet only rates',3,0],['Kitting rates',5,0],['Overflow rates',3,0],['Peak season rates',4,0],['Pilot client rates',4,0],['Spring promo rates',4,0],['Legacy rates',2,0],['Storage only rates',3,0],['Handling only rates',3,0],['Trial rates',4,0],['Weekend rates',4,0]];
var RT=[['Storage per pallet position day',50,'Storage'],['Receiving per pallet',1000,'Receiving'],['Order line handling',40,'Handling'],['Outbound pallet',500,'Outbound']];
var CL=[['Alder Finch Tea',18,14,620,22,'R'],['Tidewell Goods',12,9,410,15,'R'],['Bramblewick Pet Supply',26,20,1150,31,'N']];
var DISC=10,DAYS=30,ORD=['SO-9240','SO-9241'];
var S,WO={0:[['Price lists','16']],1:[['Customers','1']],2:[['Month','November'],['Clients','3']],3:[['Draft orders','2'],['Month','November']],4:[['Status','Draft'],['Customer','Alder Finch Tea']]};
(function(){var x=[['Site','Kestrel Point DC'],['Days counted','30'],['Position unit','Pallet'],['Service items','4'],['Discount','10%'],['Currency','USD'],['Updated','Dec 1, 08:10'],['Billing day','1st'],['Prepared by','K. Larsen'],['Price lists','16']];for(var q in WO)WO[q]=WO[q].concat(x.filter(function(r){return !WO[q].some(function(w){return w[0]===r[0];});}));})();
function up(r){return r*(100-DISC)/100;}
function pd(c){return c[1]*DAYS;}
function qty(c){return [pd(c),c[2],c[3],c[4]];}
function fmn(x){return x.toLocaleString('en-US');}
function tot(){var q=qty(CL[0]);return RT.reduce(function(a,r,i){return a+q[i]*up(r[1]);},0);}
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function stc(c,k){return k>=3&&c[5]==='R'?cs('c-idle','Draft'):(c[5]==='R'?cs('c-ok','Ready'):cs('c-warn','Needs Review'));}
function plTbl(){return '<div class="cd tb lt" style="--g:1fr 70px 80px 90px"><div class="row h"><span>Name</span><span>Status</span><span>Item count</span><span>Customer count</span></div>'+PL.map(function(p,i){return '<div class="row"><span>'+(i?p[0]:'<button type="button" class="lk" id="b-pl">'+p[0]+'</button>')+'</span><span>'+cs('c-ok','Active')+'</span><span class="mono">'+p[1]+'</span><span class="mono">'+p[2]+'</span></div>';}).join('')+'</div>';}
function rateTbl(){return tbl({t:'Items',sub:'Adjust all: Discount '+DISC+'%',g:'1fr 96px 96px',head:['Item','Default price','Updated price'],rows:RT.map(function(r,i){return [r[0]+'<span class="sv">Service item</span>','<span class="mono" id="d-'+i+'">'+cc(r[1])+'</span>','<span class="mono" id="u-'+i+'">'+cc(up(r[1]))+'</span>',{c:'new'}];})});}
function mTbl(k){var o=k>=3;return '<div class="cd tb bo" style="--g:'+(o?'134px 50px 62px 46px 62px 88px 1fr':'134px 54px 74px 52px 74px 1fr')+'"><div class="row h"><span>Client</span><span>Position days</span><span>Receiving pallets</span><span>Order lines</span><span>Outbound pallets</span><span>Status</span>'+(o?'<span>Billing order</span>':'')+'</div>'+
 CL.map(function(c,i){return '<div class="row'+(o&&c[5]==='R'?' new':'')+'"><span>'+c[0]+'</span><span class="mono" id="pd-'+i+'">'+fmn(pd(c))+'</span><span class="mono">'+fmn(c[2])+'</span><span class="mono">'+fmn(c[3])+'</span><span class="mono">'+fmn(c[4])+'</span><span>'+stc(c,k)+'</span>'+(o?'<span>'+(c[5]==='R'?'<button type="button" class="lk mono" '+(i?'':'id="l-so"')+'>'+ORD[i]+'</button>':'')+'</span>':'')+'</div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Price lists'],t:'Price lists',chip:null,scr:'Price lists'});
  if(P)h=vl(PL.slice(0,4).map(function(p,i){return [p[0],cs('c-ok','Active'),'','',i?'':'b-pl'];}))+xw([]);
  else h=plTbl();}
 else if(k===1){setNav({m:'sal',bc:['Sales',['Price lists','cb-pl'],'Alder Finch rates'],t:'Alder Finch rates',chip:['c-ok','Active'],scr:'Price list',back:1});
  if(P)h=vl([['Adjust all','Discount '+DISC+'%']].concat(RT.map(function(r,i){return [r[0],'<span id="d-'+i+'">'+cc(r[1])+'</span> to <b id="u-'+i+'">'+cc(up(r[1]))+'</b>'];})))+vl([['Month end billing <span class="mut">Studio app</span>','','','','b-app']])+xw([]);
  else h=seg([['Items'],['Customers']],0)+rateTbl()+'<div class="two">'+kvc('Customers',[['Customer','Alder Finch Tea'],['Customer count','1']])+kvc('Adjust all',[['Discount',DISC+'%'],['Items','4']])+'</div>';}
 else if(k===2||k===3){var o=k===3;setNav({m:'app',bc:['Month end billing'],t:'Month end billing',chip:['c-info','Studio'],scr:'Month end billing',back:P?1:0});
  var bt='<button type="button" class="bt pri" id="b-create">Create billing orders (<span id="cb-n">'+CL.filter(function(c){return c[5]==='R';}).length+'</span>)</button>';
  if(P)h=(o?act('<b id="sn">2</b> billing orders created as Draft','','ok'):'')+vl(CL.map(function(c,i){return [c[0].split(' ')[0]+' <span class="mut"><span id="pd-'+i+'">'+fmn(pd(c))+'</span> days</span>',o&&c[5]==='R'?'<button type="button" class="lk mono" '+(i?'':'id="l-so"')+'>'+ORD[i]+'</button>':stc(c,k)];}))+(o?'':act('',bt))+xw([]);
  else h=(o?act('<b id="sn">2</b> billing orders created as Draft','','ok'):'')+'<div class="fs"><span><small>Month</small>November</span><span><small>Days counted</small>'+DAYS+'</span><span><small>Clients</small>3</span></div>'+mTbl(k)+
   act(o?'Alder Finch Tea and Tidewell Goods are billed as Draft. Bramblewick Pet Supply stays in Needs Review.':'Ready clients get a Draft sales order. Needs Review clients stay open until they are checked.',o?'':bt);}
 else{setNav({m:'sal',bc:['Sales',['Sales orders','cb-so'],'Sales order '+ORD[0]],t:'Sales order '+ORD[0],chip:['c-idle','Draft'],scr:'Sales order',back:1});
  var q=qty(CL[0]);
  if(P)h=vl(RT.map(function(r,i){return [r[2]+' <span class="mut">'+fmn(q[i])+' x '+cc(up(r[1]))+'</span>','<span id="l-'+i+'">'+cc(q[i]*up(r[1]))+'</span>'];}).concat([['Total','<b id="t-tot">'+cc(tot())+'</b>','tot']]))+xw([]);
  else h='<div class="fs"><span><small>Customer</small>Alder Finch Tea</span><span><small>Price list</small>Alder Finch rates</span><span><small>Ship from</small>Kestrel Point DC</span></div>'+
   tbl({t:'Items',sub:'Price list Alder Finch rates',g:'1fr 54px 74px 84px',head:['Item','Quantity','Unit price','Total'],rows:RT.map(function(r,i){return [r[0]+'<span class="sv">Service item</span>','<span class="mono" id="q-'+i+'">'+fmn(q[i])+'</span>',mo(cc(up(r[1]))),'<span class="mono" id="l-'+i+'">'+cc(q[i]*up(r[1]))+'</span>'];}).concat([['Total','','','<span class="mono" id="t-tot">'+cc(tot())+'</span>',{c:'tot'}]])})+
   '<div class="two">'+kvc('Order',[['Status','Draft'],['Customer','Alder Finch Tea']])+kvc('Pricing',[['Price list','Alder Finch rates'],['Discount',DISC+'%']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'pl',target:function(){return $('b-pl');},prompt:'Open the client\'s rates',where:function(){return ph()?'above':'right';},run:function(){S.k=1;render();},
 after:['The client\'s rates, set once','Alder Finch rates: 10% off four service items, storage $0.45 a position day.'],pc:'10% off four service items'},
{id:'app',target:function(){return ph()?$('b-app'):$('nv-app');},prompt:'Open Month end billing',where:function(){return ph()?'above':'right';},run:function(){S.k=2;render();},
 after:['The month, counted for every client','November: 3 clients counted, 2 Ready, Bramblewick Pet Supply needs review.'],pc:'3 clients counted, 2 Ready'},
{id:'create',target:function(){return $('b-create');},prompt:'Create the billing orders',where:'above',run:function(){S.k=3;render();},
 after:['One order per client, ready to check','2 billing orders created as Draft: SO-9240 and SO-9241.'],pc:'2 Draft orders, 1 to review'},
{id:'so',target:function(){return $('l-so');},prompt:'Open the order',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['The month on one order','SO-9240: $243.00 + $126.00 + $223.20 + $99.00 = $691.20.'],pc:'SO-9240, $691.20'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
