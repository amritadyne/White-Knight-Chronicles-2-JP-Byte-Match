"""vck.py ADDR FILE [FLAGS] [MAX]: every kind (extern const, extern, array cast, vec_ld, literal, static const) for each named vector constant and each {x,x,x,x} float/zero literal of a draft."""
from hv1 import *; import itertools,struct,random
from lit2 import val
TY=r'(?:V4|U4|B4|I4|VB|VI|vector unsigned char|vector unsigned int|vector float|__vector signed int|__vector unsigned char)'
def pre(b): return b if '#include "wkc2.h"' in b else '#include "wkc2.h"\n'+b
def main(a,b,mx=600,top=2):
  b=pre(b); init(a,b)
  C=[] # (name, base type, asm, addr)
  T=b
  for m in list(re.finditer(r'extern (?:const )?(%s) ([^;\[(]+(?:\("[^"]*"\))?[^;\[(]*);'%TY,b)):
    if 'inline' in m[0]: continue
    n0=len(C)
    for q in re.split(r',(?![^(]*\))',m[2]):
      k=re.match(r'\s*(\w+)\s*(?:__asm__\s*\("(\w+)"\))?\s*$',q)
      if not k or len(re.findall(r'\b%s\b'%k[1],b))<2: continue
      h=re.search(r'_([0-9a-f]{8})$',k[2] or k[1]); C.append((k[1],m[1],k[2],int(h[1],16) if h else None))
    if len(C)==n0: continue
    T=T.replace(m[0],'@@%d@@'%m.start(),1); C[-1]=C[-1]+('@@%d@@'%m.start(),); n=len(C)-1
  # one decl per placeholder: names between
  P=re.findall(r'@@\d+@@',T); D={p:[] for p in P}; cur=[]
  for c in C:
    cur.append(c[:4])
    if len(c)>4: D[c[4]]=cur; cur=[]
  L=[]
  for x in ('1.0f','0.5f','-0.5f'):
    for p in ('((V4){%s})','(V4){%s}'):
      e=p%','.join([x]*4)
      if e in T and x not in [l[0] for l in L]: T=T.replace(e,'LIT%d_'%len(L)); L.append((x,'V4','lbl_0120e1d0' if x=='1.0f' else 'lbl_0120e230' if x=='0.5f' else None,None))
    for m in list(re.finditer(r'const V4 z = \{%s\}; return z;'%','.join([re.escape(x)]*4),T)): T=T.replace(m[0],'return LIT%d_;'%len(L)); L.append((x,'V4','lbl_0120e1d0' if x=='1.0f' else 'lbl_0120e230' if x=='0.5f' else None,None))
  names=[c for p in P for c in D[p]]
  def decl(n,ty,asm,ad,k,lv=None):
    s=asm or n; g=' __asm__("%s")'%s
    if k==0: return 'extern const %s %s_K%s; '%(ty,n,g),'%s_K'%n
    if k==1: return 'extern %s %s_K%s; '%(ty,n,g),'%s_K'%n
    if k==2: return 'extern const float %s_K[4]%s; '%(n,g),'(*(const %s*)%s_K)'%(ty,n)
    if k==3: return 'extern const %s %s_K%s; '%(ty,n,g),'vec_ld(0, &%s_K)'%n
    v=lv or val({'VB':'B4','vector unsigned char':'B4','__vector unsigned char':'B4','VI':'I4','__vector signed int':'I4','vector unsigned int':'U4','vector float':'V4'}.get(ty,ty),n,ad,None)
    if v is None: return None
    if k==4: return 'static inline %s %s_K() { const %s z = %s; return z; } '%(ty,n,ty,v),'%s_K()'%n
    if k==5: return 'static const %s %s_K = %s; '%(ty,n,v),'%s_K'%n
  opts=[]
  for c in names:
    o=[]
    for k in range(6):
      try: d=decl(*c,k)
      except Exception: d=None
      if d: o.append((k,)+d)
    opts.append(o)
  for i,l in enumerate(L):
    o=[(k,)+decl('L%d'%i,'V4',l[2],None,k,'{%s}'%','.join([l[0]]*4)) for k in range(6) if l[2] or k>3]; o.append((9,'','((V4){%s})'%','.join([l[0]]*4))); opts.append(o)
  X=list(itertools.product(*opts)); 
  if len(X)>mx: random.seed(1); X=random.sample(X,mx)
  ty0=T.index('typedef vector float V4;')+len('typedef vector float V4;') if 'typedef vector float V4;' in T else None
  J=[(b,'0')]
  for x in X:
    t=T
    for n,c in enumerate(names):
      t=re.sub(r'\b%s\b'%c[0],lambda m:x[n][2],t)
    j=0
    for p in P:
      t=t.replace(p,''.join(x[j+k][1] for k in range(len(D[p])))); j+=len(D[p])
    dl=''
    for i in range(len(L)): t=t.replace('LIT%d_'%i,x[j+i][2]); dl+=x[j+i][1]
    if dl:
      if ty0 is None: continue
      t=t.replace('typedef vector float V4;','typedef vector float V4; '+dl,1)
    J.append((t,tuple(y[0] for y in x)))
  R=ev(J,out='hp/vck_%s'%a,top=0); i=min(range(len(R)),key=lambda i:(R[i][1],R[i][0]))
  print('== %s %s -> %s %s  names %s'%(a,(R[0][1],R[0][0]),(R[i][1],R[i][0]),J[i][1],[c[0] for c in names]+[l[0] for l in L]),flush=True)
  ii=min(range(len(R)),key=lambda i:(R[i][0],R[i][1])); 
  if ii!=i: print('   norm',R[ii][:2],J[ii][1]); open(S+'/hp/vckn_%s.cpp'%a,'w').write(J[ii][0])
if __name__=='__main__':
  if len(sys.argv)>3: gmk.FL[:]=sys.argv[3].split()
  main(sys.argv[1],open(sys.argv[2]).read())
