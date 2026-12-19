from PIL import Image,ImageDraw,ImageFont
from math import *
import os,json,random,subprocess,sys,functools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S=2
ink='#352630'; white='#fff8dd'; gold='#ffda56'; green='#307755'; blue='#27618d'; red='#c84538'; wood='#995433'
def canvas(im):
 global I,d
 I=im;d=ImageDraw.Draw(I)
def xy(*pts):return tuple(round(v*S) for v in pts)
def R(x,y,w,h,c,b=ink,r=3,l=2):
 d.rounded_rectangle(xy(x,y,x+w,y+h),round(S*min(r,w/2,h/2)),c,b,max(1,round(l*S)))
def E(x,y,w,h,c,b=ink,l=2):d.ellipse(xy(x-w,y-h,x+w,y+h),c,b,max(1,round(l*S)))
def L(c,w,*a):d.line(xy(*a),c,max(1,round(S*w)),joint='curve')
def P(c,*a,b=ink,l=2):
 d.polygon(xy(*a),c)
 if b:L(b,l,*a,*a[:2])
@functools.lru_cache(None)
def font(n):return ImageFont.truetype('C:/Windows/Fonts/seguibl.ttf',n)
def T(x,y,t,n=22,c=white,b=ink,w=462,l=2):
 f=font(round(S*n));t=str(t)
 if f.getlength(t)>w*S:f=font(max(9,int(f.size*w*S/f.getlength(t))))
 d.text(xy(x,y-2),t,font=f,anchor='mm',fill=c,stroke_width=round(S*l) if b else 0,stroke_fill=b)
def sign(x,y,t,w=180,c=white,n=20):
 R(x-w/2,y-21,w,42,c,ink,10);T(x,y,t,n,ink,None,w-14)
def tree(x,y,k):
 L('#66402c',15*k,x,y,x+6*k,y-120*k)
 for u,v,r in [(-36,-94,45),(34,-109,46),(0,-140,52)]:
  E(x+u*k,y+v*k,r*k,r*k,'#438355','#28533f')
  E(x+(u-7)*k,y+(v-12)*k,r*.8*k,r*.7*k,'#83b946',None)
def house(x,y,k):
 R(x-96*k,y-94*k,192*k,94*k,'#ffd488')
 R(x-24*k,y-78*k,48*k,78*k,'#603b34')
 for a in [-72,34]:
  R(x+a*k,y-73*k,38*k,44*k,'#367772')
  for j in range(3):L(ink,k,x+(a+8+j*10)*k,y-71*k,x+(a+8+j*10)*k,y-31*k)
 P('#bc4934',x-115*k,y-90*k,x-82*k,y-144*k,x+82*k,y-144*k,x+115*k,y-90*k)
 for i in range(-8,9):L('#e78247',2*k,x+10*i*k,y-140*k,x+13*i*k,y-95*k)
 R(x-106*k,y-6*k,212*k,10*k,'#c98055')
def background(m):
 canvas(Image.new('RGB',(540*S,960*S)))
 rng=random.Random(15)
 night=m in ['night','sleep']
 city=m in ['city','road','night','work','smog']
 a,b=('#243159','#af8790') if night else ('#68c5ed','#ffefbf') if m!='smog' else ('#898f98','#e0d8c7')
 for j in range(500):
  col=tuple(int(int(a[i:i+2],16)*(1-j/500)+int(b[i:i+2],16)*j/500) for i in [1,3,5])
  L(col,1,0,j,540,j)
 E(416,244,46,46,'#fff1ac',None)
 for x,y in [(60,245),(188,318),(490,180),(300,95)]:
  for i in range(4):E(x+i*26,y-12*(i%3),42,18,'#fffbec' if not night else '#81799a',None)
 for j in range(2):
  for x in range(-50,660,105):E(x,466+j*39,134,rng.randrange(110,165),['#74aca0','#47866b'][j],None)
 R(-5,470,552,500,'#ebbc79' if not city else '#a9a2a1',None)
 if city:
  for x in range(-20,560,62):
   y=rng.randrange(255,365);R(x,y,66,483-y,rng.choice(['#66859f','#708ca2','#856f74','#49728c']),'#324960')
   for h in range(y+12,463,25):
    for u in (9,35):R(x+u,h,16,14,'#ffdb81' if night else '#bee0e7',None)
  R(-5,508,554,470,'#64687a',None)
  for y in [557,705,890]:
   for x in range(-25,600,116):R(x,y,70,5,white,None)
 else:
  for x in range(-20,630,86):tree(x,475,rng.uniform(.55,.9))
  R(-5,460,555,510,'#9bbc50',None)
  for i in range(145):
   x=rng.randrange(540);y=rng.randrange(470,960);L('#71933e',2,x-4,y-5,x,y,x+3,y-7)
  if m in ['yard','sleep','shop','home','school']:
   P('#ecab72',175,451,359,451,760,960,-230,960,b=None)
   for y in range(490,960,39):L('#cd885c',1,0,y,540,y)
   house(270,485,1.55);tree(28,500,1.43);tree(531,492,1.23)
  if m in ['bridge','river']:
   R(-5,451,552,379,'#43a6ad','#2e756c')
   for i in range(80):
    x=rng.randrange(540);y=rng.randrange(460,819);L('#9fe3ce',2,x,y,x+rng.randrange(8,40),y)
   if m=='river':R(-1,525,545,300,'#d7ac74',None)
   if m=='bridge':
    for x in range(15,560,86):R(x,542,13,226,wood)
    R(-5,646,552,178,'#ad7846');R(-9,555,560,9,'#d49256');R(-8,660,557,34,wood)
    for x in range(0,540,45):R(x,647,45,19,'#e1a366')
 if m in ['room','office','hospital','shop','class']:
  R(-5,224,552,545,'#f6d5a0' if m!='hospital' else '#b5ddd9')
  R(0,534,545,435,'#ce9267',None)
  for x in range(-400,1100,112):L('#af714f',2,270+(x-270)*.35,535,x,960)
  for y in [580,650,750,890]:L('#af714f',2,0,y,540,y)
  for x in [33,353]:
   R(x,280,154,184,white);R(x+8,288,138,167,'#87cce1')
   L(white,6,x+77,288,x+77,455);L(white,6,x+8,370,x+146,370)
  if m=='hospital':R(254,317,32,94,red,None);R(223,348,94,32,red,None)
  if m=='shop':
   for i in range(12):R(i*45,215,45,70,red if i%2 else white,ink,12)
 if not city and m not in ['room','office','hospital','shop','class']:
  for side in [-1,1]:
   for j in range(15):
    x=270+side*(188+rng.randrange(93));y=rng.randrange(854,994)
    E(x,y,39,43,'#397644','#245538')
    E(x-5,y-11,32,29,'#659e35',None)
    if j%3==0:E(x,y-19,6,6,gold,None)
 return I
