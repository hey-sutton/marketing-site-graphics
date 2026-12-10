"""Import and export card 4: Landed cost per unit for a container. An app built with Studio reads the lots received from
PO5120, takes the container bill (ocean freight, duty, port and drayage) as its own charge lines, spreads the total across
the received lines by value, and writes the landed cost per carton onto each lot, inside the app shell.
Start: Inventory, Serialized tab (three lots from PO5120 at 38.00, 41.60 and 24.00 per ctn) with a Landed cost button for the
app. Walkthrough: Landed cost (180 x 38.00 + 96 x 41.60 + 150 x 24.00 = $14,433.60 received), Add container bill (2,410.00
+ 888.40 + 310.00 = $3,608.40), Spread charges (by value: 1,710.00, 998.40, 900.00; landed per ctn 47.50, 52.00, 30.00),
Post landed cost (3 lots), View lots (cost per ctn and value in stock: 8,550.00 + 4,992.00 + 4,500.00 = $18,042.00).
Sums in numbers_check.py."""
SUMMARY = 'Landed cost per unit for a container (one freight, duty and port bill spread across the received lines by value, and the landed cost per carton written onto each lot)'
ARIA = 'Interactive product screen: open the landed cost app for the lots received on PO5120, add the container bill, spread it across the lines by value, post it to the three lots, and see the new cost per carton in Inventory'
STEPS = 5
STUDIO = dict(lede='Landed cost is built for your process with Studio, on your Sutton purchase orders and lots. Want other charges or rules? Describe the change.',
              examples=['Container bill entry', 'Spread by value or by quantity', 'Landed cost per lot', 'Landed cost report'],
              built_on='Purchase orders, lots and the inventory ledger', change='Adds the charge, rule or report you describe')
