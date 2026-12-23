from eng import *
from eng import _g,_fade
A=lambda n:load(n)
I={}
def img(n):
    if n not in I:I[n]=load({'fogo':'art/b_bruegel_pieter_e_05_20dulle.jpg','griet':'art/b_bruegel_pieter_e_05_21dulle.jpg','griet2':'art/b_bruegel_pieter_e_05_22dulle.jpg','babel':'art/b_bruegel_pieter_e_06_01babel.jpg','and':'art/e_eyck_van_jan_09ghent_1open3_l2soldi1.jpg','sold':'art/e_eyck_van_jan_09ghent_1open3_l2soldi2.jpg','prim':'art/t_toeput_1spring1.jpg','ver':'art/t_toeput_2summer.jpg','out':'art/t_toeput_5betwee1.jpg','corte':'art/d_david_1_cambyse12.jpg','raio':'art/e_eyck_van_jan_09ghent_1open3_l3adora4.jpg','deus':'art/e_eyck_van_jan_09ghent_1open1_u4god1.jpg','paele':'art/e_eyck_van_jan_21paele_21paele1.jpg'}[n])
    return I[n]
def cut(n):
    if 'c'+n not in I:I['c'+n]=cutout(f'cut/{n}.webp')
    return I['c'+n]
G={k:tint(cut('g-'+k),CLARO) for k in ['aries','leao','sagitario']}
MED={'prim':(.151,.047),'ver':(.163,.052),'out':(.175,.211)}
def rise(f,n,s,x,t,h,amp=0,y=H-150,rot=0,a=1.,d=.38):
    """figura sobe pela borda de baixo; h = altura final em px"""
    im=cut(n);sc=h/im.shape[0];p=back(t/d)
    if t<=0:return
    put(f,im,x,y+(1-p)*h*.9+amp*math.sin(t*2.2)*6,sc*(1+.02*t),rot+(1-p)*8+math.sin(t*1.7)*.5,a,(.5,1))
def enigma(f,c,n,x,h,y,wa,wr,qx,qy):
    u=c.since(wr);v=c.since(wa)
    if v<=0:return
    im=cut(n);p=back(v/.32);k=h/im.shape[0]
    if u<=0:
        put(f,tint(im,(10,13,24)),x,y+(1-p)*h*.9+math.sin(v*2.2)*5,k,(1-p)*8+math.sin(v*1.7)*.5,1,(.5,1))
        q=v-.22
        if 0:put(f,text('?',330,OURO),qx,qy+math.sin(c.t*5)*9,back(q/.22),(1-eo(q/.3))*40+math.sin(c.t*4)*5)
    else:
        z=1.
        if u<.2:
            m=eio(u/.2);jm=im.copy();jm[...,:3]=(im[...,:3]*m+np.array((10,13,24))*(1-m)).astype('uint8');im=jm
        put(f,im,x,y+math.sin(v*2.2)*5,k*z*(1+.02*u),math.sin(v*1.7)*.5,1,(.5,1))
ARQ={}
TOP=[]
def top(f,im,x,y,u):
    if u>0:TOP.append((im,x,y,min(u/.18,1)))
def surge(f,im,x,y,u):
    if u>0:put(f,im,x,y,.95+.05*eo(u/.25)+.015*u,0,min(u/.12,1))
def title(f,s,t,y=330,z=170,g=None):
    if t<=0:return
    p=back(t/.4);im=text(s,z);put(f,im,540,y+(1-p)*24,1.,0,min(t/.1,1))
    if g:put(f,G[g],540,y-185,.26*back((t-.1)/.3),0,min(max(t-.1,0)/.1,1))
def land(f,n,t,dim=.72):
    fx,fy=MED[n];p=eo(t/2.2);f[:]=cover(img(n),1.32-.24*p+.01*t,fx+(.5-fx)*p,fy+(.42-fy)*p,dim,.18,1.15 if n!='out' else 1.6)
