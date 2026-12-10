"""Cold storage card 1: Receive a delivery against a purchase order. One purchase order from the Receiving list: Receive
creates a receiving ticket, one line is accepted on the Receive Items form with its lot, expiration date and bin, Save & Print
prints the pallet label, and Finish receiving closes the ticket while the purchase order stays open for the late line,
inside the app shell.
Start: Operations, Receiving, Awaiting Shipment tab (PO-3318, PO-3321, PO-3324, Received % 0% on all three). Walkthrough:
open PO-3318 (SA-14 60 cs, HB-16 40 cs, 100 cs expected), Receive (ticket RCV-0207, In progress), Accept on SA-14 (Receive Items
form: 60, lot MS-2611A, Feb 9, 2028, bin F1-03), Save & Print (label 71802, SA-14 60 of 60, HB-16 0 of 40), Finish receiving, Finish
this ticket (RCV-0207 Completed, PO-3318 on the Receiving In Progress tab at 50%: the list averages each line's share
received, (60 / 60 + 0 / 40) / 2). Labels follow the product: Receive, Accept, Reject, Receive Items, Save & Print, Finish
receiving, Finish this ticket, Close the purchase order. Sums in numbers_check.py."""
SUMMARY = 'Receive a delivery against a purchase order (a ticket, one line accepted with its lot, expiration and bin, the pallet label, and the late line left open)'
ARIA = 'Interactive product screen: open purchase order PO-3318, start receiving, accept the salmon line with its lot, expiration date and bin, print the pallet label, then finish the ticket and leave the purchase order open'
STEPS = 6
STUDIO = dict(lede='A typical receiving flow, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Lot format check at receiving', 'Short dated lot warning', 'Bin by item rule', 'Label with best by date'],
              built_on='Purchase orders, receiving tickets and labels', change='Adds the check, rule or label you describe')
STORY = [('Purchase order', 'pur', 'link', 'center left'), ('Receiving ticket', 'pur', 'header button', 'top right'),
         ('Receive items', 'pur', 'row button', 'center right'), ('Receiving ticket', 'pur', 'primary button', 'bottom right'),
         ('Receiving ticket', 'pur', 'header button', 'top right'), ('Receiving', 'pur', 'dialog button', 'bottom right')]

