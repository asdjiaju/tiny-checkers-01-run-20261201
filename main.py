import json,os,sys,urllib.request as u,urllib.error as x
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode())
 return json.load(u.urlopen(r))
F="abcdefgh";D=((1,1),(-1,1),(1,-1),(-1,-1))
N=[[] for _ in range(32)];J=[[] for _ in range(32)]
V=(0,2,4,7,11,16,24,0);A=[];B=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(a,b) in enumerate(D):
  y,z=f+a,r+b
  if 0<=y<8 and 0<=z<8:
   N[i].append((d,z*4+y//2));X,Y=f+2*a,r+2*b
   if 0<=X<8 and 0<=Y<8:J[i].append((d,z*4+y//2,Y*4+X//2))
 c=(6710784>>i)&1;A.append(100+V[r]+3*(r==0)+2*c);B.append(160+3*c)
W=[A[(7-i//4)*4+i%4] for i in range(32)];K=[B[(7-i//4)*4+i%4] for i in range(32)]
MATE=100000
def g(om,ok,em,ek,sd):
 if sd==0:VA,VB,OA,OB=A,B,W,K;fw,fr=(0,1),7
 else:VA,VB,OA,OB=W,K,A,B;fw,fr=(2,3),0
 oc=om|ok|em|ek;mv=[];pc=om|ok;P=[s for s in range(32) if pc>>s&1]
 def dfs(cur,o2,cp,pa,gn):
  aj=False
  for d,mid,ld in J[cur]:
   if (kg or d in fw) and o2>>mid&1 and not ot>>mid&1 and not o2>>ld&1:
    aj=True;cr=ld//4==fr and not kg
    gn2=gn+(OA[mid] if em>>mid&1 else OB[mid])+((VB[ld] if cr else VT[ld])-VT[cur])
    if cr:mv.append((pa+(ld,),cp|(1<<mid),gn2))
    else:dfs(ld,o2^(1<<cur)^(1<<ld)^(1<<mid),cp|(1<<mid),pa+(ld,),gn2)
  if not aj and len(pa)>1:mv.append((pa,cp,gn))
 for s in P:
  kg=(ok>>s)&1;VT=VB if kg else VA;ot=pc^(1<<s);dfs(s,oc,0,(s,),0)
 if mv:return mv
 for s in P:
  kg=(ok>>s)&1;VT=VB if kg else VA
  for d,t in N[s]:
   if (kg or d in fw) and not oc>>t&1:mv.append(((s,t),0,((VB[t] if not kg and t//4==fr else VT[t])-VT[s])))
 return mv
def evp(bm,bk,wm,wk,sd):
 t=sum(A[i] if bm>>i&1 else B[i] if bk>>i&1 else -W[i] if wm>>i&1 else -K[i] if wk>>i&1 else 0 for i in range(32))
 return t if sd==0 else -t
def ps(po):
 f=po.split();v=[0]*4
 for i,c in enumerate(f[0]):
  if c!='.':v["bBwW".index(c)]|=1<<i
 return *v,0 if f[1]=='b' else 1,int(f[2])
class Ab(Exception):pass
class E:
 def __init__(s,b=20000):s.b=b;s.n=0;s.l=b;s.t={}
 def ap(s,om,ok,em,ek,sd,m):
  p,c,g=m;f,t=p[0],p[-1];Q,T=1<<f,1<<t
  if ok>>f&1:nk=ok^Q^T;nm=om
  elif t//4==7-7*sd:nm=om^Q;nk=ok|T
  else:nm=om^Q^T;nk=ok
  return em&~c,ek&~c,nm,nk
 def sr(s,om,ok,em,ek,ev,sd,dep,al,be,pl,nc):
  s.n+=1
  if s.n>s.l:raise Ab
  if nc>=40:return 0
  mv=g(om,ok,em,ek,sd)
  if not mv:return -MATE+pl
  if pl>=400:return 0
  k=(om,ok,em,ek,nc);en=s.t.get(k);bs=None
  if en and en[0]>=dep:
   _,v,fl,_=en
   if fl==0:return v
   al,be=(max(al,v),be) if fl==1 else (al,min(be,v))
   if al>=be:return v
  if dep<=0:
   if mv[0][1]==0:return ev
   if dep<-14:return ev
  mv.sort(key=lambda x:-x[2])
  if en:mv.sort(key=lambda x:x[0]!=en[3])
  a0=al;vl=-MATE
  for m in mv:
   v=-s.sr(*s.ap(om,ok,em,ek,sd,m),-(ev+m[2]),1-sd,dep-1,-be,-al,pl+1,0 if m[1] else nc+1)
   if v>vl:vl=v;bs=m[0]
   if vl>al:al=vl
   if al>=be:break
  if abs(vl)<MATE-1000:
   if len(s.t)>300000:s.t.clear()
   s.t[k]=(dep,vl,2*(vl<=a0)+(vl>=be),bs)
  return vl
 def best(s,om,ok,em,ek,ev,sd,pl,nc,mp=0):
  mv=g(om,ok,em,ek,sd)
  if len(mv)==1:return mv[0]
  mv.sort(key=lambda x:-x[2]);bs=mv[0];ba=s.b
  s.l=ba//2 if mp>500 else ba;s.n=0
  try:
   for dep in range(1,13):
    al,be=-MATE,MATE;vl=-MATE;cb=None
    mv.remove(bs);mv.insert(0,bs)
    for m in mv:
     v=-s.sr(*s.ap(om,ok,em,ek,sd,m),-(ev+m[2]),1-sd,dep-1,-be,-al,pl+1,0 if m[1] else nc+1)
     if v>vl:vl=v;cb=m
     if v>al:al=v
     if al>=be:break
    if cb is not None:bs=cb
  except Ab:pass
  return bs
if __name__=="__main__":
 en=E();mp=0
 while True:
  G=post("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   bm,bk,wm,wk,sd,nc=ps(G["position"]);ev=evp(bm,bk,wm,wk,sd)
   om,ok,em,ek=(bm,bk,wm,wk) if sd==0 else (wm,wk,bm,bk)
   m=en.best(om,ok,em,ek,ev,sd,G["plies"],nc,mp)
   ms="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in m[0])
   if ms not in G["legal_moves"]:ms=G["legal_moves"][0]
   Z={"game":G["game"],"move":ms}
   try:G=post("/move",Z)
   except x.HTTPError:Z["move"]=G["legal_moves"][0];G=post("/move",Z)
   mp+=1
  print(G['game'],G['outcome'],file=sys.stderr)
