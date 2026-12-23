import numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt
from edit import segs,out,TOTAL,FPS,SP,S
GM=1.25;R=48000;rng=np.random.RandomState(1);n=int(TOTAL/FPS*R);voz=np.zeros((n,));fx=np.zeros((n+R*4,2))
for s in segs:
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{s.a:.3f}','-i','src.mp4','-t',f'{s.b-s.a:.3f}','-vn','-ac','1','-ar',str(R),'-af',f'atempo={SP}','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,'f4').copy();a=int(round(s.f0/FPS*R));m=min(len(x),int(round(s.n/FPS*R)),n-a);x=x[:m];k=int(.006*R);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);voz[a:a+m]+=x
def T(d):return np.arange(int(d*R))/R
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=R,output='sos'),x)
def sweep(d,f0,f1,pk=.5,w=.5):
    # ruído com filtro que varre: blocos com sobreposição
    t=T(d);N=rng.randn(len(t));o=np.zeros(len(t));B=1024;win=np.hanning(B)
    for i in range(0,len(t)-B,B//2):
        u=i/len(t);f=f0*(f1/f0)**u;F=np.fft.rfft(N[i:i+B]*win);q=np.fft.rfftfreq(B,1/R);F*=np.exp(-(np.log((q+1)/f)/w)**2);o[i:i+B]+=np.fft.irfft(F,B)
    u=t/d;env=np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.6);o*=env;return o/np.abs(o).max()
def whoosh(d=.42,up=True):return sweep(d,300 if up else 2600,3200 if up else 350,.45)
def boom(f=52,d=.9):
    t=T(d);x=np.sin(2*np.pi*(f*t+f*1.6*.05*(1-np.exp(-t/.05))))*np.exp(-t/.24);x+=.25*bp(rng.randn(len(t)),60,900)*np.exp(-t/.03);return x/np.abs(x).max()
def drum(f=95):
    t=T(.4);x=np.sin(2*np.pi*(f*t+f*.05*(1-np.exp(-t/.03))))*np.exp(-t/.09)+.35*bp(rng.randn(len(t)),200,2500)*np.exp(-t/.018);return x/np.abs(x).max()
def pop(f=620):
    t=T(.12);x=np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t/.012))))*np.exp(-t/.022);return x
def pluck(f,d=1.):
    N=int(R/f);b=rng.uniform(-1,1,N);b=np.convolve(b,np.ones(5)/5,'same');o=np.zeros(int(d*R))
    for i in range(0,len(o),N):
        m=min(N,len(o)-i);o[i:i+m]=b[:m];b=.994*.5*(b+np.roll(b,1))
    return o/np.abs(o).max()*np.exp(-T(d)[:len(o)]/.45)
def metal(fs,d,taus,atk=.001):
    t=T(d);x=sum(a*np.sin(2*np.pi*f*t+rng.rand()*6)*np.exp(-t/ta) for (f,a),ta in zip(fs,taus));x*=np.minimum(t/atk,1);return x/np.abs(x).max()
def shing():
    x=metal([(2130,.6),(3170,.8),(4410,1),(5630,.7),(7230,.5),(8890,.3)],1.3,[.5,.45,.4,.3,.22,.15],.05);w=sweep(.28,2500,9000,.85,.35);x[:len(w)]=x[:len(w)]*.6+w*.9;return x/np.abs(x).max()
def bell(f=196):
    r=[(.5,.5),(1,1),(1.19,.7),(1.5,.45),(2,.8),(2.52,.35),(2.66,.3),(3.01,.3),(4.1,.2),(5.4,.12)];return metal([(f*a,b) for a,b in r],3.6,[1.8,1.3,1.,.8,.8,.5,.45,.35,.25,.15],.002)
def clang():return metal([(1240,1),(1873,.8),(2690,.7),(3921,.5),(5310,.4)],.7,[.2,.16,.13,.09,.06])
def fire(d=1.1):
    x=sweep(d,220,900,.35,.9);t=T(d);c=(rng.rand(len(t))>.9992)*rng.randn(len(t))*6;c=bp(c,900,6000);c=c/np.abs(c).max()*np.exp(-((t/d-.45)/.3)**2);r=bp(rng.randn(len(t)),40,160);r=r/np.abs(r).max()*np.sin(np.pi*t/d)**2;x=x+.45*c+.7*r;return x/np.abs(x).max()
def shimmer(fs=(784,988,1175,1568,1976),d=1.6):
    o=np.zeros(int((d+.5)*R))
    for i,f in enumerate(fs):p=pluck(f,d);a=int(i*.055*R);o[a:a+len(p)]+=p
    return o/np.abs(o).max()
def coro(d=1.5):
    t=T(d);x=sum(np.sin(2*np.pi*f*(1+.003*np.sin(2*np.pi*5*t+i))*t+i)*a for i,(f,a) in enumerate([(196,1),(294,.8),(392,.9),(494,.6),(587,.5),(784,.35),(1176,.15)]));x*=np.minimum(t/.12,1)*np.minimum((d-t)/.7,1);return x/np.abs(x).max()
def add(t,x,g,pan=0):
    a=int(t*R);a0=max(a,0);x=x[a0-a:];x=x[:len(fx)-a0];fx[a0:a0+len(x),0]+=x*g*(1-max(pan,0));fx[a0:a0+len(x),1]+=x*g*(1+min(pan,0))
o=lambda w:out(w)
def ar(d=1.1):
    x=sweep(d,250,900,.45,.7);return x
for s in segs:
    if s.tr=='suave' and s.fn.__name__ in('c_aries','c_leao','c_sag'):add(s.f0/FPS-.45,ar(),.13)   # um sopro na virada de capítulo
add(o(46.45),boom(44,1.2),.30)          # escopo
add(o(80.72)-.05,shing(),.13)           # a espada
add(o(124.0)+.42,clang(),.12)           # a coroa pousa
add(o(158.08),bell(),.20)               # o sino
add(o(166.8),shimmer(),.12)             # a assinatura
fx=fx[:n]
v=sosfilt(butter(2,80,'high',fs=R,output='sos'),voz)
e=np.sqrt(sosfiltfilt(butter(1,12,fs=R,output='sos'),v**2).clip(0));k=np.minimum(1,(.13/(e+1e-6))**.35);v=v*k;v/=np.sqrt((v[np.abs(v)>.01]**2).mean())/.16
duck=1-.35*np.clip(e/.1,0,1)
mu=sf.read('trilha.wav')[0][:n];mu=np.pad(mu,((0,n-len(mu)),(0,0)))
mu=sosfilt(butter(2,110,'high',fs=R,output='sos'),mu,axis=0)
en=np.clip(sosfiltfilt(butter(1,1.2,fs=R,output='sos'),np.abs(v))/.08,0,1)   # respira devagar sob a voz
mu*=GM*(1-.2*en)[:,None];q=int(.8*R);mu[:q]*=np.linspace(.3,1,q)[:,None];q=int(1.3*R);mu[-q:]*=np.linspace(1,0,q)[:,None]
sf.write('so_musica.wav',mu,R);sf.write('so_voz.wav',np.stack([v,v],1),R)
mix=np.stack([v,v],1)+fx*duck[:,None]*.75+mu
k=int(.3*R);mix[-k:]*=np.linspace(1,0,k)[:,None]
sf.write('mix.wav',np.tanh(mix*.9),R);print(n/R,np.abs(mix).max())
