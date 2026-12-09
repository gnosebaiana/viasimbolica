# Gera os stories (1080x1920): obra desfocada e escurecida no preto da casa, marca d'água de relance.
# uso: python3 gerar.py   (lê obras/*.jpg, escreve png/)
import glob, os, sys
from PIL import Image, ImageFilter, ImageStat, ImageEnhance
PRETO=(22,22,22)          # #161616
ALVO=42                   # brilho médio final (0-255), calibrado no modelo "Câncer e Leão"
VEU_MIN=.40               # o véu nunca é mais fino que isto, nem em obra escura
JOELHO=62                 # acima deste brilho a obra é comprimida
GAMA=1.5                  # escurece os meios-tons antes do véu, para foto clara não virar cinza chapado
W,H=1080,1920
marca=Image.open(sys.argv[1] if len(sys.argv)>1 else 'assets/marca-dagua.png').convert('RGBA')
a=marca.split()[3].point(lambda v:int(v*.38)); marca.putalpha(a)
def cobrir(im):
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
for f in sorted(glob.glob('obras/*.jpg')):
    im=cobrir(Image.open(f).convert('RGB'))
    im=ImageEnhance.Color(im).enhance(.8).filter(ImageFilter.GaussianBlur(22))
    l0=ImageStat.Stat(im.convert('L')).mean[0]
    g=GAMA+max(0,min(1.2,(l0-100)/60))    # foto clara pede curva mais funda
    im=im.point(lambda v:round(255*(v/255)**g))
    lum=ImageStat.Stat(im.convert('L')).mean[0]
    k=max(0.0,min(1-VEU_MIN,(ALVO-PRETO[0])/max(lum-PRETO[0],1)))   # quanto da obra deixar passar
    out=Image.blend(Image.new('RGB',(W,H),PRETO),im,k)
    # segura os claros: nenhuma mancha da obra disputa com o texto branco, amarelo e vermelho
    out=out.point(lambda v: v if v<JOELHO else round(JOELHO+(v-JOELHO)*.4))
    out.paste(marca,((W-marca.width)//2,H-260),marca)
    out.save('png/'+os.path.basename(f).replace('.jpg','.png'))
    print(f,round(lum),round(k,2))
