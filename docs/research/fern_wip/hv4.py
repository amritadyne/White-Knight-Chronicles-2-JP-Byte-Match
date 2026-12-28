from hv3b import *
V=[]
L=['m_8 = 0.0f;','m_12 = -1.0f;','m_56 = -1.0f;']
I=['m_8(0.0f)','m_12(-1.0f)','m_40(p)','m_56(-1.0f)']
for mask in range(16):
  ini=[I[k] for k in range(4) if mask>>k&1]; B=[x for k,x in enumerate(['m_8 = 0.0f;','m_12 = -1.0f;','m_40 = p;','m_56 = -1.0f;']) if not mask>>k&1]
  for p in itertools.permutations(B): V.append(('%x'%mask+' '.join(p),perms()[0][1],(' : m_8(0.0f), m_12(-1.0f), m_40(p), m_56(-1.0f) {',(' : ' if ini else ' ')+', '.join(ini)+' { '+' '.join(p))))
go('00f9a088',t1,V,m=40)
V=[(a+k+l,b,(' m_80 = p->m_80; m_24 = p->m_24;',' m_24 = p->m_24; m_80 = p->m_80;'),y,z) for a,b in perms() for k,y in (('',('zz','zz')),('x',('m_96[z * m_16 + x]','m_96[x + z * m_16]'))) for l,z in (('',('zz','zz')),('A',('Ar<float> m_96; hkBool m_108; SF(const Hf* p);','Ar<float> m_96; hkBool m_108; SF(const Hf* p);')))]
def rp(*p):
  p=[x for x in p if x[0]!='zz']; return globals()['rp0'](*p)
import gmk, hv1; rp0=gmk.rp; hv1.rp=rp
go('00de1b38',t2b,V,m=60)
