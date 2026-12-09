"""Wholesale distributors card 2: Retail and wholesale stock. One pool of stock sells at the counter and to wholesale
customers. Sutton works out Available (in stock minus quarantined and committed) and sends that number to the connected
Shopify store, never below 0. Sutton screens only, the Shopify mark is the product's own icon used as a label.
Start: Sales, Sales orders. Walkthrough: open SO-10531 (30 cs of HP-8 at $36.00 = $1,080.00, Unfulfilled), open HP-8
(150 in stock, 10 quarantined, 20 + 30 = 50 committed, 150 - (10 + 50) = 90 available, 90 sent, was 120), Inventory Items
(HP-8 90, SB-32 56, MF-12 0 sent), open MF-12 (36 - (6 + 40) = -10 available, 0 sent). Sums in numbers_check.py."""
SUMMARY = 'Retail and wholesale stock (a wholesale order commits stock, Sutton works out Available as in stock minus quarantined and committed, and sends that number to the connected Shopify store, never below zero)'
ARIA = 'Interactive product screen: open wholesale order SO-10531, see the available number for hand soap refill drop from 120 to 90 and be sent to the Shopify store, then see an oversold item sent as 0'
STEPS = 4
STUDIO = dict(lede='A typical stock number sent to your store, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Hold back stock for retail', 'Low stock alert', 'Quarantine check on push', 'Oversold items by rep'],
              built_on='Items, locations and sales orders', change='Adds the hold back, alert or report you describe')
