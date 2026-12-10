"""CSS and helpers shared by the four cold storage cards (copied from tools/wholesale-inventory-software/common.py) (build.py adds them to every card; prune() drops the rules a
card never uses).

  * tiles: number tiles in a row of four (.lr) or a 2 by 2 grid on the phone (.g2); tl(rows) and g2(rows)
  * record tables: tbl({t, sub, g, head, rows}) with the grid columns per table in --g; a row may end with an object
    {c: extra classes, id: button id} to make it a clickable row
  * key value lines: kvc(title, rows, up) and kv(rows, up)
  * action bars: act(text, button html, cls)
  * vertical lists for the phone: vl(rows), each row [label, value, cls, id, button id]
  * segmented control: seg(items, on) with items [label, id]
  * fitx(): on the phone stage, shows as many detail list rows (xw) as fit, so no screen has an empty band or a
    clipped row at 340, 358, 390 or 480 px
  * outline buttons (.cbn), link buttons (.lnk) and the phone's full width versions
  * dialogs: dlg({t, sub, body, foot, x}) is a modal card on a dimmed page area (.bdp); chips cs(class, text); a tab strip
    otabs(items, on); a dimmed breadcrumb page title for the page behind a dialog
All values on screen are invented sample data for Pellow Creek Cold Storage."""

