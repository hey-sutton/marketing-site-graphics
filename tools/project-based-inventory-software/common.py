"""CSS and helpers shared by the four field service cards (copied from tools/wholesale-inventory-software/common.py, then extended with dialogs, option lists, read only fields, radio cards, location cards and checkboxes) (build.py adds them to every card; prune() drops the rules a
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
All values on screen are invented sample data for Tamsen Valley Heating and Plumbing."""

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
 '.shot.ph .act{padding:0}.shot.ph .act .bt{width:100%;height:40px;font-size:11px}.shot.ph.nar .fb .ctx{display:none}'
 '.dlg{border:1px solid #E4E4E7;border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(0,0,0,.12);overflow:hidden}.dlg>.ct{height:36px;font-size:11.4px;background:#fff}.dlg .db{padding:10px 12px;display:flex;flex-direction:column;gap:8px}.dlg .ft{display:flex;justify-content:flex-end;align-items:center;gap:8px;padding:10px 12px;border-top:1px solid #F0F0F1}.dlg .ft .bt{height:30px}.dlg .ft .grow{flex:1}.dlg .ft .tx{font-size:9.6px;color:#71717A}'
 '.dlg .xb{border:0;background:none;width:24px;height:24px;border-radius:6px;font-size:15px;line-height:1;color:#52525B;cursor:pointer;display:grid;place-items:center}.dlg .xb:hover,.dlg .xb.fakehover{background:#F4F4F5}.dlg .hp{font-size:9.8px;color:#52525B;line-height:1.45}.dlg .hp.ok{color:#166534}'
 '.fl{display:flex;flex-direction:column;gap:3px;min-width:0}.fl>small{font-size:8.8px;color:#71717A;white-space:nowrap}.fv{display:flex;align-items:center;justify-content:space-between;gap:6px;height:30px;padding:0 10px;border:1px solid #E4E4E7;border-radius:7px;background:#fff;font-size:10.4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}.fv.ph{color:#A1A1AA}.fv.dis{background:#F4F4F5;color:#71717A}.fv.on{border-color:#18181B}.fv .mono{font-size:10px}.fv i{font-style:normal;color:#A1A1AA;font-size:9px}'
 '.fg{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px 12px}.fg.c2{grid-template-columns:1fr 1fr}.fg.c3{grid-template-columns:1fr 1fr 1fr}.fg.c4{grid-template-columns:repeat(4,1fr)}'
 '.opts{border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:4px;box-shadow:0 6px 18px rgba(0,0,0,.08);display:flex;flex-direction:column}.opts button{border:0;background:none;font:inherit;font-size:10.2px;color:#18181B;text-align:left;height:28px;padding:0 9px;border-radius:5px;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:8px}.opts button:hover,.opts button.fakehover{background:#F4F4F5}.opts button.sl{font-weight:600;background:#F4F4F5}.opts button small{color:#71717A;font-size:9px}'
 '.shot.ph .opts button{height:40px;font-size:11px}'
 '.rc{display:flex;align-items:flex-start;gap:9px;width:100%;text-align:left;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:8px 10px;font:inherit;cursor:default}.rc i{flex:none;width:12px;height:12px;border:1.5px solid #A1A1AA;border-radius:50%;margin-top:2px;position:relative}.rc.on{border-color:#18181B;background:#FAFAFA}.rc.on i{border-color:#18181B}.rc.on i:after{content:"";position:absolute;inset:2px;border-radius:50%;background:#18181B}.rc b{display:block;font-size:10.4px;font-weight:600}.rc span span{display:block;font-size:9.2px;color:#71717A;line-height:1.4;margin-top:1px}'
 '.lcd{display:flex;flex-direction:column;align-items:flex-start;gap:2px;width:100%;text-align:left;border:1px solid #E4E4E7;border-radius:8px;background:#fff;padding:9px 11px;font:inherit;cursor:pointer;transition:border-color .2s,background-color .2s}.lcd b{font-size:10.8px;font-weight:600}.lcd small{font-size:9.2px;color:#71717A}.lcd:hover,.lcd.fakehover{background:#FAFAFA}.lcd.on{border-color:#18181B;box-shadow:0 0 0 1px #18181B;background:#FAFAFA}.lcd:focus-visible{outline:2px solid #18181B;outline-offset:2px}'
 '.ck{display:inline-block;width:12px;height:12px;border:1.5px solid #A1A1AA;border-radius:3px;position:relative;vertical-align:middle;background:#fff;flex:none}.ck.on{background:#18181B;border-color:#18181B}.ck.on:after{content:"";position:absolute;left:2.5px;top:0;width:3px;height:6px;border:solid #fff;border-width:0 1.5px 1.5px 0;transform:rotate(45deg)}'
 '.wz{display:flex;gap:6px;align-items:center;font-size:9.4px;color:#A1A1AA;white-space:nowrap;overflow:hidden}.wz span.on{color:#18181B;font-weight:600}.wz span.dn{color:#52525B}.wz i{font-style:normal;color:#D4D4D8}'
 '.shot.ph .dlg .bt{height:40px}.shot.ph .dlg .ft{flex-wrap:wrap}.shot.ph .dlg .ft .bt{flex:1}.shot.ph .fv{height:36px}.shot.ph .dlg .xb{width:36px;height:36px}.shot.ph .fg,.shot.ph .fg.c3,.shot.ph .fg.c4{grid-template-columns:1fr 1fr}.shot.ph .lcd{min-height:44px}'
 '.shot.ph .vl div.vr{min-height:26px!important}.shot.ph .fv{height:30px}.shot.ph .two{grid-template-columns:1fr}.shot.ph .two>div:empty{display:none}.shot.ph .act .bt{width:100%}.shot.ph .xw{flex:1 1 auto;display:flex;flex-direction:column}.shot.ph .xw>.cd{flex:1 1 auto}.shot.ph .dlg.nt>.ct{display:none}.shot.ph .dlg>.ct{height:32px}.shot.ph .dlg .db{padding:8px 10px;gap:6px}.shot.ph .dlg .ft{padding:6px 10px}.shot.ph .dlg .vl .vr{min-height:22px!important}.shot.ph .dlg .vl{border-radius:6px}.shot.ph .dlg .fv{height:30px}.shot.ph .dlg .opts button{height:28px;font-size:10.4px}.shot.ph .dlg .hp{font-size:9.6px;line-height:1.3}.shot.ph .dlg .rc{padding:6px 9px}.shot.ph .dlg .rc span span{font-size:8.8px;line-height:1.3}'
)