def big(f,s,t,y=400,z=250,c=CLARO):
    if t<=0:return
    im=text(s,z,c);k=min(1.,1010/im.shape[1]);p=back(t/.3);put(f,im,540,y,k*(.94+.06*p)*(1+.02*t),0,min(t/.12,1))
# ---------- cenas ----------
def c_hook(f,c):
    f[:]=cover(img('fogo'),1.05+.05*c.t,.72-.02*c.t,.2,.85,.2,1.15)
    for i,(g,n,w) in enumerate([('aries','Áries',1.0),('leao','Leão',1.5),('sagitario','Sagitário',2.0)]):
        t=c.since(w)
        if t>0:
            x=200+340*i;p=back(t/.28);yy=330+(1-p)*-40+math.sin(c.t*3+i)*7
            if c.since(2.86)>0:yy-=0
            put(f,G[g],x,yy,.36,0,min(t/.08,1));put(f,text(n,58),x,yy+165,p,0,min(t/.1,1))
def panel(n,bg,fx,h,q,glow):
    k=('p',n)
    if k not in I:
        w0,h0=318,760;o=cover(img(bg),1.15,fx,.3,.8,.1,1.15)[300:300+int(h0*1080/w0*.52)]
        o=cv2.resize(cover(img(bg),1.1,fx,.35,.9,.05,1.2)[0:1920],(int(1080*h0/1920),h0),interpolation=cv2.INTER_AREA);x0=(o.shape[1]-w0)//2;o=o[:,x0:x0+w0].copy()
        im=cut(n);t=tint(im,(12,16,28));g=np.zeros((H,W,3),'f4');g[:h0,:w0]=o;put(g,t,q[0],h0+q[1],h/im.shape[0],0,1,(.5,1));p=np.dstack([np.clip(g[:h0,:w0],0,255).astype('uint8'),np.full((h0,w0),255,'uint8')])
        I[k]=p
    return I[k]
def c_quem(f,c):
    f[:]=grad((40,54,96),(18,26,52))
    for i,(n,bg,w,h,q) in enumerate([('jorge','prim',6.5,640,(150,0)),('rei','ver',7.45,900,(165,190)),('bispo','out',8.1,660,(160,0))]):
        t=c.since(w)
        if t>0:
            p=back(t/.32);y=520+math.sin(c.t*2.4+i)*8;x=196+344*i;put(f,panel(n,bg,.5,h,q,0),x,y-(1-p)*900,1,(1-p)*(8-8*i)+(i-1)*.8)
            u=c.since(8.62)-i*.06
            surge(f,text('?',330,OURO),x,y-20,u)
def c_fogo(f,c):
    f[:]=cover(img('griet'),1.02+.06*c.t,.45,.1+.03*c.t,1.,.15,1.2)
    t=c.since(21.06);big(f,'fogo',t,360,330)
def words(f,c):
    L=[(22.62,'griet2','atividade',.4,.35),(23.58,'and','vontade',.5,.4),(24.3,'sold','força',.62,.45),(25.0,'babel','poder',.5,.4)]
    for w,b,s,fx,fy in L[::-1]:
        t=c.since(w)
        if t>=0 or w==22.62:
            t=max(t,0);k=1.22-.16*eo(t/.3)+.05*t
            f[:]=cover(img(b),k,fx,fy,.92,.12,1.1)
            if b=='and':
                rise(f,'andarilho',0,240,t+.1,1000,1,1500)
            big(f,s,t,330,250);return
