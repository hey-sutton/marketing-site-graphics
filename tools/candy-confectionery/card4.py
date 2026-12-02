"""Candy and confectionery card 4: Cook, Cure & Pack Runs. A step rail (cook, cure, pack) with target against actual,
a finished stock tile and the ingredient deductions list, inside the app shell.
Start: MO 3308 with three steps, cook open and empty, cure and pack locked; the actual after cook field is prefilled with
392.0 kg (read only). Walkthrough: Log cook (yield 98.0%), Start cure (24 hours), Pack (1,960 bags of 200 g in 490 kits
of 4), Close order (the kits enter stock as a new lot and the ingredients are deducted). Weights are held in tenths of a
kg. Numbers are asserted in numbers_check.py."""
SUMMARY = 'Cook, Cure and Pack Runs (a gummy manufacturing order with its cook logged against target, the cure started, the batch packed into bags and retail kits, then finished stock and ingredient deductions posted)'
ARIA = 'Interactive product screen: log 392.0 kg after the cook on MO 3308 against a 400.0 kg target for a 98.0% yield, start the 24 hour cure, pack 1,960 bags into 490 kits, then post finished stock and ingredient deductions'
STEPS = 4
STUDIO = dict(lede='A typical cook, cure and pack order, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a quality check step', 'Log scrap at packing', 'Change the cure time', 'Add a kit type'],
              built_on='Manufacturing orders, BOMs, lots and stock', change='Steps, fields and rules')
STORY = [('Manufacturing order', 'pro', 'field button', 'top'), ('Manufacturing order', 'pro', 'step action', 'center'),
         ('Manufacturing order', 'pro', 'step action', 'right'), ('Manufacturing order', 'pro', 'primary button', 'bottom left')]

