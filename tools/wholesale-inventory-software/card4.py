"""Wholesale distributors card 4: Rep commissions by product line, a view built with Studio on Sutton orders and
shipments (Sutton has no standard commission engine). Pick a rep and a month, see shipped sales earn commission by
product line, open the lines behind one product line, see the running balance, and review an adjustment before it posts.
Start: Reports, Rep Commissions, the field prefilled with R. Delgado, Nov 2026 (read only). Walkthrough: Show
(18,450 x 6% + 12,300 x 4% + 8,640 x 5% + 5,200 x 7% = 1,107 + 492 + 432 + 364 = $2,395.00 on $44,590.00 shipped), open
Janitorial (372 + 291 + 234 + 210 = $1,107.00), Balance tab (640.00 opening, 640.00 paid, 2,395.00 earned: $2,395.00),
Add Adjustment (split credit on SO-10461, half of $234.00 = -$117.00), Post Adjustment (balance $2,278.00).
Sums in numbers_check.py."""
SUMMARY = 'Rep commissions by product line, built with Studio (a rep and month picked, shipped sales earning commission by product line, the lines behind one product line, a running balance and an adjustment reviewed before it posts)'
ARIA = 'Interactive product screen: show November commissions for rep R. Delgado by product line, open the janitorial lines, open the running balance, then review and post a split credit adjustment'
STEPS = 5
STUDIO = dict(lede='Rep commissions are built with Studio, on your Sutton orders and shipments. Want other rates or rules? Describe the change.',
              examples=['Rate by customer', 'Pay on paid invoices only', 'Team split rules', 'Monthly statement per rep'],
              built_on='Shipped orders, items and product lines', change='Rates, splits, statements and payouts')
STORY = [('Commissions', 'rep', 'field button', 'top'), ('By product line', 'rep', 'row button', 'center'),
         ('Janitorial lines', 'rep', 'tab', 'top left'), ('Balance', 'rep', 'inline button', 'right'),
         ('Adjustment', 'rep', 'primary button', 'bottom right')]

CSS = (
 '.tb .row .bt{padding:3px 9px;font-size:9.6px}.shot.ph .pg>.empt{flex:1 1 auto}'
 '.fb input.w{width:170px}.shot.ph .fb .fbl{flex:1 1 100%}.shot.ph .fb input.w{width:100%}.shot.ph .fb .go{flex:1 1 100%}.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.12);overflow:hidden}.dlg .ct{height:36px;font-size:11.4px}.dlg .ft{display:flex;justify-content:flex-end;gap:8px;padding:10px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px}'
 '.shot.ph.nar .xw .row{min-height:19px}.shot.ph.nar .vl .vr{min-height:30px}.vl .vr .bt{padding:0 10px;height:30px;font-size:10.2px;margin-left:6px}'
)

WIN = ''

