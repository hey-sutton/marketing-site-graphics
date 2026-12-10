"""Import and export card 1: Receive a container against one purchase order. One purchase order for one container,
received on a receiving ticket: a lot and a bin for each line, a short line and a line not loaded left open on the same
purchase order, inside the app shell.
Start: Operations, Receiving, Purchase orders sub tab, tab All (PO5133 to PO5114 and older). Walkthrough: the plus icon on
PO5120 (RCV5120-1, four lines, 590 cartons expected), Accept MG-12W (Receive Items, lot BF-2609, bin R-02-1, 180 ctn),
Accept MG-12S (96 of 120, 24 still expected), Accept BW-6W (150), Finish receiving (Finish this ticket, the PO stays
open), Receiving breadcrumb (PO5120 70%, Open, Receiving In Progress). Received % is the average of the line
percentages: (100 + 80 + 100 + 0) / 4 = 70. Each Accept and the Finish receiving click show their dialog for a moment,
then save. Sums in numbers_check.py."""
SUMMARY = 'Receive a container against one purchase order (a receiving ticket, a lot and a bin for each line, a short line and a line not loaded left open on the same purchase order)'
ARIA = 'Interactive product screen: create a receiving ticket for purchase order PO5120, receive three of its four lines with a lot and a bin each, finish the ticket, and see the purchase order still open at 70 percent'
STEPS = 6
STUDIO = dict(lede='A typical receiving screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Container count sheet', 'Short line alert to the buyer', 'Lot label layout', 'Bin by item rule'],
              built_on='Purchase orders, receiving tickets, lots and bins', change='Adds the sheet, alert or rule you describe')
