import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n906 import *
W4=CO['w4']
def base(*x,opt=O2,c=B): return mk(c,opt,ap(BB,W4,*x))
DCL='  bool adj = false; u32 n = 0; u32 k;\n'
DEC='if (p != 0) delete p->dec();'
LV={'q':'if (p != 0) { Fb* q = p->dec(); delete q; }','c':'if (p) { delete p->dec(); }','t':'Fb* const q = p; if (q != 0) delete q->dec();','d':'if (p != 0) { Fb* q = p->dec(); if (q != 0) delete q; }'}
DV={'i':'if (0 < m_4 && m_4 < (u32)-1) --m_4; if (m_4 == 0) return this; return 0; }','n':'if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 != 0 ? 0 : this; }','j':'if (0 < m_4 && m_4 < (u32)-1) --m_4; if (m_4 != 0) return 0; return this; }'}
NN={}
for a in ('bool adj = false;','char adj = false;','int adj = 0;'):
  for b in ('u32 n = 0; u32 k;','u32 k; u32 n = 0;','u32 n = 0; int k;','u32 n; int k; n = 0;'): 
    NN[a[:4]+b]=rp((DCL,'  '+a+' '+b+'\n')); NN['r'+a[:4]+b]=rp((DCL,'  '+b+' '+a+'\n')); 
NN['pre']=rp((DCL,''),('  Bs<E> sy;\n','  bool adj = false; u32 n = 0; u32 k;\n  Bs<E> sy;\n'))
NN['pre2']=rp((DCL,'  u32 k;\n'),('  Bs<E> sy;\n','  bool adj = false; u32 n = 0;\n  Bs<E> sy;\n'))
NN['k1']=rp((DCL,'  bool adj = false; u32 n = 0;\n'),('for (k = 0','for (u32 k = 0'))
NN['k1i']=rp((DCL,'  bool adj = false; u32 n = 0;\n'),('for (k = 0','for (int k = 0'))
NN['k2']=rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),('for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case \'$\': n +=','for (n = 0, k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case \'$\': n +='))
NN['k3']=rp((DCL,'  bool adj = false; u32 n; u32 k;\n'),('for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case \'$\': n +=','for (k = 0, n = 0; k < 4; ++k) switch (pt.f[k]) {\n    case \'$\': n +='))
FL={'ne':rp(('if (io.flags() & 8)','if ((io.flags() & 8) != 0)')),'c':rp(('u32 flags() const { return fl; }','const u32& flags() const { return fl; }')),'d':rp(('if (io.flags() & 8)','const bool sb_ = (io.flags() & 8) != 0; if (sb_)')),'fi':rp(('u32 flags() const { return fl; }','int flags() const { return fl; }'))}
if __name__=='__main__':
  J=[(base(),'0')]
  for a in LV: J.append((base(rp((DEC,LV[a]))),'L'+a))
  for a in DV: J.append((base(rp(('if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; }',DV[a]))),'D'+a))
  for a in NN: J.append((base(NN[a]),'N'+a))
  for a in FL: J.append((base(FL[a]),'F'+a))
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