CSS = (
 '.shot.ph.nar .ff span{height:22px}.shot.ph.nar .ff{gap:4px 6px}'
 '.shot.ph.nar .vl .vr{min-height:26px}'
 '.shot.ph .opt:not(.on)>span{display:none}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:34px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.ff{display:grid;grid-template-columns:repeat(4,1fr);gap:8px 10px}.ff>div{display:flex;flex-direction:column;gap:3px;min-width:0}.ff small{font-size:8.8px;color:#71717A}.ff span{height:28px;display:flex;align-items:center;padding:0 9px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;font-size:10.2px;color:#27272A;white-space:nowrap;overflow:hidden}'
 '.ff span.m{font-family:var(--mn);font-size:10px}'
 '.opt{display:flex;flex-direction:column;gap:2px;border:1px solid #E4E4E7;border-radius:12px;padding:9px 12px;position:relative;background:#fff}.opt.on{border-color:#18181B}.opt b{font-size:10.6px}.opt span{font-size:9.6px;color:#52525B;padding-right:20px}'
 '.opt:after{content:"";position:absolute;right:12px;top:11px;width:11px;height:11px;border-radius:50%;border:1.5px solid #A1A1AA;box-sizing:border-box}.opt.on:after{border:3.5px solid #18181B}'
 '.lbl{border:1px solid #A1A1AA;border-radius:6px;background:#fff;padding:9px 12px;display:flex;flex-direction:column;gap:3px;font-size:9.8px;box-shadow:2px 2px 0 #E4E4E7}.lbl b{font-family:var(--mn);font-size:13px}'
 '.lbl div{display:flex;justify-content:space-between;gap:8px}.lbl small{font-size:8.6px;color:#71717A}'
 '.shot.ph .ff{grid-template-columns:repeat(3,1fr);gap:5px 6px}.shot.ph .ff span{height:26px;padding:0 6px;font-size:9.6px}.shot.ph .bdp{flex:1 1 auto}.shot.ph .opt{padding:6px 10px}.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .lbl{padding:6px 10px}'
 '.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var VEND='Marrowby Seafood',RCV='RCV-0207',PON='PO-3318';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fs,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .ff>div,.pg .opt,.pg .lbl,.pg .dh>*';
var L=[['SA-14','Salmon portions',60],['HB-16','Hash brown patties',40]];
var POS=[['PO-3318',VEND,2,'Sent'],['PO-3321','Dunmere Foods',1,'Open'],['PO-3324','Alderwick Produce',3,'Sent']];
['Harlow Bay','Kestrel Valley','Ostrander','Pine Ledger','Quillen','Rowan Ridge','Tamsin','Underhill','Vesper'].forEach(function(v,i){POS.push(['PO-33'+(27+i*3),v+(i%2?' Foods':' Farms'),1+i%4,i%3?'Sent':'Open']);});
var LOT='MS-2611A',EXP='Feb 9, 2028',BIN='F1-03',LAB='71802';
var S,WO={0:[['Open tickets','0']],1:[['Items','2']],2:[['Purchase order',PON]],4:[['Purchase order',PON]],6:[['Ticket',RCV+', Completed'],['Purchase order',PON+', still open']]};
wx([['Vendor',VEND],['Site','Pellow Creek, Dock 2'],['Carrier','Kettle Ridge Freight'],['Receiver','D. Okafor'],['Buyer','M. Ortiz'],['Payment terms','Net 30'],['Label printer','Dock 2'],['Currency','USD'],['Last receipt','Dec 8'],['Time zone','Central'],['Unit','cs'],['Ship to','Pellow Creek, Dock 2']]);
function tabs(on){return otabs(['All','Awaiting Shipment','Receiving In Progress','Received'],on);}
function pst(t){return cs(t==='Sent'?'c-info':'c-idle',t);}
function ful(k){return k===6?cs('c-warn','Receiving in progress'):cs('c-info','Awaiting shipment');}
function expTot(){return L.reduce(function(a,x){return a+x[2];},0);}
function got(i){return (S.k>=4&&i===0)?L[0][2]:0;}
function pct(){return Math.round(L.reduce(function(a,x,i){return a+got(i)/x[2]*100;},0)/L.length);}
function prog(i){return got(i)+' of '+L[i][2];}
function itemsTbl(ticket){return tbl({t:ticket?'Items on '+RCV:'Items',sub:ticket?'':'Expected today',g:ticket?'64px 1fr 64px 76px 116px':'70px 1fr 78px 86px',head:ticket?['Item','Vendor SKU','Expected','Progress','Actions']:['Item','Description','Expected','Progress'],
  rows:L.map(function(x,i){var done=got(i)===x[2];var r=ticket?[mo(x[0]),mo(x[0]+'-V'),mo(x[2]+' cs'),'<span class="mono" id="pr-'+i+'">'+prog(i)+'</span>',done?cs('c-ok','Accepted'):('<button type="button" class="bt"'+(i===0?' id="b-acc"':'')+'>Accept</button> <button type="button" class="bt">Reject</button>')]:[mo(x[0]),x[1],mo(x[2]+' cs'),'<span class="mono" id="pr-'+i+'">'+prog(i)+'</span>'];return r.concat([{c:ticket&&S.k===4&&i===0?'new ok':''}]);})});}
function fin(){return '<button type="button" class="bt'+(S.k===4?' pri':'')+'" id="b-fin">Finish receiving</button>';}
function lblCard(){return '<div class="lbl"><div><b id="lb-n">'+LAB+'</b><small>Printed label</small></div><div><span>SA-14, salmon portions</span><span class="mono" id="lb-q">'+L[0][2]+' cs</span></div><div><span>Lot <b style="font-size:10px" id="lb-lot">'+LOT+'</b></span><span>Bin <b style="font-size:10px" id="lb-bin">'+BIN+'</b></span></div><div><span>Expires <b style="font-size:10px" id="lb-exp">'+EXP+'</b></span></div></div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===6){var z=k===6;setNav({m:'pur',bc:['Operations','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});
  var rows=z?[POS[0]]:P?POS.slice(0,3):POS;
  if(P)h=(z?act('Receiving finished. '+RCV+' is Completed.','','ok'):'')+vl(rows.map(function(o){var me=o[0]===PON;return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',(z?cs('c-warn','Receiving in progress'):ful(0))+(me&&!z?'<button type="button" class="bt" id="l-po">Open</button>':'')];}))+(z?vl([['Received %',"<b id='pct'>"+pct()+'%</b>'],['Still expected','<b id="open-q">'+(L[1][2]-got(1))+'</b> cs of HB-16']]):'')+xw([]);
  else{if(z)h=act('Receiving finished. '+RCV+' is Completed. <b id="open-q">'+(L[1][2]-got(1))+'</b> cs of HB-16 are still expected on '+PON+'.','','ok');
   h+='<div class="cd tb" style="--g:64px 1fr 44px 70px 60px 128px">'+tabs(z?2:1)+'<div class="row h"><span>PO #</span><span>Vendor</span><span>Items</span><span>Received %</span><span>PO Status</span><span>Fulfillment status</span></div>'+
    rows.map(function(o,i){var me=o[0]===PON;return '<div class="row'+(z?' new':'')+'"><span>'+(me&&!z?'<button type="button" class="lk" id="l-po">'+o[0]+'</button>':mo(o[0]))+'</span><span>'+o[1]+'</span><span>'+mo(o[2])+'</span><span class="mono">'+(me&&z?'<span id="pct">'+pct()+'%</span>':'0%')+'</span><span>'+pst(o[3])+'</span><span>'+(z?ful(6):ful(0))+'</span></div>';}).join('')+
    '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+rows.length+' of '+rows.length+'</span></div></div>';}}
 else if(k===1){setNav({m:'pur',bc:['Operations',['Receiving','cb-rc'],PON],t:P?PON:'Purchase order '+PON,chip:['c-info','Sent'],scr:'Purchase order',back:1,pa:P?'':'<button type="button" class="bt pri" id="b-rcv">Receive</button>'});
  if(P)h=vl([['Vendor',VEND],['Expected','<b id="ex-t">'+expTot()+'</b> cs']].concat(L.map(function(x,i){return [x[0]+' <span class="mut">'+x[1].split(' ')[0]+'</span>','<span id="pr-'+i+'">'+prog(i)+'</span> cs'];})))+act('','<button type="button" class="bt pri" id="b-rcv">Receive</button>')+xw([]);
  else h=itemsTbl(false)+'<div class="two">'+kvc('Receiving',[['Expected total','<span id="ex-t">'+expTot()+'</span> cs'],['Tickets','None yet']])+kvc('Order',[['Payment terms','Net 30'],['Ship to','Pellow Creek, Dock 2'],['Buyer','M. Ortiz']])+'</div>';}
 else if(k===2||k===4){var d=k===4;setNav({m:'pur',bc:['Operations',['Receiving','cb-rc'],PON,'Receive '+RCV],t:P?RCV:'Receive '+RCV,chip:['c-info','In progress'],scr:'Receiving ticket',back:1,pa:P?'':fin()});
  if(P)h=(d?act('Receiving saved successfully.','','ok'):'')+vl(L.map(function(x,i){var dn=got(i)===x[2];return [x[0]+' <span class="mut">'+x[1].split(' ')[0]+'</span>',dn?'<span id="pr-'+i+'">'+prog(i)+'</span> '+cs('c-ok','Accepted'):'<span id="pr-'+i+'">'+prog(i)+'</span><button type="button" class="bt"'+(i===0?' id="b-acc"':'')+'>Accept</button>'];}))+(d?vl([['Label <b id="lb-n">'+LAB+'</b>','<span id="lb-q">60 cs</span>'],['Lot, bin','<span id="lb-lot">'+LOT+'</span>, <span id="lb-bin">'+BIN+'</span>'],['Expires','<span id="lb-exp">'+EXP+'</span>']])+act('','<button type="button" class="bt pri" id="b-fin">Finish receiving</button>'):'')+xw([]);
  else h=(d?act('Receiving saved successfully. Label '+LAB+' printed for SA-14.','','ok'):'')+itemsTbl(true)+(d?'<div class="two">'+lblCard()+kvc('Ticket '+RCV,[['Status','In progress'],['Purchase order',PON],['Receiver','D. Okafor']])+'</div>':kvc('Ticket '+RCV,[['Status','In progress'],['Purchase order',PON],['Vendor',VEND],['Receiver','D. Okafor']]));}
 else if(k===3){setNav({m:'pur',bc:['Operations',['Receiving','cb-rc'],PON,'Receive '+RCV,'Receive items'],t:P?RCV:'Receive '+RCV,chip:['c-info','In progress'],scr:'Receive items',back:1});
  var ffv=function(l,v,m){return '<div><small>'+l+'</small><span'+(m?' class="m" id="'+m+'"':'')+'>'+v+'</span></div>';};
  var body='<div class="ff">'+ffv('Quantity','60 cs','f-q')+ffv('Lot number',LOT,'f-lot')+ffv('Expiration date',EXP,'f-exp')+ffv('Bin',BIN,'f-bin')+ffv('Status','Active')+ffv('Package type','Pallet')+ffv('Labels','1')+'</div>';
  h='<div class="bdp">'+dlg({t:'Receive Items',sub:'SA-14, expected 60 cs',body:body,foot:'<button type="button" class="bt pri" id="b-sp">Save & Print</button>'})+'</div>';}
 else if(k===5){setNav({m:'pur',bc:['Operations',['Receiving','cb-rc'],PON,'Receive '+RCV],t:P?RCV:'Receive '+RCV,chip:['c-info','In progress'],scr:'Receiving ticket',back:1});
  var rc=L.map(function(x,i){return x[0]+' <b id="rc-'+i+'">'+(got(i)===x[2]?got(i)+' cs':got(i)+' of '+x[2]+' cs')+'</b>';});
  var body2=(P?'':'<span class="mut" style="font-size:9.6px">Finish just this ticket, or close the purchase order and every open ticket on it.</span>')+
   '<div class="opt on"><b>Finish this ticket</b><span>Marks '+RCV+' as completed. The purchase order stays open.</span></div>'+'<div class="opt"><b>Close the purchase order</b><span>Marks '+PON+' as received and closed, and completes every open receiving ticket on it.</span></div>'+
   '<div class="kvl" style="padding:0"><span>Received on '+PON+'</span><span>'+rc[0]+', '+rc[1]+'</span></div>';
  h='<div class="bdp">'+dlg({t:'Finish receiving',body:body2,foot:'<button type="button" class="bt pri" id="b-ft">Finish this ticket</button>'})+'</div>';}
 if(P&&h.indexOf('class="xw')<0&&h.indexOf('class="bdp')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'po',target:function(){return $('l-po');},prompt:'Open the purchase order',where:function(){return ph()?'above':'right';},run:function(){S.k=1;render();},
 after:['Two lines expected today','PO-3318 from Marrowby Seafood: 60 + 40 = 100 cases expected.'],pc:'PO-3318, 100 cs expected'},
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Receiving happens on a ticket','RCV-0207 is In progress. Each line has Accept and Reject.'],pc:'RCV-0207, In progress'},
{id:'acc',target:function(){return $('b-acc');},prompt:'Accept the salmon line',where:function(){return ph()?'above':'left';},run:function(){S.k=3;render();},
 after:['Lot, expiration and bin on one form','SA-14: 60 cases, lot MS-2611A, expires Feb 9, 2028, bin F1-03.'],pc:'Lot MS-2611A, bin F1-03'},
{id:'sp',target:function(){return $('b-sp');},prompt:'Save & Print',where:'above',run:function(){S.k=4;render();},
 after:['A pallet label with its expiration','Label 71802 printed. SA-14 is 60 of 60, HB-16 is 0 of 40.'],pc:'Label 71802, 60 of 60'},
{id:'fin',target:function(){return $('b-fin');},prompt:'Finish receiving',where:function(){return ph()?'above':'below';},run:function(){S.k=5;render();},
 after:['Finish the ticket, keep the PO open','Received on PO-3318: SA-14 60 cs, HB-16 0 of 40 cs.'],pc:'Finish this ticket or the PO'},
{id:'ft',target:function(){return $('b-ft');},prompt:'Finish this ticket',where:'above',run:function(){S.k=6;render();},
 after:['The late line stays open','RCV-0207 is Completed. 40 cases of HB-16 are still expected on PO-3318.'],pc:'40 cs still expected'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