def c_trig(f,c):
    f[:]=grad();t=c.t;cx,cy,R=540,335,222
    circ(f,cx,cy,R,AZC,3,.9,eo(t/.5));circ(f,cx,cy,R-34,AZC,2,.5,eo(t/.6))
    r0=t*4
    for i in range(12):
        a=math.radians(180+30*i+r0)
        if t>i*.03:line(f,[(cx+(R-34)*math.cos(a),cy+(R-34)*math.sin(a)),(cx+R*math.cos(a),cy+R*math.sin(a))],AZC,2,.8)
    P=[(cx+(R-34)*math.cos(math.radians(180-120*i+r0)),cy+(R-34)*math.sin(math.radians(180-120*i+r0))) for i in range(3)]
    q=eio((c.since(31.6))/.7)*3
    if q>0:
        pts=[P[0]]
        for i in range(3):
            u=min(max(q-i,0),1)
            if u>0:A_,B_=np.array(P[i]),np.array(P[(i+1)%3]);pts.append(tuple(A_+(B_-A_)*u))
        line(f,pts,OURO,7)
    for i,g in enumerate(['aries','leao','sagitario']):
        u=c.since(30.4+.14*i)
        if u>0:
            x,y=P[i];x=cx+(x-cx)*1.0;y=cy+(y-cy)*1.0;disc(f,x,y,54*back(u/.25),AZE);circ(f,x,y,max(54*back(u/.25),1),CLARO,3);put(f,G[g],x,y,.11*back(u/.25))
def c_guiga(f,c):
    f[:]=flat(PAPEL);t=c.t
    for i,(x,y,s,r,w) in enumerate([(210,330,620,-14,36.6),(540,250,360,8,37.36),(120,760,300,18,37.76),(400,560,260,-8,38.16)]):
        u=c.since(w)
        if u>0:put(f,text('?',s,AZUL),x,y+math.sin(t*4+i)*8,back(u/.25),r+math.sin(t*3+i)*4)
def c_escopo(f,c):
    f[:]=grad(AZE,(14,18,34));u=c.since(46.45)
    for i in range(5):
        r=(c.t*330+i*260)%1300;circ(f,560,820,r+1,AZC,3,.55*(1-r/1300))
    big(f,'escopo',u,330,300,OURO)
def scope(f,c,k,t,x=540,y=860):
    if t<=0:return
    for i in range(4):
        r=((t*.75+i*.25)%1);circ(f,x,y,250+r*420,OURO,9*(1-r)+2 if 0 else int(9*(1-r))+2,(1-r)*min(t/.15,1))
def c_aries(f,c):
    land(f,'prim',c.t);title(f,'Áries',c.t-.3,g='aries',y=420)
    u=c.since(60.85)
    if u>0:scope(f,c,0,u)
def c_ariano(f,c):
    f[:]=cover(img('prim'),1.12+.05*c.t,.45,.55,.6,.3)
    rise(f,'miguel-b',0,235,c.since(69.5),1230,1,1690)
    if c.since(70.56)>0:top(f,text('pessoalmente',98,OURO),690,300,c.since(70.56));
    if c.since(71.2)>0:top(f,text('forte',150),690,440,c.since(71.2))
def c_simesmo(f,c):
    f[:]=cover(img('sold'),1.03+.07*c.t,.55,.3,.85,.1,1.1)
    scope(f,c,0,c.since(75.4))
def c_guerreiro(f,c):
    u=c.since(80.72)
    f[:]=cover(img('griet'),1.15+.03*c.t,.5,.05,1. if u>0 else .55,.15,1.2)
    enigma(f,c,'jorge',800,1400,1480,78.6,80.72,300,330)
    if c.since(78.6)<=0:title(f,'Áries',c.t+.3,y=420,g='aries')
def c_leao(f,c):
    land(f,'ver',c.t,.8);title(f,'Leão',c.t-.3,g='leao',y=420) if c.since(95.05)<0 else None
    if c.since(95.05)>0:
        u=c.since(95.05);f[:]=cover(img('corte'),1.3-.12*eo(u/.8)+.02*u,.45,.1,.7,.3,1.05)
        top(f,text('socialmente',132,OURO),540,205,u)
        if c.since(96.0)>0:top(f,text('forte',150),540,340,c.since(96.0))