JS = r'''
var FOC='.rail .ni,.bc,.phd>*,.bn .bi,.pg .fb>*,.pg .ct,.pg .tile,.pg .row,.pg .empt,.pg .vr,.pg .kvl,.pg .act,.pg .xw,.pg .seg,.pg .dlg';
var PLN=[['Janitorial',1845000,6],['Paper',1230000,4],['Food service',864000,5],['Gloves and safety',520000,7]];
var JL=[['SO-10432','Bayline Property Group','Nov 6',620000],['SO-10447','Harbor Point Facilities','Nov 12',485000],['SO-10461','Westfall Clinic Group','Nov 19',390000],['SO-10418','Corwin Street Deli','Nov 26',350000]];
var OPEN=64000,ADJ=-11700;
var S,WO={0:[['Reps','5'],['Paid','On the 15th'],['Earned on','Shipped lines'],['Rates','By product line'],['Product lines','4'],['Built with','Studio'],['Data','Orders and shipments'],['Month','November 2026']],1:[['Orders shipped','14'],['Rates','By product line'],['Paid on','Dec 15'],['Built with','Studio'],['Shipped sales','$44,590.00'],['Month','November 2026'],['Territory','Facilities and schools'],['Rep','R. Delgado']],2:[['Rate','6%'],['Orders','4'],['Shipped','Nov 6 to Nov 26'],['Built with','Studio'],['Shipped sales','$18,450.00'],['Items','214 SKUs'],['Rep','R. Delgado'],['Month','November 2026']],3:[['Next payout','Dec 15'],['Rep','R. Delgado'],['Built with','Studio'],['Opening','$640.00'],['Last payout','Nov 15'],['Territory','Facilities and schools'],['Month','November 2026'],['Entries','3']],4:[['Second rep','K. Lindqvist, +117.00'],['Approved by','A. Brandt'],['Built with','Studio'],['Reason','Split credit'],['Share moved','50%'],['On order','$234.00'],['Rep','R. Delgado'],['Month','November 2026']],5:[['K. Lindqvist','+117.00'],['Next payout','Dec 15'],['Built with','Studio'],['Approved by','A. Brandt'],['Entries','4'],['Rep','R. Delgado'],['Month','November 2026'],['Territory','Facilities and schools']]};
(function(){var x=[['Company','Marlow Creek Supply'],['Reps','5'],['Payout day','15th'],['Updated','Dec 4, 09:20']];for(var q in WO)WO[q]=WO[q].concat(x);})();
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function com(x){return x[1]*x[2]/100;}
function sales(){return PLN.reduce(function(a,x){return a+x[1];},0);}
function earned(){return PLN.reduce(function(a,x){return a+com(x);},0);}
function bal(){return OPEN-OPEN+earned()+(S.k>4?ADJ:0);}
function f1(){return fb({lab:'Rep and month',id:'iq',v:'R. Delgado, Nov 2026',b:'b-sh',bt:'Show Commissions',done:S.k>0?'Shown':''});}
function tabs(on){return seg([['By Product Line'],['Balance','t-bal']],on);}
function ledger(){var r=[[mo('Nov 1'),'Opening balance, October',mo(cc(OPEN)),mo(cc(OPEN))],[mo('Nov 15'),'Paid, October',mo('-'+cc(OPEN)),mo(cc(0))],[mo('Nov 30'),'Earned, November, 4 product lines',mo(cc(earned())),mo(cc(earned()))]];
 if(S.k>4)r.push([mo('Dec 4'),'Split credit, SO-10461, K. Lindqvist',mo('-'+cc(-ADJ)),'<span class="mono" id="bl-b2">'+cc(bal())+'</span>',{c:'new'}]);return r;}
function render(){var P=ph(),h='',k=S.k;
 if(k===0){setNav({m:'rep',bc:['Reports','Rep Commissions'],t:'Rep Commissions',chip:['c-info','Built in Studio'],scr:'Commissions'});
  if(P)h=f1()+'<div class="empt"><b>Pick a rep and a month</b><span>Commission on shipped lines, by product line.</span></div>'+xw([]);
  else h=f1()+'<div class="empt"><b>No rep selected</b><span>Commission is earned on shipped lines, at the rate for each product line.</span></div>'+
   tbl({t:'Rates by product line',sub:'Set in Studio',g:'1fr 80px 1fr',head:['Product line','Rate','Applies to'],rows:[['Janitorial',mo('6%'),'Shipped lines'],['Paper',mo('4%'),'Shipped lines'],['Food service',mo('5%'),'Shipped lines'],['Gloves and safety',mo('7%'),'Shipped lines']]})+
   tbl({t:'Reps',g:'1fr 1fr 90px',head:['Rep','Territory','Last payout'],rows:[['R. Delgado','Facilities and schools',mo('Nov 15')],['K. Lindqvist','Clinics',mo('Nov 15')],['T. Osei','Food service',mo('Nov 15')],['L. Brandvold','Property managers',mo('Nov 15')],['P. Navarro','House accounts',mo('Nov 15')]]});}
 else if(k===1){setNav({m:'rep',bc:['Reports',['Rep Commissions','cb-rc'],'R. Delgado'],t:'R. Delgado, November',chip:['c-info','Built in Studio'],scr:'By product line',back:P?1:0});
  var tt=[['Shipped sales','<span id="c-s">'+cc(sales())+'</span>'],['Earned','<span id="c-e">'+cc(earned())+'</span>','hl'],['Product lines','4'],['Orders','14']];
  if(P)h=vl(PLN.map(function(x,i){return [x[0]+' <span class="mut">'+x[2]+'%</span>',cc(com(x))+(i?'':'<button type="button" class="bt" id="b-jan">Lines</button>')];}).concat([['Earned','<b id="c-e">'+cc(earned())+'</b>','tot']]))+xw([]);
  else h=tabs(0)+tl(tt)+tbl({t:'By product line',sub:'Shipped Nov 1 to Nov 30',g:'1fr 96px 50px 90px 64px',head:['Product line','Shipped','Rate','Commission',''],rows:PLN.map(function(x,i){return [x[0],mo(cc(x[1])),mo(x[2]+'%'),'<span class="mono" id="pl-'+i+'">'+cc(com(x))+'</span>',i?'':'<button type="button" class="bt" id="b-jan">Lines</button>',{c:'new'}];}).concat([['Total','<span class="mono">'+cc(sales())+'</span>','','<span class="mono">'+cc(earned())+'</span>','',{c:'tot'}]])})+
   act('Only shipped lines earn. An open order counts once it ships.','');}
 else if(k===2){setNav({m:'rep',bc:['Reports',['Rep Commissions','cb-rc'],'R. Delgado','Janitorial'],t:'Janitorial, 6%',chip:['c-info','Built in Studio'],scr:'Janitorial lines',back:1});
  if(P)h=tabs(0)+vl(JL.map(function(x){return [x[0]+' <span class="mut">'+x[1].split(' ')[0]+'</span>',cc(x[3]*6/100)];}).concat([['Janitorial','<b id="j-t">'+cc(com(PLN[0]))+'</b>','tot']]))+xw([]);
  else h=tabs(0)+tbl({t:'Janitorial lines shipped in November',sub:'R. Delgado, 6%',g:'70px 1fr 60px 90px 80px',head:['Order','Customer','Shipped','Sales','Commission'],rows:JL.map(function(x,i){return [mo(x[0]),x[1],mo(x[2]),mo(cc(x[3])),'<span class="mono" id="jl-'+i+'">'+cc(x[3]*6/100)+'</span>',{c:'new'}];}).concat([['Total','','',mo(cc(PLN[0][1])),'<span class="mono" id="j-t">'+cc(com(PLN[0]))+'</span>',{c:'tot'}]])})+
   '<div class="two">'+kvc('Product line',[['Rate','6%'],['Items','214 SKUs'],['Examples','DS-24L, FC-2, HS-8']])+kvc('November',[['Shipped sales',cc(PLN[0][1])],['Commission',cc(com(PLN[0]))]])+'</div>';}
 else if(k===4){setNav({m:'rep',bc:['Reports',['Rep Commissions','cb-rc'],'R. Delgado','Adjustment'],t:'New adjustment',chip:['c-idle','Draft'],scr:'Adjustment',back:1});
  var rows=[['Order','SO-10461'],['Reason','Split credit with K. Lindqvist'],['Commission on order',cc(23400)],['Share moved','50%'],['Adjustment','<span id="ad-a">-'+cc(-ADJ)+'</span>'],['Balance after','<span id="ad-b">'+cc(earned()+ADJ)+'</span>']];
  if(P)h=vl(rows.slice(0,1).concat(rows.slice(4)))+act('','<button type="button" class="bt pri" id="b-post">Post Adjustment</button>')+xw([]);
  else h='<div class="dlg"><div class="ct">New adjustment<span class="mut" style="font-weight:500">R. Delgado, November</span></div>'+kv(rows)+'<div class="ft"><button type="button" class="bt">Cancel</button><button type="button" class="bt pri" id="b-post">Post Adjustment</button></div></div>'+
   act('Review before it posts: the balance goes from $2,395.00 to $2,278.00, and K. Lindqvist gets the other $117.00.','')+
   tbl({t:'Balance now',g:'70px 1fr 90px 90px',head:['Date','Entry','Amount','Balance'],rows:ledger()});}
 else{var po=k>4;setNav({m:'rep',bc:['Reports',['Rep Commissions','cb-rc'],'R. Delgado','Balance'],t:'R. Delgado, balance',chip:['c-info','Built in Studio'],scr:'Balance',back:1});
  var tt=[['Opening','<span>'+cc(OPEN)+'</span>'],['Paid','-'+cc(OPEN)],['Earned','<span>'+cc(earned())+'</span>'],['Balance','<span id="bl-b">'+cc(bal())+'</span>',po?'ok':'hl']];
  if(P)h=vl([['Opening, October',cc(OPEN)],['Paid, Nov 15','-'+cc(OPEN)],['Earned, November',cc(earned())]].concat(po?[['Split credit','-'+cc(-ADJ),'hot']]:[]).concat([['Balance','<b id="bl-b">'+cc(bal())+'</b>','tot']]))+(po?act('Recorded, due Dec 15.','','ok'):act('','<button type="button" class="bt" id="b-adj">Add Adjustment</button>'))+xw([]);
  else h=tabs(1)+tl(tt)+tbl({t:'Running balance',sub:po?'Adjustment Recorded':'Paid on the 15th',g:'70px 1fr 90px 90px',head:['Date','Entry','Amount','Balance'],rows:ledger()})+
   (po?act('The split credit is Recorded. $2,278.00 is due to R. Delgado on Dec 15.','','ok'):act('SO-10461 was a shared account. Move half of its commission to the second rep.','<button type="button" class="bt" id="b-adj">Add Adjustment</button>'))+
   tbl({t:'Payouts',g:'70px 1fr 90px',head:['Date','Period','Amount'],rows:[[mo('Nov 15'),'October',mo(cc(OPEN))],[mo('Oct 15'),'September',mo('$1,912.00')]]});}
 if(P&&h.indexOf('class="xw')<0)h+=xw([]);
 $('pg').innerHTML=h;fitx();}
function resetState(){S={k:0};render();}
var CAPAT=function(hh){return ph()?{l:winEl.querySelector('.phd.hb')?36:8,t:6}:{l:14,t:visH()-hh-40};};
var ST=[
{id:'sh',target:function(){return $('b-sh');},prompt:'Show the commissions',where:'below',run:function(){S.k=1;render();},
 after:['Commission by product line','$44,590.00 shipped in November: 1,107 + 492 + 432 + 364 = $2,395.00 earned.'],pc:'$2,395.00 earned'},
{id:'jan',target:function(){return $('b-jan');},prompt:'Open the janitorial lines',where:function(){return ph()?'above':'below';},run:function(){S.k=2;render();},
 after:['Every line that earned it','Four shipped orders at 6%: 372 + 291 + 234 + 210 = $1,107.00.'],pc:'4 orders, $1,107.00'},
{id:'bal',target:function(){return $('t-bal');},prompt:'Open the running balance',where:'below',run:function(){S.k=3;render();},
 after:['A running balance per rep','$640.00 carried in, $640.00 paid Nov 15, $2,395.00 earned: $2,395.00 due.'],pc:'$2,395.00 due'},
{id:'adj',target:function(){return $('b-adj');},prompt:'Add an adjustment',where:function(){return ph()?'above':'below';},run:function(){S.k=4;render();},
 after:['Reviewed before it posts','Split credit on SO-10461: half of $234.00 moves to K. Lindqvist, -$117.00.'],pc:'Split credit: -$117.00'},
{id:'post',target:function(){return $('b-post');},prompt:'Post the adjustment',where:'above',run:function(){S.k=5;render();},
 after:['The balance updates','$2,395.00 less $117.00: $2,278.00 due to R. Delgado on Dec 15.'],pc:'$2,278.00 due Dec 15'}];
ST.forEach(function(s){['prompt','where'].forEach(function(k){if(typeof s[k]==='function'){var f=s[k];Object.defineProperty(s,k,{get:f});}});});
'''
