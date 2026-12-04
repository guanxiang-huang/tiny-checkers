import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
N=[F[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)]
ST=[[] for _ in range(32)];JP=[[] for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-a%2)//2;ST[i].append(j)
   c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:JP[i].append((c*4+(d-c%2)//2,j))
def gen(b,s):
 C=[]
 def wk(p,bb,pa,cp,kg):
  fd=0
  for t,m in JP[p]:
   if bb[t] or bb[m]*s>=0:continue
   if not kg and (t//4-p//4)*s<=0:continue
   fd=1
   if not kg and (t//4==7 if s>0 else t//4==0):C.append((pa+(t,),cp+(m,)));continue
   nb=bb[:];nb[m]=0;nb[p]=0;nb[t]=bb[p];wk(t,nb,pa+(t,),cp+(m,),kg)
  if not fd and cp:C.append((pa,cp))
 for i,p in enumerate(b):
  if p*s>0:wk(i,b,(i,),(),p==2*s)
 if C:return C
 O=[]
 for i,p in enumerate(b):
  if p*s>0:
   for t in ST[i]:
    if b[t]==0 and (p==2*s or (t//4-i//4)*s>0):O.append(((i,t),()))
 return O
def do(b,m,s):
 n=b[:];pa,cp=m;q=n[pa[0]];n[pa[0]]=0
 for c in cp:n[c]=0
 z=pa[-1]
 if q==s and (z//4==7 if s>0 else z//4==0):q=2*s
 n[z]=q
 return n
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+r%2;c=3-abs(2*f-7)//2
   if p==1:v=100+7*r+c
   elif p==-1:v=100+7*(7-r)+c
   else:v=240+c+3-abs(r-3)
   t+=v if p>0 else -v
 return t*s
T={};ND=[0];LIM=12000
class AB(Exception):pass
def S(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 ms=gen(b,s)
 if not ms:return -9999+pl
 if d<=0:
  cp=[x for x in ms if x[1]]
  if not cp:return ev(b,s)
  w=-10**9
  for x in cp:
   v=-S(do(b,x,s),-s,0,-be,-a,pl+1)
   if v>w:w=v
   if w>a:a=w
   if a>=be:break
  return w
 k=(tuple(b),s,d);e=T.get(k);a0=a
 if e:
  fl,v=e
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=a:return v
  if fl==1 and v>a:a=v
  if fl==2 and v<be:be=v
 ms.sort(key=lambda x:-len(x[1]));w=-10**9;fl=2
 for x in ms:
  v=-S(do(b,x,s),-s,d-1,-be,-a,pl+1)
  if v>w:w=v
  if w>a:a=w;fl=0
  if a>=be:fl=1;break
 if w<=a0:fl=2
 if len(T)>100000:T.clear()
 T[k]=(fl,w)
 return w
def choose(pos,legal):
 if len(legal)==1:return legal[0]
 p=pos.split();b=[0]*32
 for i,ch in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if p[1]=='b' else -1
 nm={''.join(N[i] for i in x[0]):x for x in gen(b,s)}
 ND[0]=0;T.clear();best=legal[0];od=list(legal)
 try:
  for d in (2,4,6,8):
   cv=-10**9;cb=best
   for lm in od:
    x=nm.get(lm)
    if x is None:continue
    v=-S(do(b,x,s),-s,d-1,-10**9,10**9,1)
    if v>cv:cv=v;cb=lm
   best=cb;od=[best]+[m for m in od if m!=best]
 except AB:pass
 return best
def post(q,y):
 r=urllib.request.Request(U+q,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as z:return json.load(z)
def main():
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   try:mv=choose(g["position"],g["legal_moves"])
   except Exception:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
  print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
 print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
if __name__=="__main__":
 if not U:sys.exit("MAKEFUN_ENV_URL is not set")
 main()
