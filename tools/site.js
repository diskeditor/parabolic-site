(function(){var d=document,b=d.querySelector('.burger'),h=d.querySelector('header');
b.onclick=function(){b.setAttribute('aria-expanded',h.classList.toggle('navopen'))};
var dd=[].slice.call(d.querySelectorAll('.dd'));function shut(x){dd.forEach(function(y){if(y!==x){y.classList.remove('open');y.firstChild.setAttribute('aria-expanded',false)}})}
dd.forEach(function(x){x.firstChild.onclick=function(){shut(x);this.setAttribute('aria-expanded',x.classList.toggle('open'))}});
d.addEventListener('click',function(e){if(!e.target.closest('.dd'))shut()});d.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});
var f=d.getElementById('cf');if(f)f.onsubmit=function(e){e.preventDefault();var n=f.first.value+' '+f.last.value;location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent('Website inquiry from '+n)+'&body='+encodeURIComponent(f.msg.value+'\n\n'+n)}})();
/* Work pages: a few rows of posters, then Show more.  Team page: show one group */
(function(){var d=document,q=function(s){return[].slice.call(d.querySelectorAll(s))},m=d.getElementById('more'),F=q('.work figure'),s=innerWidth<=560?18:20,n=s;
function show(){F.forEach(function(f,i){f.hidden=i>=n});m.hidden=F.length<=n}if(m){m.onclick=function(){n+=s;show()};show()}
var B=q('.tabs [data-g]');B.forEach(function(b){b.onclick=function(){B.forEach(function(x){x.setAttribute('aria-pressed',x===b)});q('.people section').forEach(function(x){x.hidden=b.dataset.g!=='all'&&x.dataset.g!==b.dataset.g})}})})();
/* main page: posters slowly turn as they drift across the opening area; when one has left the screen, another job drifts in, about half the time a newer one */
(function(){var o=document.querySelector('.opening');if(!o||!window.requestAnimationFrame||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var R=Math.random,F=[].slice.call(o.children),W,H,w,h,run=true,seen=true,last=0,b=document.createElement('button');
o.classList.add('drift');b.type='button';b.className='btn';b.textContent='Pause';o.appendChild(b);
function size(){W=o.clientWidth;H=o.clientHeight;w=F[0].offsetWidth;h=F[0].offsetHeight}size();
var J=JSON.parse((document.getElementById('jobs')||{}).textContent||'{"new":[],"more":[]}'),A=[],B=[],L=[];
function back(x){(J['new'].indexOf(x[1])<0?B:A).push(x)}function job(i){return[i.getAttribute('src').slice(4),i.title]}
F=F.filter(function(f){if(f.offsetWidth)return true;J.more.push(job(f.querySelector('img')));o.removeChild(f)});
for(var i=0,k,y,M=J.more;i<M.length;i++){k=i+Math.floor(R()*(M.length-i));y=M[k];M[k]=M[i];M[i]=y;back(y)}
function load(){while(L.length<4&&A.length+B.length)(function(){var x=(A.length&&(R()<.5||!B.length)?A:B).shift(),m=new Image(),e={x:x,ok:false};L.push(e);m.onload=function(){e.ok=true};m.onerror=function(){L.splice(L.indexOf(e),1)};m.src='img/'+x[0]})()}
function swap(p){for(var k=0;k<L.length&&!L[k].ok;k++);if(k<L.length){var i=p.i,x=L.splice(k,1)[0].x;back(job(i));i.src='img/'+x[0];i.title=x[1];i.alt=x[1]+' poster'}load()}
var n=F.filter(function(f){return f.offsetWidth}).length,cols=Math.ceil(n/3);
var P=F.map(function(f,i){var a=R()*6.283,z=.72+.4*((i*7)%F.length)/F.length;f.style.zIndex=Math.round(z*100);
return{f:f,i:f.querySelector('img'),x:((i%cols)+.15+R()*.5)/cols,y:(Math.floor(i/cols)%3+R()*.8)/3,a:a,s:16+R()*16,t:R()*50-25,v:(R()<.5?-1:1)*(14+R()*12),z:z}});
P.forEach(function(p){p.x*=Math.max(0,W-w);p.y*=Math.max(0,H-h)});
function draw(p){var c=Math.cos(p.t*Math.PI/180);p.i.style.transform=c<0?'scaleX(-1)':'';p.f.style.transform='translate('+p.x.toFixed(1)+'px,'+p.y.toFixed(1)+'px) rotateY('+p.t.toFixed(2)+'deg) scale('+p.z.toFixed(3)+')'}
function shown(p){var a=p.f.getBoundingClientRect(),s=o.getBoundingClientRect();return a.right>s.left&&a.left<s.right&&a.bottom>s.top&&a.top<s.bottom}
function gap(p){var best=-1,g;for(var k=0;k<24;k++){var x=R()*(W-w),y=R()*(H-h),m=1e9;P.forEach(function(q){if(q!==p&&q.f.offsetWidth)m=Math.min(m,Math.hypot(q.x-x,q.y-y))});if(m>best){best=m;g=[x,y]}}return g}
function enter(p){swap(p);var side=R()*(W+H)<H,k=R()<.5?-1:1,n=0;if(side){p.x=k<0?-w:W;p.y=R()*(H-h)}else{p.x=R()*(W-w);p.y=k<0?-h:H}
draw(p);while(shown(p)&&n++<30){if(side)p.x+=k*6;else p.y+=k*6;draw(p)}p.e=true;var g=gap(p);p.a=Math.atan2(g[1]-p.y,g[0]-p.x)}
function step(now){var dt=Math.min(.05,(now-last)/1000);last=now;P.forEach(function(p){if(!p.f.offsetWidth)return;p.a+=(R()-.5)*1.6*dt;p.x+=Math.cos(p.a)*p.s*dt;p.y+=Math.sin(p.a)*p.s*dt;p.t=(p.t+p.v*dt)%360;
draw(p);if(p.x<-w||p.x>W||p.y<-h||p.y>H){if(!shown(p)&&(!p.e||p.x<-2*w||p.x>W+w||p.y<-2*h||p.y>H+h))enter(p)}else p.e=false});
if(run&&seen)requestAnimationFrame(step);else last=0}
function go(){if(!last){last=performance.now();requestAnimationFrame(step)}}
P.forEach(draw);load();go();addEventListener('resize',function(){size();P.forEach(function(p){p.x=Math.min(p.x,Math.max(0,W-w));p.y=Math.min(p.y,Math.max(0,H-h));draw(p)})});
b.onclick=function(){run=!run;b.textContent=run?'Pause':'Play';if(run)go()};
if(window.IntersectionObserver)new IntersectionObserver(function(e){seen=e[e.length-1].isIntersecting;if(seen&&run)go()}).observe(o)})();
