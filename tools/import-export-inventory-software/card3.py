"""Import and export card 3: Reorder around a long supplier lead time. The lead time on the item's vendor (75 days) feeds an
app built with Studio: days of cover against the lead time, an order by date, and a min stock level set from sales history
and written to the items. Plan by item then picks the new levels up in Net, inside the app shell.
Start: Inventory, Items, GJ-1L, Accounts tab (Vendors list, Lead time 75 days) with a Reorder timing button for the app.
Walkthrough: Reorder timing (270 / 90 = 3.0 a day, 118 / 3 = 39 days of cover, order by Dec 10 + 39 - 75 days = Nov 4, 36
days late), Apply suggested levels (2) (per day x (75 + 15): GJ-1L 140 to 270, GJ-2L 70 to 135, GC-4S already 90), Update 2
items, Plan by item (GJ-1L Net (118 + 0) - (64 + 270) = -216, GJ-2L -81, GC-4S 50). Sums in numbers_check.py."""
SUMMARY = 'Reorder around a long supplier lead time (days of cover against a 75 day lead time, an order by date, and a min stock level set from sales history and written to the items)'
ARIA = 'Interactive product screen: open the reorder timing app for a vendor with a 75 day lead time, see days of cover and the order by date, apply suggested min stock levels to two items, then see Plan by item flag both for buying'
STEPS = 4
STUDIO = dict(lede='Order by dates are built for your process with Studio, on your Sutton items, vendors and sales. Want it different? Describe the change.',
              examples=['Days of cover column', 'Order by date column', 'Min stock from sales history', 'Lead time by vendor report'],
              built_on='Items, vendors, sales and purchase orders', change='Adds the column, rule or report you describe')
