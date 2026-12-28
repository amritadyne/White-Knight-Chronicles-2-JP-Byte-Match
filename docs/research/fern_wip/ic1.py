from hv1 import *; from cds import *; import itertools
t=H()+'''
struct Sq : RO { virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual int ty() const; };
struct So : Sq { int p8[4]; const Sq* m_24; hkV m_32, m_48, m_64, m_80; };
extern const hkV& g_z; const Sq* fch(const Sq* s) __asm__("fn_00e655dc"); const hkV* fq(const Sq* s);
const hkV* fq(const Sq* s) { switch (s->ty()) { case 1: case 2: case 6: case 7: case 9: case 14: return &((const So*)s)->m_80; case 0: case 8: case 15: return &((const So*)s)->m_32; case 12: return fq(((const So*)s)->m_24); case 13: return fq(fch(s)); default: return &g_z; } }
// as ._Z2fqPK2Sq 00df1bf0
'''
def V(x):
  J=[]
  c=['case 1: case 2: case 6: case 7: case 9: case 14: return &((const So*)s)->m_80;','case 0: case 8: case 15: return &((const So*)s)->m_32;','case 12: return fq(((const So*)s)->m_24);','case 13: return fq(fch(s));','default: return &g_z;']
  i=x.index('switch (s->ty()) { ')+19; j=x.index(' } }\n// as')
  for p in itertools.permutations(range(5)):
    y=x[:i]+' '.join(c[k] for k in p)+x[j:]
    J.append((y.replace('extern const hkV& g_z','extern const hkV g_z'),('v',p)))
  J+=[(s.replace('const Sq* s)','const Sq* const s)').replace('virtual int ty','virtual u32 ty'),n+('u',)) for s,n in J[:120]]
  return J
if __name__=='__main__':
  init('00df1bf0',t); ev(V(t),out='hp/ic1',top=6); s=open(S+'/hp/ic1.cpp').read(); show(s)
