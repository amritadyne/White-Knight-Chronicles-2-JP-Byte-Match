
import sys,os,re
from so import *
w=sys.argv[1]; S=os.environ['S']
def rd(a):
  f=S+'/best/so_%s.cpp'%a
  if not os.path.exists(f): f=S+'/hp/so_%s.cpp'%a
  L=open(f).read().split('\n'); pre=PM2.strip().split('\n')[-1][:60]
  j=[k for k,l in enumerate(L) if l.startswith(pre)][-1]+1
  return '\n'.join(l for l in L[j:] if not l.startswith('// as'))
def rp(t,a,b,n=1):
  assert a in t,a
  return t.replace(a,b,n)

if w=='1':
  T=rd('00dbae60'); i=T.index('inline void Ah::pi('); j=T.index('void Ah::pr(',i); T=T[:i]+T[j:]; T=T.replace('inline void pi(const Bo& a, const Bo& b, const In& in, Ou& o); ','')
  T=re.sub(r'struct Bo \{([^}]*)\}',r'struct Bo {\1 const Sh* gs() const { return s; } const Tf4& gm() const { return *m; } }',T,1)
  k=T.index('static inline bool cl('); H,U=T[:k],T[k:]
  U=rp(U,'const Sh* const sb = b.s;','const Sh* const sb = <BS>;'); U=rp(U,'tpe(tri, *b.m,','tpe(tri, <BM>,'); 
  U=rp(U,'{ const Bo& b2 = b; const Bo& a2 = a; ap(a2, b2, in, o, h); }','{ <AP> }'); U=rp(U,'Cp& h = o.gt();','<HH>')
  k=H.index('static inline void tpe('); e=H.index('\n',k); X=H[k:e]; print(X[:900]); X=X.replace('a.s;','<AS>;').replace('a.m','<AM>'); H=H[:k]+X+H[e:]
  solve('00dbae60','_ZN2Ah2prERK2BoS2_RK2InR2Ou',H+U,BS=['b.s','b.gs()'],BM=['*b.m','b.gm()'],AS=['a.s','a.gs()'],AM=['a.m','(&a.gm())'],HH=['Cp& h = o.gt();','Cp& h = *o.cu;'],AP=['ap(a, b, in, o, h);','const Bo& b2 = b; const Bo& a2 = a; ap(a2, b2, in, o, h);','const Bo& a2 = a; const Bo& b2 = b; ap(a2, b2, in, o, h);','const Bo& b2 = b; ap(a, b2, in, o, h);','const Bo& a2 = a; ap(a2, b, in, o, h);'])
