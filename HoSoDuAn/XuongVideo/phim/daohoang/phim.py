from pathlib import Path
import wave,time
from PIL import ImageFilter
base=Path(__file__).resolve().parent
exec((base/'ve.py').read_text('utf8'))
S=1.5
B='#336f9c';C='#9a6340'
names=['Hùng','Linh','Ông Tám','Bà Năm','Cò']
lead.update(dict(zip(names,[7,4,9,2,14])))
cast.update(dict(zip(names,[(B,8),('#72abc6',5),('#987056',9),('#874c42',3),('#e49338',8)])))
def man(i,x,y,k,act='idle',face=1,mood=0):
 name=names[i] if i<5 else extra(i)
 if i>=5:cast[name]=([B,'#497e98','#568cb0'][i%3] if i%2==0 else [C,'#af8155','#826047'][i%3],0)
 height=170 if i==4 else 212
 # Use a narrower body and a longer stride for this cast.
 raw=Image.new('RGBA',(210,250))
 old=I;canvas(raw);person(name,70,151,.66,act,mood,face,False,i)
 if i in (0,1,2,3):
  P('#29485c' if i<2 else '#66483e',80,76,86,81,87,109,83,110,81,93,b=None)
 if i==1:
  E(62,58,6,6,None,ink,1.5);E(77,58,6,6,None,ink,1.5);L(ink,1,68,57,71,57)
 if i==2:
  L('#d8b18f',7,56,81,86,86);L('#563e39',2,61,80,65,87);L('#563e39',2,73,82,76,88)
 if i==4:R(52,85,8,10,'#e4c9a0')
 if i==1:E(41 if face>0 else 99,59,8,15,'#392b32')
 canvas(old);w=int(136*k*S);h=int(height*k*S)
 im=raw.resize((w,h),Image.Resampling.BILINEAR)
 E(x+3*k,y,23*k,4*k,'#746d59',None)
 I.paste(im,(int(x*S-w/2),int(y*S-h*.906)),im)
def txt(a,y=295):sign(270,y,a,390,'#ffdf92',22)
def rock(x,y,k):
 P('#59666a',x-50*k,y,x-26*k,y-41*k,x+11*k,y-62*k,x+52*k,y-23*k,x+61*k,y)
 P('#91a0a0',x-50*k,y,x-26*k,y-41*k,x+11*k,y-62*k,x+20*k,y-27*k,b=None)
def palm(x,y,k):
 L('#69503d',12*k,x,y,x+11*k,y-69*k,x+26*k,y-119*k)
 for j in [-2,-1,0,1,2]:
  u=x+26*k;v=y-119*k
  P('#48765e',u,v,u+j*25*k,v-33*k,u+j*45*k+3,v+(abs(j)*9-18)*k,u+j*23*k,v-11*k)
def camp(x,y,k,done=True):
 for j in [-1,1]:L(wood,6*k,x+j*79*k,y,x+j*66*k,y-99*k)
 if done:P('#af935f',x-105*k,y-75*k,x-30*k,y-150*k,x+55*k,y-139*k,x+100*k,y-73*k)
 else:L(wood,6*k,x-76*k,y-96*k,x+55*k,y-139*k)
