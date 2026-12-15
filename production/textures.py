from PIL import Image,ImageDraw,ImageFont
import numpy as np,random,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
random.seed(24)
def label(name,txt,bg,fg,w=800,h=220,led=False):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
 if not led:d.rectangle((8,8,w-9,h-9),outline=fg,width=3)
 f=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',int(min(h*.65,w*.86/len(txt))))
 for j,c in enumerate(txt):d.text((w*(.07+.86*(j+.5)/len(txt)),h*.46),c,font=f,fill=fg,anchor='mm')
 if led:
  for i in range(0,h,5):d.line((0,i,w,i),'#600c08')
  for i in range(0,w,5):d.line((i,0,i,h),'#600c08')
 im.save(name+'.png')
for n,t in enumerate(['43 班','42 班','41 班','培优部','办公室','↑ 二楼']):label('sign'+str(n),t,'#124849','#fff8dd')

label('banner','天 道 酬 勤','#aa2920','#ffebaa',1152,160)
label('hall','静 以 修 身   学 以 致 远','#87211c','#ffda8e',1400,144)
label('bulletin','校  园  风  采','#166474','#faf6e0',900,126)
N=1536
im=Image.new('RGB',(N,N),'#635646');d=ImageDraw.Draw(im)
for i in range(12):
 for j in range(12):
  for k in range(2):
   x,y,w,h=(128*i+64*k,128*j,64,128) if (i+j)%2 else (128*i,128*j+64*k,128,64)
   v=random.randint(-10,10);c=random.choice([(175,144,121),(174,145,125),(164,139,124),(183,156,131)])
   d.rounded_rectangle((x+1,y+1,x+w-2,y+h-2),2,tuple(a+v for a in c),outline=(140+v,119+v,101+v),width=1)
   d.line((x+3,y+h-3,x+3,y+3,x+w-4,y+3),(198+v,173+v,151+v),1)
rng=np.random.default_rng(12)
arr=np.array(im,dtype=float)
for size,p in [(N,8),(512,4),(96,5),(24,4)]:
 arr+=np.array(Image.fromarray(rng.normal(0,p,(size,size)).astype('f')).resize((N,N)))[:,:,None]
Image.fromarray(np.clip(arr,0,255).astype('uint8')).save('pave.jpg',quality=90)
