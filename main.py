import os,json,urllib.request
NB=[]
for s in range(32):
 r=s//4;f=2*(s%4)+2-(r&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  t.append(4*a+((b-1)//2 if a&1 else b//2-1)if 0<=a<8 and 0<b<9 else -1)
 NB.append(tuple(t))
T={}
K=[[None,None]for _ in range(64)]
N=[0]
B=20000
def drs(p):
 return(0,1,2,3)if p*p==4 else(0,1)if p>0 else(2,3)
def cp(b,s,p,sd,pa,cs):
 for j in drs(p):
  t=NB[s][j]
  if t<0:continue
  q=b[t]
  if q and(q>0)!=(sd>0):
   l=NB[t][j]
   if l>=0 and not b[l]:
    b[s]=0;b[t]=0;b[l]=p;n=len(cs)
    if(p==1 and l//4==7)or(p==-1 and l//4==0):
     b[l]=p*2;cs.append(pa+(l,))
    else:
     cp(b,l,p,sd,pa+(l,),cs)
     if len(cs)==n:cs.append(pa+(l,))
    b[s]=p;b[t]=q;b[l]=0
def gn(b,sd):
 cs=[]
 for s in range(32):
  p=b[s]
  if p and(p>0)==(sd>0):cp(b,s,p,sd,(s,),cs)
 if cs:return cs
 ms=[]
 for s in range(32):
  p=b[s]
  if p and(p>0)==(sd>0):
   for j in drs(p):
    t=NB[s][j]
    if t>=0 and not b[t]:ms.append((s,t))
 return ms
def jm(a,z):
 for j in range(4):
  t=NB[a][j]
  if t>=0 and NB[t][j]==z:return t
def ap(b,mv):
 s=mv[0];p=b[s];b[s]=0;c=[]
 for a,z in zip(mv,mv[1:]):
  if abs(z-a)>5:
   m=jm(a,z);c.append((m,b[m]));b[m]=0
 e=mv[-1];k=(p==1 and e//4==7)or(p==-1 and e//4==0)
 b[e]=p*2 if k else p
 return(s,e,c,p,k)
def un(b,u):
 s,e,c,p,k=u;b[e]=0;b[s]=p
 for m,q in c:b[m]=q
def ev(b,sd):
 s=0;m=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=1 if p>0 else -1
   if p*p==1:
    v=100+5*(r if p>0 else 7-r)
    if(p>0 and r==0)or(p<0 and r==7):v+=8
    ds=(0,1)if p>0 else(2,3)
   else:v=300;ds=(0,1,2,3)
   for j in ds:
    t=NB[i][j]
    if t>=0 and not b[t]:m+=f
   s+=f*v
 return sd*(s+4*m)
class A(Exception):pass
def qs(b,sd,al,be,pl):
 v=ev(b,sd)
 if v>=be:return be
 if v>al:al=v
 if pl>48:return al
 ms=gn(b,sd)
 if not ms:return-10000+pl
 if abs(ms[0][1]-ms[0][0])<=5:return al
 for mv in od(b,sd,ms,pl):
  u=ap(b,mv);v=-qs(b,-sd,-be,-al,pl+1);un(b,u)
  if v>al:al=v
  if al>=be:break
 return al
def sr(b,sd,dep,al,be,pl):
 N[0]+=1
 if N[0]>B:raise A
 k=(tuple(b),sd);e=T.get(k)
 if e and e[0]>=dep:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
 if dep<=0:return qs(b,sd,al,be,pl)
 ms=gn(b,sd)
 if not ms:return-10000+pl
 a0=al;bv=-10**9;bm=None
 for mv in od(b,sd,ms,pl):
  u=ap(b,mv);v=-sr(b,-sd,dep-1+(len(ms)<2 and abs(mv[1]-mv[0])>5 and pl<32),-be,-al,pl+1);un(b,u)
  if v>bv:bv=v;bm=mv
  if v>al:al=v
  if al>=be:
   if abs(mv[1]-mv[0])<=5:K[pl][1]=K[pl][0];K[pl][0]=mv
   break
 T[k]=(dep,2 if bv<=a0 else 1 if bv>=be else 0,bv,bm)
 return bv
def od(b,sd,ms,pl):
 e=T.get((tuple(b),sd));bm=e[3]if e else None;k=K[pl]
 def f(mv):
  c=0
  if abs(mv[1]-mv[0])>5:
   q=b[jm(mv[0],mv[1])];c=300 if q*q==4 else 100
  return(mv!=bm,mv not in k,-c)
 return sorted(ms,key=f)
def ch(b,sd):
 N[0]=0;b=b[:]
 if len(T)>60000:T.clear()
 ms=gn(b,sd);best=None
 if not ms:return None
 try:
  for dep in range(1,32):
   al=-10**9;bv=-10**9;bm=None
   for mv in od(b,sd,ms,0):
    u=ap(b,mv);v=-sr(b,-sd,dep-1,-10**9,-al,1);un(b,u)
    if v>bv:bv=v;bm=mv
    if v>al:al=v
   if bm:best=bm
 except A:pass
 return best
def ps(po):
 b=[0]*32
 for i,ch in enumerate(po[:32]):
  if ch!='.':b[(7-i//4)*4+i%4]={'b':-1,'B':-2,'w':1,'W':2}[ch]
 return b,1 if ' w ' in po else -1
def nm(mv):
 o=''
 for s in mv:
  r=s//4;k=s%4;rk=8-r;f=2*k+1 if r&1 else 2*k+2
  o+=chr(96+f)+str(rk)
 return o
def run():
 U=os.environ['MAKEFUN_ENV_URL']
 def po(p,d):
  q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
  with urllib.request.urlopen(q,timeout=9)as x:return json.load(x)
 while 1:
  g=po('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   b,sd=ps(g['position'])
   if not gn(b,sd):
    po('/resign',{'game':g['game']});break
   g=po('/move',{'game':g['game'],'move':nm(ch(b,sd))})
if __name__=='__main__':
 if 'MAKEFUN_ENV_URL' in os.environ:run()
