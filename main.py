import json,os,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
L="abcdefgh"
G=[]
for i in range(32):
 y,x=i//4,(i%4)*2+(i//4)%2
 q=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  m,n=y+a,x+b
  q.append(m*4+n//2 if 0<=m<8 and 0<=n<8 else -1)
 G.append(q)
M=[100+6*(i//4)+8*(i<4) for i in range(32)]
W=[100+6*(7-i//4)+8*(i>27) for i in range(32)]
D={"b":(0,1),"w":(2,3),"B":(0,1,2,3),"W":(0,1,2,3)}
F=("wW","bB")
N=[0]
T={}
H={}
class X(Exception):pass
def J(b,s,f,p,c,o):
 q=b[s]
 for d in D[q]:
  m=G[s][d]
  if m>=0 and b[m] in f:
   l=G[m][d]
   if l>=0 and b[l]==".":
    t=b[m];b[m]=".";b[s]=".";b[l]=q
    u,v=p+(l,),c+(m,)
    if(q=="b" and l//4==7)or(q=="w" and l//4==0):o.append((u,v))
    else:
     n=len(o);J(b,l,f,u,v,o)
     if len(o)==n:o.append((u,v))
    b[m]=t;b[s]=q;b[l]="."
def g(b,s,k=0):
 f=F[s];c=[];q=[]
 for i in range(32):
  p=b[i]
  if p=="." or p in f:continue
  n=len(c);J(b,i,f,(i,),(),c)
  if not k and len(c)==n:
   for d in D[p]:
    m=G[i][d]
    if m>=0 and b[m]==".":q.append(((i,m),()))
 return c or q
def a(b,m):
 n=b[:];p=n[m[0][0]];n[m[0][0]]="."
 for c in m[1]:n[c]="."
 l=m[0][-1]
 if p=="b" and l//4==7:p="B"
 elif p=="w" and l//4==0:p="W"
 n[l]=p
 return n
def e(b):
 s=n=0
 for i,p in enumerate(b):
  if p=="b":s+=M[i];n+=1
  elif p=="B":s+=175;n+=1
  elif p=="w":s-=W[i];n+=1
  elif p=="W":s-=175;n+=1
 return s+s*(24-n)//48
def S(b,s,d,l,h,p):
 N[0]+=1
 if N[0]>25000:raise X
 k="".join(b)+str(s)
 z=T.get(k)
 if z and z[0]>=d and(z[3]==0 or(z[3]==1 and z[1]>=h)or(z[3]==2 and z[1]<=l)):return z[1]
 o=l
 if d<=0:
  m=g(b,s,1)
  if not m:return e(b) if s==0 else -e(b)
 else:
  m=g(b,s)
  if not m:return -10000+p
 m.sort(key=lambda x:(-len(x[1]),-H.get((x[0][0],x[0][-1]),0)))
 if z and z[2] in m:m.remove(z[2]);m.insert(0,z[2])
 u=-10**9;y=m[0];f=1
 for x in m:
  n=a(b,x)
  if f:v=-S(n,1-s,d-1,-h,-l,p+1);f=0
  else:
   v=-S(n,1-s,d-1,-l-1,-l,p+1)
   if l<v<h:v=-S(n,1-s,d-1,-h,-l,p+1)
  if v>u:u,y=v,x
  if u>l:l=u
  if l>=h:
   H[(x[0][0],x[0][-1])]=H.get((x[0][0],x[0][-1]),0)+d*d
   break
 if len(T)<40000:T[k]=(d,u,y,0 if o<u<h else 1 if u>=h else 2)
 return u
def C(b,s):
 m=g(b,s)
 if len(m)==1:return m[0]
 m.sort(key=lambda x:(-len(x[1]),not((b[x[0][0]]=="b" and x[0][-1]//4==7)or(b[x[0][0]]=="w" and x[0][-1]//4==0))))
 y=m[0];N[0]=0
 for d in(2,4,6,8,10,12,14,16,18,20):
  try:
   u=-10**9;z=y;l=-10**9
   for x in m:
    v=-S(a(b,x),1-s,d-1,-10**9,-l,1)
    if v>u:u,z=v,x
    if v>l:l=v
   y=z;m.remove(z);m.insert(0,z)
  except X:break
 return y
def P(t,o):
 q=r.Request(U+t,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 return json.load(r.urlopen(q))
while 1:
 d=P("/game",{})
 if d.get("status")=="done":break
 T.clear();H.clear()
 while d.get("status")=="your_move":
  b=list(d["position"].split()[0]);s=0 if d["colour"]=="black" else 1
  try:
   v=C(b,s);d=P("/move",{"game":d["game"],"move":"".join(L[(i%4)*2+i//4%2]+str(i//4+1) for i in v[0])})
  except Exception:
   d=P("/move",{"game":d["game"],"move":d["legal_moves"][0]})
 print("game",d["game"],d["outcome"],"by",d["reason"])
print("done:",d.get("wins"),"won,",d.get("draws"),"drawn,",d.get("losses"),"lost")
