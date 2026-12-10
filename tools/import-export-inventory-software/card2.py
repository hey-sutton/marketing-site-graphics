"""Import and export card 2: Stock on the water. Open purchase orders by ship by week against open sales orders: the weekly
grid in Planning shows the week a line runs short, a planned purchase can be tried on the grid (it is a plan, not an
order), and Buy opens a purchase order with the vendor and price filled in, inside the app shell.
Start: Operations, Planning, Plan by time (CP-24E and CS-3E, six weeks, quantities in ctn). Walkthrough: the planned PO
cell of CS-3E in the week of 1/3 (60 ctn, ending -20 becomes 40), Plan by item (CS-3E Open PO still 0, Net -35), Buy
(New purchase order, quantity 1), the Quantity field (60 ctn at $86.40 = $5,184.00), Save (PO5150, Open).
Sums in numbers_check.py."""
SUMMARY = 'Stock on the water (open purchase orders by ship by week against open sales orders, the week a line runs short, a planned purchase tried on the grid, and one purchase order bought for what is not coming)'
ARIA = 'Interactive product screen: try a planned purchase of 60 cartons on the weekly planning grid, see that Plan by item still shows no open purchase order, then buy 60 cartons of the stockpot on a new purchase order'
STEPS = 5
STUDIO = dict(lede='A typical arrivals and shortages view, built on your Sutton data with Studio. Want it different? Describe the change.',
              examples=['Arrival week alert', 'Ship by change note to the customer', 'Incoming by vendor report', 'Weekly planning export'],
              built_on='Purchase orders, sales orders and items', change='Adds the alert, note or report you describe')
STORY = [('Plan by time', 'ops', 'field button', 'center right'), ('Plan by item', 'ops', 'tab', 'top left'),
         ('New purchase order', 'ops', 'row button', 'center right'), ('New purchase order', 'ops', 'field button', 'center'),
         ('Purchase order', 'ops', 'primary button', 'bottom right')]

