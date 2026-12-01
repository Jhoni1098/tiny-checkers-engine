import json,os,urllib.request as u
M=100000
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
def q(r,f):return r*4+f//2 if 8>r>-1<f<8 else -1
S=[[q(R[s]+a,F[s]+b) for a in(1,-1) for b in(-1,1)] for s in range(32)]
C=(0xF0000000,15)
U=b'/848000/155247736::7;>>:?@@@000/'
G=b'*03-063-06936<9339<63960-360-30*'
def E(B,W,K,y):
 m=p=n=0
 for b,w in((B,1),(W,-1)):
  while b:
   l=b&-b;z=l.bit_length()-1;z^=31*(w<0)
   if K&l:m+=130*w;p+=(G[z]-48)*w
   else:m+=100*w;p+=(U[z]-48)*w
   b^=l;n+=1
 return(m+p+int(m*(24-n)/96))*(1-2*y)
class H:
 def __init__(s):s.B=s.W=s.K=s.s=s.q=s.n=s.l=0;s.t={};s.k=[0]*256;s.h=[0]*2048;s.u=[]
 def g(s):
  B,W,K,y=s.B,s.W,s.K,s.s;u=(B,W)[y];t=(W,B)[y];o=B|W;c=C[y];f=2*y;r=[];e=[]
  p=u
  while p:
   l=p&-p;z=l.bit_length()-1;k=K&l;d=(0,1,2,3) if k else(f,f+1);s.j(z,z,k,d,o&~l,t,0,c,r)
   if not r:
    for a in d:
     v=S[z][a]
     if v>=0 and not o>>v&1:e.append((z|v<<5,0))
   p^=l
  return(r,1)if r else(e,0)
 def j(s,b,z,k,d,o,t,n,c,r):
  y=0
  for a in d:
   w=S[z][a]
   if w<0:continue
   v=S[w][a]
   if v<0 or o>>v&1:continue
   if not t>>w&1:continue
   y=1;x=n|1<<w
   if not k and c>>v&1:r.append((b|v<<5,x))
   else:s.j(b,v,k,d,o&~(1<<w),t&~(1<<w),x,c,r)
  if not y and n:r.append((b|z<<5,n))
 def m(s,f,t,c,w):
  s.u.append((s.B,s.W,s.K,s.s,s.q));k=s.K>>f&1
  if s.s==0:s.B^=1<<f|1<<t;s.W&=~c
  else:s.W^=1<<f|1<<t;s.B&=~c
  K=s.K&~c
  if k:K^=1<<f|1<<t
  elif w:K|=1<<t
  s.K=K;s.q=0 if c else s.q+1;s.s^=1
 def x(s):s.B,s.W,s.K,s.s,s.q=s.u.pop()
 def o(s,v,p,t):
  K=s.K;y=s.s;w=C[y];a=[];k=s.k;h=s.h
  for pk,cp in v:
   x=pk|cp<<10
   if t and pk==t[0] and cp==t[1]:z=1<<30
   elif cp:z=(1<<29)+cp.bit_count()*100+(cp&K).bit_count()*30
   elif w>>(pk>>5)&1 and not K>>(pk&31)&1:z=1<<28
   elif x==k[p*2]:z=(1<<27)+1
   elif x==k[p*2+1]:z=1<<27
   else:z=h[y*1024+pk]
   a.append((z,pk,cp))
  a.sort(key=lambda m:-m[0]);return a
 def f(s,d,a,b,p):
  s.n+=1
  if s.l and s.n>=s.l:raise Exception
  if s.q>=40:return 0
  v,c=s.g()
  if not v:return-M+p
  if d<=0 and not c:return E(s.B,s.W,s.K,s.s)
  if d<0:d=0
  u=s.B|s.W<<32|s.K<<64|s.s<<96|s.q<<100;t=s.t.get(u);tm=None
  if t and t[0]>=d:
   z,y2,mv=t[1:]
   z-=p*(z>M-200);z+=p*(z<-M+200)
   if y2==1 or y2==2 and z>=b or y2==3 and z<=a:return z
   tm=mv
  elif t:tm=t[3]
  a0=a;e=-M-1;bm=None
  for _,pk,cp in s.o(v,p,tm):
   fr=pk&31;to=pk>>5;w=not s.K>>fr&1 and C[s.s]>>to&1;s.m(fr,to,cp,w);z=-s.f(d-1,-b,-a,p+1);s.x()
   if z>e:e=z;bm=(pk,cp)
   if z>a:a=z
   if a>=b:
    if not cp and not w:
     v=pk|cp<<10;k=s.k
     if k[p*2]!=v:k[p*2+1]=k[p*2];k[p*2]=v
     s.h[s.s*1024+pk]+=d*d+1
    break
  y2=3 if e<=a0 else 2 if e>=b else 1;z=e+p*(e>M-200)-p*(e<-M+200)
  if len(s.t)>1<<18:s.t.clear()
  s.t[u]=(d,z,y2,bm);return e
 def r(s,rm):
  if len(rm)==1:return rm[0][0]
  o=list(rm);b=o[0];s.n=0
  for d in range(40):
   s.l=0 if d==0 else 12000;z=[];a=-M-1;ab=0
   for st,pa,cp in o:
    fr=pa[0];to=pa[-1];w=not s.K>>fr&1 and C[s.s]>>to&1;s.m(fr,to,cp,w)
    try:q=-s.f(d,-M-1,-a,1)
    except Exception:ab=1;s.x();break
    s.x();z.append((q,st,pa,cp))
    if q>a:a=q
   if ab:break
   z.sort(key=lambda t:-t[0]);o=[x[1:] for x in z];b=o[0]
   if z[0][0]>=M-200:break
  return b[0]
def Y(p):
 v=p.split();B=W=K=0
 for i,ch in enumerate(v[0]):
  if ch!='.':
   n=1<<i
   if ch in'bB':B|=n
   else:W|=n
   if ch.isupper():K|=n
 return B,W,K,v[1]=='w',int(v[2])
def L(pa):
 c=0
 for a,b in zip(pa,pa[1:]):
  if abs(R[b]-R[a])==2:c|=1<<S[a][(R[b]<R[a])*2+(F[b]>F[a])]
 return c
def Z(h,po,lg):
 h.B,h.W,h.K,h.s,h.q=Y(po);rm=[];d=max(lg,key=len)
 for mv in lg:
  pa=tuple((int(mv[i+1])-1)*4+(ord(mv[i])-97)//2 for i in range(0,len(mv),2));rm.append((mv,pa,L(pa)))
 try:pk=h.r(rm)
 except Exception:pk=d
 return pk if pk in lg else d
A=os.getenv("MAKEFUN_ENV_URL")
def P(a,b):
 r=u.Request(A+a,data=json.dumps(b).encode())
 with u.urlopen(r) as s:return json.load(s)
h=H()
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":Z(h,g["position"],g["legal_moves"])})
