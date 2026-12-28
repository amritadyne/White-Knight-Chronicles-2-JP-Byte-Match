import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n652; from n652 import *
F={'z':'  Bs& assignz(','a':'  Bs& assigni(','e':'  Bs& erase(u32 off = 0','p':'  Bs& appendi(','c':'  Bs(const Bs& s) {','n':'  Bs(const E* q, u32 n) {','i':'  bool inside(','h':'  void chassign('}
AI='__attribute__((always_inline)) '
def ai(h,ks):
  for k in ks: assert h.count(F[k])==1,k; h=h.replace(F[k],'  '+AI+F[k][2:])
  return h
for k in 'ijklmnop': LP.pop(k)
PTT.pop('4')
J=[]
lo,hi,st=map(int,os.environ.get('R','560,1000,14').split(','))
for ks in os.environ.get('KS',',z,za,zn,zna,znae,p,c,cp,znacp,znaecp,znaecpih,ih').split(','):
 for dn,d in (('x',DTX),('j','  ~Bs() { tidy(true); }')):
  t,n,sy=next(gen(ai(HB.replace(TD,d),ks),'const E&'))
  for p in range(lo,hi,st): J.append((aisr.app(t,(),'',p),ks+dn+'_%d'%p))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:16]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
