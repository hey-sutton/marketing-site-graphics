"""Plastics card 3: Press & Mold Scheduling. Layout: a run form and a mold bookings panel across the top, the press schedule board under
them (rows grouped by press with hour subtotals), and a press load panel that stays empty until step 5. No machine monitoring.
Hours to 0.1, percent whole (half up), compound to 0.1 lb. A press day is 24 hours and the board starts Monday at 00:00."""
SUMMARY = 'Press & Mold Scheduling (a run added to a press schedule with its mold and hours, a mold conflict caught and cleared by resequencing, compound reserved, the run released to its press, and press load for the days ahead)'
ARIA = 'Interactive product screen: add RUN-7720 for 40,000 caps to the Press 4 schedule with mold M-0412, see that the mold is also booked on Press 3, move the run up to clear the overlap, reserve 1,100.0 lb of compound, release the run, and check press load'
STEPS = 5
STUDIO = dict(lede='A typical press schedule screen, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['A press and mold schedule board', 'A changeover list', 'A weekly press load view', 'A due date risk list'],
              built_on='Runs, molds, presses and routings', change='Boards, fields and views')

CSS = (
 '.b3{display:flex;flex-direction:column;gap:10px;padding:12px 40px 0 16px;height:596px}'
 '.top{display:grid;grid-template-columns:292px 1fr;gap:12px;flex:none}'
 '.rf .g{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px 7px;padding:7px 10px}.rf .ft{padding:0 10px 8px;display:flex;flex-direction:column;gap:5px}.rf .ft .bt{width:100%}.rf .ft .ch{align-self:flex-start;white-space:normal}'
 '.mb .row{grid-template-columns:50px 46px 1fr auto;min-height:24px;font-size:9.4px;white-space:nowrap}.mb .nt{padding:7px 10px;font-size:9px;line-height:1.4;color:#52525B;border-top:1px solid #F0F0F1}'
 '.bd{flex:none}.bd .row{grid-template-columns:52px 1fr 44px 46px 34px 54px 72px 58px;min-height:20px;font-size:9.4px;white-space:nowrap}.bd .row span:nth-child(2){overflow:hidden;text-overflow:ellipsis}'
 '.bd .row span:nth-child(4),.bd .row span:nth-child(5){text-align:right}.bd .gh{display:flex;justify-content:space-between;background:#FAFAFA;font-weight:600;font-size:9.6px;min-height:20px}'
 '.bd .bt{height:20px;padding:0 9px;font-size:9px;min-height:0;line-height:1}'
 '.ld{display:flex;flex-direction:column;flex:1 1 0;min-height:76px}.ld .pd{padding:9px 10px;display:flex;align-items:center;gap:12px}.ld .tls{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:8px 10px;flex:1;align-items:stretch}'
 '.ld .tl{border:1px solid #E4E4E7;border-radius:7px;padding:5px 8px;display:flex;flex-direction:column;justify-content:center;gap:3px;background:#FAFAFA}.ld .tl small{font-size:8.6px;color:#71717A}.ld .tl b{font-size:12.6px;font-weight:600}.ld .tl .l2{display:flex;align-items:center;gap:6px;font-size:9px}.ld .tl.t{background:#fff;border-color:#18181B}'
 '.ld .bar{display:block;flex:1;height:6px;border-radius:3px;background:#E4E4E7;overflow:hidden}.ld .bar i{display:block;height:100%;background:#18181B;border-radius:3px;transition:width .6s ease}'
)

WIN = (
 '<div class="hd"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="2" y="3" width="12" height="10" rx="1.5" stroke="#18181B" stroke-width="1.2"/><path d="M5 3v10M2 7h3M2 10h3M8 6.5h4M8 9.5h3" stroke="#18181B" stroke-width="1.2"/></svg>'
 '<span class="tt">Production</span><span class="ch c-idle" id="hst">RUN-7720 not scheduled</span><span class="sb grow">Ridgeway Plastics, week of 11/09</span></div>'
 '<div class="b3"><div class="top"><div class="cd rf frm" id="rf"></div><div class="cd mb" id="mb"></div></div>'
 '<div class="cd bd" id="bd"></div><div class="cd ld" id="ld"></div></div>'
)

