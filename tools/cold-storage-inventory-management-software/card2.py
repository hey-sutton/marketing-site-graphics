"""Cold storage card 2: Count a freezer by bin. One bin loaded with its labels and lots, the counts entered against the
system quantity, the variance per label, a review with the reason Cycle Count, then the adjustments in the ledger,
inside the app shell.
Start: Inventory, Adjust, the bin field prefilled with F3-04 (read only). Walkthrough: Load Bin (3 labels, 48 + 64 + 30 =
142 cs), Enter Counts (45 + 64 + 32 = 141 cs, variance -3, 0, +2), Review (2), reason Cycle Count (CT-40 388 to 385,
FF-30 210 to 212), Apply (2) (the ledger). Sums in numbers_check.py."""
SUMMARY = 'Count a freezer by bin (one bin loaded with its labels and lots, counts against the system, the variance per label, the reason Cycle Count, and the adjustments in the ledger)'
ARIA = 'Interactive product screen: load bin F3-04, enter the counts for its three labels, review the two that are off, choose the reason Cycle Count, then apply and see both adjustments in the ledger'
STEPS = 5
STUDIO = dict(lede='A typical bin count, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Count schedule by bin', 'Variance over 5% alert', 'Second count rule', 'Count sheet by aisle'],
              built_on='Bins, labels, lots and adjustments', change='Adds the schedule, alert or rule you describe')
STORY = [('Adjust', 'inv', 'field button', 'top'), ('Bin count', 'inv', 'inline button', 'top right'),
         ('Review', 'inv', 'line button', 'bottom left'), ('Review', 'inv', 'segment', 'center left'),
         ('Ledger', 'inv', 'primary button', 'bottom right')]

