(function(){var d=document,b=d.querySelector('.burger'),h=d.querySelector('header');
b.onclick=function(){b.setAttribute('aria-expanded',h.classList.toggle('navopen'))};
var dd=[].slice.call(d.querySelectorAll('.dd'));function shut(x){dd.forEach(function(y){if(y!==x){y.classList.remove('open');y.firstChild.setAttribute('aria-expanded',false)}})}
dd.forEach(function(x){x.firstChild.onclick=function(){shut(x);this.setAttribute('aria-expanded',x.classList.toggle('open'))}});
d.addEventListener('click',function(e){if(!e.target.closest('.dd'))shut()});d.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});
var f=d.getElementById('cf');if(f)f.onsubmit=function(e){e.preventDefault();var n=f.first.value+' '+f.last.value;location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent('Website inquiry from '+n)+'&body='+encodeURIComponent(f.msg.value+'\n\n'+n)}})();
