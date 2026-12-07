import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(u.urlopen(r))
D=(9,7,-7,-9);F=((9,7),(-7,-9));L=(7,0);A=(0,3,7,12,18,26,36,50)
Y=[max(0,3-max(abs(x//8-3),abs(x%8-3)))for x in range(64)]
N=[0];B=[16000];T={};H={}
def bt(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def ob(q,d):
 return(q&7<7 if d in(9,-7)else q&7>0)and 0<=q+d<64
def C(bm,bk,wm,wk,s,q,g,p,t,o):
 om=(bm,wm)[1-s];ok=(bk,wk)[1-s];oc=bm|bk|wm|wk;f=0
 for d in D if g else F[s]:
  if not ob(q,d):continue
  m=q+d
  if not(om|ok)>>m&1:continue
  l=q+2*d
  if l<0 or l>63 or oc>>l&1 or abs((l&7)-(q&7))!=2:continue
  f=1;n=[bm,bk,wm,wk]
  if om>>m&1:n[2-2*s]&=~(1<<m)
  else:n[3-2*s]&=~(1<<m)
  if g:n[2*s+1]&=~(1<<q);n[2*s+1]|=1<<l
  else:
   n[2*s]&=~(1<<q)
   if l>>3==L[s]:n[2*s+1]|=1<<l;o.append((p+(l,),t+(m,)));continue
   n[2*s]|=1<<l
  C(n[0],n[1],n[2],n[3],s,l,g,p+(l,),t+(m,),o)
 if not f and t:o.append((p,t))
def G(st):
 bm,bk,wm,wk,s,q=st;om=(bm,wm)[s];ok=(bk,wk)[s];o=[]
 for x in bt(om|ok):C(bm,bk,wm,wk,s,x,(ok>>x)&1==1,(x,),(),o)
 return o
def Q(st):
 bm,bk,wm,wk,s,q=st;om=(bm,wm)[s];ok=(bk,wk)[s];oc=bm|bk|wm|wk;o=[]
 for x in bt(om):
  for d in F[s]:
   if ob(x,d):
    l=x+d
    if not oc>>l&1:o.append(((x,l),()))
 for x in bt(ok):
  for d in D:
   if ob(x,d):
    l=x+d
    if not oc>>l&1:o.append(((x,l),()))
 return o
def M(st):
 c=G(st);return c or Q(st)
def Ap(st,mv):
 bm,bk,wm,wk,s,q=st;p,t=mv;n=[bm,bk,wm,wk];a,z=p[0],p[-1]
 if n[2*s+1]>>a&1:n[2*s+1]&=~(1<<a);n[2*s+1]|=1<<z
 else:
  n[2*s]&=~(1<<a)
  if z>>3==L[s]:n[2*s+1]|=1<<z
  else:n[2*s]|=1<<z
 for x in t:
  if n[2-2*s]>>x&1:n[2-2*s]&=~(1<<x)
  else:n[3-2*s]&=~(1<<x)
 return n[0],n[1],n[2],n[3],1-s,0 if t else q+1
def V(st):
 bm,bk,wm,wk,s,q=st;c=0
 for x in bt(bm):c+=100+A[x>>3]
 for x in bt(wm):c-=100+A[7-(x>>3)]
 for x in bt(bk):c+=175+2*Y[x]
 for x in bt(wk):c-=175+2*Y[x]
 c+=4*(bm&85).bit_count()-4*(wm>>56&85).bit_count()
 return c if s==0 else -c
def O(ms,tm):
 return sorted(ms,key=lambda m:(-100000*(m==tm)-1000*len(m[1])-H.get((m[0][0],m[0][-1]),0)))
def S(st,d,a,b,p,hh):
 N[0]+=1
 if N[0]>B[0]:raise TimeoutError
 if st[5]>=40:return 0
 k=st[:5]
 if p and k in hh:return 0
 if d<=0:return Z(st,a,b,10,p)
 t=T.get(k);tm=None
 if t and t[0]>=d:
  _,f,v,tm=t
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 mv=M(st)
 if not mv:return -99999+p
 mv=O(mv,tm);bs=-99999;bm=mv[0];x=a;f2=1;hh=hh|{k}
 for m in mv:
  ns=Ap(st,m)
  if f2:v=-S(ns,d-1,-b,-x,p+1,hh);f2=0
  else:
   v=-S(ns,d-1,-x-1,-x,p+1,hh)
   if x<v<b:v=-S(ns,d-1,-b,-x,p+1,hh)
  if v>bs:bs=v;bm=m
  if bs>x:x=bs
  if x>=b:
   if not m[1]:H[(m[0][0],m[0][-1])]=H.get((m[0][0],m[0][-1]),0)+d*d
   break
 T[k]=(d,0 if a<bs<b else 1 if bs>=b else 2,bs,bm)
 return bs
def Z(st,a,b,q,p):
 N[0]+=1
 if N[0]>B[0]:raise TimeoutError
 c=G(st)
 if not c or q<=0:return V(st)
 bs=-99999
 for m in O(c,None):
  v=-Z(Ap(st,m),-b,-a,q-1,p+1)
  if v>bs:bs=v
  if bs>a:a=bs
  if a>=b:break
 return bs
def best(st):
 N[0]=0;T.clear();mv=M(st)
 if not mv:return None
 if len(mv)==1:return mv[0]
 b=mv[0]
 try:
  for d in range(2,15,2):
   S(st,d,-99999,99999,0,HH);t=T.get(st[:5])
   if t:b=t[3]
 except TimeoutError:pass
 return b
def ps(po):
 f=po.split();z=[0,0,0,0]
 for i,c in enumerate(f[0]):
  j="bBwW".find(c)
  if j>=0:
   r=i//4;z[j]|=1<<(r*8+(i%4)*2+(r&1))
 return z[0],z[1],z[2],z[3],0 if len(f)<2 or f[1]=="b" else 1,0
def ms(mv):return"".join("abcdefgh"[x&7]+str((x>>3)+1)for x in mv[0])
q=0;HH=set();gid=None
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 if g["game"]!=gid:HH=set();gid=g["game"]
 while g["status"]=="your_move":
  st=ps(g["position"]);st=st[:5]+(q,);HH.add(st[:5])
  mv=best(st);m=ms(mv)if mv else None
  if not m or m not in g["legal_moves"]:m=g["legal_moves"][0]
  e=g["position"].split()[0].count(".")
  g=P("/move",{"game":g["game"],"move":m})
  if g.get("position"):q=0 if g["position"].split()[0].count(".")>e else q+2
