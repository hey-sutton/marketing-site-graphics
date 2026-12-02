"""Medical devices card 2: BOM Revisions & Cost. A multilevel BOM, a side by side revision compare, the builds made to
each revision, a cost roll up per level and a kit that combines two devices, inside the app shell.
Start: the device field prefilled with IS-200 (read only) and no BOM open. Walkthrough: Open BOM (rev F in levels:
housing assembly, tubing set, label and packaging, labor), Compare E and F (one line changes: tubing $2.86 to $3.11;
$12.74 against $12.99, difference $0.25), Show builds (rev E: WO-0398, rev F: WO-0412), Roll up cost (housing assembly
$5.60, tubing set $3.11, label and packaging $1.18, labor $3.10, $12.99 per device), Add kit (2 devices $25.48 + tray
$1.80 + instructions $0.40 = $27.68). Money in cents: see numbers_check.py."""
SUMMARY = 'BOM Revisions and Cost (an infusion set BOM opened in levels, revisions E and F compared line by line, the builds made to each revision, the cost rolled up per level, and a kit of two devices added)'
ARIA = 'Interactive product screen: open the BOM for infusion set IS-200, compare revision E with F, show the builds made to each, roll up the cost per device, then add a kit of two devices'
STEPS = 5
STUDIO = dict(lede='A typical BOM with revisions and cost, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Complaint trace report', 'Incoming inspection checklist', 'Device history summary', 'Supplier lot expiry alert'],
              built_on='BOMs, revisions, costs and work orders', change='Adds the report, check or alert you describe')
STORY = [('BOM', 'pro', 'field button', 'top'), ('Revision compare', 'pro', 'tab', 'top right'),
         ('Revision compare', 'pro', 'link button', 'center'), ('Cost roll up', 'pro', 'toolbar button', 'right'),
         ('Kit', 'pro', 'primary button', 'bottom right')]

