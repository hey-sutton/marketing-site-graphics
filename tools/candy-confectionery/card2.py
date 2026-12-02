"""Candy and confectionery card 2: Seasonal Planning & Shortages. A run check table with one row per input (need, free
now, arrives by the run, status), an arrivals timeline against the run date and the run's details, inside the app shell.
Start: the run date field prefilled with Jan 8 (read only) and an empty table. Walkthrough: Check run (rows fill in),
open the Jan 12 arrival (it lands after the run, so dark chocolate turns red, 450.0 kg short), open the dark chocolate
row (stock and arrival dates), Create purchase order (450.0 kg at $9.20 = $4,140.00 arriving Jan 6, the gap closes).
Weights are held in tenths of a kg and money in cents. Numbers are asserted in numbers_check.py."""
SUMMARY = 'Seasonal Planning and Shortages (a Valentine’s run checked against free stock and arrivals, a chocolate order that lands after the run date, the shortage opened to its stock and dates, then a purchase order that closes the gap)'
ARIA = 'Interactive product screen: check the Jan 8 Valentine’s run, see dark chocolate short 450.0 kg because its order lands Jan 12, open the row, then raise a purchase order for 450.0 kg arriving Jan 6'
STEPS = 4
STUDIO = dict(lede='A typical seasonal run check, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a lead time column', 'Group by season', 'Flag below minimum', 'Add a supplier column'],
              built_on='Items, stock, runs and purchase orders', change='Columns, rules and steps')
STORY = [('Run check', 'pro', 'field button', 'top'), ('Run check', 'pro', 'table cell link', 'center right'),
         ('Run check', 'pro', 'table row', 'center left'), ('Dark chocolate', 'pro', 'primary button', 'bottom')]

