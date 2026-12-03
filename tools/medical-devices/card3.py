"""Medical devices card 3: Build Steps & Operator Logs. A routed step rail for a work order, the kitting screen with
lots, the signed assembly step, the leak test result and the receipt into the hold location, with the operator log
that builds up as it goes, inside the app shell.
Start: the work order field prefilled with WO-0412 (read only) and no route shown. Walkthrough: Open work order (500
devices, routed steps kitting, assembly, testing, labeling, final inspection), Kit (five component lots), Sign off
(assembly as R. Alvarez, time and lots), Record result (500 tested, 497 pass, 3 fail), Receive (497 into the hold
location). The operator log ends with five steps, each with operator, time and lots. Counts in numbers_check.py."""
SUMMARY = 'Build Steps and Operator Logs (a work order opened with its routed steps, components kitted by lot, an assembly step signed by the operator, a leak test result recorded, and the passed devices received into hold)'
ARIA = 'Interactive product screen: open work order WO-0412 for 500 devices, kit the components by lot, sign off assembly as R. Alvarez, record the leak test, then receive 497 devices into the hold location'
STEPS = 5
STUDIO = dict(lede='A typical routed work order with an operator log, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Complaint trace report', 'Incoming inspection checklist', 'Device history summary', 'Supplier lot expiry alert'],
              built_on='Work orders, routings, lots and operators', change='Adds the report, check or alert you describe')
STORY = [('Work order', 'pro', 'field button', 'top'), ('Kitting', 'pro', 'step button', 'center left'),
         ('Assembly', 'pro', 'sign off button', 'right'), ('Testing', 'pro', 'primary button', 'bottom right'),
         ('Work order', 'pro', 'primary button', 'bottom')]

