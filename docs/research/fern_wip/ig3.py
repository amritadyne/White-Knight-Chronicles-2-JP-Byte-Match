from ig2 import *; import re
b=w1; init('00d11bc0',b)
fi=re.search(r'int fi\(\) const .*? return i; \} int nx',b).group(0)[:-7]; nx=re.search(r'int nx\(int i\) const .*? return i; \}',b).group(0)
ok='bool ok(int i) const { return i <= m_h; }'; gk='void* gk(int i) const { return m_d[i].k; }'; gv='void* gv(int i) const { return m_d[i].v; }'
lp='for (int i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {'
for q in (fi,nx,ok,gk,gv,lp): assert q in b,q
f1=re.search(r' void f1\(\) \{.*',b).group(0)
FI=['int fi() const { int i = 0; while (i <= m_h && (int)m_d[i].k == -1) i++; return i; }','int fi() const { int i; for (i = 0; i <= m_h; i++) { if ((int)m_d[i].k != -1) { break; } } return i; }','int fi() const { return nx(-1); }','int fi() const { const Pe* e = m_d; int i = 0; for (; i <= m_h; i++, e++) if ((int)e->k != -1) break; return i; }','Du* fi() const { int i = 0; while (i <= m_h && (int)m_d[i].k == -1) i++; return (Du*)i; }','Du* fi() const { int i = 0; for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return (Du*)i; }','Du* fi() const { int i; for (i = 0; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return reinterpret_cast<Du*>(i); }']
NX=['int nx(int i) const { i++; while (i <= m_h && (int)m_d[i].k == -1) i++; return i; }','int nx(int j) const { int i; for (i = j + 1; i <= m_h; i++) { if ((int)m_d[i].k != -1) { break; } } return i; }','int nx(int j) const { int i = j; for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }','Du* nx(Du* q) const { int i = (int)q; for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return (Du*)i; }','Du* nx(Du* q) const { int i; for (i = (int)q + 1; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return (Du*)i; }','Du* nx(Du* q) const { int i = (int)q; i++; while (i <= m_h && (int)m_d[i].k == -1) i++; return (Du*)i; }']
P1=[(a,c,0) for a in [fi]+FI[:4] for c in [nx]+NX[:3]]+[(a,c,1) for a in FI[4:] for c in NX[3:]]
LPS=[lp,'for (DU i = m_16.fi(); m_16.ok(i); ) { X_','DU i = m_16.fi(); while (m_16.ok(i)) {']
OK=['bool ok(DU i) const { return IN <= m_h; }','hkBool ok(DU i) const { return IN <= m_h; }','int ok(DU i) const { return IN <= m_h; }','hkBool ok(DU i) const { return hkBool(IN <= m_h); }']
REF=['','Pm& M = m_16; ','Pm* const M_ = &m_16; ']
J=[]
for a,c,d in P1:
  for o in OK:
    for rf in range(3):
      x=b.replace('struct Pm {','struct Du; struct Pm {').replace(fi,a).replace(nx,c)
      ty='Du*' if d else 'int'; IN='(int)i' if d else 'i'
      x=x.replace(ok,o.replace('DU',ty).replace('IN',IN)).replace(gk,'void* gk(%s i) const { return m_d[%s].k; }'%(ty,IN)).replace(gv,'void* gv(%s i) const { return m_d[%s].v; }'%(ty,IN))
      g=f1.replace('for (int i','for (%s i'%ty)
      if rf: g=g.replace('for (',REF[rf]+'for (').replace('{ if (m_48','{ if (m_48'); 
      if rf==1: k=g.index('for ('); g=g[:k]+g[k:].replace('m_16.','M.')
      if rf==2: k=g.index('for ('); g=g[:k]+g[k:].replace('m_16.','M_->')
      J.append((x.replace(f1,g),(FI.index(a) if a in FI else -1,NX.index(c) if c in NX else -1,OK.index(o),rf)))
ev(J,out='hp/ig3',top=8); s=open(S+'/hp/ig3.cpp').read(); show(s); raw(s,n=0,m=40)
print('-----'); s=[x for x,n in J if n==(0,-1,0,0)][0]; open(S+'/hp/ig3b.cpp','w').write(s); show(s); raw(s,n=0,m=60)
