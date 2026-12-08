"""Cold storage card 4: Pick oldest first and ship pallets with a bill of lading. The shipments list, one order with its
pick prefilled oldest lot first (one line takes two lots), the picks posted, two pallets packed with their lots, and
the bill of lading on the shipment, inside the app shell.
Start: Shipments, To Fulfill tab. Walkthrough: Fulfill SO-5531 (60 + 50 + 40 = 150 cs, 4 picks prefilled), Lots on CT-40
(OP-0917 22 of 22, OP-1022 38 of 45, 7 left; 22 + 38 = 60), Pick All (4) (22 + 38 + 50 + 40 = 150 cs), Pack and Ship
(PLT-1 60 cs, PLT-2 50 + 40 = 90 cs), Complete Fulfillment (2) (SHP-7720 Awaiting Pickup, bill of lading for 2 pallets,
150 cs). Sums in numbers_check.py."""
SUMMARY = 'Pick oldest first and ship pallets with a bill of lading (a pick prefilled oldest lot first, one line split across two lots, two pallets packed with their lots, and the bill of lading on the shipment)'
ARIA = 'Interactive product screen: fulfill SO-5531, see the chicken thighs pick take the oldest lot first, pick all four lines, pack two pallets, then complete the shipment and see its bill of lading'
STEPS = 5
STUDIO = dict(lede='A typical pick, pack and ship, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Pallet label per order', 'Dock door field', 'Seal number on the BOL', 'Pick by bin route'],
              built_on='Sales orders, picks, pallets and shipments', change='Adds the field, label or route you describe')
