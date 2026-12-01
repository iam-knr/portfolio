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