STORY = [('Sales order', 'sal', 'row button', 'center right'), ('Item', 'inv', 'link', 'center left'),
         ('Items', 'inv', 'breadcrumb link', 'top left'), ('Item', 'inv', 'link', 'center left')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.shn{display:flex;align-items:center;gap:8px;border:1px dashed #A1A1AA;border-radius:8px;background:#FAFAFA;padding:7px 10px;font-size:10px;color:#3F3F46}.shn svg{flex:none;width:18px;height:18px}.shn b{font-weight:600;color:#18181B}.shn .grow{flex:1}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .shn{padding:8px 10px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .shn,.pg .lk';
var IC=__IC__;
var ST_=[['HP-8','Hand soap refill, 800 ml, case of 12',150,10,20,3600],['SB-32','Spray bottle, 32 oz, case of 24',80,0,24,1850],['MF-12','Microfiber cloth, 12 pack, case',36,6,40,2290]];
var ORD=[['SO-10527','Birchwood Cafe','Dec 8','Fully available'],['SO-10528','Ironbridge Hotel','Dec 8','Fully available'],['SO-10529','Tallow Hill Clinic','Dec 9','Partially available'],['SO-10530','Saltmarsh Bakery','Dec 9','Fully available'],['SO-10531','Pinecrest Senior Living','Dec 10','Fully available'],['SO-10532','Cobalt Bay Hotel','Dec 10','Fully available'],['SO-10533','Fernwood Dental','Dec 11','Partially available'],['SO-10534','Marsh Landing Cafe','Dec 11','Fully available'],['SO-10535','Granite Peak Lodge','Dec 12','Fully available'],['SO-10536','Willow Run Academy','Dec 12','Fully available'],['SO-10537','Oakmont Rehab','Dec 13','Unavailable'],['SO-10538','Lantern Hill Hotel','Dec 13','Fully available'],['SO-10539','Quarry Road Bistro','Dec 14','Fully available'],['SO-10540','Meadowlark School','Dec 14','Partially available'],['SO-10541','Eastgate Surgical','Dec 15','Fully available']];
var D1=[['Carrier','Kettle Ridge Freight'],['Ship from','Retail store'],['Sales rep','R. Delgado'],['Price list','Facilities A'],['Payment terms','Net 30'],['Entered by','M. Ortiz'],['Shipping terms','Prepaid'],['Order type','Wholesale'],['Currency','USD'],['Tax','Exempt'],['Customer PO #','PCS-1182'],['Entered','Dec 9'],['Ship by','Dec 10']],D2=[['Item type','Product'],['Tracking','Lot'],['Stock UoM','cs'],['Vendor','Tallis Works Janitorial'],['Category','Janitorial'],['Location','Retail store'],['Status','Active'],['Shopify location','Storefront'],['Sales UoM','cs'],['Barcode','Case label']],WO={0:D1,1:D1,2:D2,3:D2,4:D2},NEWQ=30,S;
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function av(t){return cs(t==='Fully available'?'c-ok':t==='Unavailable'?'c-bad':'c-warn',t);}
function cm(i){return ST_[i][4]+(S.k>=2&&i===0?NEWQ:0);}
function avl(i){return ST_[i][2]-ST_[i][3]-cm(i);}
function psh(i){return Math.max(0,avl(i));}
function shn(i,id){return '<div class="shn">'+IC+'<span class="grow">Sent to Shopify, location Storefront</span><b class="mono" id="'+id+'">'+psh(i)+' cs</b></div>';}
function tabs(){return '<div class="otabs">'+['Unfulfilled','Partially Fulfilled','Fulfilled'].map(function(t,i){return '<span'+(i?'':' class="on"')+'>'+t+'</span>';}).join('')+'</div>';}
function fs(){return '<div class="fs">'+[['Customer','Pinecrest Senior Living'],['Ship from','Retail store'],['Ship by','Dec 10'],['Price list','Facilities A']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'sal',bc:['Sales','Sales orders'],t:'Sales orders',chip:null,scr:'Sales orders'});
  if(P)h=vl(ORD.slice(0,6).map(function(o){var me=o[0]==='SO-10531';return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',cs('c-info','Unfulfilled')+(me?'<button type="button" class="bt" id="o-31">Open</button>':'')];}))+xw([]);
  else h='<div class="cd tb" style="--g:70px 1fr 90px 104px 60px 48px">'+tabs()+'<div class="row h"><span>Order #</span><span>Customer</span><span>Order status</span><span>Item availability</span><span>Ship by</span><span></span></div>'+
   ORD.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+cs('c-info','Unfulfilled')+'</span><span>'+av(o[3])+'</span><span>'+mo(o[2])+'</span><span><button type="button" class="bt"'+(o[0]==='SO-10531'?' id="o-31"':'')+'>Open</button></span></div>';}).join('')+
   '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+ORD.length+' of '+ORD.length+'</span></div></div>';}
 else if(k===1){setNav({m:'sal',bc:['Sales',['Sales orders','cb-or'],'Sales order SO-10531'],t:'Sales order SO-10531',chip:['c-info','Unfulfilled'],scr:'Sales order',back:1});
  var lt=NEWQ*ST_[0][5];
  if(P)h=vl([['<button type="button" class="lk" id="l-it">HP-8</button>','<span id="q-0">'+NEWQ+' cs</span> <small>'+cc(ST_[0][5])+'</small>'],['Total','<b id="t-tot">'+cc(lt)+'</b>','tot']])+xw([]);
  else h=fs()+tbl({t:'Items',sub:'Price list Facilities A',g:'1fr 62px 72px 84px',head:['Item','Quantity','Unit price','Total'],rows:[['<button type="button" class="lk" id="l-it">HP-8</button> '+ST_[0][1],'<span class="mono" id="q-0">'+NEWQ+' cs</span>',mo(cc(ST_[0][5])),mo(cc(lt)),{c:'new'}],['Total','<span class="mono">'+NEWQ+' cs</span>','','<span class="mono" id="t-tot">'+cc(lt)+'</span>',{c:'tot'}]]})+
   act('Unfulfilled. 30 cs of HP-8 are committed to this order from the Retail store location.','');}
 else if(k===2||k===4){var i=k===2?0:2,a=avl(i),fm=ST_[i][2]+' - ('+ST_[i][3]+' + '+cm(i)+') = '+a;
  setNav({m:'inv',bc:['Inventory',['Items','cb-it'],ST_[i][0]],t:ST_[i][0],chip:null,scr:'Item',back:1});
  var rw=[['In stock','<span id="i-s">'+ST_[i][2]+' cs</span>'],['Quarantined','<span id="i-q">'+ST_[i][3]+' cs</span>'],['Committed','<span id="i-c">'+cm(i)+' cs</span>'],['Available','<b id="i-a" class="'+(a<0?'red':'')+'">'+a+' cs</b>']];
  if(P)h=vl(rw.map(function(r,j){return j===3?[r[0],r[1],'tot']:r;}))+shn(i,'p-v')+xw([]);
  else h=kvc(ST_[i][0]+', '+ST_[i][1],rw)+'<div class="cd act"><span class="tx">Available = in stock - (quarantined + committed): <b class="mono" id="i-f">'+fm+'</b>'+(a<0?'. A negative number is never sent.':'')+'</span></div>'+shn(i,'p-v');}
 else{setNav({m:'inv',bc:['Inventory','Items'],t:'Items',chip:null,scr:'Items'});
  if(P)h=vl(ST_.map(function(x,i){return ['<button type="button" class="lk"'+(i===2?' id="l-mf"':'')+'>'+x[0]+'</button>','<span id="a-'+i+'" class="'+(avl(i)<0?'red':'')+'">'+avl(i)+'</span> <small>sent <b id="s-'+i+'">'+psh(i)+'</b></small>',avl(i)<0?'hot':''];}))+xw([]);
  else h='<div class="cd tb" style="--g:56px 1fr 56px 84px 74px 66px 50px"><div class="ct">Items<span class="mut">Retail store location</span></div><div class="row h"><span>SKU</span><span>Item</span><span>In stock</span><span>Quarantined</span><span>Committed</span><span>Available</span><span>Sent</span></div>'+
   ST_.map(function(x,i){return '<div class="row'+(i===0?' new':avl(i)<0?' hot':'')+'"><span><button type="button" class="lk"'+(i===2?' id="l-mf"':'')+'>'+x[0]+'</button></span><span>'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono">'+x[3]+'</span><span class="mono" id="c-'+i+'">'+cm(i)+'</span><span class="mono" id="a-'+i+'">'+avl(i)+'</span><span class="mono" id="s-'+i+'">'+psh(i)+'</span></div>';}).join('')+'</div>'+
   '<div class="shn">'+IC+'<span class="grow">The Sent column is the number that goes to the Shopify store, location Storefront. A negative Available goes as 0.</span></div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('o-31');},prompt:'Open the wholesale order',where:function(){return ph()?'above':'below';},run:function(){S.k=1;render();},
 after:['A wholesale order for 30 cases','SO-10531: HP-8 hand soap refill, 30 cs at $36.00 = $1,080.00, shipping from the Retail store.'],pc:'30 cs of HP-8, $1,080.00'},
{id:'it',target:function(){return $('l-it');},prompt:'Open the item',where:'right',run:function(){S.k=2;render();},
 after:['The order took 30 cases','Committed went 20 to 50, so Available is 150 - (10 + 50) = 90. Sent to Shopify: 90, was 120.'],pc:'Available 90, sent 90'},
{id:'items',target:function(){return ph()?$('bk'):$('cb-it');},prompt:'Back to the items',where:'below',run:function(){S.k=3;render();},
 after:['Every item, same rule','HP-8 90, SB-32 56, MF-12 0. Each Sent number is what the store receives.'],pc:'Sent: 90, 56, 0'},
{id:'mf',target:function(){return $('l-mf');},prompt:'Open the oversold item',where:'right',run:function(){S.k=4;render();},
 after:['Oversold never goes negative','MF-12: 36 - (6 + 40) = -10 available. The store gets 0.'],pc:'-10 available, sent 0'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
import json as _j
JS = JS.replace('__IC__', _j.dumps('''<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none">
  <rect x="3" y="5" width="14" height="12" rx="2" fill="#95BF47"/>
  <path d="M7 7V5.8C7 4.25 8.23 3 9.75 3h.5C11.77 3 13 4.25 13 5.8V7" stroke="#5E8E3E" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M8.2 12.8c.55.45 1.26.7 2.05.7 1.5 0 2.55-.86 2.55-2.06 0-1.02-.63-1.58-1.78-1.98-.78-.27-1-.42-1-.7 0-.24.2-.45.74-.45.52 0 1 .14 1.45.39l.42-1.28c-.48-.27-1.14-.43-1.82-.43-1.45 0-2.45.84-2.45 2 0 .97.73 1.58 1.85 1.95.73.25.92.42.92.73 0 .34-.29.52-.82.52-.56 0-1.2-.18-1.69-.48l-.42 1.29Z" fill="white"/>
</svg>
'''))