CSS = (
 '.red{color:#B91C1C}.grn{color:#166534}.fs{display:flex;gap:18px;font-size:10px;white-space:nowrap}.fs small{display:block;font-size:8.8px;color:#71717A;margin-bottom:1px}'
 '.ct .bt{margin-left:auto;padding:3px 10px;font-size:9.6px}.ct{display:flex;align-items:center;gap:6px}.rs{display:flex;align-items:center;gap:10px;padding:9px 12px;font-size:10px;color:#52525B}'
 '.shot.ph .rs{padding:0;flex-direction:column;align-items:stretch;gap:4px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .fs,.pg .ct,.pg .tile,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .rs';
var BIN=[['LB-68120','CT-40','Chicken thighs, 40 lb case','OP-1022','Apr 22, 2027',48,45],['LB-68207','SH-12','Shrimp, raw, 12 x 2 lb','CV-0930','Mar 30, 2027',64,64],['LB-68311','FF-30','Fries, 6 x 5 lb','HM-1015','Oct 15, 2027',30,32]];
var OH={'CT-40':388,'FF-30':210};
var OLD=[['Dec 7','F3-02','SH-12','CV-0930',1,'Cycle Count','T. Okafor'],['Dec 6','F3-01','CT-40','OP-0917',-2,'Damaged','M. Ruiz'],['Dec 5','F2-06','GP-20','TR-2609D',-1,'Cycle Count','T. Okafor']];
var S,WO={0:[['Counted by','T. Okafor'],['Device','Handheld 03'],['Adjustments this week','6'],['Reasons','Cycle Count, Damaged, Expired'],['Last adjustment','Dec 7, F3-02'],['Units','cs']],1:[['Bin','F3-04'],['Type','Bin'],['Labels','3'],['Counted by','T. Okafor'],['Device','Handheld 03'],['Units','cs'],['Lots','OP-1022, CV-0930, HM-1015']],2:[['Bin','F3-04'],['Labels off','2'],['Net','-1 cs'],['Counted by','T. Okafor'],['Device','Handheld 03'],['Units','cs']],3:[['Bin','F3-04'],['Reason','Needed'],['Adjustments','2'],['CT-40','48 to 45'],['FF-30','30 to 32'],['SH-12','64, no change'],['Counted by','T. Okafor'],['Device','Handheld 03'],['Units','cs']],4:[['Bin','F3-04'],['CT-40 on hand','388 to 385'],['FF-30 on hand','210 to 212'],['Counted by','T. Okafor'],['Units','cs']],5:[['Bin F3-04','141 cs'],['Net','-1 cs'],['Posted','Dec 8, 11:05'],['Posted by','T. Okafor'],['Deleted','Never'],['Units','cs']]};
(function(){var x=[['Warehouse','Main warehouse'],['Site','Pellow Creek'],['Updated','Dec 8, 11:05']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function sg(n){return (n>0?'+':'')+n;}
function sys(){return BIN.reduce(function(a,b){return a+b[5];},0);}
function cnt(){return BIN.reduce(function(a,b){return a+b[6];},0);}
function vr(b){return b[6]-b[5];}
function adj(){return BIN.filter(function(b){return vr(b);});}
function f1(){return fb({lab:'Scan bin',id:'iq',v:'F3-04',b:'b-ld',bt:'Load Bin',done:S.k>0?'Loaded':'',ctx:'One bin at a time'});}
function seg3(){return seg([['Cycle Count','s-cc'],['Damaged'],['Expired']],S.k>3?0:-1);}
function adjRows(P){return adj().map(function(b,i){var v=vr(b);return P?[b[1]+' <span class="mono">'+b[3]+'</span>',b[5]+' to '+b[6]+' <span class="'+(v<0?'red':'grn')+'">'+sg(v)+'</span>',v<0?'hot':'']:[mo(b[0]),mo(b[1]),mo(b[3]),mo(b[5]),mo(b[6]),'<span class="mono '+(v<0?'red':'grn')+'">'+sg(v)+'</span>',S.k>3?cs('c-info','Cycle Count'):cs('c-warn','Needed'),{c:v<0?'hot':''}];});}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'inv',bc:['Inventory','Adjust'],t:'Adjust',chip:null,scr:'Adjust'});
  var rows=OLD.map(function(o){return [mo(o[0]),mo(o[1]),mo(o[2]),mo(o[3]),'<span class="mono '+(o[4]<0?'red':'grn')+'">'+sg(o[4])+'</span>',o[5],mo(o[6],'mut')];});
  if(P)h=f1()+vl(OLD.map(function(o){return [o[1]+' <span class="mut">'+o[2]+'</span>',sg(o[4])+' '+o[5]];}))+xw([]);
  else h=f1()+tl([['Adjustments this week','6'],['Cycle Count','4'],['Damaged','1'],['Expired','1']])+tbl({t:'Recent adjustments',g:'44px 44px 46px 62px 40px 1fr 64px',head:['Date','Bin','SKU','Lot','Qty','Reason','User'],rows:rows})+
   tbl({t:'F3 bins',g:'60px 60px 1fr 90px',head:['Bin','Labels','Items','Last adjusted'],rows:[[mo('F3-01'),mo('2'),'CT-40, GP-20',mo('Dec 6')],[mo('F3-02'),mo('3'),'SH-12, BB-10, CT-40',mo('Dec 7')],[mo('F3-03'),mo('2'),'DM-10, FF-30',mo('Nov 28')],[mo('F3-04'),mo('3'),'CT-40, SH-12, FF-30',mo('Nov 21')]]})+
   '<div class="two">'+kvc('Reasons',[['Cycle Count','Counted on the floor'],['Damaged','Cartons written off'],['Expired','Past the expiration']])+kvc('Count',[['Counted by','T. Okafor'],['Device','Handheld 03'],['Site','Main warehouse']])+'</div>';}
 else if(k<3){var dn=k===2;setNav({m:'inv',bc:['Inventory',['Adjust','cb-ad'],'F3-04'],t:'Bin F3-04',chip:dn?['c-warn','Needs Review']:['c-idle','Counting'],scr:'Bin count',back:1});
  var tt=[['Labels','3'],['System','<span id="t-sys">'+sys()+'</span>'],['Counted','<span id="t-cnt">'+(dn?cnt():0)+'</span>',dn?'':'hl'],['Variance','<span id="t-var">'+(dn?sg(cnt()-sys()):'0')+'</span>',dn?'bad':'']];
  if(P){h=(dn?g2(tt.slice(1)):'')+vl(BIN.map(function(b,i){var v=vr(b);return [b[1]+' <span class="mono">'+b[3]+'</span>',dn?b[5]+' to <b>'+b[6]+'</b> <span class="'+(v<0?'red':v?'grn':'mut')+'" id="v-'+i+'">'+sg(v)+'</span>':b[5]+' cs',dn&&v<0?'hot':''];}));
   h+=dn?act('','<button type="button" class="cbn" id="b-rv">Review (2)</button>'):act('','<button type="button" class="bt" id="b-ec">Enter Counts</button>');h+=xw([]);}
  else{h='<div class="fs">'+[['Bin','F3-04'],['Type','Bin'],['Site','Main warehouse'],['Counted by','T. Okafor']].map(function(x){return '<span><small>'+x[0]+'</small>'+x[1]+'</span>';}).join('')+'</div>'+tl(tt);
   h+=tbl({t:'Labels in F3-04'+(dn?'':'<button type="button" class="bt" id="b-ec">Enter Counts</button>'),g:'44px 1fr 64px 56px 46px 50px 52px',head:['SKU','Item','Label #','Lot','System','Counted','Variance'],rows:BIN.map(function(b,i){var v=vr(b);return [mo(b[1]),b[2],mo(b[0]),mo(b[3]),mo(b[5]),dn?mo(b[6]):'','<span class="mono '+(v<0?'red':v?'grn':'mut')+'" id="v-'+i+'">'+(dn?sg(v):'')+'</span>',{c:dn?(v<0?'hot new':'new'):''}];}).concat([['Total','','','','<span class="mono">'+sys()+'</span>','<span class="mono">'+(dn?cnt():'')+'</span>','',{c:'tot'}]])});
   h+=dn?act('2 labels differ from the system: CT-40 is 3 cases short and FF-30 has 2 extra. Review them before anything posts.','<button type="button" class="cbn" id="b-rv">Review (2)</button>'):act('Count each label in the bin. The system quantity is shown so a short or extra case stands out.','');
   h+=tbl({t:'Lots in this bin',g:'60px 1fr 90px 70px',head:['Lot','Item','Expires','Received'],rows:BIN.map(function(b){return [mo(b[3]),b[2],mo(b[4]),mo(b[3]==='OP-1022'?'Oct 22':b[3]==='CV-0930'?'Sep 30':'Oct 15')];})});}}
 else if(k<5){var rd=k===4;setNav({m:'inv',bc:['Inventory',['Adjust','cb-ad'],'F3-04','Review'],t:'Review adjustments',chip:['c-warn','Needs Review'],scr:'Review',back:1});
  var ap=rd?'<button type="button" class="bt pri" id="b-ap">Apply (2)</button>':'';
  if(P)h=vl(adjRows(true))+'<div class="rs">'+seg3()+'</div>'+(rd?act('',ap):'')+xw([]);
  else{h=tbl({t:'Adjustments',sub:'Bin F3-04',g:'64px 44px 60px 48px 52px 52px 1fr',head:['Label #','SKU','Lot','System','Counted','Change','Reason'],rows:adjRows(false)})+
   '<div class="cd rs"><span>Reason</span>'+seg3()+'</div>';
   h+=kvc('After apply',[['CT-40 on hand','388 to 385'],['FF-30 on hand','210 to 212'],['Bin F3-04','142 to 141 cs']])+(rd?act('Both changes post with the reason Cycle Count, under your name and the time.',ap):act('Every adjustment needs a reason. Choose one for both lines.',''));
   h+=kvc('Not changed',[['SH-12, CV-0930','64 counted, 64 in the system']]);}}
 else{setNav({m:'inv',bc:['Inventory',['Adjustments','cb-aj'],'Ledger'],t:'Adjustment ledger',chip:['c-ok','Recorded'],scr:'Ledger',back:1});
  var tt=[['CT-40 on hand','<span id="oh-ct">'+(OH['CT-40']+vr(BIN[0]))+'</span>'],['FF-30 on hand','<span id="oh-ff">'+(OH['FF-30']+vr(BIN[2]))+'</span>'],['Bin F3-04','<span id="bn">'+cnt()+'</span>'],['Net change','<span id="nt">'+sg(cnt()-sys())+'</span>']];
  var nw=adj().map(function(b){var v=vr(b);return [mo('Dec 8'),mo('F3-04'),mo(b[1]),mo(b[3]),'<span class="mono '+(v<0?'red':'grn')+'">'+sg(v)+'</span>','Cycle Count',mo('T. Okafor','mut'),{c:'new'}];});
  if(P)h=g2(tt)+vl(adj().map(function(b){return [b[1]+' <span class="mono">F3-04</span>',sg(vr(b))+' Cycle Count','ok'];}))+xw([]);
  else h=tl(tt)+tbl({t:'Ledger',sub:'Newest first',g:'44px 44px 46px 62px 40px 1fr 64px',head:['Date','Bin','SKU','Lot','Qty','Reason','User'],rows:nw.concat(OLD.slice(0,2).map(function(o){return [mo(o[0]),mo(o[1]),mo(o[2]),mo(o[3]),'<span class="mono '+(o[4]<0?'red':'grn')+'">'+sg(o[4])+'</span>',o[5],mo(o[6],'mut')];}))})+
   act('Adjustments are never deleted. A wrong count is fixed with another adjustment, so the ledger shows every change.','','ok')+kvc('This count',[['Bin','F3-04, 3 labels'],['Counted','141 of 142 cs'],['Posted','Dec 8, 11:05']]);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'ld',target:function(){return $('b-ld');},prompt:'Load the bin',where:'below',run:function(){S.k=1;render();},
 after:['Three labels in the bin, 142 cases','F3-04 holds CT-40, SH-12 and FF-30, each with its lot: 48 + 64 + 30 = 142 cases.'],pc:'3 labels, 142 cases'},
{id:'ec',target:function(){return $('b-ec');},prompt:'Enter the counts',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Two labels are off','Counted 45 + 64 + 32 = 141 cases. CT-40 is -3, FF-30 is +2.'],pc:'141 counted, 2 labels off'},
{id:'rv',target:function(){return $('b-rv');},prompt:'Review the two changes',where:'above',run:function(){S.k=3;render();},
 after:['Nothing posts without a review','CT-40 48 to 45 and FF-30 30 to 32. Each needs a reason.'],pc:'2 changes to review'},
{id:'cc',target:function(){return $('s-cc');},prompt:'Choose Cycle Count',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Reason coded before anything posts','Cycle Count on both. CT-40 goes from 388 to 385, FF-30 from 210 to 212.'],pc:'Reason: Cycle Count'},
{id:'ap',target:function(){return $('b-ap');},prompt:'Apply the count',where:'above',run:function(){S.k=5;render();},
 after:['Every correction stays in the ledger','Two Cycle Count entries for F3-04, with user and time. The bin now holds 141 cases.'],pc:'2 entries in the ledger'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