STORY = [('Receiving', 'ops', 'icon button', 'center left'), ('Receive ticket', 'ops', 'row button', 'top right'),
         ('Receive Items', 'ops', 'inline button', 'center right'), ('Receive Items', 'ops', 'row button', 'bottom right'),
         ('Finish receiving', 'ops', 'header button', 'top right'), ('Receiving', 'ops', 'breadcrumb link', 'top left')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:36px}.tb.lf .row>span:nth-child(n){text-align:left}.red{color:#B91C1C}'
 '.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.pl{display:inline-grid;place-items:center;width:20px;height:20px;border:1px solid #D4D4D8;border-radius:5px;background:#fff;color:#52525B;font:inherit;font-size:12px;line-height:1;padding:0}button.pl{cursor:pointer;border-color:#18181B;color:#18181B}button.pl:hover,button.pl.fakehover{background:#F4F4F5}.dsh{display:inline-block;width:6px;height:1px;background:#A1A1AA;vertical-align:middle;margin-right:7px}'
 '.sn{display:inline-flex;align-self:flex-start;align-items:center;gap:7px;background:#18181B;color:#fff;border-radius:7px;font-size:10px;padding:6px 11px;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.sn svg{flex:none;color:#86EFAC}'
 '.pbr{display:inline-flex;align-items:center;gap:6px;font-family:var(--mn);font-size:9.4px}.pbr i{display:block;width:34px;height:5px;border-radius:3px;background:#E4E4E7;overflow:hidden;position:relative;flex:none}.pbr i b{position:absolute;left:0;top:0;bottom:0;background:#16A34A;border-radius:3px}.pbr.part i b{background:#D97706}'
 '.tb .row .cbn{height:24px;padding:0 8px;font-size:9.4px;margin-right:4px}.cbn[disabled]{opacity:.45;cursor:default}.cbn[disabled]:hover{background:#fff;border-color:#18181B}.pa .cbn{margin:0 0 0 6px}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.14);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:10px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}.dlg .sub{padding:8px 12px 0;font-size:9.8px;color:#52525B}'
 '.fg{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;padding:10px 12px}.fl small{display:block;font-size:8.8px;color:#71717A;margin-bottom:3px}.fl .in{display:block;border:1px solid #D4D4D8;border-radius:6px;padding:0 9px;height:26px;line-height:25px;font-family:var(--mn);font-size:10.4px;background:#fff;white-space:nowrap}.fl .hp{display:block;font-size:8.8px;color:#71717A;margin-top:2px}'
 '.opt{display:flex;gap:9px;align-items:flex-start;margin:0 12px 8px;padding:8px 10px;border:1px solid #E4E4E7;border-radius:8px;font-size:10px}.opt.on{border-color:#18181B;background:#FAFAFA}.opt .rd{flex:none;width:12px;height:12px;border:1.5px solid #A1A1AA;border-radius:50%;margin-top:1px}.opt.on .rd{border-color:#18181B;box-shadow:inset 0 0 0 2.5px #fff;background:#18181B}.opt b{display:block;font-weight:600}.opt span.d{display:block;color:#52525B;font-size:9.4px;margin-top:1px}'
 '.dim{display:flex;flex-direction:column;gap:10px;opacity:.4;pointer-events:none}.shot.ph .dim{display:none}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph button.pl{width:40px;height:30px;margin-left:6px}.shot.ph .dlg .ft .bt{height:40px;flex:1}.shot.ph .sn{font-size:10.4px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .sn,.pg .dlg,.pg .opt,.pg .fl';
var CAR='Calder Bay Shipping',TRK='CBS7741820',REF='BFC-40HC-2291',VEN='Brightfold Ceramics Co.';
var CK='<svg width="11" height="11" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 5.2l2 2 4-4.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var L=[['MG-12W','Mug, stoneware, white, 12 oz','BFC-MG12W',180,180,'BF-2609','R-02-1'],['MG-12S','Mug, stoneware, slate, 12 oz','BFC-MG12S',120,96,'BF-2610','R-02-2'],['BW-6W','Bowl, stoneware, white, 6 in','BFC-BW6W',150,150,'BF-2611','R-04-1'],['PL-10W','Plate, stoneware, white, 10 in','BFC-PL10W',140,0,'','']];
var LIST=[['PO5133','Orvane Enamel Works','1/25','Open','Awaiting Shipment'],['PO5129','Dovrell Cutlery Works','1/18','Open','Awaiting Shipment'],['PO5127','Orvane Enamel Works','1/6','Open','Shipped'],['PO5120',VEN,'12/9','Open','Shipped'],['PO5114','Orvane Enamel Works','12/22','Open','Shipped'],['PO5108','Tessaro Glass Works','11/24','Closed','Received'],['PO5101','Dovrell Cutlery Works','11/17','Closed','Received'],['PO5097','Orvane Enamel Works','11/9','Closed','Received'],['PO5090',VEN,'11/2','Closed','Received'],['PO5084','Tessaro Glass Works','10/27','Closed','Received'],['PO5077','Dovrell Cutlery Works','10/19','Closed','Received'],['PO5071','Orvane Enamel Works','10/12','Closed','Received']];
var S,WO={0:[['Sub tab','Purchase orders'],['Tab','All'],['Sort','PO # descending'],['Open POs','5']],1:[['Status','In progress'],['Created','Dec 10'],['Ordered','590 ctn'],['Lines','4']],2:[['Lot','BF-2609'],['Bin','R-02-1'],['Labels','1'],['Ordered','590 ctn']],3:[['Lot','BF-2610'],['Bin','R-02-2'],['Expected','120 ctn'],['Short','24 ctn']],4:[['Lot','BF-2611'],['Bin','R-04-1'],['Not loaded','PL-10W'],['Ordered','590 ctn']],5:[['Status','Completed'],['PO status','Open'],['Receiving','In Progress'],['Ordered','590 ctn']],6:[['Sub tab','Purchase orders'],['Ticket','RCV5120-1'],['Sort','PO # descending'],['Open POs','5']]};
(function(){for(var q in WO)WO[q]=WO[q].concat([['Location','Main warehouse'],['Assignee','M. Ferreira'],['Dock','Dock 2'],['Updated','Dec 10, 09:20']]);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function fst(t){return cs(t==='Received'?'c-ok':t==='Shipped'?'c-info':t==='Receiving In Progress'?'c-warn':'c-idle',t);}
function rec(i){var d=S.k>i+2||(S.k===i+2&&!S.m);return i<3&&d?L[i][4]:0;}
function recd(){return L.reduce(function(a,x,i){return a+rec(i);},0);}
function ord(){return L.reduce(function(a,x){return a+x[3];},0);}
function pct(i){return Math.floor(rec(i)*100/L[i][3]);}
function rpct(){return Math.floor(L.reduce(function(a,x,i){return a+pct(i);},0)/L.length);}
function snk(t){return '<div class="sn">'+CK+'<span>'+t+'</span></div>';}
function otabs(a,on){return '<div class="otabs">'+a.map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function pgb(i){var p=pct(i);return '<span class="pbr'+(p<100&&p>0?' part':'')+'"><i><b style="width:'+p+'%"></b></i>'+rec(i)+' of '+L[i][3]+'</span>';}
function listH(P,z){
 if(P)return vl(LIST.slice(0,5).map(function(o){var me=o[0]==='PO5120';return [o[0]+' <span class="mut">'+o[1].split(' ')[0]+'</span>',(me&&z?'<span class="mono" id="r-p">'+rpct()+'%</span> '+fst('Receiving In Progress'):fst(o[4]))+(me&&!z?'<button type="button" class="pl" id="o-p" aria-label="New receiving ticket">+</button>':'')];}))+xw([]);
 return '<div class="cd tb lf" style="--g:84px 52px 1fr 94px 62px 50px 116px">'+otabs(['Purchase orders','Receiving tickets','Transfer orders'],'Purchase orders')+'<div class="row h"><span>Receiving #</span><span>PO #</span><span>Vendor</span><span>Requested delivery</span><span>Received %</span><span>PO status</span><span>Fulfillment status</span></div>'+
  LIST.map(function(o){var me=o[0]==='PO5120',red=o[4]==='Received';return '<div class="row"><span>'+(me?(z?'<button type="button" class="lk">RCV5120-1</button>':'<span class="dsh"></span><button type="button" class="pl" id="o-p" aria-label="New receiving ticket">+</button>'):'<span class="dsh"></span><span class="pl" aria-hidden="true">+</span>')+'</span><span>'+mo(o[0])+'</span><span>'+o[1]+'</span><span>'+mo(o[2])+'</span><span>'+(me?'<span class="mono" id="r-p">'+rpct()+'%</span>':mo(red?'100%':'0%'))+'</span><span>'+cs(o[3]==='Open'?'c-info':'c-ok',o[3])+'</span><span>'+(me&&z?fst('Receiving In Progress'):fst(o[4]))+'</span></div>';}).join('')+
  '<div class="row" style="min-height:24px"><span class="mut" style="grid-column:1/-1;font-size:9px">1 to '+LIST.length+' of '+LIST.length+'</span></div></div>';}
function itemsT(){var done=S.k>=5;
 return tbl({t:'Items',sub:'<span id="i-t">'+recd()+' of '+ord()+' ctn received</span>',cl:'lf',g:'1fr 70px 58px 112px 52px 126px',head:['Item','Vendor SKU','Expected','Progress on PO','Progress','Actions'],rows:L.map(function(x,i){var r=rec(i);
  return [mo(x[0])+' '+x[1],mo(x[2]),mo(x[3]+' ctn'),pgb(i),'<span class="mono" id="g-'+i+'">'+r+' ctn</span>','<button type="button" class="cbn"'+(i<3&&!done?' id="a-'+i+'"':'')+(done?' disabled':'')+'>Accept</button><button type="button" class="cbn"'+(done?' disabled':'')+'>Reject</button>',{c:(S.k===i+2&&!S.m&&i<3)?'new':''}];})});}
function ticket(P){var done=S.k>=5,h='';
 if(P){h=vl(L.map(function(x,i){return [x[0]+' <span class="mut">of '+x[3]+'</span>','<span id="g-'+i+'" class="'+(i===3&&done?'red':'')+'">'+rec(i)+' ctn</span>'+(i<3&&!done?'<button type="button" class="bt" id="a-'+i+'">Accept</button>':'')];}).concat([['Received','<b id="i-t">'+recd()+' of '+ord()+'</b>','tot']]))+(done?act('RCV5120-1 is Completed. PO5120 stays open.','','ok'):act('','<button type="button" class="bt pri" id="b-fin">Finish receiving</button>'));return h+xw([]);}
 h=(S.sn&&!S.m?snk(S.sn):'')+'<div class="two">'+kvc('Vendor',[['Vendor',VEN],['PO','PO5120'],['Vendor reference number',REF]])+kvc('Receiving details',[['Carrier',CAR],['Tracking number',TRK],['Created','Dec 10']])+'</div>'+itemsT();
 if(done&&!S.m)h+=act('RCV5120-1 is Completed. PO5120 stays open: <b id="i-o">'+(ord()-recd())+'</b> ctn still expected.','','ok');return h;}
function recDlg(P,i){var x=L[i],big=i===0;
 if(P)return vl([['Receive Items',x[0]],['Quantity','<b>'+x[4]+' ctn</b> <small>Expected '+x[3]+'</small>'],['Lot number',x[5]],['Bin',x[6]],['Labels','1']])+act('','<button type="button" class="bt pri fakehover press">'+(big?'Save & Print':'Save')+'</button>')+xw([]);
 return '<div class="dlg"><div class="ct">Receive Items<span class="mut">'+x[0]+', '+x[1]+'</span></div><div class="fg"><div class="fl"><small>Quantity (ctn)</small><span class="in">'+x[4]+'</span><span class="hp">Expected '+x[3]+' ctn</span></div><div class="fl"><small>Lot number</small><span class="in">'+x[5]+'</span></div><div class="fl"><small>Bin</small><span class="in">'+x[6]+'</span></div><div class="fl"><small>Labels</small><span class="in">1</span></div></div><div class="ft"><button type="button" class="bt'+(big?'':' pri fakehover press')+'">Save</button><button type="button" class="bt'+(big?' pri fakehover press':'')+'">Save & Print</button></div></div><div class="dim">'+ticket(P)+'</div>';}
function finDlg(P){if(P)return vl([['Finish receiving','RCV5120-1'],['Finish this ticket','<b>selected</b>'],['Close the purchase order','']])+act('Marks RCV5120-1 as completed. The purchase order stays open.','')+act('','<button type="button" class="bt pri fakehover press">Finish this ticket</button>')+xw([]);
 return '<div class="dlg"><div class="ct">Finish receiving<span class="mut">PO5120</span></div><div class="sub">Finish just this ticket, or close the purchase order and every open ticket on it.</div><div style="height:8px"></div><div class="opt on"><i class="rd"></i><div><b>Finish this ticket</b><span class="d">Marks RCV5120-1 as completed. The purchase order stays open.</span></div></div><div class="opt"><i class="rd"></i><div><b>Close the purchase order</b><span class="d">Marks PO5120 as received and closed, and completes every open receiving ticket on it.</span></div></div>'+
  kv([['Received on PO5120','MG-12W 180 of 180, MG-12S 96 of 120, BW-6W 150 of 150, PL-10W 0 of 140']])+'<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri fakehover press">Finish this ticket</button></div></div><div class="dim">'+ticket(P)+'</div>';}
function render(){var P=ph(),h='',k=S.k,fin=k===5;
 if(k===0||k===6){setNav({m:'ops',bc:['Operations','Receiving'],t:'Receiving',chip:null,scr:'Receiving'});h=listH(P,k===6);}
 else{var pa='';if(!P){pa='<button type="button" class="cbn" disabled>Bulk receive</button>';if(!(fin&&!S.m))pa+='<button type="button" class="cbn'+(fin?' fakehover':'')+'" id="b-fin">Finish receiving</button>';}
  setNav({m:'ops',bc:['Operations',['Receiving','cb-rv'],'RCV5120-1'].concat(S.m?[fin?'Finish receiving':'Receive Items']:[]),t:'Receive RCV5120-1',chip:fin&&!S.m?['c-ok','Completed']:['c-warn','In progress'],scr:S.m?(fin?'Finish receiving':'Receive Items'):'Receive ticket',back:1,pa:pa});
  h=S.m?(fin?finDlg(P):recDlg(P,k-2)):ticket(P);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0,m:0,sn:''};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
function accept(i){return function(quick){S.k=i+2;S.sn='Marked this item as received.';if(quick){S.m=0;render();return;}S.m=1;render();later(function(){S.m=0;render();},1100);};}
var ST=[
{id:'new',target:function(){return $('o-p');},prompt:'Create the receiving ticket',where:function(){return ph()?'above':'right';},run:function(){S.k=1;S.m=0;S.sn='Receiving ticket created';render();},
 after:['One container, one purchase order','RCV5120-1 is open on PO5120: four lines, 590 cartons expected.'],pc:'RCV5120-1, 590 ctn expected'},
{id:'a0',target:function(){return $('a-0');},prompt:'Accept MG-12W',where:function(){return ph()?'above':'end';},run:accept(0),
 after:['A lot and a bin for every line','MG-12W: 180 cartons into lot BF-2609, bin R-02-1.'],pc:'MG-12W, lot BF-2609, bin R-02-1'},
{id:'a1',target:function(){return $('a-1');},prompt:'Accept MG-12S',where:function(){return ph()?'above':'end';},run:accept(1),
 after:['Short by 24, and it stays expected','MG-12S: 96 of 120 received, 24 cartons still expected.'],pc:'MG-12S, 96 of 120'},
{id:'a2',target:function(){return $('a-2');},prompt:'Accept BW-6W',where:function(){return ph()?'above':'end';},run:accept(2),
 after:['Three lines in, one still on the next boat','BW-6W: 150 received. PL-10W is still 0 of 140.'],pc:'BW-6W 150, PL-10W 0 of 140'},
{id:'fin',target:function(){return $('b-fin');},prompt:'Finish receiving',where:function(){return ph()?'above':'end';},run:function(quick){S.k=5;S.sn='Receiving finished';if(quick){S.m=0;render();return;}S.m=1;render();later(function(){S.m=0;render();},1150);},
 after:['Finish the ticket, keep the PO open','RCV5120-1 is Completed. PO5120 stays open.'],pc:'Ticket done, PO open'},
{id:'rv',target:function(){return ph()?$('bk'):$('cb-rv');},prompt:'Back to Receiving',where:'below',run:function(){S.k=6;S.m=0;S.sn='';render();},
 after:['70 percent in, the rest still open','PO5120 is Receiving In Progress: (100 + 80 + 100 + 0) / 4 = 70%.'],pc:'PO5120 at 70%, still open'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