STORY = [('Serialized', 'inv', 'tab bar button', 'top right'), ('Landed cost', 'app', 'inline button', 'bottom left'),
         ('Review before post', 'app', 'primary button', 'bottom right'), ('Landed cost', 'app', 'primary button', 'bottom right'),
         ('Serialized', 'inv', 'link', 'center left')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap}.otabs span.on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs .grow{flex:1}.otabs .cbn{align-self:center;height:24px;margin-bottom:2px;font-size:9.4px;padding:0 10px}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.tb .row{min-height:36px}.tb.lf .row>span:nth-child(n){text-align:left}.tb.lf .row>span.r{text-align:right}.red{color:#B91C1C}'
 '.lk{border:0;background:none;padding:2px 4px;margin:0 -4px;font:inherit;font-size:9.8px;color:#1E3A8A;text-decoration:underline;text-underline-offset:2px;cursor:pointer;border-radius:4px}.lk:hover,.lk.fakehover{background:#E8EEFC}'
 '.sn{display:inline-flex;align-self:flex-start;align-items:center;gap:7px;background:#18181B;color:#fff;border-radius:7px;font-size:10px;padding:6px 11px;animation:exin .45s cubic-bezier(.22,.9,.28,1) both}.sn svg{flex:none;color:#86EFAC}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.14);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:10px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:28px}.dlg .tb{border:0;border-radius:0}.dlg .tb .ct{display:none}.dlg .sub{padding:8px 12px;font-size:9.8px;color:#52525B}'
 '.fl small{display:block;font-size:8.8px;color:#71717A;margin-bottom:3px}.fl .in{display:inline-block;border:1px solid #E4E4E7;border-radius:7px;padding:0 10px;height:28px;line-height:27px;font-family:var(--mn);font-size:10.6px;background:#F4F4F5;color:#52525B;min-width:110px}.fr{display:flex;align-items:flex-end;gap:14px}.fr .seg{align-self:flex-end}'
 '.shot.ph .lk{font-size:10.6px;height:36px}.shot.ph .act .bt{height:42px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:28px}.shot.ph .dlg .ft .bt{height:40px;flex:1}.shot.ph .sn{font-size:10.4px}.shot.ph .fr{flex-wrap:wrap}.shot.ph .cbn{margin-top:0}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .sn,.pg .dlg,.pg .fl,.pg .seg,.pg .cbn';
var CK='<svg width="11" height="11" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2 5.2l2 2 4-4.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var VEN='Brightfold Ceramics Co.',LT=[['61201','MG-12W','R-02-1',180,3800],['61202','MG-12S','R-02-2',96,4160],['61203','BW-6W','R-04-1',150,2400]];
var NM={'MG-12W':'Mug, stoneware, white, 12 oz','MG-12S':'Mug, stoneware, slate, 12 oz','BW-6W':'Bowl, stoneware, white, 6 in'};
var OT=[['61197','CS-3E','R-01-6','Orvane Enamel Works',20,8640],['61195','MG-12S','R-02-2','Brightfold Ceramics Co.',38,4160],['61193','FP-28E','R-01-5','Orvane Enamel Works',90,4400],['61190','EB-9B','R-01-4','Orvane Enamel Works',48,3150],['61188','CP-24E','R-01-2','Orvane Enamel Works',62,5800],['61184','BW-6W','R-04-2',VEN,60,2200],['61181','MG-12W','R-02-1',VEN,40,3600]];
var CH=[['Ocean freight',241000],['Duty',88840],['Port and drayage',31000]];
var S,WO={0:[['Tab','Serialized'],['Lots','10'],['Location','Main warehouse'],['Costing','Actual']],1:[['Purchase order','PO5120'],['Vendor',VEN],['Lots received','3'],['Built with','Studio']],2:[['Purchase order','PO5120'],['Charges','3'],['Spread by','Value'],['Built with','Studio']],3:[['Purchase order','PO5120'],['Lots','3'],['Spread by','Value'],['Built with','Studio']],4:[['Purchase order','PO5120'],['Lots updated','3'],['Spread by','Value'],['Built with','Studio']],5:[['Tab','Serialized'],['Lots','10'],['Location','Main warehouse'],['Costing','Actual']]};
(function(){for(var q in WO)WO[q]=WO[q].concat([['Receiving ticket','RCV5120-1'],['Buyer','M. Ferreira'],['Updated','Dec 10, 09:20']]);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function val(x){return x[3]*x[4];}
function tv(){return LT.reduce(function(a,x){return a+val(x);},0);}
function tc(){return CH.reduce(function(a,x){return a+x[1];},0);}
function sh(x){return Math.round(tc()*val(x)/tv());}
function ad(x){return sh(x)/x[3];}
function ld(x){return x[4]+ad(x);}
function nv(x){return x[3]*ld(x);}
function pst(){return S.k>=4;}
function cost(x){return pst()?ld(x):x[4];}
function lv(x){return pst()?nv(x):val(x);}
function lot(x){return LT.indexOf(x)<0?x[4]*x[5]:lv(x);}
function snk(t){return '<div class="sn">'+CK+'<span>'+t+'</span></div>';}
function otabs(on){return '<div class="otabs">'+['Items','Serialized','Bins','Activity'].map(function(t){return '<span'+(t===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'<span class="grow"></span>'+(S.k===0?'<button type="button" class="cbn" id="b-lc">Landed cost</button>':'')+'</div>';}
function tt(c){return m2(c/100);}
function lotRows(){var r=LT.map(function(x,i){return [mo(x[0]),mo(x[1]),mo(x[2]),VEN,'<span class="mono r" id="q-'+i+'">'+x[3]+'</span>',mo('ctn'),'<span class="mono r" id="c-'+i+'">'+tt(cost(x))+'</span>','<span class="mono r" id="v-'+i+'">'+tt(lv(x))+'</span>',{c:S.k>=5?'new':''}];});
 OT.forEach(function(x){r.push([mo(x[0]),mo(x[1]),mo(x[2]),x[3],'<span class="mono r">'+x[4]+'</span>',mo('ctn'),'<span class="mono r">'+tt(x[5])+'</span>','<span class="mono r">'+tt(x[4]*x[5])+'</span>']);});return r;}
function serH(P){var u=S.k>=5;
 if(P)return (S.k===0?'<button type="button" class="cbn" id="b-lc">Landed cost</button>':'')+vl(LT.map(function(x,i){return [x[1]+' <span class="mut">'+x[3]+' ctn</span>','<span id="c-'+i+'">'+tt(cost(x))+'</span> <small id="v-'+i+'">'+tt(lv(x))+'</small>',u?'ok':''];}).concat(OT.slice(0,1).map(function(x){return [x[1]+' <span class="mut">'+x[4]+' ctn</span>',tt(x[5])+' <small>'+tt(x[4]*x[5])+'</small>'];})).concat([['PO5120 lots','<b id="v-t">'+tt(LT.reduce(function(a,x){return a+lv(x);},0))+'</b>','tot']]))+xw([]);
 return otabs('Serialized')+tbl({t:'Serialized',sub:'Inventory by lot',cl:'lf',g:'52px 54px 46px 1fr 56px 30px 66px 76px',head:['Inventory #','Item SKU','Bin','Vendor','Qty in stock','UoM','Cost per UoM','Value in stock'],rows:lotRows()})+
  act('The 3 lots from PO5120: <b class="mono">426</b> ctn, value in stock <b class="mono" id="v-t">'+tt(LT.reduce(function(a,x){return a+lv(x);},0))+'</b>.','',u?'ok':'');}
function linesT(){return tbl({t:'Received lines',sub:'PO5120, three of four lines',cl:'lf',g:'1fr 70px 80px 84px',head:['Line','Received','Cost per ctn','Received value'],rows:LT.map(function(x){return [mo(x[1])+' '+NM[x[1]],mo(x[3]+' ctn'),'<span class="mono r">'+tt(x[4])+'</span>','<span class="mono r">'+tt(val(x))+'</span>'];}).concat([['Received value','','','<span class="mono r" id="rv-t">'+tt(tv())+'</span>',{c:'tot'}]])});}
function chT(){return tbl({t:'Container charges',sub:'From the container bill',cl:'lf',g:'1fr 96px',head:['Charge','Amount'],rows:CH.map(function(x,i){return [x[0],'<span class="mono r" id="ch-'+i+'">'+tt(x[1])+'</span>'];}).concat([['Total','<span class="mono r" id="ch-t">'+tt(tc())+'</span>',{c:'tot'}]])});}
function spT(){return tbl({t:'Charges spread by value',sub:'PO5120',cl:'lf',g:'1fr 84px 76px 84px',head:['Line','Received value','Charges','Landed per ctn'],rows:LT.map(function(x,i){return [mo(x[1])+' '+NM[x[1]],'<span class="mono r">'+tt(val(x))+'</span>','<span class="mono r" id="sh-'+i+'">'+tt(sh(x))+'</span>','<span class="mono r" id="ld-'+i+'">'+tt(ld(x))+'</span>'];}).concat([['Total','<span class="mono r">'+tt(tv())+'</span>','<span class="mono r" id="sh-t">'+tt(tc())+'</span>','',{c:'tot'}]])});}
function fld(){return '<div class="fr"><div class="fl"><small>Purchase order</small><span class="in" id="po-f">PO5120</span></div>'+(S.k===2?'<div class="fl"><small>Spread by</small>'+seg([['Value'],['Quantity']],0)+'</div>':'')+'</div>';}
function appH(P){var k=S.k;
 if(P){if(k===1)return vl([['Purchase order','PO5120']].concat(LT.map(function(x){return [x[1]+' <span class="mut">'+x[3]+' ctn</span>',tt(val(x))];})).concat([['Received value','<b id="rv-t">'+tt(tv())+'</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-ab">Add container bill</button>')+xw([]);
  if(k===2)return vl(CH.map(function(x,i){return [x[0],'<span id="ch-'+i+'">'+tt(x[1])+'</span>'];}).concat([['Total','<b id="ch-t">'+tt(tc())+'</b>','tot'],['Spread by','Value']]))+act('','<button type="button" class="bt pri" id="b-sp">Spread charges</button>')+xw([]);
  if(k===3)return vl(LT.map(function(x,i){return [x[1]+' <span class="mut">'+tt(sh(x))+'</span>','<span id="ld-'+i+'">'+tt(ld(x))+'</span> <small>per ctn</small>'];}).concat([['Charges','<b id="sh-t">'+tt(tc())+'</b>','tot']]))+act('','<button type="button" class="bt pri" id="b-post">Post landed cost (3 lots)</button>')+xw([]);
  return snk('Landed cost posted to 3 lots')+vl(LT.map(function(x,i){return [x[1]+' <span class="mut">'+x[3]+' ctn</span>','<span id="ld-'+i+'">'+tt(ld(x))+'</span> <small>per ctn</small>'];}))+'<button type="button" class="cbn" id="l-vl">View lots</button>'+xw([]);}
 if(k===1)return fld()+linesT()+act('PL-10W is not listed because nothing was received on it. No container charges yet.','<button type="button" class="bt pri" id="b-ab">Add container bill</button>');
 if(k===2)return fld()+linesT()+chT()+act('Charges are spread across the received lines by value.','<button type="button" class="bt pri" id="b-sp">Spread charges</button>');
 return snk('Landed cost posted to 3 lots')+fld()+spT()+act('3 lots now carry a new cost per carton. The change is recorded in the inventory ledger.','<button type="button" class="lk" id="l-vl">View lots</button>','ok');}
function revH(P){var b='<button type="button" class="bt pri" id="b-post">Post landed cost (3 lots)</button>';
 if(P)return appH(P);
 return '<div class="dlg"><div class="ct">Review before post<span class="mut">PO5120, spread by value</span></div>'+spT()+'<div class="sub">Landed value <b class="mono" id="lv-t">'+tt(LT.reduce(function(a,x){return a+nv(x);},0))+'</b>. 3 lots get a new cost per UoM. The change is recorded in the inventory ledger.</div><div class="ft"><button type="button" class="bt">Cancel</button>'+b+'</div></div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0||k===5){setNav({m:'inv',bc:['Inventory','Serialized'],t:'Serialized',chip:null,scr:'Serialized'});h=serH(P);}
 else if(k===3){setNav({m:'app',bc:['Apps',['Landed cost','cb-lc'],'Review'],t:'Review before post',chip:['c-info','Built in Studio'],scr:'Review before post',back:1});h=revH(P);}
 else{setNav({m:'app',bc:['Apps','Landed cost'],t:'Landed cost',chip:['c-info','Built in Studio'],scr:'Landed cost',back:P?1:0});h=appH(P);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'lc',target:function(){return $('b-lc');},prompt:'Open Landed cost',where:function(){return ph()?'above':'end';},run:function(){S.k=1;render();},
 after:['Start from what was received','PO5120 received 426 cartons on three lines, worth $14,433.60.'],pc:'426 ctn received, $14,433.60'},
{id:'ab',target:function(){return $('b-ab');},prompt:'Add the container bill',where:function(){return ph()?'above':'end';},run:function(){S.k=2;render();},
 after:['One bill, three charges','Ocean freight $2,410.00, duty $888.40, port and drayage $310.00: $3,608.40.'],pc:'One bill, $3,608.40'},
{id:'sp',target:function(){return $('b-sp');},prompt:'Spread the charges',where:'above',run:function(){S.k=3;render();},
 after:['Spread across the lines by value','Landed cost per ctn: MG-12W $47.50, MG-12S $52.00, BW-6W $30.00.'],pc:'$47.50, $52.00 and $30.00 per ctn'},
{id:'po',target:function(){return $('b-post');},prompt:'Post the landed cost',where:'above',run:function(){S.k=4;render();},
 after:['Written to each lot','Landed cost posted to 3 lots, recorded in the inventory ledger.'],pc:'Posted to 3 lots'},
{id:'vl',target:function(){return $('l-vl');},prompt:'View the lots',where:function(){return ph()?'above':'right';},run:function(){S.k=5;render();},
 after:['Cost per carton now includes the freight and duty','The 3 lots are worth $18,042.00, which is $14,433.60 + $3,608.40.'],pc:'Lots now worth $18,042.00'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
