"""Jewelry card 3: Casting to Finish Steps. A step rail (cast, set, polish, finish) with metal issued, returned and lost
on the right and a finished stock tile, inside the app shell.
Start: job J-3040, casting open, 120.0 g issued, loss blank, later steps locked. The returned field is prefilled with
20.0 g (read only); the reader only clicks the button beside it. Walkthrough: Complete cast, Log return (20.0 g back
as trimmings and scrap), Complete set and polish (96.0 g in pieces, loss 4.0 g or 3.3 percent against 3.0 g expected),
Finish job (10 rings into stock, SR-5001 to SR-5010). Grams in tenths: see numbers_check.py."""
SUMMARY = 'Casting to Finish Steps (a casting job for ten gold rings with metal issued by weight, trimmings and scrap returned, metal loss shown against the expected loss, then the finished pieces received into stock with serial numbers)'
ARIA = 'Interactive product screen: complete the cast on job J-3040, log 20.0 g returned, complete setting and polishing to see 4.0 g lost against 3.0 g expected, then finish the job and receive 10 rings with serials SR-5001 to SR-5010'
STEPS = 4
STUDIO = dict(lede='A typical cast to finish job, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Add a plating step', 'Log rhodium use', 'Change the expected loss', 'Add an engraving step'],
              built_on='Jobs, steps, metal issues and serials', change='Steps, fields and loss rules')
STORY = [('Casting job', 'pro', 'step action', 'center left'), ('Casting job', 'pro', 'field button', 'top'),
         ('Casting job', 'pro', 'step action', 'center'), ('Metal loss', 'pro', 'primary button', 'bottom right')]