CSS = (
 '.lr{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.tile{border:1px solid #E4E4E7;border-radius:8px;padding:7px 10px;display:flex;flex-direction:column;gap:1px;background:#fff;min-width:0}'
 '.tile small{font-size:8.8px;color:#71717A;white-space:nowrap}.tile b{font-family:var(--mn);font-size:14px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.tile.in{animation:exin .45s cubic-bezier(.22,.9,.28,1) both}'
 '.tile.hl{border-color:#FCD34D;background:#FFFBEB}.tile.bad{border-color:#FCA5A5;background:#FEF2F2}.tile.bad b{color:#B91C1C}.tile.ok{border-color:#BBF7D0;background:#F0FDF4}.tile.ok b{color:#166534}'
 '.g2{display:grid;grid-template-columns:1fr 1fr;gap:6px}.g2 .tile{padding:5px 9px}.g2 .tile b{font-size:12px}'
 '.tb .row{grid-template-columns:var(--g);font-size:9.8px;min-height:27px;white-space:nowrap}.tb .row>span{overflow:hidden;text-overflow:ellipsis}.tb .row>span:nth-child(n+3){text-align:right}'
 '.tb .row.h{min-height:23px;background:#FAFAFA;color:#71717A;font-size:9px;font-weight:600}.tb .row.new{animation:exin .45s cubic-bezier(.22,.9,.28,1) both;background:#FFFCF2}.tb .row.hot{background:#FEF2F2}.tb .row.hot span{color:#B91C1C}'
 '.tb .row.tot{background:#FAFAFA;font-weight:600}.tb .row.ok{background:#F0FDF4}.tb .row .up{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.tb button.row{cursor:pointer;width:100%;font:inherit;font-size:9.8px;color:#18181B;text-align:left;border-left:0;border-right:0;border-bottom:0;background:#fff}.tb button.row.hot{background:#FEF2F2}.tb button.row:hover,.tb button.row.fakehover{background:#F4F4F5}.tb button.row:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.ct .mut{font-weight:500}'
 '.kvl{display:flex;justify-content:space-between;gap:8px;font-size:9.8px;line-height:1.95;white-space:nowrap;padding:0 11px}.kvl span:first-child{color:#71717A}.kvl span:last-child{font-family:var(--mn);font-weight:500;overflow:hidden;text-overflow:ellipsis}.kvl.up span:last-child{background:#FFF4D6;border-radius:3px;padding:0 3px}'
 '.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.two>.cd{display:flex;flex-direction:column}'
 '.act{display:flex;align-items:center;gap:10px;padding:9px 12px}.act .tx{flex:1;font-size:10px;line-height:1.45;color:#52525B}.act .bt{height:30px;font-size:10.2px}.act.bad{background:#FEF2F2}.act.bad .tx{color:#7F1D1D}.act.ok{background:#F0FDF4}.act.ok .tx{color:#14532D}'
 '.vl{display:flex;flex-direction:column}.vl .vr{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:32px;padding:0 10px;border-top:1px solid #F0F0F1;background:#fff;width:100%;font:inherit;font-size:10.4px;color:#18181B;text-align:left;border-left:0;border-right:0;border-bottom:0}'
 '.vl .vr:first-child{border-top:0}.vl .vr b{font-family:var(--mn);font-size:10.2px}.vl .vr small{color:#52525B;font-size:10px;font-family:var(--mn);white-space:nowrap}.vl .vr.tot{background:#FAFAFA;font-weight:600}.vl .vr.hot{background:#FEF2F2}.vl .vr.hot small{color:#B91C1C}.vl .vr.ok{background:#F0FDF4}'
 '.vl button.vr{min-height:40px;cursor:pointer}.vl button.vr:hover,.vl button.vr.fakehover{background:#F4F4F5}.vl button.vr:focus-visible{outline:2px solid #18181B;outline-offset:-2px}'
 '.seg{display:inline-flex;gap:2px;padding:2px;border:1px solid #E4E4E7;border-radius:8px;background:#F4F4F5;align-self:flex-start}.seg button{border:0;background:none;font:inherit;font-size:9.8px;color:#52525B;padding:4px 10px;border-radius:6px;cursor:pointer;white-space:nowrap}'
 '.seg button.on{background:#fff;color:#18181B;font-weight:600;box-shadow:0 0 0 1px #E4E4E7}.seg button:hover,.seg button.fakehover{color:#18181B;background:#FAFAFA}.seg button:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.cbn,.lnk{border:1px solid #18181B;border-radius:7px;background:#fff;height:30px;padding:0 12px;font:inherit;font-size:9.8px;font-weight:500;cursor:pointer;color:#18181B;white-space:nowrap;transition:background-color .2s}.lnk{border-color:#E4E4E7;height:28px}'
 '.cbn:hover,.cbn.fakehover,.lnk:hover,.lnk.fakehover{background:#F4F4F5;border-color:#18181B}.cbn:focus-visible,.lnk:focus-visible{outline:2px solid #18181B;outline-offset:1px}'
 '.shot.ph .cbn,.shot.ph .lnk{height:40px;width:100%;font-size:11px;border-color:#18181B}.shot.ph .seg{align-self:stretch}.shot.ph .seg button{flex:1;height:36px;font-size:10.6px}'
 '.bdp{background:#E4E4E7;border-radius:10px;padding:10px;display:flex;flex-direction:column;gap:8px}.dlg{background:#fff;border:1px solid #D4D4D8;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.14);display:flex;flex-direction:column;min-width:0}'
 '.dlg .dh{display:flex;align-items:center;gap:8px;padding:8px 13px;border-bottom:1px solid #F0F0F1;font-size:11.5px;font-weight:600;min-height:34px}.dlg .dh .sub{font-size:9.6px;color:#71717A;font-weight:400}.dlg .dh .x{margin-left:auto;border:0;background:none;width:24px;height:24px;border-radius:6px;color:#52525B;cursor:pointer;font-size:15px;line-height:1;display:grid;place-items:center}'
 '.dlg .dh .x:hover,.dlg .dh .x.fakehover{background:#F4F4F5}.dlg .db{padding:9px 13px;display:flex;flex-direction:column;gap:8px}.dlg .df{display:flex;align-items:center;justify-content:flex-end;gap:8px;padding:8px 13px;border-top:1px solid #F0F0F1}.dlg .df .tx{margin-right:auto;font-size:9.6px;color:#71717A}'
 '.dlg .cd{border-radius:7px}.bt.off{opacity:.4;pointer-events:none}.otabs{display:flex;gap:14px;padding:0 11px;height:30px;align-items:flex-end;border-bottom:1px solid #E4E4E7}.otabs span,.otabs button{font:inherit;font-size:10px;color:#52525B;padding:0 0 7px;white-space:nowrap;border:0;background:none;cursor:default}.otabs button{cursor:pointer}'
 '.otabs .on{color:#18181B;font-weight:600;box-shadow:inset 0 -2px 0 #18181B}.otabs button:hover,.otabs button.fakehover{color:#18181B}.otabs i{font-style:normal;color:#A1A1AA;margin-left:3px}'
 '.shot.ph .bdp{padding:6px;gap:6px}.shot.ph .dlg .db{padding:7px 10px;gap:6px}.shot.ph .dlg .dh{padding:6px 10px;min-height:30px}.shot.ph .dlg .df{padding:6px 10px}.shot.ph .dlg .df .bt{height:40px;flex:1}'
 '.shot.ph .act{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx{display:none}'
)

