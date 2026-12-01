import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[];U=[]
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  dr=1 if d<2 else -1;df=-1 if d%2==0 else 1;a=r+dr;b=f+df
  S.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1);a+=dr;b+=df
  U.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
C=(0xF0000000,15);T={};H={};n=0;x=0;Z=18000
def g(b,w,k,s):
 us=b if s==0 else w;th=w if s==0 else b;o=b|w;c=C[s];f=0 if s==0 else 2;v=[];u2=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=(k>>q)&1;a=0 if kg else f;z=3 if kg else f+1
  j(q,q,kg,a,z,o^l,th,0,c,v)
  for d in range(a,z+1):
   t=S[q*4+d]
   if t>=0 and not(o>>t)&1:u2.append((q|(t<<5)|((0 if kg else(c>>t)&1)<<10),0))
 return v if v else u2
def j(a,q,kg,l,h,o,t,t2,c,v):
 y=0
 for d in range(l,h+1):
  n2=U[q*4+d]
  if n2<0 or(o>>n2)&1:continue
  m2=S[q*4+d]
  if not(t>>m2)&1:continue
  y=1;t3=t2|(1<<m2)
  if not kg and(c>>n2)&1:v.append((a|(n2<<5)|1024,t3))
  else:j(a,n2,kg,l,h,o^(1<<m2),t^(1<<m2),t3,c,v)
 if not y and t2:v.append((a|(q<<5),t2))
def e(b,w,k,s):
 a=0;p=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=(k>>q)&1;a+=175 if kg else 100;p+=Q[q] if kg else P[q]
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=31-q;kg=(k>>q)&1;a-=175 if kg else 100;p-=Q[z] if kg else P[z]
 y=(b|w).bit_count();v=a+p+a*(24-y)//96
 return v if s==0 else -v
def sr(b,w,k,s,d,a2,b2,p,q,y):
 global n,x
 n+=1
 if n>=Z:x=1;return 0
 if q>=40:return 0
 v=g(b,w,k,s);t=len(v)
 if t==0:return -100000+p
 if y>=400:return 0
 c=v[0][1]!=0
 if d<=0 and not c:return e(b,w,k,s)+3*t
 h=b|(w<<32)|(k<<64)|(s<<96)|(q<<97)|(y<<104);z=T.get(h);o=-1
 if z and z[0]>=d:
  r=z[1]
  if z[2]==1 or(z[2]==2 and r>=b2)or(z[2]==3 and r<=a2):return r
  o=z[3]
 def ky(mv):
  f2,c2=mv
  if f2==o:return 1<<30
  if c2:return(1<<29)+c2.bit_count()*100+(c2&k).bit_count()*75+(1024 if f2&1024 else 0)
  if f2&1024:return 1<<28
  return H.get((s,f2&1023),0)
 v.sort(key=ky,reverse=True);be=-100001;bm=v[0][0];a0=a2
 for f2,c2 in v:
  f3=f2&31;t3=(f2>>5)&31;cr=bool(f2&1024);nb,nw,nk=mk(b,w,k,s,f3,t3,c2,cr)
  r2=-sr(nb,nw,nk,s^1,d-1,-b2,-a2,p+1,0 if c2 else q+1,y+1)
  if x:return 0
  if r2>be:be=r2;bm=f2
  if r2>a2:a2=r2
  if a2>=b2:
   if not c2 and not cr:H[(s,f2&1023)]=H.get((s,f2&1023),0)+d*d+1
   break
 T[h]=(d,be,3 if be<=a0 else(2 if be>=b2 else 1),bm)
 return be
def mk(b,w,k,s,f,t,c,cr):
 if s==0:nb=(b^(1<<f))|(1<<t);nw=w&~c
 else:nw=(w^(1<<f))|(1<<t);nb=b&~c
 nk=k&~c
 if(k>>f)&1:nk=nk^(1<<f)^(1<<t)
 elif cr:nk=nk|(1<<t)
 return nb,nw,nk
def r(b,w,k,s,q,y):
 global n,x,Z
 v=g(b,w,k,s)
 if len(v)==1:return v[0]
 be=v[0];n=0;pc=(b|w).bit_count();bd=15000 if pc>=14 else(18000 if pc>=8 else 8000)
 for d in range(1,65):
  x=0;Z=10**9 if d==1 else bd;a2=-100001;bs=-100001;bm=0
  for f2,c2 in v:
   f3=f2&31;t3=(f2>>5)&31;cr=bool(f2&1024);nb,nw,nk=mk(b,w,k,s,f3,t3,c2,cr)
   r2=-sr(nb,nw,nk,s^1,d-1,-100001,-a2,1,0 if c2 else q+1,y+1)
   if x:break
   if r2>bs:bs=r2;bm=(f2,c2)
   if r2>a2:a2=r2
  if x:break
  be=bm
  if bs>=100000-128:break
 return be
def pp(z):
 a,sd,q=z.split();b=w=k=0
 for i,ch in enumerate(a):
  if ch>'/':
   v=1<<i
   if ch<'a':k|=v
   if ch in'bB':b|=v
   else:w|=v
 return b,w,k,0 if sd=='b' else 1,int(q)
def pt(pa,bo):
 with u.urlopen(E+pa,json.dumps(bo).encode())as z:return json.load(z)
def sq(nm):return(int(nm[1])-1)*4+((ord(nm[0])-97)>>1)
def main():
 while True:
  g2=pt("/game",{})
  if g2["status"]=="done":break
  while g2["status"]=="your_move":
   b,w,k,s,q,y=pp(g2["position"])+(g2["plies"],)
   f2,c2=r(b,w,k,s,q,y);mv=None
   for st in g2["legal_moves"]:
    pa=[st[i:i+2]for i in range(0,len(st),2)]
    if sq(pa[0])!=(f2&31)or sq(pa[-1])!=((f2>>5)&31):continue
    cp=0
    for a3,b3 in zip(pa,pa[1:]):
     if abs(int(a3[1])-int(b3[1]))==2:
      mf=(ord(a3[0])+ord(b3[0])-194)//2;mr=(int(a3[1])+int(b3[1]))//2;cp|=1<<((mr-1)*4+(mf>>1))
    if cp==c2:mv=st;break
   g2=pt("/move",{"game":g2["game"],"move":mv})
main()
