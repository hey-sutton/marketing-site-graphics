"""Lumber distributors card 3: Buy in board feet, receive as pieces (purchase side only). A mill purchase order written in
board feet (bf); on the receiving ticket the dialog takes the quantity in board feet and shows the stock quantity in
pieces, each save prints a label in pieces, and the Serialized list shows stock in pieces with a cost per piece, inside
the app shell. Nothing on a sales screen is shown or converted.
Start: Purchasing, Receiving list (RCV-2051 shipped). Walkthrough: Open RCV-2051 (PO-6144, 6,000 bf and 6,400 bf expected),
Accept on SP-2X10-12 (2,000 bf, 20 bf = 1 pcs, 100 pcs, lot HC-5521, Bay D1), Save & print (label 50231, 100 pcs),
Accept on SP-2X12-16 (1,600 bf, 32 bf = 1 pcs, 50 pcs, lot HC-5522, Bay D2), Save & print (label 50232, 50 pcs),
Inventory (100 pcs at $14.40 and 50 pcs at $25.92 a piece). Sums in numbers_check.py."""
SUMMARY = 'Buy in board feet, receive as pieces (the purchase order and the vendor item are in board feet, the receiving dialog shows the stock quantity in pieces, and labels and cost are per piece)'
ARIA = 'Interactive product screen: open receiving ticket RCV-2051 for a purchase order written in board feet, receive two lines in board feet and see the quantity in pieces on each label, then open Inventory to see stock in pieces with a cost per piece'
STEPS = 6
STUDIO = dict(lede='A typical receiving screen for board foot purchases, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Conversion check on new vendor items', 'PO summary in both units', 'Mill price history', 'Receipt variance alert'],
              built_on='Vendor items, purchase orders, receiving and labels', change='Adds the check, summary or alert you describe')
STORY = [('Receiving', 'pur', 'row button', 'center right'), ('Receipt', 'pur', 'row button', 'center right'),
         ('Receive dialog', 'pur', 'dialog button', 'bottom right'), ('Receipt', 'pur', 'row button', 'center right'),
         ('Receive dialog', 'pur', 'dialog button', 'bottom right'), ('Receipt', 'pur', 'top tab', 'top left')]

