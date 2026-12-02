"""Jewelry card 1: Metal & Stone Control. A vault list (metal by alloy in grams, stone lots) on the left and a bench
balance tile on the right, inside the app shell.
Start: the vault list with its balances and an empty Bench 2 tile. The issue field is prefilled with 85.0 g (read only);
the reader only clicks the button beside it. Walkthrough: open 18 karat yellow gold (balances by location in grams),
Issue metal (vault 1,115.0 g, Bench 2 85.0 g), open stone lot D-2207 (cut, carat, color, clarity), Issue stones (2 stones,
0.40 ct, to J-3040; the lot keeps 10 stones, 2.00 ct). Grams in tenths, carats in hundredths: see numbers_check.py."""
SUMMARY = 'Metal and Stone Control (the vault with metal in grams by alloy, 18 karat gold issued to a bench by weight, a graded stone lot opened, stones moved to a setting job, and each location updated)'
ARIA = 'Interactive product screen: open 18 karat yellow gold in the vault, issue 85.0 g to Bench 2 for job J-3040, open stone lot D-2207, then issue 2 stones of 0.20 ct to the job'
STEPS = 4
STUDIO = dict(lede='A typical metal and stone vault, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a platinum alloy', 'Alert below a minimum weight', 'Add a memo stone location', 'Scan to move a stone'],
              built_on='Alloys, stone lots, locations and jobs', change='Fields, locations and rules')
STORY = [('Vault', 'vlt', 'table row', 'center left'), ('Vault', 'vlt', 'field button', 'top'),
         ('Vault', 'vlt', 'lot row', 'bottom left'), ('Stone lot', 'vlt', 'primary button', 'right')]