STORY = [('Shipments', 'shp', 'row button', 'center'), ('Pick', 'shp', 'link', 'center right'),
         ('Pick', 'shp', 'primary button', 'bottom'), ('Pack', 'shp', 'stepper tab', 'top left'),
         ('Shipment', 'shp', 'primary button', 'bottom right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs span i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.stepr{display:flex;gap:6px;align-items:center;font-size:10px;color:#71717A;white-space:nowrap}.stepr b{color:#18181B;font-weight:600}.stepr .lnk{height:24px;padding:0 9px;font-size:9.8px}'
 '.doc{border:1px solid #D4D4D8;border-radius:6px;background:#fff;padding:10px 12px;display:flex;flex-direction:column;gap:6px;font-size:9.6px}.doc h4{margin:0;font-size:11px;letter-spacing:.02em}'
 '.doc .dg{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}.doc .dg small{display:block;font-size:8.6px;color:#71717A}.doc .tb{border:0}.red{color:#B91C1C}'
 '.lk{border:0;background:none;padding:2px 4px;font:inherit;font-size:9.6px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.shot.ph .doc{padding:7px 9px}.shot.ph .doc .dg{grid-template-columns:1fr 1fr}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .doc,.pg .stepr';
var SO=[['CT-40','Chicken thighs, 40 lb case',60],['BB-10','IQF blueberries, 10 lb case',50],['GP-20','Green peas, 20 lb case',40]];
var PK=[['CT-40','OP-0917','Sep 17','F3-02','LB-66410',22],['CT-40','OP-1022','Oct 22','F3-04','LB-68120',38],['BB-10','TR-2608B','Aug 26','F1-01','LB-65902',50],['GP-20','TR-2609D','Sep 30','F1-06','LB-67133',40]];
var CTL=[['OP-0917','Sep 17','F3-02',22],['OP-1022','Oct 22','F3-04',45],['OP-1104','Dec 4','F3-05',112]];
var PAL=[['PLT-1',[0,1]],['PLT-2',[2,3]]];
var ORD=[['SO-5528','Halden Valley Foods','Dec 8',2,84,'In Stock'],['SO-5531','Fenwick Street Grocers','Dec 9',3,150,'In Stock'],['SO-5536','Marrow Lane Market','Dec 11',4,212,'Short'],['SO-5539','Halden Valley Foods','Dec 12',2,96,'In Stock']];
var S,WO={0:[['Ship today','SO-5528'],['Awaiting Pickup','3 shipments'],['Short','SO-5536'],['Next pickup','15:00'],['Door','Door 4'],['Carrier','Brookhaven Freight'],['Picker','D. Shaw'],['Shipped this week','14'],['Units','cs']],1:[['Customer','Fenwick Street Grocers'],['Ship By','Dec 9'],['Customer PO #','FSG-4471'],['Picks','4, oldest first'],['Picker','D. Shaw'],['Device','Handheld 05'],['Units','cs']],2:[['CT-40 lots','3 in stock'],['OP-0917','22 cs, all picked'],['OP-1022','38 of 45 cs'],['OP-1104','Not needed'],['Picker','D. Shaw'],['Units','cs']],3:[['Order progress','In Progress'],['Picks','4'],['Bins','F3-02, F3-04, F1-01, F1-06'],['Picker','D. Shaw'],['Ship By','Dec 9'],['Units','cs']],4:[['Carrier','Brookhaven Freight'],['Type','Carrier'],['Pallets','2'],['Ship From','Main warehouse'],['Ship By','Dec 9'],['Picker','D. Shaw']],5:[['Shipment','SHP-7720'],['Order','Fulfilled'],['Carrier','Brookhaven Freight'],['Consignee','Fenwick Street Grocers'],['Customer PO #','FSG-4471'],['Ship From','Main warehouse']]};
(function(){var x=[['Warehouse','Main warehouse'],['Site','Pellow Creek'],['Updated','Dec 8, 13:10']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function stk(t){return cs(t==='In Stock'?'c-ok':t==='Short'?'c-warn':'c-bad',t);}
function tot(){return SO.reduce(function(a,x){return a+x[2];},0);}
function pkt(){return PK.reduce(function(a,x){return a+x[5];},0);}
function pc(p){return p[1].reduce(function(a,i){return a+PK[i][5];},0);}
function stepr(on){return '<span class="stepr">'+(on===1?'<b>1 Pick</b>':'1 Pick')+' › '+(on===2?'<b>2 Pack and Ship</b>':S.k===3?'<button type="button" class="lnk" id="t-pk">2 Pack and Ship</button>':'2 Pack and Ship')+' › '+(on===3?'<b>3 Shipment</b>':'3 Shipment')+'</span>';}
function fs(){return '<div class="fs">'+[['Customer','Fenwick Street Grocers'],['Ship To','48 Harbor Rd'],['Ship By','Dec 9'],['Customer PO #','FSG-4471']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'shp',bc:['Shipping','Shipments'],t:'Shipments',chip:null,scr:'Shipments'});
  if(P)h=vl(ORD.map(function(o){return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',o[4]+' cs'+(o[0]==='SO-5531'?'<button type="button" class="bt" id="o-31">Fulfill</button>':' '+stk(o[5]))];}))+xw([]);
  else{h=tl([['To Fulfill','4'],['Ship today','1'],['Awaiting Pickup','3'],['Short','1','bad']]);
   h+='<div class="cd tb" style="--g:62px 1fr 48px 38px 46px 64px 62px"><div class="otabs"><span class="on">To Fulfill<i>4</i></span><span>Awaiting Pickup<i>3</i></span><span>Shipped</span></div>'+
    '<div class="row h"><span>Order</span><span>Customer</span><span>Ship By</span><span>Lines</span><span>Units</span><span>Stock</span><span></span></div>'+
    ORD.map(function(o){return '<div class="row"><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2])+'</span><span>'+mo(o[3])+'</span><span>'+mo(o[4])+'</span><span>'+stk(o[5])+'</span><span><button type="button" class="bt"'+(o[0]==='SO-5531'?' id="o-31"':'')+'>Fulfill</button></span></div>';}).join('')+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to 4 of 4</span></div></div>';
   h+=tbl({t:'Awaiting Pickup',g:'64px 64px 1fr 56px 1fr',head:['Shipment','Order','Customer','Pallets','Carrier'],rows:[[mo('SHP-7714'),mo('SO-5519'),'Halden Valley Foods',mo('3'),'Brookhaven Freight'],[mo('SHP-7717'),mo('SO-5524'),'Marrow Lane Market',mo('1'),'Pick Up'],[mo('SHP-7718'),mo('SO-5526'),'Fenwick Street Grocers',mo('2'),'Brookhaven Freight']]})+
    '<div class="two">'+kvc('Picking',[['Order','Oldest lot first'],['Picker','D. Shaw'],['Device','Handheld 05']])+kvc('Dock',[['Door 4','Outbound'],['Next pickup','Dec 8, 15:00'],['Carrier','Brookhaven Freight']])+'</div>';}}
 else if(k<4){var dn=k===3;setNav({m:'shp',bc:['Shipping',['Shipments','cb-sh'],'SO-5531','Pick'],t:'Fulfill SO-5531',chip:['c-warn','Unfulfilled'],scr:'Pick',back:1});
  var bp='<button type="button" class="bt pri" id="b-pa">Pick All (4)</button>',lk='<button type="button" class="lk" id="l-lt">Lots (2)</button>';
  var tt=[['Lines','3'],['Cases','<span id="s-c">'+tot()+'</span>'],['Picks','4'],['Picked','<span id="p-t">'+(dn?pkt():0)+'</span>',dn?'ok':'']];
  if(P){if(k===1)h=vl(PK.map(function(p){return [p[0]+' <span class="mono">'+p[1]+'</span>',p[5]+' cs '+p[3]];}))+act('',lk.replace('lk"','cbn"'));
   else if(k===2)h=vl(CTL.map(function(l,i){var t=i<2?PK[i][5]:0;return [l[0]+' <span class="mut">'+l[1]+'</span>','take <b id="tk-'+i+'">'+t+'</b> of '+l[3],i<2?'ok':''];}))+act('',bp);
   else h=g2(tt)+act('','<button type="button" class="cbn" id="t-pk">Pack and Ship</button>');h+=xw([]);}
  else{h=fs()+tl(tt)+tbl({t:'Pick'+(dn?'':', oldest lot first'),sub:stepr(1),g:'46px 62px 52px 44px 64px 46px 72px',head:['SKU','Lot','Received','Bin','Label #','Qty',''],rows:PK.map(function(p,i){return [mo(p[0]),mo(p[1]),mo(p[2]),mo(p[3]),mo(p[4]),mo(p[5]),dn?cs('c-ok','Picked'):i===0&&k===1?lk:'',{c:dn?'ok':k===2&&i<2?'new':''}];}).concat([['Total','','','','','<span class="mono">'+pkt()+'</span>','',{c:'tot'}]])});
   if(k===2)h+=tbl({t:'CT-40 lots, oldest first',sub:'60 cs needed',g:'70px 60px 50px 1fr 60px 60px',head:['Lot','Received','Bin','In Bin','Take','Left'],rows:CTL.map(function(l,i){var t=i<2?PK[i][5]:0;return [mo(l[0]),mo(l[1]),mo(l[2]),mo(l[3]),'<span class="mono" id="tk-'+i+'">'+t+'</span>','<span class="mono" id="lf-'+i+'">'+(l[3]-t)+'</span>',{c:i<2?'new':''}];}).concat([['Total','','','','<span class="mono" id="ct-t">'+(PK[0][5]+PK[1][5])+'</span>','',{c:'tot'}]])})+act('The oldest lot is emptied first: all 22 from OP-0917, then 38 of 45 from OP-1022.',bp);
   else if(k===1)h+=act('Each line is prefilled with the lot, bin and label to pick, oldest received first.','')+tbl({t:'Order lines',g:'50px 1fr 60px 70px',head:['SKU','Item','Qty','Stock'],rows:SO.map(function(x){return [mo(x[0]),x[1],mo(x[2]),stk('In Stock')];})});
   else h+=act('4 picks posted, 150 cases. Each pick keeps its lot and label. Next, pack them onto pallets.','','ok')+tbl({t:'Order lines',g:'50px 1fr 60px 70px',head:['SKU','Item','Qty','Picked'],rows:SO.map(function(x){return [mo(x[0]),x[1],mo(x[2]),mo(x[2])];})});}}
 else if(k===4){setNav({m:'shp',bc:['Shipping',['Shipments','cb-sh'],'SO-5531','Pack and Ship'],t:'Fulfill SO-5531',chip:['c-info','In Progress'],scr:'Pack',back:1});
  var bc='<button type="button" class="bt pri" id="b-cf">Complete Fulfillment (2)</button>';
  if(P)h=vl(PAL.map(function(p,j){return [p[0],'<span id="pl-'+j+'">'+pc(p)+'</span> cs'];}).concat([['Total','<b id="pl-t">'+pkt()+'</b> cs','tot']]))+act('',bc)+xw([]);
  else{var rows=[];PAL.forEach(function(p,j){p[1].forEach(function(i,m){var x=PK[i];rows.push([m?'':mo(p[0]),mo(x[0]),mo(x[1]),mo(x[4]),mo(x[5]),m?'':'<span class="mono" id="pl-'+j+'">'+pc(p)+'</span>',{c:'new'}]);});});
   h=fs()+tbl({t:'Pallets',sub:stepr(2),g:'54px 50px 66px 70px 46px 1fr',head:['Pallet','SKU','Lot','Label #','Qty','Pallet Qty'],rows:rows.concat([['Total','2 pallets','','','','<span class="mono" id="pl-t">'+pkt()+'</span>',{c:'tot'}]])})+
    '<div class="two">'+kvc('Carrier',[['Type','Carrier'],['Carrier','Brookhaven Freight'],['Pickup','Dec 8, 15:00']])+kvc('Ship from',[['Site','Main warehouse'],['Door','Door 4']])+'</div>'+
    act('Lots stay on each pallet, so the bill of lading lists them.',bc);}}
 else{setNav({m:'shp',bc:['Shipping',['Shipments','cb-sh'],'SHP-7720'],t:'Shipment SHP-7720',chip:['c-info','Awaiting Pickup'],scr:'Shipment',back:1});
  var bl=PAL.map(function(p,j){var ls=p[1].map(function(i){return PK[i][0]+' '+PK[i][1];});return [mo(p[0]),mo('1 pallet'),P?mo(p[1].map(function(i){return PK[i][0];}).join(', ')):ls.join(', '),'<span class="mono">'+pc(p)+'</span>'];});
  h='<div class="doc"><h4>Bill of Lading, SHP-7720</h4><div class="dg">'+(P?[['Consignee','Fenwick Street Grocers'],['Carrier','Brookhaven Freight']]:[['Shipper','Pellow Creek Cold Storage'],['Consignee','Fenwick Street Grocers'],['Carrier','Brookhaven Freight']].concat([['Order','SO-5531'],['Customer PO #','FSG-4471'],['Ship Date','Dec 8']])).map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+
   tbl({t:'Handling units',g:P?'44px 56px 1fr 40px':'54px 66px 1fr 60px',head:['Unit','Type',P?'Items':'Items and lots','Cases'],rows:bl.concat([['Total','<span class="mono" id="b-p">2</span> pallets','','<span class="mono" id="b-c">'+pkt()+'</span>',{c:'tot'}]])})+'</div>';
  if(P)h+=xw([]);
  else h+=tl([['Pallets','2'],['Cases',''+pkt()],['Order','Fulfilled','ok'],['Bill of lading','Printed']])+act('SO-5531 is Fulfilled. The carrier signs the bill of lading at pickup.','','ok');}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ff',target:function(){return $('o-31');},prompt:'Fulfill the order',where:'below',run:function(){S.k=1;render();},
 after:['The pick is prefilled oldest first','SO-5531: 60 + 50 + 40 = 150 cases in 4 picks, each with lot, bin and label.'],pc:'150 cases, 4 picks'},
{id:'lt',target:function(){return $('l-lt');},prompt:'See the chicken thigh lots',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['The oldest lot is emptied first','OP-0917 gives all 22, OP-1022 gives 38 of 45: 22 + 38 = 60 cases.'],pc:'22 + 38 = 60 cases'},
{id:'pa',target:function(){return $('b-pa');},prompt:'Pick all four',where:'above',run:function(){S.k=3;render();},
 after:['Four picks, 150 cases','22 + 38 + 50 + 40 = 150 cases picked, each from its lot and bin.'],pc:'150 cases picked'},
{id:'pk',target:function(){return $('t-pk');},prompt:'Pack the pallets',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Two pallets, lots kept on each','PLT-1 60 cases, PLT-2 50 + 40 = 90 cases. 60 + 90 = 150.'],pc:'2 pallets, 150 cases'},
{id:'cf',target:function(){return $('b-cf');},prompt:'Complete the shipment',where:'above',run:function(){S.k=5;render();},
 after:['Bill of lading for two pallets','SHP-7720 is Awaiting Pickup: 2 pallets, 150 cases, lots on each. SO-5531 is Fulfilled.'],pc:'BOL: 2 pallets, 150 cases'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