def terrain(n):
 night=11<=n<=19 or 28<=n<=37
 doan=0 if n<=6 else 1 if n<=10 else 2 if n<=19 else 3 if n<=27 else 4 if n<=37 else 5
 canvas(Image.new('RGB',(810,1440)))
 troi=[((85,170,200),(255,218,162)),((96,158,178),(238,226,190)),((28,43,68),(104,131,141)),
       ((118,168,186),(255,205,133)),((22,32,54),(84,104,120)),((102,178,205),(255,232,183))][doan]
 for y in range(510):
  a,b=troi
  L(tuple(int(a[i]+(b[i]-a[i])*y/510) for i in range(3)),1,0,y,542,y)
 E(432,277,39,39,'#dfddd0' if night else '#ffefac',None)
 chan=[470,455,470,462,478,466][doan];cao=[350,322,350,368,338,356][doan]
 mnui=['#647e80','#55706f','#647e80','#6d8678','#3f5261','#6b8886'][doan]
 for j in range(8):
  x=j*103-35;P(mnui,x-95,chan,x,cao+37*sin(j),x+96,chan,b=None)
 if doan==1:
  P('#5b6b6e',-10,236,138,208,186,318,166,486,-10,498)
  P('#7e9093',-10,236,138,208,152,296,-10,330,b=None)
  L('#9ad4d8',9,131,312,152,402,129,489,146,560)
 if doan==4:
  for j in range(7):
   x=j*94-28;P('#2b3b4d',x-104,196,x+6,142+29*sin(j*1.7),x+108,198,b=None)
 R(0,chan-22,542,517,'#315269' if night else '#4b9caa',None)
 for j in range(66):
  x=j*73%548;y=chan-19+j*39%450;L('#8db9ba',2,x,y,x+29,y)
 sand=['#e4c18d','#dcbe95','#958366','#e8c585','#8a7a63','#e9c892'][doan]
 mb=chan+25
 P(sand,-8,mb,101,mb-25,215,mb-2,344,mb+43,490,mb+29,550,mb+49,550,963,-8,963,b=None)
 for j in range(50):
  x=j*93%538;y=mb+69+j*31%392;E(x,y,3+j%4,2,'#9a8a71',None)
 if doan==3:
  for j in range(9):
   x=j*67%545;y=mb+58+j*47%92
   P('#6f8a4e',x,y,x-23,y-31,x-5,y-33,x+2,y-52,x+9,y-33,x+27,y-31,b=None)
 if doan==5:
  for j in range(5):rock(37+j*121,mb+41+17*(j%2),1.25+.2*(j%3))
 if n in [7,8,9,10]:
  for j in range(5):rock(j*113,555,2.4)
  P('#96d8db',182,456,199,449,217,554,343,608,456,678,537,717,407,694,271,618,198,571)
 elif n in [14,15,21,22,23,24,26,29,30,36]:
  for i in range(27):
   x=i*47%553;y=497+i*41%91;L('#587b49',9,x,y,x+13,y-203)
   for j in range(3):L('#9bab68',4,x+5+j*3,y-56-j*49,x+21+j*3,y-54-j*49)
 else:
  for j in range(6):rock(298+j*46,510+j*18,.7+j*.12)
  for x in [7,89,512]:palm(x,510,.9)
 if n in [11,12,13,18,31]:camp(352,526,1.13,False)
 if n in [35,36,37,38]:
  for i in range(4):camp(62+i*145,538,.86,n!=35)
 if n==24:
  overlay=Image.new('RGB',I.size,'#192540');canvas(Image.blend(I,overlay,.44))
 return I
def rain():
 for j in range(99):
  x=(j*67-144*t)%565;y=(j*83+452*t)%972;L('#a9c4cd',1,x,y,x-7,y+19)
def cup(x,y,k=1):
 E(x+19*k,y-15*k,10*k,10*k,None,ink,3);R(x-17*k,y-33*k,36*k,35*k,'#bdc9c4');E(x,y-31*k,17*k,5*k,'#497d87')
def fish(x,y,k):
 E(x,y,30*k,12*k,'#89abc0');P('#7694a1',x-20*k,y,x-42*k,y-13*k,x-41*k,y+14*k);E(x+19*k,y-3*k,2*k,2*k,ink)
def flame(x,y,k):
 L(wood,11*k,x-49*k,y,x+38*k,y+8*k);L(wood,11*k,x+45*k,y,x-31*k,y+10*k)
 for i in range(5):
  u=x+(i-2)*12*k;v=(41+20*sin(t*8+i))*k
  P('#ef803b',u-15*k,y,u-19*k,y-v*.5,u+4*k,y-v,u+17*k,y-12*k)
 E(x,y-14*k,21*k,15*k,gold,None)
def board(x,y,words):
 R(x-10,y,20,138,wood);R(x-109,y-45,218,85,'#dcaa70',ink,5);T(x,y,words,23,ink,None,199)
