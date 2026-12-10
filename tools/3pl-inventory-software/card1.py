"""3PL card 1: Keep each client's stock in its own bins, and move a pallet into a client's bin. Bins are named with a
client code, so each client's stock sits in its own bins: Inventory, Bins tab, one bin opens to its labels, a pallet that
is still on the receiving dock is moved into the client's bin with Move inventory (scan the label, scan the bin), inside
the app shell. Start: Inventory, Bins tab, five bins. Walkthrough: ALD-A01 bin contents (240 + 180 + 96 ea on 3 labels),
the + 2 menu on DOCK-01, Move, scan label 71388 (Chai blend 200 g, 120 ea, from DOCK-01), scan ALD-A01 (the move is
saved at once, Undo scan offered). Labels follow the product: the Bins tab columns Bin, Description, Location, Items; the
bin contents columns Item, Label, Lot number, Qty in stock; the Move inventory dialog. Sums in numbers_check.py."""
SUMMARY = 'Keep each client\'s stock in its own bins (a client bin opened label by label, a pallet on the dock found in the Items menu, then moved into the client bin with Move inventory: scan the label, scan the bin)'
ARIA = 'Interactive product screen: open client bin ALD-A01, open the items on the receiving dock, then use Move to scan a pallet label and the client bin so the pallet is moved'
STEPS = 5
STUDIO = dict(lede='A typical client bin setup, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Client code on bin labels', 'Client field on each label', 'Bin by client rule', 'Slow mover list'],
              built_on='Bins, labels and inventory', change='Adds the field, rule or list you describe')
STORY = [('Bin contents', 'inv', 'row link', 'center left'), ('Bins', 'inv', 'inline button', 'center right'),
         ('Move inventory', 'inv', 'header button', 'top right'), ('Item scanned', 'inv', 'field', 'center'),
         ('Move saved', 'inv', 'field', 'bottom')]

