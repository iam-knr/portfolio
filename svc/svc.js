(function(){
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!('IntersectionObserver' in window)||rm)return;
document.documentElement.classList.add('rvj');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
// stacking cards: dim a card once the next one covers it
var cards=[].slice.call(document.querySelectorAll('.deck .card'));
if(cards.length){
 var tick=false;
 function upd(){tick=false;cards.forEach(function(c,i){var n=cards[i+1];if(!n){c.classList.remove('dim');return}
  var a=c.getBoundingClientRect(),b=n.getBoundingClientRect();c.classList.toggle('dim',b.top<=a.top+40)})}
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});upd();
}
// count-up
document.querySelectorAll('[data-count]').forEach(function(el){
 var t=el.getAttribute('data-count'),m=t.match(/^([^\d]*)([\d,\.]+)(.*)$/);if(!m)return;
 var end=parseFloat(m[2].replace(/,/g,'')),dec=(m[2].split('.')[1]||'').length,done=false;
 var o=new IntersectionObserver(function(es){if(es[0].isIntersecting&&!done){done=true;var s=performance.now();
  (function f(n){var p=Math.min(1,(n-s)/900),v=end*(1-Math.pow(1-p,3));el.textContent=m[1]+v.toLocaleString('en-IN',{minimumFractionDigits:dec,maximumFractionDigits:dec})+m[3];if(p<1)requestAnimationFrame(f);else el.textContent=t})(s)}},{threshold:.6});
 o.observe(el)});
})();
/* widgets */
(function(){
function f(n,s){return s+Math.round(n).toLocaleString('en-IN')}
document.querySelectorAll('.calc').forEach(function(c){
 var s=c.getAttribute('data-sym'),g=function(k){return parseFloat(c.querySelector('[data-k='+k+']').value)||0};
 function run(){var b=g('b'),cp=g('c'),q=g('q')/100,w=g('w')/100,v=g('v');var l=cp>0?b/cp:0,ql=l*q,cu=ql*w,rev=cu*v;
  var o=function(k,t){c.querySelector('[data-o='+k+']').textContent=t};
  o('leads',Math.round(l).toLocaleString('en-IN'));o('ql',Math.round(ql).toLocaleString('en-IN'));o('cu',(Math.round(cu*10)/10).toLocaleString('en-IN'));
  o('cpc',cu>0?f(b/cu,s):'n/a');o('rev',f(rev,s));o('roas',b>0?(Math.round(rev/b*100)/100)+'x':'n/a')}
 c.querySelectorAll('input').forEach(function(i){i.addEventListener('input',run)});
 c.querySelectorAll('[data-cpl]').forEach(function(bt){bt.addEventListener('click',function(){c.querySelector('[data-k=c]').value=bt.getAttribute('data-cpl');run()})});
 run()});
document.querySelectorAll('.clk').forEach(function(c){
 var tz=c.getAttribute('data-tz');
 function hm(tzn,d){var p=new Intl.DateTimeFormat('en-GB',{timeZone:tzn,hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(d),h=0,m=0;p.forEach(function(x){if(x.type=='hour')h=+x.value%24;if(x.type=='minute')m=+x.value});return h*60+m}
 function fmt(m){return ('0'+Math.floor(m/60)).slice(-2)+':'+('0'+m%60).slice(-2)}
 function draw(){var d=new Date(),i=hm('Asia/Kolkata',d),l=hm(tz,d),diff=l-i;if(diff>720)diff-=1440;if(diff<-720)diff+=1440;
  c.querySelector('[data-t=in]').textContent=fmt(i);c.querySelector('[data-t=lo]').textContent=fmt(l);
  var bar=c.querySelector('.tb');bar.innerHTML='';var first=-1,last=-1;
  for(var h=0;h<24;h++){var loc=((h*60+diff)%1440+1440)%1440/60;var ok=h>=9&&h<18&&loc>=9&&loc<18;var s=document.createElement('i');if(ok){s.className='on';if(first<0)first=h;last=h+1}s.title=('0'+h).slice(-2)+':00 India';bar.appendChild(s)}
  c.querySelector('[data-t=ov]').textContent=first<0?'Limited, book by email':fmt(first*60)+' to '+fmt(last*60)}
 draw();setInterval(draw,30000)});
})();
/* lead clicks, for Google Tag Manager */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="wa.me"],a[href*="topmate.io"]');if(!a)return;
 (window.dataLayer=window.dataLayer||[]).push({event:'lead_click',lead_channel:a.href.indexOf('wa.me')>-1?'whatsapp':'call_booking',lead_page:location.pathname})});