CSS = (
 '.bom .row{grid-template-columns:1fr 78px 64px 92px;font-size:9.9px;min-height:28px;white-space:nowrap}.bom .row>span:nth-child(n+2){text-align:right}.bom .row.h{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}'
 '.bom .row .nm{display:flex;align-items:center;gap:6px;min-width:0}.bom .row .lv{font-family:var(--mn);font-size:8.4px;color:#71717A;border:1px solid #E4E4E7;border-radius:4px;padding:0 4px;line-height:15px;flex:none}'
 '.bom .row.l1 .nm{padding-left:16px}.bom .row.l2 .nm{padding-left:34px;color:#52525B}.bom .row.l0{font-weight:600}.bom .row.l0 .nm b{font-weight:600}.bom .row.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.bom .row.chg{background:#FFF7E6}.bom .row.chg span.up{color:#92400E;font-weight:600}.bom .row.tot{background:#FAFAFA;font-weight:600}'
 '.cmp .row{grid-template-columns:1fr 84px 84px 80px}'
 '.sp{display:grid;grid-template-columns:1fr 206px;gap:10px}.sp>.cd{display:flex;flex-direction:column}'
 '.kvl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.95;white-space:nowrap;padding:0 11px}.kvl span:first-child{color:#71717A}.kvl span:last-child{font-family:var(--mn);font-weight:500}.kvl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.tabs{display:flex;gap:4px;padding:6px 10px 0;border-bottom:1px solid #F0F0F1}.tab{border:0;background:none;font:inherit;font-size:9.8px;color:#71717A;padding:5px 8px 7px;border-bottom:2px solid transparent;cursor:pointer;white-space:nowrap}.tab.on{color:#18181B;font-weight:600;border-bottom-color:#18181B}.tab:hover,.tab.fakehover{color:#18181B;background:#F4F4F5;border-radius:5px 5px 0 0}.tab:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.lnk{border:1px solid #E4E4E7;border-radius:7px;background:#fff;height:28px;padding:0 11px;font:inherit;font-size:9.8px;font-weight:500;color:#18181B;cursor:pointer}.lnk:hover,.lnk.fakehover{border-color:#18181B;background:#F4F4F5}.lnk:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:14px;font-weight:600;white-space:nowrap}.tile.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.tile.hl{border-color:#FCD34D;background:#FFFBEB}'
 '.t4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}'
 '.bld{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px 11px 10px}.bld .bx{border:1px solid #E4E4E7;border-radius:7px;padding:6px 9px;display:flex;flex-direction:column;gap:1px}.bld .bx small{font-size:8.6px;color:#71717A}.bld .bx b{font-family:var(--mn);font-size:11px}.bld .bx span{font-size:9px;color:#52525B}.bld .bx.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.ok{background:#F0FDF4}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:32px;padding:0 10px;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.4px;color:#18181B;text-align:left}'
 '.vl .vr:first-child{border-top:0}.vl .vr b{font-family:var(--mn);font-size:10.2px}.vl .vr small{color:#52525B;font-size:10px;font-family:var(--mn)}.vl .vr.tot{background:#FAFAFA;font-weight:600}.vl .vr.l1{padding-left:22px}.vl .vr.chg{background:#FFF7E6}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.shot.ph .lnk,.shot.ph .tab{height:40px;width:100%;font-size:11px;border:1px solid #18181B;border-radius:7px;color:#18181B;font-weight:500}.shot.ph .act{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tabs,.pg .tab,.pg .lnk,.pg .row,.pg .tile,.pg .bx,.pg .kvl,.pg .act,.pg .empt,.pg .vr,.pg .xw';
var E=[['Housing','MH-2210',412],['Tubing','TB-0880',286],['Connector','CN-3315, 2 at $0.74',148],['Label','LB-0562',22],['Packaging','Pouch and carton',96],['Labor','Assembly and test',310]];
var F=E.map(function(x){return x[0]==='Tubing'?['Tubing','TB-0907',311]:x;});
var LV=[['Housing assembly','HA-210',[0,2]],['Tubing set','TS-115',[1]],['Label and packaging','LP-040',[3,4]],['Labor','Assembly and test',[5]]];
var KIT=[['Infusion set IS-200, rev E','2 at $12.74',2*1274],['Tray','TR-020',180],['Instructions for use','IFU-200',40]];
var S;
function c(n){return m2(n/100);}
function sum(a){return a.reduce(function(t,x){return t+x[2];},0);}
function lv(rev,i){return LV[i][2].reduce(function(t,j){return t+rev[j][2];},0);}
function field(){return fb({lab:'Device',id:'iq',v:'IS-200',b:'b-open',bt:'Open BOM',done:S.k>0?'Opened':'',ctx:'Infusion set, revision F released'});}
function tabs(on){return '<div class="tabs">'+[['BOM','t-bom'],['Compare E and F','t-cmp'],['Cost','t-cost']].map(function(x,i){return '<button type="button" class="tab'+(i===on?' on':'')+'" id="'+x[1]+'">'+x[0]+'</button>';}).join('')+'</div>';}
function tree(){var r='<div class="row h"><span>Part</span><span>Number</span><span>Qty</span><span>Rev</span></div><div class="row l0 in"><span class="nm"><span class="lv">0</span><b>Infusion set IS-200</b></span><span class="mono">IS-200</span><span class="mono">1</span><span class="mono">F</span></div>';
 var kids=[['Housing assembly','HA-210','1','C',[['Housing','MH-2210','1'],['Connector','CN-3315','2']]],['Tubing set','TS-115','1','D',[['Tubing','TB-0907','1']]],['Label and packaging','LP-040','1','B',[['Label','LB-0562','1'],['Pouch and carton','PK-118','1']]],['Labor','Assembly and test','0.2 h','']];
 kids.forEach(function(k){r+='<div class="row l1 in"><span class="nm"><span class="lv">1</span>'+k[0]+'</span><span class="mono">'+k[1]+'</span><span class="mono">'+k[2]+'</span><span class="mono">'+k[3]+'</span></div>';(k[4]||[]).forEach(function(p){r+='<div class="row l2 in"><span class="nm"><span class="lv">2</span>'+p[0]+'</span><span class="mono">'+p[1]+'</span><span class="mono">'+p[2]+'</span><span></span></div>';});});
 return r;}
function revs(){return '<div class="cd"><div class="ct">Revisions</div>'+[['F','Released Oct 20'],['E','Superseded'],['D','Superseded'],['Change','ECO-118, tubing']].map(function(x,i){return '<div class="kvl'+(i===0?' up':'')+'"><span>'+(i<3?'Rev '+x[0]:x[0])+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
function cmp(){var r='<div class="row h"><span>Line</span><span>Rev E</span><span>Rev F</span><span>Change</span></div>';
 E.forEach(function(x,i){var d=F[i][2]-x[2];r+='<div class="row'+(d?' chg':'')+'"><span class="nm">'+x[0]+'<span class="mut" style="font-weight:400">'+(d?x[1]+' to '+F[i][1]:F[i][1])+'</span></span><span class="mono"'+(d?' id="e-tub"':'')+'>'+c(x[2])+'</span><span class="mono"'+(d?' id="f-tub"':'')+'>'+c(F[i][2])+'</span><span class="mono'+(d?' up':' mut')+'">'+(d?'+'+c(d):'Same')+'</span></div>';});
 return r+'<div class="row tot"><span>Cost per device</span><span class="mono" id="e-tot">'+c(sum(E))+'</span><span class="mono" id="f-tot">'+c(sum(F))+'</span><span class="mono" id="d-tot">+'+c(sum(F)-sum(E))+'</span></div>';}
function builds(){return '<div class="cd"><div class="ct">Builds made to each revision</div><div class="bld"><div class="bx in"><small>Rev E</small><b id="b-e">WO-0398</b><span>Completed Sep 30</span></div><div class="bx in"><small>Rev F</small><b id="b-f">WO-0412</b><span>Completed Oct 28</span></div></div></div>';}
function roll(){var r='<div class="row h"><span>Level</span><span>Part</span><span>Lines</span><span>Cost</span></div><div class="row l0 in"><span class="nm"><span class="lv">0</span><b>Infusion set IS-200, rev F</b></span><span class="mono">IS-200</span><span class="mono">6</span><span class="mono" id="c-dev">'+c(sum(F))+'</span></div>';
 LV.forEach(function(l,i){r+='<div class="row l1 in"><span class="nm"><span class="lv">1</span>'+l[0]+'</span><span class="mono">'+l[1]+'</span><span class="mono">'+l[2].length+'</span><span class="mono" id="lv-'+i+'">'+c(lv(F,i))+'</span></div>';
  if(l[2].length>1)l[2].forEach(function(j){r+='<div class="row l2 in"><span class="nm"><span class="lv">2</span>'+F[j][0]+'</span><span class="mono">'+F[j][1].replace(/,.*/,'')+'</span><span class="mono">1</span><span class="mono">'+c(F[j][2])+'</span></div>';});});
 return r;}
function render(){var P=ph(),h='',k=S.k;
 if(k<2){setNav({m:'pro',bc:['Production','BOMs'].concat(k?['IS-200']:[]),t:k?'Infusion set IS-200':'BOMs',chip:k?['c-ok','Rev F released']:null,scr:'BOM'});
  if(P){h=k?'<div class="cd vl"><div class="vr tot"><span>Infusion set IS-200</span><small>Rev F</small></div>'+LV.map(function(l){return '<div class="vr l1"><span>'+l[0]+'</span><small>'+l[1]+'</small></div>';}).join('')+'</div><button type="button" class="tab" id="t-cmp">Compare E and F</button>'
   :field()+'<div class="empt"><b>Open a device to see its BOM</b><span>Levels, parts, revisions and cost.</span></div>'+xw([['Devices','4'],['Open changes','ECO-118'],['Kits','2']]);}
  else{h=field();
   if(k)h+='<div class="sp"><div class="cd bom">'+tabs(0)+tree()+'</div>'+'<div style="display:flex;flex-direction:column;gap:10px">'+revs()+'<div class="cd"><div class="ct">Where used</div>'+[['KT-410','Procedure kit'],['KT-415','Kit, sterile tray']].map(function(x){return '<div class="kvl"><span>'+x[1]+'</span><span>'+x[0]+'</span></div>';}).join('')+'</div></div></div>'+
    '<div class="cd bom"><div class="ct">Documents on rev F<span class="mut" style="font-weight:500">Released with the BOM</span></div>'+[['Assembly drawing','DWG-200','F'],['Work instruction','WI-200','F'],['Test specification','TS-200','F']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span class="mono">'+x[1]+'</span><span></span><span class="mono">'+x[2]+'</span></div>';}).join('')+'</div>';
   else h+='<div class="sp"><div class="empt"><b>No BOM open</b><span>Open a device to see its levels, parts and revisions.</span></div><div class="cd"><div class="ct">Open changes</div>'+[['ECO-118','Tubing'],['ECO-121','Label text']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+
    '<div class="cd bom"><div class="ct">Devices and kits<span class="mut" style="font-weight:500">BOMs by revision</span></div><div class="row h"><span>Item</span><span>Number</span><span>Levels</span><span>Rev</span></div>'+[['Infusion set','IS-200','3','F'],['Extension set','ES-120','2','C'],['Procedure kit','KT-410','2','E'],['Kit, sterile tray','KT-415','2','B'],['Sampling set','SS-060','2','D'],['Luer connector','CN-100','1','G'],['Drip chamber','DC-030','1','C'],['Spike set','SK-050','2','B']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono">'+x[2]+'</span><span class="mono">'+x[3]+'</span></div>';}).join('')+'</div>'+
    '<div class="cd bom"><div class="ct">Recent revisions<span class="mut" style="font-weight:500">Released this quarter</span></div>'+[['Extension set, label text','ES-120','Nov 14','C'],['Infusion set, tubing','IS-200','Oct 20','F'],['Luer connector, cap','CN-100','Oct 2','G']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span class="mono">'+x[1]+'</span><span class="mono mut">'+x[2]+'</span><span class="mono">'+x[3]+'</span></div>';}).join('')+'</div>';}}
 else if(k<4){setNav({m:'pro',bc:['Production',['BOMs','cb-b'],'IS-200','Compare'],t:'IS-200, rev E and rev F',chip:['c-warn','1 line changed'],scr:'Revision compare',back:P?1:0});
  if(P){if(k===2)h='<div class="cd vl"><div class="vr chg"><span>Tubing</span><small><span id="e-tub">'+c(286)+'</span> to <span id="f-tub">'+c(311)+'</span></small></div></div><div class="g2"><div class="tile"><small>Rev E</small><b id="e-tot">'+c(sum(E))+'</b></div><div class="tile hl"><small>Rev F</small><b id="f-tot">'+c(sum(F))+'</b></div></div><button type="button" class="lnk" id="b-bld">Show builds</button>'+xw([['Difference','+'+c(sum(F)-sum(E))],['Change','ECO-118']]);
   else h='<div class="cd vl"><div class="vr"><span>Rev E</span><b id="b-e">WO-0398</b></div><div class="vr"><span>Rev F</span><b id="b-f">WO-0412</b></div></div><button type="button" class="tab" id="t-cost">Roll up cost</button>'+xw([['Rev E built','Sep 30'],['Rev F built','Oct 28'],['Change','ECO-118']]);}
  else h='<div class="cd bom cmp">'+tabs(1).replace('Cost</button>','Roll up cost</button>')+cmp()+'</div><div class="sp">'+(k===3?builds():'<div class="cd act"><span class="tx">See which work orders were built to rev E and which to rev F.</span><button type="button" class="lnk" id="b-bld">Show builds</button></div>')+
   '<div class="cd"><div class="ct">ECO-118</div>'+[['Reason','Kink resistance'],['Approved','Oct 18'],['Effective','Rev F']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div></div>'+
   '<div class="cd bom"><div class="ct">Tubing change<span class="mut" style="font-weight:500">The only line that differs</span></div>'+[['Rev E','TB-0880','PVC tubing, 1.8 m',c(286)],['Rev F','TB-0907','PVC tubing, kink resistant, 1.8 m',c(311)]].map(function(x){return '<div class="row"><span>'+x[0]+', '+x[2]+'</span><span class="mono">'+x[1]+'</span><span></span><span class="mono">'+x[3]+'</span></div>';}).join('')+'</div>';}
 else if(k===4){setNav({m:'pro',bc:['Production',['BOMs','cb-b'],'IS-200','Cost'],t:'IS-200, cost per device',chip:['c-info','Rev F'],scr:'Cost roll up',back:P?1:0});
  if(P)h='<div class="cd vl">'+LV.map(function(l,i){return '<div class="vr"><span>'+l[0]+'</span><small id="lv-'+i+'">'+c(lv(F,i))+'</small></div>';}).join('')+'<div class="vr tot"><span>Per device</span><small id="c-dev">'+c(sum(F))+'</small></div></div><div class="cd act"><button type="button" class="bt pri" id="b-kit">Add kit</button></div>';
  else h='<div class="t4">'+[['Material',c(sum(F)-310)],['Labor',c(310)],['Cost per device',c(sum(F)),1],['Against rev E','+'+c(sum(F)-sum(E))]].map(function(x){return '<div class="tile in'+(x[2]?' hl':'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div><div class="cd bom">'+tabs(2)+roll()+'</div>'+
   '<div class="cd act"><span class="tx">Combine two infusion sets with a tray and instructions as procedure kit KT-410.</span><button type="button" class="bt pri" id="b-kit">Add kit</button></div>';}
 else{setNav({m:'pro',bc:['Production',['BOMs','cb-b'],'KT-410'],t:'Procedure kit KT-410',chip:['c-ok','Kit added'],scr:'Kit',back:1});
  if(P)h='<div class="cd vl">'+KIT.map(function(x,i){return '<div class="vr"><span>'+x[0].replace(', rev E','')+'</span><small id="k-'+i+'">'+c(x[2])+'</small></div>';}).join('')+'<div class="vr tot"><span>Kit cost</span><small id="k-tot">'+c(sum(KIT))+'</small></div></div>'+xw([['Devices','2 at rev E'],['Each','$12.74'],['Kit','KT-410']]);
  else h='<div class="t4">'+[['Devices in kit','2'],['Device cost',c(2*1274)],['Tray and instructions',c(220)],['Kit cost',c(sum(KIT)),1]].map(function(x){return '<div class="tile in'+(x[2]?' hl':'')+'"><small>'+x[0]+'</small><b>'+x[1]+'</b></div>';}).join('')+'</div>'+
   '<div class="cd bom"><div class="ct">KT-410 BOM<span class="mut" style="font-weight:500">Kit of two devices</span></div><div class="row h"><span>Line</span><span>Number</span><span>Qty</span><span>Cost</span></div><div class="row l0 in"><span class="nm"><span class="lv">0</span><b>Procedure kit KT-410</b></span><span class="mono">KT-410</span><span class="mono">1</span><span class="mono" id="k-tot">'+c(sum(KIT))+'</span></div>'+
   KIT.map(function(x,i){return '<div class="row l1 in"><span class="nm"><span class="lv">1</span>'+x[0]+'</span><span class="mono">'+(i?x[1]:'IS-200')+'</span><span class="mono">'+(i?'1':'2')+'</span><span class="mono" id="k-'+i+'">'+c(x[2])+'</span></div>';}).join('')+'</div>'+
   '<div class="sp"><div class="cd"><div class="ct">Kit record</div>'+[['Kit','KT-410, rev A'],['Device','IS-200 rev E, 2 at $12.74'],['Built as','One work order per kit'],['Status','Draft']].map(function(x){return '<div class="kvl"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>'+
   '<div class="cd"><div class="ct">Kits with IS-200</div>'+[['KT-410','Procedure kit'],['KT-415','Kit, sterile tray']].map(function(x){return '<div class="kvl"><span>'+x[1]+'</span><span>'+x[0]+'</span></div>';}).join('')+'</div></div>';}
 $('pg').innerHTML=h;}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'open',target:function(){return $('b-open');},prompt:'Open the IS-200 BOM',where:'below',run:function(){S.k=1;render();},
 after:['A device built in levels','IS-200 rev F: a housing assembly, a tubing set, label and packaging, and labor.'],pc:'BOM in levels'},
{id:'cmp',target:function(){return $('t-cmp');},prompt:'Compare rev E with rev F',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Compare two revisions','One line changes: tubing goes from $2.86 to $3.11. $12.74 against $12.99, a difference of $0.25.'],pc:'One line changed'},
{id:'bld',target:function(){return $('b-bld');},prompt:'Show builds',where:function(){return ph()?'above':'above';},run:function(){S.k=3;render();},
 after:['Builds made to each revision','WO-0398 was built to rev E and WO-0412 to rev F.'],pc:'Builds per revision'},
{id:'cost',target:function(){return $('t-cost');},prompt:'Roll up cost',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Cost per level, per device','Housing assembly $5.60, tubing set $3.11, label and packaging $1.18 and labor $3.10: $12.99 per device.'],pc:'Cost rolled up'},
{id:'kit',target:function(){return $('b-kit');},prompt:'Add a kit of two devices',where:'above',run:function(){S.k=5;render();},
 after:['A kit that combines two devices','KT-410: 2 devices at $12.74 ($25.48), a tray $1.80 and instructions $0.40, $27.68 a kit.'],pc:'Kit added'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