CSS = (
 '.otabs,.mt{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}'
 '.otabs .bt{align-self:center;height:24px;padding:0 12px;font-size:10px;margin-bottom:2px}'
 '.bl .row>span:nth-child(3){text-align:left}.tb .row{min-height:30px}.tb .row .bt{padding:3px 9px;font-size:9.6px}.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.mw{display:flex;justify-content:flex-end}.amn{width:190px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08);display:flex;flex-direction:column}'
 '.amn button{border:0;background:none;font:inherit;font-size:10px;color:#18181B;text-align:left;height:26px;padding:0 8px;border-radius:5px}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.12);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:9px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}'
 '.dlg .nv{display:flex;align-items:center;gap:8px;padding:4px 12px}.dlg .nv small{font-size:9px;color:#71717A;width:44px}.dlg .nv span{font-family:var(--mn);font-size:10.6px;height:28px;line-height:26px;padding:0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#F4F4F5;color:#52525B;width:170px;white-space:nowrap}'
 '.dlg .nv span.ph{color:#A1A1AA}.dlg .nv span.go{background:#fff;border-color:#18181B;color:#18181B}.dlg .empt{margin:6px 12px;padding:10px 12px}.dlg .it{margin:4px 12px;border:1px solid #E4E4E7;border-radius:8px;padding:6px 10px;display:flex;justify-content:space-between;gap:8px;font-size:10px}.dlg .it b{font-size:10.6px}.dlg .it small{display:block;font-size:9px;color:#71717A;margin-top:1px}'
 '.dim{opacity:.4}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act{flex-wrap:wrap}.shot.ph .act .tx{flex:1 1 100%}.shot.ph .amn{width:100%;padding:5px 4px}.shot.ph .amn button{height:36px;font-size:11px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var LOC='Kestrel Point DC';
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .dlg,.pg .amn>*,.pg .lk,.pg .nv,.pg .empt,.pg .it';
var BINS=[['ALD-A01','Alder Finch tea',3],['ALD-A02','Alder Finch gift sets',2],['TDW-B01','Tidewell mugs',2],['BRM-C01','Bramblewick pet treats',4],['DOCK-01','Receiving dock',2],['ALD-A03','Alder Finch overflow',1],['TDW-B02','Tidewell gift boxes',2],['TDW-B03','Tidewell overflow',1],['BRM-C02','Bramblewick toys',3],['BRM-C03','Bramblewick overflow',2],['QC-01','Quality hold',1],['DOCK-02','Outbound dock',1],['PACK-01','Pack station',2],['ALD-A04','Alder Finch samples',2],['QC-02','Damage hold',1],['PACK-02','Pack station two',1]];
var ALD=[['Green tea tin 50 g','71204','GT-2411',240],['Chai blend 200 g','71209','CB-2410',180],['Tea sampler box','71215','SB-2411',96]];
var DOCK=['Chai blend 200 g','Ceramic mug 12 oz'];
var MV=['Chai blend 200 g','71388','CB-2411',120];
var S,WO={0:[['Client codes','ALD, TDW, BRM']],1:[['Client','Alder Finch Tea'],['Bin','ALD-A01']],2:[['Dock bins','DOCK-01, DOCK-02']],3:[['Scan','Label, then bin']],4:[['Label','71388'],['Lot','CB-2411']],5:[['Label','71388'],['Lot','CB-2411'],['Client bin','ALD-A01']]};
(function(){var x=[['Site',LOC],['Bin tracking','On'],['Dock bins','DOCK-01, DOCK-02'],['Aisles','A to C'],['Bins','16'],['Pick faces','A, B, C'],['Scanner','Handheld 04'],['Printer','Dock label printer'],['Shift','Day'],['Updated','Dec 9, 09:20'],['Receiving dock','DOCK-01'],['Staging','PACK-01']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function tabs(){return '<div class="otabs">'+['Items','Serialized','Bins','Adjustments','Transfer orders','Transferred items'].map(function(t){return '<span'+(t==='Bins'?' class="on"':'')+'>'+t+'</span>';}).join('')+'<span class="grow"></span><button type="button" class="bt" id="b-mv">Move</button></div>';}
function binTbl(){return '<div class="cd tb bl" style="--g:100px 1fr 120px 56px"><div class="row h"><span>Bin</span><span>Description</span><span>Location</span><span>Items</span></div>'+BINS.map(function(b){
 var first=b[0]==='ALD-A01',dock=b[0]==='DOCK-01';
 return '<div class="row"><span>'+(first?'<button type="button" class="lk mono" id="b-a01">'+b[0]+'</button>':mo(b[0]))+'</span><span>'+b[1]+'</span><span>'+LOC+'</span><span>'+(dock?'<button type="button" class="lk" id="b-dock">+ '+b[2]+'</button>':'+ '+b[2])+'</span></div>';}).join('')+'</div>';}
function menu(){return '<div class="mw"><div class="amn" role="menu">'+DOCK.map(function(n){return '<button type="button">'+n+'</button>';}).join('')+'</div></div>';}
function contents(){return '<div class="cd dlg tb" style="--g:1fr 70px 76px 84px"><div class="ct">'+'ALD-A01<span class="mut">'+LOC+'</span></div><div class="row h"><span>Item</span><span>Label</span><span>Lot number</span><span>Qty in stock</span></div>'+
 ALD.map(function(x,i){return '<div class="row new"><span>'+x[0]+'</span><span>'+mo(x[1])+'</span><span>'+mo(x[2])+'</span><span class="mono" id="c-q'+i+'">'+x[3]+' ea</span></div>';}).join('')+'<div class="ft"><button type="button" class="bt">Close</button></div></div>';}
function mvdlg(k){var got=k>=4,done=k===5,al=done?act('Label #<b id="m-l">'+MV[1]+'</b> has been moved to location <b id="m-t">ALD-A01</b>','<button type="button" class="bt" id="b-undo">Undo scan</button>','ok'):'';
 return '<div class="cd dlg"><div class="ct">Move inventory</div>'+al+
  (got?'<div class="it"><span><b>'+MV[0]+'</b><small>Label #'+MV[1]+', lot '+MV[2]+'</small></span><span class="mono" id="m-q">'+MV[3]+' ea</span></div>':'<div class="empt"><b>Scan to select item to move</b></div>')+
  '<div class="nv"><small>Label</small><span'+(got?'':' class="ph go" id="f-lb"')+'>'+(got?MV[1]:'Scan label')+'</span></div>'+
  '<div class="nv"><small>From</small><span id="m-f">'+(got?'DOCK-01':'')+'</span></div>'+
  '<div class="nv"><small>To</small><span'+(got&&!done?' class="ph go" id="f-to"':'')+'>'+(got&&!done?'Scan bin':'')+'</span></div><div class="ft"><button type="button" class="bt">Close</button></div></div>';}
function pvl(rows,mv){return vl(rows)+(mv?act('','<button type="button" class="bt" id="b-mv">Move</button>'):'');}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===2){setNav({m:'inv',bc:['Inventory','Bins'],t:'Inventory',chip:null,scr:'Bins'});
  if(P)h=pvl(BINS.slice(0,5).filter(function(b){return k===0||b[0]==='ALD-A01'||b[0]==='DOCK-01';}).map(function(b){var f=b[0]==='ALD-A01',d=b[0]==='DOCK-01';return [b[0]+' <span class="mut">'+b[1].split(' ')[0]+'</span>','+ '+b[2],'','',f?'b-a01':(d?'b-dock':'')];}),1)+(k===2?menu():'')+xw([]);
  else h=tabs()+binTbl()+(k===2?menu():'');}
 else if(k===1){setNav({m:'inv',bc:['Inventory','Bins','ALD-A01'],t:'Inventory',chip:null,scr:'Bin contents',back:1});
  if(P)h=vl([['ALD-A01','<span class="mut">'+LOC+'</span>','tot']].concat(ALD.map(function(x,i){return [x[0]+' <span class="mut">'+x[1]+'</span>','<span id="c-q'+i+'">'+x[3]+' ea</span>','new'];})))+vl([['DOCK-01 <span class="mut">Receiving dock</span>','<button type="button" class="lk" id="b-dock">+ 2</button>']])+xw([]);
  else h=contents()+'<div class="dim">'+binTbl()+'</div>';}
 else{setNav({m:'inv',bc:['Inventory','Bins','Move inventory'].concat(k===4?['Label #'+MV[1]]:(k===5?['Moved to ALD-A01']:[])),t:'Inventory',chip:null,scr:k===3?'Move inventory':(k===4?'Item scanned':'Move saved'),back:1});
  if(P)h=(k===5?act('Label #<b id="m-l">'+MV[1]+'</b> has been moved to location <b id="m-t">ALD-A01</b>','<button type="button" class="bt" id="b-undo">Undo scan</button>','ok'):'')+
   vl((k===4?[['Item','<b>'+MV[0]+'</b>'],['Qty','<span id="m-q">'+MV[3]+' ea</span>']]:(k===5?[]:[['Scan to select item to move','']])).concat([['Label',k===4?MV[1]:(k===5?'':'Scan label'),'','',k<4?'f-lb':''],['From','<span id="m-f">'+(k===4?'DOCK-01':'')+'</span>'],['To',k===4?'Scan bin':(k===5?'':'Scan bin'),'','',k===4?'f-to':''],]))+xw([]);
  else h=mvdlg(k)+'<div class="dim">'+binTbl()+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'a01',target:function(){return $('b-a01');},prompt:'Open the client bin',where:function(){return ph()?'above':'right';},run:function(){S.k=1;render();},
 after:['One client\'s bin, label by label','ALD-A01 holds three labels of Alder Finch tea: 240, 180 and 96 ea.'],pc:'3 labels in ALD-A01'},
{id:'dock',target:function(){return $('b-dock');},prompt:'Open the dock items',where:function(){return ph()?'above':'left';},run:function(){S.k=2;render();},
 after:['A pallet is still on the dock','DOCK-01 holds Chai blend 200 g and Ceramic mug 12 oz.'],pc:'A pallet is on the dock'},
{id:'mv',target:function(){return $('b-mv');},prompt:'Open Move',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Scan the label, then the bin','Move inventory asks for the label first, then the bin.'],pc:'Scan the label, then the bin'},
{id:'lb',target:function(){return $('f-lb');},prompt:'Scan the pallet label',where:function(){return ph()?'above':'right';},run:function(){S.k=4;render();},
 after:['The label says where it is now','Label #71388 is Chai blend 200 g, 120 ea, in DOCK-01.'],pc:'Label 71388, in DOCK-01'},
{id:'to',target:function(){return $('f-to');},prompt:'Scan the client bin',where:function(){return ph()?'above':'right';},run:function(){S.k=5;render();},
 after:['Into the client\'s bin, one scan','Label #71388 is moved to ALD-A01 at once, with no review step.'],pc:'Moved to ALD-A01'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
