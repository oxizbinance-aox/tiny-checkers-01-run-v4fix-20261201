import os,json,http.client as t
f=int.bit_count
A=0x101010101010101
G=A<<7
P=[0,0,1,3,5,7,11,0]
M=10**5
T={}
K=[[0,0]for _ in[0]*16]
Y=[0]*4096
Z=[0]
class X(Exception):pass
def I(x):
 while x:
  y=x&-x;x^=y;yield y.bit_length()-1
def C(a,b,c,d,B):
 V=[]
 def D(a,b,c,d,s,k,p,q):
  u=[];o=a|b|c|d;e=c|d if B else a|b;w=s%8
  for z in(7,9,-9,-7):
   if k or(z>0)==B:
    L=s+2*z;y=s+z
    if 0<=L<64 and abs(L%8-w)==2 and e>>y&1 and not o>>L&1:u.append((L,y))
  if not u:
   if len(p)>1:V.append((p,q,0))
   return
  for L,m in u:
   g,h,i,j=a,b,c,d
   if B:
    i&=~(1<<m);j&=~(1<<m)
    if k:h&=~(1<<s);h|=1<<L
    else:g&=~(1<<s);g|=1<<L
   else:
    g&=~(1<<m);h&=~(1<<m)
    if k:j&=~(1<<s);j|=1<<L
    else:i&=~(1<<s);i|=1<<L
   x=q|1<<m
   if not k and L//8==7*B:V.append((p+(L,),x,1))
   else:D(g,h,i,j,L,k,p+(L,),x)
 for x,k in((a,0),(b,1))if B else((c,0),(d,1)):
  for s in I(x):D(a,b,c,d,s,k,(s,),0)
 return V
def Q(a,b,c,d,B):
 O=a|b|c|d;V=[]
 for x,k in((a if B else c,0),(b if B else d,1)):
  for s in I(x):
   w=s%8
   for z in(7,9,-9,-7):
    if k or(z>0)==B:
     u=s+z
     if 0<=u<64 and abs(u%8-w)==1 and not O>>u&1:V.append(((s,u),0,(1-k)*(u//8==7*B)))
 return V
def L(a,b,c,d,B):
 v=C(a,b,c,d,B)
 return sorted(v,key=lambda m:(-f(m[1]),-m[2]))if v else Q(a,b,c,d,B)
def W(a,b,c,d,B,m):
 if not B:a,b,c,d=c,d,a,b
 p,q,r=m;u,v=p[0],p[-1]
 c&=~q;d&=~q
 if b>>u&1:b&=~(1<<u);b|=1<<v
 elif r:a&=~(1<<u);b|=1<<v
 else:a&=~(1<<u);a|=1<<v
 if not B:a,b,c,d=c,d,a,b
 return a,b,c,d
def E(a,b,c,d,B):
 m=100*(f(a)-f(c))+175*(f(b)-f(d));s=m
 for x,z,t in((a,1,0),(c,-1,0),(b,1,1),(d,-1,1)):
  for q in I(x):
   if z<0:q^=56
   s+=z*((P[q//8]+(24>>q%8&1))if t==0 else(6-max(abs(q%8*2-7),abs(q//8*2-7)))//2)
 s+=5*f(a&85)-5*f(c>>56)
 O=a|b|c|d;n=f(O)
 if n<=8:s+=m*(8-n)//4
 F=~O%(1<<64);u=v=0
 for x in((a&~A)<<7,(a&~G)<<9,(b&~A)<<7,(b&~G)<<9,(b&~G)>>7,(b&~A)>>9):u+=f(x&F)
 for x in((c&~G)>>7,(c&~A)>>9,(d&~A)<<7,(d&~G)<<9,(d&~G)>>7,(d&~A)>>9):v+=f(x&F)
 return(s+3*(u-v))*(B*2-1)
def R(a,b,c,d,B,l,h,n):
 Z[0]+=1
 if Z[0]>4500:raise X
 if n>=40:return 0
 e=E(a,b,c,d,B);l=max(l,e)
 if l>=h:return h
 v=C(a,b,c,d,B)
 if not v:v=[m for m in Q(a,b,c,d,B) if m[2]]
 for m in v:
  w,x,y,z=W(a,b,c,d,B,m)
  s=-R(w,x,y,z,not B,-h,-l,(n+1)*(not m[1]))
  if s>l:l=s
  if l>=h:break
 return l
def H(a,b,c,d,B,p,l,h,y,n):
 Z[0]+=1
 if Z[0]>4500:raise X
 if n>=40:return 0
 k=(a,b,c,d,B,n)
 e=T.get(k)
 if e and e[0]>=p:
  if e[1]==0:return e[2]
  if e[1]==1:l=max(l,e[2])
  if e[1]==2:h=min(h,e[2])
  if l>=h:return e[2]
 v=L(a,b,c,d,B)
 if not v:return y-M
 if p<=0:return R(a,b,c,d,B,l,h,n)
 v.sort(key=lambda m:-(((1<<30)if e and m[0]==e[3]else 0)+(1048576+1000*f(m[1])+500*m[2]if m[1]else 65536 if m[0]in K[y]else Y[m[0][0]*64+m[0][-1]])))
 q=v[0];a0=l
 for m in v:
  w,x,j,z=W(a,b,c,d,B,m)
  s=-H(w,x,j,z,not B,p-1,-h,-l,y+1,(n+1)*(not m[1]))
  if s>l:l=s;q=m
  if l>=h:
   if not m[1]:
    if K[y][0]!=m[0]:K[y][1]=K[y][0];K[y][0]=m[0]
    Y[m[0][0]*64+m[0][-1]]+=p*p
   break
 T[k]=(p,(l>=h)+2*(l<=a0),l,q[0])
 return l
def S(pos):
 N=[0,0,0,0];s=pos.split()
 for i,ch in enumerate(s[0]):
  if ch>'.':
   r=i//4;N['bBwW'.find(ch)]|=1<<r*8+(i%4)*2+(r&1)
 a,b,c,d=N;B=s[1]=='b';n=int(s[2])
 v=L(a,b,c,d,B)
 J=lambda p:"".join(chr(97+q%8)+str(q//8+1)for q in p)
 if len(v)==1:return J(v[0][0])
 w=v[0]
 for p in range(11):
  Z[0]=0
  try:
   o=[]
   for m in v:
    e,f,g,i=W(a,b,c,d,B,m)
    o.append((-H(e,f,g,i,not B,p,-M,M,1,(n+1)*(not m[1])),m))
   o.sort(key=lambda z:-z[0])
   w=o[0][1];v=[x[1]for x in o]
  except X:break
 return J(w[0])
U=os.getenv("MAKEFUN_ENV_URL")
N=t.HTTPConnection(U.split("/")[2],timeout=9)
def D(p,y):
 N.request("POST",p,json.dumps(y),{"Content-Type":"application/json"})
 r=N.getresponse();return r.status,json.load(r)
while 1:
 s,g=D("/game",{})
 if g["status"]=="done":break
 h=g["game"]
 while g["status"]=="your_move":
  l=g["legal_moves"]
  try:m=S(g["position"])
  except:m=l[0]
  if m not in l:m=l[0]
  s,g=D("/move",{"game":h,"move":m})
  if s>=400:
   s,g=D("/move",{"game":h,"move":l[0]})