cast={'Tám':('#975033',1),'Sơn':('#198778',2),'Hạnh':('#ba4961',3),'Trang':('#904f9b',4),'Kiên':('#2764ad',5),'Đạt':('#ec7937',6),'Lài':('#799138',7),'Con':('#537493',5),'Mua':('#fff6de',8),'Bố':('#987454',9),'Vợ':('#e98284',3),'Y tá':('#edfafa',4)}
colors=['#ea7253','#5382ae','#ffbe52','#5eaa90','#b77591','#864d3a']
lead={'Tám':0,'Sơn':1,'Hạnh':2,'Trang':3,'Kiên':4,'Đạt':5,'Lài':6,'Con':7,'Mua':8,'Bố':9,'Vợ':10,'Y tá':11,'Áo xanh':12,'Áo đỏ':13,'Áo vàng':14,'Áo tím':15,'Khách':16}
shirts=['#458997','#efad43','#bd4c3e','#588644','#794881','#306759','#4175a7','#db8160','#bc5c88','#768750','#e09232','#607cad','#af513a','#00817c','#9f7761','#43607e','#b74656','#cca346','#7770a0']
def extra(i):return 'vai'+str(i)
def person(name,x,y,k=1,act='idle',mood=0,face=1,label=False,phase=0):
 uid=lead.get(name,17+(int(name[3:]) if name.startswith('vai') else phase))
 c,h=cast.get(name,(shirts[(uid*7)%len(shirts)],0))
 style=uid if uid<17 else [13,17,18,12,19,10,20,14,15,21,22,16,23,24,25,26,27][(uid-17)%17]
 if uid>=17:h=0
 if N in (6,7,8,10,11,15,21,28,40,70,71,74,91,92,93,95) and uid>=12 and style in (9,12,16):style=20 if style==12 else 19
 if name=='Con':h=8
 if N in [58,59,60,61,62,63]:h=0
 phase=phase+uid*1.417
 if uid>=12:k*=[.92,1.015,.96,1.04,1,.88,1.065][uid%7]
 z=t*(4.35+.26*(uid%6))+phase
 if act=='walk':z=t*5+phase-uid*1.417
 step=sin(z*1.7) if act in ['walk','run'] else 0
 skin=['#e69e66','#f0b27c','#ffd39b','#cf8758','#f5ac7e','#fed0a0','#df955e'][uid%7]
 hair=['#39252a','#242332','#543338','#2d202c','#30212a','#3e2521'][uid%6]
 if style in [9,12,16] or (h==1 and N>=99):hair='#ded3bb'
 if N in [3,4,5] and name=='Khách':hair='#71635f'
 if N in (44,46,100) or (N==3 and t>=6.86):c=['#347495','#217973','#486187','#266487'][uid%4]
 if name=='Trang' and N>=40:c='#773868'
 if name=='Kiên' and N>=40:c='#4383ba'
 if name=='Hạnh' and N>=53:c='#c54a49'
 if name=='Sơn' and N>=51:c='#357659'
 if act=='idle' and uid!=0 and N not in (65,):
  act=['hip','fold','idle','look','hip'][uid%5]
 wide=[1.03,.94,.97,.91,.92,1.09,.92,1.05,1.18,.92,1.04,.95,1.17,.88,1.08,.92,1.17][uid%17]
 def X(a):return x+k*a*face
 def Y(a):return y+k*a
 def e(a,b,w,v,col,o=ink):E(X(a),Y(b),w*k,v*k,col,o,max(.65,2*k))
 def line(col,w,*pts):L(col,w*k,*sum([[X(a),Y(b)] for a,b in pts],[]))
 def poly(col,*pts):P(col,*sum([[X(a),Y(b)] for a,b in pts],[]),l=max(.7,2*k))
 e(0,0,46,7,'#41313145' if False else '#735442',None)
 seat=act in ['wheel','sit']
 for q in [-1,1]:
  foot=q*(15+step*20)+26*seat;fy=-6-max(0,q*step)*14
  path=[(q*12,-68),(q*14+step*q*14+26*seat,-37 if not seat else -62),(foot,fy)]
  for color,w in [(ink,21),(['#40303a','#263c52','#414356','#4f3944','#30304a'][uid%5],16)]:line(color,w,*path)
  e(foot+4,fy,13,5,'#302631')
 b=-abs(step)*5+2.3*sin(z*.55)
 if act in ["sad","sit"]:b+=4+3*cos(z*.65)
 if act=="wave":b-=5*max(0,sin(z))
 if act in ['dig','fix','wrap']:b+=9+7*sin(z)
 if act=='fall':b+=19
 if style in [2,3,6,10,13,15,18,20,22,24,26]:e(-8,b-137,42,58,hair)
 if style in [6,18,22]:e(-43,b-126,15,39,hair)
 poly(c,(-24*wide,b-119),(22*wide,b-119),(30*wide,-61),(-29*wide,-61))
 if uid%4==0 or uid in [1,7]:
  poly(white,(-17,b-112),(0,b-93),(16,b-112))
  line(ink,1.5,(0,b-93),(0,-63))
  if uid==4 and N>=40:poly('#14375d',(0,b-103),(-5,b-78),(1,b-71),(6,b-78))
 elif uid%4==1:
  for u in [82,72]:line('#f9d691',4,(-24,-u),(25,-u))
 elif uid%4==2:
  for j in range(4):e(-8,b-100+10*j,1.9,1.9,gold,None)
 else:
  poly('#f9d8b3',(-19,b-109),(15,b-106),(8,b-99),(-11,b-99))
 if name in ['Trang','Hạnh'] and N in (18,20,40,53,54,87):
  poly('#265862' if name=='Trang' else '#f7cf86',(-16,b-102),(16,b-102),(25,-62),(-24,-62))
  line(ink,2,(-12,-83),(-12,-70),(13,-70),(13,-83))
 if name=='Y tá':line(red,4,(-13,-90),(-1,-90));line(red,4,(-7,-96),(-7,-84))
 if N in [44,46,100] or (N==3 and t>=6.86):
  line('#f2dc73',5,(-25,-82),(25,-82));poly(white,(6,-101),(19,-101),(19,-90),(6,-90))
 if h==6:
  for a in [-15,14]:line(gold,5,(a,b-113),(a,-65))
 for q in [-1,1]:
  a=q*35-q*step*19;v=b-62
  if act in ['reach','pay','talk','point','gossip'] and q==1:a=50+14*sin(p*pi);v=b-98-10*sin(z)
  if act in ['carry','wrap','fix','dig','read']:a=32+q*19;v=b-82+sin(z)*12+q*6
  if act in ['sad','phone'] and q==1:a=35;v=b-140
  if act in ['shock','fall','wave'] and (q==1 or act!='wave'):a=q*(47+7*sin(z));v=b-158+7*cos(z)
  if act=='hip' and q==-1:a=-19;v=b-77
  if act=='fold':a=-q*14;v=b-82+q*6+2*sin(z)
  if act=='look' and q==1:a=14;v=b-112
  if act=='sit':a=q*22;v=-60+3*sin(z)
  if act=='wave' and uid%3==1 and q==-1:a=-44;v=b-148+9*sin(z)
  if act=='wheel':a=q*33;v=-72+8*sin(z)
  if h==6 and N>=89 and act=='wheel' and q==1:a=54;v=-76+9*sin(z)
  path=[(q*20,b-109),(q*37+step*5,(b-105+v)/2+9),(a,v)]
  for color,w in [(ink,16),(c,12)]:line(color,w,*path)
  e(a,v,7,7,skin)
  if act=='phone' and q==1:line(ink,10,(a-2,v-13),(a+3,v+9))
  if act=='dig' and q==1 and N!=20:
   line(ink,6,(a-11,v-50),(a+12,v+61));poly('#8996a0',(a,v+54),(a+23,v+51),(a+21,v+75),(a+10,v+78))
 if act=='wheel':
  line(ink,6,(-41,-100),(-34,-55),(37,-55),(52,-10))
  e(-14,-35,35,35,'#576879');e(-14,-35,29,29,'#b6ced2');e(47,-10,10,10,ink)
  for j in range(6):line(ink,2,(-14,-35),(-14+29*cos(j*pi/3+t),-35+29*sin(j*pi/3+t)))
 b+=3*sin(z*.65)
 if act=='gossip':
  x+=k*6*sin(t*14+phase)
  b+=3*cos(t*12+phase)
 x+=k*(sin(.69*z)*(2 if act in ['sleep','read'] else 4)+step*3)
 if act in ['talk','gossip','look','idle','sad','hip','fold']:b+=3.6*sin(z*.9)
 w=39*wide;hh=40+(uid%5-2)*1.3
 e(-w+2,b-140,8,10,skin)
 e(0,b-147,w,hh,skin)
 if style in [1,4,7,14,19,21,23]:
  poly(hair,(-w,b-145),(-w,b-176),(-24,b-192),(-3,b-188),(14,b-197),(w,b-182),(w-1,b-162),(15,b-170),(-20,b-161),(-28,b-145))
  if style in [7,19,21]:poly(hair,(-29,b-179),(-21,b-201),(1,b-189),(30,b-194),(23,b-176))
 elif style in [8,12,16,9]:
  e(-w+5,b-158,8,16,hair)
  e(w-4,b-158,7,15,hair)
  if style!=12:e(0,b-179,w-4,12,hair)
  if style in [12,9]:line('#a9674b',1.3,(-14,b-170),(12,b-170))
 elif style in [17,22,25,27]:
  for j in range(7):e((j-3)*10,b-184+2.2*(j-3)**2,12,12,hair)
  e(0,b-176,28,12,hair,None)
 else:
  e(0,b-171,w,21,hair)
  e(4,b-155,w-5,18,skin,None)
  if style in [2,13,26]:e(-24,b-189,18,17,hair);line('#ec9e44',4,(-34,b-179),(-15,b-183))
  if style in [3,10,15,20,24]:
   poly(hair,(-w,b-148),(-w,b-177),(16,b-183),(8,b-168),(-20,b-151))
   e(-w,b-152,9,29,hair)
   e(-w+4,b-127,3,4,gold)
  if style in [13,24,26]:poly(hair,(-27,b-175),(30,b-174),(31,b-158),(12,b-158),(8,b-166),(4,b-158),(-27,b-158))
 if N in range(58,64):
  e(0,b-173,w+3,25,c)
  line(ink,5,(-w,b-166),(w+5,b-166))
  line(ink,2,(-w,b-161),(-28,b-119),(-10,b-109))
 if h in [1,7]:poly('#fada87',(-57,b-168),(0,b-208),(59,b-168));line('#b77e39',2,(0,b-203),(26,b-170))
 if h in [2,6] and not (h==6 and (N>=75 or act=='sleep')):
  col=gold if h==6 else '#204f4a'
  e(0,b-177,38,20,col);line(ink,8,(-35,b-171),(48,b-171));line(col,5,(-35,b-171),(48,b-171))
 for a in [-11*wide,18*wide]:
  if (t+phase*.23)%3<.13 or act in ['sleep','sad']:line(ink,3,(a-5,b-143),(a+5,b-143))
  else:
   eye=a+1.8*sin(z*.52);r=4+uid%3*.63
   if style in [3,2,15,18,20,26]:line(ink,2,(eye-6,b-149),(eye+5,b-149),(eye+8,b-152))
   e(eye,b-144,r,5.1+uid%4*.82,ink);e(eye+1,b-146,1.65,1.8,white,None)
  line(ink,2.4,(a-6,b-157+(3 if a<0 and mood<0 else 0)),(a+6,b-157+(3 if a>0 and mood<0 else 0)))
  if style in [4,11,16,23]:e(a,b-144,12,11,None)
  if style in [13,19,25]:
   for r in range(3):e(a*1.5+r*4-5,b-136+r%2*3,1,1,'#904e35',None)
  e(a*1.55,b-133,5,2.5,'#dc8059',None)
 if style in [8,12,17,21,27] and N not in (6,8,15):line(hair,5,(-9,b-126),(3,b-130),(17,b-126))
 if style in [8,17,27] and N not in (6,8,15):poly(hair,(-11,b-114),(7,b-103),(15,b-114))
 if style in [0,9,12]:line('#a96949',1.3,(-27,b-135),(-19,b-132))
 if h in [1,9]:line(hair,5,(-9,b-127),(3,b-130),(16,b-127))
 if act in ['talk','shock','gossip'] and sin(z*2)>-.4:e(4,b-120,6,5,ink)
 else:line(ink,2.5,(-4,b-122),(4,b-122+mood*4),(12,b-122))
 if label:sign(x,y+28,str(label if type(label)==str else name),max(73,len(name)*15+20),gold,17)
def crowd(num,x,y,w,cols,scale=.25,move=0,col=None):
 for j in range(num):
  q=j//cols;u=x+(j%cols+.5)*w/cols+move*(.9+.1*sin(j));v=y+q*scale*171+scale*6*sin(t*6+j)
  k=scale;h=col or colors[j%6]
  for a in [-1,1]:
   L(ink,17*k,u+a*12*k,v-56*k,u+a*(16+10*sin(t*8+j))*k,v)
   L(ink,13*k,u+a*19*k,v-96*k,u+a*32*k,v-64*k+sin(t*5+j)*k*16)
  R(u-25*k,v-110*k,50*k,61*k,h,ink,3,1)
  E(u,v-134*k,38*k,37*k,'#fac18a',ink,1)
  E(u,v-155*k,38*k,19*k,ink,None)
  for a in [-1,1]:E(u+a*13*k,v-131*k,4*k,5*k,ink,None)
def cash(x,y,k=1):
 for i in range(3):
  R(x-31*k+i*2,y-14*k-i*4,61*k,30*k,'#81c791',ink,2)
 E(x+4,y-8,10*k,10*k,'#ffeab1');T(x+4,y-7,'₫',12*k,ink,None)
def cow(x,y,k,walk):
 def e(a,b,w,h,c):E(x+a*k,y+b*k,w*k,h*k,c)
 c='#da8d42';m='#8d4829'
 L(ink,3,x-59*k,y-85*k,x-86*k,y-62*k,x-91*k,y-34*k+8*sin(t*4));e(-91,-34+8*sin(t*4),5,10,m)
 for a in [-49,-32,31,53]:
  f=a+walk*sin(t*9+a)*11
  for color,w in [(ink,14),(c,10)]:L(color,w*k,x+a*k,y-66*k,x+f*k,y-6*k)
  e(f,-5,8,5,ink)
 e(0,-77,74,45,c);e(-29,-90,22,18,m);e(20,-73,12,9,m)
 for a in [54,92]:
  P(white,x+(a-9)*k,y-113*k,x+(a-10)*k,y-142*k,x+(a+9)*k,y-113*k)
  e(a+(-10 if a==54 else 12),-106,16,8,c)
 e(74,-96,30,33,c);e(82,-76,26,15,'#ffc293')
 for a in (67,88):e(a,-102,3,5,ink);e(a+5,-78,2,2,ink)
 L(red,4,x+53*k,y-85*k,x+103*k,y-88*k)
def ease(a):a=max(0,min(1,a));return a*a*(3-2*a)
def go(a=0,b=1):return ease((p-a)/(b-a))
def box(x,y):
 R(x-39,y-35,78,70,'#dca05c');R(x-7,y-35,14,68,'#ffda96',None);L(ink,2,x-37,y-8,x+37,y-8)
