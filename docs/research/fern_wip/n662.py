import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,aisr; from n632 import *
F={'z':'  Bs& assignz(','a':'  Bs& assigni(','e':'  Bs& erase(u32 off = 0','p':'  Bs& appendi(','c':'  Bs(const Bs& s) {','n':'  Bs(const E* q, u32 n) {','i':'  bool inside(','h':'  void chassign('}
AI='__attribute__((always_inline)) '
CC='  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }'
def ai(h,ks):
  for k in ks: assert h.count(F[k])==1,k; h=h.replace(F[k],'  '+AI+F[k][2:])
  return h
DTX='  ~Bs() { u32 k_ = m_r; k_++; tidy(true); }'
lo,hi,st=map(int,os.environ.get('R','300,900,16').split(','))
J=[]
for l in os.environ.get('L','b').split(','):
 for cc in (0,1):
  for ks in os.environ.get('KS',',z,zna,znae,znacp,znaecp,znaecpih').split(','):
   for dn,d in (('x',DTX),('j','  ~Bs() { tidy(true); }')):
    h=H2.replace(TD,d)
    if cc: h=h.replace(CC,CC.replace('assign(s','assigni(s'))
    n632.DT={'0':ai(h,ks)}; t,sy=mb(l,'u32','0')
    for p in range(lo,hi,st): J.append((aisr.app(t,(),'',p),'%s%d%s%s_%d'%(l,cc,ks,dn,p)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:int(os.environ.get('TOP','14'))]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_01055770.cpp','w').write(J[r[0][2]][0])
