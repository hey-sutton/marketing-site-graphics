"""Chemicals card 3: Lot Tracing to the Container. A raw material lot searched forward to the batches that used it, the
containers they were filled into and the customers who received them, then one drum traced back to its raw material
lots, inside the app shell.
Start: lot search, the field prefilled with MS-2290 (read only) and no trace yet. Walkthrough: Search (825 gal), Show
batches (MO-2052 120 gal, MO-2060 180 gal, 525 left), List containers (2 totes, 13 drums, 47 pails, 62), Show customers
(7 + 28 + 27 = 62), Trace drum ALP-2052-D05 (four raw material lots, 300 + 120 + 120 + 60 = 600 gal). Sums in
numbers_check.py."""
SUMMARY = 'Lot Tracing to the Container (a raw material lot traced forward to batches, containers and customers, and one drum traced back to its lots)'
ARIA = 'Interactive product screen: search lot MS-2290, show the batches that used it, list the containers filled, show the customers, then trace drum ALP-2052-D05 back to its raw material lots'
STEPS = 5
STUDIO = dict(lede='A typical lot trace to the container, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Batch yield report', 'Container stock alert', 'Lot trace summary', 'Raw material reorder alert'],
              built_on='Lots, batches, containers and shipments', change='Adds the report, check or alert you describe')
STORY = [('Lot search', 'trc', 'field button', 'top'), ('Forward trace', 'trc', 'column button', 'center left'),
         ('Forward trace', 'trc', 'link button', 'right'), ('Customers', 'sal', 'tab', 'top left'),
         ('Container', 'trc', 'table row', 'bottom left')]