CSS = (
 '.rl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.sp{border:1px solid #E4E4E7;border-radius:8px;background:#fff;display:flex;flex-direction:column;min-width:0;transition:opacity .3s}'
 '.sp .sh{display:flex;align-items:center;gap:7px;height:34px;padding:0 10px;border-bottom:1px solid #F0F0F1;font-weight:600;font-size:10.6px}.sp .sh i{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:9px;font-weight:600;background:#F4F4F5;color:#52525B;flex:none}'
 '.sp.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.sp.on .sh i{background:#18181B;color:#fff}.sp.ok .sh i{background:#DCFCE7;color:#166534}.sp.lk{background:#FAFAFA}.sp.lk .sh{color:#A1A1AA}'
 '.sp .sh .ch{margin-left:auto}.sp .bd{padding:6px 10px 9px;display:flex;flex-direction:column;gap:1px;flex:1}'
 '.kl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.85;white-space:nowrap}.kl span:first-child{color:#71717A}.kl span:last-child{font-family:var(--mn);font-weight:500}.kl.big span:last-child{font-size:12px;font-weight:600}.kl .nl{color:#A1A1AA;font-family:Inter,sans-serif;font-weight:400}'
 '.sp .act{margin-top:auto;padding-top:6px}.sp .act .bt{width:100%;height:30px;font-size:10.2px}.lkn{margin-top:auto;font-size:9px;color:#A1A1AA;padding-top:6px;display:flex;align-items:center;gap:5px}'
 '.sp.new,.row.new,.fs.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.bt2{display:grid;grid-template-columns:200px 1fr;gap:10px}.fs{display:flex;flex-direction:column}.fs .bx{padding:10px 11px;display:flex;flex-direction:column;gap:3px;flex:1}.fs .bx small{font-size:8.9px;color:#71717A}.fs .bx b{font-family:var(--mn);font-size:20px;font-weight:600;letter-spacing:-.02em}.fs .bx .sub{font-size:9.6px;color:#52525B}'
 '.fs .bx .nl{font-size:9.6px;color:#A1A1AA;line-height:1.45}.fs .ft{padding:8px 11px;border-top:1px solid #F0F0F1}.fs .ft .bt{width:100%;height:30px;font-size:10.2px}'
 '.dd .row{grid-template-columns:1fr 90px 80px;font-size:9.9px;min-height:29px;white-space:nowrap}.dd .row span:nth-child(n+2){text-align:right;font-family:var(--mn)}.dd .row.tot{font-weight:600;background:#FAFAFA}.dd .row .nl{color:#A1A1AA;font-family:Inter,sans-serif}'
 '.mo .row{grid-template-columns:110px 1fr;font-size:9.8px;min-height:28px}.mo .row span:first-child{color:#71717A}'
 '.vs .st{display:flex;align-items:center;gap:9px;padding:6px 10px;border-top:1px solid #F0F0F1;min-height:44px}.vs .st:first-child{border-top:0}.vs .st i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:9.4px;font-weight:600;background:#F4F4F5;color:#52525B;flex:none}'
 '.vs .st.on i{background:#18181B;color:#fff}.vs .st.ok i{background:#DCFCE7;color:#166534}.vs .st.lk{color:#A1A1AA}.vs .st .tx{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.3}.vs .st .tx b{font-size:10.8px}.vs .st .tx small{font-size:9.6px;color:#71717A;font-family:var(--mn);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.vs .st .bt{height:40px;padding:0 14px;font-size:11px}'
 '.shot.ph .fs .ft .bt,.shot.ph .bt.wide{height:40px;width:100%;font-size:11px}.shot.ph .dd .row{grid-template-columns:1fr 84px;min-height:27px;font-size:10.2px}.shot.ph .dd .row>span:nth-child(3){display:none}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:5px 9px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:12.5px;font-weight:600}'
 '.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}.shot.ph.nar .vs .st{min-height:42px;padding:4px 10px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .sp,.pg .ct,.pg .row,.pg .fs,.pg .st,.pg .tile,.pg .xw,.pg .wide';
var TGT=4000,ACT=3920,BAG=200,KIT=4,CURE=24;
var DED=[['Sugar',1600],['Glucose syrup',1400],['Gelatin',400],['Flavor and color',600]];
var S;
function kg(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' kg';}
function yld(){return (Math.round(ACT*1000/TGT)/10).toFixed(1)+'%';}
function bags(){return Math.floor(ACT*100/BAG);}
function kits(){return Math.floor(bags()/KIT);}
function dtot(){var t=0;DED.forEach(function(d){t+=d[1];});return t;}
var LOCK='<svg width="10" height="10" viewBox="0 0 12 12" fill="none" aria-hidden="true"><rect x="2.5" y="5.5" width="7" height="5" rx="1" stroke="currentColor" stroke-width="1.2"/><path d="M4 5.5V4a2 2 0 0 1 4 0v1.5" stroke="currentColor" stroke-width="1.2"/></svg>';
function kl(a,b,id,big){return '<div class="kl'+(big?' big':'')+'"><span>'+a+'</span><span'+(id?' id="'+id+'"':'')+'>'+b+'</span></div>';}
function nl(t){return '<span class="nl">'+t+'</span>';}
function cook(){var d=S.k>0;return '<div class="sp '+(d?'ok':'on')+'"><div class="sh"><i>1</i>Cook<span class="ch '+(d?'c-ok':'c-info')+'">'+(d?'Done':'Open')+'</span></div><div class="bd">'+kl('Target',kg(TGT))+kl('Actual',d?kg(ACT):nl('Not logged'),'k-act')+kl('Yield',d?yld():nl('After the cook'),'k-yld',d)+kl('Kettle','Kettle 2')+'</div></div>';}
function cure(){var st=S.k===0?'lk':S.k===1?'on':'ok',a=S.k>1;return '<div class="sp '+st+(S.k===1?' new':'')+'"><div class="sh"><i>2</i>Cure<span class="ch '+(S.k===0?'c-idle':a?'c-ok':'c-info')+'">'+(S.k===0?'Locked':a?(S.k>2?'Done':'Curing'):'Ready')+'</span></div><div class="bd">'+kl('Cure time',CURE+' hours','k-cure')+kl('Room','Starch room C')+kl('Trays',S.k>0?kg(ACT):nl('From the cook'))+
 (S.k===0?'<div class="lkn">'+LOCK+'Opens when the cook is logged</div>':S.k===1?'<div class="act"><button type="button" class="bt pri" id="b-cure">Start cure</button></div>':kl('Started','Today'))+'</div></div>';}
function pack(){var st=S.k<2?'lk':S.k===2?'on':'ok';return '<div class="sp '+st+(S.k===2?' new':'')+'"><div class="sh"><i>3</i>Pack<span class="ch '+(S.k<2?'c-idle':S.k===2?'c-info':'c-ok')+'">'+(S.k<2?'Locked':S.k===2?'Ready':'Done')+'</span></div><div class="bd">'+
 kl('Bags, 200 g',S.k>2?n0(bags()):nl('After the cure'),'k-bags',S.k>2)+kl('Target',n0(TGT*100/BAG)+' bags')+kl('Retail kits of 4',S.k>2?n0(kits()):nl('After bagging'),'k-kits',S.k>2)+
 (S.k<2?'<div class="lkn">'+LOCK+'Opens after the cure</div>':S.k===2?'<div class="act"><button type="button" class="bt pri" id="b-pack">Pack</button></div>':'')+'</div></div>';}
function stock(){var h='<div class="cd fs'+(S.k>3?' new':'')+'"><div class="ct">Finished stock<span class="ch '+(S.k>3?'c-ok':'c-idle')+'">'+(S.k>3?'New lot':'Not posted')+'</span></div><div class="bx">';
 if(S.k>3)h+='<small>Lot GM-3308, retail kits</small><b id="f-kits">'+n0(kits())+'</b><span class="sub">kits of 4, '+n0(bags())+' bags of 200 g</span>';
 else h+='<small>Sour gummy rings, retail kit</small><span class="nl">The packed kits enter stock as a new lot when the order closes.</span>';
 h+='</div>'+(S.k===3?'<div class="ft"><button type="button" class="bt pri" id="b-close">Close order</button></div>':'')+'</div>';return h;}
function deds(){var P=ph(),h='<div class="cd dd"><div class="ct">Ingredient deductions<span class="mut" style="font-weight:500">'+(S.k>3?'For '+kg(TGT)+' of BOM':'Posts when the order closes')+'</span></div>'+(P?'':'<div class="row h"><span>Ingredient</span><span>Deducted</span><span>Lot</span></div>');
 DED.forEach(function(d,i){h+='<div class="row'+(S.k>3?' new':'')+'"><span>'+d[0]+'</span><span id="d-'+i+'">'+(S.k>3?kg(d[1]):'<span class="nl">Pending</span>')+'</span><span class="mut">'+['SUG-7731','GLU-2204','GEL-1185','FLV-0630'][i]+'</span></div>';});
 if(S.k>3)h+='<div class="row tot"><span>Total</span><span id="d-tot">'+kg(dtot())+'</span><span></span></div>';return h+'</div>';}
function field(){return fb({lab:'Actual after cook',id:'iq',v:'392.0',u:'kg',b:'b-cook',bt:'Log cook',done:S.k>0?'Logged':'',ctx:'MO 3308, gummy batch, target 400.0 kg'});}
function vstep(n,name,st,sub,btn){return '<div class="st '+st+'"><i>'+n+'</i><span class="tx"><b>'+name+'</b><small>'+sub+'</small></span>'+(btn||'')+'</div>';}
function render(){var P=ph(),h='',done=S.k>3;
 setNav({m:'pro',bc:['Production',['Manufacturing orders','cb-mo'],done?['MO 3308','cb-m']:'MO 3308'].concat(done?['Stock and deductions']:[]),t:P&&done?'Stock and deductions':'MO 3308, sour gummy rings',chip:done?['c-ok','Closed']:S.k>0?['c-info','In progress']:['c-idle','Released'],scr:done?'Stock and deductions':'Manufacturing order',back:P&&done?1:0});
 if(P){if(done){h='<div class="g2"><div class="tile"><small>New lot GM-3308</small><b id="f-kits">'+n0(kits())+' kits</b></div><div class="tile"><small>Bags of 200 g</small><b>'+n0(bags())+'</b></div></div>'+deds();}
  else{h=(S.k===0?field():'')+'<div class="cd vs">'+vstep(1,'Cook',S.k>0?'ok':'on',S.k>0?kg(ACT)+' of '+kg(TGT)+', yield <span id="k-yld">'+yld()+'</span>':'Target '+kg(TGT)+', not logged')+
   vstep(2,'Cure',S.k===0?'lk':S.k===1?'on':'ok',CURE+' hours'+(S.k>1?', started':''),S.k===1?'<button type="button" class="bt pri" id="b-cure">Start cure</button>':'')+
   vstep(3,'Pack',S.k<2?'lk':S.k===2?'on':'ok',S.k>2?'<span id="k-bags">'+n0(bags())+'</span> bags, <span id="k-kits">'+n0(kits())+'</span> kits':'200 g bags, kits of 4',S.k===2?'<button type="button" class="bt pri" id="b-pack">Pack</button>':'')+'</div>';
   if(S.k===3)h+='<button type="button" class="bt pri wide" id="b-close">Close order</button>';
   if(S.k<3)h+=xw(S.k===0?[['Order','MO 3308'],['Product','Sour gummy rings'],['Kettle','Kettle 2']]:[['Target',kg(TGT)],['Kettle','Kettle 2'],['Cure room','Starch room C']]);}}
 else{h=field()+'<div class="rl">'+cook()+cure()+pack()+'</div><div class="bt2">'+stock()+deds()+'</div>';
  h+='<div class="cd mo"><div class="ct">Order MO 3308<span class="mut" style="font-weight:500">Gummy line</span></div>'+[['Product','Sour gummy rings, retail kit'],['BOM','GR-11, gummy mass with sour coating'],['Steps','Cook, cure, pack'],['Released by','Production team']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
 $('pg').innerHTML=h;}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'cook',target:function(){return $('b-cook');},prompt:'Log the cook at 392.0 kg',where:'below',run:function(){S.k=1;render();},
 after:['Cook, cure and pack on one order','MO 3308 logs the cook: 392.0 kg against a 400.0 kg target, a 98.0% yield. The cure step opens next.'],pc:'One manufacturing order'},
{id:'cure',target:function(){return $('b-cure');},prompt:'Start the cure',where:'below',run:function(){S.k=2;render();},
 after:['Yield recorded after the cook','98.0% yield is on the order, and the cure starts its 24 hours in starch room C.'],pc:'Yield after cook'},
{id:'pack',target:function(){return $('b-pack');},prompt:'Pack the batch',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Packed into bags and kits','392.0 kg packs into 1,960 bags of 200 g against a 2,000 bag target, then 490 retail kits of 4 bags.'],pc:'Bags and kits'},
{id:'close',target:function(){return $('b-close');},prompt:'Close the order',where:'above',run:function(){S.k=4;render();},
 after:['Stock and ingredients update','490 kits enter stock as lot GM-3308. Sugar 160.0, glucose syrup 140.0, gelatin 40.0, flavor and color 60.0 kg deducted.'],pc:'Stock updates'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