def banana(x,y,k=1,dead=False):
 L('#685130',9*k,x,y,x+3*k,y-93*k)
 for i in [-2,-1,0,1,2]:
  a=x+i*36*k;v=y+(-158+abs(i)*27+sin(t*3+i)*4+(70 if dead else 0))*k
  P('#ae743b' if dead else ['#56982c','#87bc38'][i%2],x,y-80*k,a-22*k,v-10*k,a,v-18*k,a+18*k,v+7*k,x,y-71*k)
  L('#43682c',2,x,y-78*k,a,v)
def bus(x,y,k=1):
 R(x-122*k,y-101*k,244*k,94*k,'#f7b53f',ink,17)
 for j in range(5):R(x+(-111+j*46)*k,y-87*k,39*k,40*k,'#406079')
 R(x-121*k,y-36*k,241*k,10*k,red,None)
 for a in [-76,78]:E(x+a*k,y-12*k,k*18,k*18,ink);E(x+a*k,y-12*k,k*8,k*8,'#aaa7aa')
def bed(x,y,name):
 R(x-87,y-93,174,146,'#fcf4d9',ink,15)
 E(x,y-67,73,44,'#fefefe')
 person(name,x,y+65,.85,'sleep',-1)
 R(x-87,y-22,174,94,'#78bec6',ink,13)
 for j in range(4):L('#a3dddd',4,x-60+j*40,y-13,x-60+j*40,y+60)
def bike(x,y,k=1):
 for a in [-46,47]:E(x+a*k,y-20*k,k*23,k*23,ink);E(x+a*k,y-20*k,k*15,k*15,'#bdced0')
 L(ink,7*k,x+47*k,y-22*k,x+28*k,y-82*k,x+13*k,y-82*k)
 P(red,x-69*k,y-51*k,x-15*k,y-55*k,x+5*k,y-34*k,x+31*k,y-62*k,x+43*k,y-28*k,x-46*k,y-26*k)
 L(ink,8*k,x-65*k,y-54*k,x-14*k,y-54*k)
titles="""CẦN THƠ • 2020|CON BÒ CUỐI CÙNG
ĐỂ Ở LẠI
BÌNH DƯƠNG|LƯƠNG GẤP ĐÔI
GỬI VỀ ĐƯỢC|BAO NHIÊU?
CẢ XÓM IM LẶNG
200 NGƯỜI|CÙNG TUỔI 20
100 NGƯỜI Ở LẠI
100 NGƯỜI LÊN PHỐ
TẤM BẢNG ĐẦU CẦU
Ở LẠI LÀ THUA?
20 NĂM SAU…
2019 • RỜI QUÊ
2024 • RỜI QUÊ
DÒNG NGƯỜI CHẬM LẠI
4 GIỜ SÁNG|92 NGƯỜI • 12 PHÒNG
BÌNH DƯƠNG
13 TỈNH THÀNH
BA NGẢ MƯU SINH
NHÀ MÌNH
QUÁN CŨ • AO MỚI
NĂM THỨ 1
KHẢO SÁT MỨC SỐNG|2024
THU NHẬP MỖI THÁNG
CÒN MỘT KHOẢN…
CHI TIÊU MỖI THÁNG
TIỀN CÒN LẠI
HƠN 1,1 TRIỆU / THÁNG
NĂM THỨ 4
NĂM THỨ 7|AI GÃY TRƯỚC?
PHE Ở QUÊ
NƯỚC MẶN TRÀN VÀO
MẤT 800 TRIỆU
14 HỘ NUÔI TÔM
MẤT NGHỀ
ĐỒNG BẰNG SÔNG CỬU LONG
CÓ NGƯỜI ĐI LÀM XA
GIÀN GIÁO TẦNG 3
NĂM THỨ 7
ĐẢO CHIỀU
CỬA HÀNG THỨ HAI
MUA NHÀ?
CĂN HỘ TP.HCM
CĂN HỘ HÀ NỘI
KHẢO SÁT CÔNG NHÂN|2023
PHÒNG TRỌ
LÀM THÊM GIỜ
CHƯA THỂ MUA
NHÀ THUỘC SỞ HỮU RIÊNG
CĂN NHÀ CỦA SƠN
NĂM THỨ 10
3 NĂM THỬ ĐẤT
THỨ 19 SỐNG ĐƯỢC
NĂM THỨ 12|HẠNH HỌC QUAY VIDEO
MỘT NGÀY ĐƯỜNG
4 AO CŨ CỦA SƠN
NGƯỜI CÓ LÁ XANH
NĂM THỨ 12
HÀ NỘI • KẸT XE
TP.HCM • KẸT XE
HƠN 6 NGÀY TRÊN XE
BỤI MỊN HÀ NỘI
MỘT NGÀY BỤI CAO
CHỈ MỘT NGÀY
BỐ KIÊN ỐM
NĂM THỨ 17
NĂM THỨ 15
2021 • TRỞ VỀ QUÊ
RỜI TP.HCM
CHỈ LÀ ƯỚC TÍNH
19 NGƯỜI VỀ
6 THÁNG SAU
CUỘC GỌI CỦA TRANG
“ĐỂ TAO TRỪ”
HẸN NHAU NĂM 20
AI NGỦ NGON NHẤT?
BẢNG TỔNG KẾT
CHUYÊN KHẢO DI CƯ
THU NHẬP MỖI THÁNG
ĐI KIẾM ĐƯỢC NHIỀU HƠN
TIỀN GỬI VỀ
GẦN NỬA SỐ HỘ NHẬN TIỀN
5 TRIỆU MỘT NĂM
TÂY NGUYÊN
TIỀN Ở LẠI THÀNH PHỐ
ĐIỂM SỐNG CÒN
SAU 20 NĂM
GIÀU NHẤT
KHỎE NHẤT
NGỦ NGON NHẤT
MẶT SAU TẤM BẢNG CŨ
9 NGƯỜI VỀ HẲN
20 NĂM VẪN LÀM THUÊ
THẤP HƠN 34 ĐIỂM
ĐI HAY Ở
BÁM TRỤ HAY QUAY VỀ
5 ĐIỂM CỦA TRANG
GIỮ ĐƯỢC MỘT MẠNG NGƯỜI
HAI PHE HÒA NHAU
ÔNG TÁM • 80 TUỔI
CON ÔNG Ở BÌNH DƯƠNG
TẾT NĂM NGOÁI
BẠN CHỌN NGẢ NÀO?
TRỤ ĐƯỢC MẤY NĂM?
ĐỪNG LÀ NGƯỜI THỨ 10""".splitlines()
places={}
for m,ns in dict(yard=[1,2,4,5,19,48,49,88,99,101],city=[3,8,12,13,14,16,17,22,24,40,41,42,43,47,67,68,69,79,84,100],bridge=[9,10,11,21,28,29,38,39,50,57,66,70,71,74,75,76,85,86,89,90,94,95,98,102,103,104],night=[15,46],work=[18,37],shop=[53,54,87],pond=[30,31,32,33,34,51,52,55,56],river=[35,36],room=[44,45,64,65,80,81,82],road=[58,59,60],smog=[61,62,63],hospital=[72,73,96,97],office=[77],school=[6]).items():
 for n in ns:places[n]=m