CSS = (
 '.vg{display:grid;grid-template-columns:1fr 214px;gap:10px}.vg>.cd{display:flex;flex-direction:column}'
 '.vl .row{grid-template-columns:1fr 92px 96px;font-size:10px;min-height:30px;white-space:nowrap}.vl .row>span:nth-child(n+2){text-align:right}.vl .row.sh{min-height:24px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}'
 '.vl button.row.on{background:#F4F4F5;box-shadow:inset 3px 0 0 #18181B}.vl .row .nm b{font-weight:600}.vl .row .nm small{display:block;color:#71717A;font-size:8.8px;font-weight:400}'
 '.bx{padding:9px 11px;display:flex;flex-direction:column;gap:3px}.bx small{font-size:8.9px;color:#71717A}.bx b{font-family:var(--mn);font-size:20px;font-weight:600;letter-spacing:-.02em}.bx .nl{font-size:9.6px;color:#A1A1AA;line-height:1.45}.bx .sub{font-size:9.6px;color:#52525B}'
 '.kl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.85;white-space:nowrap;padding:0 11px}.kl span:last-child{font-family:var(--mn);font-weight:500}.kl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.sec{border-top:1px solid #F0F0F1;padding:6px 0 7px}.sec .sh2{font-size:8.8px;font-weight:600;color:#71717A;padding:0 11px 2px}'
 '.mv .row{grid-template-columns:70px 1fr 110px 80px;font-size:9.8px;min-height:28px;white-space:nowrap}.mv .row span:nth-child(n+3){text-align:right}.mv .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}'
 '.ee{padding:14px 12px;text-align:center;color:#A1A1AA;font-size:9.6px;border-top:1px solid #F0F0F1}'
 '.sg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:15px;font-weight:600}.tile.up b{color:#166534}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.done{background:#F0FDF4}'
 '.lc{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 11px;border:1px solid #E4E4E7;border-radius:8px;background:#fff;width:100%;font:inherit;color:#18181B;text-align:left;min-height:44px}'
 '.lc span{display:flex;flex-direction:column;line-height:1.3}.lc span b{font-size:10.8px}.lc span small{font-size:9.4px;color:#71717A}.lc em{font-style:normal;font-family:var(--mn);font-size:12.5px;font-weight:600}.lc em.nl{font-family:Inter,sans-serif;font-size:9.6px;color:#A1A1AA;font-weight:400}'
 'button.lc{cursor:pointer}button.lc:hover,button.lc.fakehover{border-color:#18181B}button.lc:focus-visible{outline:2px solid #18181B;outline-offset:1px}button.lc.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12.5px}'
 '.shot.ph .act{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .row,.pg .bx,.pg .sec,.pg .tile,.pg .act,.pg .lc,.pg .ee,.pg .xw';
var VAULT=12000,ISS=850,LOT=12,CT=20,ISN=2;
var S;
function g(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' g';}
function ct(h){return (h/100).toFixed(2)+' ct';}
function vault(){return VAULT-(S.iss?ISS:0);}
function bench(){return S.iss?ISS:0;}
function stones(){return LOT-(S.st?ISN:0);}
function field(){return fb({lab:'Issue to Bench 2, job J-3040',id:'iq',v:'85.0',u:'g',b:'b-issue',bt:'Issue metal',done:S.iss?'Issued':'',ctx:'Vault, 18 karat yellow gold'});}
function benchTile(){return '<div class="cd"><div class="ct">Bench 2<span class="mut" style="font-weight:500">Job J-3040</span></div><div class="bx">'+(S.iss?'<small>18 karat yellow gold</small><b id="b-g">'+g(bench())+'</b>'+(S.st?'<span class="sub" id="b-st">'+ISN+' stones, '+ct(ISN*CT)+' from D-2207</span>':'<span class="sub">Issued by weight from the vault</span>'):'<small>Metal and stones on the bench</small><span class="nl">Nothing issued to this bench yet.</span>')+'</div>'+
 (S.au?'<div class="sec"><div class="sh2">18 karat yellow gold by location</div><div class="kl'+(S.iss?' up':'')+'"><span>Vault</span><span id="l-v">'+g(vault())+'</span></div><div class="kl'+(S.iss?' up':'')+'"><span>Bench 2</span><span id="l-b">'+g(bench())+'</span></div><div class="kl"><span>Unit</span><span>grams, 0.1 g</span></div></div>':'')+'</div>';}
function moves(){var r=[];if(S.st)r.push(['Today','Safe to J-3040, lot D-2207',ISN+' stones',ct(ISN*CT),1]);if(S.iss)r.push(['Today','Vault to Bench 2, J-3040','18 karat gold',g(ISS),!S.st]);
 return '<div class="cd mv"><div class="ct">Moves<span class="mut" style="font-weight:500">Every issue and return is recorded</span></div>'+(r.length?r.map(function(x){return '<div class="row'+(x[4]?' new':'')+'"><span class="mono mut">'+x[0]+'</span><span>'+x[1]+'</span><span>'+x[2]+'</span><span class="mono">'+x[3]+'</span></div>';}).join(''):'<div class="ee">No moves recorded today.</div>')+'</div>';}
function jobs(){return '<div class="cd mv"><div class="ct">Open jobs at the benches<span class="mut" style="font-weight:500">Metal and stones issued per job</span></div>'+[['J-3040','Bench 2','Rings, 18 karat gold','Casting'],['J-3052','Bench 1','Pendants, D-2207 stones','Setting'],['J-3061','Bench 3','Bands, platinum 950','Waiting']].map(function(x){return '<div class="row"><span class="mono">'+x[0]+'</span><span>'+x[2]+'</span><span class="mut">'+x[1]+'</span><span class="mut">'+x[3]+'</span></div>';}).join('')+'</div>';}
function render(){var P=ph(),h='';
 if(S.scr==='vault'){setNav({m:'vlt',bc:['Vault','Main vault'],t:'Main vault',chip:['c-info','Counted Nov 28'],scr:'Vault'});
  if(P){h=field()+'<button type="button" class="lc'+(S.au?' on':'')+'" id="r-au"><span><b>Vault</b><small>18 karat yellow gold</small></span><em id="l-v">'+g(vault())+'</em></button><div class="lc"><span><b>Bench 2</b><small>Job J-3040</small></span>'+(S.iss?'<em id="b-g">'+g(bench())+'</em>':'<em class="nl">Nothing issued</em>')+'</div>'+
   '<button type="button" class="lc" id="r-lot"><span><b>Stone lot D-2207</b><small>Round diamonds</small></span><em>'+LOT+' stones</em></button>'+(S.au||S.iss?'':xw([['Unit','grams, 0.1 g']]));}
  else{var metal=[['18 karat yellow gold','Vault',g(vault()),'r-au'],['14 karat white gold','Vault','Counted Nov 28'],['Platinum 950','Vault','Counted Nov 28'],['Sterling silver','Vault','Counted Nov 28']];
   var lots=[['D-2207','Round diamonds, G VS1',LOT+' stones','r-lot'],['S-1180','Oval sapphires','In safe A'],['D-2190','Princess diamonds','In safe A']];
   function row(x,i,first){var inner='<span class="nm"><b>'+x[0]+'</b>'+(i===1?'<small>'+x[1]+'</small>':'')+'</span><span class="mut">'+(i===1?'':x[1])+'</span><span class="mono">'+x[2]+'</span>';return x[3]?'<button type="button" class="row'+(S.au&&x[3]==='r-au'?' on':'')+'" id="'+x[3]+'">'+inner+'</button>':'<div class="row">'+inner.replace('class="mono"','class="mut"')+'</div>';}
   h=field()+'<div class="vg"><div class="cd vl"><div class="ct">Main vault<span class="mut" style="font-weight:500">Metal in grams, stones by lot</span></div><div class="row sh"><span>Metal by alloy</span><span>Location</span><span>Balance</span></div>'+metal.map(function(x){return row(x,0);}).join('')+
    '<div class="row sh"><span>Stone lots</span><span></span><span>Held</span></div>'+lots.map(function(x){return row(x,1);}).join('')+'</div>'+benchTile()+'</div>'+moves()+jobs();}}
 else{setNav({m:'vlt',bc:['Vault',['Main vault','cb-v'],'D-2207'],t:'Stone lot D-2207',chip:['c-info','Safe A'],scr:'Stone lot',back:1});
  var tl=[['Stones',''+stones(),'s-n'],['Total weight',ct(stones()*CT),'s-ct'],['Color','G'],['Clarity','VS1']];
  if(P){h='<div class="g2">'+tl.map(function(x){return '<div class="tile'+(S.st&&x[2]?' up':'')+'"><small>'+x[0]+'</small><b'+(x[2]?' id="'+x[2]+'"':'')+'>'+x[1]+'</b></div>';}).join('')+'</div>'+
   (S.st?'<div class="lc"><span><b>Job J-3040</b><small>Bench 2</small></span><em id="j-st">'+ISN+' stones, '+ct(ISN*CT)+'</em></div>'+xw([['Cut','Round'],['Each','0.20 ct'],['Received from','Northgate Gem Supply']]):'<div class="cd act"><button type="button" class="bt pri" id="b-stones">Issue stones, '+ISN+' to J-3040</button></div>'+xw([['Cut','Round'],['Each','0.20 ct']]));}
  else{h=field()+'<div class="sg">'+tl.map(function(x){return '<div class="tile'+(S.st&&x[2]?' up':'')+'"><small>'+x[0]+'</small><b'+(x[2]?' id="'+x[2]+'"':'')+'>'+x[1]+'</b></div>';}).join('')+'</div>'+
   '<div class="vg"><div class="cd vl"><div class="ct">Lot D-2207<span class="mut" style="font-weight:500">Graded at receiving</span></div>'+[['Cut','Round brilliant'],['Each stone','0.20 ct'],['Color and clarity','G, VS1'],['Received from','Northgate Gem Supply'],['Location','Safe A, tray 3']].map(function(x){return '<div class="row"><span class="mut">'+x[0]+'</span><span></span><span>'+x[1]+'</span></div>';}).join('')+'</div>'+benchTile()+'</div>'+
   (S.st?'<div class="cd act done"><span class="tx">Issued '+ISN+' stones, '+ct(ISN*CT)+', to J-3040. Lot D-2207 now holds <b id="s-left">'+stones()+' stones, '+ct(stones()*CT)+'</b>.</span></div>':'<div class="cd act"><span class="tx">Move '+ISN+' stones from Safe A to setting job J-3040 on Bench 2.</span><button type="button" class="bt pri" id="b-stones">Issue stones</button></div>')+moves();}}
 $('pg').innerHTML=h;}
function resetState(){S={scr:'vault',au:false,iss:false,st:false};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'au',target:function(){return $('r-au');},prompt:'Open 18 karat yellow gold',where:'below',run:function(){S.au=true;render();},
 after:['Metal counted in grams','18 karat yellow gold: 1,200.0 g in the vault, nothing yet on Bench 2. Metal is held by weight, by location.'],pc:'Metal by weight'},
{id:'iss',target:function(){return $('b-issue');},prompt:'Issue 85.0 g to Bench 2',where:'below',run:function(){S.iss=true;render();},
 after:['Issue to a bench by weight','85.0 g moves to Bench 2 for J-3040. The vault drops to 1,115.0 g and the bench shows 85.0 g.'],pc:'Issue to a bench'},
{id:'lot',target:function(){return $('r-lot');},prompt:'Open stone lot D-2207',where:function(){return ph()?'above':'above';},run:function(){S.scr='lot';render();},
 after:['Stones held as graded lots','D-2207: 12 round diamonds, 2.40 ct in all, 0.20 ct each, G color, VS1 clarity.'],pc:'Graded stone lots'},
{id:'st',target:function(){return $('b-stones');},prompt:'Issue 2 stones to J-3040',where:'above',run:function(){S.st=true;render();},
 after:['Every move leaves a record','2 stones, 0.40 ct, go to J-3040. The lot keeps 10 stones, 2.00 ct, and both moves are on record.'],pc:'Moves recorded'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