JS = r'''
var FOC='.hd>*,.rf .ct,.rf .fld,.rf .ft>*,.mb .ct,.mb .row,.mb .nt,.bd .ct,.bd .row,.ld .ct,.ld .row,.ld .pd>*';
var PER=0.0275,DAYS=['Mon','Tue','Wed','Thu','Fri'],WIN_H=72,PRESSES=['Press 3','Press 4','Press 6'];
var RUNS={r7717:['RUN-7717','CAP-28 white','M-0388',36000,1500,'Released'],r7718:['RUN-7718','CAP-38 natural','M-0415',24000,1000,'Planned'],r7719:['RUN-7719','CAP-38 black','M-0412',30000,2000,'Planned'],
r7720:['RUN-7720','CAP-38 black','M-0412',40000,2000,'Planned'],r7722:['RUN-7722','CAP-38 black','M-0420',30000,1500,'Planned']};
var S;
function f1(n){return n.toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1});}
function int(v){v=String(v).trim().replace(/,/g,'');return /^\d{1,6}$/.test(v)?parseInt(v,10):-1;}
function val(i){return String($(i).value).trim();}
function pad(n){return (n<10?'0':'')+n;}
function hm(h){var m=Math.round(h*60);return pad(Math.floor(m/60))+':'+pad(m%60);}
function tm(h){var d=Math.floor(h/24+1e-9);return DAYS[d]+' '+hm(h-d*24);}
function rng(s,e){var d=Math.floor(s/24+1e-9),de=Math.floor((e-1e-9)/24);return tm(s)+' to '+(de===d?hm(e-de*24):tm(e));}
function rn(id){var r=RUNS[id];return{id:r[0],it:r[1],mold:r[2],caps:id==='r7720'?S.caps:r[3],rate:r[4],st:id==='r7720'?S.st:r[5]};}
function plan(){var o={};PRESSES.forEach(function(p){var t=0;S.ord[p].forEach(function(id){var r=rn(id),h=r.caps/r.rate;o[id]={p:p,s:t,e:t+h,h:h};t+=h;});});return o;}
function ovl(){var pl=plan(),ids=Object.keys(pl),out=[];for(var i=0;i<ids.length;i++)for(var j=i+1;j<ids.length;j++){var a=ids[i],b=ids[j];if(rn(a).mold!==rn(b).mold)continue;
var o=Math.min(pl[a].e,pl[b].e)-Math.max(pl[a].s,pl[b].s);if(o>1e-9)out.push([a,b,o]);}return out;}
function hrs(p){var pl=plan(),t=0;S.ord[p].forEach(function(id){t+=pl[id].h;});return Math.round(t*10)/10;}
function pc(h){return Math.round(h/WIN_H*100);}
function lb(){return f1(Math.round(S.caps*PER*10)/10);}
function render(){
var cf=S.add?ovl():[],bad={};cf.forEach(function(c){bad[c[0]]=1;bad[c[1]]=1;});
var r='<div class="ct"><span>Run <span class="mono">RUN-7720</span></span><span class="ch '+(S.rel?'c-info':'c-idle')+'">'+(S.rel?'Released':S.add?'Scheduled':'Not scheduled')+'</span></div><div class="g">'+
'<label class="fld"><small>Run</small><input value="RUN-7720" disabled></label><label class="fld"><small>Item</small><input value="CAP-38" disabled></label>'+
'<label class="fld" id="fc"><small>Caps</small><input id="ic" value="'+S.v.c+'" inputmode="numeric" autocomplete="off"'+(S.add?' disabled':'')+'><span class="em">Whole caps, up to 48,000</span></label>'+
'<label class="fld"><small>Press</small><input value="Press 4" disabled></label><label class="fld"><small>Mold</small><input value="M-0412" disabled></label><label class="fld"><small>Caps per hour</small><input value="2,000" disabled></label></div><div class="ft">';
if(!S.add)r+='<button type="button" class="bt pri" id="add">Add to schedule</button>';
else if(!S.res)r+='<button type="button" class="bt'+(cf.length?'':' pri')+'" id="res">Reserve compound</button>';
else if(!S.rel)r+='<span class="ch c-info" id="rsv">'+lb()+' lb of BLK-PP-92 reserved</span><button type="button" class="bt pri" id="rel">Release run</button>';
else r+='<span class="ch c-info" id="rsv">'+lb()+' lb of BLK-PP-92 reserved</span><button type="button" class="bt done" disabled>Released to Press 4</button>';
r+='</div>';$('rf').innerHTML=r;
var pl=plan(),m='<div class="ct"><span>Mold <span class="mono">M-0412</span></span><span class="mut" style="font-weight:500">Bookings this week</span></div>';
var bk=['r7719'];if(S.add)bk.push('r7720');bk.sort(function(a,b){return pl[a].s-pl[b].s;});
bk.forEach(function(id){var x=pl[id],isc=!!bad[id];m+='<div class="row'+(id==='r7720'&&S.anim==='r7720'?' in':'')+'"><span class="mono">'+rn(id).id+'</span><span class="mut">'+x.p+'</span><span class="mono">'+rng(x.s,x.e)+'</span><span class="ch '+(isc?'c-bad':(S.add?'c-ok':'c-idle'))+'">'+(isc?'Overlap':(S.add?'Clear':'Booked'))+'</span></div>';});
if(!S.add)m+='<div class="nt">Add the run to see whether its mold is free.</div>';
else if(cf.length)m+='<div class="nt" id="ov">Overlap '+f1(Math.round(cf[0][2]*10)/10)+' h. Mold M-0412 can only be on one press at a time.</div>';
else m+='<div class="nt" id="clr">No overlap. Mold M-0412 is free when each run starts.</div>';
$('mb').innerHTML=m;
var b='<div class="ct">Press schedule<span class="mut" style="font-weight:500">Runs in order, hours at the planned rate</span></div><div class="row h"><span>Run</span><span>Item</span><span>Mold</span><span>Caps</span><span>Hours</span><span>Starts</span><span>Status</span><span></span></div>';
PRESSES.forEach(function(p){b+='<div class="row gh"><span>'+p+'</span><span class="mono" id="t'+p.slice(-1)+'">'+f1(hrs(p))+' h</span></div>';
S.ord[p].forEach(function(id,i){var x=pl[id],q=rn(id),st=bad[id]?['c-bad','Mold conflict']:[q.st==='Released'?'c-info':'c-idle',q.st];
b+='<div class="row'+(S.anim===id?' in':'')+'"><span class="mono">'+q.id+'</span><span>'+q.it+'</span><span class="mono">'+q.mold+'</span><span class="mono">'+n0(q.caps)+'</span><span class="mono" id="h'+id+'">'+f1(Math.round(x.h*10)/10)+'</span><span class="mono" id="s'+id+'">'+tm(x.s)+'</span><span><span class="ch '+st[0]+'">'+st[1]+'</span></span><span>'+(id==='r7720'&&bad[id]&&i>0?'<button type="button" class="bt pri" id="mv">Move up</button>':'')+'</span></div>';});});
$('bd').innerHTML=b;
var l='<div class="ct">Press load<span class="mut" style="font-weight:500">Monday to Wednesday, 72 h per press</span></div>';
if(!S.load)l+='<div class="pd" style="flex-direction:column;align-items:stretch;gap:8px"><div class="empt" id="lme" style="padding:12px 14px"><b>Nothing to show yet</b><span>See how full each press is across the first three days.</span></div><button type="button" class="bt'+(S.rel?' pri':'')+'" id="load">Press load</button></div>';
else{var tot=0;l+='<div class="tls">';PRESSES.forEach(function(p){var h=hrs(p);tot+=h;l+='<div class="tl in"><small>'+p+'</small><b class="mono" id="l'+p.slice(-1)+'">'+f1(h)+' h</b><span class="l2"><span class="bar"><i style="width:'+Math.min(100,pc(h))+'%"></i></span><span class="mono" id="p'+p.slice(-1)+'">'+pc(h)+'%</span></span></div>';});
tot=Math.round(tot*10)/10;l+='<div class="tl t in"><small>All presses</small><b class="mono" id="lt">'+f1(tot)+' h</b><span class="l2"><span class="bar"><i style="width:'+Math.round(tot/(WIN_H*3)*100)+'%"></i></span><span class="mono" id="pt">'+Math.round(tot/(WIN_H*3)*100)+'%</span></span></div></div>';}
$('ld').innerHTML=l;
$('hst').textContent=S.rel?'RUN-7720 released to Press 4':S.add?'RUN-7720 on Press 4':'RUN-7720 not scheduled';$('hst').className='ch '+(S.rel?'c-ok':S.add?'c-info':'c-idle');
S.anim='';}
$('rf').addEventListener('input',function(e){if(e.target.id==='ic')S.v.c=e.target.value;});
function resetState(){S={add:false,res:false,rel:false,load:false,anim:'',caps:40000,st:'Planned',v:{c:'40,000'},ord:{'Press 3':['r7717','r7719'],'Press 4':['r7718'],'Press 6':['r7722']}};render();}
function okCaps(){var c=int(val('ic')),b=!(c>0&&c<=48000);$('fc').classList.toggle('err',b);return !b;}
var CAPAT=function(hh){return S.load?{l:14,t:56}:{l:14,t:visH()-hh-14};};
var ST=[
{id:'add',target:function(){return $('add');},prompt:'Click Add to schedule',where:'below',ok:okCaps,
 run:function(){S.caps=int(val('ic'));S.add=true;S.ord['Press 4'].push('r7720');S.anim='r7720';render();},
 after:function(){var o=ovl();return['A new run lands on a press schedule with its mold and its hours','RUN-7720 is '+f1(S.caps/2000)+' h on Press 4. Mold M-0412 is also booked on RUN-7719, overlapping '+f1(Math.round(o[0][2]*10)/10)+' h.'];}},
{id:'mv',target:function(){return $('mv');},prompt:'Click Move up',where:'above',
 run:function(){S.ord['Press 4']=['r7720','r7718'];render();},
 after:function(){var pl=plan();return['Put the run first on the press and the mold conflict clears','RUN-7720 runs '+rng(pl.r7720.s,pl.r7720.e)+'. RUN-7718 follows from '+tm(pl.r7718.s)+'. Mold M-0412 no longer overlaps.'];}},
{id:'res',target:function(){return $('res');},prompt:'Click Reserve compound',where:'below',
 run:function(){S.res=true;render();},
 after:function(){return['Reserve the material before the run starts',lb()+' lb of BLK-PP-92 is reserved for RUN-7720 ('+n0(S.caps)+' caps at 0.0275 lb).'];}},
{id:'rel',target:function(){return $('rel');},prompt:'Click Release run',where:'below',
 run:function(){S.rel=true;S.st='Released';render();},
 after:function(){return['Release sends the run to its press','RUN-7720 is released to Press 4 with mold M-0412 and its compound reserved.'];}},
{id:'load',target:function(){return $('load');},prompt:'Click Press load',where:'above',
 run:function(){S.load=true;render();},
 after:function(){var t=Math.round((hrs('Press 3')+hrs('Press 4')+hrs('Press 6'))*10)/10;return['See how full every press is before you commit the week','Press 3 '+f1(hrs('Press 3'))+' h, Press 4 '+f1(hrs('Press 4'))+' h, Press 6 '+f1(hrs('Press 6'))+' h, '+f1(t)+' h in all.'];}}];
'''
