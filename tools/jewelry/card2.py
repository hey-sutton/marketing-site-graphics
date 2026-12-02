"""Jewelry card 2: Costed Jobs & Metal Prices. A costed BOM table (gold, center stone, side stones, setting, labor) on
the left and a quote and margin panel on the right, inside the app shell.
Start: the BOM for custom ring CR-208 at the old gold price of $62.00 per g with its cost total, no margin. The gold price
field is prefilled with $68.00 per g (read only); the reader only clicks the button beside it. Walkthrough: open the gold
line, Update price (gold $462.40, total $1,951.90), Compare with quote (margin $648.10, 24.9 percent), Save revised BOM
(the original quote stays on file). Money in cents: see numbers_check.py. The price is one the user enters."""
SUMMARY = 'Costed Jobs and Metal Prices (a custom ring and its costed BOM, the gold price entered, the cost and margin moving with it, the cost compared with the quote, and a revised BOM saved with the original quote kept)'
ARIA = 'Interactive product screen: open the gold line on custom ring CR-208, update gold from $62.00 to $68.00 per g, compare the $1,951.90 cost with the $2,600.00 quote, then save a revised BOM'
STEPS = 4
STUDIO = dict(lede='A typical costed BOM for custom work, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a casting charge', 'Alert on a metal price jump', 'Show margin by customer', 'Add a plating line'],
              built_on='Items, BOMs, prices and quotes', change='Lines, fields and cost rules')
STORY = [('Costed BOM', 'pro', 'table row', 'center left'), ('Costed BOM', 'pro', 'field button', 'top'),
         ('Costed BOM', 'pro', 'panel button', 'right'), ('Margin', 'pro', 'primary button', 'bottom right')]