JS = r'''
function mo(x,c){return '<span class="mono'+(c?' '+c:'')+'">'+x+'</span>';}
function wx(p){Object.keys(WO).forEach(function(k){p.forEach(function(r){if(!WO[k].some(function(q){return q[0]===r[0];}))WO[k].push(r);});});}
function fitx(){var p=$('pg');if(!p)return;var xs=p.querySelectorAll('.xw .row'),x=p.querySelector('.xw'),i=xs.length;[].forEach.call(xs,function(r){r.style.display='';});if(x)x.style.display='';if(!ph())return;
 var lim=p.clientHeight-8;function bot(){var c=p.lastElementChild;return c?c.offsetTop+c.offsetHeight-p.offsetTop:0;}while(i>0&&bot()>lim)xs[--i].style.display='none';if(x&&!i)x.style.display='none';}
if('ResizeObserver'in window)new ResizeObserver(function(){if(typeof S!=='undefined'&&S)fitx();}).observe($('pg'));
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){if(typeof S!=='undefined'&&S)fitx();});
function r4(x){return [mo(x[0]),x[1],x[2],mo(x[3],'mut')];}
function cc(n){return m2(n/100);}
function kv(rows,up){return rows.map(function(x){return '<div class="kvl'+(up?' up':'')+'"><span>'+x[0]+'</span><span'+(x[2]?' id="'+x[2]+'"':'')+'>'+x[1]+'</span></div>';}).join('');}
function kvc(t,rows,up){return '<div class="cd"><div class="ct">'+t+'</div>'+kv(rows,up)+'</div>';}
function tile(x,anim){return '<div class="tile'+(anim?' in':'')+(x[2]?' '+x[2]:'')+'"><small>'+x[0]+'</small><b'+(x[3]?' id="'+x[3]+'"':'')+'>'+x[1]+'</b></div>';}
function tl(rows){return '<div class="lr">'+rows.map(function(x){return tile(x,1);}).join('')+'</div>';}
function g2(rows){return '<div class="g2">'+rows.map(function(x){return tile(x);}).join('')+'</div>';}
function tbl(o){var h='<div class="cd tb" style="--g:'+o.g+(o.st?';'+o.st:'')+'"><div class="ct">'+o.t+(o.sub?'<span class="mut">'+o.sub+'</span>':'')+'</div>';
 if(o.head)h+='<div class="row h">'+o.head.map(function(c){return '<span>'+c+'</span>';}).join('')+'</div>';
 return h+o.rows.map(function(r){var m=typeof r[r.length-1]==='object'?r[r.length-1]:{},cells=m===r[r.length-1]?r.slice(0,-1):r,t=m.b?'button':'div';
  return '<'+t+(m.b?' type="button" id="'+m.b+'"':'')+' class="row'+(m.c?' '+m.c:'')+'">'+cells.map(function(c){return '<span>'+c+'</span>';}).join('')+'</'+t+'>';}).join('')+'</div>';}
function vl(rows){return '<div class="cd vl">'+rows.map(function(x){var b=x[4],t=b?'button':'div';return '<'+t+(b?' type="button" id="'+b+'"':'')+' class="vr'+(x[2]?' '+x[2]:'')+'"><span>'+x[0]+'</span><small'+(x[3]?' id="'+x[3]+'"':'')+'>'+x[1]+'</small></'+t+'>';}).join('')+'</div>';}
function act(tx,btn,cls){return '<div class="cd act'+(cls?' '+cls:'')+'">'+(tx?'<span class="tx">'+tx+'</span>':'')+(btn||'')+'</div>';}
function cs(c,t){return '<span class="ch '+c+'">'+t+'</span>';}
function otabs(items,on){return '<div class="otabs">'+items.map(function(x,i){var t=typeof x==='string'?x:x[0],b=typeof x==='string'?'':x[1];return b?'<button type="button" id="'+b+'"'+(i===on?' class="on"':'')+'>'+t+'</button>':'<span'+(i===on?' class="on"':'')+'>'+t+'</span>';}).join('')+'</div>';}
function dlg(o){return '<div class="dlg"'+(o.id?' id="'+o.id+'"':'')+' role="dialog" aria-label="'+o.t+'"><div class="dh"><span>'+o.t+'</span>'+(o.sub?'<span class="sub">'+o.sub+'</span>':'')+(o.x?'<button type="button" class="x" id="'+o.x+'" aria-label="Close">&times;</button>':'')+'</div><div class="db">'+o.body+'</div>'+(o.foot?'<div class="df">'+o.foot+'</div>':'')+'</div>';}
function seg(items,on){return '<div class="seg" role="group">'+items.map(function(x,i){return '<button type="button"'+(x[1]?' id="'+x[1]+'"':'')+(i===on?' class="on" aria-pressed="true"':' aria-pressed="false"')+'>'+x[0]+'</button>';}).join('')+'</div>';}
'''
