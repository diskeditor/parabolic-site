#!/usr/bin/env python3
"""Builds the Parabolic site into docs/.   Run:  python3 build.py   (needs Pillow)
Project lists come from capture/pages.json, poster titles from tools/titles.txt,
full-size pictures from images-original/."""
import json,os,re,html
from PIL import Image,ImageFilter,ImageOps
R=os.path.dirname(os.path.abspath(__file__)); D=R+'/docs/'; O=R+'/images-original/'
SITE='https://www.parabolicny.com'
EMAIL='info@parabolicny.com'
e=lambda s:html.escape(s,quote=True)
cap=json.load(open(R+'/capture/pages.json'))
titles=dict(l.rstrip('\n').split('=',1) for l in open(R+'/tools/titles.txt') if '=' in l)
used=set(); names={}
intro=lambda t:f'<p class="intro">{t}</p>'

def save(src,out,w,crop=None,q=80):
    im=ImageOps.exif_transpose(Image.open(src)); im=im.convert('RGB')
    if crop: im=im.crop(crop)
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    p=D+'img/'+out
    if not os.path.exists(p): im.save(p,'WEBP',quality=q,method=6)
    used.add(out); return out,*im.size

def split(url):
    p=url.split('?')[0].split('/'); return p[-2][:8]+'_'+p[-1], p[-1]
def title(name):
    b=re.sub(r'\.(jpe?g|png|webp)$','',name)
    return titles.get(b) or titles[b[:8]]
def posters(page):
    out=[]
    for b in cap[page]['blocks']:
        if b.startswith('IMG '):
            f,n=split(b[4:].split(' | ')[0].strip())
            try: t=title(n)
            except KeyError: continue
            base=re.sub(r'[^a-z0-9]+','-',t.lower().replace("'",'')).strip('-')+'-poster'; k=1
            while names.setdefault(base+(f'-{k}' if k>1 else ''),f)!=f: k+=1
            slug=base+(f'-{k}' if k>1 else '')+'.webp'
            out.append((t,)+save(O+f,slug,600))
    return out
def grid(ps,cls='grid',eager=0):
    return f'<div class="{cls}">'+''.join(
      f'<figure><img src="img/{s}" alt="{e(t)} poster" title="{e(t)}" width="{w}" height="{h}"{"" if i<eager else " loading=lazy"}></figure>'
      for i,(t,s,w,h) in enumerate(ps))+'</div>'
def find(name): return O+next(f for f in sorted(os.listdir(O)) if f[9:]==name)
def pic(name,slug,alt,w=1500,crop=None,eager=False,cls=''):
    s,a,b=save(name if name.startswith('/') else find(name),slug,w,crop,84)
    return f'<img src="img/{s}" alt="{e(alt)}" width="{a}" height="{b}"{"" if eager else " loading=lazy"}{f" class={cls}" if cls else ""}>'
ul=lambda xs:'<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
btn=lambda t,h:f'<a class="btn" href="{h}">{t}</a>'