CSS = (
 '.fb input{width:150px;padding-right:40px}.shot.ph .fb input{width:132px}'
 '.bw{display:grid;grid-template-columns:1fr 214px;gap:10px}.bw>.cd{display:flex;flex-direction:column}'
 '.bm .row{grid-template-columns:1fr 54px 92px 76px;font-size:10px;min-height:31px;white-space:nowrap}.bm .row>span:nth-child(n+2){text-align:right;font-family:var(--mn)}.bm .row.h>span{font-family:Inter,sans-serif}'
 '.bm .row.tot{font-weight:600;background:#FAFAFA}.bm .row .up{background:#FFF4D6;border-radius:3px;padding:0 3px}.bm button.row.on{background:#F4F4F5;box-shadow:inset 3px 0 0 #18181B}.bm .row .nm small{color:#71717A;font-size:8.8px;margin-left:4px;font-family:Inter,sans-serif}'
 '.sec{padding:7px 11px 8px;border-top:1px solid #F0F0F1}.sec:first-of-type{border-top:0}.sec .sh{font-size:8.8px;font-weight:600;color:#71717A;margin-bottom:3px}'
 '.cl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.75;white-space:nowrap}.cl span:last-child{font-family:var(--mn)}.cl.tot{font-weight:600;border-top:1px dashed #E4E4E7;margin-top:3px;padding-top:3px}.cl .up{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.cl.big span:last-child{font-size:14px;font-weight:600}.cl.dn span:last-child{color:#B45309}.hl{color:#A1A1AA;font-size:9.4px;line-height:1.5;white-space:normal}'
 '.cp .go2{margin-top:auto;padding:8px 11px;border-top:1px solid #F0F0F1}.cp .go2 .bt{width:100%;height:30px;font-size:10.2px}.cp .sec.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}'
 '.vr .row{grid-template-columns:96px 1fr 100px 90px;font-size:9.8px;min-height:29px;white-space:nowrap}.vr .row>span:nth-child(n+3){text-align:right;font-family:var(--mn)}.vr .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#F0FDF4}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:5px 9px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:12.5px;font-weight:600}.tile.dn b{color:#B45309}'
 '.shot.ph .bm .row{grid-template-columns:1fr 50px 78px;min-height:23px;font-size:10.2px}.shot.ph .bm .row>span:nth-child(3){display:none}.shot.ph .bm button.row{min-height:40px}.shot.ph .bm .row.h,.shot.ph .bm .ct{display:none}'
 '.shot.ph .bt.wide{height:40px;width:100%;font-size:11px}.shot.ph .vr .row{grid-template-columns:72px 1fr 74px;min-height:27px;font-size:10px}.shot.ph .vr .row>span:nth-child(3){display:none}'
 '.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .row,.pg .sec,.pg .go2,.pg .tile,.pg .xw,.pg .wide';
var GR=68,OLD=6200,NEW=6800,QUOTE=260000;
var FIX=[['Center stone','0.50 ct','',115000],['Side stones','8','$18.00 each',14400],['Head setting','1','',3800],['Labor','3.5 h','$45.00 per h',15750]];
var S;
function c(v){return m2(v/100);}
function price(){return S.upd?NEW:OLD;}
function gold(){return GR*price()/10;}
function total(){var t=gold();FIX.forEach(function(f){t+=f[3];});return t;}
function margin(){return QUOTE-total();}
function pct(m){return (Math.round(m*1000/QUOTE)/10).toFixed(1)+'%';}
function up(){return S.upd?' class="up"':'';}
function field(){return fb({lab:'Gold price, 18 karat',id:'iq',v:'$68.00',u:'per g',b:'b-price',bt:'Update price',done:S.upd?'Updated':'',ctx:'Custom ring CR-208, quote $2,600.00'});}
function bom(){var P=ph(),h='<div class="cd bm"><div class="ct">Costed BOM, CR-208<span class="mut" style="font-weight:500">Ring, 18 karat yellow gold</span></div><div class="row h"><span>Line</span><span>Qty</span><span>Rate</span><span>Cost</span></div>';
 h+='<button type="button" class="row'+(S.au?' on':'')+'" id="r-au"><span class="nm">18 karat gold</span><span>6.8 g</span><span><span'+up()+' id="b-rate">'+c(price())+' per g</span></span><span><span'+up()+' id="b-au">'+c(gold())+'</span></span></button>';
 FIX.forEach(function(f){h+='<div class="row"><span class="nm">'+f[0]+'</span><span>'+f[1]+'</span><span>'+f[2]+'</span><span>'+c(f[3])+'</span></div>';});
 return h+'<div class="row tot"><span>Total cost</span><span></span><span></span><span><span'+up()+' id="b-tot">'+c(total())+'</span></span></div></div>';}
function panel(){var h='<div class="cd cp"><div class="ct">'+(S.cmp?'Quote and margin':'Gold line')+'<span class="mut" style="font-weight:500">'+(S.cmp?'Q-208':'CR-208')+'</span></div>';
 if(!S.au)return h+'<div class="sec"><div class="sh">Quote</div><div class="cl"><span>Quoted to the customer</span><span>'+c(QUOTE)+'</span></div></div><div class="sec"><div class="hl">Open a line to see how its cost is built. Margin shows once the cost is compared with the quote.</div></div></div>';
 if(!S.cmp){h+='<div class="sec'+(S.upd?' new':'')+'"><div class="sh">18 karat gold</div><div class="cl"><span>Weight</span><span>6.8 g</span></div><div class="cl"><span>Price per g</span><span'+up()+'>'+c(price())+'</span></div><div class="cl tot"><span>Line cost</span><span'+up()+'>'+c(gold())+'</span></div>'+(S.upd?'<div class="cl dn"><span>Change</span><span id="p-dl">+'+c(GR*(NEW-OLD)/10)+'</span></div>':'')+'</div>';
  h+='<div class="sec"><div class="hl">'+(S.upd?'Price entered today by purchasing. The total moves with it.':'Price entered Nov 30 by purchasing.')+'</div></div>';
  return h+(S.upd?'<div class="go2"><button type="button" class="bt pri" id="b-cmp">Compare with quote</button></div>':'')+'</div>';}
 h+='<div class="sec new"><div class="cl"><span>Quote</span><span>'+c(QUOTE)+'</span></div><div class="cl"><span>Cost at $68.00 per g</span><span>'+c(total())+'</span></div><div class="cl tot big"><span>Margin</span><span id="m-now">'+c(margin())+'</span></div><div class="cl dn"><span>Margin percent</span><span id="m-pct">'+pct(margin())+'</span></div></div>';
 h+='<div class="sec"><div class="sh">At the quoted gold price</div><div class="cl"><span>Cost at $62.00 per g</span><span>'+c(QUOTE-68890)+'</span></div><div class="cl"><span>Margin</span><span id="m-old">'+c(68890)+', '+pct(68890)+'</span></div></div>';
 return h+(S.sv?'':'<div class="go2"><button type="button" class="bt pri" id="b-save">Save revised BOM</button></div>')+'</div>';}
function vers(){var rows=(S.sv?[['Rev B','Gold at $68.00 per g',c(total()),'Today',1]]:[]).concat([['Quote Q-208','Gold at $62.00 per g, as quoted',c(QUOTE-68890),'Nov 30']]);
 return '<div class="cd vr"><div class="ct">Versions<span class="mut" style="font-weight:500">The quote stays on file</span></div>'+rows.map(function(x,i){return '<div class="row'+(x[4]?' new':'')+'"><span><span class="ch '+(i===0?'c-ok':'c-idle')+'">'+x[0]+'</span></span><span>'+x[1]+'</span><span>'+x[2]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='';
 var scr=S.cmp?'Margin':'Costed BOM';
 setNav({m:'pro',bc:['Production',['Custom jobs','cb-j']].concat(S.cmp?[['CR-208','cb-r'],'Margin']:['CR-208']),t:P&&S.cmp?'Margin, CR-208':'Custom ring CR-208',chip:S.sv?['c-ok','Rev B saved']:['c-info','Quoted $2,600.00'],scr:scr,back:P&&S.cmp?1:0});
 if(P){if(!S.cmp){h=(S.upd?'<button type="button" class="bt pri wide" id="b-cmp">Compare with quote</button>':field())+bom()+(S.au?'':xw([['Quote','$2,600.00'],['Gold price entered','Nov 30']]));}
  else{h='<div class="g2"><div class="tile"><small>Quote</small><b>'+c(QUOTE)+'</b></div><div class="tile"><small>Cost</small><b>'+c(total())+'</b></div><div class="tile dn"><small>Margin</small><b id="m-now">'+c(margin())+'</b></div><div class="tile dn"><small>Margin percent</small><b id="m-pct">'+pct(margin())+'</b></div></div>';
   h+=S.sv?vers()+xw([['Gold price','$68.00 per g']]):'<button type="button" class="bt pri wide" id="b-save">Save revised BOM</button>'+xw([['At $62.00 per g',c(68890)+', '+pct(68890)],['Gold line now',c(gold())],['Gold price','$68.00 per g']]);}}
 else{h=field()+'<div class="bw">'+bom()+panel()+'</div>'+vers()+'<div class="cd vr"><div class="ct">Quote Q-208<span class="mut" style="font-weight:500">Harbor Lane, custom order</span></div>'+[['Customer','Harbor Lane Bridal'],['Piece','Solitaire ring, size 6'],['Promised','Dec 18']].map(function(x){return '<div class="row"><span class="mut">'+x[0]+'</span><span>'+x[1]+'</span><span></span><span></span></div>';}).join('')+'</div>';}
 $('pg').innerHTML=h;}
function resetState(){S={au:false,upd:false,cmp:false,sv:false};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'au',target:function(){return $('r-au');},prompt:'Open the gold line',where:'below',run:function(){S.au=true;render();},
 after:['A piece costed line by line','Gold 6.8 g at $62.00 per g is $421.60. With the stones, setting and labor, the ring costs $1,911.10.'],pc:'Costed BOM'},
{id:'price',target:function(){return $('b-price');},prompt:'Update gold to $68.00 per g',where:'below',run:function(){S.upd=true;render();},
 after:['Cost moves with the metal price','Gold goes to $462.40, up $40.80, and the ring now costs $1,951.90.'],pc:'Price moves cost'},
{id:'cmp',target:function(){return $('b-cmp');},prompt:'Compare with the quote',where:function(){return ph()?'below':'above';},run:function(){S.cmp=true;render();},
 after:['Margin against the quote','Against the $2,600.00 quote the margin is $648.10, 24.9%, down from $688.90, 26.5%, at the quoted price.'],pc:'Margin'},
{id:'save',target:function(){return $('b-save');},prompt:'Save the revised BOM',where:'above',run:function(){S.sv=true;render();},
 after:['The original quote stays on file','Rev B saves the ring at $68.00 per g. Quote Q-208 at $62.00 per g and $1,911.10 stays on file.'],pc:'Quote kept'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
