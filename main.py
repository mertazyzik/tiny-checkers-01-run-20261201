import json,os,sys
from http.client import HTTPConnection
u=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
h=u.split("://",1)[1].split("/")[0].split(":");H=h[0];P=int(h[1])if len(h)>1 else 80
C=HTTPConnection(H,P)
F="abcdefgh";S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+(b>>1)
for q in range(128):
 if S[q]>=0:J[q]=S[S[q]*4+q%4]
PM=[0]*32;PK=[0]*32;AV=[0,0,2,4,7,11,16,0]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=AV[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0 and f in(2,6):m+=8
 PM[q]=m;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
KV=200;N=[0];LIM=30000;T={};K=[[None,None]for _ in range(128)]
class B(Exception):pass
def D(v,s):return(0,1,2,3)if v in(2,4)else((0,1)if s>0 else(2,3))
def R(v,t,s):return v in(1,3)and(t>=28 if s>0 else t<4)
def jp(b,s,q,p,c,o):
 v=b[q];a=0
 for d in D(v,s):
  m=S[q*4+d];t=J[q*4+d]
  if m>=0 and t>=0 and b[m]and(b[m]<3)!=(s>0)and b[t]==0:
   a=1;w=b[m];b[m]=0;b[q]=0;b[t]=v
   if R(v,t,s):o.append((p+(t,),c+((m,w),)))
   else:jp(b,s,t,p+(t,),c+((m,w),),o)
   b[m]=w;b[q]=v;b[t]=0
 if not a and c:o.append((p,c))
def gen(b,s):
 o=[]
 for q,v in enumerate(b):
  if v and(v<3)==(s>0):jp(b,s,q,(q,),(),o)
 if o:return o,1
 for q,v in enumerate(b):
  if not v or(v<3)!=(s>0):continue
  for d in D(v,s):
   t=S[q*4+d]
   if t>=0 and b[t]==0:o.append(((q,t),()))
 return o,0
def mk(b,m,s):
 p=m[0];v=b[p[0]];b[p[0]]=0
 for q,w in m[1]:b[q]=0
 t=p[-1];o=v
 if R(v,t,s):v=2 if s>0 else 4
 b[t]=v;return o
def un(b,m,s,ov):
 p=m[0];b[p[-1]]=0;b[p[0]]=ov
 for q,w in m[1]:b[q]=w
def ev(b,s):
 m=p=n=0
 for q,v in enumerate(b):
  if v:
   n+=1
   if v<3:
    if v==1:m+=100;p+=PM[q]
    else:m+=KV;p+=PK[q]
   elif v==3:m-=100;p-=PM[31-q]
   else:m-=KV;p-=PK[31-q]
 c=m+p+int(m*(24-n)/96)
 return c if s>0 else-c
def sc(b,m,s):
 c=0
 for q,w in m[1]:c+=100 if w in(1,3)else KV
 if R(b[m[0][0]],m[0][-1],s):c+=40
 return c
def qs(b,s,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise B
 ms,cp=gen(b,s)
 if not ms:return-100000+pl
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 if not cp or pl>48:return a
 ms.sort(key=lambda m:-sc(b,m,s))
 for m in ms:
  ov=mk(b,m,s);x=-qs(b,-s,-be,-a,pl+1);un(b,m,s,ov)
  if x>=be:return x
  if x>a:a=x
 return a
def sr(b,s,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>LIM:raise B
 if nc>=40:return 0
 if d<=0:return qs(b,s,a,be,pl)
 ms,cp=gen(b,s)
 if not ms:return-100000+pl
 k=(bytes(b),s,nc);e=T.get(k);bm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
  bm=e[3]
 ms.sort(key=lambda m:-sc(b,m,s))
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 for k in K[pl]:
  if k in ms:ms.remove(k);ms.insert(0,k)
 a0=a;f=2;bv=-100000
 for m in ms:
  ov=mk(b,m,s);x=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1]else nc+1);un(b,m,s,ov)
  if x>bv:bv=x;bm=m
  if x>a:a=x
  if a>=be:
   f=1
   if not m[1]:K[pl][1]=K[pl][0];K[pl][0]=m
   break
 else:f=0 if bv>a0 else 2
 T[k]=(d,f,bv,bm);return bv
def ch(b,s,nc):
 ms,cp=gen(b,s)
 if len(ms)==1:return ms[0]
 N[0]=0;T.clear();best=ms[0]
 for d in range(1,14):
  try:
   ms.sort(key=lambda m:-sc(b,m,s));a=-100000;bm=None
   for m in ms:
    ov=mk(b,m,s);x=-sr(b,-s,d-1,-100000,-a,1,0 if m[1]else nc+1);un(b,m,s,ov)
    if x>a:a=x;bm=m
   best=bm
  except B:break
 return best
MP=[0,1,2,3,4]
def nm(q):
 r=q>>2;return F[(q&3)*2+(r&1)]+str(r+1)
def req(p,body):
 global C
 for _ in range(2):
  try:
   C.request("POST",p,json.dumps(body),{"content-type":"application/json"})
   r=C.getresponse();d=r.read()
   if r.status>399:raise Exception
   return json.loads(d)
  except Exception:
   C=HTTPConnection(H,P)
 raise RuntimeError
while 1:
 g=req("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  z=g["position"].split();b=bytearray(MP[".bBwW".find(c)]for c in z[0]);s=1 if z[1]=="b"else-1;nc=int(z[2])
  mv="".join(nm(q)for q in ch(b,s,nc)[0])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=req("/move",{"game":g["game"],"move":mv})