def birds():
 for j in range(8):
  x=(506-j*41-t*18)%552;y=346+22*sin(j*.6);L(ink,3,x-9,y-6,x,y+4*sin(t*6+j),x+9,y-6)
@functools.lru_cache(None)
def tiny(team,j,h,phase,fade=10):
 global t
 old=I;tt=t;t=phase*.27;canvas(Image.new('RGBA',(47,82)))
 person(extra(17+j%37),15,48,.21,'idle',0,1 if team==0 else -1,False,j)
 img=I.resize((int(h*.59*S),int(h*S)),Image.Resampling.BILINEAR);canvas(old);t=tt
 if fade<10:
  al=img.getchannel('A').point(lambda v:int(v*fade/10));img=img.copy();img.putalpha(al)
 return img
AO_PHO=['#306c96','#467d9f','#658da7','#2b5f88','#5a93b4','#7aa6bd']
AO_QUE=['#a96d3c','#8c5536','#ac8153','#95603a','#bb8a56','#7d5633']
def crowd2(teams,mode='beach',n0=100,x0=None,y0=None,rong=1.0,hep=None):
 coords=[]
 for team in teams:
  for j in range(n0):
   if mode=='circle' or (team and mode=='beach' and len(teams)==1):
    ring=j//25;ang=j%25*2*pi/25+ring*.079;cx=269 if x0 is None else x0
    x=cx+(75+ring*24)*cos(ang);y=(685 if y0 is None else y0)+(51+ring*24)*sin(ang)
    hang=ring
   else:
    sl=max(1,n0//6);hang,col=divmod(j,sl)
    if hep is not None: trai,phai=hep
    elif len(teams)==1: trai,phai=36,500
    elif team==0: trai,phai=10,244
    else: trai,phai=298,532
    buoc=(phai-trai)/max(1,sl-1)
    x=trai+col*buoc+(buoc*.45 if hang%2 else 0)+4*sin(hang*2.3+col)
    y=(548 if y0 is None else y0)+hang*30*rong+4*sin(col*1.7)
   h=int(26+(y-535)*.044);coords.append((y,x,team,j,h,hang))
 for y,x,team,j,h,hang in sorted(coords):
  name=extra(17+j%37);cast[name]=((AO_PHO if not team else AO_QUE)[j%6],0)
  im=tiny(team,j,h,j%4,max(5,10-hang))
  I.paste(im,(int(x*S-im.width/2),int(y*S-im.height*.88)),im)

def draw(n):
 u=go();a=go(.12,.73);v=go(.49,.94);s=sin(t*5)
 def A(i,x,y,k=1.14,act='idle',f=1,m=0):man(i,x,y,k,act,f,m)
 def G(team,y=625):
  for j in range(7):A(5+team+2*j,63+(j%4)*131+(j//4)*28,y+j//4*128,.78+.17*(j//4),['hip','fold','talk','look'][j%4],1 if j%4<2 else -1)
 def mapboard(x,y):
  P('#f3dca6',x-94,y-61,x+98,y-79,x+112,y+45,x-77,y+63)
  L('#7c957c',4,x-64,y+41,x-30,y-20,x+15,y+3,x+57,y-36)
  E(x+46,y-25,20,12,None,red,3);E(x-22,y+24,5,5,B)
 def rootcrop(x,y,k):
  E(x,y,31*k,17*k,'#734469');E(x+21*k,y-3*k,14*k,14*k,'#fff0cd');L('#635c34',3,x-30*k,y,x-47*k,y-14*k)
 def sack(x,y):P('#bc9361',x-19,y-76,x+15,y-76,x+10,y-62,x+41,y-24,x+37,y+5,x-37,y+8,x-42,y-18);L(ink,4,x-16,y-63,x+15,y-63)
 def lighter(x,y):
  R(x-16,y-42,32,54,red);R(x-17,y-55,34,17,'#97a7ab')
 def lash(x,y):
  for j in range(6):L('#e7b66a',6,x-18+j*4,y-26,x+18+j*4,y+17)
 if n in (1,2,32,39):
  if n in (1,39):
   x=40+111*u;y=428+3*s
   P('#664635',x,y,x+129,y+(28*u if n==1 else 0),x+105,y+24+(28*u if n==1 else 0),x+20,y+19);R(x+28,y-22,65,22,white)
   if n==1:
    R(x-6,y+36-18*u,150,47,'#4b9caa',None)
    for j in range(5):L('#daf5ed',3,x+8*j,y+15+j*4,x+130,y+21+j*4)
   else:L(ink,4,x+47,y-23,x+47,y-68);P(red,x+47,y-68,x+83,y-58,x+47,y-48)
  if n==39:
   for post in (310,478):R(post,302,8,142,wood)
   P('#e2ad52',313,319,386,327+4*s,479,308,472,363,395,377+3*s,317,372)
   P('#dfad72',8,527,131,462,146,472,38,553)
  crowd2([0,1])
  for j in range(9):rock(228+j*7,536+j*37,.32+.04*j)
  if n==1:sign(116,494,'100 NGƯỜI PHỐ',210,'#acd9eb');sign(397,548,'100 NGƯỜI QUÊ',224,'#efc78b')
  if n==32 and p>.60:A(0,96,742,.74,'look');A(2,402,742,.74,'idle',-1)
 elif n in (3,4,6,9,10):
  if n==4:
   for j in range(100):
    g,r=divmod(j,10);x=43+(g%5)*106+(r%3)*14;y=520+(g//5)*165+(r//3)*29
    smallman(j,x+12*a*cos(g),y+13*a*sin(g))
   txt('10 tổ • 10 hướng')
  elif n==9:
   for j in range(7):A(6+j*2,430-j*53,562+j*31,.76+.045*j,'reach',-1)
   cup(370-240*a,513+128*a,.73)
  elif n==3:A(1,271,732,1.85,'look',1,-1);cup(350,579,1.45)
  else:
   A(0,153,713,1.38,'read');A(1,411,715,1.24,'point',-1)
   mapboard(270,652+5*s);txt('Doi đất cao' if n==6 else 'Khe nước • doi đất cao')
 elif n in (5,7,8):
  birds()
  if n==8:
   for j in range(7):A(5+2*j,50+j*67,600+(j%3)*56,.91,'reach',-1);cup(42+j*67,557+(j%3)*56,.57)
   E(303,690,133*a,28*a,'#a78d66',None)
  else:A(2,163+121*a,729,1.41,'point' if n==5 else 'walk');A(4,70+86*a,751,.96,'look')
  if n==7:cup(341,620,.9)
 elif n in (11,12,13,17,18,19):
  if n in (11,18):
   P('#496f87',0,423,158,359,424,413,534,503,120,473)
   for j in range(7):A(6+2*j,49+j*69,603+(j%2)*49,.96,'fold',-1 if j%2 else 1,-1)
  elif n==17:
   flame(420,488,.64);A(2,458,508,.55,'hip');A(0,85,945,2.55,'fold',1,-1);rock(207,880,1.5)
  else:
   A(0,197,760,1.67,'fix' if n==12 else 'look',1,-1)
   if n==13:
    for x in [329,388]:E(x,507,26,23,None,ink,5)
    L(ink,5,353,504,364,504);L(ink,5,408,508,443,529)
   else:
    lighter(233,646+5*s)
    if n==12 and int(p*9)%3==0:L(gold,4,230,589,220,578);L(gold,3,240,590,246,581)
  rain()
 elif n in (14,15,16):
  if n==16:crowd2([1],'circle');A(4,267,672,.61,'sit');flame(271,710,.70)
  else:
   A(3,239,728,1.57,'wrap');R(106,645,292,65,wood,ink,23);P('#ebc587',155,649,349,649,306,687,170,680)
   if n==14:P('#b6c3c8',250+32*s,610,304+32*s,636,276+32*s,644,238+32*s,624)
   else:
    L(wood,6,194+18*s,629,259+18*s,603,326+18*s,623);L(ink,2,195+18*s,629,327+18*s,622);L(wood,5,266,595,269,665)
    for j in range(5):E(264+9*sin(t*2+j),637-j*20,8+j*2,9+j*2,'#b9b7a8',None)
 elif n in range(20,28):
  if n==20:G(1);cup(251,751)
  elif n==21:
   for j in range(8):rootcrop(65+j%4*132,599+j//4*100+8*sin(j),1.35)
  elif n in (22,23):
   A(8,178,727,1.35,'read');A(1,417-54*a,726,1.36,'reach',-1,-1)
   sack(74,794);sack(406,807);rootcrop(206,617+12*s,.87)
  elif n==24:
   for j in range(4):A(5+2*j,58+j*137,680+(j%2)*47,1.04,'sad')
   A(3,262,795,1.22,'reach',-1);cup(197,689)
  else:
   board(273,519,'ĐỪNG ĂN CỦ TÍM')
   A(1,126+22*a,756,1.24,'wave' if n==27 else 'read')
   if n==26 and p<.43:
    A(3,47,963,2.13,'look');L(wood,5,50,771,93,819)
   if n!=25:A(3,426-60*a,738,1.13,'pay',-1);fish(360-62*a,633+36*a,.79);fish(387-65*a,644+35*a,.72)
 elif n in (28,29,30,31):
  if n==28:A(2,254,759,1.88,'look',1,-1);birds()
  elif n==30:
   for j in range(3):camp(85+180*j,581+j%2*88,.75,False);A(7+2*j,72+180*j,673+j%2*82,.85,'carry')
  elif n==29:
   G(0);L('#739253',12,92,683,441,598);A(3,102,797,1.25,'carry')
  else:
   A(0,137,738,1.4,'fix');R(287,436,23,316,'#76955d');L(wood,16,174,571+v*59,442,516+92*v);lash(294,539+77*v)
 elif n in (33,34,35,36,37,38,40):
  if n in (33,34):
   A(0,118+37*a,741,1.36,'talk');A(2,423,713,1.24,'reach',-1)
   if n==33:mapboard(250,711)
   else:lash(375-183*a,630-95*sin(pi*a))
  elif n in (35,36,37):
   for j in range(3):camp(93+178*j,584+13*(j%2),.99)
   for j in range(6):A([1,0,3,2,4,8][j],48+90*j,697+35*(j%2),1.02,'reach' if j%2 else 'carry',1-j%2*2)
   if n==35:
    for j in range(14):smallman(j,364+(j%4)*34-60*a,620+(j//4)*29-45*a)
   if n==37:
    P('#ad905f',16,537,115,454-34*abs(s),194,466,244,542)
    A(0,94,700,1.27,'wave');A(2,219,701,1.27,'wave',-1)
    rain()
  elif n==38:
   for j in range(6):A(5+j,34+j*82+66*a,666+j%2*66,1,'walk')
  else:
   R(-5,488,550,478,'#9b704b',None)
   for j in range(11):L('#765441',2,0,504+j*49,540,504+j*49)
   for j in range(6):R(106*j,384,12,190,'#d1cdc1')
   L('#516471',12,0,414,540,414)
   A(0,248,763,1.78,'read',1,1);lash(263,651);txt('Sợi lạt còn trong tay')
def smallman(j,x,y):
 team=0;cast[extra(17+j%17)]=(B,0);im=tiny(team,j,30,(j+int(t*3))%4);I.paste(im,(int(x*S-im.width/2),int(y*S-im.height*.87)),im)

titles='PHÀ CHÌM|HAI BÃI CÁT|NGÀY 1 • KHÁT|HÙNG CHIA TỔ|ĐÀN CHIM PHÍA TÂY|DẤU KHOANH TRÊN BẢN ĐỒ|KHE NƯỚC|VŨNG HỨNG ĐỤC DẦN|CHUYỀN TỪNG CA|HAI BÃI CÓ NƯỚC|ĐÊM 2 • MƯA|BA LẦN ĐÁNH LỬA|TRỜI KHÔNG CÓ NẮNG|BÀ NĂM TÁCH VỎ|KHÓI ĐẦU TIÊN|VÒNG LỬA|BÊN KIA GỜ ĐÁ|ƯỚT ĐẾN SÁNG|CHIẾC BẬT LỬA|NGÀY 4 • ĐÓI|VỎ TÍM • RUỘT TRẮNG|HAI BAO CỦ|LINH GIỮ TAY|NỬA ĐÊM|TẤM VÁN CẢNH BÁO|HAI CON CÁ|LẦN ĐẦU GIÚP NHAU|ĐÊM 7 • BÃO|TRE VÀ LẠT|BA LÁN DỞ DANG|NÚT BUỘC TUỘT|HAI TRĂM NGƯỜI|HÙNG BƯỚC QUA|BÓ LẠT BAY SANG|BỐN GIỜ SAU|NÚT CUỐI CÙNG|GIÓ GIẬT|SÁNG SAU BÃO|NGÀY 12 • TÀU TỚI|SỢI LẠT ĐẦU TIÊN'.split('|')
def frame(n,f,length):
 global N,t,p,ink
 N=n;t=f/15;p=min(1,f/max(1,length-1));ink='#202c3b' if n in range(11,20) or n in range(28,38) else '#423328'
 canvas(bg.copy());draw(n)
 if n in (5,7,12,13,14,15,21,23,24,28,31,33,34,37,40):
  z=.17*go(.12,.81);canvas(I.crop(xy(265*z,607*z,540-275*z,960-353*z)).resize(I.size,Image.Resampling.BILINEAR))
 if n in [4,12,14,21,32,33,34,38,40] and p>.47:
  z=.38*go(.47,.78)
  cx,cy={4:(148,628),12:(232,640),14:(257,651),21:(226,614),32:(268,660),
         33:(250,697),34:(248,618),38:(212,690),40:(253,638)}[n]
  canvas(I.crop(xy(cx*z,cy*z,540-(540-cx)*z,960-(960-cy)*z)).resize(I.size,Image.Resampling.BILINEAR))
 if n in (11,28) and p<.1:
  blend=go(0,.1);canvas(Image.blend(Image.new('RGB',I.size,'#253545'),I,blend))
 T(269,166,titles[n-1],38,gold,ink,480,3)
 if n==1:T(266,880,'TRUYỆN GIẢ ĐỊNH',16,white)
 return I
if __name__=='__main__':
 import sys
 sheet=Image.new('RGB',(960,ceil(40/6)*284),'#21333b')
 raw=bytearray();clock=0
 for n in range(1,41):
  bg=terrain(n)
  if 'xem' in sys.argv:
   sheet.paste(frame(n,9,16).resize((160,284)),((n-1)%6*160,(n-1)//6*284));continue
  wav=Path(f'audio/{n:02}.wav')
  while not wav.exists():time.sleep(2)
  time.sleep(.25)
  with wave.open(str(wav)) as w:assert w.getframerate()==24000;raw+=w.readframes(w.getnframes())
  raw+=bytes(9600 if n<40 else 24000)
  end=round(len(raw)/48000*15);frames=end-clock;clock=end
  if Path(f'clip{n:02}.mp4').exists():continue
  proc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size','810x1440','-framerate','15','-i','-','-vf','scale=1080:1920:flags=bicubic,fps=30,format=yuv420p','-threads','4','-c:v','libx264','-preset','veryfast','-crf','19',f'tmp{n:02}.mp4'],stdin=subprocess.PIPE)
  for f in range(frames):proc.stdin.write(frame(n,f,frames).tobytes())
  proc.stdin.close();assert proc.wait()==0;Path(f'tmp{n:02}.mp4').replace(f'clip{n:02}.mp4');print(n,flush=True)
 if 'xem' in sys.argv:sheet.save('storyboard.jpg',quality=94)
 else:
  with wave.open('giong.wav','wb') as w:w.setparams((1,2,24000,0,'NONE',''));w.writeframes(raw)
  Path('list.txt').write_text(''.join(f"file 'clip{i:02}.mp4'\n" for i in range(1,41)),'ascii')
  subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','list.txt','-i','giong.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','Dao-hoang.mp4'],check=True)

