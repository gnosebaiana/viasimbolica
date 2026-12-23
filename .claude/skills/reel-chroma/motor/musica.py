# Trilha original: ré dórico, alaúde (violão de náilon), harpa e cordas; os compassos caem nas viradas de capítulo
import mido,random,subprocess
from edit import segs,TOTAL,FPS
random.seed(7)
ch=[s.f0/FPS for s in segs if s.tr=='suave' and s.fn.__name__ in('c_aries','c_leao','c_sag','c_fim')];F=TOTAL/FPS
P={'Dm':[38,45,50,53,57,62,65],'C':[36,43,48,52,55,60,64],'Bb':[34,41,50,53,58,62,65],'F':[41,48,53,57,60,65,69],'Am':[33,40,45,52,57,60,64],'G':[31,43,50,55,59,62,67],'Gm':[31,43,50,55,58,62,67],'D':[38,45,50,54,57,62,66]}
sec=[(0,ch[0],['Dm','C','Dm','Am','Bb','C']),(ch[0],ch[1],['Dm','C','Am','Dm']),(ch[1],ch[2],['F','C','Bb','C']),(ch[2],ch[3],['Dm','G','Bb','C']),(ch[3],F,['D'])]
MEL={0:[(1,.0,74),(3,.5,72),(4,0,69),(5,.5,67)],1:[(0,.5,69),(1,.5,67),(2,.5,64),(3,.25,65),(3,.75,62)],2:[(0,.5,72),(1,.5,76),(2,.25,74),(2,.75,70),(3,.5,72)],3:[(0,.5,77),(1,.5,79),(2,.25,77),(2,.75,81),(3,.5,79)],4:[(0,.25,81),(0,.5,86)]}
ev=[]
def n(c,p,t,d,v):t=max(t+random.uniform(-.012,.012),0);ev.append((t,1,c,p,max(1,min(v+random.randint(-5,5),110))));ev.append((min(t+d,F+1.5),0,c,p,0))
for k,(a,b,H) in enumerate(sec):
    L=(b-a)/len(H)
    for i,h in enumerate(H):
        t=a+i*L;c=P[h];L_=L if k<4 else 2.6
        pat=[0,2,3,4,5,4,3,2] if k else [0,None,3,None,4,None,3,2]
        for j,q in enumerate(pat):
            if q is not None and not(k==4 and j>5):n(0,c[q],t+j*L_/8,L_*.6,58 if j==0 else 44)
        g={0:22,1:30,2:42,3:40,4:36}[k]
        for q in ((0,2) if k==0 else (0,2,4) if k==1 else (0,2,3,4)):n(1,c[q]+(12 if q==0 else 0),t,L_*1.02,g)
        if k==3:
            for q in(4,5):n(3,c[q],t,L_*1.02,30)
    for bar,fr,p in MEL[k]:n(2,p,a+(bar+fr)*L if k<4 else a+fr*2.6,2.2,50)
m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000))
for c,p,vol,pan in[(0,24,100,56),(1,48,82,70),(2,46,92,80),(3,52,60,60)]:
    tr.append(mido.Message('program_change',channel=c,program=p));tr.append(mido.Message('control_change',channel=c,control=7,value=vol));tr.append(mido.Message('control_change',channel=c,control=10,value=pan));tr.append(mido.Message('control_change',channel=c,control=91,value=70))
u=0
for t,on,c,p,v in sorted(ev):
    k=round(t*960);tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=k-u));u=k
m.save('trilha.mid')
subprocess.run('fluidsynth -ni -q -g 0.6 -R 1 -o synth.reverb.room-size=0.75 -o synth.reverb.level=0.5 -r 48000 -F trilha.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 trilha.mid',shell=True,check=True)
