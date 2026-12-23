import cv2,numpy as np,subprocess,sys,math,re,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,SP=1080,1920,30,1.07
NOITE=np.array([21,26,41],'f4');AZUL=(79,102,161);AZE=(23,39,79);OURO=(228,188,88);CLARO=(242,242,242);PAPEL=(246,243,238);TINTA=(39,46,63);AZC=(169,184,224)
def load(p):
    return np.array(Image.open(p).convert('RGB'))
def cutout(p,lo=None):
    a=np.array(Image.open(p).convert('RGBA'));a=cv2.copyMakeBorder(a,2,2,2,2,cv2.BORDER_CONSTANT);return a
def eo(x):x=min(max(x,0),1);return 1-(1-x)**3
def eio(x):x=min(max(x,0),1);return x*x*(3-2*x)
def back(x,k=0):
    return 1-(1-min(max(x*.8,0),1))**3
def cover(img,z=1,fx=.5,fy=.5,dim=1.,tint=0.,sat=1.):
    h,w=img.shape[:2];s=max(W/w,H/h)*z
    cx=min(max(fx*w,W/2/s),w-W/2/s);cy=min(max(fy*h,H/2/s),h-H/2/s)
    M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]])
    o=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT).astype('f4')
    if sat!=1:
        g=o.mean(2,keepdims=True);o=g+(o-g)*sat
    if tint:o=o*(1-tint)+NOITE*tint
    return o*dim
_g=np.linspace(0,1,H,dtype='f4')[:,None,None]
def grad(a=AZUL,b=AZE):
    return np.broadcast_to(np.array(a,'f4')*(1-_g)+np.array(b,'f4')*_g,(H,W,3)).copy()
def flat(c):return np.full((H,W,3),c,'f4')
def put(f,im,cx,cy,s=1.,rot=0.,a=1.,anchor=(.5,.5)):
    if a<=0 or s<=0:return
    h,w=im.shape[:2];th=math.radians(rot);c,sn=math.cos(th)*s,math.sin(th)*s
    ax,ay=anchor[0]*w,anchor[1]*h
    M=np.float32([[c,-sn,cx-c*ax+sn*ay],[sn,c,cy-sn*ax-c*ay]])
    P=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T
    x0,y0=max(int(P[:,0].min())-1,0),max(int(P[:,1].min())-1,0);x1,y1=min(int(P[:,0].max())+2,W),min(int(P[:,1].max())+2,H)
    if x1<=x0 or y1<=y0:return
    M[0,2]-=x0;M[1,2]-=y0
    src=im
    if s<.6: # reduz antes, sem serrilhado
        k=max(s*1.3,.05);src=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);r=np.array([w/src.shape[1],h/src.shape[0]],'f4');M=M.copy();M[:,0]*=r[0];M[:,1]*=r[1]
    q=cv2.warpAffine(src,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    al=q[...,3:4].astype('f4')*(a/255);R=f[y0:y1,x0:x1];R[:]=R*(1-al)+q[...,:3]*al
_F={}
def font(n,z):
    if (n,z) not in _F:_F[n,z]=ImageFont.truetype(n+'.ttf',z)
    return _F[n,z]
_T={}
def text(s,z,c=CLARO,f='chi',box=None,pad=(34,16),track=0):
    k=(s,z,c,f,box,track)
    if k in _T:return _T[k]
    F=font(f,z);asc,desc=F.getmetrics()
    w=sum(F.getlength(ch)+track for ch in s)-track if track else F.getlength(s)
    px,py=pad if box else (12,12)
    im=Image.new('RGBA',(int(w+2*px+4),int(asc+desc+2*py)),(c+(0,)) if not box else (0,0,0,0));d=ImageDraw.Draw(im)
    if box:d.rounded_rectangle((0,0,im.width-1,im.height-1),8,fill=box+(255,))
    if track:
        x=px
        for ch in s:d.text((x,py),ch,font=F,fill=c+(255,));x+=F.getlength(ch)+track
    else:d.text((px,py),s,font=F,fill=c+(255,))
    _T[k]=np.array(im);return _T[k]
def tint(im,c):
    o=im.copy();o[...,:3]=c;return o
def line(f,pts,c,th=4,a=1.):
    o=np.zeros((H,W),'uint8')
    p=np.int32(np.array(pts)*16);cv2.polylines(o,[p],False,255,th,cv2.LINE_AA,4)
    ys=np.where(o.any(1))[0]
    if len(ys)==0:return
    y0,y1=ys[0],ys[-1]+1;m=o[y0:y1,:,None].astype('f4')/255*a;f[y0:y1]=f[y0:y1]*(1-m)+np.array(c,'f4')*m
def circ(f,x,y,r,c,th=4,a=1.,frac=1.,st=-90):
    n=max(int(180*frac),2);A=np.radians(st+np.linspace(0,360*frac,n));line(f,np.stack([x+r*np.cos(A),y+r*np.sin(A)],1),c,th,a)
def disc(f,x,y,r,c,a=1.):
    o=np.zeros((H,W),'uint8');cv2.circle(o,(int(x*16),int(y*16)),int(r*16),255,-1,cv2.LINE_AA,4)
    y0,y1=max(int(y-r)-2,0),min(int(y+r)+3,H)
    if y1<=y0:return
    m=o[y0:y1,:,None].astype('f4')/255*a;f[y0:y1]=f[y0:y1]*(1-m)+np.array(c,'f4')*m
_dark=np.clip((np.arange(H)-1440)/380,0,1).astype('f4')[:,None,None];_dark=(_dark*_dark*(3-2*_dark))
_fade=1-np.clip((np.arange(H)-1640)/150,0,1).astype('f4')[:,None]
def key(p):
    p=p.astype('f4');r,g,b=p[...,0],p[...,1],p[...,2];m=np.maximum(r,b);a=1-np.clip((g-m-10)/60,0,1)
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),'uint8')),(0,0),.8)
    q=p.copy();q[...,1]=np.minimum(g,m*1.0);q=(q-128)*1.06+130 # leve contraste
    return np.dstack([np.clip(q,0,255),a*255]).astype('uint8')
def person(f,k,up=120,s=1.,cx=540,cy=1450,dx=0,a=1.):
    # escala em torno do rosto; sobe 'up' e some no escuro embaixo
    M=np.float32([[s,0,cx-cx*s+dx],[0,s,cy-cy*s-up]])
    q=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_LINEAR);al=q[...,3].astype('f4')/255*_fade*a;ys=np.where(al.max(1)>0)[0]
    if len(ys)==0:return
    y0,y1=ys[0],ys[-1]+1;A=al[y0:y1,:,None];f[y0:y1]=f[y0:y1]*(1-A)+q[y0:y1,:,:3]*A
def ground(f,k=.96):f[1440:]=f[1440:]*(1-_dark[1440:]*k)+NOITE*_dark[1440:]*k