STORY = [('Item', 'inv', 'tab bar button', 'top right'), ('Reorder timing', 'app', 'inline button', 'bottom left'),
         ('Review before update', 'app', 'primary button', 'bottom right'), ('Plan by item', 'ops', 'link', 'center left')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs .grow{flex:1}.otabs .cbn{align-self:center;height:24px;margin-bottom:2px;font-size:9.4px;padding:0 10px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:34px}.tb.lf .row>span:nth-child(n){text-align:left}.red{color:#B91C1C}.tb.rt .row>span:nth-child(n+2){text-align:right}.tb.rt .row>span:nth-child(7){text-align:left;display:flex;align-items:center;gap:6px;overflow:visible}'
 '.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.sn{display:inline-flex;align-self:flex-start;align-items:center;gap:7px;background:#18181B;color:#fff;border-radius:7px;font-size:10px;padding:6px 11px;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.sn svg{flex:none;color:#86EFAC}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.14);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:10px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}.dlg .tb{border:0;border-radius:0}.dlg .tb .ct{display:none}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:28px}.shot.ph .dlg .ft .bt{height:40px;flex:1}.shot.ph .sn{font-size:10.4px}.vl .vr .ch{margin-left:6px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .sn,.pg .dlg,.pg .cbn';
var CK='<svg width="11" height="11" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 5.2l2 2 4-4.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var RT=[['GJ-1L','Glass storage jar, 1 L',270,118,140,64],['GJ-2L','Glass storage jar, 2 L',135,84,70,30],['GC-4S','Glass canister set, 4 piece',90,160,90,20]];
var LEAD=75,SAF=15,MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],VEN='Tessaro Glass Works';
var S,WO={0:[['Item','GJ-1L'],['Tracking','Serialized'],['Stock UoM','ctn'],['Preferred vendor',VEN]],1:[['Vendor',VEN],['Today','Dec 10'],['Lead time','75 days'],['Safety margin','15 days']],2:[['Vendor',VEN],['Items','3'],['Safety margin','15 days'],['Lead time','75 days']],3:[['Vendor',VEN],['Today','Dec 10'],['Updated','2 items'],['Safety margin','15 days']],4:[['Tab','All'],['Sort','Net ascending'],['Items','3'],['Unit','ctn']]};
(function(){for(var q in WO)WO[q]=WO[q].concat([['Location','Main warehouse'],['Buyer','M. Ferreira'],['Unit','ctn'],['Updated','Dec 10, 09:20'],['Warehouse','Main'],['Created by','M. Ferreira']]);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function pd(x){return x[2]/90;}
function cov(x){return Math.floor(x[3]/pd(x));}
function off(x){return cov(x)-LEAD;}
function od(x){var d=new Date(Date.UTC(2026,11,10+off(x)));return MN[d.getUTCMonth()]+' '+d.getUTCDate();}
function sg(x){return Math.round(pd(x)*(LEAD+SAF));}
function mn(x){return S.k>=3?sg(x):x[4];}
function net(x){return (x[3]+0)-(x[5]+mn(x));}
function late(x){return off(x)<0?cs('c-bad',(-off(x))+' days late'):'';}
function otabs(on){return '<div class="otabs">'+['Details','Inventory','Purchasing','Sales','Accounts','History'].map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'<span class="grow"></span><button type="button" class="cbn" id="b-rt">Reorder timing</button></div>';}
function snk(t){return '<div class="sn">'+CK+'<span>'+t+'</span></div>';}
function itemH(P){
 if(P)return vl([['Vendor',VEN],['Lead time','<b>75 days</b>'],['Purchase price','$43.20 per ctn'],['MOQ','100 ctn'],['Preferred','Yes']])+'<button type="button" class="cbn" id="b-rt">Reorder timing</button>'+xw([]);
 return kvc('GJ-1L, Glass storage jar, 1 L',[['In stock','118 ctn'],['Committed','64 ctn'],['Available','54 ctn'],['Preferred vendor',VEN]])+otabs('Accounts')+tbl({t:'Vendors list',cl:'lf',g:'96px 54px 62px 84px 66px 34px 66px 58px 54px',head:['Vendor','SKU','Purchase price','Vendor purchase UoM','Inventory UoM','MOQ','Default order qty','Lead time','Preferred'],rows:[[VEN,mo('TGW-J1L'),mo('$43.20'),mo('ctn'),mo('ctn'),mo('100'),mo('100'),'<span class="mono" id="lt">75 days</span>',cs('c-ok','Yes'),{c:'new'}]]})+
  tbl({t:'Customers list',cl:'lf',g:'1fr 70px 70px 1fr 40px',head:['Customer','Customer SKU','Unit price','Address','MOQ'],rows:[['Larkspur Home Goods',mo('LHG-J1L'),mo('$61.50'),'Portland, OR',mo('24')],['Wren and Willow Kitchen',mo('WWK-1L'),mo('$59.00'),'Boise, ID',mo('12')],['Bellweather Supply',mo('BWS-J1'),mo('$62.40'),'Tacoma, WA',mo('48')],['Alder Row Pantry',mo('ARP-J1L'),mo('$60.25'),'Spokane, WA',mo('24')],['Cobble Lane Market',mo('CLM-1L'),mo('$58.80'),'Eugene, OR',mo('12')]]});}
function appH(P){var u=S.k>=3;
 var rows=RT.map(function(x,i){return [mo(x[0]),mo(LEAD+' days'),mo(x[2]),mo(pd(x).toFixed(1)),mo(x[3]),'<span class="mono" id="cv-'+i+'">'+cov(x)+'</span>','<span class="mono" id="ob-'+i+'">'+od(x)+'</span>'+late(x),'<span class="mono" id="mn-'+i+'">'+mn(x)+'</span>','<span class="mono" id="sg-'+i+'">'+sg(x)+'</span>'];});
 if(P)return (u?snk('2 items updated'):'')+vl(RT.map(function(x,i){return [x[0]+' <span class="mut">'+pd(x).toFixed(1)+' a day</span>','<small>Cover</small> <span id="cv-'+i+'">'+cov(x)+'</span> <small>by</small> <span id="ob-'+i+'">'+od(x)+'</span>'+late(x),off(x)<0?'hot':''];}).concat(RT.map(function(x,i){return ['Min '+x[0],'<span id="mn-'+i+'">'+mn(x)+'</span> <small>suggested</small> <span id="sg-'+i+'">'+sg(x)+'</span>'];}).slice(0,u?2:3)))+(u?'<button type="button" class="cbn" id="b-pi">Plan by item</button>':act('','<button type="button" class="bt pri" id="b-ap">Apply suggested levels (2)</button>'))+xw([]);
 return (u?snk('2 items updated'):'')+'<div class="fs"><span><small>Vendor</small>'+VEN+'</span><span><small>Today</small>Dec 10</span><span><small>Lead time</small>75 days</span><span><small>Safety margin</small>15 days</span></div>'+
  tbl({t:'Reorder timing',sub:'Sold in the last 90 days',cl:'rt',g:'44px 52px 82px 36px 50px 72px 1fr 70px 76px',head:['Item','Lead time','Sold last 90 days','Per day','On hand','Days of cover','Order by','Min stock now','Suggested min'],rows:rows})+
  (u?act('Min stock levels are written to the items. Plan by item now uses them in Net.','<button type="button" class="cbn" id="b-pi">Plan by item</button>','ok'):act('GJ-1L and GJ-2L are below their suggested min stock level.','<button type="button" class="bt" id="b-ap">Apply suggested levels (2)</button>'));}
function revH(P){var ch=RT.filter(function(x){return sg(x)!==x[4];});
 if(P)return vl(ch.map(function(x){return [x[0],'<span id="rv-'+x[0]+'">'+x[4]+' to '+sg(x)+'</span>'];}).concat([['GC-4S','left out'],['Safety margin','15 days']]))+act('','<button type="button" class="bt pri" id="b-up">Update '+ch.length+' items</button>')+xw([]);
 return '<div class="dlg"><div class="ct">Review before update<span class="mut">Safety margin 15 days</span></div>'+tbl({t:'x',cl:'lf',g:'1fr 1fr 1fr',head:['Item','Min stock level now','New min stock level'],rows:ch.map(function(x){return [mo(x[0])+' '+x[1],'<span class="mono">'+x[4]+'</span>','<span class="mono" id="rv-'+x[0]+'">'+sg(x)+'</span>'];}).concat([['GC-4S Glass canister set, 4 piece','<span class="mono">90</span>','left out']])})+'<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-up">Update '+ch.length+' items</button></div></div>';}
function planH(P){var s=RT.slice().sort(function(a,b){return net(a)-net(b);});
 if(P)return vl(s.map(function(x){var n=net(x);return [x[0]+' <span class="mut">'+x[3]+' on hand</span>','<span class="'+(n<0?'red':'')+'" id="nt-'+x[0]+'">Net '+n+'</span>'+(n<0?'<button type="button" class="bt">Buy</button>':'')];}))+xw([]);
 return tbl({t:'Plan by item',sub:'Tab All, Net ascending',g:'1fr 54px 54px 54px 78px 48px 54px',head:['Item','On hand','Open PO','Open SO','Min stock level','Net','Action'],rows:s.map(function(x,i){var n=net(x);return [mo(x[0])+' '+x[1],mo(x[3]),mo('0'),mo(x[5]),'<span class="mono" id="ms-'+x[0]+'">'+mn(x)+'</span>','<span class="mono'+(n<0?' red':'')+'" id="nt-'+x[0]+'">'+n+'</span>',n<0?'<button type="button" class="bt">Buy</button>':'',{c:i?'':'new'}];})});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Items','GJ-1L'],t:'GJ-1L',chip:null,scr:'Item'});h=itemH(P);}
 else if(k===1||k===3){setNav({m:'app',bc:['Apps','Reorder timing'],t:'Reorder timing',chip:['c-info','Built in Studio'],scr:'Reorder timing',back:1});h=appH(P);}
 else if(k===2){setNav({m:'app',bc:['Apps',['Reorder timing','cb-rt'],'Review'],t:'Review before update',chip:['c-info','Built in Studio'],scr:'Review before update',back:1});h=revH(P);}
 else{setNav({m:'ops',bc:['Operations','Planning'],t:'Planning',chip:null,scr:'Plan by item',back:1});h=planH(P);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'rt',target:function(){return $('b-rt');},prompt:'Open Reorder timing',where:function(){return ph()?'above':'end';},run:function(){S.k=1;render();},
 after:['Order by date from the lead time','GJ-1L: 3.0 a day, 39 days of cover against 75 days. Order by Nov 4, 36 days late.'],pc:'GJ-1L: order by Nov 4'},
{id:'ap',target:function(){return $('b-ap');},prompt:'Apply the suggested levels',where:function(){return ph()?'above':'end';},run:function(){S.k=2;render();},
 after:['Cover the lead time plus a safety margin','Per day x (75 + 15): GJ-1L 140 to 270, GJ-2L 70 to 135. GC-4S is already at 90.'],pc:'Min 270 and 135, 15 day margin'},
{id:'up',target:function(){return $('b-up');},prompt:'Update the items',where:'above',run:function(){S.k=3;render();},
 after:['Min stock level written to the items','2 items updated: GJ-1L 270, GJ-2L 135, GC-4S 90.'],pc:'2 items updated'},
{id:'pi',target:function(){return $('b-pi');},prompt:'Open Plan by item',where:function(){return ph()?'above':'end';},run:function(){S.k=4;render();},
 after:['Plan by item now flags both for buying','GJ-1L Net -216 and GJ-2L Net -81 show Buy. GC-4S is at 50.'],pc:'Net -216 and -81, Buy'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
