import json,os,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
M=100000
S=[-1]*128;J=[-1]*128;A=(0,0,2,4,7,11,16,0);P=[0]*32;G=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2|r&1;m=A[r]
 if 1<r<6 and 1<f<6:m+=3
 if f%7==0:m-=1
 if r==0:m+=8 if f%4==2 else 4 if f==4 else 0
 P[q]=m;G[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if -1<x<8 and -1<y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if -1<x<8 and -1<y<8:J[q*4+d]=x*4+(y>>1)
C=(15<<28,15);T={};H=[0]*1024;N=0;W=20000
class Z(Exception):pass
def j(p,q,g,a,b,o,t,e,c,z):
 y=0
 for d in range(a,b+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  y=1;e2=e|1<<m
  if not g and c>>l&1:z.append((tuple(p)+(l,),e2))
  else:j(p+[l],l,g,a,b,o&~(1<<m),t&~(1<<m),e2,c,z)
 if not y and e:z.append((tuple(p),e))
def V(b,w,k,s):
 U,T2=(b,w) if s==0 else (w,b);o=b|w;c=C[s];f=0 if s==0 else 2;z=[];y=[]
 x=U
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;g=k>>q&1;a,b2=(0,3) if g else (f,f+1)
  j([q],q,g,a,b2,o^l,T2,0,c,z)
  for d in range(a,b2+1):
   m=S[q*4+d]
   if m>=0 and not o>>m&1:y.append(((q,m),0))
 return (z,1) if z else (y,0)
def Y(b,w,k,s,p):
 f=p[0][0];t=p[0][-1];e=p[1];g=k>>f&1;r=not g and C[s]>>t&1
 k&=~(1<<f);k&=~e
 if s==0:b&=~(1<<f);b|=1<<t;w&=~e
 else:w&=~(1<<f);w|=1<<t;b&=~e
 if r or g:k|=1<<t
 return b,w,k
def D(b,w,k,s):
 m=0;p=0
 for q,x in enumerate((b,w)):
  while x:
   l=x&-x;z=l.bit_length()-1;x^=l
   if k>>z&1:m+=(-175 if q else 175);p+=(-G[31-z] if q else G[z])
   else:m+=(-100 if q else 100);p+=(-P[31-z] if q else P[z])
 v=b.bit_count()+w.bit_count();s2=m+p+m*(24-v)//96
 return s2 if s==0 else -s2
def R(z,k,t,p):
 d=[]
 for m in z:
  if m==t:v=1<<30
  else:
   v=0
   if m[1]:v=20000+100*m[1].bit_count()
   v+=H[m[0][0]*32+m[0][-1]]
  d.append((-v,m))
 d.sort();return [m for _,m in d]
def X(q,tt):
 global N
 N+=1
 if N&1023==0 and N>W:raise Z
 return q>=40 or tt>=400
def F(b,w,k,s,e,a,y,pl,q,tt):
 if X(q,tt):return 0
 if e<=0:return Q(b,w,k,s,a,y,pl,q,tt)
 z2=b|w<<32|k<<64|s<<96|q<<97;t=T.get(z2)
 if t and t[0]>=e and(t[2]==0 or t[2]==1 and t[1]>=y or t[2]==2 and t[1]<=a):return t[1]
 z,_=V(b,w,k,s)
 if not z:return -M+pl
 z=R(z,k,t[3] if t and t[0]>=e else None,pl);v=-M-1;bm=None;x=a
 for i,m in enumerate(z):
  nb,nw,nk=Y(b,w,k,s,m);nq=0 if m[1] else q+1
  if i==0:r=-F(nb,nw,nk,1-s,e-1,-y,-x,pl+1,nq,tt+1)
  else:
   r=-F(nb,nw,nk,1-s,e-1,-x-1,-x,pl+1,nq,tt+1)
   if x<r<y:r=-F(nb,nw,nk,1-s,e-1,-y,-x,pl+1,nq,tt+1)
  if r>v:v=r;bm=m
  if v>x:x=v
  if x>=y:
   if not m[1]:H[m[0][0]*32+m[0][-1]]+=e*e
   break
 T[z2]=(e,v,2 if v<=a else 1 if v>=y else 0,bm);return v
def Q(b,w,k,s,a,y,pl,q,tt):
 if X(q,tt):return 0
 v=D(b,w,k,s)
 if v>=y:return y
 if v>a:a=v
 z,c=V(b,w,k,s)
 if not c:
  if not z:return -M+pl
  return a
 for m in R(z,k,None,pl):
  nb,nw,nk=Y(b,w,k,s,m)
  r=-Q(nb,nw,nk,1-s,-y,-a,pl+1,0,tt+1)
  if r>a:a=r
  if a>=y:break
 return a
def B(b,w,k,s,q,tt):
 global N
 z,c=V(b,w,k,s)
 if not z:return None
 if len(z)==1:return z[0]
 N=0;v=z[0]
 for e in range(2,21):
  try:
   o=None;sc=-M-1;x=-M-1
   for m in R(z,k,v,0):
    nb,nw,nk=Y(b,w,k,s,m);nq=0 if m[1] else q+1
    r=-F(nb,nw,nk,1-s,e-1,-M-1,-x,1,nq,tt+1)
    if r>sc:sc=r;o=m
    if r>x:x=r
   if o is not None:v=o
  except Z:break
 return v
def h(p,d):
 r=u.Request(E+p,data=json.dumps(d).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:return {'_e':1}
while 1:
 g=h('/game',{})
 if '_e' in g:1/0
 if g['status']=='done':break
 while g['status']=='your_move':
  o=g['position'].split();b=w=k=0
  for i,c in enumerate(o[0]):
   if c=='b':b|=1<<i
   elif c=='B':b|=1<<i;k|=1<<i
   elif c=='w':w|=1<<i
   elif c=='W':w|=1<<i;k|=1<<i
  s=0 if o[1]=='b' else 1;q=int(o[2]);m=B(b,w,k,s,q,g['plies'])
  if m is None:
   g=h('/resign',{'game':g['game']});break
  g2=h('/move',{'game':g['game'],'move':''.join(chr(97+(x&3)*2+(x>>2&1))+str((x>>2)+1) for x in m[0])})
  if g2.get('_e'):
   l=g['legal_moves']
   if not l:1/0
   g2=h('/move',{'game':g['game'],'move':l[0]})
   if g2.get('_e'):1/0
  g=g2