CSS = (
 '.flw{position:relative;display:grid;grid-template-columns:1fr 1fr 1fr;gap:34px;padding:10px 14px 12px;min-height:140px}.flw svg{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}'
 '.col{display:flex;flex-direction:column;justify-content:center;gap:7px;position:relative;z-index:1;min-width:0}.col>small{font-size:8.6px;color:#A1A1AA;font-weight:500;text-align:center}'
 '.nd{border:1px solid #E4E4E7;border-radius:7px;background:#fff;padding:5px 9px;display:flex;flex-direction:column;gap:1px;line-height:1.3;min-width:0}.nd small{font-size:8px;color:#71717A}.nd b{font-family:var(--mn);font-size:10px;font-weight:600}.nd span{font-family:var(--mn);font-size:9.2px}'
 '.nd.root{border-color:#18181B;box-shadow:0 0 0 1px #18181B}.nd.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.ph0{border:1px dashed #E4E4E7;border-radius:7px;background:#FAFAFA;color:#A1A1AA;font-size:8.8px;text-align:center;padding:10px 6px;line-height:1.35}'
 '.flw path{fill:none;stroke:#A1A1AA;stroke-width:1.2}'
 '.vt{padding:6px 12px 8px}.vt .st{position:relative;display:flex;justify-content:space-between;gap:8px;padding:4px 0 4px 16px;font-size:10px}.vt .st::before{content:"";position:absolute;left:3px;top:9px;width:7px;height:7px;border-radius:50%;background:#18181B}'
 '.vt .st::after{content:"";position:absolute;left:6px;top:17px;bottom:-9px;width:1px;background:#D4D4D8}.vt .st:last-child::after{display:none}.vt .st b{font-family:var(--mn);font-size:10px}.vt .st span:first-child{color:#52525B}'
 '.shot.ph .pg>.empt{flex:1 1 auto}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .nd,.pg .ph0,.pg .col>small,.pg .cbn,.pg .lnk,.pg .seg,.pg .vt,.pg .xw';
var BAT=[['MO-2052',120,600,'ALP-2052','Nov 20'],['MO-2060',180,900,'ALP-2060','Nov 27']],CON=[['Totes',2,'c-t'],['Drums',13,'c-d'],['Pails',47,'c-p']];
var CUS=[['Harborline Builders Supply',2,5,0],['Northgate Property Care',0,8,20],['Seaview Paint Center',0,0,27]];
var LOTS=[['Binder resin','BR-7731',300],['Flatting slurry','MS-2290',120],['Extender','EX-5104',120],['Additive pack','AD-0917',60]];
var S,WO={1:[['Received','Nov 14'],['Checked by','D. Reyes'],['Certificate','On file'],['Counted','825 gal'],['Other lots','MS-2241, MS-2203'],['Supplier lot','OB-77120']],2:[['MO-2052 lot','ALP-2052'],['MO-2060 lot','ALP-2060'],['MO-2052 made','Nov 20'],['MO-2060 made','Nov 27'],['Next use','MO-2071, Dec 8'],['Batch sizes','600, 900 gal'],['Store','Raw store 2']],3:[['From MO-2052','16'],['From MO-2060','46'],['Customers','3'],['Totes','275 gal each'],['Drums','55 gal each'],['Pails','5 gal each']],4:[['Harborline','2 totes, 5 drums'],['Northgate','8 drums, 20 pails'],['Seaview','27 pails'],['Totes','2']],5:[['Filled','Nov 21'],['Order','SO-7702'],['Shipped','Nov 24'],['Fill line','Line 2'],['Same batch','16 containers'],['Customer','Harborline']]};
function usedB(){return BAT.reduce(function(a,b){return a+b[1];},0);}
function nCon(){return CON.reduce(function(a,c){return a+c[1];},0);}
function cn(c){return c[1]+c[2]+c[3];}
function f1(){return fb({lab:'Raw material lot',id:'iq',v:'MS-2290',b:'b-src',bt:'Search',done:S.k>0?'Found':''});}
function nd(id,k,b,s,c){return '<div class="nd in'+(c?' '+c:'')+'" id="'+id+'"><small>'+k+'</small><b>'+b+'</b>'+(s?'<span>'+s+'</span>':'')+'</div>';}
var EDGES=[['n-l','n-b0'],['n-l','n-b1'],['n-b0','n-c0'],['n-b0','n-c1'],['n-b0','n-c2'],['n-b1','n-c0'],['n-b1','n-c1'],['n-b1','n-c2']];
function links(){var fl=$('flw');if(!fl)return;var F=fl.getBoundingClientRect(),k=F.width/fl.offsetWidth||1,p='';function bx(e){var r=e.getBoundingClientRect();return{l:(r.left-F.left)/k,t:(r.top-F.top)/k,w:r.width/k,h:r.height/k};}
 EDGES.forEach(function(e){var a=$(e[0]),b=$(e[1]);if(!a||!b)return;a=bx(a);b=bx(b);var x1=a.l+a.w,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2,m=(x1+x2)/2;p+='<path d="M'+x1+' '+y1+'C'+m+' '+y1+' '+m+' '+y2+' '+x2+' '+y2+'"/>';});fl.querySelector('svg').innerHTML=p;}
function flow(){var k=S.k;return '<div class="cd"><div class="flw" id="flw"><svg aria-hidden="true"></svg><div class="col"><small>Raw material lot</small>'+nd('n-l','Flatting slurry','MS-2290','<span id="l-rec">'+gal(825)+'</span> received','root')+'</div>'+
 '<div class="col"><small>Batches</small>'+(k>1?BAT.map(function(b,i){return nd('n-b'+i,'All Purpose Primer, '+b[4],b[0],'<span id="b-'+i+'">'+gal(b[1])+'</span> used');}).join(''):'<div class="ph0">Batches that used this lot</div><button type="button" class="cbn" id="b-bat">Show batches</button>')+'</div>'+
 '<div class="col"><small>Containers</small>'+(k>2?CON.map(function(c,i){return nd('n-c'+i,'Filled',c[0],'<span id="'+c[2]+'">'+c[1]+' '+c[0].toLowerCase()+'</span>');}).join(''):k>1?'<div class="ph0">Containers these batches filled</div><button type="button" class="lnk" id="b-cnt">List containers</button>':'<div class="ph0">Containers</div>')+'</div></div></div>';}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'trc',bc:['Traceability','Lot search'],t:'Lot search',chip:['c-info','Forward and back'],scr:'Lot search'});
  if(P)h=f1()+'<div class="empt"><b>Search a lot to trace it</b><span>Batches, containers and customers.</span></div>'+xw([['Lots on file','1,240'],['Traced this month','9'],['Container types','4']]);
  else h=f1()+'<div class="two"><div class="empt"><b>No lot searched</b><span>Search a lot to follow it to batches, containers and customers.</span></div>'+kvc('Trace covers',[['Raw material lots','Forward'],['Batches','Both ways'],['Containers','Back to lots'],['Customers','Forward']])+'</div>'+
   tbl({t:'Recent traces',sub:'This month',g:'84px 1fr 90px 76px',head:['Lot','Item','Direction','Date'],rows:[['BR-7704','Binder resin','Forward','Dec 1'],['ESW-1118B','Exterior Satin White','Back','Nov 26'],['WS-1188','White slurry','Forward','Nov 19'],['IEG-1104A','Interior Eggshell','Back','Nov 12'],['AD-0902','Additive pack','Forward','Nov 5'],['APP-1130A','All Purpose Primer','Back','Nov 3'],['EX-5091','Extender','Forward','Nov 2']].map(r4)})+tbl({t:'Lots received this week',g:'84px 1fr 90px 76px',rows:[['BR-7740','Binder resin','Raw store 1','Dec 2'],['AD-0931','Additive pack','Raw store 3','Dec 1']].map(r4)});}
 else if(k<4){setNav({m:'trc',bc:['Traceability',['Lot search','cb-ls'],'MS-2290'],t:'Lot MS-2290, forward trace',chip:['c-info',k>1?'2 batches':'Flatting slurry'],scr:'Forward trace',back:P?1:0});
  var sg=seg([['Trace'],['Customers',k>2?'t-cus':'']],0);
  if(P){if(k===1)h=vl([['Lot MS-2290','<b id="l-rec">'+gal(825)+'</b>','tot'],['Flatting slurry','Nov 14'],['Supplier','Orrin Bay Pigments']])+'<button type="button" class="cbn" id="b-bat">Show batches</button>'+xw([['PO','PO-3290'],['Location','Raw store 2'],['Container','3 totes']]);
   else if(k===2)h=vl(BAT.map(function(b,i){return [b[0],'<span id="b-'+i+'">'+gal(b[1])+'</span>'];}).concat([['Left in stock','<b id="l-left">'+gal(825-usedB())+'</b>','tot']]))+'<button type="button" class="cbn" id="b-cnt">List containers</button>'+xw([['Received','825 gal'],['Product','All Purpose Primer']]);
   else h=sg+vl(CON.map(function(c){return [c[0],'<span id="'+c[2]+'">'+c[1]+' '+c[0].toLowerCase()+'</span>'];}).concat([['Containers','<b id="c-tot">'+nCon()+'</b>','tot']]))+xw([['Batches','MO-2052, MO-2060']]);}
  else{h=(k>2?sg:f1())+flow()+(k>1?tl([['Received',gal(825)],['Used in batches',gal(usedB())],['Left in stock','<span id="l-left">'+gal(825-usedB())+'</span>','hl'],['Containers',k>2?'<span id="c-tot">'+nCon()+'</span>':'2 batches']]):tl([['Received',gal(825)],['Received on','Nov 14'],['Supplier','Orrin Bay'],['Location','Raw store 2']]));
   h+=k>1?tbl({t:'Batches that used MS-2290',g:'76px 1fr 84px 84px 90px',head:['Batch','Product','Batch size','Used','Lot made'],rows:BAT.map(function(b){return [mo(b[0]),'All Purpose Primer',mo(gal(b[2])),mo(gal(b[1])),mo(b[3]),{c:'new'}];})})+(k===2?'<div class="two">'+kvc('Lot record',[['Item','Flatting slurry'],['Received','Nov 14, PO-3290'],['Location','Raw store 2']])+kvc('Next use',[['Batch','MO-2071'],['Needs','150 gal'],['Date','Dec 8']])+'</div>':'')
    :'<div class="two">'+kvc('Lot record',[['Item','Flatting slurry'],['Supplier','Orrin Bay Pigments'],['Received','Nov 14, PO-3290'],['Location','Raw store 2']])+kvc('Receipt check',[['Counted',gal(825)],['Certificate','On file'],['Checked by','D. Reyes']],1)+'</div>'+tbl({t:'Flatting slurry lots on hand',g:'84px 1fr 90px 76px',rows:[['MS-2290','Orrin Bay Pigments','Raw store 2','Nov 14'],['MS-2241','Orrin Bay Pigments','Raw store 2','Oct 20'],['MS-2203','Orrin Bay Pigments','Raw store 1','Sep 28']].map(r4)});}}
 else if(k===4){setNav({m:'sal',bc:['Sales',['MS-2290','cb-ls'],'Customers'],t:'Customers reached by MS-2290',chip:['c-info','3 customers'],scr:'Customers',back:1});
  if(P)h=vl(CUS.map(function(c,i){return [c[0],'<span id="cu-'+i+'">'+cn(c)+'</span>'];}).concat([['Containers','<b id="cu-tot">62</b>','tot']]))+vl([['Drum ALP-2052-D05','Trace','',0,'r-drm']])+xw([['Orders','4'],['Shipped','Nov 24 to Dec 2']]);
  else h=seg([['Trace'],['Customers']],1)+tl(CUS.map(function(c,i){return [c[0].replace(/ .*/,''),'<span id="cu-'+i+'">'+cn(c)+'</span>'];}).concat([['Containers','<span id="cu-tot">62</span>','hl']]))+
   tbl({t:'Containers by customer',g:'1fr 60px 60px 60px 84px',head:['Customer','Totes','Drums','Pails','Containers'],rows:CUS.map(function(c){return [c[0],mo(c[1]),mo(c[2]),mo(c[3]),mo(cn(c))];}).concat([['Total',mo(2),mo(13),mo(47),mo(62),{c:'tot'}]])})+
   tbl({t:'Containers shipped',sub:'Each with its own number',g:'124px 1fr 76px 70px',head:['Container','Customer','Order','Shipped'],rows:[['ALP-2052-T01','Harborline Builders Supply','SO-7702','Nov 24'],['ALP-2052-D04','Harborline Builders Supply','SO-7702','Nov 24'],['ALP-2052-D05','Harborline Builders Supply','SO-7702','Nov 24',{b:'r-drm',c:'new'}]].map(function(x){var r=[mo(x[0]),x[1],mo(x[2]),mo(x[3],'mut')];if(x[4])r.push(x[4]);return r;})});}
 else{setNav({m:'trc',bc:['Traceability',['Containers','cb-ct'],'ALP-2052-D05'],t:'Drum ALP-2052-D05',chip:['c-ok','Shipped'],scr:'Container',back:1});
  var vt='<div class="cd"><div class="ct">Raw material lots<span class="mut">'+(P?'MO-2052, <b id="r-tot">'+gal(600)+'</b>':'Batch MO-2052')+'</span></div><div class="vt">'+LOTS.map(function(x,i){return '<div class="st"><span>'+x[0]+' '+x[1]+'</span><b id="r-'+i+'">'+gal(x[2])+'</b></div>';}).join('')+'</div></div>';
  if(P)h=g2([['Container','Drum, 55 gal'],['Batch','MO-2052'],['Lot','ALP-2052'],['Shipped to','Harborline']])+vt;
  else h=tl([['Container','Drum, 55 gal'],['Batch','MO-2052'],['Filled','Nov 21'],['Shipped to','Harborline']])+
   tbl({t:'Back to the raw material lots',sub:'Batch MO-2052, All Purpose Primer',g:'1fr 90px 1fr 84px',head:['Line','Lot','Supplier','Gallons'],rows:LOTS.map(function(x,i){return [x[0],mo(x[1]),['Granite Ridge Resins','Orrin Bay Pigments','Orrin Bay Pigments','Fenwick Additives'][i],'<span class="mono" id="r-'+i+'">'+gal(x[2])+'</span>',{c:'new'+(i===1?' ok':'')}];}).concat([['Batch','','','<span class="mono" id="r-tot">'+gal(600)+'</span>',{c:'tot'}]])})+
   '<div class="two"><div class="cd"><div class="ct">Drum history</div><div class="vt">'+[['Filled, fill line 2','Nov 21'],['Labeled ALP-2052-D05','Nov 21'],['Shipped on SO-7702','Nov 24']].map(function(x){return '<div class="st"><span>'+x[0]+'</span><b>'+x[1]+'</b></div>';}).join('')+'</div></div>'+kvc('Same batch',[['Containers','16']])+'</div>';}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();links();}