CSS = (
 '.tb .row>span:nth-child(n+3){text-align:left}.bgd{opacity:.5;pointer-events:none;display:flex;flex-direction:column;gap:inherit}'
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.otabs button{font:inherit;font-size:10px;color:#52525B;padding:0 0 7px;white-space:nowrap;background:none;border:0;cursor:default;box-sizing:border-box}.otabs .on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs button{cursor:pointer}.otabs button:hover,.otabs button.fakehover{color:#18181B}.shot.ph .otabs{height:36px}.shot.ph .otabs>*{height:36px;display:flex;align-items:flex-end;padding-bottom:7px}'
 '.red{color:#B91C1C}.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:35px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:10px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.dlg{max-width:400px;width:100%;align-self:center;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.12)}.dlg .ct{font-size:11.4px}.dlg .hl2{font-size:9.4px;color:#71717A;padding:0 11px 4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 11px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px;font-size:10.2px}'
 '.lbb{display:flex;gap:12px;align-items:center;padding:2px 0 6px}.lbb .lf{flex:1;min-width:0}.lbb .two{gap:0}.lbb .kvl{padding:0 11px}.qr{width:62px;height:62px;margin-right:11px;border:1px solid #18181B;border-radius:3px;background:repeating-linear-gradient(90deg,#18181B 0 3px,#fff 3px 5px,#18181B 5px 6px,#fff 6px 9px),#fff;background-blend-mode:multiply;flex:none}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:29px}.shot.ph.nar .vl button.vr{min-height:36px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .dlg{max-width:none;box-shadow:none;border-radius:8px}.hint2{font-size:9px;color:#71717A;margin-left:6px}.shot.ph .qr{width:44px;height:44px;margin-right:8px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .otabs>*,.pg .lbb,.pg .hl2,.pg .ft,.pg .lk';
var CL=[['SP-2X10-12','2x10 x 12 ft','HC-2102',6000,20,2000,'HC-5521','Bay D1',50231,72],['SP-2X12-16','2x12 x 16 ft','HC-2124',6400,32,1600,'HC-5522','Bay D2',50232,81]];
var OLD=[[49872,'SP-2X10-12',60,1440,'Bay D1','HC-5498'],[49910,'SP-2X12-16',40,2592,'Bay D2','HC-5503']];
var LST=[['RCV-2051','PO-6144','Harlan Creek Mill',2,'Shipped'],['RCV-2052','PO-6147','Northfork Sawmill',2,'Awaiting shipment'],['RCV-2053','PO-6150','Timber Bend Supply',1,'Awaiting shipment'],['RCV-2054','PO-6152','Harlan Creek Mill',2,'Awaiting shipment'],['RCV-2055','PO-6155','Alder Gate Millwork',3,'Awaiting shipment'],['RCV-2056','PO-6158','Northfork Sawmill',2,'Awaiting shipment'],['RCV-2057','PO-6160','Timber Bend Supply',4,'Awaiting shipment'],['RCV-2058','PO-6163','Harlan Creek Mill',1,'Awaiting shipment'],['RCV-2059','PO-6166','Alder Gate Millwork',2,'Awaiting shipment'],['RCV-2060','PO-6168','Northfork Sawmill',3,'Awaiting shipment'],['RCV-2061','PO-6171','Timber Bend Supply',2,'Awaiting shipment'],['RCV-2062','PO-6174','Harlan Creek Mill',2,'Awaiting shipment']];
var S,WO={},NOD=0;
(function(){var b=[['Vendor','Harlan Creek Mill'],['Ticket','RCV-2051'],['Ship to','Main yard'],['Received by','D. Brandt'],['PO','PO-6144'],['Buyer','J. Okafor'],['Terms','Net 30'],['Yard','Main yard'],['Currency','USD'],['Created by','M. Ortiz'],['Carrier','Mill truck'],['Tracking number','HC-88201'],['Receiving dock','Gate 2'],['Updated','Dec 8, 10:42']];for(var q=0;q<7;q++)WO[q]=b.slice();})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function bf(n){return n0(n)+' bf';}
function pcs(n){return n0(n)+' pcs';}
function rcv(i){return (i===0&&S.k>=3)||(i===1&&S.k>=5)?CL[i][5]:0;}
function tabs(on){return '<div class="otabs">'+[['Receiving',''],['Inventory','t-inv']].map(function(t){return t[0]===on?'<span class="on">'+t[0]+'</span>':'<button type="button"'+(t[1]?' id="'+t[1]+'"':'')+'>'+t[0]+'</button>';}).join('')+'</div>';}
function dlg(i){var c=CL[i],P=ph(),fd=[['Item',c[0]+', '+c[1]],['Quantity (Purchase UOM)','<span id="d-q">'+bf(c[5])+'</span> <span class="mut">(Expected: '+bf(c[3])+')</span>'],['Stock UOM','<span id="d-s">'+pcs(c[5]/c[4])+'</span> <span class="mut" id="d-h">'+c[4]+' bf = 1 pcs</span>'],['Lot number','<span id="d-l">'+c[6]+'</span>'],['Bin','<span id="d-b">'+c[7]+'</span>'],['Labels','<span id="d-n">1</span>']];
 if(P)return vl(fd.map(function(x){return [x[0],x[1]];}))+act('','<button type="button" class="bt pri" id="b-sp">Save & print</button>')+xw([]);
 return '<div class="cd dlg"><div class="ct">Receive items<span class="mut">Receive RCV-2051</span></div><div class="hl2">Receive an item to accept it into inventory, ready to use.</div>'+kv(fd)+'<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-sp">Save & print</button></div></div>';}
function lab(i){var c=CL[i],rows=[['Item',c[0]],['Received qty',pcs(c[5]/c[4])],['PO#','PO-6144'],['Ticket #','RCV-2051'],['Supplier','Harlan Creek Mill']];
 if(ph())return vl([['Label #'+c[8]+' <span class="mut">'+c[0]+'</span>','<span id="lb-q">'+pcs(c[5]/c[4])+'</span>','ok']]);
 return '<div class="cd"><div class="ct">Label preview<span class="mut">Label #'+c[8]+'</span></div><div class="lbb"><div class="lf two"><div>'+kv(rows.slice(0,3))+'</div><div>'+kv(rows.slice(3))+'</div></div><div class="qr"></div></div></div>';}
function ticket(k){var P=ph(),h='',acc=function(i){return '<button type="button" class="bt pri" id="b-ac'+(i+1)+'">Accept</button>';};
 if(k>=3)h+=lab(k===5?1:0);
 if(P){h=tabs('Receiving')+h+vl(CL.map(function(c,i){return [c[0]+' <span class="mut">'+c[2]+'</span>','<span id="pr-'+i+'">'+n0(rcv(i))+' of '+bf(c[3])+'</span>'+((i===0&&k<3)||(i===1&&k>=3&&k<5)?acc(i):''),rcv(i)?'ok':''];}));return h+xw([]);}
 h=tabs('Receiving')+h;
 if(k<3&&!NOD)h+='<div class="fs">'+[['PO','PO-6144'],['Vendor','Harlan Creek Mill'],['Items','2'],['Ship to','Main yard']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>';
 h+=tbl({t:'Items',g:'1fr 62px 74px 130px 112px',head:['Item','Vendor SKU','Expected','Progress on PO',''],rows:CL.map(function(c,i){var a=(i===0&&k<3)||(i===1&&k>=3&&k<5);return [mo(c[0])+' '+c[1],mo(c[2]),mo(bf(c[3])),'<span class="mono" id="pr-'+i+'">'+n0(rcv(i))+' of '+bf(c[3])+'</span>',(a?acc(i):'<button type="button" class="bt pri">Accept</button>')+' <button type="button" class="bt">Reject</button>'];})});
 if(k<3&&!NOD)h+='<div class="two">'+kvc('Receiving details',[['Assignee','D. Brandt'],['Carrier','Mill truck'],['Tracking number','HC-88201']])+kvc('Bill & ship to',[['Ship to','Main yard'],['Bill to','Same as ship to'],['Vendor','Harlan Creek Mill']])+'</div>';
 return h;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'pur',bc:['Purchasing','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  if(P)h=vl(LST.slice(0,6).map(function(r,i){return [r[0]+' <span class="mut">'+r[2].split(' ')[0]+'</span>',cs(r[4]==='Shipped'?'c-info':'c-idle',r[4])+'<button type="button" class="bt"'+(i?'':' id="o-op"')+'>Open</button>'];}))+xw([]);
  else h=tabs('Receiving')+'<div class="cd tb" style="--g:70px 62px 1fr 38px 62px 62px 112px 52px"><div class="row h"><span>Receiving #</span><span>PO #</span><span>Vendor</span><span>Items</span><span>Received %</span><span>PO status</span><span>Fulfillment status</span><span></span></div>'+
   LST.map(function(r,i){return '<div class="row"><span>'+mo(r[0])+'</span><span>'+mo(r[1])+'</span><span>'+r[2]+'</span><span>'+mo(r[3])+'</span><span>'+mo('0%')+'</span><span>'+cs('c-ok','Open')+'</span><span>'+cs(r[4]==='Shipped'?'c-info':'c-idle',r[4])+'</span><span><button type="button" class="bt"'+(i?'':' id="o-op"')+'>Open</button></span></div>';}).join('')+'<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+LST.length+' of '+LST.length+'</span></div></div>';}
 else if(k===2||k===4){var i=k===2?0:1;setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RCV-2051','Receive items'],t:'Receive items',chip:null,scr:'Receive dialog',back:1});h=dlg(i);
  if(!P){S.k=k-1;NOD=1;var bg=ticket(S.k<3?S.k:2);NOD=0;S.k=k;h+='<div class="bgd" aria-hidden="true">'+bg.replace(/ id="/g,' data-x="')+'</div>';}}
 else if(k===6){setNav({m:'inv',bc:['Inventory','Serialized'],t:'Inventory',chip:null,scr:'Inventory labels',back:0});
  var rows=CL.map(function(c,i){return [c[8],c[0],c[5]/c[4],c[4]*c[9],c[7],c[6]];}).concat(OLD.map(function(o){return [o[0],o[1],o[2],o[3],o[4],o[5]];}));
  if(P)h=tabs('Inventory')+vl(rows.slice(0,2).map(function(r,i){return [r[0]+' <span class="mut">'+r[1]+'</span>','<span id="il-q'+i+'">'+pcs(r[2])+'</span> <small id="il-c'+i+'">'+cc(r[3])+'</small>','ok'];}).concat(rows.slice(2).map(function(r){return [r[0]+' <span class="mut">'+r[1]+'</span>',pcs(r[2])+' <small>'+cc(r[3])+'</small>'];})))+xw([]);
  else h=tabs('Inventory')+tl([['Labels','4'],['New today','2'],['Stock UoM','pcs'],['Bins','Bay D1, D2']])+tbl({t:'Serialized',sub:'Inventory labels in stock',g:'72px 1fr 76px 80px 60px 1fr',head:['Inventory #','Item SKU','Qty in stock','Cost per UoM','Bin','Lot number'],rows:rows.map(function(r,i){return [mo(r[0]),mo(r[1]),'<span class="mono" id="il-q'+i+'">'+pcs(r[2])+'</span>','<span class="mono" id="il-c'+i+'">'+cc(r[3])+'</span>',r[4],mo(r[5]),{c:i<2?'new':''}];})});}
 else{setNav({m:'pur',bc:['Purchasing',['Receiving','cb-rc'],'RCV-2051'],t:'Receive RCV-2051',chip:['c-info','In progress'],scr:'Receipt',back:1});h=ticket(k);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'op',target:function(){return $('o-op');},prompt:'Open the receiving ticket',where:function(){return ph()?'above':'left';},run:function(){S.k=1;render();},
 after:['Ordered in board feet','PO-6144 is in board feet: 6,000 bf of 2x10 and 6,400 bf of 2x12 expected.'],pc:'12,400 bf expected'},
{id:'a1',target:function(){return $('b-ac1');},prompt:'Accept the 2x10 line',where:function(){return ph()?'above':'left';},run:function(){S.k=2;render();},
 after:['Type board feet, stock shows pieces','2,000 bf at 20 bf = 1 pcs is 100 pcs in stock.'],pc:'2,000 bf is 100 pcs'},
{id:'s1',target:function(){return $('b-sp');},prompt:'Save and print',where:'above',run:function(){S.k=3;render();},
 after:['The label counts pieces','Label 50231 says 100 pcs. The ticket shows 2,000 of 6,000 bf.'],pc:'Label 50231, 100 pcs'},
{id:'a2',target:function(){return $('b-ac2');},prompt:'Accept the 2x12 line',where:function(){return ph()?'above':'left';},run:function(){S.k=4;render();},
 after:['Another size, another conversion','1,600 bf at 32 bf = 1 pcs is 50 pcs in stock.'],pc:'1,600 bf is 50 pcs'},
{id:'s2',target:function(){return $('b-sp');},prompt:'Save and print',where:'above',run:function(){S.k=5;render();},
 after:['Both lines received in pieces','Label 50232 says 50 pcs. The ticket shows 1,600 of 6,400 bf.'],pc:'Label 50232, 50 pcs'},
{id:'iv',target:function(){return $('t-inv');},prompt:'Open Inventory',where:'below',run:function(){S.k=6;render();},
 after:['Stock in pieces, cost per piece','100 pcs at $14.40 and 50 pcs at $25.92 a piece.'],pc:'$14.40 and $25.92 a piece'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