scores={21:(74,31),28:(68,52),38:(41,69),39:(41,69),50:(45,71),57:(62,70),66:(68,67),85:(69,68),86:(69,68),94:(69,68),98:(69,69)}
pairs={23:('4,5','6,9'),25:('2,5','3,8'),26:('2','3,1'),27:('2','3,1'),78:('7,71','8,52'),83:('5,76','5,27')}
def original():
 n=N;g=go();s=sin(t*4);a=go(.18,.63);v=go(.55,.98)
 def A(name,x=270,y=665,k=1.35,act='idle',mood=0,f=1,tag=True):person(name,x,y,k,act,mood,f,tag)
 def note(txt,y=335,w=380):sign(265,y,txt,w,gold,25)
 def stalls(x,y,txt):
  R(x-92,y-110,184,114,'#fae1a1');R(x-29,y-74,58,78,wood)
  for j in range(8):R(x-100+j*25,y-131,25,47,red if j%2 else white,ink,9)
  sign(x,y-138,txt,155)
 def group(count=100):
  for j in [0,1]:
   x=12+j*264;crowd(count,x,444,241,10,.203,(1-2*j)*(1-g)*16,[green,blue][j]);sign(x+120,354,['Ở QUÊ','LÊN PHỐ'][j]+' • '+str(count),217,gold,19)
 if n==1:
  u=go(.49,.76);leave=go(.74,1)
  R(180,550,14,123,wood);E(188,556,12,6,'#efb762')
  A('Tám',96,646,1.18,'reach',-1,1,False)
  A('Mua',421+leave*147,643,1.1,'walk' if leave else 'pay',0,-1,False)
  xx=240+leave*150
  cow(xx,701,1.04,leave)
  L('#613431',3,xx+102,612,265+160*u+leave*88,632-58*u,183+198*u+leave*147,557)
  if p>.34:cash(375-u*218,534+18*sin(u*pi),.86)
  for i in range(6):L('#efd57a',3,xx-70-i*9,704+i%3*5,xx-55-i*9,697+i%3*5)
 elif n in (2,99,101):
  R(350,539,20,153,wood);L('#73422b',4,350,560,391,609,361,625,354,590)
  A('Tám',195+44*g,690,1.65,'walk' if n==2 and p<.7 else 'read' if n==101 else 'sad',-1,1,False)
  if n==101:cash(440-151*a,449+107*a,1.3);note('Gửi về 4 triệu',320)
  if n==99:L(ink,6,304,565,323,689)
  if n==2:
   for i in range(4):L('#8d5439',3,408+i*19,667+i*4,418+i*19,669+i*4)
   sign(269,300,'NHÀ ÔNG TÁM',193)
 elif n in (3,4,5,100):
  if n in (3,100):
   house(100,476,.82);A('Tám',99,665,1,'phone',-1);A('Con',369,666,1.3,'phone',-1,-1,'Con trai')
   cash(111,377);cash(344,363);cash(394,349-24*a)
   if n==100:note('Vẫn phải thuê nhà',270)
  else:
   for i in range(5):person('',61+98*i,494,.82,'talk' if n==4 and p<.3 else 'sad',-1,-1,False,i)
   A('Tám',222,730,1.62,'talk' if n==4 else 'idle',-1,1,False)
   if n==4:T(383,484,'?',81,gold)
 elif n in (6,7,8,74):
  if n==6:
   group();note('Cùng học hết lớp 12',804)
   for i in range(4):
    x=37+145*i;y=269+cos(t*4+i)*11
    P(ink,x-26,y,x,y-11,x+26,y,x,y+11);R(x-13,y+5,26,12,ink);L(gold,2,x+23,y,x+23,y+21)
  if n==74:
   crowd(174,23,404,485,15,.19,0);note('174 / 200 người',308)
  if n in (7,8):
   crowd(100,13,419,238,10,.205);A('Sơn' if n==7 else 'Kiên',373,708,1.22,'dig' if n==7 else 'carry',0,-1)
   if n==7:
    for j in range(4):P('#925537',268+j*51,552,291+j*51,552,310+j*51,604,278+j*51,604)
    note('Có đất • Chưa có nghề')
   else:box(339,611);note('Có nghề • 0 m² đất')
 elif n in [9,10,90,102,103,104]:
  if n in [9,90]:
   w=418*(abs(cos(pi*g)) if n==90 else 1);y=372+80*(1-a) if n==9 else 372
   for x in (129,403):R(x,y,14,281,wood)
   R(270-w/2,y-62,max(1,w),126,'#985635' if n==9 or p>.5 else '#704632',ink,5)
   if w>60:
    T(270,y-17,'SỬA XE • ĐẠT' if n==90 and p>.5 else 'AI ĐI THÌ ĐI',31,white,ink,w-15)
    T(270,y+23,'ĐẦU CẦU' if n==90 and p>.5 else 'AI Ở THÌ Ở',26,gold,ink,w-15)
   A('Đạt' if n==90 else 'Sơn',217,684,1.02,'wheel' if n==90 else 'reach',1,1,False)
   if n==90:bike(370,680)
   if n==9:
    L(ink,6,260,550,277,484+12*s);R(258,476+12*s,43,14,'#8692a1')
  else:
   house(75,473,.63);sign(101,331,'Ở LẠI',145);sign(416,331,'LÊN PHỐ',158)
   crowd(9,24,639,200,5,.36,75*g if n==104 else 0)
   if n==10:crowd(12,226,580,217,6,.37,80*g,blue)
   A('Bạn',297+75*g,693,1.35,'walk' if n==102 else 'talk',0,1 if p<.6 else -1,False)
   if n!=10:T(320,414,'?' if n!=104 else '10?',64,gold)
 elif n in scores or n in [11,29,76]:
  crowd(23,9,623,219,8,.26,0,green);crowd(23,290,623,219,8,.26,0,blue)
  for j in [0,1]:
   x=146+235*j;R(x-107,288,214,218,[green,blue][j],ink,16)
   T(x,336,['Ở QUÊ','LÊN PHỐ'][j],25)
   value=scores.get(n,('?','?'))[j]
   T(x,425,value,83+7*sin(a*pi),gold)
  if n in (39,86,94,98):note({39:'Chênh 28 điểm',98:'69 đều'}.get(n,'Chênh 1 điểm'),759,274)
  if n==98:
   for i in range(55):
    x=(i*71)%531;y=(i*47+350*g)%736;L(colors[i%6],4,x,y,x+4,y+8)
 elif n in pairs:
  for j in [0,1]:
   x=137+249*j;val=pairs[n][j]
   sign(x,302,(['TẠI CHỖ','DI CƯ'] if n>=78 else ['NÔNG THÔN','THÀNH THỊ'])[j],219)
   A(extra(201+j+2*(n//10)),x,671,1.11,'pay' if n==25 else 'read',1 if n!=25 else -1,1-2*j,False)
   for i in range(round(float(val.replace(',','.')))):
    cash(x+(1-2*j)*47,616-6*i+(-144 if n==25 else 139)*(1-a),.78)
   T(x,389,val+' triệu',34,gold,ink,225)
  if n==83:note('Tây Nguyên',782)
 elif n in [12,13,14,16,17,35,36,67,68,69,70,71]:
  txt={12:'6,4 triệu người',13:'4 triệu người',14:'Khoảng cách rộng hơn',16:'Di cư thuần 200‰',17:'Đến nhiều hơn đi',35:'Gần 1,7 triệu / 10 năm',36:'14% số hộ',67:'Khoảng 2,2 triệu người',68:'Khoảng 524.000 người',69:'Không thể đếm hết',70:'19 / 100 người',71:'9 ở lại • 10 lên phố'}[n]
  note(txt,309,413)
  if n==17:
   for i in range(13):house(59+i%5*101,455+i//5*86,.44)
  elif n==71:
   crowd(9,17,557,203,3,.4);crowd(10,243,582,218,5,.36,109*g,blue)
  elif n==70:crowd(81,12,463,250,9,.18);crowd(19,290,504,213,5,.27,-72*g,blue)
  else:
   direct=-1 if n>=67 else 1
   crowd(64 if n==12 else 40 if n==13 else 31,35,478,407,10,.32,direct*66*g)
   if n==36:house(146,610,1)
   bus(270+direct*(g-.5)*452,731,1.21)
 elif n==15:
  bus(115+99*a,424,.99)
  if p>.34:
   R(272,347,38,71,ink);person('Kiên',287+121*v,423+30*v,.41,'walk');boxx=323+121*v;R(boxx-12,408+30*v,24,36,wood)
  for j in range(12):
   x=19+j%4*124;y=461+j//4*105;R(x,y,120,101,'#e5b473');R(x+5,y+6,110,89,'#69463e')
   crowd(8 if j<8 else 7,x+9,y+52,101,4,.21,0)
 elif n in [18,19,20,40]:
  if n==18:
   for i in range(6):box(43+i%2*77,500-69*(i//2))
   stalls(268,470,'QUẦY HÀNG')
   for x in [387,493]:R(x,288,8,327,'#afa39a')
   for y in [319,409,499]:R(380,y,135,9,wood)
   A('Kiên',55+35*g,676,.89,'carry');box(109+35*g,620+10*s)
   A('Trang',268,672,.94,'pay',1);cash(314,578+12*s,.68)
   A('Đạt',430,675,.95,'wave');R(456,491+7*s,40,15,red)
  elif n==19:
   A('Hạnh',155,678,1.14,'carry',1)
   E(200,589,56,26,white);P(wood,141,590,261,590,235,626,165,626)
   for i in range(7):banana(326+i%3*57,576+i//3*67,.44)
  elif n==20:
   stalls(123,476,'QUÁN MẸ');R(41,378,164,max(2,103*(1-a)),'#57736b');A('Hạnh',116,670,1,'wave',1)
   E(382,667,116,52,'#71bcc0');A('Sơn',353,658,1.05,'dig')
   note('Vay 30 triệu',308,251)
   for j in range(3):L(gold,3,365+j*6,649,368+j*6,656)
  else:
   stalls(128,450,'CỬA HÀNG 2');A('Trang',119,666,1.02,'wave',1)
   crowd(12,261,433,238,4,.41);A('Kiên',369,699,.97,'talk',1,-1);sign(373,305,'12 nhân viên',205)
 else:later()
def render(lo,hi,preview=False):
 global N,p,t
 lengths=json.load(open('dodai.json'));start=0
 if preview:
  sheet=Image.new('RGB',(8*135,ceil((hi-lo+1)/8)*240))
 else:
  cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','15','-i','-','-vf','fps=30,format=yuv420p','-threads','7','-c:v','libx264','-preset','ultrafast','-crf','17','-an',f'../work/v4-{lo}.mp4']
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for N in range(1,105):
  end=start+lengths[f'c{N:03}']
  if lo<=N<=hi:
   bg=background(places.get(N,'field'))
   for frame in ([round((start+.69*(end-start))*15)] if preview else range(round(start*15),round(end*15))):
    t=frame/15;p=max(0,(t-start)/(end-start));canvas(bg.copy());scene()
    if N in [1,31,32,37,41,49,52,53,54,56,64,65,72,73,89,90,97,99,101]:
     cx,cy,zoom={1:(248,583,.19),4:(220,513,.31),20:(370,600,.24),31:(165,534,.15),53:(201,560,.24),54:(253,567,.24),65:(148,482,.13),73:(137,511,.29),89:(253,608,.19),99:(210,511,.28)}.get(N,(270,502,.1))
     u=zoom*go(.28,.91)
     canvas(I.crop(xy(cx*u,cy*u,540-(540-cx)*u,960-(960-cy)*u)).resize(I.size,Image.Resampling.BILINEAR))
    lines=titles[N-1].split('|')
    for i,l in enumerate(lines):T(263,146+i*50+(2-len(lines))*23,l,42 if i==len(lines)-1 else 32,gold if i==len(lines)-1 else white,ink,466,4)
    if preview:sheet.paste(I.resize((135,240)),((N-lo)%8*135,(N-lo)//8*240))
    else:proc.stdin.write(I.tobytes())
   if not preview:print(N,flush=True)
  start=end
 if preview:sheet.save(f'../work/p{lo}.jpg',quality=91)
 else:proc.stdin.close();assert proc.wait()==0
def later():
 n=N;g=go();a=go(.08,.53);v=go(.54,.94);s=sin(t*5)
 def A(name,x=270,y=665,k=1.35,act='idle',mood=0,f=1,tag=True):person(name,x,y,k,act,mood,f,tag)
 def note(txt,y=326,w=394):sign(265,y,txt,w,gold,25)
 def paper(x,y,txt):
  R(x-83,y-97,166,194,white)
  T(x,y-61,txt,23,ink,None,150)
  for j in range(5):L('#9c9989',3,x-59,y-32+19*j,x+53-j%2*18,y-32+19*j)
  E(x+39,y+63,17,17,None,red,3)
 def pond(x,y,k,dead):
  E(x,y,113*k,56*k,'#9b633f');E(x,y,105*k,48*k,'#869984' if dead else '#4ababd')
  for i in range(5):
   u=x+(-61+i*30)*k;w=y+(10*(-1)**i+sin(t*3+i)*4)*k
   E(u,w,12*k,6*k,white if dead else '#f09156',ink,1)
   P(white,u-7*k,w,u-18*k,w-7*k,u-18*k,w+5*k,l=1)
   if dead:L(ink,1,u+3,w-3,u+8,w+2);L(ink,1,u+8,w-3,u+3,w+2)
 def clock(x,y):
  E(x,y,63,63,white);L(ink,5,x,y,x+34*sin(g*6),y-34*cos(g*6));L(red,3,x,y,x+49*sin(g*25),y-49*cos(g*25))
  for j in range(12):E(x+54*sin(j*pi/6),y+54*cos(j*pi/6),2,2,ink)
 if n in [22,44,77]:
  A(extra(n+7),135,684,1.31,'read',0,1,False);paper(341,536+7*s,'MỨC SỐNG' if n==22 else 'LAO ĐỘNG' if n==44 else 'DI CƯ')
  note({22:'Cục Thống kê',44:'Viện Công nhân và Công đoàn',77:'Cục Thống kê • UNFPA'}[n],318,449)
  E(313+45*g,505+56*g,37,37,None,blue,7);L(ink,11,338+45*g,533+56*g,381+45*g,575+56*g)
 elif n in [24,79,84]:
  A('Kiên',155,679,1.46,'pay',1 if n==79 else -1)
  for j in range(4):cash(222+167*(v if n!=79 else 0),569-j*16-90*(v if n!=79 else 0))
  if n!=79:
   house(396,457,.6)
   sign(390,511,'Tiền nhà',148);sign(390,566,'Ăn uống',148);sign(390,621,'Đi lại',148)
  else:note('8,52 triệu / tháng')
 elif n in [30,31,32,33,34,49,55]:
  if n!=49:
   for i in range(3 if n==31 else 4):
    x=125+i%2*276;y=470+i//2*121
    pond(x,y,.98,n!=30 and (n!=31 or p>.16+i*.2))
    if n==55:banana(x,y,.6+.37*a)
  if n==31:
   for i in range(8):
    x=35+66*i;y=408+min(1,p*2)*221+6*sin(i+t*5)
    L('#ddfff9',4,x-24,y,x,y-4,x+19,y+2)
   note('3 ao tôm • Ngày '+str(min(4,int(p*4)+1)))
  if n in [33,34]:
   crowd(14,17,663,484,7,.46)
   if n==34:note('14 hộ • Không còn việc')
  else:
   A('Sơn',203 if n!=49 else 118,732,1.19,'dig' if n==30 else 'wave' if n==55 else 'sad',1 if n==55 else -1)
   if n in (32,49):paper(381,616,'NỢ 600 TRIỆU');cash(374,664+90*g)
 elif n==37:
  if p<.61:
   for x in [48,244,424]:R(x,258,10,482,'#b9b8ad')
   for j in range(3):
    y=394+j*137;R(25,y,307,13,wood);L(ink,4,51,y,246,y+136);L(ink,4,246,y,51,y+136)
    T(87,y-30,3-j,26)
   u=go(.13,.56);A('Đạt',266+138*u,391+343*u,.86,'fall' if u else 'walk',-1,1,False)
   if u>.9:T(398,516,'!',65,gold)
  else:
   R(0,242,540,720,'#c9dcd5',None);bed(144,551,'Đạt');paper(381,547,'THÔI VIỆC');cash(377,617)
   note('Gãy 2 đốt sống • 40 triệu',345,429)
 elif n in [41,42,43,47,48]:
  if n!=48:
   R(123,262,290,209,'#f8deac')
   for i in range(12):
    x=145+i%4*65;y=323+i//4*47
    R(x,y,47,37,'#517e91');L(white,2,x+23,y,x+23,y+36);R(x-4,y+28,54,9,'#f79d63')
   R(229,416,79,55,'#344667');L(white,2,268,417,268,470)
  A('Trang',119,708,1.09,'read' if n!=47 else 'sad',-1)
  A('Kiên',411,708,1.09,'read' if n!=47 else 'sad',-1,-1)
  if n in [42,43,48]:note({42:'89 triệu / m²',43:'80 triệu / m²',48:'89,7% số hộ'}[n],293)
  if n==43:sign(266,774,'Cả hai tăng trên 30%',216)
  if n in [41,47]:T(265,517,'?' if n==41 else '×',113,gold if n==41 else red)
  if n==48:house(262,637,.46)
  else:
   for i in range(3):cash(199+27*i,642-10*i-32*a,.72)
 elif n==45:
  bed(373,521,'Con');A('Kiên',107,685,1.17,'pay',-1);cash(166+169*a,570-103*a)
  note('21,1 m²');note('Tiền thuê > 23% lương',777)
 elif n==46:
  clock(261,334)
  for i in range(3):
   A(['Con','Kiên','Trang'][i],98+170*i,658,1.06,'wrap',-1,1,False)
   box(121+165*i,591+9*sin(t*5+i))
  R(0,632,540,29,wood);note('Hơn 11% không đủ sống',726);note('Hơn 53% làm thêm',783)
 elif n in [51,52]:
  for j in range(19):
   x=55+j%5*103;y=429+j//5*104
   E(x,y,44,16,wood);banana(x,y,.47 if j<18 else .46+.44*a,j<18 and (n==52 or p>(j+1)/23))
  A('Sơn',453,735,.89,'dig' if n==51 else 'wave',1 if n==52 else -1,-1,False)
  note('18 thứ chết' if n==51 else 'Chuối nước mặn',270)
 elif n in [53,54,56]:
  if n==56:banana(51,501,1.15);banana(461,524,1.3)
  if n==56:A('Sơn',104+34*a,668,1.18,'reach',1)
  A('Hạnh',338,662,1.36,'wrap' if n!=56 else 'reach',-1 if n==54 else 1,-1)
  if n!=56:
   R(34,612,465,32,wood);R(45,644,19,118,wood);R(450,644,19,118,wood)
   if n==53:
    L(ink,6,106,502,53,743,106,502,168,742);R(58,387,99,156,ink,ink,12);R(65,394,85,139,'#ffdd9a')
    person('Hạnh',107,512,.49,'wrap',1,-1);E(107,521,7,7,red)
    note('Tháng 4 • '+format(round(a*90)*1000,',').replace(',','.')+' lượt xem',315)
   else:note('Lá ngoài chợ héo dần',324)
  x=231+(g*46 if n==56 else 0);y=575+6*s
  P('#987137' if n==54 and p>.44 else '#4b9d42',x-92,y+23,x-61,y-27,x+56,y-25,x+93,y+8,x+22,y+28)
  L('#d8de68',3,x-84,y+21,x+80,y+6)
  if n==53:
   R(210,y-23,134,42,'#3f8446',ink,17)
   for j in range(1+int(5*g)):L(white,3,223+j*21,y-22,223+j*21,y+19)
 elif n in range(58,64):
  for row in range(3):
   for j in range(4):
    x=48+j*139+g*20-row*12;y=517+row*114
    person('Kiên' if row==1 and j==1 else extra(row*4+j),x,y-13,.69,'carry',-1,1,False,row+j)
    bike(x+13,y,.92)
  if n<61:clock(104,294);sign(347,296,'127 giờ / năm' if n==59 else '148 giờ / năm',245,gold,24)
  else:
   for j in range(135):E((j*49+54*t)%540,242+(j*37)%548,2+j%4,2+j%4,'#837b74',None)
   note(['Khoảng 40 µg/m³','79,4 µg/m³','Không phải trung bình năm'][n-61],310,438)
   if n==62:note('Gần 16 lần mức WHO',814)
 elif n in [64,65]:
  if n==65 and p<.61:
   A('Kiên',259,625,1.39,'phone',-1,1,False)
   crowd(4,21,660,500,4,.54);R(37,600,462,53,wood);note('Nhận tin giữa cuộc họp')
  else:
   if n==64:bed(126,545,'Bố');note('Chỉ được 2 ngày')
   else:
    R(44,370,177,182,ink);R(53,379,159,164,'#ded4ae');person('Bố',135,535,.73)
    R(9,534,281,107,wood);R(104,511,62,37,red)
    for i in range(3):L('#c68536',3,120+14*i,472,120+14*i,524)
    note('Về đến nhà đã liệm xong',304,422)
   A('Kiên',343+122*v if n==64 else 365,697,1.24,'walk' if v and n==64 else 'sad',-1,1 if v and n==64 else -1)
   if n==64 and v:R(362+122*v,612,61,78,wood)
 elif n in [72,73,96,97]:
  bed(397,521,'Vợ');sign(395,635,'Vợ Sơn',138)
  A('Trang',116,669,1.25,'phone',1 if n==97 else -1)
  if n==72 and p<.42:
   R(280,353,239,312,'#b5ddd9',None);A('Y tá',395,628,1.17,'phone',0,-1)
  if n in (72,97):A('Sơn',258,732,1,'reach' if n==97 else 'sad',0,1)
  if n==73:T(184,498,'…',40,gold)
  if n!=73:note('Trả lại 5 điểm' if n==97 else 'Trang  −5 điểm',288+24*a)
  if n==97:T(406,392,'♥',49,red)
 elif n==75:
  for j,name in enumerate(['Hạnh','Đạt','Trang']):
   x=102+j*166;person(name,x,675,1.04,'sleep');T(x,415+8*s,'?',54,gold)
 elif n in [80,81,82]:
  A(extra(111),112,664,1.09,'pay',0,1,False);A(extra(123),412,662,1.07,'read',0,-1,False)
  x=164+188*g;R(x-46,530,92,62,white);L(wood,2,x-45,531,x,563,x+45,531);cash(x,513-30*sin(pi*g),.8)
  note({80:'58% số hộ nhận được',81:'Dưới 5 triệu / năm',82:'Bằng 2 ngày lương'}[n])
  if n==82:sign(265,400,'Ngày 1  +  Ngày 2',244)
 elif n==87:
  for x in [112,395]:
   R(x-98,363,196,158,'#fed584');R(x-58,417,116,104,'#547790');sign(x,347,'CỬA HÀNG '+str(1+int(x>200)),181)
  A('Trang',263,714,1.44,'wave',1)
  for j in range(9):cash(113+j%3*151,682-j//3*23-16*a,.75)
 elif n==88:
  A('Lài',115+235*g,692,1.38,'walk',1)
  x=115+235*g;L(wood,7,x-109,528,x+114,528)
  for u in [x-104,x+106]:
   L(ink,2,u,528,u-44,624,u+44,624,u,528);E(u,624,47,20,'#649631');P(wood,u-52,623,u+51,623,u+32,660,u-32,660)
  note('20 năm • 0 ngày nằm viện',294,434)
 elif n==89:
  R(62,290,410,179,'#ffdc92');R(105,344,325,126,'#693f36');sign(264,314,'SỬA XE • ĐẠT',307,gold,31)
  A('Đạt',151+32*a,682,1.34,'wheel',1,1,False);bike(366,664,1.54)
  L(ink,10,220,582,296,620+15*s);L('#bdc5c6',6,220,582,296,620+15*s);E(296,620+15*s,12,12,None,ink,4)
 elif n in [91,92,93,95]:
  for j in range(9):
   x=86+j%3*168+21*g;y=444+j//3*150
   person(extra(20+j),x,y,.73,'carry' if n==92 else ['sad','hip','fold','look'][j%4],-1,1 if j%3<2 else -1,False,j)
   if n==92:box(x+34,y-34+6*s)
  note({91:'Mất đất • Chưa có nghề',92:'Trung bình 34 điểm',93:'68 − 34 = 34 điểm',95:'Chênh 34 điểm'}[n],264)
 else:raise ValueError(n)
cast.update({'Áo xanh':('#548798',8),'Áo đỏ':('#ce5342',3),'Áo vàng':('#eba43b',8),'Áo tím':('#646293',4),'Khách':('#357569',8)})
vill=['Sơn','Hạnh','Lài','Áo vàng','Áo đỏ','Khách','Áo tím','Áo xanh']
town=['Kiên','Trang','Đạt','Áo đỏ','Áo xanh','Áo vàng','Áo tím','Khách']
def title(txt):titles[N-1]=txt
def bag(x,y,k,c):
 R(x-10*k,y-46*k,20*k,23*k,None,ink,4,3)
 R(x-21*k,y-36*k,42*k,44*k,c,ink,6)
 for a in [-12,12]:L(white,2*k,x+a*k,y-31*k,x+a*k,y+3*k)
 R(x-7*k,y-21*k,14*k,8*k,gold,ink,1,1)
def rider(i):
 if N in (12,13,14,16,35,36,67,68,69):return extra(({12:31,13:38,14:45,16:52,35:59,36:66,67:73,68:80,69:87}[N])+i)
 if N in (70,71):return extra(110+i+(10 if N==71 else 0))
 return town[i] if i<3 else extra(4+i)
def traveller(i,x,y,k,f=1,walk=True):
 z=t*5+i;step=sin(z*1.7) if walk else 0
 E(x-31*f*k,y-88*k,20*k,36*k,'#5c3e35')
 person(rider(i),x,y,k,'walk' if walk else 'idle',0,f,False,i)
 bag(x+f*(35-step*19)*k,y-(19+abs(step)*5)*k,k,[wood,blue,green,red][i%4])
def path():
 P('#dda86b',-5,479,550,479,552,827,-5,827,b='#996442')
 for i in range(31):
  x=i*73%530;y=498+i*53%305;E(x,y,4+i%6,2,'#ba824e',None)
def march(direction=1,count=7):
 for j in range(count):
  row=j//4;i=j%4
  u=(p-.04*i)*214
  x=44+137*i+direction*(u-90)+row*49
  traveller(j,x,581+row*182+sin(j*9)*9,.95+row*.23,direction)
def schoolyard():
 path()
 if N==6:
  sign(270,308,'TRƯỜNG THPT',252,white,25)
  for i,(x,y) in enumerate([(65,572),(201,556),(330,558),(471,568),(111,758),(263,775),(421,755)]):
   person((town[:3]+vill)[i],x,y,1.05 if i<4 else 1.28,'wave' if p>.36+.04*i else 'talk',1,1 if x<275 else -1,False,i)
   if p>.45:
    xx=x+(-1 if x<275 else 1)*45
    R(xx-26,y-117,52,72,white);T(xx,y-102,'12',16,ink,None);L(wood,2,xx-18,y-85,xx+17,y-85);E(xx+8,y-62,7,7,red)
 elif N==7:
  house(128,450,.95)
  for i in range(7):
   x=230+i*42;P('#885132',x,439,x+26,439,x+80,567,x+34,567)
   for j in range(4):
    u=x+13+11*j;v=451+j*29;L(green,6,u-7,v-9,u,v,u+7,v-11)
  for x in (22,515):R(x,414,10,207,wood)
  L('#f3da93',3,27,459,511,459)
  for j,(x,y) in enumerate([(72,626),(242,608),(433,626),(157,785),(361,786)]):
   person(['Tám','Áo đỏ','Hạnh','Sơn','Lài'][j],x,y,1.07 if j<3 else 1.26,'reach' if j==0 else 'sad' if j==3 and p>.62 else 'idle',-1 if p>.62 else 0,1 if j%2==0 else -1,False,j)
  sign(292,301,'ĐẤT CHA MẸ',225,gold)
  if p>.58:sign(271,834,'Chưa có nghề',212)
 else:
  sign(272,312,'Có nghề  •  0 m² đất',319,gold,24)
  march()
def board():
 path()
 for j in range(2):
  x=144+248*j;f=1-2*j
  sc=scores.get(N,('?','?'));val=sc[j]
  win=0 if type(val)==str else (1 if val>=sc[1-j] else -1)
  R(x-113,254,226,192,[green,blue][j],ink,14)
  T(x,292,['Ở QUÊ','LÊN PHỐ'][j],25)
  T(x,372,val,76+9*sin(pi*go(.07+.13*j,.53+.12*j)),gold)
  for i in range(2):
   person(((vill if not j else town)[1+i] if i==0 and N in [11,21,66,98] else extra(10*N+2*j+i)),x-60+i*115,628,.93,'wave' if win==1 and p>.32 else 'sad' if win<0 and p>.36 else 'idle',win,f,False,i+j*2)
  person(((vill if not j else town)[0] if N in [11,21,29,38,50,66,85,98] else extra(10*N+4+j)),x,789,1.27,'wave' if win==1 and p>.48 else 'talk' if not win else 'sad' if p>.42 else 'idle',win,f,False,j)
 if N in [39,86,94,98]:sign(269,837,{39:'Chênh 28 điểm',98:'69 đều'}.get(N,'Chênh 1 điểm'),260,gold)
 if N==98:
  for i in range(56):
   x=i*71%535;y=(i*93+610*p)%838;L(colors[i%6],4,x,y,x+4,y+9)
def crossing():
 path()
 house(102,445,.83)
 for j in range(3):
  x=313+j*76;R(x,337-j*31,69,140+j*31,'#879aac')
  for i in range(3+j):
   for u in [9,38]:R(x+u,351-j*31+i*28,19,15,'#ccedee')
 for x in range(190,550,56):
  R(x,456,9,115,wood);R(x,574,56,227,'#cb8e55',wood)
 L(wood,9,185,488,544,488)
 for j in range(2):person(vill[j],62+87*j,616+141*j,1.03+.14*j,'wave' if p<.48 else 'idle',-1,1,False,j)
 if N==10:
  for j in range(5):
   x=236+j%3*121+175*p-36*(j//3);traveller(j,x,602+j//3*155,1+.15*(j//3))
  sign(113,292,'Ở LẠI',154);sign(397,263,'LÊN PHỐ',184)
 else:
  for j in range(2):traveller(j,398+56*j,598+141*j,1.04+.11*j,1,False)
  person(extra(51),277+25*sin(p*pi),737,1.29,'walk' if N==102 else 'talk',0,1 if p<.57 else -1)
  T(277,408,'10?' if N==104 else '?',65,gold)
def coach():
 R(-41,268,574,328,'#ffa832',ink,33)
 R(-15,305,544,156,'#253653')
 for j in range(3):
  x=-54+j*115;R(x,314,108,131,'#699eb9',ink,9)
  P('#96c4d6',x+9,331,x+34,331,x+97,412,x+97,436,x+84,436,b=None)
 R(-5,492,534,26,'#cc4833',None)
 R(308,306,145,286,'#253451',ink,7)
 for i in range(3):R(310,516+26*i,140,23,'#86919c',ink)
 for x in [92,477]:
  E(x,585,45,45,ink);E(x,585,26,26,'#b9bbc0');E(x,585,12,12,'#535d74')
 sign(143,386,'BÌNH DƯƠNG',239,white,24)
 for j in reversed(range(6)):
  u=(p/.51)*3.8+1.6-j
  if u<0:continue
  down=ease(u/1.3);walk=max(0,u-1)
  x=390-65*down-walk*112;y=502+151*down+walk*33
  traveller(j,x,y,.91+.23*down+.035*walk,-1)
 R(444,309,10,243,wood)
def room():
 R(-3,223,547,742,'#e5c698',None)
 R(0,484,546,496,'#94715a',None)
 for y in range(484,942,43):L('#735440',2,0,y,540,y)
 R(43,268,181,171,'#37415e',ink,5)
 for x in range(59,218,32):L('#d8cbb2',4,x,268,x,438)
 L(ink,3,241,287,532,315)
 for j in range(4):
  x=267+j*68;y=288+j*7
  P(colors[j],x,y,x+16,y+5,x+31,y,x+48,y+21,x+35,y+32,x+31,y+23,x+32,y+73,x,y+72,x,y+22,x-6,y+30,x-17,y+17)
 R(24,526,491,297,'#f5ce80',wood,6)
 for x in range(36,515,13):L('#d5a34f',2,x,538,x,813)
 for j in range(8):
  x=[55,181,327,461,84,223,340,474][j];y=[560,607,552,585,746,779,712,786][j]
  k=.97 if j<4 else 1.09;f=1 if x<270 else -1
  if j in [0,2,4,5,6]:
   R(x-60,y-36,121,46,white,ink,16)
   person(rider(j),x,y+48,k,'sit',-1,f,False,j)
   for q in [-1,1]:
    L(ink,25,x+q*16,y-18,x+q*39,y-6,x-q*8,y+6)
    L('#3d475a',18,x+q*16,y-18,x+q*39,y-6,x-q*8,y+6)
   R(x-53,y+10,109,41,['#8ec7be','#eb8661'][j%2],ink,12)
   L(white,4,x-48,y+24,x+47,y+24)
  else:
   person(rider(j),x,y,k,'sad' if j==1 else 'talk',-1,f,False,j)
   bag(x+32*f,y-17,1,colors[j%6])
 sign(270,858,'Một phòng trọ • 8 người',339,white,21)
def street():
 txt={12:'6,4 triệu người',13:'4 triệu người',14:'Khoảng cách rộng hơn',16:'Di cư thuần 200‰',35:'Gần 1,7 triệu / 10 năm',36:'14% số hộ',67:'Khoảng 2,2 triệu người',68:'Khoảng 524.000 người',69:'Không thể đếm hết',70:'19 / 100 người',71:'9 ở lại • 10 lên phố',74:'174 / 200 người'}.get(N)
 path()
 if N in (12,13,14,35,36,70,71,74):house(114,453,.93)
 if N in (36,71,74):
  for i in range(2):person(vill[i],64+92*i,599+i*166,1.06+i*.14,'wave',1)
  for j in range(4):traveller(j,278+(j%2)*131+(p if N==71 else 1-p)*114,610+j//2*157,1+j//2*.19,1 if N==71 else -1)
 else:march(-1 if N>=67 else 1,5 if N in (13,14) else 7)
 sign(270,281,txt,409,gold,25)
def store_inside(hanh=False):
 R(-3,215,546,748,'#ffe2af' if hanh else '#dce9de',None)
 R(0,541,540,425,'#c68959' if hanh else '#a5b4aa',None)
 for x in range(-500,1100,100):L('#84665a',1,270+(x-270)*.34,541,x,960)
 for y in (586,642,715,812,936):L('#84665a',1,0,y,540,y)
 for x in [14,275]:
  R(x,320,249,240,'#894d30' if hanh else '#48616b')
  for i in range(3):
   y=389+i*76
   for j in range(6):
    u=x+11+j*38;h=32+(i*7+j*13)%23
    R(u+6,y-h-9,16,16,gold);R(u,y-h,29,h,colors[(j+i*2)%6],ink,5)
    R(u+2,y-h*.71,25,14,white,None);E(u+14,y-h*.71+7,5,5,colors[i],None)
   R(x,y,250,9,'#dcad74' if hanh else white)
 for x in [56,479]:
  L(ink,3,x,219,x,277);E(x,281,16,15,'#fff2ac');P('#357976',x-28,279,x-14,257,x+14,257,x+28,279)
 sign(269,268,'QUÁN CỦA MẸ' if hanh else 'CỬA HÀNG 2' if N==40 else 'CỬA HÀNG TRANG' if N==87 else 'QUẦY THU NGÂN',325,gold,28)
 u=go(.005,.13) if hanh else 1
 person('Hạnh' if hanh else 'Trang',173,672,1.49,'wave' if u<.85 else 'pay',1)
 R(4,602,529,190,'#9e5339' if hanh else '#24675f',ink,6)
 for x in range(12,530,31):L('#763f2e' if hanh else '#194942',2,x,630,x,785)
 R(1,590,538,39,'#eeb972',ink,7)
 if hanh:
  for i in range(3):
   x=39+i*36
   R(x-16,541,35,50,'#e6c691');R(x-17,537,37,11,red)
   for j in range(6):E(x-8+8*(j%3),569+j//3*10,4,4,white,None)
  for i in range(5):
   x=151+i*20;R(x,553+5*(i%2),20,38,'#549545',ink,6);L(white,2,x,571,x+19,571)
  P(wood,138,577,261,577,252,602,150,602)
  if u<1:
   for i in range(9):R(0,224+i*43-390*u,540,43,'#8eaa9c','#486966',0)
  if u<1:L(ink,5,0,611-390*u,540,611-390*u)
 else:
  R(24,499,113,89,'#42465a');R(31,507,98,54,'#a4e3c1');T(80,536,'₫',22,ink,None);R(15,575,130,20,'#858da1')
  for i in range(3):
   R(169+i*34,549-i*7,33,41+7*i,colors[i]);R(172+i*34,561,27,12,white,None)
 q=go(.1,.24) if hanh else go(0,.21)
 person(extra({18:27,20:15,40:33,87:41}[N]),570-167*q,814,1.43,'walk' if q<.94 else 'pay',1,-1)
 if q>.76:
  f=go(.21,.325) if hanh else go(.19,.33) if N==18 else go(.17,.75)
  cash(329-88*f,653-117*f,.91)
  R(274,629,50,61,'#e5ae60');L(ink,4,281,632,284,610,311,610,317,632)
 if N==87:
  for i in range(6):cash(71+i%3*82,749-42*(i//3)-16*go(),1.12)
def pond_dig():
 house(108,449,.83)
 banana(452,458,1.2);banana(384,465,.95)
 E(268,656,296,146,'#955639','#573826',4)
 E(268,651,270,120,'#6d412e')
 E(279,698,235,69,'#4fabad','#5f392a')
 for i in range(15):
  x=116+i*89%298;y=661+i*17%87;L('#a8e2cd',2,x+4*sin(t*3+i),y,x+36,y)
 for i in range(21):
  x=14+i*19;y=778+28*sin(i*.18);E(x,y,31,16,'#b77842','#764828')
 for i in range(16):E(315+i*11,780-59*sin(pi*i/16),26,22,'#b27840','#845531')
 u=go(.31,.54)
 person('Sơn',118+49*u,795,1.55,'dig' if u>.44 else 'read',-1)
 if p<.57:
  R(293,353,193,217,white);T(389,396,'GIẤY VAY',25,ink,None);T(389,450,'30 TRIỆU',32,red,None)
  L(ink,2,321,488,456,488);E(442,523,21,21,None,red,4)
  cash(348-166*go(.32,.52),547+120*go(.32,.52),1.35)
 if u>.44:
  lift=(sin(t*7)+1)/2
  xx=264+45*lift;yy=789-94*lift
  L(ink,10,177,617,xx,yy);L('#c89355',5,177,617,xx,yy)
  P('#a1b4b8',xx-16,yy-12,xx+13,yy-24,xx+31,yy+1,xx+9,yy+14)
  E(188,640,10,10,'#eaab74');E(246,617+(yy-617)*69/(xx-177),10,10,'#eaab74')
  for j in range(12):
   f=((p-.46)*5+j*.026)%1
   E(xx+12+118*f,yy-100*sin(f*pi)+(736-yy)*f+j%3*4,4+j%4,5,'#96512b','#64311e',1)
  for j in [-1,1]:
   x=173+22*j;R(x-19,777,39,17,'#eab543',ink,6)
   for i in range(4):E(x-12+8*i,783,2,2,ink,None)
 if p>.755:
  R(248,305,279,188,'#ffebbd',ink,19,4)
  R(277,362,220,75,'#dda53c',ink,27,4)
  R(365,340,118,91,'#fee270',ink,24,4)
  for i in range(4):
   for j in range(3):E(386+i*24,357+j*26,6,6,'#a16a32')
  for x in (316,371,459):
   L(red,8,x,416,x+8,439);L(ink,2,x+1,427,x+10,424)
  T(389,466,'Vá 3 chỗ',24,ink,None)
  L(ink,3,456,493,204,790)
def working():
 if N==18 and p<.33:
  title('KIÊN • KHO HÀNG')
  R(0,224,540,680,'#939faa',None)
  for row in range(3):
   for j in range(6):box(43+j*91,323+row*105)
   R(0,359+row*105,540,12,'#d37636')
  person('Kiên',109+775*p,797,1.63,'carry')
  box(159+775*p,667+14*sin(t*5))
 elif N==18 and p>.66:
  title('ĐẠT • CÔNG TRÌNH')
  for x in (39,351,494):R(x,251,14,572,'#bbb9a9')
  for y in range(304,807,148):
   L(ink,4,42,y,351,y+148);R(0,y,540,16,wood)
  person('Đạt',194,748,1.65,'reach',1)
  for i in range(4):
   for j in range(3):R(327+j*70-i%2*32,712-i*38,69,36,'#c8603a')
  R(274+49*go(.66,.98),574-24*sin(pi*go(.66,.98)),71,35,'#ce6441')
 elif N==40 and p>.45:
  title('KIÊN QUẢN 12 NGƯỜI')
  for i in range(6):box(53+i*87,377)
  for j in range(4):
   person(extra(80+j),62+j*137,600,1.03,'read',0,-1 if j>1 else 1,False,j)
  person('Kiên',259,822,1.51,'talk',1)
  R(146,662,91,123,white);T(191,695,'12',27,ink,None)
  for j in range(3):L(ink,2,158,726+j*16,224,726+j*16)
 else:
  if N==18:title('TRANG • BÁN THUÊ')
  if N==40:title('TRANG • CỬA HÀNG THỨ 2')
  store_inside()
places.update({3:'field',4:'field',5:'field'})
def village():
 if N==3 and t>=6.86:
  title('CON ÔNG Ở BÌNH DƯƠNG' if t<7.94 else 'LƯƠNG GẤP ĐÔI')
  R(0,388,540,441,'#cda580',None)
  for x in [345,407,470]:
   R(x,246,30,163,'#9c6351')
   for j in range(3):R(x,248+j*27,30,12,white)
  for x in [0,180,360]:
   P('#7891a0',x,370,x+177,292,x+177,490,x,490)
   for j in range(4):R(x+10+j*42,390,33,58,'#bae4ed')
  R(0,491,540,31,'#365262')
  sign(263,284,'BÌNH DƯƠNG',238,white,25)
  person('Con',272,772,1.61,'read',0,-1)
  cash(223,636,1.02)
  if t>=7.94:
   cash(256,611-17*go(.735,.9),1.02)
   T(403,571,'×2',57,gold)
  return
 title({3:'CẢ XÓM BẢO ÔNG ĐIÊN',4:'GỬI VỀ ĐƯỢC|BAO NHIÊU?',5:'CẢ XÓM IM LẶNG'}[N])
 P('#dda365',244,393,298,393,688,964,-126,964,b='#c2864d')
 for i in range(32):
  y=449+i*53%498;x=273+(i*71%159-80)*(y-380)/150
  E(x,y,5+i%8,2,'#c28952',None)
 house(264,409,.71);tree(173,405,.91);tree(362,412,.97)
 for side in [-1,1]:
  house(270+side*223,495,1.29)
  for i in range(2):
   y=494+i*31;L('#764929',7,270+side*118,y-39,270+side*278,y+68)
  for i in range(7):
   x=270+side*(121+i*24);y=411+i*16
   R(x,y,9,108,'#efbc74',wood)
  banana(270+side*266,487,.99)
 for i,(name,x,y,k) in enumerate([('Áo đỏ',159,608,.99),('Áo xanh',365,601,.98),('Lài',70,723,1.18),('Khách',458,713,1.21)]):
  f=1 if x<270 else -1
  act=['look','gossip','gossip','fold'][i] if N==3 else ['hip','fold','look','idle'][i] if N==4 and p<.4+i*.12 else ['sad','fold','look','sad'][i]
  person(['Áo đỏ','Áo xanh',extra(12),'Khách'][i],x,y,k,act,-1,f,False,i)
  if N==3 and i in [1,2]:
   for j in range(3):
    z=sin(t*15+i)*3;u=x+f*(50*k+j*7);v=y-k*(127+j*11)
    L(ink,6,u,v,u+f*(10+z),v+4-j*6);L(gold,3,u,v,u+f*(10+z),v+4-j*6)
 person('Tám',263,813,1.43,'talk' if N==4 else 'idle',-1,1)
 if N==3:
  for x,y in [(153,381),(389,359)]:T(x,y+4*sin(10*t),'?!',38,gold)
 elif N==4 and p>.34:T(269,463,'?',48,gold)
 elif N==5:
  for x in (147,384):T(x,382,'…',46,white)
def scene():
 if N==3 and t>=6.86:factory('son')
 elif N==100:factory('rent')
 elif N==18 and p<.33:factory('warehouse')
 elif N==40 and p>.45:factory('team')
 elif N in (44,46,92):factory('shift')
 elif N==65 and p<.635:meeting()
 elif N in (3,4,5):village()
 elif N in [6,7,8]:schoolyard()
 elif N in [10,102,103,104]:crossing()
 elif N in scores or N in [11,29,76]:board()
 elif N in [70,71]:boarding()
 elif N in [12,13,14,16,35,36,67,68,69,70,71,74]:street()
 elif N==15:
  if p<.51:title('4 GIỜ SÁNG|XUỐNG XE Ở BÌNH DƯƠNG');coach()
  else:title('92 NGƯỜI|THUÊ CHUNG 12 PHÒNG');room()
 elif N==20:
  if p<.33:
   title('HẠNH MỞ LẠI QUÁN');store_inside(True)
  else:title('SƠN VAY 30 TRIỆU|ĐÀO AO NUÔI TÔM');pond_dig()
 elif N in [18,40,87]:working()
 elif N in (33,34):
  for j in range(3):
   x=89+181*j;E(x,454,92,53,wood);E(x,451,85,45,'#789987')
   for k in range(4):
    u=x-53+35*k;E(u,451+sin(k*4+t)*11,11,6,white);L(white,5,u-10,450+sin(k*4+t)*11,u-18,446+sin(k*4+t)*11)
  sign(270,301,'14 hộ nuôi tôm' if N==33 else 'Mất nghề duy nhất',310,gold)
  for j in range(6):
   person(extra(54+j),81+j%3*178+j//3*26,633+j//3*170,1.04+.14*(j//3),'sad' if j%2 else 'talk',-1,1 if j%3<2 else -1,False,j)
 else:original()
for j in list(scores)+[10,11,29,76,102,103,104,20,74]:places[j]='field'
places[40]='office'

def boarding():
 path()
 back=N==71
 if back:
  title('6 THÁNG SAU|9 Ở LẠI • 10 LÊN PHỐ')
  house(100,461,.99)
 else:title('19 NGƯỜI BẮT XE VỀ' if N==70 else '2021 • RỜI PHỐ VỀ QUÊ')
 u=go(.91,1)*148
 R(-100+u,270,613,302,'#ea9840',ink,26)
 R(-100+u,304,605,142,'#23425b')
 for i in range(3):
  x=5+i*100+u;R(x,315,94,116,'#6993ae')
  if p>.135+.087*i:person(rider(i),x+47,489,.81,'wave',1,1,False,i)
 R(u-50,429,367,97,'#ea9840',None)
 R(u-50,454,358,21,red,None)
 sign(145+u,267,'LÊN PHỐ' if back else 'VỀ QUÊ',205,white,24)
 R(319+u,308,136,254,'#243247')
 for i in range(3):R(322+u,489+24*i,130,21,'#bfc8c5')
 for x in [86,465]:
  E(x+u,568,38,38,ink);E(x+u,568,21,21,'#c9c9c4')
 for j in range(10):
  d0=j-11.7*p
  if d0<-1.52:continue
  if d0<0:
   q=-d0/1.52;x=345+44*q;y=619-125*q;k=.9-.08*q
  else:
   x=345-109*d0;y=619+22*d0;k=.9+.043*d0
   if d0>3.1:
    x=15+107*(d0-3.1);y=772+12*(d0-3.1);k=1.11
   if back and d0>1.1:continue
  traveller(j,x,y,k,-1 if d0>3.1 else 1)
 R(441+u-116*go(.86,.92),308,13+116*go(.86,.92),246,'#48647c')
 if back:
  for j in range(2):person(vill[j],71+j*109,653+j*92,1.09,'wave',1,1,False,j)
places[70]='city'
places[71]='field'



def gear(x,y,r,u):
 for j in range(10):
  a=u+j*pi/5
  L(ink,r*.28,x+cos(a)*r*.65,y+sin(a)*r*.65,x+cos(a)*r,y+sin(a)*r)
 E(x,y,r*.83,r*.83,'#758a93',ink,3)
 for j in range(4):
  a=u+j*pi/2;E(x+cos(a)*r*.53,y+sin(a)*r*.53,r*.13,r*.13,'#324457')
 E(x,y,r*.22,r*.22,'#eacc87')
def fan(x,y):
 E(x,y,39,39,'#263d50')
 for j in range(5):
  a=t*5+2*pi*j/5
  L('#90abb2',12,x,y,x+29*cos(a),y+29*sin(a))
 E(x,y,8,8,'#e6ddac')
def hall(night=False):
 R(-2,-2,545,963,'#536474' if night else '#849eaa',None)
 R(0,0,540,223,'#304357',None)
 for j in range(5):
  x=j*119-21;R(x,221,111,189,'#283e53' if night else '#a8d5de')
  if night:
   for a in range(3):R(x+12+a*30,354,12,12,'#ffcf65',None)
  for a in (36,73):L('#506977',5,x+a,221,x+a,409)
  L('#506977',6,x,315,x+110,315)
 for j in range(3):
  x=j*217+39
  R(x,211,19,343,'#4e6776')
  L('#344657',7,x,304,x+90,219)
 for y in [381,403]:
  L(ink,18,0,y,540,y);L('#cdc3a7',13,0,y,540,y)
  for x in range(15,540,113):R(x,y-10,11,20,'#728998')
 for x in [115,379]:
  L(ink,4,x,215,x,248);R(x-86,248,172,17,'#fff7b8',ink,6);L(white,5,x-74,256,x+74,256)
 R(-3,548,547,419,'#78868c',None)
 for x in range(-500,1040,150):L('#5b666d',2,270+(x-270)*.36,548,x,960)
 for y in [601,682,808,952]:L('#62757c',2,0,y,540,y)
 for x in [94,446]:L('#f2c452',9,270+(x-270)*.46,551,x,951)
 for x in [64,474]:fan(x,326)
def belt(y,speed):
 for x in [39,463]:R(x,y,37,152,'#395160');R(x-12,y+135,61,18,'#889faa')
 R(-5,y,552,69,'#233448')
 for j in range(12):
  x=24+45*j;E(x,y+33,19,19,'#a3b3b3');a=t*speed/17;L('#35455b',5,x-13*cos(a),y+33-13*sin(a),x+13*cos(a),y+33+13*sin(a))
 R(-2,y-5,545,12,'#465e63')
 for j in range(10):
  x=(t*speed+j*63)%630-65;L('#ffc351',7,x,y+56,x+16,y+56)
def parcel(x,y,k=1):
 R(x-36*k,y-58*k,72*k,58*k,'#dfa160')
 R(x-7*k,y-57*k,14*k,56*k,'#f5cd82',None)
 R(x+4*k,y-35*k,27*k,21*k,white,ink,1,1)
 for j in range(5):L(ink,1+(j%2),x+(8+4*j)*k,y-31*k,x+(8+4*j)*k,y-21*k)
def machine():
 R(-5,403,550,185,'#386874')
 for x in (32,322):
  R(x,420,178,113,'#253848')
  gear(x+51,473,51,t*2);gear(x+124,477,34,-3*t)
 R(219,419,91,89,'#b4bfc0');R(227,431,75,41,'#173441')
 for j in range(5):R(234+13*j,445+5*sin(t*7+j),8,17,'#70da82',None)
 for j in range(3):E(239+24*j,489,8,8,[red,gold,'#71ed89'][j] if sin(t*5+j)>0 else '#51615d')
def factory(mode):
 hall(N==46)
 if mode in ['warehouse','team']:
  for side in [0,1]:
   x=side*320
   for y in [373,454,535]:
    for j in range(3):parcel(x+37+j*74,y,.99)
    R(x,y,227,10,'#de7c38')
   for j in [0,216]:R(x+j,292,10,341,'#384f68')
  if mode=='warehouse':
   title('KIÊN • KHO HÀNG')
   x=130+go(0,.27)*137
   person('Kiên',x,786,1.53,'carry',0)
   belt(717,103)
   parcel(x+53,673+41*go(.1,.29),1.29)
   parcel(471,710,1.4)
  else:
   title('KIÊN QUẢN 12 NGƯỜI')
   for j in range(4):person(extra(140+j),69+j*131,622,1.06,['fold','hip','read','look'][j],0,1 if j<2 else -1,False,j)
   person('Kiên',273,837,1.39,'talk',1)
   R(141,679,95,121,white);T(189,712,'12',25,ink,None)
   for j in range(4):L(ink,2,157,737+j*13,217,737+j*13)
  return
 machine()
 if mode in ['son','rent']:
  title(('BÌNH DƯƠNG' if t<7.9 else 'LƯƠNG GẤP ĐÔI') if mode=='son' else 'CON ÔNG Ở BÌNH DƯƠNG')
  for j in [0,1]:person(extra(27+j),70+397*j,656,1.03,'wrap' if not j else 'read',0,1-j*2,False,j)
  belt(596,87)
  for j in range(4):parcel((j*163+t*87)%652-55,592,.89)
  person('Con',248,833,1.56,'read',0 if mode=='son' else -1)
  cash(290,702)
  if t>=7.9:
   cash(324,665);T(420,706,'×2',51,gold)
  if mode=='rent':sign(267,318,'Vẫn chưa mua được nhà',355,gold,23)
 else:
  if N==44:sign(265,321,'Viện Công nhân và Công đoàn',397,white,21)
  if N==46:sign(267,318,'CA ĐÊM',287,gold,24)
  if N==92:sign(265,318,'9 người • Trung bình 34 điểm',398,gold,23)
  for j in range(3):
   x=[78,250,459][j];person(extra(({92:39,44:57,46:103}[N])+j*3),x,716,1.25,['wrap','fix','read'][j],-1 if N==46 else 0,1 if j<2 else -1,False,j)
  belt(657,104)
  for j in range(5):parcel((j*141+t*104)%705-65,652,1.01)
  R(202,570,11,79,'#e3b759')
  L(ink,6,211,578,285,578);R(228,577,46,18+12*sin(6*t),'#b5bebd')
  if N==46:sign(270,804,'Hơn 11% không đủ sống' if p<.48 else 'Hơn 53% làm thêm giờ',418,gold,24)

def laptop(x,y):
 P('#8a9bac',x-51,y,x+51,y,x+62,y+14,x-62,y+14)
 P('#63798c',x-49,y,x-56,y-66,x+55,y-66,x+48,y)
 E(x,y-33,8,8,white)
def notebook(x,y):
 P(white,x-49,y-34,x+35,y-34,x+51,y+33,x-38,y+33)
 for i in range(4):L('#748ba5',2,x-26,y-18+11*i,x+25,y-18+11*i)
def mug(x,y):
 E(x+18,y-17,10,10,None,ink,4);R(x-15,y-35,33,36,white);E(x+1,y-32,16,5,'#643b2a')
def meeting():
 ring=go(.275,.36)
 title('NĂM THỨ 17' if p<.31 else 'KIÊN NHẬN TIN GIỮA CUỘC HỌP')
 R(0,0,542,961,'#bccecd',None)
 R(0,0,542,198,'#90adaf',None)
 R(0,510,542,465,'#a97e65',None)
 for x in range(-360,960,120):L('#74583d',2,268+(x-268)*.34,511,x,960)
 for x in [0,424]:
  R(x,212,119,300,'#76a8c0')
  for j in range(3):
   y=307+j*37;R(x+j*39,y,38,510-y,'#5d8394')
   for k in range(3):R(x+j*39+8,y+13+25*k,19,14,'#cde5e7',None)
  for y in range(223,296,12):R(x,y,119,8,'#e6dcc6')
 R(126,231,287,201,'#fffdf2','#3a5261',6,5)
 T(270,258,'KẾ HOẠCH KHO',22,ink,None)
 for j in range(5):
  x=168+j*46;h=[31,60,51,84,101][j];R(x,399-h,27,h,green if j!=4 else '#ed954d',ink,2)
 L(ink,3,152,401,391,401)
 person(extra(21),78,508,1.09,'point' if ring<.4 else 'look',0 if ring<.5 else -1)
 if ring<.42:L(ink,4,133,401,296+26*sin(t*5),303)
 for x,y in [(129,644),(369,655),(54,807),(476,811)]:
  R(x-49,y-117,98,136,'#305363',ink,16)
 person(extra(8),135,641,1.03,'read' if p<.45 else 'look',0 if p<.45 else -1,1,False,3)
 person('Kiên',364,641,1.32,'read' if p<.315 else 'phone',-1 if p>.335 else 0,-1)
 if .26<p<.4:
  for j in range(3):L(red,4,299,470+j*10,282,459+j*15)
 P('#8c4f32',98,586,452,586,545,899,-3,899)
 P('#ecb776',102,567,442,567,543,855,-8,855)
 laptop(161,604);notebook(384,615);mug(248,627)
 if p<.315:R(293+3*sin(t*47),566,32,57,ink);R(296,570,26,44,'#80d19d')
 person(extra(16),61,797,1.17,'read' if p<.42 else 'look',-1 if p>.42 else 0,1,False,2)
 person(extra(15),473,792,1.14,'talk' if p<.25 else 'fold',-1 if p>.4 else 0,-1,False,4)
 P('#ecb776',12,725,137,725,137,822,12,822,b=None)
 P('#ecb776',405,725,528,725,528,822,405,822,b=None)
 for x in [59,480]:
  R(x-50,724,101,81,'#315465',ink,12)
  R(x-40,735,81,10,'#497483',None)
  L(ink,7,x,805,x,831)
  L(ink,7,x-31,834,x+31,834)
 notebook(151,729);mug(194,782)
 L(ink,18,81,678,98,703,125,710)
 L('#588644',13,81,678,98,703,125,710)
 E(125,710,8,8,'#f5ac7e')
 L(blue,5,117,695,144+(9*sin(t*15) if p<.42 else 0),729)
 laptop(380,764)
 R(230,674,76,123,'#657e83',ink,11)
 R(238,684,60,104,white)
 for j in range(6):L(blue,2,246,697+j*13,287-j%3*7,697+j*13)
