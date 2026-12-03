import os,json,urllib.request as u
N=[];J=[];P=[]
for s in range(32):
 r=s//4;c=(s%4)*2+(r%2==0);n=[];j=[];p=[]
 for d in(-1,1):
  for e in(-1,1):
   a,b=r+d,c+e
   if 0<=a<8 and 0<=b<8:
    n.append((a*4+b//2,d,e));f,g=r+2*d,c+2*e
    if 0<=f<8 and 0<=g<8:j.append((a*4+b//2,f*4+g//2,d,e))
 for e in(-1,1):
  k=1
  while 0<=r+k<8 and 0<=c+k*e<8:p.append((r+k)*4+(c+k*e)//2);k+=1
 N.append(n);J.append(j);P.append(p)
W=[[31-t for t in P[31-s]]for s in range(32)]
def M(v):return ''.join(chr(98+(s%4)*2-(s//4)%2)+str(8-s//4) for s in v)
def A(s):return[(8-int(s[i+1]))*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)]
def I():return[1]*12+[0]*8+[-1]*12
def Y(a,z):
 r=a//4;c=(a%4)*2+(r%2==0);t=z//4;d=(z%4)*2+(t%2==0)
 return((r+t)//2)*4+((c+d)//2)//2
def j(m):return abs(m[0]//4-m[1]//4)==2
def U(b,s,d,p,o):
 v=b[s];m=abs(v)==1;f=0
 for q,l,dr,dc in J[s]:
  if m and dr!=d:continue
  if b[q]*d<0 and b[l]==0:
   x=b[q];b[s]=b[q]=0;b[l]=v
   if m and l//4==(7,0)[d<0]:o.append(p+[l])
   elif not U(b,l,d,p+[l],o):o.append(p+[l])
   f=1;b[s]=v;b[q]=x;b[l]=0
 return f
def G(b,d):
 c=[]
 [U(b,s,d,[s],c) for s in range(32) if b[s]*d>0]
 if c:return c
 return[[s,t] for s in range(32) if b[s]*d>0 for t,dr,dc in N[s] if b[t]==0 and(abs(b[s])>1 or dr==d)]
def V(b,m):
 p=b[m[0]];b[m[0]]=0;n=0
 for a,z in zip(m,m[1:]):
  if abs(a//4-z//4)==2:b[Y(a,z)]=0;n+=1
  b[z]=p
 if abs(p)==1 and m[-1]//4==(7,0)[p<0]:b[m[-1]]=2 if p>0 else -2
 return n
def S(b,m,d=None):
 if d is None:
  c=b[:];V(c,m);return c
 return V(b,m),b
def F(b,d):
 t=0
 for s,v in enumerate(b):
  if v:
   g=(1,-1)[v<0];r=s//4;k=abs(v)==2
   if k:e=320
   else:
    a=(r,7-r)[v<0];e=100+10*a+8*(a==0)+12*(a==6)
    f=(1,-1)[v<0];e+=20*all(b[q]*g>=0 for q in(P[s] if v>0 else W[s]))
   m=sum(1 for q,dr,dc in N[s] if b[q]==0 and(k or dr==f))
   t+=g*(e+3*m)
 return t*d
class X(Exception):pass
T={};K=0;D=2e4;L={};H={}
def O(v,t,y,b,d):
 def k(m):
  if m==t:return 100000
  if j(m):return 1000+abs(b[Y(m[0],m[1])])*100
  if m in L.get(y,()):return 500
  return H.get((m[0],m[1]),0)
 return sorted(v,key=k,reverse=True)
def Q(b,d,a,e):
 s=F(b,d)
 if s>=e:return e
 if s>a:a=s
 for m in G(b,d):
  if not j(m):continue
  v=-Q(S(b,m),-d,-e,-a)
  if v>=e:return e
  if v>a:a=v
 return a
def E(b,d,f,a,e,y):
 global K
 K+=1
 if K>D:raise X
 k=(tuple(b),d);t=T.get(k);v=None
 if t is not None and t[0]>=f:
  v=t[3]
  if t[2]==0:return t[1]
  if t[2]==1:
   if t[1]>=e:return t[1]
   if t[1]>a:a=t[1]
  else:
   if t[1]<=a:return t[1]
   if t[1]<e:e=t[1]
  if a>=e:return t[1]
 a0=a;z=e
 if f<=0:
  w=Q(b,d,a,e)
  h=1 if w>=z else(2 if w<=a0 else 0)
  if len(T)>2e5:T.clear()
  T[k]=(0,w,h,None)
  return w
 m=G(b,d)
 if not m:return -1e5+y
 m=O(m,v,y,b,d)
 s=-1e6;o=None
 for mv in m:
  w=-E(S(b,mv),-d,f-1,-e,-a,y+1)
  if w>s:s,o=w,mv
  if w>a:a=w
  if a>=e:
   if not j(mv):
    x=L.setdefault(y,[])
    if mv not in x:
     x.insert(0,mv);del x[2:]
    H[(mv[0],mv[1])]=H.get((mv[0],mv[1]),0)+f*f
   break
 h=2 if s<=a0 else(1 if s>=z else 0)
 if len(T)>2e5:T.clear()
 T[k]=(f,s,h,o)
 return s
def C(b,d,n=D):
 global K,D,L,H
 D=n;K=0;L={};H={}
 s=None;g=0;f=1
 while f<65:
  try:
   m=G(b,d)
   if not m:break
   t=T.get((tuple(b),d));v=t and t[3]
   m=O(m,v,0,b,d)
   a=w=-1e6;x=None
   for mv in m:
    y=-E(S(b,mv),-d,f-1,-1e6,-a,1)
    if y>w:w,x=y,mv
    if y>a:a=y
  except X:break
  if x is None:break
  s,g=x,f;f+=1
 if s is None:return(G(b,d) or[None])[0],0
 return s,g
initial_board=I;gen_moves=G;move_name=M;parse_move=A;apply_move=S;choose_move=C
if __name__=='__main__':
 _u=os.environ['MAKEFUN_ENV_URL']
 def p(o,q):
  r=u.Request(_u+o,json.dumps(q).encode(),{'Content-Type':'application/json'})
  with u.urlopen(r,timeout=9) as y:return json.load(y)
 def q(o):
  a,s,_=o.split();h={'.':0,'b':-1,'B':-2,'w':1,'W':2}
  return[h[a[28-(j//4)*4+j%4]] for j in range(32)],1 if s=='w' else -1
 g=p('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='over':g=p('/game',{});continue
  b,d=q(g['position']);m,_=C(b,d)
  if m is None:g=p('/resign',{'game':g['game']})
  else:g=p('/move',{'game':g['game'],'move':M(m)})