CSS = (
 '.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.otabs button{font-size:10px;color:#52525B;padding-bottom:7px;white-space:nowrap;border:0;background:none;font-family:inherit;padding-top:0;padding-left:0;padding-right:0;margin:0}.otabs .on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs button{cursor:pointer}.otabs button:hover,.otabs button.fakehover{color:#18181B}'
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.red{color:#B91C1C}.tb .row{min-height:30px}.tb.pt .row{min-height:36px}.tb.pt .row>span:nth-child(2){text-align:left}.tb.pt .row.s1{border-top:2px solid #E4E4E7}.tb.pt .row>span:nth-child(n+3){padding-right:6px}'
 '.pcl{display:inline-block;min-width:34px;height:20px;line-height:19px;border:1px solid #D4D4D8;border-radius:5px;background:#F4F4F5;color:#52525B;font-family:var(--mn);font-size:9.6px;text-align:right;padding:0 7px;cursor:pointer}.pcl:hover,.pcl.fakehover{border-color:#18181B}.shot.ph .pcl{height:30px;line-height:29px;min-width:48px}'
 '.qf{display:inline-block;min-width:52px;height:22px;line-height:21px;border:1px solid #D4D4D8;border-radius:6px;background:#F4F4F5;color:#52525B;font-family:var(--mn);font-size:10px;text-align:right;padding:0 8px;cursor:pointer}.qf:hover,.qf.fakehover{border-color:#18181B}.qf.on{background:#fff;color:#18181B}.shot.ph .qf{height:32px;line-height:31px;min-width:60px}'
 '.up{background:#FFF4D6;border-radius:3px;padding:0 3px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:28px}.shot.ph .act .bt{height:42px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .ct,.pg .row,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .otabs,.pg .seg';
var WK=['Current','12/13','12/20','12/27','1/3','1/10'],MS=['Starting inventory','Firm SOs','Firm POs','Planned POs','Ending inventory'];
var IT=[{k:'CP-24E',n:'Enamel casserole pan, 24 cm',st:62,so:[40,60,0,0,60,0],po:[0,0,120,0,100,0]},{k:'CS-3E',n:'Enamel stockpot, 3 qt',st:20,so:[0,0,40,0,0,0],po:[0,0,0,0,0,0]}];
var PI=[['CS-3E','Enamel stockpot, 3 qt',20,0,40,15],['EB-9B','Enamel baking dish, 9 in',48,0,24,24],['MG-12S','Mug, stoneware, slate, 12 oz',134,24,100,20],['FP-28E','Enamel frying pan, 28 cm',90,80,70,30],['CP-24E','Enamel casserole pan, 24 cm',62,220,160,40]];
var PR=8640,VEN='Orvane Enamel Works';
var S,WO={0:[['Weeks','6'],['Unit','ctn'],['Items','2'],['Week starts','Sunday']],1:[['Planned PO','60 ctn'],['Week of','1/3'],['Items','2'],['Unit','ctn']],2:[['Tab','All'],['Sort','Net ascending'],['Items','5'],['Unit','ctn']],3:[['Vendor',VEN],['Item','CS-3E'],['Vendor SKU','OEW-CS3E'],['Unit','ctn']],4:[['Vendor',VEN],['Item','CS-3E'],['Vendor SKU','OEW-CS3E'],['Unit','ctn']],5:[['Vendor',VEN],['Item','CS-3E'],['Vendor SKU','OEW-CS3E'],['Unit','ctn']]};
(function(){for(var q in WO)WO[q]=WO[q].concat([['Location','Main warehouse'],['Buyer','M. Ferreira'],['Updated','Dec 10, 09:20'],['Warehouse','Main'],['Created by','M. Ferreira']]);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function pln(it,i){return it.k==='CS-3E'&&i===4&&S.k>=1?60:0;}
function gr(it){var s=[],e=[],c=it.st,i;for(i=0;i<6;i++){s.push(c);c=c-it.so[i]+Math.max(it.po[i],pln(it,i));e.push(c);}return [s,e];}
function nm(v,id){return '<span class="mono'+(v<0?' red':'')+'"'+(id?' id="'+id+'"':'')+'>'+v+'</span>';}
function net(x){return (x[2]+x[3])-(x[4]+x[5]);}
function qty(){return S.k>=4?60:1;}
function stabs(on){return '<div class="otabs">'+[['Plan by item','t-pi'],['Plan by time','']].map(function(t){var i=t[0]===on;return '<button type="button"'+(t[1]?' id="'+t[1]+'"':'')+(i?' class="on" aria-current="page"':'')+'>'+t[0]+'</button>';}).join('')+'</div>';}
function timeH(P){var h='';
 if(P){var it=IT[1],g=gr(it);return seg([['Plan by item','t-pi'],['Plan by time']],1)+vl(WK.map(function(w,i){var pc=i===4;return [(i?'Week of '+w:w),(pc?(S.k>=1?'<span class="mono up">Plan 60</span>':'<button type="button" class="pcl" id="c-pl">60</button>')+' ':'')+'<small>End</small> '+nm(g[1][i],'en-1-'+i)];}))+xw([]);}
 var rows=[];IT.forEach(function(it,j){var g=gr(it);MS.forEach(function(m,r){var c=[r?'':mo(it.k),m];for(var i=0;i<6;i++){var v=r===0?g[0][i]:r===1?it.so[i]:r===2?it.po[i]:r===3?(pln(it,i)||''):g[1][i],id=r===0?'st-'+j+'-'+i:r===4?'en-'+j+'-'+i:'';
  if(r===3){c.push(it.k==='CS-3E'&&i===4?(S.k>=1?'<span class="mono up" id="pl-4">60</span>':'<button type="button" class="pcl" id="c-pl">60</button>'):'');}else c.push(r===1||r===2?mo(v):nm(v,id));}
  c.push({c:r===0?'s1':''});rows.push(c);});});
 return stabs('Plan by time')+tbl({t:'Plan by time',sub:'Week of 12/6 and the next five, ctn',cl:'pt',g:'48px 106px repeat(6,1fr)',head:['Item','Measurement','Current','Week of 12/13','Week of 12/20','Week of 12/27','Week of 1/3','Week of 1/10'],rows:rows})+act('Weeks start on Sunday. A red number is a negative ending inventory.','');}
function itemH(P){var sorted=PI.slice().sort(function(a,b){return net(a)-net(b);});
 if(P)return seg([['Plan by item'],['Plan by time']],0)+vl(sorted.map(function(x){var n=net(x);return [x[0]+' <span class="mut">'+x[2]+' on hand</span>','<span class="'+(n<0?'red':'')+'">Net '+n+'</span>'+(x[0]==='CS-3E'?'<button type="button" class="bt" id="b-buy">Buy</button>':'')];}))+xw([]);
 return stabs('Plan by item')+tbl({t:'Plan by item',sub:'Tab All, Net ascending',g:'1fr 54px 54px 54px 78px 48px 54px',head:['Item','On hand','Open PO','Open SO','Min stock level','Net','Action'],rows:sorted.map(function(x,i){var n=net(x);return [mo(x[0])+' '+x[1],mo(x[2]),'<span class="mono" id="op-'+i+'">'+x[3]+'</span>',mo(x[4]),mo(x[5]),'<span class="mono'+(n<0?' red':'')+'" id="nt-'+i+'">'+n+'</span>',x[0]==='CS-3E'?'<button type="button" class="bt" id="b-buy">Buy</button>':'',{c:i?'':'new'}];})});}
function poH(P){var q=qty(),sub=q*PR,sv=S.k>=5;
 var cost=[['Subtotal','<span id="p-s">'+m2(sub/100)+'</span>'],['Shipping & delivery',m2(0)],['Est. tax',m2(0)],['Total','<b id="p-t">'+m2(sub/100)+'</b>']];
 if(P)return vl([['Vendor',VEN],['CS-3E',(sv?'<span id="p-q">':'<button type="button" class="qf'+(q>1?' on':'')+'" id="p-q">')+q+' ctn'+(sv?'</span>':'</button>')+' <small>'+m2(PR/100)+'</small>'],['Total','<b id="p-t">'+m2(sub/100)+'</b>','tot']])+(sv?act('PO5150 is Open.','','ok'):act('','<button type="button" class="bt pri" id="b-save">Save</button>'))+xw([]);
 return '<div class="two">'+kvc('Vendor',[['Vendor',VEN],['Status',sv?'Open':'New']])+kvc('Bill & ship to',[['Ship to','Fennick Row Imports, Main warehouse'],['Bill to','Same as ship to']])+'</div>'+
  tbl({t:'Items',sub:'Vendor prices',g:'1fr 74px 84px 74px 84px',head:['Item','Vendor SKU','Quantity','Price per ctn','Total'],rows:[[mo('CS-3E')+' Enamel stockpot, 3 qt',mo('OEW-CS3E'),(sv?'<span class="mono" id="p-q">':'<button type="button" class="qf'+(q>1?' on':'')+'" id="p-q">')+q+' ctn'+(sv?'</span>':'</button>'),mo(m2(PR/100)),mo(m2(sub/100)),{c:'new'}]]})+
  kvc('Cost',cost)+(sv?act('Saved as PO5150. Status Open, total '+m2(sub/100)+'.','','ok'):act('','<button type="button" class="bt pri" id="b-save">Save</button>'));}
function render(){var P=ph(),h='',k=S.k;
 if(k<2){setNav({m:'ops',bc:['Operations','Planning','Plan by time'],t:'Planning',chip:null,scr:'Plan by time'});h=timeH(P);}
 else if(k===2){setNav({m:'ops',bc:['Operations','Planning','Plan by item'],t:'Planning',chip:null,scr:'Plan by item'});h=itemH(P);}
 else{var sv=k>=5;setNav({m:'ops',bc:['Operations',['Planning','cb-pl'],sv?'PO5150':'New purchase order'],t:sv?'Purchase order PO5150':'New purchase order',chip:sv?['c-info','Open']:null,scr:sv?'Purchase order':'New purchase order',back:1});h=poH(P);}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'pl',target:function(){return $('c-pl');},prompt:'Try a planned purchase',where:function(){return ph()?'above':'below';},run:function(){S.k=1;render();},
 after:['Try a planned purchase on the weekly grid','CS-3E: 60 ctn planned for the week of 1/3, ending inventory goes from -20 to 40.'],pc:'Planned 60 ctn, week of 1/3'},
{id:'pi',target:function(){return $('t-pi');},prompt:'Open Plan by item',where:'below',run:function(){S.k=2;render();},
 after:['A plan is not an order','CS-3E still shows Open PO 0 and Net -35. The grid plan created nothing.'],pc:'CS-3E: Open PO 0, Net -35'},
{id:'buy',target:function(){return $('b-buy');},prompt:'Buy CS-3E',where:function(){return ph()?'above':'end';},run:function(){S.k=3;render();},
 after:['Buy opens the order with the vendor and price filled in','Orvane Enamel Works, OEW-CS3E at $86.40 per ctn, quantity 1.'],pc:'Vendor and price filled in'},
{id:'q',target:function(){return $('p-q');},prompt:'Set the quantity',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Order what the weeks call for','60 ctn at $86.40 is $5,184.00.'],pc:'60 ctn, $5,184.00'},
{id:'sv',target:function(){return $('b-save');},prompt:'Save the purchase order',where:'above',run:function(){S.k=5;render();},
 after:['On the water as soon as it is sent','PO5150 is Open for $5,184.00.'],pc:'PO5150 Open, $5,184.00'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