CSS = (
 '.rc .row{grid-template-columns:1fr 78px 78px 104px 104px;font-size:10px;min-height:31px;white-space:nowrap}.rc .row span:nth-child(n+2){text-align:right}.rc .row .mono{font-weight:500}'
 '.rc .row.bad{background:#FEF2F2}.rc .row.good{background:#F0FDF4}.rc .row .nb{border:0;background:none;padding:0;font:inherit;font-weight:600;color:#18181B;text-align:left;cursor:pointer;text-decoration:underline;text-decoration-color:#D4D4D8;text-underline-offset:2px}.rc .row .nb:hover,.rc .row .nb.fakehover{text-decoration-color:#18181B}'
 '.al{border:1px solid #E4E4E7;border-radius:5px;background:#fff;padding:2px 6px;font:inherit;font-family:var(--mn);font-size:9.4px;cursor:pointer;transition:background-color .2s,border-color .2s}.al:hover,.al.fakehover{border-color:#18181B;background:#F4F4F5}.al:focus-visible,.nb:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.al.late{border-color:#FCA5A5;background:#FEE2E2;color:#B91C1C;text-decoration:line-through;cursor:default}'
 '.ee{padding:22px 12px;text-align:center;color:#71717A;font-size:9.8px;border-top:1px solid #F0F0F1}.ee b{display:block;color:#18181B;font-size:10.6px;margin-bottom:3px}'
 '.tln{position:relative;height:78px;margin:6px 18px 4px}.tln .ax{position:absolute;left:0;right:0;top:40px;height:2px;background:#E4E4E7;border-radius:2px}'
 '.tln .tk{position:absolute;top:47px;font-size:8.6px;color:#A1A1AA;transform:translateX(-50%);font-family:var(--mn)}'
 '.tln .mk{position:absolute;top:14px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:3px;font-size:8.8px;white-space:nowrap}.tln .mk i{width:10px;height:10px;border-radius:50%;background:#fff;border:2px solid #71717A;margin-top:8px}'
 '.tln .mk.run i{width:3px;height:26px;border:0;border-radius:2px;background:#18181B;margin-top:0}.tln .mk.run{top:4px;font-weight:600}.tln .mk.bad{color:#B91C1C}.tln .mk.bad i{border-color:#DC2626;background:#FEE2E2}.tln .mk.ok{color:#166534}.tln .mk.ok i{border-color:#16A34A;background:#DCFCE7}'
 '.tln .mk.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.rd .row{grid-template-columns:110px 1fr;font-size:9.8px;min-height:28px}.rd .row span:first-child{color:#71717A}'
 '.tg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:8px 10px;display:flex;flex-direction:column;gap:2px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile.bad{border-color:#FCA5A5;background:#FEF2F2}.tile.bad b{color:#B91C1C}.tile.good{border-color:#BBF7D0;background:#F0FDF4}.tile.good b{color:#166534}'
 '.vt{padding:4px 12px 6px}.vt .ev{position:relative;padding:6px 0 6px 20px;font-size:9.8px;display:flex;justify-content:space-between;gap:10px;white-space:nowrap}.vt .ev::before{content:"";position:absolute;left:5px;top:0;bottom:0;width:1px;background:#E4E4E7}.vt .ev::after{content:"";position:absolute;left:1px;top:50%;margin-top:-5px;width:7px;height:7px;border-radius:50%;background:#fff;border:1.5px solid #71717A}'
 '.vt .ev.bad{color:#B91C1C}.vt .ev.bad::after{border-color:#DC2626;background:#FEE2E2}.vt .ev.ok{color:#166534}.vt .ev.ok::after{border-color:#16A34A;background:#DCFCE7}.vt .ev.run{font-weight:600}.vt .ev.run::after{background:#18181B;border-color:#18181B;border-radius:2px}.vt .ev small{color:#71717A;font-family:var(--mn);font-size:9.2px}.vt .ev.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.gp{display:flex;align-items:center;gap:10px;padding:9px 12px}.gp .tx{flex:1;font-size:10px;line-height:1.45}.gp .tx b{font-family:var(--mn)}.gp .bt{height:30px;font-size:10.2px}.gp.good{background:#F0FDF4}'
 '.po .row{grid-template-columns:76px 1fr 84px 70px 84px;font-size:9.8px;min-height:30px;white-space:nowrap}.po .row span:nth-child(n+3){text-align:right}'
 '.nt{font-size:9.6px;color:#B91C1C;background:#FEF2F2;border:1px solid #FECACA;border-radius:7px;padding:6px 9px;line-height:1.4}'
 '.shot.ph .rc .row{grid-template-columns:1fr 72px 92px;min-height:30px;font-size:10.2px}.shot.ph .rc .row>span:nth-child(3),.shot.ph .rc .row>span:nth-child(4){display:none}.shot.ph .rc .row .nb{min-height:40px;width:100%}.shot.ph .rc .row.h{display:none}.shot.ph .rc .row.ch{min-height:42px}'
 '.shot.ph .al{height:34px;padding:0 8px;font-size:9.8px;font-family:Inter,sans-serif}.shot.ph .tg{grid-template-columns:1fr 1fr;gap:6px}.shot.ph .tile{padding:5px 9px}.shot.ph .tile b{font-size:12.5px}'
 '.shot.ph .vt{padding:2px 10px}.shot.ph .vt .ev{padding:4px 0 4px 20px;font-size:10px}.shot.ph .gp{padding:0}.shot.ph .gp .bt{height:40px;width:100%;font-size:11px}.shot.ph .ee{padding:14px 10px}'
 '.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}.shot.ph.nar .vt .ev{padding:3px 0 3px 20px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .row,.pg .tln,.pg .tile,.pg .vt,.pg .gp,.pg .xw,.pg .nt,.pg .ee';
var NEED=6000,ONH=2500,COMM=1000,LATE=2000,PRICE=920;
var S;
function kg(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' kg';}
function free(){return ONH-COMM;}
function short(){return NEED-free();}
function poQ(){return S.po?short():0;}
function c(v){return m2(v/100);}
function status(i){if(i>0)return '<span class="ch c-ok">Covered</span>';
 if(S.po)return '<span class="ch c-ok" id="st-ch">Covered</span>';
 if(S.late)return '<span class="ch c-bad" id="st-ch">Short '+kg(short())+'</span>';
 return ph()?'<button type="button" class="al" id="a-ch">Order Jan 12</button>':'<span class="ch c-warn" id="st-ch">Check arrival</span>';}
function rows(){var P=ph(),ch=S.po?'good':S.late?'bad':'';
 var arr0=S.po?'<span class="mono">'+kg(poQ())+', Jan 6</span>':P?'':S.late?'<span class="al late">Jan 12</span>':'<button type="button" class="al" id="a-ch">'+kg(LATE)+', Jan 12</button>';
 return '<div class="row ch '+ch+'"><span><button type="button" class="nb" id="r-ch">Dark chocolate</button></span><span class="mono">'+kg(NEED)+'</span><span class="mono">'+kg(free())+'</span><span>'+arr0+'</span><span>'+status(0)+'</span></div>'+
  '<div class="row"><span>Gift boxes</span><span class="mono">'+n0(5000)+'</span><span class="mono">'+n0(5500)+'</span><span class="mut">None needed</span><span>'+status(1)+'</span></div>'+
  '<div class="row"><span>Wrappers</span><span class="mono">'+n0(60000)+'</span><span class="mono">'+n0(40000)+'</span><span class="mono">'+n0(30000)+', Jan 5</span><span>'+status(2)+'</span></div>';}
function table(){return '<div class="cd rc"><div class="ct">Inputs for the run<span class="mut" style="font-weight:500">'+(ph()?'Need and status':'Free now leaves out stock committed to other runs')+'</span></div><div class="row h"><span>Input</span><span>Need</span><span>Free now</span><span>Arrives by run</span><span>Status</span></div>'+
 (S.chk?rows():'<div class="ee"><b>No inputs checked yet</b>'+(ph()?'Check the run to fill the table.':'Check the run to see each input against free stock and what arrives before the run date.')+'</div>')+'</div>';}
function pos(d){return ((d-4)/9*100).toFixed(1)+'%';}
function mk(d,t,cls,id){return '<div class="mk '+(cls||'')+'" style="left:'+pos(d)+'"'+(id?' id="'+id+'"':'')+'><span>'+t+'</span><i></i></div>';}
function timeline(){var h='<div class="cd"><div class="ct">Arrivals against the run date<span class="mut" style="font-weight:500">January</span></div><div class="tln"><div class="ax"></div>';
 for(var d=4;d<=13;d++)h+='<span class="tk" style="left:'+pos(d)+'">'+d+'</span>';
 h+=mk(8,'Run Jan 8','run');
 if(S.chk){h+=mk(5,'Wrappers','ok in');h+=mk(12,S.late?'PO-2207, after the run':'PO-2207, chocolate',S.late?'bad in':'in','tm-12');}
 if(S.po)h+=mk(6,'PO-2231','ok in');
 return h+'</div></div>';}
function runCard(){return '<div class="cd rd"><div class="ct">Valentine’s production run<span class="mut" style="font-weight:500">Enrobing line</span></div>'+[['Product','Valentine’s Truffle Assortment'],['Run date','Jan 8'],['Chocolate supplier','Ridgeline Cocoa'],['Packaging','Gift boxes and foil wrappers'],['Checked by','Production team']].map(function(x){return '<div class="row"><span>'+x[0]+'</span><span>'+x[1]+'</span></div>';}).join('')+'</div>';}
function field(){return fb({lab:'Run date',id:'iq',v:'Jan 8',b:'b-check',bt:'Check run',done:S.chk?'Checked':'',ctx:'Valentine’s production run'});}
function tiles(){var P=ph();return '<div class="tg">'+[['On hand',kg(ONH),''],['Committed to other runs',kg(COMM),'xn2'],['Free now',kg(free()),''],['Need for Jan 8',kg(NEED),'']].map(function(x,i){return '<div class="tile"><small>'+(P&&i===1?'Committed':x[0])+'</small><b id="d-'+i+'">'+x[1]+'</b></div>';}).join('')+'</div>';}
function arrivals(){var h='<div class="cd vt">';
 if(S.po)h+='<div class="ev ok new"><span>PO-2231, Ridgeline Cocoa</span><small>'+kg(poQ())+', Jan 6</small></div>';
 h+='<div class="ev run"><span>Valentine’s run</span><small>Jan 8</small></div><div class="ev bad"><span>PO-2207, lands after the run</span><small>'+kg(LATE)+', Jan 12</small></div>';
 return h+'</div>';}
function gap(){var P=ph();if(S.po)return '<div class="cd gp good"'+(P?' style="padding:8px 10px"':'')+'><span class="tx">Covered: <b>'+kg(free())+'</b> free + <b>'+kg(poQ())+'</b> on PO-2231 = <b id="g-tot">'+kg(free()+poQ())+'</b></span></div>';
 return P?'<button type="button" class="bt pri" id="b-po" style="height:40px;font-size:11px">Create purchase order, '+kg(short())+'</button>':'<div class="cd gp"><span class="tx">Short <b id="g-sh">'+kg(short())+'</b> for the Jan 8 run. Need '+kg(NEED)+', free '+kg(free())+'.</span><button type="button" class="bt pri" id="b-po">Create purchase order</button></div>';}
function render(){var P=ph(),h='';
 if(S.scr==='run'){setNav({m:'pro',bc:['Production',['Runs','cb-r'],'Valentine’s run'],t:'Run check',chip:S.chk?(S.late?['c-bad','1 short']:['c-info','Checked']):['c-idle','Not checked'],scr:'Run check'});
  h=field()+table();
  if(P){if(S.late)h+='<div class="nt">PO-2207, '+kg(LATE)+', lands Jan 12: after the run</div>';else if(!S.chk)h+=xw([['Product','Valentine’s Truffle Assortment'],['Run date','Jan 8'],['Chocolate supplier','Ridgeline Cocoa']]);}
  else h+=timeline()+runCard();}
 else{setNav({m:'pro',bc:['Production',['Runs','cb-r'],['Valentine’s run','cb-v'],'Dark chocolate'],t:'Dark chocolate',chip:S.po?['c-ok','Covered']:['c-bad','Short '+kg(short())],scr:'Dark chocolate',back:1});
  if(P){h=tiles()+arrivals()+gap();}
  else{h=tiles()+'<div class="cd"><div class="ct">Arrivals<span class="mut" style="font-weight:500">Only orders that land by Jan 8 count for the run</span></div>'+arrivals().replace('<div class="cd vt">','<div class="vt">')+'</div>'+gap();
   h+=S.po?'<div class="cd po"><div class="ct">PO-2231<span class="ch c-ok">Sent to Ridgeline Cocoa</span></div><div class="row h"><span>Order</span><span>Item</span><span>Quantity</span><span>Price</span><span>Total</span></div><div class="row new"><span class="mono">PO-2231</span><span>Dark chocolate, callets</span><span class="mono">'+kg(poQ())+'</span><span class="mono">'+c(PRICE)+'</span><span class="mono" id="po-tot">'+c(poQ()*PRICE/10)+'</span></div><div class="row"><span class="mut">Arrives</span><span>Jan 6, two days before the run</span><span></span><span></span><span></span></div></div><div class="cd rd"><div class="ct">Run check<span class="ch c-ok">Covered</span></div><div class="row"><span>Valentine’s run</span><span>Jan 8, every input covered</span></div><div class="row"><span>Next check</span><span>When PO-2231 is received</span></div></div>':
    '<div class="cd rd"><div class="ct">Supplier<span class="mut" style="font-weight:500">Ridgeline Cocoa</span></div><div class="row"><span>Item</span><span>Dark chocolate, callets</span></div><div class="row"><span>Price per kg</span><span class="mono">'+c(PRICE)+'</span></div></div>';}}
 $('pg').innerHTML=h;}
function resetState(){S={scr:'run',chk:false,late:false,po:false};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'check',target:function(){return $('b-check');},prompt:'Check the Jan 8 run',where:'below',run:function(){S.chk=true;render();},
 after:['Check the run before it is scheduled','Gift boxes and wrappers are covered. Dark chocolate needs 600.0 kg and has 150.0 kg free.'],pc:'Check the run'},
{id:'late',target:function(){return $('a-ch');},prompt:function(){return ph()?'Open the chocolate order':'Open the Jan 12 arrival';},where:function(){return ph()?'below':'above';},run:function(){S.late=true;render();},
 after:['Chocolate lands after the run','PO-2207 for 200.0 kg arrives Jan 12, after the Jan 8 run, so it does not count. Short 450.0 kg.'],pc:'Chocolate is late'},
{id:'row',target:function(){return $('r-ch');},prompt:'Open dark chocolate',where:'below',run:function(){S.scr='det';render();},
 after:['See stock and arrival dates','250.0 kg on hand, 100.0 kg committed to other runs, 150.0 kg free. Its only order lands Jan 12.'],pc:'Stock and dates'},
{id:'po',target:function(){return $('b-po');},prompt:'Create the purchase order',where:'above',run:function(){S.po=true;render();},
 after:['One step raises the order','PO-2231: 450.0 kg at $9.20 = $4,140.00, arriving Jan 6. The run is covered.'],pc:'Raise the order'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
