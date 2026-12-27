(function(){var d=document,b=d.querySelector('.burger'),h=d.querySelector('header');
b.onclick=function(){b.setAttribute('aria-expanded',h.classList.toggle('navopen'))};
var dd=[].slice.call(d.querySelectorAll('.dd'));function shut(x){dd.forEach(function(y){if(y!==x){y.classList.remove('open');y.firstChild.setAttribute('aria-expanded',false)}})}
dd.forEach(function(x){x.firstChild.onclick=function(){shut(x);this.setAttribute('aria-expanded',x.classList.toggle('open'))}});
d.addEventListener('click',function(e){if(!e.target.closest('.dd'))shut()});d.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});
var f=d.getElementById('cf');if(f)f.onsubmit=function(e){e.preventDefault();var n=f.first.value+' '+f.last.value;location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent('Website inquiry from '+n)+'&body='+encodeURIComponent(f.msg.value+'\n\n'+n)}})();
/* main page: posters drift around the opening area, bounce off its edges and slowly turn */
(function(){var o=document.querySelector('.opening');if(!o||!window.requestAnimationFrame||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var R=Math.random,F=[].slice.call(o.children),W,H,w,h,run=true,seen=true,last=0,b=document.createElement('button');
o.classList.add('drift');b.type='button';b.className='btn';b.textContent='Pause';o.appendChild(b);
function size(){W=o.clientWidth;H=o.clientHeight;w=F[0].offsetWidth;h=F[0].offsetHeight}size();
var n=F.filter(function(f){return f.offsetWidth}).length,cols=Math.ceil(n/2);
var P=F.map(function(f,i){var a=R()*6.283,z=.72+.4*((i*7)%F.length)/F.length;f.style.zIndex=Math.round(z*100);
return{f:f,i:f.querySelector('img'),x:((i%cols)+.15+R()*.5)/cols,y:(i%(2*cols)<cols?.05:.55)+R()*.3,a:a,s:16+R()*16,t:R()*50-25,v:(R()<.5?-1:1)*(14+R()*12),z:z}});
P.forEach(function(p){p.x*=Math.max(0,W-w);p.y*=Math.max(0,H-h)});
function draw(p){var c=Math.cos(p.t*Math.PI/180);p.i.style.transform=c<0?'scaleX(-1)':'';p.f.style.transform='translate('+p.x.toFixed(1)+'px,'+p.y.toFixed(1)+'px) rotateY('+p.t.toFixed(2)+'deg) scale('+p.z.toFixed(3)+')'}
function step(now){var dt=Math.min(.05,(now-last)/1000);last=now;P.forEach(function(p){p.a+=(R()-.5)*1.6*dt;p.x+=Math.cos(p.a)*p.s*dt;p.y+=Math.sin(p.a)*p.s*dt;p.t=(p.t+p.v*dt)%360;
var mx=Math.max(0,W-w),my=Math.max(0,H-h);if(p.x<0||p.x>mx){p.a=Math.PI-p.a;p.x=Math.min(mx,Math.max(0,p.x))}if(p.y<0||p.y>my){p.a=-p.a;p.y=Math.min(my,Math.max(0,p.y))}draw(p)});
if(run&&seen)requestAnimationFrame(step);else last=0}
function go(){if(!last){last=performance.now();requestAnimationFrame(step)}}
P.forEach(draw);go();addEventListener('resize',function(){size();P.forEach(function(p){p.x=Math.min(p.x,Math.max(0,W-w));p.y=Math.min(p.y,Math.max(0,H-h));draw(p)})});
b.onclick=function(){run=!run;b.textContent=run?'Pause':'Play';if(run)go()};
if(window.IntersectionObserver)new IntersectionObserver(function(e){seen=e[e.length-1].isIntersecting;if(seen&&run)go()}).observe(o)})();
