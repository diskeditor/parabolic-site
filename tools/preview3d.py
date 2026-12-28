#!/usr/bin/env python3
"""Makes a one-page private preview of the 3D look from docs/ into the folder given."""
import os,re,shutil,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=R+'/docs/';P=sys.argv[1]
shutil.rmtree(P,ignore_errors=True);os.makedirs(P);shutil.copytree(D+'fonts',P+'/fonts')
order=['index','work','episodic','theatrical','comedy-specials','documentaries','adr-loop-group','mixing','adr','team','editorial-suite-rental','contact']
css=open(R+'/tools/style.css').read()+open(R+'/tools/style-3d.css').read()
def links(h):
    h=h.replace('href="./"','href="#home"').replace('href="adr#remote"','href="#adr"').replace('href="mixing#stage-a"','href="#mixing"').replace('href="mixing#stage-c"','href="#mixing"')
    return re.sub(r'href="([a-z-]+)"',lambda m:f'href="#{m[1]}"' if m[1] in order else m[0],h)
src={p:open(D+p+'.html').read() for p in order}
hdr=re.sub(r' (class=on aria-current=page|aria-current=page|class="on")','',re.search('<header>.*?</header>',src['index'],re.S)[0]);ftr=re.search('<footer>.*?</footer>',src['index'],re.S)[0]
body=''.join(f'<main data-p="{"home" if p=="index" else p}"{"" if p=="index" else " hidden"}>'+re.search('<main id="main">(.*?)</main>',src[p],re.S)[1]+'</main>' for p in order)
body=re.sub(r'<iframe.*?</iframe>','<div class="nomap">Google map shows here on the real site</div>',body,flags=re.S)
js=open(R+'/tools/site.js').read()
js+='''
(function(){function go(){var p=location.hash.slice(1)||'home',m=[].slice.call(document.querySelectorAll('main'));if(!m.some(function(x){return x.dataset.p===p}))p='home';
m.forEach(function(x){x.hidden=x.dataset.p!==p});document.querySelectorAll('nav .on').forEach(function(x){x.classList.remove('on')});
var a=document.querySelector('nav a[href="#'+p+'"]');if(a){var d=a.closest('.dd');(d?d.firstChild:a).classList.add('on')}document.querySelector('header').classList.remove('navopen');document.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open')});scrollTo(0,0)}
addEventListener('hashchange',go);go()})();'''
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Parabolic site in 3D</title>
<meta name="claude:search" content="Preview of the Parabolic audio post production website in a dark, raised 3D style with purple outlines and glow. Browse every page: projects, mix stages, ADR, team, editing suites and contact.">
<style>{css}.nomap{{display:grid;place-items:center;text-align:center;min-height:150px;padding:14px;color:#8b929c;background:var(--well);border-radius:14px;box-shadow:inset 0 2px 5px rgba(0,0,0,.65)}}[hidden]{{display:none!important}}</style></head><body>
{links(hdr)}{links(body)}{links(ftr)}<script>{js}</script></body></html>'''
open(P+'/index.html','w').write(h)
os.makedirs(P+'/img')
for i in set(re.findall(r'src="img/([^"]+)"',h)): shutil.copy(D+'img/'+i,P+'/img/'+i)
print(sum(len(f) for _,_,f in os.walk(P)),'files')