JS = r'''
function dlg(t,body,foot,x,sub,nt){return '<div class="dlg'+(nt?' nt':'')+'"><div class="ct"><span>'+t+(sub?' <span class="mut" style="font-weight:500">'+sub+'</span>':'')+'</span>'+(x?'<button type="button" class="xb" id="'+x+'" aria-label="Close">&times;</button>':'')+'</div><div class="db">'+body+'</div>'+(foot?'<div class="ft">'+foot+'</div>':'')+'</div>';}
function fl(lab,val,c,id){return '<div class="fl"><small>'+lab+'</small><div class="fv'+(c?' '+c:'')+'"'+(id?' id="'+id+'"':'')+'>'+val+'</div></div>';}
function opts(items){return '<div class="opts" role="listbox">'+items.map(function(x){return '<button type="button"'+(x[1]?' id="'+x[1]+'"':'')+(x[2]?' class="sl"':'')+'>'+x[0]+(x[3]?'<small>'+x[3]+'</small>':'')+'</button>';}).join('')+'</div>';}
function ck(on){return '<span class="ck'+(on?' on':'')+'"></span>';}
function mo(x,c){return '<span class="mono'+(c?' '+c:'')+'">'+x+'</span>';}
function fitx(){var p=$('pg');if(!p)return;var xs=p.querySelectorAll('.xw .row'),x=p.querySelector('.xw'),i=xs.length;[].forEach.call(xs,function(r){r.style.display='';});if(x){x.style.display='';x.style.flex='none';}if(!ph())return;
 var lim=p.clientHeight-8;function bot(){var c=p.lastElementChild;return c?c.offsetTop+c.offsetHeight-p.offsetTop:0;}while(i>0&&bot()>lim)xs[--i].style.display='none';if(x){if(!i)x.style.display='none';else x.style.flex='';}}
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
function seg(items,on){return '<div class="seg" role="group">'+items.map(function(x,i){return '<button type="button"'+(x[1]?' id="'+x[1]+'"':'')+(i===on?' class="on" aria-pressed="true"':' aria-pressed="false"')+'>'+x[0]+'</button>';}).join('')+'</div>';}
'''
