(function(){var d=document,b=d.querySelector('.burger'),h=d.querySelector('header');
b.onclick=function(){b.setAttribute('aria-expanded',h.classList.toggle('navopen'))};
var dd=[].slice.call(d.querySelectorAll('.dd'));function shut(x){dd.forEach(function(y){if(y!==x){y.classList.remove('open');y.firstChild.setAttribute('aria-expanded',false)}})}
dd.forEach(function(x){x.firstChild.onclick=function(){shut(x);this.setAttribute('aria-expanded',x.classList.toggle('open'))}});
d.addEventListener('click',function(e){if(!e.target.closest('.dd'))shut()});d.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});
var f=d.getElementById('cf');if(f)f.onsubmit=function(e){e.preventDefault();var n=f.first.value+' '+f.last.value;var w=f.need.value;location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent((w?w+': website':'Website')+' inquiry from '+n)+'&body='+encodeURIComponent(f.msg.value+'\n\n'+n)}})();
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
/* Contact page: flowing lines across the bottom of the banner */
(function(){var h=document.querySelector('.chero');if(!h)return;var w=document.getElementById('wv'),x=w.getContext('2d'),W,H,mx=.6,amp=1,vis=true,go=true,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function size(){var r=Math.min(2,devicePixelRatio||1);W=h.clientWidth;H=h.clientHeight;w.width=W*r;w.height=H*r;x.setTransform(r,0,0,r,0,0)}
h.addEventListener('pointermove',function(e){var b=h.getBoundingClientRect();mx=(e.clientX-b.left)/b.width;amp=1.7});
function rib(ms){var t=ms/1000,n=22,y0=H-72;x.clearRect(0,0,W,H);x.lineWidth=1.3;for(var i=0;i<n;i++){var k=i/(n-1);x.beginPath();for(var q=0;q<=W;q+=6){var u=q/W,e=Math.exp(-Math.pow((u-mx)*2.3,2))*.8+.2,y=y0+e*amp*38*(Math.sin(u*9+t*.9+k*1.7)*(1-k*.75)+.45*Math.sin(u*21-t*1.3+k*3.1))+(k-.5)*26;q?x.lineTo(q,y):x.moveTo(q,y)}x.strokeStyle='rgba('+(150+k*90|0)+','+(110+k*110|0)+',255,'+(.2+.5*(1-Math.abs(k-.5)*2))+')';x.stroke()}amp+=(1-amp)*.03;if(!still&&vis)requestAnimationFrame(rib);else go=false}
size();addEventListener('resize',function(){size();if(still)rib(0)});requestAnimationFrame(rib);
if(window.IntersectionObserver&&!still)new IntersectionObserver(function(e){vis=e[e.length-1].isIntersecting;if(vis&&!go){go=true;requestAnimationFrame(rib)}}).observe(h)})();
/* Team page: a grid of points slides from the drawing's features to the photo's while one picture blends into the other (just a fade without WebGL) */
[].slice.call(document.querySelectorAll('.face')).forEach(function(F){var J=JSON.parse(F.nextElementSibling.textContent),N=J.cells,c=F.querySelector('canvas'),I=[F.querySelector('.fa'),F.querySelector('.fb')],card=F.closest('.p'),still=matchMedia('(prefers-reduced-motion:reduce)').matches,on=false,p=0,raf=0,last=0,draw=null;
function setup(){var g=c.getContext('webgl',{alpha:false,antialias:true,preserveDrawingBuffer:true});if(!g)return;
function sh(t,s){var o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o}var P=g.createProgram();
g.attachShader(P,sh(g.VERTEX_SHADER,'attribute vec4 q;uniform float t,e;varying vec2 a,b;void main(){a=q.xy/(2.*e)+.5;b=q.zw/(2.*e)+.5;vec2 m=mix(q.xy,q.zw,t);gl_Position=vec4(m.x,-m.y,0.,1.);}'));
g.attachShader(P,sh(g.FRAGMENT_SHADER,'precision mediump float;uniform sampler2D A,B;uniform float k;varying vec2 a,b;void main(){gl_FragColor=vec4(mix(texture2D(A,a).rgb,texture2D(B,b).rgb,k),1.);}'));
g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))return;g.useProgram(P);
var ix=[],n=N+1;for(var y=0;y<N;y++)for(var x=0;x<N;x++){var i=y*n+x;ix.push(i,i+1,i+n,i+1,i+n+1,i+n)}
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(J.points.map(function(v){return v/1000})),g.STATIC_DRAW);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),g.STATIC_DRAW);
var q=g.getAttribLocation(P,'q');g.enableVertexAttribArray(q);g.vertexAttribPointer(q,4,g.FLOAT,false,0,0);g.uniform1f(g.getUniformLocation(P,'e'),J.reach);
I.forEach(function(im,i){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im);[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(function(w){g.texParameteri(g.TEXTURE_2D,w,g.CLAMP_TO_EDGE)});g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.uniform1i(g.getUniformLocation(P,'AB'[i]),i)});
var t=g.getUniformLocation(P,'t'),k=g.getUniformLocation(P,'k');draw=function(v){var s=v*v*(3-2*v),m=Math.max(0,Math.min(1,(v-.2)/.6));g.uniform1f(t,s);g.uniform1f(k,m*m*(3-2*m));g.drawElements(g.TRIANGLES,ix.length,g.UNSIGNED_SHORT,0)};p=on?1:0;draw(p);F.classList.add('gl')}
function step(now){var dt=last?Math.min(50,now-last):16;last=now;p=on?Math.min(1,p+dt/1300):Math.max(0,p-dt/1300);draw(p);F.dataset.p=p.toFixed(3);if(p===(on?1:0)){raf=0;last=0}else raf=requestAnimationFrame(step)}
function set(v){if(on===v)return;on=v;F.classList.toggle('on',v);F.setAttribute('aria-pressed',v);if(!draw)return;if(still){p=v?1:0;draw(p)}else if(!raf)raf=requestAnimationFrame(step)}
card.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')set(true)});card.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse')set(false)});
var pt='';F.addEventListener('pointerdown',function(e){pt=e.pointerType});F.addEventListener('click',function(){if(pt!=='mouse')set(!on);pt=''});
Promise.all(I.map(function(i){return i.decode()})).then(setup).catch(function(){})});
/* footer logo: shimmer when it scrolls into view */
(function(){var l=document.querySelector('footer .logo');if(!l||!window.IntersectionObserver)return;var o=new IntersectionObserver(function(e){if(e[e.length-1].isIntersecting){l.classList.add('glint');o.disconnect()}},{threshold:.6});o.observe(l)})();
/* every page: the top logo's meters bounce like they hear music (made-up beat, no sound is used); on the main page the posters' Pause button stops them too */
(function(){var l=document.querySelector('header .logo');if(!l||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var im=l.querySelector('img'),c=document.createElement('canvas'),x=c.getContext('2d'),W=600,H=146,T=74,
X=[12,23,34,44,55,66,77,87,98,109,119,130,141,152,162,173,184,195,205,216,227,237,248,259],   /* left edge of each meter in the logo picture */
S=[7,4,9,5,3,6,10,6,5,1,2,1,4,7,6,4,2,8,5,10,6,9,4],   /* lit steps when still */
Y=[62,53,44,36,29,22,16,9,4,0,74],   /* top of each step, bottom step first */
v=S.slice(),on=true,seen=true,raf=0,last=0,beat=0,wait=0,ph=S.map(function(){return Math.random()*6.283});
c.width=W;c.height=T;l.appendChild(c);
function draw(){x.globalCompositeOperation='source-over';x.clearRect(0,0,W,T);
S.forEach(function(s,i){var n=Math.max(1,Math.min(10,Math.round(v[i])));for(var k=0;k<n;k++){var y=Y[k],h=(k?Y[k-1]:T)-y,sx=k<s?X[i]:X[19];x.drawImage(im,sx-1,y,10,h,X[i]-1,y,10,h)}});
/* the shimmer, in step with the one crossing the letters */
var p=parseFloat(getComputedStyle(l,'::after').backgroundPositionX);if(p>0&&p<100){var m=1.5*W-2*W*p/100,L=(3*W*.966+H*.259)*.08,g=x.createLinearGradient(m-L*.966,H/2-L*.259,m+L*.966,H/2+L*.259);
g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.25,'rgba(255,255,255,.35)');g.addColorStop(.5,'#fff');g.addColorStop(.75,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');x.globalCompositeOperation='source-atop';x.fillStyle=g;x.fillRect(0,0,W,T)}}
function step(now){var dt=last?Math.min(.05,(now-last)/1000):.016,t=now/1000;last=now;wait-=dt;if(wait<=0){beat=.6+Math.random()*.4;wait=Math.random()<.25?.25:.5}beat*=Math.exp(-dt*5);
S.forEach(function(s,i){var a=.5+.5*Math.sin(t*(2.1+i%5*.7)+ph[i])*Math.sin(t*(1.3+i%3*.9)+ph[i]*2),to=s*(.3+.55*a)+beat*(3+s*.45)*(.6+.4*Math.sin(ph[i]*3+t));
v[i]+=(to-v[i])*(1-Math.exp(-dt*(to>v[i]?26:7)))});draw();if(on&&seen)raf=requestAnimationFrame(step);else{raf=0;last=0}}
function go(){l.classList.toggle('meters',on);if(on&&seen&&!raf)raf=requestAnimationFrame(step)}
im.decode().then(function(){go();var b=document.querySelector('.opening button');if(b)b.addEventListener('click',function(){on=b.textContent==='Pause';go()});
if(window.IntersectionObserver)new IntersectionObserver(function(e){seen=e[e.length-1].isIntersecting;go()}).observe(l)}).catch(function(){})})();
