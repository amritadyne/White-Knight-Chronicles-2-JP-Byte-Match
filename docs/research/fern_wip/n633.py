import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632; from n632 import *
AI='__attribute__((always_inline)) '
F={'z':'  Bs& assignz(','a':'  Bs& assigni(','e':'  Bs& erase(u32 off = 0','p':'  Bs& appendi(','c':'  Bs(const Bs& s) {','n':'  Bs(const E* q, u32 n)'}
def ai(h,ks):
  for k in ks: assert h.count(F[k])==1,k; h=h.replace(F[k],'  '+AI+F[k][2:])
  return h
J=[]
BASE=dict(DT)
for dt in '0ij':
  for ks in ('','z','za','zae','zaep','zaepcn','p','c'):
    n632.DT={dt:ai(BASE[dt],ks)}
    for l in 'abehi':
      t,sy=mb(l,'u32',dt)
      J.append((t,'_'.join((dt,ks,l))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:24]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