def c_nao(f,c):
    u=c.since(112.95);f[:]=grad((44,58,104),(18,26,52));q=eo(u/.35)
    if q>0:f[:]=f*(1-.45*q)
    im=cut('rei')
    if q>0:
        im=im.copy();g=im[...,:3].mean(2,keepdims=True);im[...,:3]=(im[...,:3]*(1-q)+g*q*.8).astype('uint8')
    p=back(c.t/.38);put(f,im,540,1900+(1-p)*1000,1.5*(1+.02*c.t),(1-p)*6+math.sin(c.t*2)*.6,1,(.55,1))
    if u<=0:circ(f,560,330,330,OURO,5,.9,eo((c.t-.2)/.5))
    else:
        r=330*(1-q)
        if r>4:circ(f,560,330,r,OURO,5,.9)
def c_ambiente(f,c):
    u=c.t;f[:]=cover(img('corte'),1.9-.85*eio(u/1.1),.45,.12+.2*eio(u/1.1),.9,.08,1.1)
    for i in range(3):
        r=eo((u-.25-i*.13)/.9)*(300+190*i)
        if r>1:circ(f,520,520,r,OURO,5,.9-.2*i)
def c_rei(f,c):
    u=c.since(124.25);f[:]=cover(img('ver'),1.15+.03*c.t,.5,.4,.9 if u>0 else .6,.15,1.15)
    if c.since(121.95)<=0:title(f,'Leão',c.t+.3,y=420,g='leao')
    enigma(f,c,'rei',235,1560,1880,121.95,124.25,715,330)
    v=c.since(124.0)
    if v>0:
        y=-300+660*eo(v/.6)
        put(f,cut('coroa'),715,y,.62,0)