if('ResizeObserver'in window)new ResizeObserver(function(){if(S)links();}).observe($('pg'));
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'src',target:function(){return $('b-src');},prompt:'Search lot MS-2290',where:'below',run:function(){S.k=1;render();},
 after:['Search a raw material lot','MS-2290: 825 gal of flatting slurry received on Nov 14.'],pc:'Lot found'},
{id:'bat',target:function(){return $('b-bat');},prompt:'Show batches',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Every batch that used it','MO-2052 used 120 gal and MO-2060 used 180 gal. 525 gal is left in stock.'],pc:'Batches found'},
{id:'cnt',target:function(){return $('b-cnt');},prompt:'List containers',where:function(){return ph()?'above':'below';},run:function(){S.k=3;render();},
 after:['Down to the container','The two batches filled 2 totes, 13 drums and 47 pails: 62 containers.'],pc:'62 containers'},
{id:'cus',target:function(){return $('t-cus');},prompt:'Show customers',where:'below',run:function(){S.k=4;render();},
 after:['Every customer who received it','7 + 28 + 27 = 62 containers across three customers, each by container number.'],pc:'Customers found'},
{id:'drm',target:function(){return $('r-drm');},prompt:'Trace drum ALP-2052-D05',where:'above',run:function(){S.k=5;render();},
 after:['One drum back to its lots','ALP-2052-D05 traces to four raw material lots: 300 + 120 + 120 + 60 = 600 gal.'],pc:'Drum traced'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
