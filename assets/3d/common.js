window.KNR=(function(){
  var api={RAMP:' .:=+*x#%@',CODE:'ADSMETAGOOGLESEOAIN8NMCPCRMGA4LEADROAS{}<>/=+*#01',mouse:{x:0,y:0}},jobs=[],calm=matchMedia('(prefers-reduced-motion: reduce)').matches,started=false,t0=performance.now();
  api.load=function(){return fetch('/assets/3d/face_grid.json').then(function(r){return r.json()}).then(function(g){api.grid=g;api.rows=g.length;api.cols=g[0].length;api.cells=[];for(var r=0;r<api.rows;r++)for(var c=0;c<api.cols;c++){var k=+g[r][c];if(k)api.cells.push({r:r,c:c,k:k,s:Math.random()})}return api})};
  function vis(el){var b=el.getBoundingClientRect();return b.bottom>-200&&b.top<innerHeight+200}
  api.run=function(root,draw){jobs.push({root:root,draw:draw,once:false});
    window.renderAt=function(t){jobs.forEach(function(j){j.draw(t)})};
    if(started)return;started=true;
    (function loop(now){var t=(now-t0)/1000;jobs.forEach(function(j){if(vis(j.root)&&(!calm||!j.once)){try{j.draw(calm?2:t)}catch(e){}j.once=true}});requestAnimationFrame(loop)})(t0)};
  api.prog=function(root){var b=root.getBoundingClientRect();if(root.offsetHeight>innerHeight*1.6&&getComputedStyle(root.firstElementChild).position==='sticky')return Math.min(1,Math.max(0,-b.top/(b.height-innerHeight)));return Math.min(1,Math.max(0,(innerHeight*0.6-b.top)/Math.max(1,b.height-innerHeight*0.2)))};
  api.addWA=function(el){if(el&&!el.querySelector('svg'))el.insertAdjacentHTML('afterbegin',api.WA)};
  addEventListener('pointermove',function(e){api.mouse.x=e.clientX/innerWidth*2-1;api.mouse.y=e.clientY/innerHeight*2-1});
  api.ease=function(x){x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,3)};
  api.fit=function(cv){var d=Math.min(devicePixelRatio||1,2);cv.width=cv.clientWidth*d;cv.height=cv.clientHeight*d;var x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return x};
  api.WA='<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3Zm5.8 15.7c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4Z"/></svg>';
  return api})();