def rays(f,x,y,t,a=.5,n=9,c=OURO):
    o=np.zeros((H//4,W//4),'f4')
    for i in range(n):
        an=math.radians(90+(i-(n-1)/2)*15+math.sin(t*1.3+i)*2);L=2400*eo(t/.45);w=math.radians(2.6)
        p=np.int32([[x/4,y/4],[(x+L*math.cos(an-w))/4,(y+L*math.sin(an-w))/4],[(x+L*math.cos(an+w))/4,(y+L*math.sin(an+w))/4]]);m=np.zeros_like(o);cv2.fillPoly(m,[p],1.,cv2.LINE_AA);o=np.maximum(o,m)
    o=cv2.resize(cv2.GaussianBlur(o,(0,0),2),(W,H))*np.clip(1-_g[:,:,0]*1.15,0,1)*a
    f[:]=f*(1-o[...,None])+np.array(c,'f4')*o[...,None]
def c_sag(f,c):
    land(f,'out',c.t,.95);u=c.since(130.05)
    if u<0:title(f,'Sagitário',c.t-.3,g='sagitario',y=420)
    else:
        f[:]=cover(img('raio'),1.05+.05*u,.5,.2-.05*eo(u/1.),.62,.1,1.1)
        rays(f,540,-60,u,.38)
        top(f,text('espiritualmente',118,OURO),540,265,u)
        if c.since(131.2)>0:top(f,text('forte',150),540,400,c.since(131.2))
def risca(f,w,c,tw,tx):
    u=c.since(tw)
    if u>0:
        big(f,w,u,330,190);im=text(w,190);h=min(1010/im.shape[1],1)*im.shape[1]/2-10;q=eo((c.since(tx))/.2)
        if c.since(tx)>0:line(f,[(540-h,350),(540-h+2*h*q,350-14*q)],OURO,15)
def c_nemnem(f,c):
    v=c.since(149.98)
    if v>0:f[:]=cover(img('corte'),1.15+.04*v,.45,.1,.55,.25,.12);risca(f,'meio social',c,150.5,151.0)
    else:
        f[:]=grad((60,80,136),(18,26,52));scope(f,c,0,c.t);risca(f,'si mesmo',c,149.4,149.72)
def c_cima(f,c):
    u=c.t;p=eio(u/.6);f[:]=cover(img('deus'),1.12+.04*u,.5,.95-.78*p,.95,.05,1.08)
    rays(f,540,-80,u-.15,.42)
def c_sacer(f,c):
    u=c.since(158.1);f[:]=cover(img('out'),1.12+.03*c.t,.55,.45,1.05 if u>0 else .8,.1,1.7)
    if c.since(155.65)<=0:title(f,'Sagitário',c.t+.3,y=420,g='sagitario')
    if u>0:rays(f,300,-60,u,.4)
    enigma(f,c,'bispo',345,1560,1590,155.65,158.1,945,330)
def c_fim(f,c):
    f[:]=grad();t=c.t
    for i,(n,x,h) in enumerate([('miguel-b',170,900),('rei',560,1040),('bispo',930,960)]):rise(f,n,0,x,t-i*.09,h,1,1500 if i!=1 else 1560)
    f[:]=f*.72+NOITE*.28*1.0
    u=c.since(166.72)
    if u>0:
        put(f,cut('marca'),540,300,.95*back(u/.3),0,min(u/.1,1))
# ---------- linha do tempo ----------  (ent,saída,cena,escala,transição,legendas)
S=[
(1.06,2.84,c_hook,1.0,None,[(1.06,'Áries'),(1.45,'Leão'),(1.9,'e Sagitário')]),
(2.84,3.90,c_hook,1.22,'punch',[(2.84,'são signos'),(3.36,'de *fogo*')]),
(6.48,9.14,c_quem,1.0,None,[(6.5,'mas você sabe'),(7.8,'como diferenciar'),(8.75,'os três?')]),
(18.62,21.6,c_fogo,1.0,None,[(18.66,'a primeira coisa'),(19.55,'que você precisa saber'),(20.68,'é que o *fogo*')]),
(21.6,22.40,c_fogo,1.2,'punch',[(21.6,'é sempre símbolo')]),
(22.44,24.78,words,1.0,'punch',[(22.44,'da atividade'),(23.36,'da vontade'),(24.14,'da força')]),
(24.90,25.42,words,1.12,None,[(24.9,'do poder')]),
(30.16,31.96,c_trig,1.0,None,[(30.2,'e os três'),(30.95,'como são de fogo')]),
(31.96,33.66,c_trig,1.16,'punch',[(31.96,'se relacionam'),(32.75,'com esses elementos')]),
(36.54,38.66,c_guiga,1.0,None,[(36.56,'mas então'),(36.95,'qual é a diferença'),(37.8,'entre eles, Guilherme?')]),
(45.12,47.06,c_escopo,1.0,'zoom',[(45.16,'a diferença'),(46.08,'está no *escopo*')]),
(58.24,60.02,c_aries,1.0,'suave',[(58.24,'Áries'),(58.68,'é a força'),(59.32,'e o poder')]),
(60.02,62.12,c_aries,1.18,'punch',[(60.02,'voltados para'),(60.8,'a *pessoalidade*'),(61.65,'do sujeito')]),
(68.98,70.5,c_ariano,1.14,None,[(69.0,'o ariano precisa'),(69.8,'se ver como alguém')]),
(70.5,71.62,c_ariano,1.24,'zoom',[(70.5,'')]),
(73.66,76.12,c_simesmo,1.0,'zoom',[(73.66,'alguém cuja'),(74.5,'própria força'),(75.3,'está em *si mesmo*')]),
(77.94,80.0,c_guerreiro,1.0,None,[(77.94,'daí a ideia'),(78.6,'de que o arquétipo'),(79.4,'ariano')]),
(80.0,81.24,c_guerreiro,1.16,'punch',[(80.0,'por excelência'),(80.6,'é o *guerreiro*')]),
(93.04,95.06,c_leao,1.0,'suave',[(93.04,'o leonino'),(93.85,'já precisa se ver'),(94.6,'como alguém')]),
(95.06,96.48,c_leao,1.14,'zoom',[(95.1,'')]),
(111.10,112.74,c_nao,1.0,None,[(111.1,'alguém cuja'),(112.05,'força e poder')]),
(112.74,114.2,c_nao,1.2,'punch',[(112.74,'está não em'),(113.72,'*si mesmo*')]),
(114.42,116.24,c_ambiente,1.0,'zoom',[(114.42,'mas no'),(114.96,'*ambiente*'),(115.52,'que domina')]),
(121.22,123.46,c_rei,1.0,None,[(121.22,'daí a ideia'),(121.95,'de que o arquétipo'),(122.88,'leonino')]),
(123.46,124.86,c_rei,1.16,'punch',[(123.46,'por excelência'),(124.18,'é o *rei*')]),
(127.60,130.06,c_sag,1.0,'suave',[(127.6,'o sagitariano'),(128.62,'já precisa se ver'),(129.45,'como alguém')]),
(130.06,131.68,c_sag,1.14,'zoom',[(130.1,'')]),
(148.28,149.98,c_nemnem,1.0,None,[(148.28,'de uma força'),(148.76,'que não vem'),(149.2,'nem de *si mesmo*')]),
(149.98,151.42,c_nemnem,1.14,'punch',[(149.98,'nem do seu'),(150.56,'*meio social*')]),
(151.42,152.28,c_cima,1.0,'suave',[(151.42,'mas de *cima*')]),
(154.92,157.2,c_sacer,1.0,None,[(154.92,'daí a ideia'),(155.65,'de que o arquétipo'),(156.56,'sagitariano')]),
(157.2,159.0,c_sacer,1.18,'punch',[(157.2,'por excelência'),(157.95,'é o *sacerdote*')]),
(165.56,168.55,c_fim,1.0,'suave',[(165.56,'para mais vídeos'),(166.32,'como esse'),(166.72,'siga o *Via Simbólica*')]),
]
class Seg:pass
segs=[];T=0
for i,(a,b,fn,sc,tr,cap) in enumerate(S):
    s=Seg();s.i,s.a,s.b,s.fn,s.sc,s.tr,s.cap=i,a,b,fn,sc,tr,cap;s.n=round((b-a)/SP*FPS);s.f0=T;T+=s.n
    s.new=i==0 or S[i-1][2] is not fn;s.s0=s.f0 if s.new else segs[-1].s0;segs.append(s)
TOTAL=T
def out(src):
    for s in segs:
        if src<s.b or s is segs[-1]:
            return (s.f0+max(src-s.a,0)/SP*FPS)/FPS
SFX=[]
class C:pass
def caption(f,s,src,fr):
    cur=None
    for k,(w,x) in enumerate(s.cap):
        if src>=w-.01:cur=(w,x)
    if not cur:cur=s.cap[0]
    if not cur[1]:return
    t=fr/FPS-out(cur[0]);p=back(t/.14) if t<.14 else 1
    parts=[q for q in re.split(r'(\*[^*]+\*[?.,]?)',cur[1]) if q.strip()]
    ims=[]
    for q in parts:
        if '*' in q:ims.append(text(q.replace('*','').strip(),88,TINTA,'sat',OURO,(24,8)))
        else:ims.append(text(q.strip(),88,CLARO,'sat'))
    tw=sum(i.shape[1] for i in ims)+6*(len(ims)-1);k=min(1,1000/tw);x=540-tw*k/2
    for im in ims:
        put(f,im,x+im.shape[1]*k/2,1562,k);x+=(im.shape[1]+6)*k
ARQ.update({c_guerreiro:78.6,c_rei:121.95,c_sacer:155.65})
_P={}
CX={c_escopo:(640,1250),c_quem:(150,1500)}
_BG={}
def bg(i):
    if i not in _BG:
        s=segs[i];f=np.zeros((H,W,3),'f4');fr=s.f0+s.n-1;c=C();c.t=(fr-s.s0)/FPS;c.since=lambda w:fr/FPS-out(w);s.fn(f,c);_BG.clear();_BG[i]=f
    return _BG[i]
ND=14
def frame(s,j,k):
    fr=s.f0+j;src=s.a+j/FPS*SP;f=np.zeros((H,W,3),'f4');c=C();c.t=(fr-s.s0)/FPS;c.since=lambda w:fr/FPS-out(w)
    TOP.clear();s.fn(f,c)
    if s.tr=='suave' and j<ND:
        m=eio((j+1)/(ND+1));f=bg(s.i-1)*(1-m)+f*m
    t=j/FPS;sc=s.sc
    if s.tr=='punch':sc*=1-.09*(1-eo(t/.4))
    sc*=1+.012*t
    for w in(60.95,114.96,151.6):
        if s.a<=w<s.b:sc*=1+.07*eio(c.since(w)/.45)
    w_=ARQ.get(s.fn)
    if w_ and c.since(w_)>0:
        q=c.since(w_);sc=1+.16*eio(q/.45)
    cx,cy=CX.get(s.fn,(540,1450));dx=0
    if s.fn in(c_ariano,):dx=130*eo(c.since(69.5)/.35)
    if s.fn is c_guerreiro:dx=-190*eo(c.since(78.6)/.3)
    if s.fn in(c_rei,):dx=175*eo(c.since(121.95)/.3)
    if s.fn in(c_sacer,):dx=215*eo(c.since(155.65)/.3)
    if s.fn is c_quem:m=0
    m=540*(sc-1);dx=min(max(dx,-m),m)
    ground(f,.96 if s.fn is not c_guiga else 1.)
    person(f,k,130 if s.fn is c_escopo else (250 if s.fn is c_quem else 120),sc,cx,cy,dx,1. if s.fn is not c_quem else np.roll(_fade,-120,0)/np.maximum(_fade,1e-3))
    return f
def leg(f,s,j):
    for im,x,y,a in TOP:put(f,im,x,y,1.,0,a)
    caption(f,s,s.a+j/FPS*SP,s.f0+j);return f
def trans(f,s,j,prev):
    """só nos primeiros quadros do trecho; o som fica no lugar"""
    if s.tr=='zoom' and j<11:
        p=1-eo((j+1)/11);o=np.zeros_like(f)
        for q in range(7):
            z=1+.42*p+.06*p*q;M=np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]);o+=cv2.warpAffine(f,M,(W,H))
        return o/7
    return f
