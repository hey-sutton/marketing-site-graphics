"""Lumber distributors card 1: Receive a mill shipment bundle by bundle. A receiving ticket for a mill purchase order, two
bundles of one line received one after the other (the mill's bundle tag is the lot, a yard bay is the bin, each save
prints its own label), then one bundle traced by its label, inside the app shell.
Start: Purchasing, Receiving tickets list (RCV-2043 shipped). Walkthrough: Open RCV-2043 (PO-6120, 600 + 240 = 840 pcs
expected), Accept on SP-2X4-08 (150 pcs, lot NS-30417, Bay C2), Save & print (label 50211, 150 of 600 pcs), Accept
(lot NS-30418, Bay C3), Save & print (label 50212, 150 + 150 = 300 of 600 pcs), Inventory # 50212 (inventory details).
Units are pcs throughout. Sums in numbers_check.py."""
SUMMARY = 'Receive a mill shipment bundle by bundle (each bundle is accepted on the receiving ticket with the mill tag as its lot, a yard bay as its bin and its own label)'
ARIA = 'Interactive product screen: open receiving ticket RCV-2043 for a mill purchase order, accept two bundles of 2x4 studs one after the other, print a label for each, then trace the second bundle by its inventory number'
STEPS = 6
STUDIO = dict(lede='A typical receiving screen for mill shipments, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Short bundle alert', 'Bay suggestion by item', 'Receiving report by mill', 'Label layout for bundles'],
              built_on='Purchase orders, receiving, labels and bins', change='Adds the alert, report or label layout you describe')
STORY = [('Receiving', 'pur', 'row button', 'center right'), ('Receipt', 'pur', 'row button', 'center right'),
         ('Receive dialog', 'pur', 'dialog button', 'bottom right'), ('Receipt', 'pur', 'row button', 'center right'),
         ('Receive dialog', 'pur', 'dialog button', 'bottom right'), ('Receipt', 'pur', 'link', 'center left')]