CSS = (
 '.jw{display:grid;grid-template-columns:1fr 206px;gap:10px}.jw>.cd{display:flex;flex-direction:column}'
 '.rl{display:grid;grid-template-columns:1fr 1fr;gap:8px}.sp{border:1px solid #E4E4E7;border-radius:8px;background:#fff;display:flex;flex-direction:column;min-width:0}'
 '.sp .sh{display:flex;align-items:center;gap:7px;height:32px;padding:0 10px;border-bottom:1px solid #F0F0F1;font-weight:600;font-size:10.6px}.sp .sh i{width:18px;height:18px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:9px;font-weight:600;background:#F4F4F5;color:#52525B;flex:none}'
 '.sp.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.sp.on .sh i{background:#18181B;color:#fff}.sp.ok .sh i{background:#DCFCE7;color:#166534}.sp.lk{background:#FAFAFA}.sp.lk .sh{color:#A1A1AA}.sp .sh .ch{margin-left:auto}'
 '.sp .bd{padding:8px 10px 10px;display:flex;flex-direction:column;gap:1px;flex:1}.sp .bd .bt{margin-top:5px;height:28px;font-size:10px}.sp.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.kl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.8;white-space:nowrap}.kl span:first-child{color:#71717A}.kl span:last-child{font-family:var(--mn);font-weight:500}.kl .nl{color:#A1A1AA;font-family:Inter,sans-serif;font-weight:400}'
 '.mt .sec{padding:7px 11px 8px;border-top:1px solid #F0F0F1}.mt .sec:first-of-type{border-top:0}.mt .kl.big span:last-child{font-size:14px;font-weight:600}.mt .kl.bad span:last-child{color:#B45309}.mt .kl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.mt .go2{margin-top:auto;padding:8px 11px;border-top:1px solid #F0F0F1}.mt .go2 .bt{width:100%;height:30px;font-size:10.2px}.flag{font-size:9.2px;color:#92400E;background:#FEF3C7;border-radius:5px;padding:4px 7px;margin-top:4px;line-height:1.4}'
 '.fs .bx{padding:9px 11px;display:flex;flex-direction:column;gap:3px}.fs .bx small{font-size:8.9px;color:#71717A}.fs .bx b{font-family:var(--mn);font-size:18px;font-weight:600}.fs .bx .nl{font-size:9.6px;color:#A1A1AA;line-height:1.45}'
 '.sr{display:flex;flex-wrap:wrap;gap:5px;padding:9px 11px}.sr span{font-family:var(--mn);font-size:9.4px;padding:3px 6px;border-radius:5px;background:#F4F4F5;border:1px solid #E4E4E7}.sr span.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#F0FDF4;border-color:#BBF7D0}'
 '.ee{padding:12px;text-align:center;color:#A1A1AA;font-size:9.6px}'
 '.vs .st{display:flex;align-items:center;gap:9px;padding:5px 10px;border-top:1px solid #F0F0F1;min-height:42px}.vs .st:first-child{border-top:0}.vs .st i{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:9.4px;font-weight:600;background:#F4F4F5;color:#52525B;flex:none}'
 '.vs .st.on i{background:#18181B;color:#fff}.vs .st.ok i{background:#DCFCE7;color:#166534}.vs .st.lk{color:#A1A1AA}.vs .st .tx{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.3}.vs .st .tx b{font-size:10.8px}.vs .st .tx small{font-size:9.6px;color:#71717A;font-family:var(--mn);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
 '.vs .st .bt{height:40px;padding:0 12px;font-size:11px}.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:5px 9px;display:flex;flex-direction:column;gap:1px;background:#fff}.tile small{font-size:8.8px;color:#71717A}.tile b{font-family:var(--mn);font-size:12.5px;font-weight:600}.tile.bad b{color:#B45309}'
 '.shot.ph .bt.wide{height:40px;width:100%;font-size:11px}.shot.ph .flag{margin:0;font-size:10px}.shot.ph.nar .fb .ctx,.shot.ph.nar .xn{display:none}.shot.ph.nar .vs .st{min-height:40px;padding:3px 10px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .sp,.pg .ct,.pg .sec,.pg .go2,.pg .bx,.pg .sr,.pg .st,.pg .tile,.pg .flag,.pg .xw,.pg .wide';
var ISSUED=1200,N=10,EACH=96,RET=200,EXP=30;
var S;
function g(t){return (t/10).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' g';}
function fin(){return N*EACH;}
function loss(){return ISSUED-fin()-RET;}
function lp(){return (Math.round(loss()*1000/ISSUED)/10).toFixed(1)+'%';}
function serial(i){return 'SR-'+(5001+i);}
function nl(t){return '<span class="nl">'+t+'</span>';}
function kl(a,b,id,cls){return '<div class="kl'+(cls?' '+cls:'')+'"><span>'+a+'</span><span'+(id?' id="'+id+'"':'')+'>'+b+'</span></div>';}
function field(){return fb({lab:'Returned as trimmings and scrap',id:'iq',v:'20.0',u:'g',b:'b-ret',bt:'Log return',done:S.k>1?'Logged':'',ctx:'Job J-3040, 10 rings in 18 karat gold, 120.0 g issued'});}
function step(n,name,st,body,btn){return '<div class="sp '+st+'"><div class="sh"><i>'+n+'</i>'+name+'<span class="ch '+(st==='ok'?'c-ok':st==='on'?'c-info':'c-idle')+'">'+(st==='ok'?'Done':st==='on'?'Open':'Locked')+'</span></div><div class="bd">'+body+(btn||'')+'</div></div>';}
function rail(){var k=S.k;
 return '<div class="rl">'+step(1,'Cast',k>0?'ok':'on',kl('Rings',k>0?'10 cast':nl('Not cast'))+kl('Flask','Flask 4'),k===0?'<button type="button" class="bt pri" id="b-cast">Complete cast</button>':'')+
  step(2,'Set',k<2?'lk':k===2?'on':'ok',kl('Stones','D-2207')+kl('Bench','Bench 2'),k===2?'<button type="button" class="bt pri" id="b-sp">Complete set and polish</button>':'')+
  step(3,'Polish',k<3?'lk':'ok',kl('Finished weight',k>2?g(EACH)+' each':nl('After polish'))+kl('Pieces',k>2?''+N:nl('After polish')))+
  step(4,'Finish',k<4?'lk':'ok',kl('Into stock',k>3?N+' rings':nl('Last step'))+kl('Serials',k>3?'SR-5001 on':nl('Assigned at finish')))+'</div>';}
function metal(){var k=S.k,h='<div class="cd mt"><div class="ct">Metal on J-3040<span class="mut" style="font-weight:500">18 karat gold</span></div><div class="sec">'+kl('Issued',g(ISSUED),'m-iss')+kl('Returned as scrap',k>1?g(RET):nl('Not logged'),'m-ret',k===2?'up':'')+kl('In finished pieces',k>2?g(fin()):nl('After polish'),'m-fin')+'</div>';
 h+='<div class="sec">'+kl('Loss',k>2?g(loss()):nl('After polish'),'m-loss',k>2?'big bad':'')+kl('Loss percent',k>2?lp():nl('After polish'),'m-pct')+kl('Expected loss',g(EXP))+(k>2?'<div class="flag" id="m-over">'+g(loss()-EXP)+' over the expected loss</div>':'')+'</div>';
 return h+(k===3?'<div class="go2"><button type="button" class="bt pri" id="b-fin">Finish job</button></div>':'')+'</div>';}
function stock(){var k=S.k;return '<div class="cd fs"><div class="ct">Finished stock<span class="ch '+(k>3?'c-ok':'c-idle')+'">'+(k>3?'Received':'Not received')+'</span></div><div class="bx">'+(k>3?'<small>Rings, 18 karat yellow gold</small><b id="f-n">'+N+' pieces</b>':'<small>Rings, 18 karat yellow gold</small><span class="nl">Pieces enter stock with serial numbers when the job finishes.</span>')+'</div>'+
 (k>3?'<div class="sr">'+Array.apply(null,{length:N}).map(function(_,i){return '<span class="new">'+serial(i)+'</span>';}).join('')+'</div>':'')+'</div>';}
function vstep(n,name,st,sub,btn){return '<div class="st '+st+'"><i>'+n+'</i><span class="tx"><b>'+name+'</b><small>'+sub+'</small></span>'+(btn||'')+'</div>';}
function render(){var P=ph(),h='',k=S.k,scr=k>3?'Finished stock':k>2?'Metal loss':'Casting job';
 setNav({m:'pro',bc:['Production',['Jobs','cb-j']].concat(k>2?[['J-3040','cb-k'],k>3?'Finished stock':'Metal loss']:['J-3040']),t:P&&k>2?(k>3?'Finished stock':'Metal loss, J-3040'):'Job J-3040, 10 rings',chip:k>3?['c-ok','Finished']:['c-info','In progress'],scr:scr,back:P&&k>2?1:0});
 if(P){if(k<3){h=(k===1||k===0?field():'')+'<div class="cd vs">'+vstep(1,'Cast',k>0?'ok':'on',k>0?'10 rings cast':'120.0 g issued',k===0?'<button type="button" class="bt pri" id="b-cast">Complete cast</button>':'')+
   vstep(2,'Set',k<2?'lk':'on',k>1?'Returned '+g(RET):'Stones from D-2207',k===2?'<button type="button" class="bt pri" id="b-sp">Set and polish</button>':'')+vstep(3,'Polish','lk','Loss after polish')+vstep(4,'Finish','lk','Serials at finish')+'</div>';
   if(k===2)h+=xw([['Issued',g(ISSUED)],['Returned as scrap',g(RET)],['Expected loss',g(EXP)]]);}
  else if(k===3){h='<div class="g2"><div class="tile"><small>Issued</small><b id="m-iss">'+g(ISSUED)+'</b></div><div class="tile"><small>In pieces</small><b id="m-fin">'+g(fin())+'</b></div><div class="tile"><small>Returned</small><b id="m-ret">'+g(RET)+'</b></div><div class="tile bad"><small>Loss, '+lp()+'</small><b id="m-loss">'+g(loss())+'</b></div></div><div class="flag" id="m-over">'+g(loss()-EXP)+' over the expected '+g(EXP)+'</div><button type="button" class="bt pri wide" id="b-fin">Finish job</button>'+xw([['Finished weight',g(EACH)+' each'],['Rings','10, 18 karat'],['Metal batch','MB-0611']]);}
  else{h='<div class="g2"><div class="tile"><small>Into stock</small><b id="f-n">'+N+' pieces</b></div><div class="tile"><small>Serials</small><b style="font-size:11px">SR-5001 to SR-5010</b></div></div><div class="cd vs">'+vstep(1,'Cast','ok','10 rings')+vstep(2,'Set and polish','ok',g(EACH)+' each')+vstep(4,'Finished','ok','Loss '+g(loss())+', '+lp())+'</div>'+xw([['Finished weight',g(EACH)+' each'],['Metal batch','MB-0611'],['Location','Showroom stock']]);}}
 else{h=field()+'<div class="jw"><div>'+rail()+'</div>'+metal()+'</div>'+stock()+'<div class="cd mt"><div class="ct">Job J-3040<span class="mut" style="font-weight:500">Stock order</span></div><div class="sec">'+kl('Piece','Solitaire ring, 18 karat yellow gold')+kl('Model','RG-118, sizes 5 to 8')+kl('Stones','From lot D-2207')+kl('Due','Dec 12')+'</div></div>';}
 $('pg').innerHTML=h;}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:8,t:5}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'cast',target:function(){return $('b-cast');},prompt:'Complete the cast',where:'below',run:function(){S.k=1;render();},
 after:['Cast, set, polish and finish','J-3040 runs four steps on one job. 120.0 g of 18 karat gold was issued, and 10 rings come out of the cast.'],pc:'Four steps'},
{id:'ret',target:function(){return $('b-ret');},prompt:'Log 20.0 g returned',where:'below',run:function(){S.k=2;render();},
 after:['Issued against returned','20.0 g of trimmings and scrap goes back against the 120.0 g issued. Setting opens next.'],pc:'Metal returned'},
{id:'sp',target:function(){return $('b-sp');},prompt:'Complete setting and polishing',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['The loss behind the job','10 rings at 9.6 g hold 96.0 g. 120.0 less 96.0 less 20.0 leaves 4.0 g lost, 3.3%, against 3.0 g expected.'],pc:'Loss shown'},
{id:'fin',target:function(){return $('b-fin');},prompt:'Finish the job',where:'above',run:function(){S.k=4;render();},
 after:['Finished pieces get serials','10 rings enter stock with serials SR-5001 to SR-5010, each tied to J-3040 and its metal.'],pc:'Serials assigned'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