CSS = (
 '.rl{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;padding:10px 11px 11px;position:relative}'
 '.st{border:1px solid #E4E4E7;border-radius:8px;padding:7px 9px;display:flex;flex-direction:column;gap:2px;background:#fff;min-width:0;position:relative;font:inherit;color:#18181B;text-align:left}'
 '.st small{font-size:8.4px;color:#A1A1AA;font-family:var(--mn)}.st b{font-size:10px;font-weight:600;white-space:nowrap}.st span{font-size:8.8px;color:#71717A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.st.dn{background:#F0FDF4;border-color:#BBF7D0}.st.dn span{color:#166534}.st.rd{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.st.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 'button.st{cursor:pointer}button.st:hover,button.st.fakehover{background:#F4F4F5}button.st:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.lg .row{grid-template-columns:104px 84px 50px 1fr;font-size:9.8px;min-height:28px;white-space:nowrap}.lg .row.h{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}.lg .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}'
 '.kt .row{grid-template-columns:1fr 92px 84px 70px;font-size:9.8px;min-height:28px;white-space:nowrap}.kt .row>span:nth-child(n+3){text-align:right}.kt .row.h{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}.kt .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.sp{display:grid;grid-template-columns:1fr 214px;gap:10px}.sp>.cd{display:flex;flex-direction:column}'
 '.kvl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.95;white-space:nowrap;padding:0 11px}.kvl span:first-child{color:#71717A}.kvl span:last-child{font-family:var(--mn);font-weight:500}.kvl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.t4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:14px;font-weight:600;white-space:nowrap}.tile.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.tile.ok b{color:#166534}.tile.bad b{color:#B91C1C}.tile.hl{border-color:#FCD34D;background:#FFFBEB}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.ok{background:#F0FDF4}'
 '.sgn{display:flex;align-items:center;gap:10px;padding:9px 12px}.sgn .av{width:28px;height:28px;border-radius:50%;background:#18181B;color:#fff;display:grid;place-items:center;font-size:9.6px;font-weight:600;flex:none}.sgn .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.sgn .tx b{color:#18181B}'
 '.lnk{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;padding:0 13px;font:inherit;font-size:10px;font-weight:600;color:#18181B;cursor:pointer}.lnk:hover,.lnk.fakehover{background:#F4F4F5}.lnk:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:32px;padding:0 10px;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.4px;color:#18181B;text-align:left;border-left:0;border-right:0;border-bottom:0}'
 '.vl .vr:first-child{border-top:0}.vl .vr b{font-family:var(--mn);font-size:10.2px}.vl .vr small{color:#52525B;font-size:10px;font-family:var(--mn)}.vl .vr.dn small{color:#166534}.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr.rd{box-shadow:inset 3px 0 0 #18181B}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.shot.ph .lnk{height:40px;width:100%;font-size:11px}.shot.ph .act,.shot.ph .sgn{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .rl,.pg .st,.pg .row,.pg .tile,.pg .kvl,.pg .act,.pg .sgn,.pg .lnk,.pg .empt,.pg .vr,.pg .xw';
var QTY=500,PASS=497,FAIL=3;
var ROUTE=['Kitting','Assembly','Testing','Labeling','Final inspection'];
var KIT=[['Housing','MH-2210',500],['Tubing','TB-0907',500],['Connector','CN-3315',1000],['Flow sensor board','FB-1184',500],['Label','LB-0562',500]];
var LOG=[['Kitting','J. Moreno','07:42','MH-2210, TB-0907, CN-3315, FB-1184, LB-0562'],['Assembly','R. Alvarez','10:18','MH-2210, TB-0907, CN-3315, FB-1184'],['Testing','M. Chen','13:05','TB-0907, CN-3315, tester LT-02'],['Labeling','D. Okafor','14:20','LB-0562, PK-118'],['Final inspection','S. Patel','15:02','WO-0412, 497 devices']];
var S;
function done(){return [0,1,2,3,4].filter(function(i){return S.k>=[2,3,4,4,4][i];}).length;}
function field(){return fb({lab:'Work order',id:'iq',v:'WO-0412',b:'b-open',bt:'Open work order',done:S.k>0?'Opened':'',ctx:'Infusion set IS-200, 500 devices'});}
function stat(i){var k=S.k;if(k>=[2,3,4,4,4][i])return 'dn';if(i===k-1||(k===1&&i===0))return 'rd';return '';}
function rail(){return '<div class="cd"><div class="ct">Routed steps<span class="mut" style="font-weight:500">Each step is signed by the operator who did it</span></div><div class="rl">'+ROUTE.map(function(r,i){var s=stat(i),lab=s==='dn'?(LOG[i][1]+', '+LOG[i][2]):s==='rd'?'Ready':'Waiting',btn=S.k===1&&i===0;
 return '<'+(btn?'button type="button"':'div')+' class="st'+(s?' '+s:'')+'" id="'+(btn?'b-kit':'s-'+i)+'"><small>'+(i+1)*10+'</small><b>'+r+'</b><span>'+(btn?'Kit by lot':lab)+'</span></'+(btn?'button':'div')+'>';}).join('')+'</div></div>';}
function log(){var n=done(),r='<div class="cd lg"><div class="ct">Operator log<span class="mut" style="font-weight:500">WO-0412, Dec 2</span></div><div class="row h"><span>Step</span><span>Operator</span><span>Time</span><span>Lots</span></div>';
 if(!n)return r+'<div class="row"><span class="mut">No entries yet</span><span></span><span></span><span class="mut">Steps log here as they are signed</span></div></div>';
 return r+LOG.slice(0,n).map(function(x,i){return '<div class="row'+(i===n-1?' new':'')+'"><span>'+x[0]+'</span><span id="lg-'+i+'">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono mut" style="overflow:hidden;text-overflow:ellipsis">'+x[3]+'</span></div>';}).join('')+'</div>';}
function woCard(){return '<div class="cd"><div class="ct">WO-0412</div>'+[['Device','IS-200, rev F'],['Quantity','<span id="r-ord">'+QTY+'</span>'],['Due','Dec 9'],['Line','Clean room 2']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k<2||k===5){setNav({m:'pro',bc:k?['Production',['Work orders','cb-w'],'WO-0412']:['Production','Work orders'],t:k?'Work order WO-0412':'Work orders',chip:k===5?['c-warn','In hold, 497']:k?['c-info','Released']:null,scr:'Work order',back:P&&k?1:0});
  if(P){if(!k)h=field()+'<div class="empt"><b>Open the work order to see its steps</b><span>Kitting, assembly, testing, labeling and final inspection.</span></div>'+xw([['Line','Clean room 2'],['Shift','Day'],['Open orders','4']]);
   else if(k===1)h='<div class="cd vl">'+ROUTE.map(function(r,i){return i?'<div class="vr"><span>'+r+'</span><small>Waiting</small></div>':'<button type="button" class="vr rd" id="b-kit"><span>'+r+'</span><small>Kit by lot</small></button>';}).join('')+'</div>'+xw([['Quantity','500 devices'],['Due','Dec 9']]);
   else h='<div class="cd vl">'+LOG.map(function(x,i){return '<div class="vr dn"><span>'+x[0]+'</span><small id="lg-'+i+'">'+x[1]+', '+x[2]+'</small></div>';}).join('')+'</div><div class="g2"><div class="tile"><small>Passed</small><b>'+PASS+'</b></div><div class="tile hl"><small>Received to hold</small><b id="t-rcv">'+PASS+'</b></div></div>';}
  else if(!k)h=field()+'<div class="empt" style="padding:26px 14px"><b>No work order open</b><span>Open the work order to see its routed steps and the operator log.</span></div>'+
   '<div class="cd lg"><div class="ct">Work orders this week<span class="mut" style="font-weight:500">Clean room 2</span></div><div class="row h"><span>Work order</span><span>Device</span><span>Qty</span><span>Status</span></div>'+[['WO-0412','IS-200','500','Released, due Dec 9'],['WO-0419','IS-200','300','Scheduled, Dec 10'],['WO-0421','ES-120','800','Scheduled, Dec 11'],['WO-0424','KT-410','150','Waiting for parts'],['WO-0426','SS-060','400','Scheduled, Dec 14'],['WO-0428','CN-100','2,000','Scheduled, Dec 15']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+'</div>'+
   '<div class="cd lg"><div class="ct">Operators on shift</div>'+[['J. Moreno','Kitting','07:00'],['R. Alvarez','Assembly','07:00'],['M. Chen','Testing','09:00']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span class="mut">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mut">Trained on IS-200</span></div>';}).join('')+'</div>';
  else if(k===1)h=field()+rail()+'<div class="sp">'+log()+woCard()+'</div>'+'<div class="cd kt"><div class="ct">Components to kit<span class="mut" style="font-weight:500">From BOM rev F</span></div><div class="row h"><span>Part</span><span>Per device</span><span>Needed</span><span>Status</span></div>'+KIT.map(function(x){return '<div class="row"><span>'+x[0]+'</span><span class="mono">'+(x[2]/QTY)+'</span><span class="mono">'+n0(x[2])+'</span><span class="mut">To pick</span></div>';}).join('')+'</div>';
  else{var tl=[['Ordered',QTY],['Passed',PASS,'ok'],['Failed',FAIL,'bad'],['Received to hold','<span id="t-rcv">'+PASS+'</span>','hl']];
   h='<div class="t4">'+tl.map(function(x){return '<div class="tile in'+(x[2]?' '+x[2]:'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div>'+rail()+log()+'<div class="sp"><div class="cd act ok"><span class="tx">497 devices are in <b>FG-HOLD</b>, the finished goods hold location, until their release. The 3 failed devices are scrapped with their serials.</span></div>'+woCard()+'</div>';}}
 else if(k===2){setNav({m:'pro',bc:['Production',['WO-0412','cb-w'],'Kitting'],t:'WO-0412, kitting',chip:['c-ok','Kitted'],scr:'Kitting',back:1});
  if(P)h='<div class="cd vl">'+KIT.map(function(x){return '<div class="vr"><span>'+x[0].replace('Flow sensor board','Board')+' <b>'+x[1]+'</b></span><small>'+n0(x[2])+'</small></div>';}).join('')+'</div><div class="cd sgn"><button type="button" class="lnk" id="b-sign">Sign off assembly</button></div>';
  else h='<div class="cd kt"><div class="ct">Kitted by lot<span class="mut" style="font-weight:500">Picked from stock for 500 devices</span></div><div class="row h"><span>Part</span><span>Lot</span><span>Picked</span><span>Status</span></div>'+KIT.map(function(x,i){return '<div class="row new"><span>'+x[0]+'</span><span class="mono" id="k-'+i+'">'+x[1]+'</span><span class="mono">'+n0(x[2])+'</span><span><span class="ch c-ok">Picked</span></span></div>';}).join('')+'</div>'+
   '<div class="sp">'+log()+'<div class="cd"><div class="ct">Next step</div><div class="kvl"><span>Step</span><span>20, Assembly</span></div><div class="kvl"><span>Station</span><span>A2</span></div><div class="kvl"><span>Operator</span><span>R. Alvarez</span></div><div class="sgn"><span class="av">RA</span><button type="button" class="lnk" id="b-sign">Sign off</button></div></div></div>'+rail();}
 else if(k===3){setNav({m:'pro',bc:['Production',['WO-0412','cb-w'],'Assembly'],t:'WO-0412, assembly',chip:['c-ok','Signed'],scr:'Assembly',back:1});
  if(P)h='<div class="g2"><div class="tile"><small>Operator</small><b id="a-op">R. Alvarez</b></div><div class="tile"><small>Signed</small><b id="a-tm">Dec 2, 10:18</b></div><div class="tile"><small>Assembled</small><b>500</b></div><div class="tile"><small>Lots</small><b>4</b></div></div><div class="cd act"><button type="button" class="bt pri" id="b-test">Record leak test</button></div>'+xw([['Station','A2'],['Next','Leak test'],['Tester','LT-02']]);
  else h='<div class="cd sgn"><span class="av">RA</span><span class="tx">Assembly signed by <b id="a-op">R. Alvarez</b> at <b id="a-tm">Dec 2, 10:18</b>, station A2. 500 devices assembled from the lots below.</span><span class="ch c-ok">Signed</span></div>'+
   '<div class="cd kt"><div class="ct">Lots used in assembly</div><div class="row h"><span>Part</span><span>Lot</span><span>Used</span><span></span></div>'+KIT.slice(0,4).map(function(x){return '<div class="row new"><span>'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono">'+n0(x[2])+'</span><span></span></div>';}).join('')+'</div>'+
   '<div class="sp">'+log()+'<div class="cd"><div class="ct">Next step</div><div class="kvl"><span>Step</span><span>30, Testing</span></div><div class="kvl"><span>Test</span><span>Leak test</span></div><div class="kvl"><span>Operator</span><span>M. Chen</span></div><div class="kvl"><span>Tester</span><span>LT-02</span></div></div></div>'+
   '<div class="cd act"><span class="tx">Leak test all 500 devices on tester LT-02 and record the result against WO-0412.</span><button type="button" class="bt pri" id="b-test">Record result</button></div>';}
 else{setNav({m:'pro',bc:['Production',['WO-0412','cb-w'],'Testing'],t:'WO-0412, leak test',chip:['c-warn','3 failed'],scr:'Testing',back:1});
  var tl=[['Tested','<span id="t-tst">'+QTY+'</span>'],['Pass','<span id="t-pas">'+PASS+'</span>','ok'],['Fail','<span id="t-fail">'+FAIL+'</span>','bad'],['Next','Labeling']];
  if(P)h='<div class="g2">'+tl.map(function(x){return '<div class="tile'+(x[2]?' '+x[2]:'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div><div class="cd act"><button type="button" class="bt pri" id="b-rcv">Receive '+PASS+' into hold</button></div>'+xw([['Operator','M. Chen, 13:05'],['Hold location','FG-HOLD'],['Failed','Scrapped by serial']]);
  else h='<div class="t4">'+tl.map(function(x){return '<div class="tile in'+(x[2]?' '+x[2]:'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div>'+
   '<div class="sp"><div class="cd kt"><div class="ct">Failed devices<span class="mut" style="font-weight:500">Leak test, LT-02</span></div><div class="row h"><span>Serial</span><span>Reading</span><span>Limit</span><span>Result</span></div>'+[['SN-100117','4.8 kPa','3.0 kPa'],['SN-100203','3.6 kPa','3.0 kPa'],['SN-100266','5.1 kPa','3.0 kPa']].map(function(x){return '<div class="row new"><span class="mono">'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono mut">'+x[2]+'</span><span><span class="ch c-bad">Fail</span></span></div>';}).join('')+'</div>'+
   '<div class="cd"><div class="ct">Test record</div>'+[['Operator','M. Chen'],['Time','13:05'],['Tester','LT-02'],['Lots','TB-0907, CN-3315']].map(function(x){return '<div class="kvl up"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+log()+
   '<div class="cd act"><span class="tx">Labeling and final inspection are signed on the 497 that passed. Receive them into the hold location.</span><button type="button" class="bt pri" id="b-rcv">Receive</button></div>';}
 $('pg').innerHTML=h;}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('b-open');},prompt:'Open work order WO-0412',where:'below',run:function(){S.k=1;render();},
 after:['A lot run as a work order','WO-0412: 500 devices, routed through kitting, assembly, testing, labeling and final inspection.'],pc:'Work order opened'},
{id:'kit',target:function(){return $('b-kit');},prompt:'Kit the components',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Components kitted by lot','Housing, tubing, connector, board and label are picked for 500 devices, each from a named lot.'],pc:'Kitted by lot'},
{id:'sign',target:function(){return $('b-sign');},prompt:'Sign off as R. Alvarez',where:function(){return ph()?'above':'above';},run:function(){S.k=3;render();},
 after:['Signed by the operator','Assembly is signed by R. Alvarez at 10:18, with the four component lots used.'],pc:'Assembly signed'},
{id:'test',target:function(){return $('b-test');},prompt:'Record the leak test result',where:'above',run:function(){S.k=4;render();},
 after:['A test result against the lot','500 tested: 497 pass and 3 fail, recorded against WO-0412 with each failed serial.'],pc:'497 pass, 3 fail'},
{id:'rcv',target:function(){return $('b-rcv');},prompt:'Receive into hold',where:'above',run:function(){S.k=5;render();},
 after:['The record the lot leaves','497 devices are received into hold. The log shows five steps, each with operator, time and lots.'],pc:'497 into hold'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