CSS = (
 '.tb .row>span:nth-child(n+3){text-align:left}.bgd{opacity:.5;pointer-events:none;display:flex;flex-direction:column;gap:inherit}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:33px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.dlg{max-width:400px;width:100%;align-self:center;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.12)}.dlg .ct{font-size:11.4px}.dlg .hl2{font-size:9.4px;color:#71717A;padding:0 11px 4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 11px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px;font-size:10.2px}'
 '.lbb{display:flex;gap:12px;align-items:center;padding:2px 0 6px}.lbb .lf{flex:1;min-width:0}.lbb .two{gap:0}.lbb .kvl{padding:0 11px}.qr{width:62px;height:62px;margin-right:11px;border:1px solid #18181B;border-radius:3px;background:repeating-linear-gradient(90deg,#18181B 0 3px,#fff 3px 5px,#18181B 5px 6px,#fff 6px 9px),#fff;background-blend-mode:multiply;flex:none}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:29px}.shot.ph.nar .vl button.vr{min-height:36px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .dlg{max-width:none;box-shadow:none;border-radius:8px}.shot.ph .qr{width:44px;height:44px;margin-right:8px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .lbb,.pg .hl2,.pg .ft,.pg .lk';
var LN=[['SP-2X4-08','2x4 x 8 ft stud',600],['SP-2X10-16','2x10 x 16 ft',240]];
var BU=[['NS-30417',150,'Bay C2',50211],['NS-30418',150,'Bay C3',50212]];
var LST=[['RCV-2043', 'PO-6120', 'Northfork Sawmill', 2, 0, 'Shipped'], ['RCV-2044', 'PO-6126', 'Alder Gate Millwork', 3, 0, 'Awaiting shipment'], ['RCV-2046', 'PO-6131', 'Northfork Sawmill', 1, 0, 'Awaiting shipment'], ['RCV-2047', 'PO-6133', 'Harlan Creek Mill', 2, 0, 'Awaiting shipment'], ['RCV-2048', 'PO-6135', 'Timber Bend Supply', 4, 0, 'Awaiting shipment'], ['RCV-2049', 'PO-6138', 'Alder Gate Millwork', 2, 0, 'Awaiting shipment'], ['RCV-2050', 'PO-6140', 'Harlan Creek Mill', 3, 0, 'Awaiting shipment'], ['RCV-2052', 'PO-6147', 'Northfork Sawmill', 2, 0, 'Awaiting shipment'], ['RCV-2053', 'PO-6150', 'Timber Bend Supply', 1, 0, 'Awaiting shipment'], ['RCV-2054', 'PO-6152', 'Harlan Creek Mill', 2, 0, 'Awaiting shipment'], ['RCV-2055', 'PO-6155', 'Alder Gate Millwork', 3, 0, 'Awaiting shipment'], ['RCV-2056', 'PO-6158', 'Northfork Sawmill', 2, 0, 'Awaiting shipment']];
var S,WO={},NOD=0;
(function(){var b=[['Vendor','Northfork Sawmill'],['Ticket','RCV-2043'],['Ship to','Main yard'],['Received by','D. Brandt'],['PO','PO-6120'],['Buyer','J. Okafor'],['Terms','Net 30'],['Yard','Main yard'],['Currency','USD'],['Created by','M. Ortiz'],['Carrier','Mill truck'],['Tracking number','NS-77120'],['Receiving dock','Gate 2'],['Updated','Dec 8, 10:42']];for(var q=0;q<7;q++)WO[q]=b.slice();})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function got(){return S.k>=5?300:S.k>=3?150:0;}
function nb(){return S.k>=5?2:S.k>=3?1:0;}
function pcs(n){return n0(n)+' pcs';}
function tabs(){return '<div class="otabs">'+['All','Awaiting shipment','Receiving in progress','Received'].map(function(t,i){return '<span'+(i===0?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function bu(i){return BU[i];}
function dlg(i){var b=BU[i],P=ph(),fd=[['Item','SP-2X4-08, '+LN[0][1]],['Quantity','<span id="d-q">'+pcs(b[1])+'</span> <span class="mut">(Expected: '+pcs(LN[0][2])+')</span>'],['Lot number','<span id="d-l">'+b[0]+'</span>'],['Bin','<span id="d-b">'+b[2]+'</span>'],['Labels','<span id="d-n">1</span>']];
 if(P)return vl(fd.map(function(x){return [x[0],x[1]];}))+act('','<button type="button" class="bt pri" id="b-sp">Save & print</button>')+xw([]);
 return '<div class="cd dlg"><div class="ct">Receive items<span class="mut">Receive RCV-2043</span></div><div class="hl2">Receive an item to accept it into inventory, ready to use.</div>'+kv(fd)+'<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-sp">Save & print</button></div></div>';}
function lab(i){var b=BU[i],rows=[['Item','SP-2X4-08'],['Received qty',pcs(b[1])],['PO#','PO-6120'],['Ticket #','RCV-2043'],['Supplier','Northfork Sawmill']];
 if(ph())return vl([['Label #'+b[3]+' <span class="mut">Lot '+b[0]+'</span>',pcs(b[1]),'ok']]);
 return '<div class="cd"><div class="ct">Label preview<span class="mut">Label #'+b[3]+'</span></div><div class="lbb"><div class="lf two">'+'<div>'+kv(rows.slice(0,3))+'</div><div>'+kv(rows.slice(3))+'</div>'+'</div><div class="qr"></div></div></div>';}
function ticket(k){var P=ph(),g=got(),h='',acc='<button type="button" class="bt pri" id="b-ac1">Accept</button>';
 var ex=function(i){return i?'<button type="button" class="bt">Reject</button>':'<button type="button" class="bt">Reject</button>';};
 if(k>=3)h+=lab(k===5?1:0);
 if(P){h+=vl([['SP-2X4-08 <span class="mut">'+pcs(LN[0][2])+'</span>','<span id="pr-0">'+n0(g)+' of '+n0(LN[0][2])+' pcs</span>'+acc,g?'ok':''],['SP-2X10-16 <span class="mut">'+pcs(LN[1][2])+'</span>','<span id="pr-1">0 of '+n0(LN[1][2])+' pcs</span>']]);
  if(k>=3)h+=vl(BU.slice(0,nb()).map(function(b,i){return ['Inventory #'+(k===5&&i===1?'<button type="button" class="lk" id="l-inv">'+b[3]+'</button>':b[3]),pcs(b[1])+', '+b[2]];}));
  return h+xw([]);}
 if(k<3)h+='<div class="fs">'+[['PO','PO-6120'],['Vendor','Northfork Sawmill'],['Items','2'],['Ship to','Main yard']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';
 h+=tbl({t:'Items',g:'1fr 62px 112px 118px',head:['Item','Expected','Progress on PO',''],rows:LN.map(function(l,i){var p=i?0:g;return [mo(l[0])+' '+l[1],mo(pcs(l[2])),'<span class="mono" id="pr-'+i+'">'+n0(p)+' of '+n0(l[2])+' pcs</span>',(i===0?acc:'<button type="button" class="bt pri">Accept</button>')+' <button type="button" class="bt">Reject</button>',{c:i===0&&k>=3&&k!==3?'':''}];})});
 if(k<3&&!NOD)h+='<div class="two">'+kvc('Receiving details',[['Assignee','D. Brandt'],['Carrier','Mill truck'],['Tracking number','NS-77120']])+kvc('Bill & ship to',[['Ship to','Main yard'],['Bill to','Same as ship to'],['Vendor','Northfork Sawmill']])+'</div>';
 if(k>=3)h+=tbl({t:'Received on this ticket',g:'74px 1fr 80px 70px 60px',head:['Inventory #','Item','Lot number','Qty','Bin'],rows:BU.slice(0,nb()).map(function(b,i){return [k===5&&i===1?'<button type="button" class="lk" id="l-inv">'+b[3]+'</button>':mo(b[3]),'SP-2X4-08',mo(b[0]),mo(pcs(b[1])),b[2],{c:i===nb()-1?'new':''}];})});
 return h;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=vl(LST.slice(0,6).map(function(r,i){return [r[0]+' <span class="mut">'+r[2].split(' ')[0]+'</span>',cs(r[5]==='Shipped'?'c-info':'c-idle',r[5])+'<button type="button" class="bt"'+(i?'':' id="o-op"')+'>Open</button>'];}))+xw([]);
  else h=tabs()+'<div class="cd tb" style="--g:70px 62px 1fr 38px 62px 62px 112px 52px"><div class="row h"><span>Receiving #</span><span>PO #</span><span>Vendor</span><span>Items</span><span>Received %</span><span>PO status</span><span>Fulfillment status</span><span></span></div>'+
   LST.map(function(r,i){return '<div class="row"><span>'+mo(r[0])+'</span><span>'+mo(r[1])+'</span><span>'+r[2]+'</span><span>'+mo(r[3])+'</span><span>'+mo(r[4]+'%')+'</span><span>'+cs('c-ok','Open')+'</span><span>'+cs(r[5]==='Shipped'?'c-info':'c-idle',r[5])+'</span><span><button type="button" class="bt"'+(i?'':' id="o-op"')+'>Open</button></span></div>';}).join('')+'<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+LST.length+' of '+LST.length+'</span></div></div>';}
 else if(k===2||k===4){var i=k===2?0:1;setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RCV-2043','Receive items'],t:'Receive items',chip:null,scr:'Receive dialog',back:1});h=dlg(i);
  if(!P){S.k=k-1;NOD=1;var bg=ticket(S.k<3?S.k:2);NOD=0;S.k=k;h+='<div class="bgd" aria-hidden="true">'+bg.replace(/ id="/g,' data-x="')+'</div>';}}
 else if(k===6){var b=BU[1];setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RCV-2043','Inventory # '+b[3]],t:'Inventory '+b[3],chip:null,scr:'Inventory details',back:1});
  if(P)h=vl([['Item','SP-2X4-08'],['Lot number','<span id="v-l">'+b[0]+'</span>'],['Qty','<span id="v-q">'+pcs(b[1])+'</span>'],['Location','<span id="v-b">'+b[2]+'</span>'],['PO','PO-6120']])+xw([]);
  else h=tl([['Inventory #',''+b[3]],['Qty','<span id="v-q">'+pcs(b[1])+'</span>'],['Location','<span id="v-b">'+b[2]+'</span>'],['Lot number','<span id="v-l">'+b[0]+'</span>']])+
   kvc('Inventory details',[['Item','SP-2X4-08, '+LN[0][1]],['PO','PO-6120'],['Ticket','RCV-2043'],['Supplier','Northfork Sawmill']])+
   tbl({t:'Same item, this ticket',sub:'Oldest first',g:'74px 80px 70px 60px 1fr',head:['Inventory #','Lot number','Qty','Bin',''],rows:BU.map(function(x,i){return [mo(x[3]),mo(x[0]),mo(pcs(x[1])),x[2],i?'<span class="mut">This label</span>':''];})});}
 else{setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RCV-2043'],t:'Receive RCV-2043',chip:['c-info','In progress'],scr:'Receipt',back:1});h=ticket(k);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'op',target:function(){return $('o-op');},prompt:'Open the receiving ticket',where:function(){return ph()?'above':'left';},run:function(){S.k=1;render();},
 after:['A mill truck, one receiving ticket','RCV-2043 is for PO-6120: 600 + 240 = 840 pcs expected, nothing received yet.'],pc:'840 pcs expected'},
{id:'a1',target:function(){return $('b-ac1');},prompt:'Accept the first bundle',where:function(){return ph()?'above':'left';},run:function(){S.k=2;render();},
 after:['Receive the first bundle','The mill tag NS-30417 is the lot: 150 pcs into Bay C2.'],pc:'150 pcs, Bay C2'},
{id:'s1',target:function(){return $('b-sp');},prompt:'Save and print',where:'above',run:function(){S.k=3;render();},
 after:['One bundle, one label','Label 50211 is printed. SP-2X4-08 progress is 150 of 600 pcs.'],pc:'150 of 600 pcs'},
{id:'a2',target:function(){return $('b-ac1');},prompt:'Accept the next bundle',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['The next bundle has its own tag','NS-30418 is its own lot: 150 pcs into Bay C3.'],pc:'150 pcs, Bay C3'},
{id:'s2',target:function(){return $('b-sp');},prompt:'Save and print',where:'above',run:function(){S.k=5;render();},
 after:['Two bundles in, the rest still expected','150 + 150 = 300 of 600 pcs. SP-2X10-16 is still 0 of 240 pcs.'],pc:'300 of 600 pcs'},
{id:'iv',target:function(){return $('l-inv');},prompt:'Open the inventory number',where:function(){return ph()?'above':'right';},run:function(){S.k=6;render();},
 after:['Trace any bundle by its mill tag','Label 50212: lot NS-30418, 150 pcs in Bay C3, from PO-6120.'],pc:'Label 50212, lot NS-30418'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
