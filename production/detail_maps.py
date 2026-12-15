from PIL import Image, ImageFont, ImageDraw
import math,random
def font(n):
 return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
def write(d,x,y,t,s,col):
 d.text((x,y),t,font=font(s),fill=col,anchor='mm')
# LED modules across the fascia
txt='前路漫漫亦灿灿'
mask=Image.new('L',(1792,256));d=ImageDraw.Draw(mask)
for i,c in enumerate(txt):
 write(d,146+i*250,112,c,219,255)
im=Image.new('RGB',mask.size,'#130e13');d=ImageDraw.Draw(im)
for i in range(0,1792,6):
 for j in range(0,256,6):
  a=mask.getpixel((min(i+3,1791),min(j+3,255)))/255
  d.rounded_rectangle((i,j,i+4,j+4),radius=1,fill=(int(32+a*223),int(12+a*35),int(14+a*11)))
  if a>.3:d.point((i+2,j+2),(255,122,58))
im.save('signled.png')
for name,label,bg,fg,w,h,s in [('eat','食  堂','#164346','#fff0c6',490,238,135),('meal','面  食      ·      热  菜      ·      粥  饭','#824329','#ffe6ac',1500,146,81),('plate','珍 惜 粮 食     文 明 就 餐','#8c3126','#ffe4ad',1152,130,78),('wall','厚 积 薄 发   ·   行 稳 致 远','#971f20','#ffe7b3',1600,160,89),('green','安全出口   →','#006947','#abffc0',580,128,75)]:
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
 d.rectangle((6,6,w-7,h-7),outline=fg,width=2)
 write(d,w/2,h*.44,label,s,fg)
 im.save('sign'+name+'.png')
im=Image.new('RGB',(660,840),'#f4eedb');d=ImageDraw.Draw(im)
d.rectangle((0,0,660,134),fill='#195364')
write(d,330,58,'高三 · 41 班',66,'#f8f5e8')
write(d,330,182,'本 周 课 程 表',39,'#27434d')
for i in range(6):
 for j in range(9):
  x=30+i*100;y=238+j*62
  d.rectangle((x,y,x+100,y+62),outline='#91a49b',width=2)
  t=(['','周一','周二','周三','周四','周五'][i] if not j else str(j) if not i else ['语文','英语','数学','物理','化学','生物','自习'][(i*3+j)%7])
  write(d,x+50,y+27,t,28,'#233f49')
im.save('signclass.png')
im=Image.new('RGB',(1000,320),'#214340');d=ImageDraw.Draw(im)
for i,t in enumerate(['函数与导数','  f (x) = x² − 2x + 1','  f ′(x) = 2x − 2','  x = 1']):d.text((41,24+i*70),t,font=font(34),fill='#e8eddb')
d.line((500,15,500,305),'#78988c',2)
d.line((550,219,930,219),'#acc5af',3);d.line((665,24,665,292),'#acc5af',3)
d.line([(i,218-int(.006*(i-752)**2)) for i in range(588,916)],'#f5ecc2',4)
im.save('signmath.png')