def reader(s,n=None):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s.a:.3f}','-i','src.mp4','-t',f'{s.b-s.a+.3:.3f}','-an','-vf',f'setpts=(PTS-STARTPTS)/{SP},fps={FPS}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    for _ in range(n or s.n):
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        yield np.frombuffer(b,'uint8').reshape(H,W,3)
    p.stdout.close();p.wait()
def last(i):
    s=segs[i];k=None
    for q in reader(s):k=q
    return frame(s,s.n-1,key(k))
def fin(f):return np.clip(f,0,255).astype('uint8')
def render(i):
    s=segs[i];prev=None
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','12','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p',f'out/s{i:02d}.mp4'],stdin=subprocess.PIPE)
    k=None;j=0
    for q in reader(s):
        k=key(q);e.stdin.write(fin(leg(trans(frame(s,j,k),s,j,prev),s,j)).tobytes());j+=1
    while j<s.n:e.stdin.write(fin(leg(trans(frame(s,j,k),s,j,prev),s,j)).tobytes());j+=1
    e.stdin.close();e.wait()
def still(i,u):
    s=segs[i];j=min(int(u*s.n),s.n-1);k=None
    for q in reader(s,j+1):k=q
    return fin(leg(trans(frame(s,j,key(k)),s,j,None),s,j))
if __name__=='__main__':
    from multiprocessing import Pool
    m=sys.argv[1]
    if m=='info':print(TOTAL/FPS,[(s.i,round(s.f0/FPS,2)) for s in segs])
    if m=='render':
        ids=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(segs))
        with Pool(4) as p:p.map(render,sorted(ids,key=lambda i:-segs[i].n),chunksize=1)
    if m=='sheet':
        J=[(int(a.split(':')[0]),float(a.split(':')[1])) for a in sys.argv[3:]]
        with Pool(4) as p:R=p.starmap(still,J,chunksize=1)
        w=360;c=6;im=Image.new('RGB',(w*c,640*(-(-len(R)//c))))
        for n,r in enumerate(R):im.paste(Image.fromarray(r).resize((w,640),Image.LANCZOS),(n%c*w,n//c*640))
        im.save(sys.argv[2],quality=90)