# ---- logo: grey artwork on black -> transparent white
lg=Image.open(O+'_logo-from-live-site.png').convert('L'); lg=lg.crop(lg.point(lambda v:255*(v>40)).getbbox())
mx=lg.getextrema()[1]; a=lg.point(lambda v:min(255,round(v*255/mx)))
LW,LH=a.size
bars=a.crop((0,0,round(LW*.435),round(LH*.53))); ic=Image.new('RGB',(192,192),'black'); bars.thumbnail((160,160)); ic.paste('white',((192-bars.width)//2,(192-bars.height)//2),bars); ic.save(D+'img/icon.png'); used.add('icon.png')
# ---- purple logo for header and footer; faint edge specks removed so it is clean on black
from PIL import ImageChops
logo=Image.open(O+'_logo-purple.png').convert('RGBA'); al=logo.getchannel('A').point(lambda v:max(0,min(255,round((v-90)*255/150))))
core=al.point(lambda v:255*(v>200)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(5))
line=Image.new('L',al.size,0); line.paste(255,(0,136,al.width,al.height)); bar=Image.new('L',al.size,0); bar.paste(255,(0,0,262,72))
al=ImageChops.multiply(al,ImageChops.lighter(core,ImageChops.lighter(line,bar)))
logo.putalpha(al); logo.save(D+'img/parabolic-logo.png'); used.add('parabolic-logo.png'); LW,LH=logo.size

NAV=[('Home','./'),('Work','work'),('Studios',[('Mix Stages','mixing'),('ADR &amp; Loop Group','adr'),('Editing Suites','editorial-suite-rental')]),('Team','team'),('Contact','contact')]
# buttons on the Work pages: name, page, poster lists it shows (each is its own page, so each can be found on Google)
CATS=[('All','work',[]),('Film','theatrical',['/theatrical']),('Series','episodic',['/episodic']),('Comedy Specials','comedy-specials',['/comedy-specials']),('Documentaries','documentaries',['/documentaries']),('ADR &amp; Loop Group','adr-loop-group',['/adr-loop-group','/adr'])]
def nav(cur):
    o=''
    for n,t in NAV:
        if isinstance(t,list):
            on=' class="on"' if cur in [x[1] for x in t] else ''
            o+=f'<div class="dd"><button type="button"{on} aria-haspopup="true" aria-expanded="false">{n}</button><div class="menu">'+''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{x}</a>' for x,h in t)+'</div></div>'
        else: o+=f'<a href="{t}"{" class=on aria-current=page" if t==(cur or "./") else " class=on" if t=="work" and cur in [c[1] for c in CATS] else ""}>{n}</a>'
    return o
# the logo's shape, built into the styles so the shimmer only lights up the logo itself
import base64,io
_b=io.BytesIO(); _m=Image.new('RGBA',logo.size,(255,255,255,0)); _m.putalpha(al); _m.save(_b,'WEBP',quality=60,alpha_quality=70,method=6)
CSS=open(R+'/tools/style.css').read().replace('LOGO-SHAPE','data:image/webp;base64,'+base64.b64encode(_b.getvalue()).decode())
JS=open(R+'/tools/site.js').read()
ORG={"@context":"https://schema.org","@type":"LocalBusiness","@id":SITE+"/#parabolic","name":"Parabolic NY","description":"Audio post production for film and television in New York: ADR, loop group and voiceover recording, Dolby Atmos mixing, and editorial suite rental.","url":SITE+"/","logo":SITE+"/img/parabolic-logo.png","image":SITE+"/img/share.jpg","email":EMAIL,"telephone":"+1-646-998-8142","address":{"@type":"PostalAddress","streetAddress":"18 West 21st Street, 5th Floor","addressLocality":"New York","addressRegion":"NY","postalCode":"10010","addressCountry":"US"},"sameAs":["https://www.linkedin.com/company/parabolicny/"]}
pages=[]
def page(slug,ttl,desc,body):
    pages.append(slug); url=SITE+'/'+slug; cur=slug
    open(D+(slug or 'index')+'.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(ttl)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(ttl)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/share.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#000000"><link rel="icon" href="img/icon.png">
<link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ORG)}</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a class="logo" href="./"><img src="img/parabolic-logo.png" alt="Parabolic NY" width="{LW}" height="{LH}"></a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span></button><nav aria-label="Main">{nav(cur)}</nav></header>
<main id="main">{body}</main>
<footer><a class="logo" href="./"><img src="img/parabolic-logo.png" alt="Parabolic NY" width="{LW}" height="{LH}" loading="lazy"></a>
<address>18 West 21st Street, 5th Floor<br>New York, NY 10010<br><a href="tel:+16469988142">+1 646 998 8142</a></address>
<div class="fl"><a href="work">Work</a><a href="mixing">Mix Stages</a><a href="adr">ADR &amp; Loop Group</a><a href="editorial-suite-rental">Editing Suites</a><a href="team">Team</a><a href="contact">Contact</a></div>
<div class="fl"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="https://www.linkedin.com/company/parabolicny/">LinkedIn</a></div></footer>
<script>{JS}</script></body></html>''')

im=Image.open(find('Studio+A.jpg')).convert('RGB'); im=im.crop((0,70,1000,595)).resize((1200,630),Image.LANCZOS); im.save(D+'img/share.jpg',quality=85); used.add('share.jpg')
A=lambda **k:pic('Studio+A.jpg','stage-a.webp','Mix Stage A at Parabolic, with the projection screen and Avid S6 console',**k)
B=lambda **k:pic('Studio+B.jpg','stage-b-adr.webp','ADR Stage B at Parabolic, with microphones facing the screen',**k)
C=lambda **k:pic('Studio+C.jpg','stage-c.webp','Mix Stage C at Parabolic, a 7.1.4 Atmos room',**k)

h=posters('/'); post=h[:5]; adr=h[5:]
# drifting posters at the top of the main page (titles as in tools/titles.txt); the first six show as a still row when motion is off
OPEN=['Emily in Paris','The Greatest Showman','Mean Girls','In the Heights','Russian Doll','John Mulaney: Kid Gorgeous',
 'On Swift Horses','Hereditary','Dexter: Resurrection','Broad City','Scary Movie 6','Modern Love',"Tom Clancy's Jack Ryan: Ghost War",'Lisa Frankenstein','Uncoupled','Maximum Pleasure Guaranteed','Chris Rock: Tamborine','I Play Rocky','Shotgun Wedding',
 "It's Never Over, Jeff Buckley",'Search Party','Fuze','Amy Schumer: Growing','Jeff Ross: Take a Banana for the Ride','You Hurt My Feelings','Dexter: Original Sin','Eileen','Folktales','The Other Two','Merv','Savior Complex','Oslo']
# newer titles: these drift in more often than the rest
NEW=['Emily in Paris','Dexter: Resurrection','Maximum Pleasure Guaranteed','Free Bert','Dexter: Original Sin',
 'I Play Rocky','Clashing Through the Snow',"Tom Clancy's Jack Ryan: Ghost War",'Scary Movie 6','The Julia Set','Merv','On Swift Horses','Fuze','Time Cut','Mean Girls','Lisa Frankenstein','Which Brings Me to You',
 'Jeff Ross: Take a Banana for the Ride','He Said She Said: Till Death Do Us Part','The A List',"It's Never Over, Jeff Buckley",'Folktales','No Baby on Board','The Carman Family Deaths']
jobs={p[0]:p for s in ('/episodic','/theatrical','/comedy-specials','/documentaries') for p in posters(s)}  # same order as the pages below, so file names stay the same
assert set(NEW)<=set(jobs),set(NEW)-set(jobs)
# titles to keep out of the drifting posters (they stay on their own pages)
SKIP=['The Bear','Succession']
# every other job except ADR-only ones, one poster per title: site.js brings these in as other posters drift off the screen
MORE='<script type="application/json" id="jobs">'+json.dumps({'new':[t for t in NEW if t in jobs],'more':[[p[1],t] for t,p in jobs.items() if t not in OPEN+SKIP]},ensure_ascii=False).replace('<','\\u003c')+'</script>'
tile=lambda h,im,t,d:f'<a class="tile" href="{h}">{im}<h2>{t}</h2><p>{d}</p></a>'
suite=lambda f,n:pic(f,"suite-"+re.sub("[^a-z0-9]+","-",n.lower())+".webp",n+" at Parabolic’s editorial suites",1200,(200,16,1310,844))
TILES='<div class="tiles">'+tile('mixing',A(),'Mix Stages','Two Dolby-certified Atmos stages')+tile('adr',B(),'ADR &amp; Loop Group','In the studio or remote')+tile('editorial-suite-rental',suite('EDIT+1.jpg','Edit 1'),'Editing Suites','Rooms for rent in the Flatiron District')+'</div>'
page('','Parabolic NY | Audio Post Production for Film & TV in New York','Parabolic is a New York audio post production studio for film and TV: ADR and loop group recording, Dolby Atmos mixing, sound editorial and edit suite rental.',
f'''<h1 class="c">Sound for Film &amp; TV</h1>{grid([jobs[t] for t in OPEN],"strip opening",6)}{MORE}
{intro('Parabolic is an audio post production studio in Manhattan’s Flatiron District. We handle sound for feature films, series, documentaries and comedy specials, with two Dolby-certified <a href="mixing">mix stages</a>, an <a href="adr">ADR and loop group stage</a>, and <a href="editorial-suite-rental">editing suites for rent</a>.')}
{TILES}
<section class="row"><div><h2>Complete<br>Audio Post Production</h2><div class="btns">{btn("View all episodic","episodic")}{btn("View all theatrical","theatrical")}</div></div>{grid(post[::-1] if False else post,"strip",5)}</section>
<section class="row"><div><h2>ADR and Loop Group Recording</h2><div class="btns">{btn("View all ADR / loop group work","adr-loop-group")}</div></div>{grid(adr,"strip")}</section>''')

def work(slug,h1,ttl,desc,txt,extra=''):
    lists=dict((c[1],c[2]) for c in CATS)[slug] or [p for c in CATS for p in c[2]]; ps={}
    for l in lists:
        for p in posters(l): ps.setdefault(p[0],p)
    ps=[ps[t] for t in NEW if t in ps]+[p for t,p in ps.items() if t not in NEW]   # newer titles first
    tabs='<nav class="tabs" aria-label="Kinds of work">'+''.join(f'<a href="{h}"{" aria-current=page" if h==slug else ""}>{n}</a>' for n,h,_ in CATS)+'</nav>'
    page(slug,ttl,desc,f'<h1 class="c">{h1}</h1>{tabs}{grid(ps,"grid work",5)}<p class="c"><button class="btn" id="more" type="button" hidden>Show more</button></p>{extra}{intro(txt)}')
work('episodic','Series','TV & Streaming Series Sound | Parabolic NY','Series with sound by Parabolic in New York, including Emily in Paris, Dexter: Resurrection, Russian Doll, Broad City and Last Week Tonight with John Oliver.','Parabolic provides sound for television and streaming series from our New York studio in the Flatiron District, from half-hour comedies to hour-long dramas. Episodes can be mixed in Atmos, 7.1 or 5.1 on our <a href="mixing#stage-a">Stage A</a> and <a href="mixing#stage-c">Stage C</a>, with <a href="adr">ADR</a> recorded in the same facility.')
work('theatrical','Film','Feature Film Sound & Mixing | Parabolic NY','Feature films with sound by Parabolic in New York, including In the Heights, Hereditary, Mean Girls, The Greatest Showman and On Swift Horses.','Parabolic provides sound for feature films in New York, from studio musicals to independent dramas. Our theatrical room, <a href="mixing#stage-a">Mix Stage A</a>, is a Dolby-certified Atmos stage with a 22-by-10-foot screen and a two-person Avid S6 console, in Manhattan’s Flatiron District.')
work('comedy-specials','Comedy Specials','Comedy Special Sound & Mixing | Parabolic NY','Stand-up and comedy specials with sound by Parabolic in New York, including John Mulaney, Chris Rock, Amy Schumer, Mike Birbiglia and Sarah Silverman.','Parabolic provides sound for stand-up and comedy specials at our New York studio. Specials can be mixed in Atmos, 7.1 or 5.1 on our two Dolby-certified <a href="mixing">mix stages</a> in the Flatiron District.')
work('documentaries','Documentaries','Documentary Sound & Mixing | Parabolic NY',"Documentaries with sound by Parabolic in New York, including It's Never Over, Jeff Buckley, Folktales, Savior Complex, One of Us and The Eagle Huntress.","Parabolic provides sound for documentary features and series in New York. Filmmakers can mix on our Dolby-certified <a href=\"mixing\">stages</a>, record narration and voiceover on our <a href=\"adr\">ADR stage</a>, and rent <a href=\"editorial-suite-rental\">editing suites</a> nearby in the Flatiron District.")
work('adr-loop-group','ADR &amp; Loop Group','ADR & Loop Group Credits | Parabolic NY','Films and series with ADR or loop group recorded at Parabolic in New York, including The Bear, Succession, A Complete Unknown and The Night Agent.','These films and series recorded ADR or loop group at Parabolic in New York. Actors can record in person on Stage B in the Flatiron District, or remotely with our engineers supervising the session.',f'<p class="c">{btn("About our ADR stage","adr")}</p>')
work('work','Work','Film & TV Sound Credits | Parabolic NY','Films, series, comedy specials and documentaries with sound, ADR or loop group by Parabolic in New York.','Films, series, comedy specials and documentaries with sound, ADR or loop group by Parabolic, in New York’s Flatiron District.')

TA="Mix Stage A boasts a 22'-by-10' projection screen and state-of-the-art theatrical ATMOS technology, along with a two-person S6 mixing console. This Dolby-certified room produces high-quality sound on projects ranging from blockbuster musicals to indie features to stand-up specials."
SA=['Avid S6 (48 faders split for two-mixer capability)','22 x 10 Screen','2K DCI Projector','Pro Tools HDX Playback Systems','Pro Tools HDX Stem Recorder','Dante Audio Routing','Meyer Sound – Acheron 80','QSC AD-S8T Surround Arrays','QSC Q-SYS Amplification']
TC='Mix Stage C offers a Dolby-certified 7.1.4 ATMOS mix environment. The room is perfect for 7.1.4, 7.1, 5.1 mixing for both film and television.'
SC=['Dolby Certified Room Design','Avid S6 Console','Pro Tools HDX System','Dante Audio Routing','JBL Speakers','QSC Q-SYS Monitoring System']
TB='Parabolic offers ADR, Loop Group, and Voiceover recording for features, episodic, documentary, podcasts and video games. With the ability to connect remotely to studios around the world utilizing Cleanfeed, Zoom, and Source Connect, our ergonomic room provides an exceptional recording experience.'
SB=['10 x 6 Projector Screen','Pro Tools HD Native Playback System','Hear Technologies Personal Monitoring','Avalon Microphone preamps','JBL 3677 Screen Arrays','JBL 8330 Surround Speakers']
MIC=['AKG D1000E','AKG Perception 420','DPA 4061','Neumann U87','Neumann KMR 81i','Schoeps CMIT 5U','Sennheiser MKH 416','Sennheiser MKE 600','Sanken COS-11D']
REM='''<p>As a simple, user-friendly remote option, we offer a SAG-Approved workflow. We provide talent with a portable, easy-to-build microphone rig, which allows for high-quality remote voice recording which is in sync with video.</p><p>For ADR recording sessions, a professional engineer supervises the remote recording session. The engineer supplies beep cues for talent and is able to play back and edit the takes on request. The engineer controls the streaming of low-latency, high-quality video as well. With no space limitations, any number of clients can remotely observe and direct talent in real-time, and multiple actors can be recorded simultaneously for loop group recordings.</p>'''
def room(tag,h1,img,txt,spec,more='',id=''):
    return f'<section class="room"{f" id={id}" if id else ""}><div>{img}<div class="btns c">{btn("Book now","contact")}</div></div><div><{tag}>{h1}</{tag}><p>{e(txt)}</p>{ul(spec)}{more}</div></section>'
page('mixing','Dolby Atmos Mix Stages for Film & TV in NYC | Parabolic','Two Dolby-certified mix stages at Parabolic in Manhattan: Stage A, a theatrical Atmos room with a 22 x 10 screen, and Stage C, a 7.1.4 Atmos room for film and television.',
 '<h1 class="c">Mix Stages</h1>'+intro('Two Dolby-certified mix stages at 18 West 21st Street, in Manhattan’s Flatiron District, alongside our <a href="adr">ADR stage</a>.')+room('h2','Mix Stage A',A(eager=True),TA,SA,id='stage-a')+room('h2','Mix Stage C',C(),TC,SC,id='stage-c'))
page('adr','ADR, Loop Group & Voiceover Recording in NYC | Parabolic','Record ADR, loop group and voiceover in Manhattan or remotely at Parabolic, with Cleanfeed, Zoom and Source Connect. For film, TV, podcasts and video games.',
 f'<h1 class="c">ADR, Loop Group, and Voiceover Recording</h1><p class="c sub">(In-studio &amp; Remote)</p>'+intro('Our ADR stage is in Manhattan’s Flatiron District, at 18 West 21st Street. Actors can record here in New York, or from wherever they are.')
 +f'<section class="room"><div>{B(eager=True)}<div class="btns c">{btn("Book now","contact")}</div></div><div><p>{TB}</p><div class="two"><div>{ul(SB)}</div><div><h3>Microphones</h3>{ul(MIC)}</div></div></div></section>'
 +f'<section class="text" id="remote"><h2>Remote ADR: Can’t get to the studio?</h2>{REM}</section><p class="c">{btn("See ADR &amp; loop group work","adr-loop-group")}</p>')
T=[('Lewis Goldstein','Owner, Supervising Sound Editor, Re-Recording Mixer','lew','nm0326261','Jaws+2.jpeg'),('Cate Montana','Managing Director, Sound Supervisor','cate','nm1265009','JPEG+image.jpg'),('Wen Hsuan Tseng','Foley Supervisor - Mixer - Sound Editor','wen','nm4139131',''),('Alexis Soto','Sound Effects Editor - Sound Designer','alex','nm0815500',''),('Alfred DeGrand','Dialogue Editor - ADR Supervisor - Sound Editor','al','nm2674055',''),('Vinny Alfano','Re-Recording Mixer - ADR Mixer - Sound Editor','vinny','nm6258778',''),('Bennett Kerr','Sound Effects Editor - Sound Designer','bennett','nm10140778',''),('Julia Skubisz Birkeland','Dialogue Editor - Sound Editor','julia','nm11210592',''),('Zac Swanner','Assistant Sound Editor - Sound Editor','zac','nm9766792',''),('Megan Chase','Assistant Sound Editor - Sound Editor','megan','nm14129955',''),('Rebeca Lindenfeld','ADR Supervisor','rebeca','nm10018329','img_3201.jpg'),('James Spano','Director of Operations','james','',''),('Jackie Salerno','Scheduling Manager','jackie','',''),('Maja Sinovcic','Facility Manager','maja','',''),('Abby Beckerman','Client Services Manager','abby','',''),('Nick Mendoza','Technical Manager','nmendoza','',''),('Jolanta Montemarano','CFO','jolanta','','')]
# team groups, by the first part of each person's email
GROUPS=[('lead','Leadership',['lew','cate','james','jolanta','jackie']),('sound','Sound Team',['wen','vinny','al','rebeca','alex','bennett','julia','zac','megan']),('studio','Studio &amp; Client Services',['maja','abby','nmendoza'])]
WHO={x[2]:x for x in T}; assert sorted(WHO)==sorted(m for g in GROUPS for m in g[2]),'everyone in T needs to be in one group'
# a drawing that turns into a photo: images-original/face-NAME-drawing.png and face-NAME-photo.png, lined up by tools/faces/NAME.json
def face(m,n):
    import base64,io
    raw=open(R+f'/tools/faces/{m}.json').read(); j=json.loads(raw); k=j['reach']; o=[]   # 'photo' is the photo's own circle, when its size differs from the drawing's
    for w in ('drawing','photo'):
        x,y,r=j.get('photo',j['circle']) if w=='photo' else j['circle']
        im=Image.open(O+f'face-{m}-{w}.png').convert('RGB'); x0,y0,z=round(x-k*r),round(y-k*r),round(2*k*r); q=Image.new('RGB',(z,z))
        L,U,W,H=max(0,-x0),max(0,-y0),min(im.width,x0+z),min(im.height,y0+z); c=im.crop((max(0,x0),max(0,y0),W,H)); q.paste(c,(L,U))   # beyond the picture, stretch its edge
        if U: q.paste(q.crop((0,U,z,U+1)).resize((z,U)),(0,0))
        if L: q.paste(q.crop((L,0,L+1,z)).resize((L,z)),(0,0))
        e1=L+c.width
        if e1<z: q.paste(q.crop((e1-1,0,e1,z)).resize((z-e1,z)),(e1,0))
        b=io.BytesIO(); q.resize((400,400),Image.LANCZOS).save(b,'WEBP',quality=84,method=6); o.append('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
    return f'<button type="button" class="face" aria-pressed="false" aria-label="{n}: switch between drawing and photo"><img class="fa" src="{o[0]}" alt=""><img class="fb" src="{o[1]}" alt=""><canvas width="330" height="330"></canvas></button><script type="application/json">{raw}</script>'
def person(m):
    n,r,_,i,p=WHO[m]
    return '<div class="p">'+(face(m,n) if os.path.exists(R+f'/tools/faces/{m}.json') else pic(p,"team-"+m+".webp",n+"’s dog",500,cls='pp') if p else f'<span class="pp" aria-hidden="true">{n[0]}{n.split()[-1][0]}</span>')+f'<h3>{n}</h3><p>{r.replace(" - "," · ").replace(", "," · ")}</p><p class="l"><a href="mailto:{m}@parabolicny.com" aria-label="Email {n}">Email</a>'+(f'<a href="https://www.imdb.com/name/{i}/" aria-label="{n} on IMDb">IMDb</a>' if i else '')+'</p></div>'
page('team','Our Team: Sound Editors & Re-Recording Mixers | Parabolic NY','Meet the Parabolic team in New York: supervising sound editors, re-recording mixers, ADR supervisors, sound designers and Foley.',
 '<h1 class="c">Team</h1><div class="tabs" role="group" aria-label="Show"><button type="button" data-g="all" aria-pressed="true">Everyone</button>'+''.join(f'<button type="button" data-g="{k}" aria-pressed="false">{n}</button>' for k,n,_ in GROUPS)+'</div><div class="people">'
 +''.join(f'<section data-g="{k}"><h2>{n}</h2><div class="ps">{"".join(map(person,l))}</div></section>' for k,n,l in GROUPS)+'</div>'+intro('Parabolic’s New York team covers supervising, dialogue, ADR, sound effects, sound design, Foley and re-recording mixing for film and television.'))

S=[('LOBBY.jpg','Lobby'),('KITCHEN.jpg','Kitchen'),('BULLPEN.jpg','Bullpen'),('EDIT+1.jpg','Edit 1'),('EDIT+2.jpg','Edit 2'),('EDIT+2','Edit 2, windows'),('EDIT+3.jpg','Edit 3'),('EDIT+4.jpg','Edit 4'),('ROOM+5.jpg','Room 5'),('EDIT+6.jpg','Edit 6'),('EDIT+7.jpg','Edit 7'),('EDIT+8.jpg','Edit 8'),('EDIT+9.jpg','Edit 9')]
page('editorial-suite-rental','Editing Suite Rental in the Flatiron District, NYC | Parabolic','Rent picture and sound editing rooms in Manhattan’s Flatiron District, with natural light, on-call tech support and client services available on request.',
 f'''<section class="room"><div><h1>Editorial Suite Rental</h1><p>In addition to our award-winning sound services, Parabolic also rents state-of-the-art editing rooms for both picture and sound editorial.</p><p>Centrally located in New York’s Flatiron District, our suites are equipped with cutting-edge post-production technology, ideal for feature film, documentary, episodic and commercial projects.</p><p>With spacious, customizable layouts, comfortable floor plans and ample natural light, our rentals also come with full on-call tech support, as well as client services (available upon request).</p><p>We will work with you throughout the creative process to conceptualize and accommodate the optimal onsite experience for your project’s needs.</p><p>For additional information, please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div><div>{pic(O+"_sign-from-live-site.png","sign.webp","Framed Parabolic logo on the wall",700,(58,51,758,1299),True,"tall")}</div></section>
<div class="suites">'''+''.join(f'<figure>{suite(f,n)}<figcaption>{n}</figcaption></figure>' for f,n in S)+f'''</div>
<section class="plan"><h2 class="c">Floor Plan</h2>{pic("245th+layout.png","floor-plan.webp","Floor plan of the editorial suites",1000)}</section>''')

def place(n,im,t,a,q): return f'<article class="place"><div class="pic">{im}<h2>{n}</h2></div><div class="in"><p class="what">{t}</p><p>{a}<br>New York, NY 10010</p><p><a class="go" href="https://www.google.com/maps/search/?api=1&amp;query={q}">Get directions</a></p><details><summary>Show map</summary><iframe title="Map of {a}" src="https://www.google.com/maps?q={q}&amp;z=14&amp;output=embed" loading="lazy"></iframe></details></div></article>'
NEEDS=['Mix stage','ADR or loop group','Editing suite','Something else']
page('contact','Contact & Booking | Parabolic NY, Flatiron District','Book a mix, ADR session or edit suite at Parabolic. 18 West 21st Street, 5th Floor, New York, NY 10010. Call +1 646 998 8142 or email info@parabolicny.com.',
 f'''<div class="chero">{A(eager=True)}<canvas id="wv" aria-hidden="true"></canvas><div class="ct"><h1>Contact</h1><p>Get in touch to book a mix stage, an ADR or loop group session, or an editing suite. Both of our New York locations are in the Flatiron District.</p><p class="ways"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+16469988142">+1 646 998 8142</a></p></div></div>
<div class="cgrid"><form id="cf" data-to="{EMAIL}"><h2>Tell us about your project</h2><fieldset><legend>What do you need?</legend>{"".join(f'<label class="pill"><input type="radio" name="need" value="{v}"><span>{v}</span></label>' for v in NEEDS)}</fieldset><div class="two"><label>First Name <i>(required)</i><input name="first" autocomplete="given-name" required></label><label>Last Name <i>(required)</i><input name="last" autocomplete="family-name" required></label></div><label>Message <i>(required)</i><textarea name="msg" rows="4" required></textarea></label><button class="btn">Write email</button><p class="note">Opens your email app with your message ready to send.</p></form><div class="places">{place('Sound',B(),'Mix stages, ADR and loop group','18 West 21st Street, 5th Floor','18+West+21st+Street,+New+York,+NY+10010')}{place('Editorial',suite('LOBBY.jpg','Lobby'),'Editing suites','49 West 24th Street, 7th Floor','49+West+24th+Street,+New+York,+NY+10010')}</div></div>''')
page('404','Page not found | Parabolic NY','This page could not be found.',f'<h1 class="c">Page not found</h1><p class="c">{btn("Go to the homepage",SITE+"/")}</p>'); pages.remove('404')
f=D+'404.html'; s=open(f).read().replace('<title>','<meta name="robots" content="noindex"><title>'); s=re.sub(r'<link rel="canonical"[^>]*>','',s); open(f,'w').write(s)
for old,new in {'projects':'work','stage-a-mix':'mixing#stage-a','stage-c-mix':'mixing#stage-c','studio':'mixing','suite-rental':'editorial-suite-rental','home':''}.items():
    open(D+old+'.html','w').write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Parabolic NY</title><link rel="canonical" href="{SITE}/{new.split("#")[0]}"><meta http-equiv="refresh" content="0;url={new or "./"}"><p><a href="{new or "./"}">This page has moved</a></p></html>')
open(D+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}/{p}</loc></url>' for p in pages)+'</urlset>\n')
open(D+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n'); open(D+'.nojekyll','w').close(); open(D+'CNAME','w').write('www.parabolicny.com\n')
for x in os.listdir(D+'img'):
    if x not in used: os.remove(D+'img/'+x)
print(len(pages),'pages,',len(used),'images')
